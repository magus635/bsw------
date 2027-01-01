"""
Workspace Manager
Manages the overall project workspace, including multiple BSW module configurations.
"""
import json
import os
import re
import shutil
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Set, Tuple
from pathlib import Path

from .config_manager import ConfigurationManager
from .model import definition_refs as defrefs
from .model.configuration_model import (
    DEFAULT_VARIANT,
    add_reference_backlink,
    remove_reference_backlink,
)
from .model.ecuc_paths import (
    ecuc_ref_targets_module,
    is_active_ecuc_path,
    normalize_ecuc_path,
    strip_active_ecuc_prefix,
)
from .model.definition_model import EcucModuleDef
from .parser.ecuc_def_parser import EcucDefParser
from . import project_paths
from .project_paths import ProjectDirectories
from .external_model_index import ExternalModelElement, ExternalModelIndex
from .packages.errors import PackageError
from .packages.library import LibraryRef, find_package, scan_library
from .packages.package import ModulePackage
from .baseline.values import flatten, values_equal
from .baseline import session as baseline_session
from .baseline.compose import Layer
from .baseline.merge import MergeResult, three_way_merge
from .baseline.session import ModuleBaseline


@dataclass
class ModuleEntry:
    """Format 8 module entry: active module with definition and configuration paths.

    Attributes:
        name: Module short name (e.g., "Adc", "Mcu").
        definition: AUTOSAR path to the module definition (e.g., "/AUTOSAR/EcucDefs/Adc").
        library: Index into module_libraries; the library that provides this module.
        config_path: POSIX path to the module's configuration file (relative inside project,
                     absolute outside).
        pre_unlocked: List of parameter/container paths that were unlocked in the baseline.
        package_record: Dictionary of package metadata (e.g., version, checksum).
        base_hash: Optional SHA256 hash of the baseline values snapshot; None if not yet recorded.
    """
    name: str
    definition: str
    library: int
    config_path: str
    pre_unlocked: List[str] = field(default_factory=list)
    package_record: Dict[str, Any] = field(default_factory=dict)
    base_hash: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return asdict(self)

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "ModuleEntry":
        """Create from dictionary."""
        return cls(
            name=d.get("name", ""),
            definition=d.get("definition", ""),
            library=d.get("library", 0),
            config_path=d.get("config_path", ""),
            pre_unlocked=d.get("pre_unlocked", []),
            package_record=d.get("package_record", {}),
            base_hash=d.get("base_hash"),
        )


@dataclass
class VariantSwitchPlan:
    """Compatibility analysis and baseline merge preview for switching a module's variant."""

    module_name: str
    source_definition: str
    target_definition: str
    applied: bool = False
    kept_containers: List[str] = field(default_factory=list)
    kept_parameters: List[str] = field(default_factory=list)
    kept_references: List[str] = field(default_factory=list)
    unknown_containers: List[str] = field(default_factory=list)
    unknown_parameters: List[str] = field(default_factory=list)
    unknown_references: List[str] = field(default_factory=list)
    missing_required_containers: List[str] = field(default_factory=list)
    missing_required_parameters: List[str] = field(default_factory=list)
    stale_variant_overrides: List[str] = field(default_factory=list)
    baseline_result: Optional[MergeResult] = None
    baseline_has_changes: bool = False
    baseline_preview: str = ""

    def to_markdown(self) -> str:
        """Render a Markdown summary for confirmation prompts."""
        lines = [
            f"# {self.module_name} 模块变体切换预览",
            "",
            f"- 当前定义: `{self.source_definition or '（未知）'}`",
            f"- 目标定义: `{self.target_definition}`",
            "",
            (
                f"保留容器 {len(self.kept_containers)} 个，"
                f"保留参数 {len(self.kept_parameters)} 个，"
                f"保留引用 {len(self.kept_references)} 个。"
            ),
        ]
        if self.unknown_containers:
            lines += ["", f"## 目标变体不支持的容器（{len(self.unknown_containers)}，保留数据不删除）", ""]
            lines.extend(f"- `{c}`" for c in self.unknown_containers)
        if self.unknown_parameters:
            lines += ["", f"## 目标变体不支持的参数（{len(self.unknown_parameters)}，转入 unknown_parameters）", ""]
            lines.extend(f"- `{p}`" for p in self.unknown_parameters)
        if self.unknown_references:
            lines += ["", f"## 目标变体不支持的引用（{len(self.unknown_references)}）", ""]
            lines.extend(f"- `{r}`" for r in self.unknown_references)
        if self.missing_required_containers:
            lines += ["", f"## 目标变体缺少的必需容器（{len(self.missing_required_containers)}）", ""]
            lines.extend(f"- `{c}`" for c in self.missing_required_containers)
        if self.missing_required_parameters:
            lines += ["", f"## 目标变体缺少的必需参数（{len(self.missing_required_parameters)}）", ""]
            lines.extend(f"- `{p}`" for p in self.missing_required_parameters)
        if self.stale_variant_overrides:
            lines += ["", f"## 可能失效的变体覆盖项（{len(self.stale_variant_overrides)}，保留数据不删除）", ""]
            lines.extend(f"- `{item}`" for item in self.stale_variant_overrides)
        if self.baseline_preview:
            lines += ["", self.baseline_preview]
        return "\n".join(lines)


def _clone_container_for_switch(container):
    """Deep-clone an EcucContainerValue without touching other modules' reference targets."""
    from .model.configuration_model import (
        EcucContainerValue,
        EcucParameterValue,
        EcucReferenceValue,
    )

    new_c = EcucContainerValue(
        short_name=container.short_name,
        definition_ref=container.definition_ref,
        index=container.index,
        variant=container.variant,
        uuid=container.uuid,
        is_modified=container.is_modified,
        last_modified=container.last_modified,
    )
    new_c.def_dest_type = getattr(container, "def_dest_type", None)
    for pname, pval in container.parameter_values.items():
        new_c.parameter_values[pname] = EcucParameterValue(
            definition_ref=pval.definition_ref,
            value=pval.value[:] if isinstance(pval.value, list) else pval.value,
            index=pval.index,
            dest_type=pval.dest_type,
            is_modified=pval.is_modified,
            last_modified=pval.last_modified,
        )
    for pname, plist in container.multi_parameter_values.items():
        new_c.multi_parameter_values[pname] = [
            EcucParameterValue(
                definition_ref=p.definition_ref,
                value=p.value[:] if isinstance(p.value, list) else p.value,
                index=p.index,
                dest_type=p.dest_type,
                is_modified=p.is_modified,
                last_modified=p.last_modified,
            )
            for p in plist
        ]
    for rname, rval in container.reference_values.items():
        new_c.reference_values[rname] = EcucReferenceValue(
            definition_ref=rval.definition_ref,
            value_ref=rval.value_ref,
            index=rval.index,
            dest_type=rval.dest_type,
            value_ref_dest=rval.value_ref_dest,
            context_element_refs=list(rval.context_element_refs),
            is_instance_reference=rval.is_instance_reference,
            is_modified=rval.is_modified,
        )
    for rname, rlist in container.multi_reference_values.items():
        new_c.multi_reference_values[rname] = [
            EcucReferenceValue(
                definition_ref=r.definition_ref,
                value_ref=r.value_ref,
                index=r.index,
                dest_type=r.dest_type,
                value_ref_dest=r.value_ref_dest,
                context_element_refs=list(r.context_element_refs),
                is_instance_reference=r.is_instance_reference,
                is_modified=r.is_modified,
            )
            for r in rlist
        ]
    for sub in container.sub_containers:
        new_c.add_sub_container(_clone_container_for_switch(sub))
    return new_c


def _clone_module_configuration(src):
    """Deep-clone an EcucModuleConfiguration for dry-run and rollback-safe variant switching."""
    import copy
    from .model.configuration_model import EcucModuleConfiguration, EcucParameterValue

    dst = EcucModuleConfiguration(
        short_name=src.short_name,
        definition_ref=src.definition_ref,
        implementation_config_variant=src.implementation_config_variant,
        package_name=src.package_name,
        is_modified=src.is_modified,
        last_saved=src.last_saved,
        variant_overrides=copy.deepcopy(src.variant_overrides),
    )
    for pname, pval in src.parameter_values.items():
        dst.parameter_values[pname] = EcucParameterValue(
            definition_ref=pval.definition_ref,
            value=pval.value[:] if isinstance(pval.value, list) else pval.value,
            index=pval.index,
            dest_type=pval.dest_type,
            is_modified=pval.is_modified,
            last_modified=pval.last_modified,
        )
    for container in src.containers:
        dst.add_container(_clone_container_for_switch(container))
    return dst

def _chip_selector_values(project):
    """Selector values declared by the chip library and the project's chips/ (never raises)."""
    try:
        from .hardware.ecu_resource_resolver import selector_values
        return selector_values(project)
    except Exception:  # noqa: BLE001 - parsing must not fail because of chip data
        return None


def _base_values(configuration) -> Dict[str, Any]:
    """Every parameter and reference value of ``configuration`` under the keys a variant override
    uses: ``<container path>.<name>``, ``<container path>.ref:<name>`` and the older
    ``<container short name>.<name>``."""
    values: Dict[str, Any] = {}

    def walk(container):
        for prefix in (container.get_path(), container.short_name):
            for name, param in container.parameter_values.items():
                values.setdefault(f"{prefix}.{name}", param.value)
            for name, ref in container.reference_values.items():
                values.setdefault(f"{prefix}.ref:{name}", ref.value_ref)
        for sub in container.sub_containers:
            walk(sub)

    for container in configuration.containers:
        walk(container)
    return values


_same_value = values_equal  # one value-equality rule, shared with the baseline layer


def _log_warning(message: str, *args) -> None:
    """Module-level logger (this file imports ``logging`` inside its methods by convention)."""
    import logging
    logging.getLogger(__name__).warning(message, *args)


def _snapshot_hash(path: Path) -> Optional[str]:
    """``"sha256:<hex>"`` of a baseline snapshot on disk, or None when there is none.

    Used when a module entry is re-created (re-add after a removal): the snapshot the user
    accepted is still the Base to merge against, and its hash is what records that.
    """
    try:
        if not Path(path).is_file():
            return None
        from .baseline.store import hash_file
        return hash_file(Path(path))
    except OSError:
        return None


def scan_libraries(project) -> List[Tuple[int, List[ModulePackage]]]:
    """(library index, packages) of every library in ``project.module_libraries``.

    Relative library paths resolve against the project root.  A library that cannot
    be scanned (e.g. unknown kind) contributes no packages and is logged.
    """
    import logging
    base = project_paths.project_root(project) if getattr(project, "path", None) else Path(".")
    result = []
    for index, ref in enumerate(getattr(project, "module_libraries", [])):
        try:
            packages = scan_library(ref, base)
        except PackageError as exc:
            logging.getLogger(__name__).warning("Cannot scan module library %s: %s", ref.path, exc)
            packages = []
        result.append((index, packages))
    return result


def package_for_path(project, file: Path) -> Optional[Tuple[int, ModulePackage]]:
    """The (library index, package) whose package directory contains ``file``, or None."""
    try:
        target = Path(file).resolve()
    except OSError:
        return None
    for index, packages in scan_libraries(project):
        for pkg in packages:
            root = pkg.root.resolve()
            if target == root or root in target.parents:
                return index, pkg
    return None


def ensure_package_for_path(project, file: Path) -> Optional[Tuple[int, ModulePackage]]:
    """Find the package containing ``file``, auto-registering its library for format 8 projects.

    When adding a module via file selection on a new format 8 project whose
    ``module_libraries`` has not been populated yet, walk upward from ``file`` to see if
    it lives inside a module package (``module.json`` or ``plugin.xml``). If so, register
    its parent directory as a library in ``project.module_libraries`` (or un-exclude it if
    that library is already registered) and return ``(lib_index, ModulePackage)``.
    """
    hit = package_for_path(project, file)
    if hit is not None:
        return hit
    if getattr(project, "format_version", 7) < 8:
        return None

    from .packages.manifest import infer_package

    try:
        resolved_file = Path(file).resolve()
    except OSError:
        return None

    candidates = [resolved_file] if resolved_file.is_dir() else []
    candidates.extend(resolved_file.parents)
    for pkg_dir in candidates:
        has_manifest = (pkg_dir / "module.json").is_file()
        has_plugin = (pkg_dir / "plugin.xml").is_file()
        if not (has_manifest or has_plugin):
            continue
        try:
            manifest = infer_package(pkg_dir)
        except PackageError:
            continue

        kind = "package" if has_manifest else "eb-plugins"
        lib_dir = pkg_dir.parent.resolve()
        proj_root = (
            project_paths.project_root(project).resolve()
            if getattr(project, "path", None)
            else Path(".").resolve()
        )

        # Reuse an existing library pointing at lib_dir if present
        for index, ref in enumerate(getattr(project, "module_libraries", [])):
            if ref.kind != kind:
                continue
            ref_path = Path(ref.path)
            if not ref_path.is_absolute():
                ref_path = Path(os.path.normpath(proj_root / ref_path))
            try:
                if ref_path.resolve() == lib_dir:
                    if pkg_dir.name in ref.exclude:
                        ref.exclude = [e for e in ref.exclude if e != pkg_dir.name]
                    return index, ModulePackage(pkg_dir, manifest)
            except OSError:
                continue

        try:
            rel = lib_dir.relative_to(proj_root)
            lib_path_str = rel.as_posix() or "."
        except ValueError:
            lib_path_str = lib_dir.as_posix()

        project.module_libraries.append(LibraryRef(path=lib_path_str, kind=kind, exclude=[]))
        return len(project.module_libraries) - 1, ModulePackage(pkg_dir, manifest)

    return None


class WorkspaceProject:
    """Represents a DaVinci-style project containing multiple modules"""
    
    def __init__(self, name: str, path: Optional[Path] = None, format_version: int = 7):
        self.name = name
        self.path = path
        self.format_version = format_version
        # Map module name to its manager
        self.module_managers: Dict[str, ConfigurationManager] = {}
        # Map module name to its definition file path (for reloading)
        self.module_defs: Dict[str, Path] = {}

        # Project type (Vector or EB)
        from .config_manager import ProjectType
        self.project_type: ProjectType = ProjectType.VECTOR

        # Definition search paths (for EB projects with external plugins)
        self.def_search_paths: List[Path] = []

        # Variant Management
        self.variants: List[str] = ["Default"]  # Always have at least Default variant
        self.active_variant: Optional[str] = "Default"  # Currently selected variant
        # Default overrides dropped at load that differed from the base value: (module, path, override, base)
        self.default_override_conflicts: List[Tuple[str, str, Any, Any]] = []

        # Metadata
        from datetime import datetime
        self.created_date: str = datetime.now().isoformat()
        self.author: str = ""
        self.description: str = ""
        self.version: str = "1.0.0"

        # Cross-module dependency rules (cached results from analysis)
        self.dependency_rules: List[Dict] = []

        # Chip/Variant Selection (for projects with multiple chip .properties files)
        self.available_chips: List[str] = []  # Discovered chip variants from .properties
        self.selected_chip: Optional[str] = None  # User's selected chip
        self.derivative_uuid: Optional[str] = None
        self.derivative_name: Optional[str] = None
        self.chip_identity_diagnostics: List[str] = []  # Read-only import evidence, not selectors.

        # Chip dependency scan: added directories (POSIX, relative to the project
        # directory or absolute) and extra chip keywords
        self.chip_scan_dirs: List[str] = []
        self.chip_scan_keywords: List[str] = []

        # Memory map check: source and MemMap header directories, linker file,
        # and imported preprocessor defines (POSIX paths relative to project dir or absolute)
        self.memmap_source_dirs: List[str] = []
        self.memmap_header_dirs: List[str] = []
        self.memmap_linker_file: Optional[str] = None
        self.memmap_defines: Dict[str, str] = {}

        # RTE Phase 2/3 overlays persisted cleanly alongside read-only system/ ARXMLs
        self.rte_data_mappings: List[Dict[str, Any]] = []
        self.rte_service_connectors: List[Dict[str, Any]] = []
        self.rte_instance_params: List[Dict[str, Any]] = []
        self.rte_pb_variants: List[Dict[str, Any]] = []

        # EB project import: original source root (kept read-only, separate from save location)
        self.eb_source_root: Optional[Path] = None

        # EB import mode: 'copy' (self-contained) or 'link' (depends on the original EB
        # tree at eb_source_root). Format 8: the plugins are copied into modules/ or the
        # EB plugins dir is the eb-plugins library itself; no symlinks. Format <= 7
        # projects: plugins copied into Def/plugins/, or Def/plugins and
        # templates/{Module} symlinked into the EB tree.
        self.import_mode: str = "copy"

        # Per-module provenance: name -> {"origin": "native"|"eb-import",
        # "source_epc": str|None (relative to eb_source_root), "imported_at": str|None}
        self.module_provenance: Dict[str, Dict[str, Any]] = {}

        # ECU resources from .properties files and the chip YAML (for ecu:get/ecu:list
        # during UI and generation); see load_ecu_resources()
        self.ecu_resources: Dict[str, Any] = {}

        # Chip database used to look up selected_chip's ecu_resources; None means
        # the shared database over the packaged data/chips directory
        self.chip_database = None

        # Last EcuResourceReport from diagnose_ecu_resources() (None until run)
        self.ecu_resource_report = None

        # {name, resource_version, checksum} of the chip data the project uses,
        # saved in the project file; set when the chip is saved into or updated
        # in the project (see record_chip_data)
        self.chip_data_record = None

        # Directory table of a format 8 project (see project_paths); None means the
        # legacy directory names (ConfigValue/, templates/, generateCode/, Def/plugins/)
        self.directories: Optional[ProjectDirectories] = None

        # Format 8 module packages integration
        self.module_libraries: List[LibraryRef] = []  # List of available module libraries
        self.module_entries: Dict[str, ModuleEntry] = {}  # Active modules keyed by name
        self.packages: Dict[str, "ModulePackage"] = {}  # Module package of each module, by name
        self.package_drifts: Dict[str, Any] = {}  # R4 package_record drifts detected on open
        self.last_merge_results: Dict[str, Any] = {}  # Latest MergeResult per module for reporting
        # Format 8: raw variant_overrides of modules that failed to load, kept so a
        # save writes them back unchanged
        self.unloaded_variant_overrides: Dict[str, Any] = {}

        # Format 8 baseline layer: the accepted baseline of each module this session knows
        # (Base' after an accepted merge, the base of an add-module), by module name. This
        # is what the value origins and the Pre lock read; a module without an entry has no
        # baseline of its own (format ≤7, or an entry that never loaded).
        self.baselines: Dict[str, ModuleBaseline] = {}
        self._pending_baseline_deletes: Set[str] = set()

        # Lightweight read-only index of non-ECUC AUTOSAR ARXML models under system/
        self.external_models: ExternalModelIndex = ExternalModelIndex()

    def add_module_from_package(self, pkg: "ModulePackage", lib_index: int,
                                persist: bool = True, confirm=None,
                                reconcile: bool = True,
                                init_baseline: bool = True,
                                instance_name: Optional[str] = None) -> ConfigurationManager:
        """Add the module provided by ``pkg`` (from ``module_libraries[lib_index]``).

        Parses the package's definition file for ``selected_chip``, adds the module and
        registers it in ``module_entries`` and ``packages``.  An entry already present
        (a project being loaded, or a module re-added after a failed load) keeps its
        configuration path and baseline fields.

        Two cases, because the module may already have values:

        - **A new module** (no ``config/<M>.arxml``): Base' is composed from the package and
          becomes Active (D8: Rec included), and — with ``persist`` — the snapshot is
          written immediately (unless ``init_baseline=False``, e.g., Integration Wizard
          ``skip`` strategy, which adds the module without Pre/Rec baseline).
        - **A configuration file exists** (re-add after ``remove_module``, a project being
          loaded): the file is Active, and Base' is reconciled into it exactly as on load —
          Base is the snapshot on disk when there still is one, the merge needs ``confirm``
          (``None`` rejects), and nothing is written until the next save. Writing Base'
          directly here would destroy the Base the user accepted and only force the Pre
          deviations on the next open.

        Args:
            pkg: The module package.
            lib_index: Index of the library that provided ``pkg``.
            persist: Write a new module's baseline snapshot at once (the add-module case).
                A load passes False so the saved Base survives until the merge has seen it.
            confirm: ``(preview_text, MergeResult) -> bool`` for the merge of an existing
                configuration; ``None`` rejects.
            reconcile: Whether an existing configuration is merged with Base' here. The
                project load passes False: it reconciles every module itself, once, in
                :meth:`reconcile_baseline` — so the add path must not do it a second time.
            init_baseline: Whether a brand-new module (without existing config on disk)
                adopts the package's Pre/Rec baseline as its initial Active configuration.

        Raises:
            PackageError / PackageConflictError: the package has no unique definition file
            ValueError: the existing configuration file cannot be loaded; the project is
                left as it was before the call. A baseline failure is reported separately:
                the module stays loaded, without a baseline, and the project continues.
        """
        def_file = pkg.definition_file(self.selected_chip)
        parser = EcucDefParser()
        parser.set_selector_values(_chip_selector_values(self))
        module_def = parser.parse_module_def_file(def_file)
        name = instance_name or module_def.short_name
        stashed = self.unloaded_variant_overrides.get(name)
        manager = self.add_module(module_def, def_file, instance_name=name)

        entry = self.module_entries.get(name)
        new_entry = entry is None
        if new_entry:
            config_rel = project_paths.config_file(self, name)
            try:
                config_rel = config_rel.relative_to(project_paths.project_root(self))
            except ValueError:
                pass
        if new_entry:
            pkg_record = {}
            if self.format_version >= 8:
                from . import eb_import
                pkg_record = eb_import.package_record(pkg)
            entry = ModuleEntry(
                name=name,
                definition=pkg.manifest.definition,
                library=lib_index,
                config_path=config_rel.as_posix(),
                package_record=pkg_record,
            )

        config_loaded = False
        stale_other_variant_disk = False
        if entry.config_path and self.path:
            config_path = Path(entry.config_path)
            if not config_path.is_absolute():
                config_path = project_paths.project_root(self) / config_path
            if config_path.is_file():
                if new_entry and self._is_stale_other_variant_config_file(
                    config_path, name, pkg.manifest.definition
                ):
                    # Removing a module leaves config/<M>.arxml on disk; adding a different
                    # implementation variant later must ignore that stale other-variant file.
                    stale_other_variant_disk = True
                else:
                    try:
                        manager.load_configuration(config_path)
                    except Exception as exc:  # noqa: BLE001 - roll back, then report
                        self._rollback_added_module(name, stashed)
                        raise ValueError(
                            f"Failed to load configuration {entry.config_path}: {exc}") from exc
                    config_loaded = True
                    if stashed is not None:
                        # load_configuration replaces the configuration object
                        manager.configuration.variant_overrides = stashed

        if new_entry:
            self.module_entries[name] = entry
        else:
            entry.definition = pkg.manifest.definition
            entry.library = lib_index
            if self.format_version >= 8 and not entry.package_record:
                from . import eb_import
                entry.package_record = eb_import.package_record(pkg)
        self.packages[name] = pkg

        if self.format_version < 8:
            return manager

        if config_loaded:
            if not reconcile:
                return manager          # the project load reconciles, once, after this call
            # An existing Active: merge Base' into it, never replace its Base
            if new_entry:
                # The entry was created by this call (re-add after a removal): the snapshot
                # on disk is still the Base the user accepted, unless it belongs to another
                # vendor variant left behind by remove_module().
                snap_path = baseline_session.base_snapshot_path(self, name)
                if self._is_stale_other_variant_config_file(
                    snap_path, name, pkg.manifest.definition
                ):
                    entry.base_hash = None
                    if self.path is not None:
                        self._pending_baseline_deletes.add(name)
                else:
                    entry.base_hash = _snapshot_hash(snap_path)
            try:
                self.reconcile_baseline(manager, entry, pkg, confirm)
            except Exception as exc:  # noqa: BLE001 - one module's baseline must not abort the project
                self.baselines.pop(name, None)
                manager.baseline_error = str(exc)
                _log_warning("基线合并失败，模块按无基线处理：%s（%s）", name, exc)
            return manager

        if not init_baseline:
            self.baselines.pop(name, None)
            if stale_other_variant_disk and self.path is not None:
                self._pending_baseline_deletes.add(name)
            return manager

        # A new module: Active = Base' (D8), snapshot written at once
        try:
            baseline = baseline_session.compute_new_base(
                pkg, self.selected_chip, manager.module_def, name)
            if baseline.has_layers:
                baseline_session.adopt_base(manager, baseline.base_config)
                if persist:
                    entry.base_hash = baseline_session.write_baseline(self, name, baseline)
                else:
                    baseline.dirty = True
                self.baselines[name] = baseline
                self._pending_baseline_deletes.discard(name)
            else:
                self.baselines.pop(name, None)
                entry.base_hash = None
                snap_path = baseline_session.base_snapshot_path(self, name)
                if (
                    stale_other_variant_disk
                    or self._is_stale_other_variant_config_file(
                        snap_path, name, pkg.manifest.definition
                    )
                ) and self.path is not None:
                    self._pending_baseline_deletes.add(name)
        except Exception as exc:  # noqa: BLE001 - same rollback as a failed config load
            self._rollback_added_module(name, stashed)
            raise ValueError(
                f"Failed to initialise the baseline of {name}: {exc}") from exc
        return manager

    @staticmethod
    def _is_stale_other_variant_config_file(
        arxml_path: Path, module_name: str, target_definition: str
    ) -> bool:
        """Return True when ``arxml_path`` only contains blocks of another vendor variant."""
        if not arxml_path.is_file():
            return False
        norm_target = (target_definition or "").rstrip("/")
        std_ref = f"/AUTOSAR/EcucDefs/{module_name}" if module_name else ""
        if (
            not module_name
            or not norm_target
            or norm_target == std_ref
            or norm_target.startswith("/__STUB__/")
        ):
            return False
        from . import eb_import

        try:
            configs = eb_import.module_configs_in(arxml_path)
        except Exception:
            return False
        matching = [
            (sn, (dref or "").rstrip("/"))
            for sn, dref in configs
            if sn == module_name or (dref and dref.rstrip("/").rsplit("/", 1)[-1] == module_name)
        ]
        if not matching:
            return False
        return not any(
            eb_import.epc_names_definition(dref, norm_target) for _sn, dref in matching
        )

    def _rollback_added_module(self, name: str, stashed: Any) -> None:
        """Undo the parts of ``add_module_from_package`` done before it failed."""
        self.module_managers.pop(name, None)
        self.module_defs.pop(name, None)
        self.baselines.pop(name, None)
        if stashed is not None:
            self.unloaded_variant_overrides[name] = stashed

    def add_custom_module_from_file(
        self,
        def_file: Path,
        pre_files: Optional[List[Path]] = None,
        rec_files: Optional[List[Path]] = None,
        confirm=None,
        persist: bool = True,
        discover_companion_files: bool = True,
    ) -> ConfigurationManager:
        """Package a standalone custom module definition into ``modules/custom/`` and load it.

        Saved Format 8 projects keep modules self-contained inside source-partitioned
        libraries so EB/DaVinci re-imports cannot clobber engineer-defined modules.
        Definition, Pre, and Rec files are unified under ``config/`` alongside ``module.json``.
        """
        if self.format_version < 8 or self.path is None:
            raise ValueError("add_custom_module_from_file requires a saved Format 8 project")

        def_src = Path(def_file).resolve()
        if not def_src.is_file():
            raise FileNotFoundError(f"Module definition file not found: {def_src}")

        from lxml import etree
        from .davinci_importer import SipMerger
        from .packages.errors import PackageConflictError, PackageError
        from .packages.manifest import load_manifest, write_manifest
        from .packages.types import ModuleManifest, PackageFile
        from .packages.value_index import index_value_collections, load_value_collection

        parser = EcucDefParser()
        parser.set_selector_values(_chip_selector_values(self))
        module_def = parser.parse_module_def_file(def_src)
        module_name = module_def.short_name

        raw_def = (module_def.ar_path or module_def.definition_ref or f"/{module_name}").strip()
        def_ar_path = raw_def if raw_def.startswith("/") else f"/{raw_def}"
        norm_def_ar_path = def_ar_path.rstrip("/")
        std_ref = f"/AUTOSAR/EcucDefs/{module_name}"

        custom_root = project_paths.module_source_dir(self, project_paths.MODULE_SOURCE_CUSTOM)
        custom_root.mkdir(parents=True, exist_ok=True)
        pkg_dir: Optional[Path] = None
        for sub in sorted(custom_root.iterdir(), key=lambda p: p.name):
            if not sub.is_dir() or not (sub / "module.json").is_file():
                continue
            try:
                existing_manifest = load_manifest(sub)
            except (PackageError, OSError, ValueError, KeyError):
                continue
            if (
                existing_manifest.module == module_name
                and (existing_manifest.definition or "").rstrip("/") == norm_def_ar_path
            ):
                pkg_dir = sub
                break

        if pkg_dir is None:
            default_dir = custom_root / module_name
            if not default_dir.exists() or not (default_dir / "module.json").is_file():
                pkg_dir = default_dir
            else:
                from .davinci_importer import SipScanner

                existing_names = {p.name for p in custom_root.iterdir() if p.is_dir()}
                dir_name = SipScanner._package_dir_name_for_def(
                    module_name, def_ar_path, existing_names
                )
                pkg_dir = custom_root / dir_name

        config_dir = pkg_dir / "config"
        config_dir.mkdir(parents=True, exist_ok=True)

        pkg_files: List[PackageFile] = []
        source_files: List[str] = [def_src.as_posix()]
        used_names: set = set()

        def _copy_into_config(src: Path, preferred_stem: str) -> str:
            src_resolved = Path(src).resolve()
            if not src_resolved.is_file():
                raise FileNotFoundError(f"Module file not found: {src_resolved}")
            suffix = src_resolved.suffix or ".arxml"
            candidate = f"{preferred_stem}{suffix}"
            counter = 2
            while candidate in used_names:
                candidate = f"{preferred_stem}_{counter}{suffix}"
                counter += 1
            used_names.add(candidate)
            dst = config_dir / candidate
            if src_resolved != dst.resolve():
                shutil.copy2(src_resolved, dst)
            return f"config/{candidate}"

        def _parse_arxml_root(arxml_path: Path):
            xml_parser = etree.XMLParser(resolve_entities=False, no_network=True)
            return etree.parse(str(arxml_path), xml_parser).getroot()

        def _collect_impl_refs(arxml_path: Path) -> Tuple[Set[str], Set[str]]:
            found_pre: Set[str] = set()
            found_rec: Set[str] = set()
            try:
                root = _parse_arxml_root(arxml_path)
            except (etree.XMLSyntaxError, OSError, ValueError):
                return found_pre, found_rec
            for elem in root.iter():
                if not isinstance(elem.tag, str) or SipMerger._local(elem.tag) != "BSW-IMPLEMENTATION":
                    continue
                vsmd_refs = SipMerger._impl_vsmd_refs(elem)
                if vsmd_refs:
                    matches_def = any(
                        r == norm_def_ar_path
                        or r == std_ref
                        or (norm_def_ar_path == std_ref and r.rsplit("/", 1)[-1] == module_name)
                        for r in vsmd_refs
                    )
                    if not matches_def:
                        continue
                elif SipMerger._impl_module_name(elem) != module_name:
                    continue
                for child in elem.iter():
                    if not isinstance(child.tag, str) or not child.text:
                        continue
                    c_tag = SipMerger._local(child.tag)
                    norm_ref = child.text.strip().rstrip("/")
                    if not norm_ref:
                        continue
                    if c_tag == "PRECONFIGURED-CONFIGURATION-REF":
                        found_pre.add(norm_ref)
                    elif c_tag == "RECOMMENDED-CONFIGURATION-REF":
                        found_rec.add(norm_ref)
            return found_pre, found_rec

        def _collection_belongs(cfg) -> bool:
            if cfg.definition_ref:
                dref = cfg.definition_ref.strip().rstrip("/")
                return (
                    dref == norm_def_ar_path
                    or dref == std_ref
                    or (norm_def_ar_path == std_ref and dref.rsplit("/", 1)[-1] == module_name)
                )
            return cfg.short_name == module_name or cfg.short_name.startswith(f"{module_name}_")

        def _sibling_has_module_def(arxml_path: Path) -> bool:
            try:
                root = _parse_arxml_root(arxml_path)
            except (etree.XMLSyntaxError, OSError, ValueError):
                return True
            return any(
                isinstance(elem.tag, str) and SipMerger._local(elem.tag) == "ECUC-MODULE-DEF"
                for elem in root.iter()
            )

        def_rel = _copy_into_config(def_src, module_name)
        pkg_files.append(PackageFile(path=def_rel))

        pre_paths: List[str] = []
        rec_paths: List[str] = []
        pre_refs: Set[str] = set()
        rec_refs: Set[str] = set()
        embedded_matched: Dict[str, List[Any]] = {}

        if def_src.suffix.lower() == ".arxml":
            pre_refs, rec_refs = _collect_impl_refs(pkg_dir / def_rel)
            try:
                def_collections = index_value_collections(pkg_dir / def_rel)
            except (etree.XMLSyntaxError, OSError, ValueError):
                def_collections = {}
            embedded_matched = {
                ar_path: cfgs
                for ar_path, cfgs in def_collections.items()
                if any(_collection_belongs(c) for c in cfgs)
            }

        sib_matched_by_file: Dict[Path, Dict[str, List[Any]]] = {}
        if (
            discover_companion_files
            and pre_files is None
            and rec_files is None
            and def_src.suffix.lower() == ".arxml"
        ):
            for sib in sorted(def_src.parent.glob("*.arxml"), key=lambda p: p.name):
                try:
                    sib_resolved = sib.resolve()
                except OSError:
                    continue
                if not sib_resolved.is_file() or sib_resolved == def_src:
                    continue
                if _sibling_has_module_def(sib_resolved):
                    continue
                try:
                    sib_collections = index_value_collections(sib_resolved)
                except (etree.XMLSyntaxError, OSError, ValueError):
                    continue
                matched = {
                    ar_path: cfgs
                    for ar_path, cfgs in sib_collections.items()
                    if any(_collection_belongs(c) for c in cfgs)
                }
                if matched:
                    s_pre, s_rec = _collect_impl_refs(sib_resolved)
                    pre_refs.update(s_pre)
                    rec_refs.update(s_rec)
                    sib_matched_by_file[sib_resolved] = matched

        all_candidate_ars: Set[str] = set(embedded_matched) | {
            ar_path for matched in sib_matched_by_file.values() for ar_path in matched
        }
        has_auth_pre = any(ar_path in pre_refs for ar_path in all_candidate_ars)
        has_auth_rec = any(ar_path in rec_refs for ar_path in all_candidate_ars)

        def _classify_collection(ar_path: str, cfgs: List[Any]) -> Optional[str]:
            if ar_path in pre_refs:
                return "pre"
            if ar_path in rec_refs:
                return "rec"
            inferred = SipMerger._infer_value_collection_role(cfgs[0].short_name)
            if inferred == "pre" and not has_auth_pre:
                return "pre"
            if inferred == "rec" and not has_auth_rec:
                return "rec"
            return None

        for ar_path, cfgs in sorted(embedded_matched.items()):
            role = _classify_collection(ar_path, cfgs)
            if role == "pre":
                pre_paths.append(ar_path)
            elif role == "rec":
                rec_paths.append(ar_path)

        ar_to_sibs: Dict[str, List[Tuple[Path, str]]] = {}
        for sib_path, matched in sib_matched_by_file.items():
            for ar_path, cfgs in matched.items():
                role = _classify_collection(ar_path, cfgs)
                if role in ("pre", "rec"):
                    ar_to_sibs.setdefault(ar_path, []).append((sib_path, role))

        accepted_sib_roles: Dict[Path, Set[str]] = {}
        accepted_sib_ars: Dict[Path, List[Tuple[str, str]]] = {}
        for ar_path, entries in sorted(ar_to_sibs.items()):
            if len(entries) > 1:
                try:
                    load_value_collection([p for p, _ in entries], ar_path)
                except PackageConflictError as exc:
                    if ar_path in pre_refs or ar_path in rec_refs:
                        raise
                    _log_warning("跳过冲突的伴随配置文件 %s：%s", ar_path, exc)
                    continue
            for sib_path, role in entries:
                accepted_sib_roles.setdefault(sib_path, set()).add(role)
                accepted_sib_ars.setdefault(sib_path, []).append((ar_path, role))

        for sib_path in sorted(accepted_sib_roles, key=lambda p: p.name):
            roles = accepted_sib_roles[sib_path]
            if roles == {"pre", "rec"}:
                stem = f"{module_name}_PreRec"
            elif "pre" in roles:
                stem = f"{module_name}_Pre"
            else:
                stem = f"{module_name}_Rec"
            rel = _copy_into_config(sib_path, stem)
            pkg_files.append(PackageFile(path=rel))
            source_files.append(sib_path.as_posix())
            for ar_path, role in accepted_sib_ars[sib_path]:
                if role == "pre":
                    pre_paths.append(ar_path)
                else:
                    rec_paths.append(ar_path)

        def _ingest_explicit_files(file_list: Optional[List[Path]], default_role: str) -> None:
            stem_base = f"{module_name}_{'Pre' if default_role == 'pre' else 'Rec'}"
            for idx, vfile in enumerate(file_list or ()):
                stem = stem_base if idx == 0 else f"{stem_base}_{idx + 1}"
                rel = _copy_into_config(Path(vfile), stem)
                pkg_files.append(PackageFile(path=rel))
                source_files.append(Path(vfile).resolve().as_posix())
                cols = index_value_collections(pkg_dir / rel)
                matched = {
                    ar_path: cfgs
                    for ar_path, cfgs in cols.items()
                    if any(_collection_belongs(c) for c in cfgs)
                }
                effective = matched if matched else cols
                inferred_roles = {
                    SipMerger._infer_value_collection_role(cfgs[0].short_name)
                    for cfgs in effective.values()
                }
                is_mixed = "pre" in inferred_roles and "rec" in inferred_roles
                for ar_path, cfgs in effective.items():
                    if ar_path in pre_refs:
                        target_role = "pre"
                    elif ar_path in rec_refs:
                        target_role = "rec"
                    elif is_mixed:
                        target_role = (
                            SipMerger._infer_value_collection_role(cfgs[0].short_name)
                            or default_role
                        )
                    else:
                        target_role = default_role
                    if target_role == "pre":
                        pre_paths.append(ar_path)
                    else:
                        rec_paths.append(ar_path)

        _ingest_explicit_files(pre_files, "pre")
        _ingest_explicit_files(rec_files, "rec")

        manifest = ModuleManifest(
            module=module_name,
            definition=def_ar_path,
            files=pkg_files,
            pre=sorted(set(pre_paths)),
            rec=sorted(set(rec_paths)),
            origin={
                "source": project_paths.MODULE_SOURCE_CUSTOM,
                "source_files": sorted(set(source_files)),
            },
        )
        write_manifest(pkg_dir, manifest)

        custom_lib_ref = LibraryRef(
            path=project_paths.module_source_rel(self, project_paths.MODULE_SOURCE_CUSTOM),
            kind="package",
            exclude=[],
        )
        lib_index = self.ensure_module_library(custom_lib_ref)
        lib_ref = self.module_libraries[lib_index]
        if lib_ref.exclude:
            lib_ref.exclude = [item for item in lib_ref.exclude if item not in (module_name, pkg_dir.name)]

        manager = self.add_module_from_package(
            ModulePackage(pkg_dir, manifest),
            lib_index,
            persist=persist,
            confirm=confirm,
        )
        self.module_provenance[module_name] = {
            "origin": project_paths.MODULE_SOURCE_CUSTOM,
            "source_file": def_src.as_posix(),
        }
        return manager

    _MISSING = object()

    def reconcile_baseline(self, manager: ConfigurationManager, entry: "ModuleEntry",
                           pkg: "ModulePackage", confirm=None) -> Optional["MergeResult"]:
        """Recompute Base' of ``entry``'s module and merge it into Active (design §6.5 ④).

        The saved Base comes from the snapshot and its layers file; ``entry.base_hash``
        decides whether the snapshot is still the one the project recorded. The merge is
        applied only when ``confirm`` accepts it (``None`` rejects), and Base' then becomes
        the module's baseline for this session — ``dirty`` asks :meth:`save_project` to write
        it out. A rejected merge leaves Active, the snapshot and the remembered baseline as
        they were, so the next open prompts again.

        A package that contributes no Rec or Pre layer has no baseline to reconcile: the
        module keeps the one it was loaded with (if any) and nothing is prompted.

        Returns:
            The merge result, or ``None`` when the module has no baseline at all.
        """
        if self.format_version < 8:
            return None
        name = entry.name
        new = baseline_session.compute_new_base(pkg, self.selected_chip, manager.module_def, name)
        if not new.has_layers:
            return None

        old = self.baselines.get(name)
        if (old is None or not old.dirty or old.base_config is None or old.layers_untrusted):
            old = baseline_session.load_baseline(self, name, entry.base_hash)
        unlocked = set(entry.pre_unlocked)
        result, applied = baseline_session.reconcile(
            manager, old.base_config, new, unlocked, confirm, module_name=name)
        if applied:
            from . import eb_import
            new.dirty = True                       # written by the next save
            self.baselines[name] = new
            self._pending_baseline_deletes.discard(name)
            entry.package_record = eb_import.package_record(pkg)
        elif old.base_config is None and not result.has_changes:
            # A project with no snapshot whose active values already agree with Base' (a
            # migrated project, a first open): Base' becomes the snapshot on the next save,
            # so the values Active holds get a base to be compared with from then on. A
            # merge that had something to change and was rejected writes nothing.
            new.dirty = True
            self.baselines[name] = new
            self._pending_baseline_deletes.discard(name)
        elif old.layers_untrusted and not result.items:
            # The snapshot verified but its layers could not be trusted (a half-written
            # update, a legacy file) and the merge is completely empty: nothing to adopt,
            # nothing to report, so healing is not a change the user has to confirm. Only
            # the layers are rewritten, against the snapshot already on disk — rewriting the
            # snapshot as Base' would delete every key only Base has, and with it the
            # REMOVED_IN_BASE warning the user still has to act on.
            #
            # A merge with report-only items (REMOVED_IN_BASE, KEPT_USER) therefore keeps
            # the pair untrusted and the Pre lock off until the user acts on that report:
            # the warning recurs on every open, so the state is visible, not lost. Healing
            # it silently would trade the warning for a quiet snapshot rewrite.
            new.dirty = False
            new = baseline_session.heal_layers(new)
            self.baselines[name] = new
        else:
            # Unchanged, rejected or no confirm: Base, its layers and the snapshot stay as
            # they are. ``old`` still carries Base's layers (and Base' when it has no
            # snapshot), which is what the origins and the Pre lock read.
            self.baselines[name] = old
        self.last_merge_results[name] = result
        return result

    def snapshot_module(self, name: str) -> Dict[str, Any]:
        """Everything the project keeps for module ``name`` (any part may be absent),
        for restoring it with restore_module() after remove_module()."""
        return {
            "name": name,
            "manager": self.module_managers.get(name),
            "def_path": self.module_defs.get(name),
            "entry": self.module_entries.get(name),
            "package": self.packages.get(name),
            "overrides": self.unloaded_variant_overrides.get(name, self._MISSING),
            "baseline": self.baselines.get(name, self._MISSING),
            "provenance": self.module_provenance.get(name, self._MISSING),
            "last_merge_result": self.last_merge_results.get(name, self._MISSING),
            "pending_baseline_delete": name in self._pending_baseline_deletes,
        }

    def restore_module(self, snapshot: Dict[str, Any]) -> None:
        """Put back what snapshot_module() captured (parts that were absent stay absent)."""
        name = snapshot["name"]
        if snapshot["manager"] is not None:
            self.module_managers[name] = snapshot["manager"]
        else:
            self.module_managers.pop(name, None)
        if snapshot["def_path"] is not None:
            self.module_defs[name] = snapshot["def_path"]
        else:
            self.module_defs.pop(name, None)
        if snapshot["entry"] is not None:
            self.module_entries[name] = snapshot["entry"]
        else:
            self.module_entries.pop(name, None)
        if snapshot["package"] is not None:
            self.packages[name] = snapshot["package"]
        else:
            self.packages.pop(name, None)
        if snapshot["overrides"] is not self._MISSING:
            self.unloaded_variant_overrides[name] = snapshot["overrides"]
        else:
            self.unloaded_variant_overrides.pop(name, None)
        if snapshot.get("baseline", self._MISSING) is not self._MISSING:
            self.baselines[name] = snapshot["baseline"]
        else:
            self.baselines.pop(name, None)
        if snapshot.get("provenance", self._MISSING) is not self._MISSING:
            self.module_provenance[name] = snapshot["provenance"]
        else:
            self.module_provenance.pop(name, None)
        if snapshot.get("last_merge_result", self._MISSING) is not self._MISSING:
            self.last_merge_results[name] = snapshot["last_merge_result"]
        else:
            self.last_merge_results.pop(name, None)
        if "pending_baseline_delete" in snapshot:
            if snapshot["pending_baseline_delete"]:
                self._pending_baseline_deletes.add(name)
            else:
                self._pending_baseline_deletes.discard(name)

    @staticmethod
    def _relative_pkg_dir(proj_root: Path, lib_ref: LibraryRef, pkg_root: Path) -> str:
        """Return ``pkg_root`` relative to ``lib_ref`` (POSIX), falling back to dir name."""
        lib_root = Path(lib_ref.path)
        if not lib_root.is_absolute():
            lib_root = Path(os.path.normpath(proj_root / lib_root))
        try:
            return pkg_root.resolve().relative_to(lib_root.resolve()).as_posix()
        except ValueError:
            try:
                return pkg_root.relative_to(lib_root).as_posix()
            except ValueError:
                return pkg_root.name

    def _capture_module_replace_backup(self, module_name: str) -> Dict[str, Any]:
        """Capture in-memory state and on-disk config/baseline files for rollback on replace."""
        snapshot = self.snapshot_module(module_name)
        files: Dict[Path, Optional[bytes]] = {}
        if self.path is not None:
            for fpath in (
                project_paths.config_file(self, module_name),
                baseline_session.base_snapshot_path(self, module_name),
                baseline_session.base_layers_path(self, module_name),
            ):
                files[fpath] = fpath.read_bytes() if fpath.is_file() else None
        library_excludes = [(lib, list(lib.exclude)) for lib in self.module_libraries]
        return {"snapshot": snapshot, "files": files, "library_excludes": library_excludes}

    def _restore_module_replace_backup(self, backup: Optional[Dict[str, Any]]) -> None:
        """Restore a module and its on-disk files captured by ``_capture_module_replace_backup``."""
        if backup is None:
            return
        for fpath, content in backup["files"].items():
            if content is None:
                fpath.unlink(missing_ok=True)
            else:
                fpath.parent.mkdir(parents=True, exist_ok=True)
                fpath.write_bytes(content)
        for lib, saved_exclude in backup.get("library_excludes", ()):
            lib.exclude = list(saved_exclude)
        self.restore_module(backup["snapshot"])

    def _purge_module_for_replace(self, module_name: str) -> None:
        """Remove an existing module and its on-disk config/baseline before replacing it."""
        self.remove_module(module_name, archive=False)
        self.module_provenance.pop(module_name, None)
        if self.path is not None:
            project_paths.config_file(self, module_name).unlink(missing_ok=True)
            baseline_session.base_snapshot_path(self, module_name).unlink(missing_ok=True)
            baseline_session.base_layers_path(self, module_name).unlink(missing_ok=True)

    def ensure_module_library(self, lib_ref: LibraryRef) -> int:
        """Return the index of ``lib_ref`` in ``self.module_libraries``, appending if new."""
        for idx, existing in enumerate(self.module_libraries):
            if existing.path == lib_ref.path and existing.kind == lib_ref.kind:
                existing.exclude = sorted(set(existing.exclude) | set(lib_ref.exclude))
                return idx
        self.module_libraries.append(lib_ref)
        return len(self.module_libraries) - 1

    def deduplicate_library_definitions(self) -> None:
        """Ensure active module owners are un-excluded and exclude duplicates from other libraries.

        Step A removes each active module's own package directory from its owning
        ``entry.library``'s ``exclude`` list (so switching conflict winners during a re-merge
        never leaves the new winner hidden).
        Step B excludes duplicate package directories in non-owning libraries when multiple
        libraries provide the same ``definition`` path, so reloading never hits PackageConflictError.
        """
        if self.format_version < 8 or self.path is None or not self.module_libraries:
            return
        proj_root = project_paths.project_root(self)

        # Step A: un-exclude winning packages in their owning library
        for entry in self.module_entries.values():
            if not (0 <= entry.library < len(self.module_libraries)):
                continue
            pkg = self.packages.get(entry.name)
            if pkg is None:
                continue
            owner_ref = self.module_libraries[entry.library]
            owner_rel = self._relative_pkg_dir(proj_root, owner_ref, pkg.root)
            if owner_rel and owner_rel in owner_ref.exclude:
                owner_ref.exclude = [e for e in owner_ref.exclude if e != owner_rel]

        if len(self.module_libraries) < 2:
            return

        # Step B: exclude losing duplicate definitions from non-owning libraries
        scanned = scan_libraries(self)
        providers_by_def: Dict[str, List[Tuple[int, ModulePackage]]] = {}
        for lib_idx, pkgs in scanned:
            for pkg in pkgs:
                providers_by_def.setdefault(pkg.manifest.definition, []).append((lib_idx, pkg))

        for entry in self.module_entries.values():
            if not entry.definition:
                continue
            matches = providers_by_def.get(entry.definition, [])
            if len(matches) <= 1 or not any(idx == entry.library for idx, _ in matches):
                continue
            for idx, pkg in matches:
                if idx == entry.library:
                    continue
                lib_ref = self.module_libraries[idx]
                rel = self._relative_pkg_dir(proj_root, lib_ref, pkg.root)
                if rel:
                    lib_ref.exclude = sorted(set(lib_ref.exclude) | {rel})

    def discover_available_chips(self) -> List[str]:
        """Scan project for available chip .properties files.
        
        Looks in Def/plugins/*/resource/*.properties (and format 8 module packages'
        resource directories) for chip definition files.
        Returns list of chip names (derived from filename).
        """
        if not self.path:
            return []

        import logging
        from .hardware.tresos_properties_parser import parse_chip_name

        logger = logging.getLogger(__name__)

        def _extract_chip_name(props_file: Path) -> str:
            identity = parse_chip_name(props_file.stem)
            if not identity.model:
                logger.warning("Unknown chip identity in resource %s", props_file)
                return ""
            return identity.name

        chips = []
        def_dir = project_paths.resolve(self, "legacy_plugins")
        if def_dir.exists():
            # Look for resource/*.properties files
            for props_file in def_dir.rglob("resource/*.properties"):
                chips.append(_extract_chip_name(props_file))

        if self.format_version >= 8:
            from . import eb_import
            from .packages.library import _excluded_dirs

            proj_root = project_paths.project_root(self)
            seen_dirs = set()
            resource_dirs: List[Path] = []
            for pkg in self.packages.values():
                res_dir = pkg.resource_dir()
                if res_dir is not None and res_dir.resolve() not in seen_dirs:
                    seen_dirs.add(res_dir.resolve())
                    resource_dirs.append(res_dir)
            for _, pkgs in scan_libraries(self):
                for pkg in pkgs:
                    res_dir = pkg.resource_dir()
                    if res_dir is not None and res_dir.resolve() not in seen_dirs:
                        seen_dirs.add(res_dir.resolve())
                        resource_dirs.append(res_dir)
            for ref in getattr(self, "module_libraries", ()):
                if ref.kind != "eb-plugins":
                    continue
                lib_root = Path(ref.path)
                if not lib_root.is_absolute():
                    lib_root = proj_root / lib_root
                if not lib_root.is_dir():
                    continue
                excluded = _excluded_dirs(ref.exclude)
                try:
                    for child in sorted(lib_root.iterdir(), key=lambda p: p.as_posix()):
                        if child.name in excluded or not eb_import.is_resource_only_dir(child):
                            continue
                        res_dir = child / "resource"
                        if res_dir.resolve() not in seen_dirs:
                            seen_dirs.add(res_dir.resolve())
                            resource_dirs.append(res_dir)
                except OSError:
                    continue
            for res_dir in resource_dirs:
                for props_file in sorted(res_dir.glob("*.properties"), key=lambda p: p.name):
                    chips.append(_extract_chip_name(props_file))

        self.available_chips = sorted({chip for chip in chips if chip})
        return self.available_chips

    def apply_import_chip_identity(self, result) -> Optional[str]:
        """Apply a unique import identity without writing selectors or chip copies.

        Existing selections are an application boundary, never a tiebreaker.
        """
        import logging

        diagnostics = list(result.diagnostics)
        if self.selected_chip is not None:
            if result.chip is not None and result.chip.name != self.selected_chip:
                diagnostics.append(f"Source chip identity conflict: {result.chip.name}; "
                                   f"keeping selected chip {self.selected_chip}")
        elif result.status == "matched" and result.chip is not None:
            self.selected_chip = result.chip.name
            self.available_chips = sorted(set(self.available_chips) | {result.chip.name})
            self.load_ecu_resources()
        self.chip_identity_diagnostics = diagnostics
        for diagnostic in diagnostics:
            logging.getLogger(__name__).warning("Chip identity: %s", diagnostic)
        return self.selected_chip

    def load_ecu_resources(self) -> Dict[str, Any]:
        """Build ``self.ecu_resources`` for ecu:get() / ecu:list().

        Delegates to EcuResourceResolver: .properties files of the project and
        of the loaded module plugins (lower priority) merged with the selected
        chip's YAML ``ecu_resources`` (higher priority).  The whole dict is
        recomputed, so keys of a previously selected chip never linger.

        Returns:
            Flat dict mapping property keys (e.g. 'Adc.HwUnitId') to values.
        """
        from .hardware.ecu_resource_resolver import EcuResourceResolver
        from .parser.xdm_expression_resolver import apply_chip_expressions

        self.ecu_resources = EcuResourceResolver(self.chip_database).resolve(self)
        # Defaults, ranges and maximum counts written as chip expressions in the
        # loaded definitions follow the same resources as ecu:get()
        for manager in self.module_managers.values():
            module_def = getattr(manager, "module_def", None)
            if module_def is not None:
                apply_chip_expressions(module_def, self.ecu_resources)
        return self.ecu_resources

    # --- project-local chip definition (<project dir>/chips/<chip>.yaml) -------------

    @property
    def chip_store(self):
        """The project's chip directory, or None while the project has no location."""
        if not self.path:
            return None
        from .hardware.project_chip_store import ProjectChipStore

        path = Path(self.path)
        return ProjectChipStore(path.parent if path.suffix == ".dpa" else path)

    def _chip_library(self):
        from .hardware.chip_database import get_default_chip_database

        return self.chip_database or get_default_chip_database()

    def chip_source(self) -> str:
        """Where the selected chip's resources come from: 'project', 'library',
        'properties' (no chip YAML anywhere) or 'none' (no chip selected)."""
        from .hardware.ecu_resource_resolver import chip_for_project

        return chip_for_project(self, self.chip_database)[0]

    def adopt_selected_chip(self):
        """Save the selected chip as the project's own copy (chips/<chip>.yaml).

        The copy comes from the chip library; if the library does not have the
        chip, it is built from the project's resource .properties files.  Does
        nothing and returns the existing path when the project already has a copy.

        Raises:
            ValueError: no chip selected, project has no location, or no data to copy
        """
        import copy

        from .hardware.ecu_resource_resolver import chip_for_project, scan_properties
        from .hardware.project_chip_store import (
            SOURCE_LIBRARY, SOURCE_NONE, SOURCE_PROJECT, chip_from_properties,
        )

        store = self.chip_store
        if store is None:
            raise ValueError("The project has no location yet; save it first")
        source, chip = chip_for_project(self, self.chip_database)
        if source == SOURCE_NONE:
            raise ValueError("No chip is selected")
        if source == SOURCE_PROJECT:
            return store.path_for(self.selected_chip)
        if source == SOURCE_LIBRARY:
            new_chip = copy.deepcopy(chip)
        else:
            flat = scan_properties(self, resource_only=True)
            if not flat:
                raise ValueError(
                    f"No chip definition for {self.selected_chip} in the library and no "
                    f"resource .properties file in the project to build one from")
            new_chip = chip_from_properties(self.selected_chip, flat)
        path = store.save(new_chip)
        self.record_chip_data()
        self.load_ecu_resources()
        return path

    def record_chip_data(self):
        """Remember name, version and checksum of the chip data the project now uses."""
        from .hardware.chip_exporter import chip_checksum
        from .hardware.ecu_resource_resolver import chip_for_project

        chip = chip_for_project(self, self.chip_database)[1]
        self.chip_data_record = None if chip is None else {
            "name": chip.name,
            "resource_version": chip.resource_version,
            "checksum": chip_checksum(chip),
        }
        return self.chip_data_record

    def chip_data_findings(self):
        """Problems with the integrity of the chip data, as messages (empty when fine).

        Reports a project copy changed outside the designer or no longer matching
        the recorded checksum, a library chip that differs from the copy, and each
        entry the chip marks as still to fill in (待填写).
        """
        from .hardware.chip_exporter import chip_checksum
        from .hardware.chip_repair import to_fill_in_keys
        from .hardware.ecu_resource_resolver import chip_for_project
        from .hardware.project_chip_store import SOURCE_LIBRARY, SOURCE_PROJECT

        messages = []
        source, chip = chip_for_project(self, self.chip_database)
        if chip is None:
            return messages
        current = chip_checksum(chip)
        if source == SOURCE_PROJECT:
            record = self.chip_data_record or {}
            if record.get("name") not in (None, chip.name):
                record = {}     # describes another chip (saved before a chip switch was recorded)
            if chip.content_modified or (record.get("checksum") and record["checksum"] != current):
                messages.append(f"The project's chip data chips/{chip.name}.yaml was modified "
                                f"after it was saved into the project")
            library = self._chip_library().get_chip(chip.name)
            if library is not None and chip_checksum(library) != current:
                messages.append(f"The chip library has a different version of {chip.name} "
                                f"(Project Properties > Update from Library)")
        elif source == SOURCE_LIBRARY and chip.content_modified:
            messages.append(f"The chip library's {chip.name} was modified outside the chip designer")
        messages.extend(f"ECU resource '{key}' of chip {chip.name} is still to fill in (marked 待填写)"
                        for key in to_fill_in_keys(chip))
        return messages

    def chip_update_differences(self):
        """(lines, total) describing how the project's copy differs from the library's chip.

        Empty when the project has no copy or the library has no such chip.
        """
        from .hardware.project_chip_store import describe_differences

        store = self.chip_store
        if store is None or not self.selected_chip:
            return [], 0
        local = store.load(self.selected_chip)
        library = self._chip_library().get_chip(self.selected_chip)
        if local is None or library is None:
            return [], 0
        return describe_differences(local, library)

    def update_chip_from_library(self):
        """Replace the project's copy of the selected chip with the library's version.

        Raises:
            ValueError: no chip selected, no location, or the library lacks the chip
        """
        import copy

        store = self.chip_store
        if store is None:
            raise ValueError("The project has no location yet; save it first")
        if not self.selected_chip:
            raise ValueError("No chip is selected")
        library = self._chip_library().get_chip(self.selected_chip)
        if library is None:
            raise ValueError(f"The chip library has no chip {self.selected_chip}")
        path = store.save(copy.deepcopy(library))
        self.record_chip_data()
        self.load_ecu_resources()
        return path

    def chip_changed(self, confirm=None):
        """Call after ``selected_chip`` changed: keep the project's chips/ in step and recompute.

        A project that already keeps its chips in ``chips/`` gets the newly
        selected chip copied there from the library; a project without a
        ``chips/`` directory is left as it is (the user can adopt the chip
        explicitly).  The ECU resources are always recomputed from scratch.

        When ``confirm`` is provided on a format 8 project, each loaded module package
        reconciles its baseline so chip-conditional Pre/Rec files take effect immediately.
        """
        import copy

        store = self.chip_store
        if (self.selected_chip and store is not None and store.exists()
                and not store.has(self.selected_chip)):
            library = self._chip_library().get_chip(self.selected_chip)
            if library is not None:
                store.save(copy.deepcopy(library))
                self.record_chip_data()
        # The record describes the chip in use: a switch to a chip whose copy is already
        # in chips/ records it too (re-opening the same chip keeps the saved record)
        record = self.chip_data_record or {}
        if self.selected_chip and record.get("name") != self.selected_chip:
            self.record_chip_data()
        resources = self.load_ecu_resources()

        if self.format_version >= 8 and confirm is not None:
            for name in sorted(self.packages):
                pkg = self.packages[name]
                manager = self.module_managers.get(name)
                entry = self.module_entries.get(name)
                if manager is None or entry is None:
                    continue
                try:
                    self.reconcile_baseline(manager, entry, pkg, confirm=confirm)
                except Exception as exc:  # noqa: BLE001 - chip switch must not crash on one module
                    _log_warning("切换芯片时基线合并失败：%s（%s）", name, exc)

        return resources

    def apply_chip_selectors(self, modules=None):
        """Write the selected chip's declared selector values into the loaded modules.

        Only for an explicit chip selection by the user; opening or importing a
        project leaves the configuration as it is (see check_selectors).

        Args:
            modules: limit to these module names; None = every loaded module

        Returns:
            SelectorResult listing the values changed and the selectors not written
        """
        from .hardware.chip_selectors import apply_selectors
        from .hardware.ecu_resource_resolver import chip_for_project

        return apply_selectors(self, chip_for_project(self, self.chip_database)[1], modules)

    def chip_from_configuration(self) -> Optional[str]:
        """The chip whose declared selectors match the configuration (for a project
        without ``selected_chip``), or None when no single chip matches."""
        from .hardware.chip_selectors import chip_from_selectors
        from .hardware.ecu_resource_resolver import _project_dir
        from .hardware.project_chip_store import ProjectChipStore

        chips = {}
        library = self._chip_library()
        for name in library.list_chips():
            chip = library.get_chip(name)
            if chip is not None:
                chips[name] = chip
        project_dir = _project_dir(self)
        if project_dir is not None:
            store = ProjectChipStore(project_dir)
            for name in store.list_names():
                chip = store.load(name)
                if chip is not None:
                    chips[name] = chip
        return chip_from_selectors(self, [chips[n] for n in sorted(chips)])

    def diagnose_ecu_resources(self):
        """Report ecu:get()/ecu:list() keys the loaded modules need but the project lacks.

        Stores the EcuResourceReport in ``self.ecu_resource_report`` and returns it.
        Scans module xdm files and templates, so call it when modules or the chip
        change rather than before every generation.  Never raises.
        """
        from .hardware.ecu_resource_diagnostics import diagnose
        from .hardware.ecu_resource_resolver import other_chip_keys

        try:
            from .hardware.ecu_resource_diagnostics import check_selectors, pin_table_differences
            from .hardware.ecu_resource_resolver import chip_for_project

            previous = self.ecu_resource_report
            report = diagnose(self, self.ecu_resources,
                              other_chip_keys=other_chip_keys(self, self.chip_database),
                              log=False)
            chip = chip_for_project(self, self.chip_database)[1]
            report.consistency.extend(check_selectors(self, chip))
            if chip is not None:
                report.consistency.extend(pin_table_differences(chip))
            report.consistency.extend(self.chip_data_findings())
            # The same finding is not logged again on every reload
            if previous is None or previous.warning_lines() != report.warning_lines():
                from .hardware.ecu_resource_diagnostics import log_report
                log_report(report)
            self.ecu_resource_report = report
        except Exception:  # noqa: BLE001 - diagnostics must never break project loading
            import logging
            logging.getLogger(__name__).exception("ECU resource diagnosis failed")
            self.ecu_resource_report = None
        return self.ecu_resource_report

    def ensure_default_variant(self):
        """Ensure Default variant exists in project variants without creating a Default override layer."""
        for _name, manager in self.module_managers.items():
            config = manager.configuration
            config.variant_overrides.pop(DEFAULT_VARIANT, None)
        
        # Ensure Default is in variants list
        if DEFAULT_VARIANT not in self.variants:
            self.variants.insert(0, DEFAULT_VARIANT)
        
        # Set active variant to Default if not set
        if not self.active_variant:
            self.active_variant = DEFAULT_VARIANT

    def fold_default_overrides(self) -> List[Tuple[str, str, Any, Any]]:
        """Drop the "Default" variant's override layer: Default is the base configuration.

        Projects saved before this rule kept a copy of each edit made in the panel as a Default
        override, which the panel showed instead of the base value (the generator reads the base
        value).  The base value is kept.  Returns the overrides that differed from it, sorted, as
        (module, path, override, base); base is None where the base has no such value.
        """
        conflicts = []
        for module_name, manager in sorted(self.module_managers.items()):
            overrides = manager.configuration.variant_overrides.pop(DEFAULT_VARIANT, None)
            if not overrides:
                continue
            base = _base_values(manager.configuration)
            for path, value in sorted(overrides.items()):
                if path not in base or not _same_value(value, base[path]):
                    conflicts.append((module_name, path, value, base.get(path)))
        return conflicts
    
    def _copy_container_to_base(self, container, base_dict: dict):
        """Recursively copy container parameter values to Base dict"""
        for param_name, param_val in container.parameter_values.items():
            param_path = f"{container.get_path()}.{param_name}"
            base_dict[param_path] = param_val.value
        
        for sub in container.sub_containers:
            self._copy_container_to_base(sub, base_dict)
        
    def add_module(self, module_def: EcucModuleDef, def_path: Path, def_missing: bool = False,
                   instance_name: Optional[str] = None) -> ConfigurationManager:
        """Add a new module to the project"""
        key = instance_name or module_def.short_name
        if key in self.module_managers:
            raise ValueError(f"Module {key} already exists in project")

        manager = ConfigurationManager(module_def, project_context=self, def_missing=def_missing)
        self.module_managers[key] = manager
        self.module_defs[key] = def_path
        # Overrides kept from an earlier failed load of this module come back with it
        stashed = self.unloaded_variant_overrides.pop(key, None)
        if stashed is not None:
            manager.configuration.variant_overrides = stashed
        return manager
        
    def _archive_removed_module(self, module_name: str, archive_move: bool = False) -> Optional[Path]:
        """Archive a removed Format 8 module configuration under ``<history>/deleted/`` (W7)."""
        if self.format_version < 8 or not self.path:
            return None
        from datetime import datetime

        deleted_dir = project_paths.resolve(self, "history") / "deleted"
        stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        archive_path = deleted_dir / f"{module_name}_{stamp}.arxml"
        counter = 2
        while archive_path.exists():
            archive_path = deleted_dir / f"{module_name}_{stamp}-{counter}.arxml"
            counter += 1

        cfg_path = project_paths.config_file(self, module_name)
        if cfg_path.is_file():
            deleted_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cfg_path, archive_path)
            if archive_move:
                cfg_path.unlink(missing_ok=True)
            return archive_path

        mgr = self.module_managers.get(module_name)
        if mgr is not None and (mgr.configuration.containers or mgr.configuration.parameter_values):
            deleted_dir.mkdir(parents=True, exist_ok=True)
            mgr.save_configuration(archive_path)
            return archive_path

        return None

    def remove_module(self, module_name: str, archive_move: bool = False, archive: bool = True):
        """Remove a module from the project.

        In Format 8 projects, archives the configuration into
        ``<history>/deleted/<Module>_<timestamp>.arxml`` before removal when
        ``archive`` is True.

        Before deleting, scan all other loaded modules for references that
        resolve into the module being removed.  Such references would become
        dangling pointers, so we warn about them and null-out the target so
        downstream code generation/validation does not silently consume a
        stale pointer.
        """
        if archive:
            self._archive_removed_module(module_name, archive_move=archive_move)

        if module_name in self.module_managers:
            manager = self.module_managers[module_name]
            removed_containers = set()

            def collect(container):
                removed_containers.add(id(container))
                for sub in container.sub_containers:
                    collect(sub)

            for container in manager.configuration.containers:
                collect(container)

            def scan(container, owner_name):
                def handle(ref_value):
                    if ref_value.is_resolved and ref_value.target is not None:
                        is_proxy_for_removed = (
                            getattr(ref_value.target, "_is_module_root_proxy", False)
                            and getattr(ref_value.target, "module_name", None) == module_name
                        )
                        if id(ref_value.target) in removed_containers or is_proxy_for_removed:
                            print(f"  - Warning: reference in module '{owner_name}' "
                                  f"({container.get_path()}) targets removed module "
                                  f"'{module_name}' — clearing dangling pointer "
                                  f"('{ref_value.value_ref}')")
                            remove_reference_backlink(ref_value.target, ref_value)
                            ref_value.target = None
                for ref_value in container.reference_values.values():
                    handle(ref_value)
                for ref_list in container.multi_reference_values.values():
                    for ref_value in ref_list:
                        handle(ref_value)
                for sub in container.sub_containers:
                    scan(sub, owner_name)

            for other_name, other_mgr in self.module_managers.items():
                if other_mgr is manager:
                    continue
                for container in other_mgr.configuration.containers:
                    scan(container, other_name)

            del self.module_managers[module_name]
            del self.module_defs[module_name]

        # Format 8 bookkeeping: a removed module must not come back on reload, and its
        # baseline must not be written back as an orphan snapshot on save
        self.module_entries.pop(module_name, None)
        self.packages.pop(module_name, None)
        self.baselines.pop(module_name, None)
        self.unloaded_variant_overrides.pop(module_name, None)

    def list_deleted_archives(self, module_name: Optional[str] = None) -> List[Path]:
        """List deleted module archive files in ``<history>/deleted/`` (newest first)."""
        if not self.path:
            return []
        deleted_dir = project_paths.resolve(self, "history") / "deleted"
        if not deleted_dir.is_dir():
            return []
        items = [p for p in deleted_dir.glob("*.arxml") if p.is_file()]
        if module_name:
            items = [p for p in items if p.name.startswith(f"{module_name}_")]
        return sorted(items, key=lambda p: (p.stat().st_mtime, p.name), reverse=True)

    def restore_deleted_module(
        self,
        archive_path: Path,
        module_name: Optional[str] = None,
        confirm=None,
    ) -> ConfigurationManager:
        """Restore a previously deleted module from ``<history>/deleted/`` (W7)."""
        from . import eb_import

        archive_path = Path(archive_path)
        if not archive_path.is_file():
            raise FileNotFoundError(f"Deleted archive not found: {archive_path}")

        archived_configs = eb_import.module_configs_in(archive_path)
        archived_def_ref: Optional[str] = None
        if not module_name:
            if archived_configs:
                sn, archived_def_ref = archived_configs[0]
                if archived_def_ref:
                    module_name = archived_def_ref.rstrip("/").rsplit("/", 1)[-1]
                else:
                    module_name = sn
            else:
                import re
                m = re.match(r"^(.+?)_\d{8}T\d{6}(?:-\d+)?$", archive_path.stem)
                module_name = m.group(1) if m else archive_path.stem.rsplit("_", 1)[0]
        elif archived_configs:
            for sn, dref in archived_configs:
                dleaf = dref.rstrip("/").rsplit("/", 1)[-1] if dref else ""
                if dleaf == module_name or sn == module_name:
                    archived_def_ref = dref
                    break

        libraries = scan_libraries(self)
        std_ref = f"/AUTOSAR/EcucDefs/{module_name}" if module_name else ""
        norm_def_ref = archived_def_ref.rstrip("/") if archived_def_ref else ""
        has_specific_archived_def = bool(norm_def_ref and norm_def_ref != std_ref)

        match = None
        if has_specific_archived_def:
            try:
                match = find_package(libraries, norm_def_ref)
            except PackageError:
                match = None

        if match is None:
            candidates: List[Tuple[int, ModulePackage]] = []
            for idx, pkgs in libraries:
                for pkg in pkgs:
                    def_leaf = pkg.manifest.definition.rstrip("/").rsplit("/", 1)[-1]
                    if pkg.manifest.module == module_name or def_leaf == module_name:
                        candidates.append((idx, pkg))
            candidates.sort(key=lambda item: (item[1].manifest.definition, item[0]))
            if has_specific_archived_def:
                if candidates:
                    options = ", ".join(pkg.manifest.definition for _idx, pkg in candidates)
                    prefix = (
                        f"Ambiguous restore for '{module_name}'"
                        if len(candidates) > 1
                        else f"Cannot restore '{module_name}'"
                    )
                    raise ValueError(
                        f"{prefix} (definition '{norm_def_ref}' was not found); "
                        f"matching variant packages: {options}"
                    )
            elif len(candidates) == 1:
                match = candidates[0]
            elif len(candidates) > 1:
                options = ", ".join(pkg.manifest.definition for _idx, pkg in candidates)
                raise ValueError(
                    f"Ambiguous restore for '{module_name}' (definition '{norm_def_ref}' is not specific); "
                    f"matching variant packages: {options}"
                )

        if match is None:
            raise ValueError(f"No module package found for '{module_name}' in registered libraries")

        lib_index, pkg = match
        if pkg.manifest.module in self.module_managers:
            raise ValueError(
                f"Module '{pkg.manifest.module}' is already loaded in the project; "
                "remove it first before restoring an archive"
            )
        target_cfg = project_paths.config_file(self, pkg.manifest.module)
        prev_bytes = target_cfg.read_bytes() if target_cfg.is_file() else None
        target_cfg.parent.mkdir(parents=True, exist_ok=True)
        try:
            shutil.copy2(archive_path, target_cfg)
            return self.add_module_from_package(
                pkg, lib_index, persist=True, confirm=confirm, reconcile=True
            )
        except Exception:
            if prev_bytes is None:
                target_cfg.unlink(missing_ok=True)
            else:
                target_cfg.write_bytes(prev_bytes)
            raise

    def list_module_variant_packages(self, module_name: str) -> List[Tuple[int, ModulePackage]]:
        """List all available variant packages for ``module_name`` across registered libraries."""
        variants: List[Tuple[int, ModulePackage]] = []
        for idx, pkgs in scan_libraries(self):
            for pkg in pkgs:
                def_leaf = pkg.manifest.definition.rstrip("/").rsplit("/", 1)[-1]
                if pkg.manifest.module == module_name or def_leaf == module_name:
                    variants.append((idx, pkg))
        variants.sort(key=lambda item: (item[1].manifest.definition, item[0]))
        return variants

    def switch_module_variant(
        self,
        module_name: str,
        target_pkg: ModulePackage,
        target_lib_index: int,
        preview_only: bool = False,
        confirm=None,
    ) -> VariantSwitchPlan:
        """Preview and atomically switch an active module to another implementation variant package."""
        from . import eb_import
        from .parser.xdm_expression_resolver import apply_chip_expressions

        if module_name not in self.module_managers:
            raise ValueError(f"Module '{module_name}' is not loaded in project")

        old_mgr = self.module_managers[module_name]
        old_entry = self.module_entries.get(module_name)
        source_definition = (
            (old_entry.definition if old_entry is not None else None)
            or getattr(old_mgr.module_def, "ar_path", None)
            or getattr(old_mgr.module_def, "definition_ref", None)
            or old_mgr.configuration.definition_ref
            or ""
        )
        target_definition = target_pkg.manifest.definition

        def_file = target_pkg.definition_file(self.selected_chip)
        parser = EcucDefParser()
        parser.set_selector_values(_chip_selector_values(self))
        target_module_def = parser.parse_module_def_file(def_file)
        if self.ecu_resources:
            apply_chip_expressions(target_module_def, self.ecu_resources)
        effective_name = target_module_def.short_name

        temp_cfg = _clone_module_configuration(old_mgr.configuration)
        temp_mgr = ConfigurationManager(target_module_def, project_context=self)
        temp_mgr.configuration = temp_cfg
        for c in temp_cfg.containers:
            temp_mgr._update_counters_recursive(c)

        temp_mgr.repair_definition_refs()
        temp_mgr._cleanup_invalid_parameters()

        kept_containers: List[str] = []
        kept_parameters: List[str] = []
        kept_references: List[str] = []
        unknown_containers: List[str] = []
        unknown_parameters: List[str] = []
        unknown_references: List[str] = []
        missing_required_containers: List[str] = []
        missing_required_parameters: List[str] = []
        stale_variant_overrides: List[str] = []
        known_container_defs: Dict[str, Any] = {}
        short_name_container_defs: Dict[str, List[Any]] = {}

        baseline_result: Optional[MergeResult] = None
        baseline_has_changes = False
        baseline_preview = ""
        new_baseline: Optional[ModuleBaseline] = None
        if self.format_version >= 8:
            new_baseline = baseline_session.compute_new_base(
                target_pkg, self.selected_chip, target_module_def, effective_name
            )
            if new_baseline.has_layers:
                old_bl = self.baselines.get(module_name)
                old_hash = old_entry.base_hash if old_entry is not None else None
                if (
                    old_bl is None
                    or not old_bl.dirty
                    or old_bl.base_config is None
                    or old_bl.layers_untrusted
                ):
                    old_bl = baseline_session.load_baseline(self, module_name, old_hash)
                old_flat = (
                    None
                    if old_bl.base_config is None
                    else flatten(old_bl.base_config, effective_name)
                )
                unlocked = set(old_entry.pre_unlocked) if old_entry is not None else set()
                baseline_result = three_way_merge(
                    old_flat,
                    flatten(new_baseline.base_config, effective_name),
                    flatten(temp_cfg, effective_name),
                    new_baseline.layers,
                    unlocked,
                    pre_keys=new_baseline.pre_keys,
                )
                baseline_has_changes = baseline_result.has_changes
                baseline_preview = baseline_result.to_markdown(effective_name)

        def _baseline_provides(key: str) -> bool:
            if new_baseline is None:
                return False
            layer = new_baseline.layers.get(key)
            return layer in (Layer.PRE, Layer.REC, Layer.DERIVED)

        def _walk_container(c) -> None:
            c_path = c.get_path()
            c_def = temp_mgr.get_container_def(c.definition_ref)
            if c_def is None:
                unknown_containers.append(c_path)
                # _cleanup_invalid_parameters skips unknown containers; flag their
                # parameters explicitly while preserving values in parameter_values.
                for pname in sorted(c.parameter_values):
                    pval = c.parameter_values[pname]
                    c.unknown_parameters[pname] = pval
                    unknown_parameters.append(f"{c_path}.{pname}")
                for pname in sorted(c.multi_parameter_values):
                    plist = c.multi_parameter_values[pname]
                    c.unknown_parameters[pname] = plist
                    unknown_parameters.append(f"{c_path}.{pname}")
                for rname in sorted(set(c.reference_values) | set(c.multi_reference_values)):
                    unknown_references.append(f"{c_path}.{rname}")
            else:
                kept_containers.append(c_path)
                known_container_defs[c_path] = c_def
                short_name_container_defs.setdefault(c.short_name, []).append(c_def)
                for pname in sorted(c.parameter_values):
                    if pname in c_def.parameters:
                        kept_parameters.append(f"{c_path}.{pname}")
                    else:
                        unknown_parameters.append(f"{c_path}.{pname}")
                for pname in sorted(c.multi_parameter_values):
                    if pname in c_def.parameters:
                        kept_parameters.append(f"{c_path}.{pname}")
                    else:
                        unknown_parameters.append(f"{c_path}.{pname}")
                for rname in sorted(set(c.reference_values) | set(c.multi_reference_values)):
                    if rname in c_def.references:
                        kept_references.append(f"{c_path}.{rname}")
                    else:
                        unknown_references.append(f"{c_path}.{rname}")
                for pname, pdef in sorted(c_def.parameters.items()):
                    if pdef.lower_multiplicity > 0 and not c.has_parameter_value(pname):
                        key = f"P:{c_path}.{pname}"
                        if not _baseline_provides(key):
                            missing_required_parameters.append(f"{c_path}.{pname}")
                for sub_name, sub_def in sorted(c_def.sub_containers.items()):
                    if sub_def.lower_multiplicity > 0:
                        cnt = sum(
                            1
                            for sub in c.sub_containers
                            if defrefs.same_definition(sub.definition_ref, sub_def.definition_ref, effective_name)
                        )
                        if cnt < sub_def.lower_multiplicity:
                            missing_required_containers.append(f"{c_path}/{sub_name}")
            for sub in c.sub_containers:
                _walk_container(sub)

        for container in temp_cfg.containers:
            _walk_container(container)

        for top_name, top_def in sorted(target_module_def.containers.items()):
            if top_def.lower_multiplicity > 0:
                cnt = sum(
                    1
                    for c in temp_cfg.containers
                    if defrefs.same_definition(c.definition_ref, top_def.definition_ref, effective_name)
                )
                if cnt < top_def.lower_multiplicity:
                    missing_required_containers.append(f"/{effective_name}/{top_name}")

        unknown_container_set = set(unknown_containers)
        unknown_param_set = set(unknown_parameters)
        unknown_ref_set = set(unknown_references)
        for var_name, overrides in sorted((temp_cfg.variant_overrides or {}).items()):
            if not isinstance(overrides, dict):
                continue
            for ov_key in sorted(overrides):
                if "." not in ov_key:
                    continue
                prefix, leaf = ov_key.rsplit(".", 1)
                is_ref = leaf.startswith("ref:")
                member_name = leaf[4:] if is_ref else leaf
                base_member = re.sub(r"\[\d+\]$", "", member_name)
                is_stale = False
                if prefix in unknown_container_set:
                    is_stale = True
                elif is_ref and f"{prefix}.{base_member}" in unknown_ref_set:
                    is_stale = True
                elif not is_ref and f"{prefix}.{base_member}" in unknown_param_set:
                    is_stale = True
                elif prefix == f"/{effective_name}":
                    is_stale = is_ref or (base_member not in target_module_def.parameters)
                elif prefix in known_container_defs:
                    c_def = known_container_defs[prefix]
                    if is_ref:
                        is_stale = base_member not in c_def.references
                    else:
                        is_stale = base_member not in c_def.parameters
                elif prefix in short_name_container_defs:
                    c_defs = short_name_container_defs[prefix]
                    if is_ref:
                        is_stale = not any(base_member in d.references for d in c_defs)
                    else:
                        is_stale = not any(base_member in d.parameters for d in c_defs)
                else:
                    is_stale = True
                if is_stale:
                    stale_variant_overrides.append(f"[{var_name}] {ov_key}")

        plan = VariantSwitchPlan(
            module_name=module_name,
            source_definition=source_definition,
            target_definition=target_definition,
            applied=False,
            kept_containers=kept_containers,
            kept_parameters=kept_parameters,
            kept_references=kept_references,
            unknown_containers=unknown_containers,
            unknown_parameters=unknown_parameters,
            unknown_references=unknown_references,
            missing_required_containers=missing_required_containers,
            missing_required_parameters=missing_required_parameters,
            stale_variant_overrides=stale_variant_overrides,
            baseline_result=baseline_result,
            baseline_has_changes=baseline_has_changes,
            baseline_preview=baseline_preview,
        )

        if preview_only:
            return plan
        if confirm is not None:
            if not confirm(plan.to_markdown(), plan):
                return plan
        elif baseline_has_changes:
            return plan

        backup = self._capture_module_replace_backup(module_name)
        try:
            if (
                new_baseline is not None
                and new_baseline.has_layers
                and baseline_result is not None
                and baseline_result.has_changes
            ):
                baseline_session.apply_merge(
                    temp_cfg, target_module_def, new_baseline.base_config, baseline_result
                )

            temp_mgr.repair_definition_refs()
            temp_mgr._instance_counters.clear()
            for c in temp_cfg.containers:
                temp_mgr._update_counters_recursive(c)
            temp_cfg.is_modified = True

            self.module_managers[module_name] = temp_mgr
            self.module_defs[module_name] = def_file
            self.packages[module_name] = target_pkg

            cfg_rel = project_paths.config_file(self, module_name)
            if self.path is not None:
                try:
                    cfg_rel = cfg_rel.relative_to(project_paths.project_root(self))
                except ValueError:
                    pass
            pre_unlocked = (
                [
                    k
                    for k in old_entry.pre_unlocked
                    if new_baseline is None or k in new_baseline.pre_keys
                ]
                if old_entry is not None
                else []
            )
            new_entry = ModuleEntry(
                name=module_name,
                definition=target_definition,
                library=target_lib_index,
                config_path=old_entry.config_path if old_entry is not None else cfg_rel.as_posix(),
                pre_unlocked=pre_unlocked,
                package_record=eb_import.package_record(target_pkg) if self.format_version >= 8 else {},
                base_hash=old_entry.base_hash if old_entry is not None else None,
            )
            self.module_entries[module_name] = new_entry

            if self.format_version >= 8:
                if new_baseline is not None and new_baseline.has_layers:
                    new_baseline.dirty = True
                    self.baselines[module_name] = new_baseline
                    self._pending_baseline_deletes.discard(module_name)
                    if baseline_result is not None:
                        self.last_merge_results[module_name] = baseline_result
                else:
                    self.baselines.pop(module_name, None)
                    self.last_merge_results.pop(module_name, None)
                    new_entry.base_hash = None
                    # Defer disk snapshot deletion until save_project() so unsaved switches stay revertible
                    if self.path is not None:
                        self._pending_baseline_deletes.add(module_name)

            self.deduplicate_library_definitions()
            if (
                self.ecu_resources
                or self.selected_chip
                or self.path is not None
                or target_pkg.resource_dir() is not None
            ):
                self.load_ecu_resources()
            self.resolve_all_references(force=True)
            self.build_reverse_reference_index()
            self.is_modified = True
        except Exception:
            self._restore_module_replace_backup(backup)
            raise

        plan.applied = True
        return plan

    def upgrade_to_v8(self, confirm=None) -> Dict[str, Any]:
        """Upgrade a format <= 7 project structure in-place to Format 8 (W8)."""
        from . import eb_import

        if self.format_version >= 8:
            raise ValueError("Project is already at format version 8")
        if not self.path:
            raise ValueError("Project must be saved with a .dpa path before upgrading")

        proj_root = project_paths.project_root(self)
        self.format_version = 8
        self.directories = project_paths.ProjectDirectories.default_v8()

        for key in ("config", "base", "templates", "gen", "chips", "integration", "system", "history", "modules"):
            project_paths.resolve(self, key).mkdir(parents=True, exist_ok=True)

        # Register Def/plugins if present and not yet registered
        plugins_dir = project_paths.legacy_plugins_dir(proj_root)
        if plugins_dir.is_dir():
            rel_plugins = project_paths.dirs(self).legacy_plugins
            if not any(lib.path == rel_plugins for lib in self.module_libraries):
                try:
                    exclude = sorted(eb_import.survey_plugins(plugins_dir).exclude)
                except Exception:
                    exclude = []
                self.module_libraries.append(
                    LibraryRef(path=rel_plugins, kind="eb-plugins", exclude=exclude)
                )

        upgraded_modules: List[str] = []
        libraries = scan_libraries(self)
        for mod_name, mgr in sorted(self.module_managers.items()):
            cfg_path = project_paths.config_file(self, mod_name)
            cfg_path.parent.mkdir(parents=True, exist_ok=True)
            mgr.save_configuration(cfg_path)
            try:
                cfg_rel = cfg_path.relative_to(proj_root).as_posix()
            except ValueError:
                cfg_rel = cfg_path.as_posix()

            hit = None
            def_path = self.module_defs.get(mod_name)
            if def_path is not None:
                hit = ensure_package_for_path(self, def_path)
                if hit is not None:
                    libraries = scan_libraries(self)
            def_ar_current = (
                getattr(mgr.module_def, "ar_path", None)
                or getattr(mgr.module_def, "definition_ref", None)
                or ""
            ).rstrip("/")
            std_ref = f"/AUTOSAR/EcucDefs/{mod_name}"
            has_specific_current = bool(
                def_ar_current
                and def_ar_current != std_ref
                and not def_ar_current.startswith("/__STUB__/")
            )
            if hit is None and has_specific_current:
                try:
                    hit = find_package(libraries, def_ar_current)
                except PackageError:
                    hit = None
            if hit is None:
                candidates = []
                for idx, pkgs in libraries:
                    for pkg in pkgs:
                        def_leaf = pkg.manifest.definition.rstrip("/").rsplit("/", 1)[-1]
                        if pkg.manifest.module == mod_name or def_leaf == mod_name:
                            candidates.append((idx, pkg))
                candidates.sort(key=lambda item: (item[1].manifest.definition, item[0]))
                if has_specific_current:
                    if candidates:
                        _log_warning(
                            "升级模块 %s 到 Format 8 时未找到匹配定义 '%s' 的模块包，跳过包绑定（可用变体：%s）",
                            mod_name,
                            def_ar_current,
                            ", ".join(p.manifest.definition for _, p in candidates),
                        )
                elif len(candidates) == 1:
                    hit = candidates[0]
                elif len(candidates) > 1:
                    _log_warning(
                        "升级模块 %s 到 Format 8 时存在多个候选包且定义路径 '%s' 不明确，跳过包绑定：%s",
                        mod_name,
                        def_ar_current or std_ref,
                        ", ".join(p.manifest.definition for _, p in candidates),
                    )

            if hit is not None:
                lib_idx, pkg = hit
                self.packages[mod_name] = pkg
                entry = ModuleEntry(
                    name=mod_name,
                    definition=pkg.manifest.definition,
                    library=lib_idx,
                    config_path=cfg_rel,
                    package_record=eb_import.package_record(pkg),
                )
                self.module_entries[mod_name] = entry
                try:
                    self.reconcile_baseline(mgr, entry, pkg, confirm)
                except Exception as exc:
                    self.baselines.pop(mod_name, None)
                    mgr.baseline_error = str(exc)
            else:
                def_ar = (
                    getattr(mgr.module_def, "ar_path", None)
                    or getattr(mgr.module_def, "definition_ref", None)
                    or f"/AUTOSAR/EcucDefs/{mod_name}"
                )
                self.module_entries[mod_name] = ModuleEntry(
                    name=mod_name,
                    definition=def_ar,
                    library=0,
                    config_path=cfg_rel,
                    package_record={},
                )
            upgraded_modules.append(mod_name)

        self.is_modified = True
        return {
            "upgraded_modules": upgraded_modules,
            "libraries": len(self.module_libraries),
            "format_version": 8,
        }
    def find_references_to_module(self, module_name: str) -> List[tuple]:
        """Find all references in other modules pointing to this module."""
        references = []
        target_manager = self.module_managers.get(module_name)
        if not target_manager:
            return references

        target_containers = set()
        def collect_containers(container):
            target_containers.add(id(container))
            for sub in container.sub_containers:
                collect_containers(sub)

        for container in target_manager.configuration.containers:
            collect_containers(container)

        target_cfg_short_name = getattr(target_manager.configuration, "short_name", None)

        def scan_container(container, src_module, path):
            for ref_name, ref_val in container.reference_values.items():
                if (
                    (ref_val.is_resolved and ref_val.target is not None and id(ref_val.target) in target_containers)
                    or ecuc_ref_targets_module(ref_val, module_name, target_cfg_short_name)
                ):
                    references.append((src_module, path, ref_name))

            for ref_name, ref_list in container.multi_reference_values.items():
                for ref_val in ref_list:
                    if (
                        (ref_val.is_resolved and ref_val.target is not None and id(ref_val.target) in target_containers)
                        or ecuc_ref_targets_module(ref_val, module_name, target_cfg_short_name)
                    ):
                        references.append((src_module, f"{path}/{ref_name}[{ref_val.index}]", ref_name))

            for sub in container.sub_containers:
                scan_container(sub, src_module, sub.get_path())

        for other_name, other_mgr in self.module_managers.items():
            if other_name == module_name:
                continue
            for container in other_mgr.configuration.containers:
                scan_container(container, other_name, container.get_path())

        return references

    def get_manager(self, module_name: str) -> Optional[ConfigurationManager]:
        return self.module_managers.get(module_name)
        
    def get_all_managers(self) -> List[ConfigurationManager]:
        return list(self.module_managers.values())
    
    def get_instance_by_path(self, path: str) -> Optional['EcucContainerValue']:
        """Get container instance by its full path from any module.

        EMF-style global resolver: enables cross-module reference resolution.
        Supports multiple path formats:
        - Module-aware paths: /Adc/AdcConfigSet
        - DaVinci ECU role paths (single or double prefix): /ActiveEcuC/Os/OsTask_0, /ActiveEcuC/ActiveEcuC/Os/OsTask_0
        - Legacy /Config paths: /Config/AdcConfigSet
        - EB Tresos paths: /Adc_Config/Adc/AdcConfigSet (config file prefix)
        """
        from .model.configuration_model import EcucContainerValue

        norm = normalize_ecuc_path(path)
        if not norm:
            return None

        def _find_manager(name: str):
            if not name:
                return None
            if name in self.module_managers:
                return name, self.module_managers[name]
            for mod_key, mgr in self.module_managers.items():
                cfg = getattr(mgr, "configuration", None)
                cfg_sn = getattr(cfg, "short_name", None)
                if isinstance(cfg_sn, str) and cfg_sn == name:
                    return mod_key, mgr
            return None

        def _lookup_in_manager(mgr, candidate_parts: List[str]) -> Optional[EcucContainerValue]:
            cfg = mgr.configuration
            cand_path = "/" + "/".join(candidate_parts)
            instance = cfg.get_instance_by_path(cand_path)
            if instance is not None:
                return instance
            cfg_sn = getattr(cfg, "short_name", None)
            if isinstance(cfg_sn, str) and cfg_sn and len(candidate_parts) >= 2 and candidate_parts[0] != cfg_sn:
                alt_path = f"/{cfg_sn}/" + "/".join(candidate_parts[1:])
                return cfg.get_instance_by_path(alt_path)
            return None

        # 1. Direct exact / ActiveEcuC match across loaded modules
        for manager in self.module_managers.values():
            instance = manager.configuration.get_instance_by_path(norm)
            if instance is not None:
                return instance

        stripped = strip_active_ecuc_prefix(norm)
        sparts = stripped.split('/')  # ['', seg1, ...]

        # 2. Direct module match after stripping /ActiveEcuC (e.g. /ActiveEcuC/Com/ComConfig/...)
        if len(sparts) >= 3:
            hit = _find_manager(sparts[1])
            if hit is not None:
                instance = _lookup_in_manager(hit[1], sparts[1:])
                if instance is not None:
                    return instance

        # 3. Fallback for legacy /Config/ paths
        if norm.startswith("/Config/"):
            suffix = norm[8:]  # Remove "/Config/"
            for module_name, manager in self.module_managers.items():
                alt_path = f"/{module_name}/{suffix}"
                instance = manager.configuration.get_instance_by_path(alt_path)
                if instance is not None:
                    return instance
                cfg_sn = getattr(manager.configuration, "short_name", None)
                if isinstance(cfg_sn, str) and cfg_sn and cfg_sn != module_name:
                    instance = manager.configuration.get_instance_by_path(f"/{cfg_sn}/{suffix}")
                    if instance is not None:
                        return instance
                instance = manager.configuration.get_instance_by_path(f"/{suffix}")
                if instance is not None:
                    return instance

        # 4. Fallback for EB Tresos / package-prefixed paths: /<Prefix>/<Module>/<Container>...
        if len(sparts) >= 4:
            prefix = sparts[1]
            module_name = sparts[2]

            if prefix.endswith('_Config') or prefix.endswith('_Values'):
                suffix_path = '/' + '/'.join(sparts[2:])
                for manager in self.module_managers.values():
                    instance = _lookup_in_manager(manager, sparts[2:])
                    if instance is not None:
                        return instance
                    instance = manager.configuration.get_instance_by_path(suffix_path)
                    if instance is not None:
                        return instance

            hit = _find_manager(module_name)
            if hit is not None:
                instance = _lookup_in_manager(hit[1], sparts[2:])
                if instance is not None:
                    return instance

        # 5. Module configuration root references: /ActiveEcuC/<Mod>, /ActiveEcuC/ActiveEcuC/<Mod>, or /<Mod>/<Mod>
        if is_active_ecuc_path(norm) and len(sparts) == 2:
            mod_name = sparts[1]
            hit = _find_manager(mod_name)
            if hit is not None:
                target_key, mgr = hit
                config = mgr.configuration
                proxy = EcucContainerValue(
                    short_name=mod_name,
                    definition_ref=config.definition_ref,
                )
                proxy.module_name = target_key
                proxy.module_config = config
                proxy._is_module_root_proxy = True
                return proxy

        if len(sparts) == 3:
            module_key = sparts[1]
            config_name = sparts[2]
            hit = _find_manager(module_key)
            if hit is not None:
                target_key, mgr = hit
                config = mgr.configuration
                cfg_sn = getattr(config, "short_name", None)
                if cfg_sn == config_name or target_key == config_name:
                    proxy = EcucContainerValue(
                        short_name=config_name,
                        definition_ref=config.definition_ref,
                    )
                    proxy.module_name = target_key
                    proxy.module_config = config
                    proxy._is_module_root_proxy = True
                    return proxy

        return None

    
    def resolve_all_references(self, force: bool = False) -> tuple:
        """Resolve all cross-module references in all loaded configurations
        
        EMF-style reference resolution: converts string paths to object pointers
        across all modules in the project.
        
        Returns:
            Tuple of (total_resolved, total_errors)
        """
        total_resolved = 0
        total_errors = 0
        
        for manager in self.module_managers.values():
            resolved, errors = manager.configuration.resolve_references(
                self.get_instance_by_path, force=force
            )
            total_resolved += resolved
            total_errors += errors
        
        return total_resolved, total_errors

    def index_package_implementations(self) -> int:
        """Register BSW-IMPLEMENTATION paths from loaded module packages into external_models."""
        added = 0
        for mod_name, pkg in sorted((self.packages or {}).items()):
            pkg_root = Path(pkg.root)
            manifest_file = pkg_root / "module.json"
            if not manifest_file.is_file():
                continue
            try:
                data = json.loads(manifest_file.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            origin = data.get("origin") or {}
            impl = origin.get("implementation") if isinstance(origin, dict) else None
            ar_path = (data.get("implementation_path") or (impl.get("ar_path") if isinstance(impl, dict) else "") or "").strip()
            source_label = f"packages/{pkg_root.name}/module.json"
            if ar_path:
                attrs: Dict[str, str] = {}
                if isinstance(impl, dict):
                    for key in ("sw_version", "ar_release_version", "vendor_id"):
                        val = impl.get(key)
                        if val is not None and str(val).strip():
                            attrs[key] = str(val).strip()
                if self.external_models.register_bsw_implementation(ar_path, source_label, attrs):
                    added += 1

            # A merged definition ARXML (e.g. Wdg.arxml) may carry multiple vendor
            # BSW-IMPLEMENTATION elements while module.json records only one path.
            pkg_module = data.get("module") or mod_name
            def_arxml = pkg_root / "config" / f"{pkg_module}.arxml"
            if def_arxml.is_file():
                try:
                    from lxml import etree as _etree
                    parser = _etree.XMLParser(resolve_entities=False, no_network=True)
                    root = _etree.parse(str(def_arxml), parser).getroot()
                    for elem in root.iter():
                        if not isinstance(elem.tag, str):
                            continue
                        if _etree.QName(elem).localname != "BSW-IMPLEMENTATION":
                            continue
                        parts = []
                        cur = elem
                        while cur is not None:
                            if isinstance(cur.tag, str):
                                local = _etree.QName(cur).localname
                                if local in ("BSW-IMPLEMENTATION", "AR-PACKAGE"):
                                    sn = next(
                                        (
                                            (ch.text or "").strip()
                                            for ch in cur
                                            if isinstance(ch.tag, str) and _etree.QName(ch).localname == "SHORT-NAME"
                                        ),
                                        "",
                                    )
                                    if sn:
                                        parts.append(sn)
                            cur = cur.getparent()
                        if parts:
                            full_path = "/" + "/".join(reversed(parts))
                            if self.external_models.register_bsw_implementation(
                                full_path, f"packages/{pkg_root.name}/config/{def_arxml.name}"
                            ):
                                added += 1
                except (OSError, ValueError):
                    continue
        return added

    def load_external_models(self) -> ExternalModelIndex:
        """Load non-ECUC AUTOSAR ARXML models archived under ``system/`` (read-only)."""
        if self.path is None:
            self.external_models = ExternalModelIndex()
            return self.external_models
        system_dir = project_paths.resolve(self, "system")
        if system_dir.is_dir():
            self.external_models = ExternalModelIndex.load_directory(system_dir)
        else:
            self.external_models = ExternalModelIndex()
        self.index_package_implementations()
        return self.external_models

    def get_external_element(self, path: str) -> Optional[ExternalModelElement]:
        """Look up a read-only external non-ECUC model element by AUTOSAR path."""
        return self.external_models.get(path)

    def list_external_elements(self, tag: Optional[str] = None) -> List[ExternalModelElement]:
        """List read-only external non-ECUC model elements, optionally filtered by tag."""
        if tag:
            return self.external_models.find_by_tag(tag)
        return self.external_models.all_elements()

    def resolve_foreign_reference(self, ref_or_path) -> Optional[ExternalModelElement]:
        """Resolve an EcucReferenceValue (or AUTOSAR path string) against ``external_models``."""
        path = ref_or_path.value_ref if hasattr(ref_or_path, "value_ref") else str(ref_or_path or "")
        return self.external_models.get(path)
    
    def get_all_resolution_errors(self) -> list:
        """Get all resolution errors across all modules
        
        Returns:
            List of ResolutionError objects for UI/AI display
        """
        all_errors = []
        for manager in self.module_managers.values():
            all_errors.extend(manager.configuration.get_resolution_errors())
        return all_errors
    
    def build_reverse_reference_index(self) -> int:
        """Build reverse reference index: populate 'referenced_by' on each container
        
        For each resolved reference, add the reference to the target's 'referenced_by' list.
        This enables queries like "who references this container?"
        
        Must be called AFTER resolve_all_references().
        
        Returns:
            Number of reverse references indexed
        """
        indexed_count = 0
        
        # First, clear all existing referenced_by lists to avoid stale entries
        def clear_referenced_by(container):
            container.referenced_by.clear()
            for sub in container.sub_containers:
                clear_referenced_by(sub)
        
        for manager in self.module_managers.values():
            for container in manager.configuration.containers:
                clear_referenced_by(container)
        
        # Now build fresh index
        def process_container(container):
            nonlocal indexed_count
            
            for ref_name, ref_value in container.reference_values.items():
                # Only process resolved references with valid target
                if ref_value.is_resolved and ref_value.target is not None:
                    # Add this reference to the target's referenced_by list by identity
                    if add_reference_backlink(ref_value.target, ref_value):
                        indexed_count += 1

            # Multi-valued references
            for ref_name, ref_list in container.multi_reference_values.items():
                for ref_value in ref_list:
                    if ref_value.is_resolved and ref_value.target is not None:
                        if add_reference_backlink(ref_value.target, ref_value):
                            indexed_count += 1

            # Recurse into sub-containers
            for sub in container.sub_containers:
                process_container(sub)
        
        # Process all containers in all modules
        for manager in self.module_managers.values():
            for container in manager.configuration.containers:
                process_container(container)
        
        return indexed_count

    def find_global_references_to(
        self,
        target_container: 'EcucContainerValue',
        *,
        ignore_ref_values: Optional[set] = None,
    ) -> List[tuple]:
        """Find all references pointing to a specific container across ALL modules
        
        Args:
            target_container: Container to search references for
            ignore_ref_values: Optional set of ``id(EcucReferenceValue)`` entries
                to exclude (used only for pre-existing dangling refs during undo).
            
        Returns:
            List of tuples (source_container, reference_name)
        """
        target_path = target_container.get_path()
        references = []
        
        from .rules.reference_rules import ReferenceIntegrityRule
        for manager in self.module_managers.values():
            refs = ReferenceIntegrityRule.find_references_to(
                target_container,
                manager.configuration,
                ignore_ref_values=ignore_ref_values,
            )
            references.extend(refs)
            
        return references



    def register_container_references(self, container: 'EcucContainerValue'):
        """Recursively register all references in a container tree to their targets' referenced_by list"""
        for ref_name, ref_value in container.reference_values.items():
            if ref_value.is_resolved and ref_value.target is not None:
                add_reference_backlink(ref_value.target, ref_value)

        for ref_name, ref_list in container.multi_reference_values.items():
            for ref_value in ref_list:
                if ref_value.is_resolved and ref_value.target is not None:
                    add_reference_backlink(ref_value.target, ref_value)

        for sub in container.sub_containers:
            self.register_container_references(sub)

    def unregister_container_references(self, container: 'EcucContainerValue'):
        """Recursively remove all references in a container tree from their targets' referenced_by list"""
        for ref_name, ref_value in container.reference_values.items():
            if ref_value.is_resolved and ref_value.target is not None:
                remove_reference_backlink(ref_value.target, ref_value)

        for ref_name, ref_list in container.multi_reference_values.items():
            for ref_value in ref_list:
                if ref_value.is_resolved and ref_value.target is not None:
                    remove_reference_backlink(ref_value.target, ref_value)

        for sub in container.sub_containers:
            self.unregister_container_references(sub)


class WorkspaceManager:
    """Manages the active project and workspace operations"""
    
    def __init__(self):
        self.current_project: Optional[WorkspaceProject] = None
        self.def_parser = EcucDefParser()
        # The report the last import_eb_project wrote (None before one, or when it
        # could not be written)
        self.last_import_report: Optional[Path] = None
        
    def create_project(self, name: str, path: Path, format_version: int = 8) -> WorkspaceProject:
        """Create a new empty project (format 8 by default; legacy projects use format 7)"""
        self.current_project = WorkspaceProject(name, path, format_version=format_version)
        # Format 8 projects get default directories
        if format_version == 8:
            self.current_project.directories = ProjectDirectories.default_v8()
        return self.current_project
        
    def close_project(self):
        """Close current project"""
        self.current_project = None

    def export_epc(self, output_dir: Path, module_name: Optional[str] = None,
                   skip: Optional[set] = None) -> List[Path]:
        """Export module configuration(s) as EB Tresos-compatible .epc files.

        Args:
            output_dir: Directory to write {Module}.epc files into
            module_name: Export only this module; None exports all modules
            skip: id() of configuration objects to leave out (items whose
                definition ENABLE condition is false; computed by the caller)

        Returns:
            List of written file paths (sorted by module name)
        """
        from .serializer.ecuc_serializer import EcucValueSerializer

        if not self.current_project:
            raise ValueError("No project loaded")

        managers = self.current_project.module_managers
        if module_name is not None:
            if module_name not in managers:
                raise ValueError(f"Module '{module_name}' not found in project")
            selected = {module_name: managers[module_name]}
        else:
            selected = managers

        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        serializer = EcucValueSerializer()
        written = []
        for name in sorted(selected):
            epc_path = output_dir / f"{name}.epc"
            serializer.export_epc(selected[name].configuration, epc_path, skip=skip)
            written.append(epc_path)
        return written
        
    def save_project(self):
        """Save current project to file (format 7 for legacy projects, format 8 for new)"""
        if not self.current_project or not self.current_project.path:
            return

        from datetime import datetime

        # Determine format version: use existing format or default to 8 for new projects
        format_version = getattr(self.current_project, 'format_version', 8)

        # Store eb_source_root relative to the project root when it lies
        # inside it (portability); keep absolute otherwise (link mode with an
        # external EB tree).
        eb_source_root_str = None
        if self.current_project.eb_source_root:
            eb_root = Path(self.current_project.eb_source_root)
            try:
                eb_source_root_str = str(eb_root.relative_to(self.current_project.path.parent))
            except ValueError:
                eb_source_root_str = str(eb_root)
            if format_version >= 8:
                # Format 8 stores every path POSIX-style (format 7 is left as it was)
                eb_source_root_str = eb_source_root_str.replace("\\", "/")

        project_dir = self.current_project.path.parent
        config_dir = project_paths.resolve(self.current_project, "config")
        config_dir.mkdir(parents=True, exist_ok=True)

        if format_version >= 8:
            # Format 8: new structure with directories, module_libraries, and module_entries
            data = self._save_project_v8(format_version, eb_source_root_str, project_dir, config_dir, datetime)
        else:
            # Format 7: legacy structure with def_path and provenance
            data = self._save_project_v7(eb_source_root_str, project_dir, config_dir, datetime)

        # Write project file
        with open(self.current_project.path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

        if getattr(self.current_project, "comm_matrix_baseline_dirty", False):
            from .communication.update_workflow import save_comm_matrix_baseline

            save_comm_matrix_baseline(self.current_project)

        # Copy EB templates (generate_PB) to project save directory.
        # Link mode never copies: templates/{Module} are symlinks into the
        # original EB tree, created at import time.
        # Format 8 never copies either: templates/<Module>/ is the user's overlay
        # and the package's own template dir is the fallback (design §6.6, P5) —
        # copying would silently overwrite the user's edits on every save.
        # Format <= 7 KEEPS copying (and so keeps overwriting edits): that is the
        # byte-identical legacy behaviour, deliberately left as it was.
        if (format_version < 8 and self.current_project.eb_source_root
                and self.current_project.import_mode == "copy"):
            self._copy_eb_templates(project_dir)

    def _save_project_v7(self, eb_source_root_str, project_dir: Path, config_dir: Path, datetime_module) -> Dict[str, Any]:
        """Save project in format 7 (legacy, with def_path and per-module provenance)."""
        data = {
            "format_version": 7,  # v7: import_mode + per-module provenance
            "tool_version": "1.0.0",
            "project_type": self.current_project.project_type.value,
            "name": self.current_project.name,
            "created": self.current_project.created_date,
            "last_modified": datetime_module.now().isoformat(),
            "author": getattr(self.current_project, 'author', ''),
            "description": getattr(self.current_project, 'description', ''),
            "version": getattr(self.current_project, 'version', '1.0.0'),
            "def_search_paths": [str(p) for p in self.current_project.def_search_paths],
            "variants": self.current_project.variants,
            "active_variant": self.current_project.active_variant,
            "dependency_rules": self.current_project.dependency_rules,
            "available_chips": self.current_project.available_chips,
            "selected_chip": self.current_project.selected_chip,
            "chip_data": self.current_project.chip_data_record or self.current_project.record_chip_data(),
            "eb_source_root": eb_source_root_str,
            "import_mode": self.current_project.import_mode,
            "chip_scan_dirs": list(self.current_project.chip_scan_dirs),
            "chip_scan_keywords": list(self.current_project.chip_scan_keywords),
            "memmap_source_dirs": list(self.current_project.memmap_source_dirs),
            "memmap_header_dirs": list(self.current_project.memmap_header_dirs),
            "memmap_linker_file": self.current_project.memmap_linker_file,
            "memmap_defines": dict(getattr(self.current_project, "memmap_defines", None) or {}),
            "rte_data_mappings": [dict(x) for x in getattr(self.current_project, "rte_data_mappings", [])],
            "rte_service_connectors": [dict(x) for x in getattr(self.current_project, "rte_service_connectors", [])],
            "rte_instance_params": [dict(x) for x in getattr(self.current_project, "rte_instance_params", [])],
            "rte_pb_variants": [dict(x) for x in getattr(self.current_project, "rte_pb_variants", [])],
            "modules": []
        }

        # Save each module (v7 format)
        for name, manager in self.current_project.module_managers.items():
            def_path = self.current_project.module_defs[name]
            config_path = project_paths.config_file(self.current_project, name)
            config_path.parent.mkdir(parents=True, exist_ok=True)
            relative_config_path = str(config_path.relative_to(project_dir))

            manager.save_configuration(config_path)

            try:
                save_def_path = str(def_path.relative_to(project_dir))
            except (ValueError, AttributeError):
                save_def_path = str(def_path)

            provenance = self.current_project.module_provenance.get(name, {})
            data["modules"].append({
                "name": name,
                "def_path": save_def_path,
                "config_path": relative_config_path,
                "variant_overrides": manager.configuration.variant_overrides,
                "origin": provenance.get("origin", "native"),
                "source_epc": provenance.get("source_epc"),
                "imported_at": provenance.get("imported_at"),
            })

        return data

    def _save_project_v8(self, format_version: int, eb_source_root_str, project_dir: Path, config_dir: Path, datetime_module) -> Dict[str, Any]:
        """Save project in format 8 (new structure with directories, libraries, and module_entries)."""
        # Ensure directories are set for format 8
        if self.current_project.directories is None:
            self.current_project.directories = ProjectDirectories.default_v8()

        data = {
            "format_version": format_version,
            "tool_version": "1.0.0",
            "project_type": self.current_project.project_type.value,
            "name": self.current_project.name,
            "created": self.current_project.created_date,
            "last_modified": datetime_module.now().isoformat(),
            "author": getattr(self.current_project, 'author', ''),
            "description": getattr(self.current_project, 'description', ''),
            "version": getattr(self.current_project, 'version', '1.0.0'),
            "def_search_paths": [str(p) for p in self.current_project.def_search_paths],
            "variants": self.current_project.variants,
            "active_variant": self.current_project.active_variant,
            "dependency_rules": self.current_project.dependency_rules,
            "available_chips": self.current_project.available_chips,
            "selected_chip": self.current_project.selected_chip,
            **({"derivative_uuid": self.current_project.derivative_uuid}
               if getattr(self.current_project, "derivative_uuid", None) else {}),
            **({"derivative_name": self.current_project.derivative_name}
               if getattr(self.current_project, "derivative_name", None) else {}),
            "chip_data": self.current_project.chip_data_record or self.current_project.record_chip_data(),
            "eb_source_root": eb_source_root_str,
            "import_mode": self.current_project.import_mode,
            "chip_scan_dirs": list(self.current_project.chip_scan_dirs),
            "chip_scan_keywords": list(self.current_project.chip_scan_keywords),
            "memmap_source_dirs": list(self.current_project.memmap_source_dirs),
            "memmap_header_dirs": list(self.current_project.memmap_header_dirs),
            "memmap_linker_file": self.current_project.memmap_linker_file,
            "memmap_defines": dict(getattr(self.current_project, "memmap_defines", None) or {}),
            "rte_data_mappings": [dict(x) for x in getattr(self.current_project, "rte_data_mappings", [])],
            "rte_service_connectors": [dict(x) for x in getattr(self.current_project, "rte_service_connectors", [])],
            "rte_instance_params": [dict(x) for x in getattr(self.current_project, "rte_instance_params", [])],
            "rte_pb_variants": [dict(x) for x in getattr(self.current_project, "rte_pb_variants", [])],
            # Format 8 fields
            "directories": self.current_project.directories.to_dict(),
            "module_libraries": [lib.to_dict() for lib in self.current_project.module_libraries],
            "modules": []
        }

        # Save each module (v8 format: module_entries), sorted by name for a
        # deterministic file.  Modules with a manager write their configuration;
        # entries without one (failed to load) are written back unchanged and their
        # configuration files are left untouched.
        project = self.current_project
        modules_out: Dict[str, Dict[str, Any]] = {}

        def _attach_provenance(mod_name: str, mod_dict: Dict[str, Any]) -> None:
            prov = project.module_provenance.get(mod_name, {})
            if not isinstance(prov, dict):
                return
            origin = prov.get("origin")
            if origin and origin != "native":
                mod_dict["origin"] = origin
            if prov.get("source_epc"):
                mod_dict["source_epc"] = prov["source_epc"]
            if prov.get("imported_at"):
                mod_dict["imported_at"] = prov["imported_at"]

        for name, manager in sorted(project.module_managers.items()):
            config_path = project_paths.config_file(project, name)
            config_path.parent.mkdir(parents=True, exist_ok=True)
            relative_config_path = self._to_posix_path(config_path, project_dir, inside_only=False)

            manager.save_configuration(config_path)

            # Create or use existing module entry
            if name in project.module_entries:
                entry = project.module_entries[name]
                entry.config_path = relative_config_path
            else:
                def_path_ar = (
                    getattr(manager.module_def, "ar_path", None)
                    or getattr(manager.module_def, "definition_ref", None)
                    or f"/AUTOSAR/EcucDefs/{name}"
                )
                entry = ModuleEntry(
                    name=name,
                    definition=def_path_ar,
                    library=0,
                    config_path=relative_config_path,
                    pre_unlocked=[],
                    package_record={},
                    base_hash=None,
                )

            module_data = entry.to_dict()
            module_data["variant_overrides"] = manager.configuration.variant_overrides
            _attach_provenance(name, module_data)
            modules_out[name] = module_data

        for name, entry in project.module_entries.items():
            if name not in modules_out:
                module_data = entry.to_dict()
                if name in project.unloaded_variant_overrides:
                    module_data["variant_overrides"] = project.unloaded_variant_overrides[name]
                _attach_provenance(name, module_data)
                modules_out[name] = module_data

        data["modules"] = [modules_out[name] for name in sorted(modules_out)]

        # Baseline snapshots the session accepted (a merge applied on load, a module added)
        # are written after the configuration files, so both describe the same state. A
        # clean baseline is already on disk and is left untouched. A baseline whose module
        # has no entry in the project file is skipped: writing it would leave a snapshot
        # whose hash nobody records.
        for name in sorted(project.baselines):
            baseline = project.baselines[name]
            entry = project.module_entries.get(name)
            if entry is None or name not in modules_out:
                _log_warning("基线没有对应的模块条目，跳过快照写入：%s", name)
                continue
            if baseline.layers_dirty and entry.base_hash is not None:
                # Heal an untrusted layers file against the snapshot already on disk: the
                # snapshot is not rewritten, so neither is ``base_hash``.
                try:
                    baseline_session.write_layers(
                        baseline_session.base_layers_path(project, name), baseline,
                        snapshot_hash=entry.base_hash)
                except OSError as exc:
                    _log_warning("基线层文件写入失败，保留原记录：%s（%s）", name, exc)
                    continue
                baseline.layers_dirty = False
            if not baseline.dirty or baseline.base_config is None:
                continue
            try:
                digest = baseline_session.write_baseline(project, name, baseline)
            except OSError as exc:
                # One unwritable snapshot must not cost the project file: the module keeps
                # the hash it had, its baseline stays dirty for the next save.
                _log_warning("基线快照写入失败，保留原记录：%s（%s）", name, exc)
                continue
            entry.base_hash = digest
            modules_out[name]["base_hash"] = digest
        for name in sorted(list(project._pending_baseline_deletes)):
            if name not in project.baselines:
                try:
                    baseline_session.base_snapshot_path(project, name).unlink(missing_ok=True)
                    baseline_session.base_layers_path(project, name).unlink(missing_ok=True)
                except OSError as exc:
                    _log_warning("旧基线快照清理失败：%s（%s）", name, exc)
                    continue
            project._pending_baseline_deletes.discard(name)
        return data

    def relocate_project(self, new_path: Path) -> None:
        """Move the current project's ``.dpa`` to ``new_path`` (the UI's first save of an
        imported project); the next :meth:`save_project` writes it there.

        Format ≤7 only changes the path, as before. A format 8 project also needs what the
        ``.dpa`` refers to relative to its directory, and those are *copied* (the old place
        is left as it was — it may be the EB tree):

        - a module library inside the project directory (``modules/``) is copied with its
          relative path unchanged; one outside it is rewritten as an absolute path, so it
          resolves from the new place;
        - the configuration files of entries that have no manager (failed modules: the
          save writes only loaded modules) and the baseline directory (snapshots and
          layers; their hashes are in ``.dpa``) are copied, so neither the values of a
          module that did not load nor the accepted Base are lost;
        - the project-owned directories that exist (``.history`` with the import report,
          the ``templates/`` overlay, ``chips/``, ``integration/``, ``system/``) are copied.

        Loaded modules' definition paths are re-pointed into the copied libraries.

        Raises:
            ValueError: no current project, or ``new_path`` lies inside a library
                directory that would be copied into itself.
            OSError: a copy failed (the project path is then left unchanged).
        """
        project = self.current_project
        if project is None or project.path is None:
            raise ValueError("No project loaded")
        new_path = Path(new_path)
        old_dir = project_paths.project_root(project)
        new_dir = new_path.parent
        if project.format_version < 8 or old_dir.resolve() == new_dir.resolve():
            project.path = new_path
            return

        copies: List[Tuple[Path, Path]] = []        # (source, destination) directories / files
        new_libraries: List[LibraryRef] = []
        for ref in project.module_libraries:
            src = Path(ref.path)
            if src.is_absolute():
                new_libraries.append(ref)
                continue
            src = (old_dir / src).resolve()
            try:
                src.relative_to(old_dir.resolve())
            except ValueError:
                # outside the project (``../EbPlugins``): keep pointing at it, absolutely
                new_libraries.append(LibraryRef(src.as_posix(), ref.kind, list(ref.exclude)))
                continue
            dst = new_dir / ref.path
            if src.is_dir():
                if new_dir.resolve() == src or src in new_dir.resolve().parents:
                    raise ValueError(f"新位置在模块库 {src.as_posix()} 之内，无法复制")
                copies.append((src, dst))
            new_libraries.append(LibraryRef(ref.path, ref.kind, list(ref.exclude)))

        base_dir = project_paths.resolve(project, "base")
        if base_dir.is_dir():
            copies.append((base_dir, new_dir / project_paths.dirs(project).base))
        # The other directories the project owns (reports, template overlay, chip and
        # integration data) come along too; gen/ is regenerated, config/ is written by
        # the save (and the base snapshots above).
        for key in ("history", "templates", "chips", "integration", "system"):
            src = project_paths.resolve(project, key)
            if src.is_dir():
                copies.append((src, new_dir / getattr(project_paths.dirs(project), key)))
        for name, entry in sorted(project.module_entries.items()):
            if name in project.module_managers or not entry.config_path:
                continue
            src = Path(entry.config_path)
            if not src.is_absolute():
                src = old_dir / src
                if src.is_file():
                    copies.append((src, new_dir / entry.config_path))

        for src, dst in copies:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                shutil.copytree(src, dst, dirs_exist_ok=True, symlinks=True)
            else:
                shutil.copy2(src, dst)

        old_libs = [Path(r.path) if Path(r.path).is_absolute() else (old_dir / r.path)
                    for r in project.module_libraries]
        project.module_libraries = new_libraries
        project.path = new_path
        # Definition files that were inside a copied library now come from the copy
        for name, def_path in list(project.module_defs.items()):
            for old_lib, ref in zip(old_libs, new_libraries):
                try:
                    rel = Path(def_path).resolve().relative_to(old_lib.resolve())
                except (ValueError, OSError):
                    continue
                new_lib = Path(ref.path) if Path(ref.path).is_absolute() else new_dir / ref.path
                project.module_defs[name] = new_lib / rel
                break
        for name, pkg in list(project.packages.items()):
            for old_lib, ref in zip(old_libs, new_libraries):
                try:
                    rel = pkg.root.resolve().relative_to(old_lib.resolve())
                except (ValueError, OSError):
                    continue
                new_lib = Path(ref.path) if Path(ref.path).is_absolute() else new_dir / ref.path
                project.packages[name] = ModulePackage(new_lib / rel, pkg.manifest)
                break

    def _to_posix_path(self, path: Path, project_dir: Path, inside_only: bool = False) -> str:
        """Convert path to POSIX string, relative if inside project, absolute if outside.

        Args:
            path: The path to convert.
            project_dir: The project root directory.
            inside_only: If True, always try to make relative; if False, use absolute for outside paths.

        Returns:
            POSIX-style path string with only forward slashes.
        """
        try:
            rel = path.relative_to(project_dir)
            return str(rel).replace("\\", "/")
        except ValueError:
            # Path is outside project directory
            if inside_only:
                return str(path).replace("\\", "/")
            else:
                return str(path.resolve()).replace("\\", "/")

    def _copy_eb_templates(self, project_dir: Path):
        """Copy EB Tresos generate_PB templates to project save directory

        For each loaded module, find the generate_PB directory from the EB plugin
        (derived from the module's def_path) and copy its contents to:
            {project_dir}/templates/{ModuleName}/

        The generator searches project_template_dir/{ModuleName}/ for templates,
        so this makes the EB templates available for code generation.
        """
        templates_dir = project_dir / project_paths.dirs(self.current_project).templates
        copied_count = 0

        for name, def_path in self.current_project.module_defs.items():
            # Derive EB plugin directory from def_path
            # def_path = .../Adc_THA6_AS440/config/Adc.xdm → plugin_dir = .../Adc_THA6_AS440
            plugin_dir = def_path.parent.parent

            # Look for generate_PB directory
            generate_pb_dir = plugin_dir / "generate_PB"
            if not generate_pb_dir.exists():
                continue

            # Target: templates/{ModuleName}/
            target_dir = templates_dir / name

            # Copy entire generate_PB contents to target
            # Use shutil.copytree with dirs_exist_ok=True to overwrite
            try:
                shutil.copytree(generate_pb_dir, target_dir, dirs_exist_ok=True)
                copied_count += 1
            except Exception as e:
                import logging
                logging.getLogger(__name__).warning(
                    "Failed to copy template directory %s -> %s: %s",
                    generate_pb_dir, target_dir, e, exc_info=True,
                )

    def _resolve_path(self, path_str: str, project_dir: Path) -> Path:
        """Robustly resolve paths that might be relative or absolute from another platform.

        The Windows-anchor guessing below is a LEGACY fallback only: projects
        saved with format v7 store all paths relative to the project root (and
        eb_source_root relative when inside it), so this code only triggers for
        old project files carrying absolute paths from another machine.
        """
        import re
        
        # 1. Normalize separators
        norm_str = path_str.replace('\\', '/')
        
        # 2. Check for Windows absolute path (e.g., C:/...) ON NON-WINDOWS
        # If it's a Windows-style absolute path but we are on a system where it's not absolute
        if re.match(r'^[a-zA-Z]:/', norm_str):
            parts = norm_str.split('/')
            
            # Try to resolve relative to current project root
            # Look for common anchor points: project name or standard BSW folders
            project_name = project_dir.name
            anchors = [project_name, 'Def', 'plugins', 'ConfigValue', 'autosar']
            
            for anchor in anchors:
                if anchor in parts:
                    idx = parts.index(anchor)
                    # For project_name, use everything AFTER it
                    # For others, use everything FROM it (inclusive)
                    rel_parts = parts[idx+1:] if anchor == project_name else parts[idx:]
                    potential_path = project_dir.joinpath(*rel_parts)
                    if potential_path.exists():
                        return potential_path
            
            # If no anchor found or file doesn't exist, just return it as a Path object
            # It will likely fail exists() check later, allowing it to be handled gracefully
            return Path(norm_str)
            
        # 3. Handle normal paths (both absolute and relative)
        p = Path(norm_str)
        if p.is_absolute():
            return p
        return project_dir / p

    def load_project(self, project_path: Path, confirm=None, confirm_package_change=None) -> tuple[WorkspaceProject, list]:
        """Load project from file (format ≤8)

        A format 8 project reconciles every module's baseline while loading (design §6.5,
        step ④): Base' is composed from the module package and merged into the saved
        configuration, and the merge is applied only when ``confirm(markdown, result)``
        returns True. Format ≤7 projects never reconcile. With ``confirm=None`` every merge
        is treated as rejected — nothing is written, and the results are only computed.

        Args:
            project_path: The ``.dpa`` file.
            confirm: Optional ``(preview_text, MergeResult) -> bool`` shown before a merge
                that changes Active.
            confirm_package_change: Optional ``(drifts: Dict[str, PackageDrift]) -> bool``
                shown when any module's ``package_record`` changed in its library.

        Returns:
            tuple: (project, failed_modules list)
            failed_modules: List of tuples (module_name, error_message)
        """
        with open(project_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Check format version (Current max version is 8)
        format_version = data.get("format_version", 0)
        if format_version > 8:
            raise ValueError(
                f"Unsupported project format version {format_version}. "
                f"Please upgrade the tool."
            )

        project_name = data.get("name", "Untitled")
        project = WorkspaceProject(project_name, project_path, format_version=format_version)
        
        # Store metadata
        from datetime import datetime
        from .config_manager import ProjectType

        project.created_date = data.get("created", datetime.now().isoformat())
        project.author = data.get("author", "")
        project.description = data.get("description", "")
        project.version = data.get("version", "1.0.0")

        # Load project type (new in format v2)
        project_type_str = data.get("project_type", "Vector DaVinci")
        for pt in ProjectType:
            if pt.value == project_type_str:
                project.project_type = pt
                break

        # Load def search paths
        project.def_search_paths = [Path(p) for p in data.get("def_search_paths", [])]

        # Load format 8 fields (directories, module_libraries)
        if format_version >= 8:
            dirs_data = data.get("directories")
            if dirs_data:
                project.directories = ProjectDirectories.from_dict(dirs_data, ProjectDirectories.default_v8())
            else:
                project.directories = ProjectDirectories.default_v8()

            # Load module libraries
            for lib_data in data.get("module_libraries", []):
                project.module_libraries.append(LibraryRef.from_dict(lib_data))

        # Load variants with backward compatibility
        loaded_variants = data.get("variants", [])
        loaded_active = data.get("active_variant", None)

        # Migrate old projects: ensure Default variant exists
        if not loaded_variants:
            # Old project with no variants - create Default
            project.variants = ["Default"]
            project.active_variant = "Default"
        elif "Base" in loaded_variants and "Default" not in loaded_variants:
            # Old project with Base - rename Base to Default
            project.variants = ["Default" if v == "Base" else v for v in loaded_variants]
            project.active_variant = "Default" if loaded_active == "Base" else (loaded_active or "Default")
        else:
            project.variants = loaded_variants if "Default" in loaded_variants else ["Default"] + loaded_variants
            project.active_variant = loaded_active or "Default"

        # Ignore has_base from old projects (no longer used)
        # data.get("has_base", False) - deprecated

        # Load dependency rules (new in format v4)
        project.dependency_rules = data.get("dependency_rules", [])

        # Load chip selection (new in format v7)
        project.available_chips = data.get("available_chips", [])
        project.selected_chip = data.get("selected_chip", None)
        project.derivative_uuid = data.get("derivative_uuid")
        project.derivative_name = data.get("derivative_name")
        project.chip_data_record = data.get("chip_data") or None
        project.chip_scan_dirs = list(data.get("chip_scan_dirs") or [])
        project.chip_scan_keywords = list(data.get("chip_scan_keywords") or [])
        project.memmap_source_dirs = list(data.get("memmap_source_dirs") or [])
        project.memmap_header_dirs = list(data.get("memmap_header_dirs") or [])
        project.memmap_linker_file = data.get("memmap_linker_file") or None
        raw_memmap_defines = data.get("memmap_defines")
        project.memmap_defines = (
            {str(k): str(v) for k, v in raw_memmap_defines.items()}
            if isinstance(raw_memmap_defines, dict) else {}
        )
        project.rte_data_mappings = [dict(x) for x in (data.get("rte_data_mappings") or []) if isinstance(x, dict)]
        project.rte_service_connectors = [dict(x) for x in (data.get("rte_service_connectors") or []) if isinstance(x, dict)]
        project.rte_instance_params = [dict(x) for x in (data.get("rte_instance_params") or []) if isinstance(x, dict)]
        project.rte_pb_variants = [dict(x) for x in (data.get("rte_pb_variants") or []) if isinstance(x, dict)]

        # Load EB source root (for imported EB projects).
        # Saved relative to the project root when inside it (v7); older
        # projects may have absolute paths.
        eb_root = data.get("eb_source_root")
        if eb_root:
            eb_root_path = Path(eb_root)
            if not eb_root_path.is_absolute():
                eb_root_path = project_path.parent / eb_root_path
            project.eb_source_root = eb_root_path

        # Load import mode (v7); older projects were always self-contained copies
        project.import_mode = data.get("import_mode", "copy")

        # Link mode: the project depends on the original EB tree — fail early
        # with a clear message instead of per-module load errors.
        if project.import_mode == "link" and project.eb_source_root \
                and not project.eb_source_root.exists():
            tresos_path = os.environ.get("TRESOS_PLUGINS_PATH", "")
            if not (tresos_path and Path(tresos_path).exists()):
                raise ValueError(
                    f"EB source tree not found: {project.eb_source_root}\n"
                    f"This project was imported in link mode and references the "
                    f"original EB Tresos tree. Restore it at that path, or set "
                    f"TRESOS_PLUGINS_PATH to the plugins directory."
                )
            # Repair the Def/plugins symlink to point at TRESOS_PLUGINS_PATH
            plugins_link = project_paths.legacy_plugins_dir(project_path.parent)
            if plugins_link.is_symlink() and not plugins_link.exists():
                plugins_link.unlink()
                os.symlink(Path(tresos_path), plugins_link, target_is_directory=True)
                import logging
                logging.getLogger(__name__).warning(
                    "Relinked Def/plugins to TRESOS_PLUGINS_PATH: %s", tresos_path)

        # If no available chips in file, try to discover them
        if not project.available_chips:
            project.path = project_path  # Ensure path is set before discovery
            project.discover_available_chips()


        project_dir = project_path.parent
        failed_modules = []

        # Load modules: format 8 uses module_entries, earlier formats use def_path
        if format_version >= 8:
            self._load_v8_modules(
                project, data, project_dir, failed_modules, confirm,
                confirm_package_change=confirm_package_change,
            )
        else:
            # Format ≤7: Load with def_path (existing logic)
            for module_data in data.get("modules", []):
                name = module_data["name"]
                def_path_str = module_data["def_path"]
                config_path_str = module_data["config_path"]

                # Provenance (v7; older projects default to native).
                # Projects saved on Windows before the POSIX fix stored backslashes.
                source_epc = module_data.get("source_epc")
                if isinstance(source_epc, str):
                    source_epc = source_epc.replace("\\", "/")
                project.module_provenance[name] = {
                    "origin": module_data.get("origin", "native"),
                    "source_epc": source_epc,
                    "imported_at": module_data.get("imported_at"),
                }

                # Resolve paths robustly (handles cross-platform absolute paths)
                def_path = self._resolve_path(def_path_str, project_dir)
                config_path = self._resolve_path(config_path_str, project_dir)

                # Fallback for legacy projects (files in project root)
                # Check for both / and \ for cross-platform compatibility
                has_separator = "/" in config_path_str or "\\" in config_path_str
                if not config_path.exists() and not has_separator:
                    legacy_path = project_dir / Path(config_path_str).name
                    if legacy_path.exists():
                        config_path = legacy_path

                # Extended fallback: if ConfigValue is missing but file is in root
                # Check for both ConfigValue/ and ConfigValue\ for cross-platform compatibility
                elif not config_path.exists() and ("ConfigValue/" in config_path_str or "ConfigValue\\" in config_path_str):
                    legacy_path = project_dir / Path(config_path_str).name
                    if legacy_path.exists():
                        config_path = legacy_path


                if def_path.exists():
                    try:
                        # Load definition (selector enumerations include the project's own chips)
                        self.def_parser.set_selector_values(_chip_selector_values(project))
                        module_def = self.def_parser.parse_module_def_file(def_path)

                        # Create manager
                        manager = project.add_module(module_def, def_path)

                        # Load configuration if exists
                        if config_path.exists():
                            manager.load_configuration(config_path)

                        # Restore variant overrides if saved
                        if "variant_overrides" in module_data:
                            manager.configuration.variant_overrides = module_data["variant_overrides"]

                    except Exception as e:
                        error_msg = f"Failed to load: {str(e)}"
                        failed_modules.append((name, error_msg))

                else:
                    # Stub load: Create a surrogate module definition so we can still see the values
                    try:
                        from .model.definition_model import EcucModuleDef
                        # Try to infer correct definition_ref if possible, or use standard pattern
                        module_def = EcucModuleDef(
                            short_name=name,
                            definition_ref=f"/__STUB__/AUTOSAR/EcucDefs/{name}"
                        )

                        # Create manager with def_missing=True
                        manager = project.add_module(module_def, def_path, def_missing=True)

                        # Load configuration if exists (skip cleanup since def is a stub)
                        if config_path.exists():
                            manager.load_configuration(config_path, skip_cleanup=True)

                        # Restore variant overrides if saved
                        if "variant_overrides" in module_data:
                            manager.configuration.variant_overrides = module_data["variant_overrides"]



                    except Exception as e:
                        error_msg = f"Failed to load stub: {str(e)}"
                        failed_modules.append((name, error_msg))

        project.default_override_conflicts = project.fold_default_overrides()
        if project.default_override_conflicts:
            import logging
            log = logging.getLogger(__name__)
            for module_name, path, override, base in project.default_override_conflicts:
                log.warning("Default override dropped, base value kept: %s %s override=%r base=%r",
                            module_name, path, override, base)

        # Load read-only non-ECUC external models under system/ (before cross-module ref resolution)
        try:
            project.load_external_models()
        except Exception as e:
            import logging
            logging.getLogger(__name__).warning(
                f"External model index load failed during project load: {e}", exc_info=True
            )

        # EMF-style reference resolution: resolve cross-module references
        try:
            resolved_count, error_count = project.resolve_all_references()
            # Build reverse reference index for "who references me?" queries
            reverse_count = project.build_reverse_reference_index()
        except Exception as e:
            import logging
            logging.getLogger(__name__).warning(
                f"Reference resolution failed during project load: {e}", exc_info=True
            )
        # Load ECU resources from .properties files (if Def/plugins/ exists)
        ecu_res = project.load_ecu_resources()

        self.current_project = project
        return project, failed_modules

    def _load_v8_modules(self, project: WorkspaceProject, data: Dict[str, Any],
                         project_dir: Path, failed_modules: list,
                         confirm=None, confirm_package_change=None) -> None:
        """Load the ``modules`` of a format 8 project through its module libraries.

        Every entry is kept in ``module_entries`` (so saving does not drop it).  A module
        whose definition no library provides, or whose package is inconsistent, is
        reported in ``failed_modules`` as (name, reason) instead of raising.
        """
        modules_data = data.get("modules", [])
        entries = [ModuleEntry.from_dict(m) for m in modules_data]
        raw_overrides = {
            m.get("name", ""): m["variant_overrides"]
            for m in modules_data if "variant_overrides" in m
        }
        raw_modules_by_name = {m.get("name", ""): m for m in modules_data}
        for entry in entries:
            project.module_entries[entry.name] = entry
            raw_m = raw_modules_by_name.get(entry.name, {})
            source_epc = raw_m.get("source_epc")
            if isinstance(source_epc, str):
                source_epc = source_epc.replace("\\", "/")
            project.module_provenance[entry.name] = {
                "origin": raw_m.get("origin", "native"),
                "source_epc": source_epc,
                "imported_at": raw_m.get("imported_at"),
            }
        if not entries:
            return

        def fail(name: str, reason: str) -> None:
            # Keep the entry and its raw overrides; drop any manager so a save leaves
            # the module's configuration file untouched
            failed_modules.append((name, reason))
            project.module_managers.pop(name, None)
            project.module_defs.pop(name, None)
            project.packages.pop(name, None)
            if name in raw_overrides:
                project.unloaded_variant_overrides[name] = raw_overrides[name]

        libraries = scan_libraries(project)
        pending_drifts = []
        for entry in entries:
            saved_record = dict(entry.package_record) if entry.package_record else {}
            try:
                index, pkg = find_package(libraries, entry.definition,
                                          prefer_files=saved_record.get("files"))
                # Also loads the entry's configuration file when it exists. The snapshot is
                # not written here, and no merge happens here either: the entry-driven
                # reconcile below is the one that sees the saved Base and the confirm.
                manager = project.add_module_from_package(pkg, index, persist=False,
                                                          reconcile=False,
                                                          instance_name=entry.name)
            except Exception as exc:  # noqa: BLE001 - package, definition and configuration errors: one module must not abort the project
                fail(entry.name, f"Failed to load: {exc}")
                continue

            if entry.name in raw_overrides:
                manager.configuration.variant_overrides = raw_overrides[entry.name]

            try:
                project.reconcile_baseline(manager, entry, pkg, confirm)
            except Exception as exc:  # noqa: BLE001 - a failed baseline must never abort the project
                # MergeApplyError means Active would be left half-merged; a package, parse
                # or serialiser error means the baseline cannot be computed at all. Either
                # way one module is reported and the rest of the project loads.
                fail(entry.name, f"Baseline merge failed: {exc}")
                continue

            # Detect R4 package_record changes even when baseline values did not change
            # (or when a baseline merge was rejected), avoiding silent updates.
            if saved_record:
                from . import eb_import
                current_record = eb_import.package_record(pkg)
                if entry.package_record != current_record:
                    drift = eb_import.diff_package_record(
                        entry.name, saved_record, current_record, pkg_root=pkg.root
                    )
                    if drift is not None:
                        pending_drifts.append((entry, drift, current_record))

        if pending_drifts:
            project.package_drifts = {entry.name: drift for entry, drift, _ in pending_drifts}
            if confirm_package_change is not None and bool(confirm_package_change(dict(project.package_drifts))):
                for entry, _, current_record in pending_drifts:
                    entry.package_record = current_record
                project.is_modified = True
                project.package_drifts = {}

    def import_eb_project(self, project_root: Path, chip_name: Optional[str] = None,
                          target_dir: Optional[Path] = None,
                          progress_callback=None,
                          mode: str = "copy", confirm=None,
                          into_project: Optional[WorkspaceProject] = None,
                          on_conflict: str = "replace") -> tuple:
        """Import an EB Tresos project as a format 8 project (design §6.10).

        The source tree is only read (unless ``target_dir`` is None: the project is then
        created inside it). Its EB plugins directory
        (``Define/EbPlugins/eclipse``, else the legacy plugins directory) becomes the
        project's one ``eb-plugins`` module library:

        - ``"copy"`` (default): each plugin directory is copied into
          ``modules/<plugin dir>/`` and the library is ``modules`` — a self-contained
          project.
        - ``"link"``: nothing is copied; the library is the plugins directory itself,
          relative to the project root when inside it, absolute otherwise. The project
          then depends on the EB tree staying where it is.

        Neither mode creates a symlink or copies a template: ``templates/<Module>/`` stays
        the user's overlay, the plugin's ``generate_PB/`` is the package template dir.

        Every module a plugin provides becomes a ``modules`` entry (``definition``,
        ``library``, ``config_path``, ``package_record``). The EPC values of a module are
        written to ``config/<M>.arxml`` and are its Active; the module is a migrated one
        (no Base, every value USER), so a plugin's Pre (``McuPreConfiguration``) changes
        an EPC value only when ``confirm(preview, result)`` accepts the merge —
        ``None`` rejects, and nothing EPC-derived is rewritten. A plugin without EPC
        values is a new module: Active = Base' (Rec and Pre included, D8). The
        ``autosar/*.arxml`` exchange copies are never loaded.

        EPC values no plugin provides a definition for are written to ``config/<M>.arxml``
        too and kept as a module entry that fails to load until a library provides it. A
        Vector-wrapped MCAL directory that duplicates an EB plugin's definition is put in
        the library's ``exclude``. All of it — per module counts, unresolved references,
        Pre applied or rejected, everything left out — goes to
        ``<history>/reports/<YYYYmmdd-HHMMSS>_import.md`` and through
        ``progress_callback``. The project is saved at the end.

        When ``into_project`` is provided, the EB plugins and EPC values are merged into
        that existing Format 8 project instead of creating a new one; ``on_conflict``
        (``"replace"`` or ``"keep"``) controls how same-named modules already present in
        ``into_project`` are handled.

        Args:
            project_root: Root directory of the source EB project
            chip_name: Optional chip name to select Config/{chip}/output/*.epc
            target_dir: Optional target directory for the new project; it must be missing
                        or empty. None, or the EB root itself, puts the project in the
                        first free sibling ``<project_root>_imported``,
                        ``<project_root>_imported_2``, …: the EB tree is only read, and
                        an existing folder is never merged into. Ignored when
                        ``into_project`` is given.
            progress_callback: Optional callable(message: str) for progress updates
            mode: "copy" (self-contained) or "link" (reference original tree)
            confirm: ``(preview_markdown, MergeResult) -> bool`` asked once per module
                whose Pre values would change the imported values; ``None`` rejects.
            into_project: Optional existing Format 8 WorkspaceProject to merge into.
            on_conflict: ``"replace"`` (default) overwrites existing same-named modules;
                ``"keep"`` keeps existing same-named modules unchanged.

        Returns:
            tuple: (project, loaded_modules, failed_modules)
            loaded_modules: List of successfully loaded module names
            failed_modules: List of tuples (module_name, error_message)

        Raises:
            ValueError: unknown mode/on_conflict, a target inside the EB tree, or a
                target directory that already holds anything when creating a new project.
        """
        from . import eb_import

        if mode not in ("copy", "link"):
            raise ValueError(f"Unknown import mode: {mode!r} (expected 'copy' or 'link')")
        if on_conflict not in ("replace", "keep"):
            raise ValueError(
                f"Unknown conflict policy: {on_conflict!r} (expected 'replace' or 'keep')"
            )

        def _progress(msg):
            if progress_callback:
                progress_callback(msg)

        project_root = Path(project_root)
        discovery_root = project_root / chip_name if chip_name and (project_root / chip_name).exists() else project_root
        discovery = eb_import.discover_plugins_dirs(discovery_root)
        if len(discovery.candidates) > 1:
            raise ValueError('Ambiguous EB plugin roots: ' + ', '.join(p.as_posix() for p in discovery.candidates))
        previous = self.current_project
        if into_project is not None:
            if getattr(into_project, "format_version", 0) < 8 or into_project.path is None:
                raise ValueError("只能合并到已保存的 Format 8 工程中")
            into_dir = project_paths.project_root(into_project)
            if eb_import._is_within(into_dir, project_root):
                raise ValueError(eb_import._inside_message(into_dir, project_root))
            _progress(f"合并导入到当前工程：{into_dir.as_posix()}")
            if chip_name and (project_root / chip_name).exists():
                project_root = project_root / chip_name
            project = into_project
            merge_into_existing = True
        else:
            # Determine where the project will live: never inside the EB tree, never merged
            # into a directory that already holds something
            project_dir = eb_import.import_project_dir(project_root, target_dir)
            eb_import.check_target_is_free(project_dir)
            project_name = project_dir.name
            dpa = project_dir / f"{project_name}.dpa"
            _progress(f"导入到：{project_dir.as_posix()}")

            # If the user selected a chip (or passed a subfolder), we should append it to project_root
            if chip_name and (project_root / chip_name).exists():
                project_root = project_root / chip_name

            project = self.create_project(project_name, dpa, format_version=8)
            merge_into_existing = False

        try:
            return self._import_eb_into(
                project, project_root, chip_name, mode, confirm, _progress,
                merge_into_existing=merge_into_existing, on_conflict=on_conflict,
            )
        except BaseException:
            self.current_project = previous
            raise

    def _import_eb_into(self, project: WorkspaceProject, project_root: Path,
                        chip_name: Optional[str], mode: str, confirm, _progress,
                        merge_into_existing: bool = False,
                        on_conflict: str = "replace") -> tuple:
        """The body of :meth:`import_eb_project` for a new or existing Format 8 ``project``."""
        from datetime import datetime
        from .config_manager import EpcFileScanner, ProjectType
        from . import eb_import

        project_dir = project_paths.project_root(project)
        discovered_chips = EpcFileScanner.detect_available_chips(project_root)
        if merge_into_existing:
            project.import_mode = mode
            project.eb_source_root = project_root
            project.available_chips = sorted(set(project.available_chips) | set(discovered_chips))
            if chip_name is not None and project.selected_chip is None:
                project.selected_chip = chip_name
        else:
            project.project_type = ProjectType.EB_TRESOS
            project.import_mode = mode
            project.selected_chip = chip_name   # before any module: packages select files by chip
            project.eb_source_root = project_root
            project.available_chips = discovered_chips

        report = eb_import.ImportReport(source=project_root.as_posix(),
                                        project_file=project.path.as_posix(),
                                        mode=mode, chip=chip_name)

        from .hardware.chip_identity import preview_chip_identity
        from .hardware.tresos_properties_parser import parse_chip_name

        source_name = chip_name or project.derivative_name
        if not source_name and parse_chip_name(project_root.name).model:
            source_name = project_root.name
        identity = preview_chip_identity(
            project, source_dirs=[project_root], derivative_uuid=project.derivative_uuid,
            vector_derivative_id=source_name, name=source_name,
        )
        project.apply_import_chip_identity(identity)
        report.notices.extend(project.chip_identity_diagnostics)

        def source_rel(path: Path) -> str:
            try:
                return Path(path).relative_to(project_root).as_posix()
            except ValueError:
                return Path(path).as_posix()

        # Step 1: the plugins directory and the module packages in it (read only)
        _progress("Scanning for module packages...")
        discovery = eb_import.discover_plugins_dirs(project_root)
        report.notices.extend(discovery.diagnostics)
        if len(discovery.candidates) > 1:
            raise ValueError('Ambiguous EB plugin roots: ' + ', '.join(p.as_posix() for p in discovery.candidates))
        plugins_dir = discovery.candidates[0] if discovery.candidates else None
        if plugins_dir is not None:
            survey = eb_import.survey_plugins(plugins_dir)
        else:
            survey = eb_import.PluginSurvey()
            report.notices.append("来源中没有 EB 插件目录（Define/EbPlugins/eclipse 或 "
                                  f"{project_paths.ProjectDirectories.legacy().legacy_plugins}），"
                                  "没有模块能加载定义")
        report.wrapped = survey.wrapped
        report.skipped = survey.skipped
        excluded = set(survey.exclude)
        _progress(f"Found {len(survey.packages)} module plugin(s)")

        # Step 2: the EPC values, keyed by the module they configure
        _progress("Scanning for EPC configuration files...")
        effective_chip = project.selected_chip or chip_name
        candidates = EpcFileScanner.discover_value_candidates(
            project_root, effective_chip, report.notices)
        values, source_errors = eb_import.resolve_value_candidates(candidates)
        for module, value in sorted(values.items()):
            if len(value.files) > 1:
                report.notices.append(f"Merged value sources for {module}: " + ", ".join(
                    source_rel(path) for path in value.files))
        _progress(f"Found EPC values for {len(values)} module(s)")

        # Step 3: the module library — the plugins dir itself (link) or modules/ (copy).
        # A wrapped MCAL directory is excluded from the plugins dir (link); copy mode does
        # not copy it, so nothing in modules/ needs excluding.
        if plugins_dir is not None:
            if mode == "link":
                library_path = self._to_posix_path(plugins_dir.resolve(), project_dir.resolve())
                library_exclude = sorted(excluded)
            else:
                modules_dir = project_paths.module_source_dir(
                    project, project_paths.MODULE_SOURCE_EB
                )
                modules_dir.mkdir(parents=True, exist_ok=True)
                _progress("Copying plugin directories...")
                copied = 0
                for pkg in survey.packages:
                    if pkg.root.name in excluded:
                        continue
                    target = modules_dir / pkg.root.name
                    if pkg.root.resolve() == target.resolve():
                        continue
                    if (
                        merge_into_existing
                        and on_conflict == "keep"
                        and (
                            pkg.manifest.module in project.module_managers
                            or pkg.manifest.module in project.module_entries
                        )
                        and target.exists()
                    ):
                        continue
                    try:
                        # symlinks=True: copy a symlink as a link, not as its target
                        shutil.copytree(pkg.root, target, dirs_exist_ok=True, symlinks=True)
                        copied += 1
                        _progress(f"  Copied {pkg.root.name}")
                    except (OSError, shutil.Error) as exc:
                        report.notices.append(f"插件目录复制失败：{pkg.root.name}（{exc}）")
                library_path = project_paths.module_source_rel(
                    project, project_paths.MODULE_SOURCE_EB
                )
                _progress(f"Copied {copied} plugin directory(ies) to {library_path}/")
                library_exclude = []
            eb_lib_ref = LibraryRef(path=library_path, kind="eb-plugins",
                                    exclude=library_exclude)
            if merge_into_existing:
                eb_lib_index = project.ensure_module_library(eb_lib_ref)
            else:
                project.module_libraries = [eb_lib_ref]
                eb_lib_index = 0
            report.library = library_path
            report.exclude = library_exclude
        else:
            eb_lib_index = 0

        if merge_into_existing:
            discovered = project.discover_available_chips()
            project.available_chips = sorted(set(project.available_chips) | set(discovered))

        # Step 4: every module the incoming EB library provides
        if plugins_dir is not None:
            eb_ref = project.module_libraries[eb_lib_index]
            scan_ref = (
                LibraryRef(path=eb_ref.path, kind=eb_ref.kind, exclude=library_exclude)
                if merge_into_existing and on_conflict == "replace"
                else eb_ref
            )
            libraries = [(eb_lib_index, scan_library(scan_ref, project_dir))]
        else:
            libraries = []
        modules: Dict[str, str] = {}             # definition -> module name
        for _, packages in libraries:
            for pkg in packages:
                modules.setdefault(pkg.manifest.definition, pkg.manifest.module)

        def binding_order(item):
            # Of two definitions with one module name, the one the module's EPC names
            # goes first — its exact path before the standard /AUTOSAR/EcucDefs/<M> one
            # it refines: the module name, config/<M>.arxml and the values are its.
            definition, module = item
            epc = values.get(module)
            if epc is None or epc.definition_ref is None:
                rank = 1
            elif epc.definition_ref.rstrip("/") == definition.rstrip("/"):
                rank = 0
            else:
                rank = 1 if eb_import.epc_names_definition(epc.definition_ref, definition) else 2
            return (module, rank, definition)

        ordered = sorted(modules.items(), key=binding_order)

        # An EPC that names no definition, or only the standard /AUTOSAR/EcucDefs/<M>, fits
        # every plugin of that module name equally. With two or more such plugins and none
        # named exactly, any choice would be a guess: the EPC binds to none of them, its
        # values are kept, and every candidate is reported (below, with the EPC-only entry).
        # The same holds when there is no EPC at all and two or more variants exist.
        ambiguous: Dict[str, List[str]] = {}     # module name -> candidate plugins (ambiguous EPC)
        no_epc_ambiguous: Dict[str, List[str]] = {}  # module name -> candidate plugins (no EPC)
        by_name: Dict[str, List[str]] = {}
        for definition, module in modules.items():
            by_name.setdefault(module, []).append(definition)
        for module, definitions in sorted(by_name.items()):
            if len(definitions) < 2:
                continue
            epc = values.get(module)
            if epc is None:
                no_epc_ambiguous[module] = sorted(definitions)
                continue
            exact = [d for d in definitions
                     if epc.definition_ref and epc.definition_ref.rstrip("/") == d.rstrip("/")]
            fitting = [d for d in definitions if eb_import.epc_names_definition(epc.definition_ref, d)]
            if not exact and len(fitting) > 1:
                ambiguous[module] = sorted(fitting)

        loaded_modules: List[str] = []
        failed_modules: List[Tuple[str, str]] = list(sorted(source_errors.items()))
        for module, reason in sorted(source_errors.items()):
            report.modules.append(eb_import.ModuleImport(name=module, definition="", error=reason))
        records: Dict[str, "eb_import.ModuleImport"] = {}
        taken: Dict[str, str] = {}               # module name -> definition that took it
        unbound: Dict[str, List[str]] = {}       # module name -> plugins its EPC does not name
        imported_at = datetime.now().isoformat()

        def write_values(name: str, epc: "eb_import.EpcValues") -> str:
            """Put the EPC file in place as ``config/<name>.arxml``; its project-relative path."""
            config_path = project_paths.config_file(project, name)
            config_path.parent.mkdir(parents=True, exist_ok=True)
            eb_import.write_epc_values(epc, config_path)
            return self._to_posix_path(config_path, project_dir)

        def keep_failed_entry(name: str, definition: str, index: int, config_rel: str,
                              pkg=None) -> None:
            """A module with values that did not load keeps its entry, so its values (in
            ``config_rel``) are neither lost nor written over; the next open retries it."""
            project.module_managers.pop(name, None)
            project.module_defs.pop(name, None)
            project.packages.pop(name, None)
            project.baselines.pop(name, None)
            project.module_entries[name] = ModuleEntry(
                name=name, definition=definition, library=index, config_path=config_rel,
                package_record=eb_import.package_record(pkg) if pkg is not None else {})

        for position, (definition, module) in enumerate(ordered, 1):
            if module in source_errors:
                continue
            epc = values.get(module)
            _progress(f"({position}/{len(ordered)}) Loading {module}..." + (" + EPC" if epc else ""))
            record = eb_import.ModuleImport(name=module, definition=definition)

            if module in ambiguous or module in no_epc_ambiguous:
                # Not imported here; reported below with candidate plugins
                continue

            if module in taken:
                report.modules.append(record)
                record.error = f"模块名 {module} 已由定义 {taken[module]} 使用，未导入 {definition}"
                failed_modules.append((module, record.error))
                continue

            if epc is not None and not eb_import.epc_names_definition(epc.definition_ref, definition):
                # The EPC configures another definition with the same module name. Binding it
                # here would rewrite its DEFINITION-REF to this plugin's path, and a module
                # name has one config/<M>.arxml: the values win, this plugin is not imported.
                # The EPC stays in ``values`` (a plugin for its definition may still come;
                # otherwise it is kept as a module no plugin provides), and the failure is
                # reported once, from there, naming this plugin.
                unbound.setdefault(module, []).append(definition)
                continue

            replace_backup = None
            already_exists = (module in project.module_managers or module in project.module_entries)
            if merge_into_existing and already_exists:
                if on_conflict == "keep":
                    values.pop(module, None)
                    taken[module] = definition
                    report.notices.append(
                        f"跳过 EB 模块 {module}（当前工程已存在同名模块，策略：保留已有）"
                    )
                    continue
                try:
                    index, pkg = find_package(libraries, definition)
                except PackageError as exc:
                    report.modules.append(record)
                    taken[module] = definition
                    values.pop(module, None)
                    record.error = str(exc)
                    failed_modules.append((module, f"Failed to load: {exc}"))
                    continue
                existing_mgr = project.module_managers.get(module)
                existing_has_config = (
                    existing_mgr is not None
                    and bool(
                        getattr(existing_mgr.configuration, "containers", None)
                        or getattr(existing_mgr.configuration, "parameter_values", None)
                    )
                )
                if (
                    epc is None
                    and existing_has_config
                    and not pkg.manifest.pre
                    and not pkg.manifest.rec
                ):
                    taken[module] = definition
                    report.notices.append(
                        f"跳过无 EPC 配置的 EB 空壳插件 {module}（保留当前工程已有配置）"
                    )
                    continue
                replace_backup = project._capture_module_replace_backup(module)
                project._purge_module_for_replace(module)
            else:
                try:
                    index, pkg = find_package(libraries, definition)
                except PackageError as exc:
                    index, pkg = None, exc

            report.modules.append(record)
            taken[module] = definition
            values.pop(module, None)
            records[module] = record

            config_rel = None
            if epc is not None:
                record.source_epc = source_rel(epc.file)
                config_rel = write_values(module, epc)

            if isinstance(pkg, PackageError):      # two plugins provide it: the user must exclude one
                record.error = str(pkg)
                failed_modules.append((module, f"Failed to load: {pkg}"))
                if replace_backup is not None:
                    project.remove_module(module, archive=False)
                    project._restore_module_replace_backup(replace_backup)
                elif config_rel is not None:
                    keep_failed_entry(module, definition, eb_lib_index, config_rel)
                continue
            record.plugin = pkg.root.name
            record.exchange_copies = list(pkg.manifest.exchange_copies)

            try:
                # A new entry; the value file just written is Active. The merge below is
                # the import's own — reconcile=False keeps it from running twice.
                manager = project.add_module_from_package(pkg, index, persist=False,
                                                          reconcile=False,
                                                          instance_name=module)
            except Exception as exc:  # noqa: BLE001 - one module must not abort the import
                record.error = str(exc)
                failed_modules.append((module, f"Failed to load: {exc}"))
                if replace_backup is not None:
                    project.remove_module(module, archive=False)
                    project._restore_module_replace_backup(replace_backup)
                elif config_rel is not None:
                    keep_failed_entry(module, definition, index, config_rel, pkg)
                continue
            name = manager.module_def.short_name
            entry = project.module_entries[name]
            entry.package_record = eb_import.package_record(pkg)
            project.module_provenance[name] = {
                "origin": "eb-import",
                "source_epc": record.source_epc,
                "imported_at": imported_at,
            }

            if epc is None:
                baseline = project.baselines.get(name)
                if baseline is not None and baseline.pre_keys:
                    record.pre = f"无 EPC 值，按新模块用基线初始化，Pre 键 {len(baseline.pre_keys)} 个已写入"
                elif baseline is not None:
                    record.pre = "无 EPC 值，按新模块用基线（Rec）初始化"
                loaded_modules.append(name)
                continue

            # A migrated module: no Base (entry.base_hash is None), every EPC value USER,
            # only Pre may change them — and only when the user accepts the preview.
            record.counts = eb_import.count_values(manager.configuration)
            answers: List[bool] = []

            def ask(preview, result, _answers=answers):
                answer = bool(confirm(preview, result)) if confirm is not None else False
                _answers.append(answer)
                return answer

            try:
                result = project.reconcile_baseline(manager, entry, pkg, ask)
            except Exception as exc:  # noqa: BLE001 - as on load: the module fails, its values stay
                record.error = f"基线合并失败：{exc}"
                failed_modules.append((name, f"Baseline merge failed: {exc}"))
                if replace_backup is not None:
                    project.remove_module(name, archive=False)
                    project._restore_module_replace_backup(replace_backup)
                else:
                    keep_failed_entry(name, definition, index, config_rel, pkg)
                continue
            record.pre, record.conflicts = self._import_pre_summary(
                result, bool(answers and answers[-1]), confirm is not None,
                project.baselines.get(name))
            loaded_modules.append(name)

        # A plugin skipped because the module's EPC names another definition: when that
        # EPC bound to the plugin of its own definition, the skipped one is reported
        # here; otherwise the EPC-only entry below names it.
        for module in sorted(unbound):
            if module in values:
                continue
            for definition in unbound[module]:
                reason = (f"模块名 {module} 已由 EPC 所配置的定义 {taken[module]} 使用，"
                          f"未导入插件 {definition}")
                report.modules.append(eb_import.ModuleImport(
                    name=module, definition=definition, error=reason))
                failed_modules.append((module, reason))

        for module in sorted(no_epc_ambiguous):
            if module in source_errors:
                continue
            if merge_into_existing and on_conflict == "keep" and (
                module in project.module_managers or module in project.module_entries
            ):
                report.notices.append(
                    f"跳过 EB 模块 {module}（当前工程已存在同名模块，策略：保留已有）"
                )
                continue
            plugins = []
            for candidate in no_epc_ambiguous[module]:
                try:
                    plugins.append(f"{candidate}（插件 {find_package(libraries, candidate)[1].root.name}）")
                except PackageError:
                    plugins.append(candidate)
            reason = (
                f"无 EPC 值文件，且存在 {len(plugins)} 个同名变体插件，无法确定选哪一个，未导入："
                + "、".join(plugins)
                + "；请在插件库的 exclude 中排除多余插件后重新导入或手动添加所需变体"
            )
            report.modules.append(eb_import.ModuleImport(
                name=module, definition="", error=reason))
            failed_modules.append((module, reason))

        # EPC values no plugin provides a definition for: kept, reported, failing
        for module in sorted(values):
            if merge_into_existing and (
                module in project.module_managers or module in project.module_entries
            ):
                report.notices.append(
                    f"跳过仅含 EPC 且无对应 EB 插件的模块 {module}（保留当前工程已有模块）"
                )
                continue

            epc = values[module]
            config_rel = write_values(module, epc)
            if module in ambiguous:
                plugins = []
                for candidate in ambiguous[module]:
                    try:
                        plugins.append(f"{candidate}（插件 {find_package(libraries, candidate)[1].root.name}）")
                    except PackageError:
                        plugins.append(candidate)
                reason = (f"EPC 的 DEFINITION-REF 是 {epc.definition_ref or '（未写明）'}，"
                          f"有 {len(plugins)} 个同名插件都可能对应，无法确定，未绑定、未导入："
                          + "、".join(plugins)
                          + f"；EPC 值已保存到 {config_rel}。请在插件库的 exclude 中排除多余的插件，"
                          "或在 EPC 中写明定义路径后重新导入")
            else:
                reason = (f"没有插件提供定义 {epc.definition_ref or '（EPC 未写明定义）'}；"
                          f"EPC 值已保存到 {config_rel}，插件库提供该定义后重新打开工程即可加载")
            if module in unbound:
                reason += ("。同名插件的定义与 EPC 的 DEFINITION-REF 不符，未绑定、未导入："
                           + "、".join(unbound[module]))
            # The entry keeps the EPC's own reference (never a guessed candidate), so the
            # next open fails the same way instead of binding silently
            project.module_entries[module] = ModuleEntry(
                name=module, definition=epc.definition_ref or "", library=eb_lib_index,
                config_path=config_rel)
            report.epc_only.append(eb_import.ModuleImport(
                name=module, definition=epc.definition_ref or "",
                source_epc=source_rel(epc.file), error=reason))
            failed_modules.append((module, reason))

        if merge_into_existing:
            project.deduplicate_library_definitions()

        _progress(f"Import complete: {len(loaded_modules)} loaded, {len(failed_modules)} failed")

        # Step 5: Resolve cross-module references
        if loaded_modules or (merge_into_existing and project.module_managers):
            try:
                project.resolve_all_references()
                project.build_reverse_reference_index()
            except Exception as e:
                import logging
                logging.getLogger(__name__).warning(
                    f"Reference resolution failed during EB import: {e}", exc_info=True
                )
        for name, record in records.items():
            manager = project.module_managers.get(name)
            if manager is not None:
                record.unresolved = [f"`{err.path}`：{err.message}"
                                     for err in manager.configuration.get_resolution_errors()]

        # Step 6: ECU resources (.properties of the project and of the packages)
        project.load_ecu_resources()

        self.current_project = project

        # Step 7: the report, then the project file
        import logging
        log = logging.getLogger(__name__)
        self.last_import_report = None
        try:
            self.last_import_report = eb_import.write_report(project, report)
        except OSError as exc:
            log.warning("导入报告写入失败：%s", exc)
            _progress(f"导入报告写入失败：{exc}")
        for line in report.summary_lines():
            log.info("EB import: %s", line)
            _progress(line)
        if self.last_import_report is not None:
            _progress(f"导入报告：{self.last_import_report.as_posix()}")

        self.save_project()
        return project, loaded_modules, failed_modules

    @staticmethod
    def _import_pre_summary(result, accepted: bool, asked: bool, baseline):
        """``(one-line Pre summary, conflict lines)`` of an imported module's merge.

        Args:
            result: The merge result, or ``None`` when no merge ran (no Pre or Rec).
            accepted: Whether the user accepted the preview.
            asked: Whether the import had a ``confirm`` to ask.
            baseline: The module's baseline after the merge, if it has one.
        """
        from .baseline.merge import MergeKind

        if result is None:
            return "", []
        forced = result.of_kind(MergeKind.PRE_FORCED)
        created = result.of_kind(MergeKind.CREATE)
        kept = result.of_kind(MergeKind.KEPT_USER)
        conflicts = [f"`{i.key}`：EPC 值 {i.active_value} → 预设值 {i.new_value}" for i in forced]
        pre_keys = len(baseline.pre_keys) if baseline is not None else 0
        if not result.has_changes:
            summary = "EPC 值与预设一致，无需改动" if pre_keys else "无预设改动"
        elif accepted:
            summary = (f"已应用：预设强制 {len(forced)} 项，创建 {len(created)} 项"
                       f"（Pre 键 {pre_keys} 个）")
        else:
            why = "用户拒绝" if asked else "导入时未提供确认"
            summary = (f"未应用（{why}）：预设强制 {len(forced)} 项，创建 {len(created)} 项；"
                       "EPC 值保持不变，下次打开工程会再次询问")
        if kept:
            summary += f"；保留导入值 {len(kept)} 项（基线另有值）"
        return summary, conflicts

    def import_davinci_project(
        self,
        dpa_path: Path,
        target_dir: Optional[Path] = None,
        project_name: Optional[str] = None,
        mcal_source_dir: Optional[Path] = None,
        eb_plugins_dir: Optional[Path] = None,
        eb_values_dir: Optional[Path] = None,
        selected_eb_modules: Optional[set] = None,
        include_resources: bool = False,
        sip_library_dir: Optional[Path] = None,
        confirm=None,
        into_project: Optional[WorkspaceProject] = None,
        on_conflict: str = "auto",
        autoload_referenced_modules: bool = True,
        reuse_eb_libraries: bool = True,
    ):
        """Import a DaVinci XML .dpa project into a new or existing Format 8 project."""
        from .davinci_importer import DaVinciProjectImporter

        return DaVinciProjectImporter.import_project(
            workspace_manager=self,
            dpa_path=Path(dpa_path),
            target_dir=Path(target_dir) if target_dir is not None else None,
            project_name=project_name,
            mcal_source_dir=Path(mcal_source_dir) if mcal_source_dir is not None else None,
            eb_plugins_dir=Path(eb_plugins_dir) if eb_plugins_dir is not None else None,
            eb_values_dir=Path(eb_values_dir) if eb_values_dir is not None else None,
            selected_eb_modules=set(selected_eb_modules) if selected_eb_modules is not None else None,
            include_resources=include_resources,
            sip_library_dir=Path(sip_library_dir) if sip_library_dir is not None else None,
            confirm=confirm,
            into_project=into_project,
            on_conflict=on_conflict,
            autoload_referenced_modules=autoload_referenced_modules,
            reuse_eb_libraries=reuse_eb_libraries,
        )

    def upgrade_project_to_v8(
        self,
        project: Optional[WorkspaceProject] = None,
        confirm=None,
    ) -> Dict[str, Any]:
        """Upgrade ``project`` (default: ``current_project``) to Format 8 and save it (W8)."""
        target = project or self.current_project
        if target is None:
            raise ValueError("No project loaded")
        result = target.upgrade_to_v8(confirm=confirm)
        prev = self.current_project
        self.current_project = target
        try:
            self.save_project()
        finally:
            if prev is not None and prev is not target:
                self.current_project = prev
        return result
