"""DaVinci project import: parse .dpa, scan SIP, merge, write packages.

Real design (per MERGE_DESIGN_REVIEW.md):
- Task 0 (前置修复)：Fix痛点 1-2 in project_controller + config_manager
- Task 1 (this module)：DaVinciProject parser + SipScanner content-driven grouping
- Task 2：Value import + baseline integration
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from lxml import etree
import json
import logging
import io
import os
import shutil

logger = logging.getLogger(__name__)


class SipMergeError(Exception):
    """Raised when merge conflict detected during SIP ingestion."""

    def __init__(
        self,
        ar_path: str,
        reason: str,
        file1: Optional[Path] = None,
        file2: Optional[Path] = None,
    ):
        self.ar_path = ar_path
        self.reason = reason
        self.file1 = file1
        self.file2 = file2
        msg = f"Merge conflict at {ar_path}: {reason}"
        if file1 is not None:
            msg += f"\n  file1: {file1}"
        if file2 is not None:
            msg += f"\n  file2: {file2}"
        super().__init__(msg)


class SipDerivativeMappingError(SipMergeError):
    """Raised when a DerivativeMapping XML exists but cannot resolve the requested UUID."""


def normalize_version(version: Optional[str]) -> Tuple[Any, ...]:
    """Normalize dotted version strings so '1.2.0' compares equal to '1.02.00'."""
    if not version:
        return ()
    parts: List[Any] = []
    for token in str(version).strip().split("."):
        token = token.strip()
        if token.isdigit():
            parts.append((0, int(token)))
        else:
            parts.append((1, token.lower()))
    return tuple(parts)


def versions_match(v1: Optional[str], v2: Optional[str]) -> bool:
    """Return True when two non-empty version strings represent the same normalized version."""
    n1 = normalize_version(v1)
    n2 = normalize_version(v2)
    return bool(n1 and n2 and n1 == n2)


def compare_module_values(
    source_cfg,
    imported_cfg,
    module_name: str,
    expected_pre_keys: Optional[Set[str]] = None,
) -> List[Dict[str, Any]]:
    """Compare source configuration values against imported Active values (W12)."""
    from .baseline.values import flatten, values_equal

    skip_keys = expected_pre_keys or set()
    src_flat = flatten(source_cfg, module_name)
    dst_flat = flatten(imported_cfg, module_name)
    diffs: List[Dict[str, Any]] = []
    for key in sorted(src_flat):
        if key in skip_keys:
            continue
        src_val = src_flat[key]
        if key not in dst_flat:
            diffs.append({
                "key": key,
                "kind": "missing",
                "source": src_val,
                "imported": None,
            })
        elif not values_equal(src_val, dst_flat[key]):
            diffs.append({
                "key": key,
                "kind": "different",
                "source": src_val,
                "imported": dst_flat[key],
            })
    return diffs


@dataclass
class SipFile:
    """A single ARXML/XDM file from SIP."""
    path: Path
    module: str  # Extracted from the file content, not from path
    content: Optional[bytes] = None
    role: str = "def"  # "def" (has ECUC-MODULE-DEF) | "config" (only value collections)


_COMPONENT_DIRS = ("Components", "DemoComponents")


def _is_sip_root(path: Optional[Path]) -> bool:
    return path is not None and any((path / name).is_dir() for name in _COMPONENT_DIRS)


def _sip_components(sip_root: Path):
    """Traverse grouping folders, stopping at component payloads."""
    for name in _COMPONENT_DIRS:
        for directory, children, _ in os.walk(sip_root / name):
            children.sort()
            # Match using the host filesystem's case rules. Once a component
            # is found, backups inside it are not additional components.
            if any((Path(directory) / marker).is_dir() for marker in ("BSWMD", "GeneratorMsr")):
                children.clear()
                yield Path(directory)


def _ecuc_path(dpa: Path, folder: Optional[Path], raw: str) -> Path:
    """Resolve DPA-relative and Folders/ECUC-relative references consistently."""
    ref = Path(raw.strip().replace("\\", "/"))
    direct = (dpa.parent / ref).resolve()
    if folder is None or ref.is_absolute():
        return direct
    alternate = (folder / ref).resolve()
    if alternate != direct and alternate.is_file():
        if direct.is_file():
            raise ValueError(f"Ambiguous ECUC path in {dpa}: {direct} and {alternate}")
        return alternate
    return direct


def _ecuc_entries(root) -> List[Tuple[str, str]]:
    """Index by the complete AUTOSAR value path, not the definition path."""
    return [
        (SipScanner._element_ar_path(elem) or "", (elem.findtext("{*}DEFINITION-REF") or "").strip())
        for elem in root.iter("{*}ECUC-MODULE-CONFIGURATION-VALUES")
    ]


def _read_ecuc_configurations(path: Path, selected_ref: Optional[str], module_name: str):
    from .parser.arxml_parser import ArxmlParser

    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    root = etree.parse(str(path), parser).getroot()
    if selected_ref:
        # Filter before parsing so inactive variants cannot affect selection,
        # merging, or EB provider discovery.
        for elem in list(root.iter("{*}ECUC-MODULE-CONFIGURATION-VALUES")):
            if SipScanner._element_ar_path(elem) != selected_ref:
                parent = elem.getparent()
                if parent is None:
                    return []
                parent.remove(elem)
    else:
        candidates = {
            ar_path for ar_path, _ in _ecuc_entries(root)
            if ar_path.rsplit("/", 1)[-1] == module_name
        }
        if len(candidates) > 1:
            raise ValueError(f"Ambiguous ECUC paths for {module_name} in {path}: {sorted(candidates)}")
    configs = ArxmlParser().parse_all_module_configurations(root)
    if selected_ref:
        return configs
    # A split may contain Active and the same definition's Pre/Rec blocks.
    # Match the configuration identity first, including repeated fragments
    # of that identity. Only infer by definition when no exact name exists.
    named = [cfg for cfg in configs if cfg.short_name == module_name]
    if named:
        return named
    return [cfg for cfg in configs if SipMerger._infer_value_collection_role(cfg.short_name) is None]


class DaVinciProject:
    """Parse real DaVinci .dpa XML and extract project metadata."""

    _STANDARD_EXTERNAL_DIRS = (
        "AUTOSAR",
        "InternalBehavior",
        "ServiceComponents",
        "Developer",
        "System",
        "ApplicationComponents",
    )

    def __init__(
        self,
        dpa_path: Path,
        derivative_uuid: Optional[str],
        derivative_name: Optional[str],
        sip_root: Optional[Path],
        module_definitions: Dict[str, str],
        ecuc_split_map: Dict[str, str],
        main_ecuc_file: Optional[str],
        active_modules: Optional[Set[str]] = None,
        bsw_impl_versions: Optional[Dict[str, str]] = None,
        external_model_sources: Optional[List[Path]] = None,
        ecuc_exclude_dir: Optional[Path] = None,
    ):
        self.dpa_path = Path(dpa_path)
        self.derivative_uuid = derivative_uuid
        self.derivative_name = derivative_name
        self.sip_root = sip_root
        self.module_definitions = module_definitions  # {name -> definition_ref}
        self.ecuc_split_map = ecuc_split_map  # {name -> ecuc_arxml_file}
        self.main_ecuc_file = main_ecuc_file
        self.active_modules = active_modules or set()
        self.bsw_impl_versions = bsw_impl_versions or {}
        self.external_model_sources: List[Path] = list(external_model_sources or [])
        self.ecuc_exclude_dir = ecuc_exclude_dir
        self.discovery_warnings: List[str] = []
        self._resolved_splits: Dict[str, Path] = {}
        self.active_config_paths: Dict[str, str] = {}
        self.main_ecuc_error: Optional[str] = None
        self.explicit_empty_selection = False

    @classmethod
    def from_file(cls, dpa_path: Path, *, sip_only: bool = False) -> "DaVinciProject":
        """Parse .dpa file.

        Args:
            dpa_path: Path to .dpa XML
            sip_only: Read just SIP and derivative metadata for whole-library export.

        Returns:
            DaVinciProject instance

        Raises:
            FileNotFoundError: If dpa_path doesn't exist
            etree.XMLSyntaxError: If XML is malformed
        """
        dpa_path = Path(dpa_path)
        if not dpa_path.exists():
            raise FileNotFoundError(f"DaVinci project not found: {dpa_path}")

        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        tree = etree.parse(str(dpa_path), parser)
        root = tree.getroot()
        # Normalize only the project's namespace. Vendor extensions with
        # identically named elements must not shadow DPA settings.
        namespace = etree.QName(root).namespace
        if namespace:
            for elem in root.iter(f"{{{namespace}}}*"):
                elem.tag = etree.QName(elem).localname

        # Extract SIP root (normalize Windows backslashes on POSIX hosts)
        discovery_warnings: List[str] = []
        sip_root = None
        sip_elem = root.find(".//Folders/SIP")
        if sip_elem is None:
            sip_elem = root.find(".//SIP")
        if sip_elem is not None and sip_elem.text:
            rel_path = sip_elem.text.strip().replace("\\", "/")
            try:
                sip_root = (dpa_path.parent / rel_path).resolve()
            except (OSError, ValueError) as exc:
                discovery_warnings.append(f"Invalid SIP path {rel_path}: {exc}")

        if not _is_sip_root(sip_root):
            candidates: List[Path] = []
            if sip_root is not None:
                candidates.extend(sip_root.parents)
                # Only inspect wrappers directly inside the declared location.
                # Never search recursively from an inferred ancestor or drive.
                if sip_root.is_dir() and sip_root != sip_root.parent and sip_root != Path.home():
                    try:
                        candidates.extend(sorted(p for p in sip_root.iterdir() if p.is_dir()))
                    except OSError as exc:
                        discovery_warnings.append(f"Cannot inspect SIP directory {sip_root}: {exc}")
            candidates.extend(dpa_path.resolve().parents)
            valid_roots = [p for p in dict.fromkeys(candidates) if p != p.parent and _is_sip_root(p)]
            if len(valid_roots) > 1:
                raise ValueError('Ambiguous corrected SIP roots: ' + ', '.join(p.as_posix() for p in valid_roots))
            if valid_roots:
                corrected = valid_roots[0]
                discovery_warnings.append(
                    f"SIP root corrected from {sip_root} to {corrected}; found Components/DemoComponents"
                )
                sip_root = corrected

        # Extract derivative info
        derivative_uuid = None
        derivative_name = None
        deriv_elem = root.find(".//Environment/Derivative[@UUID]")
        if deriv_elem is None:
            deriv_elem = root.find(".//Derivative[@UUID]")
        if deriv_elem is not None:
            derivative_uuid = deriv_elem.get("UUID")
            if deriv_elem.text:
                derivative_name = deriv_elem.text.strip()

        if sip_only:
            project = cls(dpa_path, derivative_uuid, derivative_name, sip_root, {}, {}, None)
            project.discovery_warnings = discovery_warnings
            return project

        # Extract module definitions from both ModuleDefinitionMappings and ECUC/Active/ModuleRef
        module_definitions: Dict[str, str] = {}
        for mapping in root.findall(".//ModuleDefinitionMappings/ModuleDefinitionMapping"):
            mod_name = mapping.get("ModuleConfigName", "").strip()
            def_ref = mapping.get("ModuleDefinitionRef", "").strip()
            if mod_name and def_ref:
                module_definitions[mod_name] = def_ref
        active_refs: Set[str] = set()
        for mod_ref in root.findall(".//ECUC/Active/ModuleRef"):
            mod_name = mod_ref.get("name", "").strip()
            def_ref = mod_ref.get("definitionRef", "").strip()
            if mod_name:
                active_refs.add(mod_name)
            if mod_name and def_ref and mod_name not in module_definitions:
                module_definitions[mod_name] = def_ref

        # Extract ECUC split mapping from both Splitter/Module and Entry schemas
        folder_text = (root.findtext(".//Folders/ECUC") or "").strip().replace("\\", "/")
        ecuc_exclude_dir = (dpa_path.parent / folder_text).resolve() if folder_text else None
        ecuc_split_map: Dict[str, str] = {}
        split_paths: Dict[str, Path] = {}

        def add_split(name: str, file_path: str) -> None:
            if not name or not file_path:
                discovery_warnings.append(f"Incomplete EcucSplitter mapping: {name!r}, {file_path!r}")
                return
            path = _ecuc_path(dpa_path, ecuc_exclude_dir, file_path)
            if name in split_paths and split_paths[name] != path:
                raise ValueError(f"Ambiguous ECUC files for {name}: {split_paths[name]} and {path}")
            split_paths[name] = path
            ecuc_split_map[name] = file_path

        for splitter in root.findall(".//EcucSplitter/Splitter"):
            file_path = splitter.get("File", "").strip().replace("\\", "/")
            for mod_elem in splitter.findall("Module"):
                add_split(mod_elem.get("Name", "").strip(), file_path)
        for entry in root.findall(".//EcucSplitter/Entry"):
            mod_name = entry.get("module", "").strip()
            file_path = entry.get("file", "").strip().replace("\\", "/")
            add_split(mod_name, file_path)

        # Extract main ECUC file
        main_ecuc_file = None
        active_elem = root.find(".//ECUC/Active")
        config_elem = root.find(".//EcucSplitter/Configuration")
        if config_elem is not None and config_elem.text and config_elem.text.strip():
            main_ecuc_file = config_elem.text.strip().replace("\\", "/")
        elif active_elem is not None and active_elem.text and active_elem.text.strip():
            main_ecuc_file = active_elem.text.strip().replace("\\", "/")

        # Explicit activation takes precedence over the inventory of available
        # mappings. An incomplete collection must be visible in the report.
        active_modules: Set[str] = set()
        active_config_paths: Dict[str, str] = {}
        has_collection = False
        main_error = None
        main_path = None
        ecuc_file_entries_cache: Dict[Path, List[Tuple[str, str]]] = {}
        if main_ecuc_file:
            main_path = _ecuc_path(dpa_path, ecuc_exclude_dir, main_ecuc_file)
            try:
                main_root = etree.parse(str(main_path), parser).getroot()
            except (OSError, etree.XMLSyntaxError, ValueError) as exc:
                main_error = f"Cannot read main ECUC {main_path}: {exc}"
                discovery_warnings.append(main_error)
            else:
                collections = list(main_root.iter("{*}ECUC-VALUE-COLLECTION"))
                has_collection = bool(collections)
                selected = active_elem.get("RootPackageName", "") if active_elem is not None else ""
                selected = selected.strip().rstrip("/")
                if len(collections) > 1 or (selected and has_collection):
                    collections = [
                        item for item in collections if SipScanner._element_ar_path(item) == selected
                    ]
                    if len(collections) != 1:
                        raise ValueError(
                            f"Ambiguous ECUC collections in {main_path}: RootPackageName={selected!r}"
                        )
                scope = collections[0] if collections else main_root
                for elem in scope.iter("{*}ECUC-MODULE-CONFIGURATION-VALUES-REF"):
                    ref = (elem.text or "").strip().replace("\\", "/").rstrip("/")
                    leaf = ref.rsplit("/", 1)[-1]
                    if leaf:
                        active_modules.add(leaf)
                        if ref.startswith("/"):
                            previous = active_config_paths.setdefault(leaf, ref)
                            if previous != ref:
                                raise ValueError(f"Ambiguous active ECUC paths for {leaf}: {previous} and {ref}")
                entries = _ecuc_entries(main_root)
                ecuc_file_entries_cache[main_path] = entries
                inline_names = set()
                for ar_path, definition in entries:
                    name = ar_path.rsplit("/", 1)[-1]
                    leaf = definition.rstrip("/").rsplit("/", 1)[-1]
                    named = name in module_definitions or name in split_paths or name in active_modules
                    inline_name = name if named else leaf or name
                    if inline_name in active_config_paths and active_config_paths[inline_name] != ar_path:
                        continue
                    if inline_name:
                        inline_names.add(inline_name)
                # A collection reference alone is not evidence of inline values.
                for name in sorted(inline_names & split_paths.keys()):
                    if not split_paths[name].is_file():
                        discovery_warnings.append(
                            f"{name}: missing {split_paths[name]}, using inline ECUC values from {main_path}"
                        )
                        split_paths[name] = main_path
                if not has_collection and not active_modules and not active_refs:
                    active_modules.update(inline_names)
                    active_modules.update(ecuc_split_map)
        if (has_collection or active_modules) and active_refs and active_refs != active_modules:
            discovery_warnings.append(
                f"ECUC/Active/ModuleRef differs from the main collection: {sorted(active_refs ^ active_modules)}"
            )
        if not has_collection and not active_modules:
            if active_elem is not None and not main_ecuc_file:
                active_modules = active_refs
            else:
                active_modules = active_refs or set(ecuc_split_map)
                if not active_modules and not main_ecuc_file:
                    active_modules.update(module_definitions)
        inactive = ecuc_split_map.keys() - active_modules
        if inactive:
            discovery_warnings.append(f"EcucSplitter modules outside active collection: {sorted(inactive)}")
        if not active_modules:
            discovery_warnings.append("No modules found in active ECUC")

        # Fallback: infer missing ModuleDefinitionMapping entries from split/main ECUC files
        # (some .dpa files omit MCAL entries like Can/Resource from ModuleDefinitionMappings).
        for mod_name in sorted(active_modules):
            if mod_name in module_definitions:
                continue
            ecuc_path = split_paths.get(mod_name, main_path)
            if ecuc_path is None or not ecuc_path.is_file():
                continue
            if ecuc_path not in ecuc_file_entries_cache:
                try:
                    ecuc_tree = etree.parse(str(ecuc_path), parser)
                    ecuc_file_entries_cache[ecuc_path] = _ecuc_entries(ecuc_tree.getroot())
                except (etree.XMLSyntaxError, OSError, ValueError) as exc:
                    discovery_warnings.append(f"Cannot infer ECUC definitions from {ecuc_path}: {exc}")
                    ecuc_file_entries_cache[ecuc_path] = []
            entries = ecuc_file_entries_cache[ecuc_path]
            selected_ref = active_config_paths.get(mod_name)
            if selected_ref:
                entries = [(path, ref) for path, ref in entries if path == selected_ref]
            # An exact configuration short name is stronger evidence than an
            # unrelated Pre/Rec block sharing only the definition leaf.
            exact = [dref for path, dref in entries if path.rsplit("/", 1)[-1] == mod_name and dref]
            matching = exact or [
                dref for _, dref in entries
                if dref.replace("\\", "/").rstrip("/").rsplit("/", 1)[-1] == mod_name
            ]
            definitions = sorted({dref.replace("\\", "/").rstrip("/") for dref in matching})
            if len(definitions) > 1:
                raise ValueError(
                    f"Ambiguous DPA definition for module {mod_name} in {ecuc_path} "
                    f"(project {dpa_path}): candidates {definitions}"
                )
            if definitions:
                module_definitions[mod_name] = definitions[0]

        # Extract BswImplSwVersion entries from BswImplVersionPersistor
        bsw_impl_versions: Dict[str, str] = {}
        persistor = root.find(
            ".//Settings[@Name='com.vector.cfg.gen.core.bswmdmigration.internal.service.BswImplVersionPersistor']"
        )
        if persistor is not None:
            for mod_settings in persistor.findall("Settings"):
                raw_name = (mod_settings.get("Name") or "").strip()
                if not raw_name:
                    continue
                ar_path = raw_name.replace("|", "/").rstrip("/")
                if not ar_path.startswith("/"):
                    ar_path = "/" + ar_path
                for setting in mod_settings.findall("Setting"):
                    if (setting.get("Name") or "").strip() == "BswImplSwVersion":
                        val = (setting.get("Value") or "").strip()
                        if val:
                            bsw_impl_versions[ar_path] = val
                        break

        # Collect non-ECUC external AUTOSAR model directories/files from .dpa
        def _resolve_dpa_rel(raw_path: Optional[str]) -> Optional[Path]:
            if not raw_path:
                return None
            norm = raw_path.strip().replace("\\", "/")
            if not norm:
                return None
            if norm.startswith("./"):
                norm = norm[2:]
            try:
                return (dpa_path.parent / norm).resolve()
            except (OSError, ValueError):
                return None

        dpa_root_resolved = dpa_path.parent.resolve()
        config_root_resolved = (dpa_root_resolved / "Config").resolve()

        def _is_ecuc_dir(cand: Path) -> bool:
            if ecuc_exclude_dir is not None and (cand == ecuc_exclude_dir or ecuc_exclude_dir in cand.parents):
                return True
            if ecuc_exclude_dir is not None:
                return False
            default_ecuc = (config_root_resolved / "ECUC").resolve()
            return cand == default_ecuc or default_ecuc in cand.parents

        external_model_sources: List[Path] = []
        seen_sources: Set[Path] = set()

        def _add_external_source(cand: Optional[Path]) -> None:
            if cand is None or not cand.exists() or _is_ecuc_dir(cand):
                return
            if cand not in seen_sources:
                seen_sources.add(cand)
                external_model_sources.append(cand)

        for tag_path in (
            ".//Folders/AUTOSAR",
            ".//Folders/BswInternalBehaviour",
            ".//Folders/ServiceComponents",
            ".//Folders/System",
            ".//Folders/ApplicationComponentFolders/ApplicationComponentFolder",
        ):
            for elem in root.findall(tag_path):
                if elem.text:
                    _add_external_source(_resolve_dpa_rel(elem.text))

        for section in (".//Input/*", ".//References/*"):
            for elem in root.findall(section):
                if not elem.text:
                    continue
                resolved = _resolve_dpa_rel(elem.text)
                if resolved is None or not resolved.exists():
                    continue
                if resolved.is_file():
                    if resolved.suffix.lower() == ".arxml":
                        _add_external_source(resolved)
                    parent = resolved.parent
                    if (
                        parent.is_dir()
                        and parent != dpa_root_resolved
                        and parent != config_root_resolved
                        and not _is_ecuc_dir(parent)
                    ):
                        _add_external_source(parent)
                elif resolved.is_dir():
                    _add_external_source(resolved)

        for sub_name in cls._STANDARD_EXTERNAL_DIRS:
            sub_dir = config_root_resolved / sub_name
            if sub_dir.is_dir():
                _add_external_source(sub_dir.resolve())

        project = cls(
            dpa_path=dpa_path,
            derivative_uuid=derivative_uuid,
            derivative_name=derivative_name,
            sip_root=sip_root,
            module_definitions=module_definitions,
            ecuc_split_map=ecuc_split_map,
            main_ecuc_file=main_ecuc_file,
            active_modules=active_modules,
            bsw_impl_versions=bsw_impl_versions,
            external_model_sources=external_model_sources,
            ecuc_exclude_dir=ecuc_exclude_dir,
        )
        project.discovery_warnings = discovery_warnings
        project._resolved_splits = split_paths
        project.active_config_paths = active_config_paths
        project.main_ecuc_error = main_error
        project.explicit_empty_selection = not active_modules and (has_collection or active_elem is not None)
        return project

    def external_model_files(self) -> List[Tuple[str, Path]]:
        """Discover non-ECUC ARXML files referenced by the DaVinci project.

        Returns:
            Sorted list of ``(rel_posix_under_system, abs_source_path)`` pairs,
            strictly excluding ECUC files.
        """
        dpa_root = self.dpa_path.parent.resolve()
        config_root = (dpa_root / "Config").resolve()

        excluded_dirs: List[Path] = []
        if self.ecuc_exclude_dir is not None:
            excluded_dirs.append(self.ecuc_exclude_dir.resolve())
        default_ecuc = (config_root / "ECUC").resolve()
        if self.ecuc_exclude_dir is None and default_ecuc.is_dir() and default_ecuc not in excluded_dirs:
            excluded_dirs.append(default_ecuc)

        excluded_files: Set[Path] = set()
        for rel in ([self.main_ecuc_file] if self.main_ecuc_file else []) + list(self.ecuc_split_map.values()):
            excluded_files.add(_ecuc_path(self.dpa_path, self.ecuc_exclude_dir, rel))

        def _is_excluded(resolved_file: Path) -> bool:
            if resolved_file in excluded_files:
                return True
            for ex_dir in excluded_dirs:
                if resolved_file == ex_dir or ex_dir in resolved_file.parents:
                    return True
            return False

        discovered: List[Path] = []
        seen_paths: Set[Path] = set()
        for src in self.external_model_sources:
            try:
                src_resolved = Path(src).resolve()
            except (OSError, ValueError):
                continue
            if src_resolved.is_file():
                candidates = [src_resolved]
            elif src_resolved.is_dir():
                candidates = sorted(
                    (p for p in src_resolved.rglob("*") if p.is_file()),
                    key=lambda p: p.as_posix(),
                )
            else:
                continue

            for cand in candidates:
                if cand.suffix.lower() != ".arxml":
                    continue
                try:
                    resolved = cand.resolve()
                except (OSError, ValueError):
                    continue
                if resolved in seen_paths or _is_excluded(resolved):
                    continue
                seen_paths.add(resolved)
                discovered.append(resolved)

        results: List[Tuple[str, Path]] = []
        used_rels: Set[str] = set()
        for resolved in discovered:
            rel_posix: str
            try:
                rel_posix = resolved.relative_to(config_root).as_posix()
            except ValueError:
                try:
                    rel_posix = resolved.relative_to(dpa_root).as_posix()
                except ValueError:
                    rel_posix = f"External/{resolved.parent.name}/{resolved.name}"

            if rel_posix in used_rels:
                stem = Path(rel_posix).stem
                suffix = Path(rel_posix).suffix
                parent_rel = Path(rel_posix).parent.as_posix()
                idx = 1
                while True:
                    candidate_name = f"{stem}_{idx}{suffix}"
                    candidate_rel = (
                        candidate_name if parent_rel in ("", ".") else f"{parent_rel}/{candidate_name}"
                    )
                    if candidate_rel not in used_rels:
                        rel_posix = candidate_rel
                        break
                    idx += 1
            used_rels.add(rel_posix)
            results.append((rel_posix, resolved))

        results.sort(key=lambda item: item[0])
        return results

    def resolve_ecuc_file(self, module_name: str) -> Optional[Path]:
        """Resolve the DaVinci ECUC ARXML path for ``module_name``, or main ECUC file."""
        rel = self.ecuc_split_map.get(module_name) or self.main_ecuc_file
        if not rel:
            return None
        candidate = self._resolved_splits.get(module_name) or _ecuc_path(self.dpa_path, self.ecuc_exclude_dir, rel)
        return candidate if candidate.is_file() else None

    def read_configurations(self, path: Path, module_name: str):
        return _read_ecuc_configurations(path, self.active_config_paths.get(module_name), module_name)

    def bsw_modules(self) -> List[str]:
        """Legacy namespace helper (/MICROSAR/); not used for production source arbitration."""
        return [name for name, defref in self.module_definitions.items()
                if defref.startswith("/MICROSAR/")]

    def mcal_modules(self) -> List[str]:
        """Legacy namespace helper (non-/MICROSAR/, non-/AUTOSAR/); not used for production source arbitration."""
        return [name for name, defref in self.module_definitions.items()
                if not defref.startswith("/MICROSAR/") and not defref.startswith("/AUTOSAR/")]


class SipScanner:
    """Scan SIP tree and group files by content (DEFINITION-REF), not by path.

    Real layout: vBRS files may live in DemoComponents/vBaseEnv/BSWMD/, not DemoComponents/vBRS/.
    Solution: walk component groups under Components and DemoComponents, parse each file,
    extract DEFINITION-REF, group by module name derived from def ref.
    """

    def __init__(self, sip_root: Path):
        self.sip_root = Path(sip_root)
        self.warnings: List[str] = []

    def scan_all_modules(self, derivative_uuid: Optional[str] = None) -> Dict[str, List["SipFile"]]:
        """Scan all BSWMD directories and return files grouped by module.

        Each file is classified:
        - role="def"   : contains ECUC-MODULE-DEF or BSW-IMPLEMENTATION
        - role="config": contains only ECUC-MODULE-CONFIGURATION-VALUES (pre/rec)

        Args:
            derivative_uuid: Optional derivative UUID used to filter chip-specific
                subdirectories via ``DerivativeMapping_<Module>.xml``.

        Returns:
            {module_name: [SipFile, ...]}
        """
        result: Dict[str, List[SipFile]] = {}

        self.warnings.clear()
        for component_dir in _sip_components(self.sip_root):
            bswmd_dir = component_dir / "BSWMD"
            for arxml_file in sorted(bswmd_dir.rglob("*.arxml"), key=lambda p: p.as_posix()):
                try:
                    entries = self._extract_modules_and_roles(arxml_file, self.warnings)
                    if not entries:
                        continue
                    content = arxml_file.read_bytes()
                    for module, role in entries:
                        result.setdefault(module, []).append(SipFile(
                            path=arxml_file, module=module, content=content, role=role,
                        ))
                except OSError as exc:
                    self.warnings.append(f"Cannot read SIP file {arxml_file}: {exc}")

        # Re-home IMPL-only modules (e.g. infixed MemMap ARXMLs without ECUC-MODULE-DEF
        # and without VENDOR-SPECIFIC-MODULE-DEF-REF) when their BSW-IMPLEMENTATION AR
        # path or unique package prefix matches a module that defines an ECUC-MODULE-DEF.
        def_modules: Dict[str, Dict[str, Set[str]]] = {}
        orphan_modules: Dict[str, Dict[str, Set[str]]] = {}
        for mod_name, sfiles in result.items():
            metas = [self._extract_file_partition_meta(sf, module_name=mod_name) for sf in sfiles]
            has_def = any(m["def_paths"] for m in metas)
            info = {
                "def_paths": {dp for m in metas for dp in m["def_paths"]},
                "impl_ar_paths": {p for m in metas for p in m["impl_ar_paths"]},
                "impl_def_refs": {r for m in metas for r in m["impl_def_refs"]},
                "pkg_prefixes": {
                    dp.rsplit("/", 1)[0] for m in metas for dp in m["def_paths"] if "/" in dp
                },
                "components": {
                    comp for sf in sfiles if (comp := SipMerger._component_name(sf.path))
                },
            }
            if has_def:
                def_modules[mod_name] = info
            elif info["impl_ar_paths"] or info["impl_def_refs"]:
                orphan_modules[mod_name] = info

        for orphan_mod, oinfo in sorted(orphan_modules.items()):
            candidates: Set[str] = set()
            for def_mod, dinfo in def_modules.items():
                if (oinfo["impl_ar_paths"] & dinfo["impl_ar_paths"]) or (
                    oinfo["impl_def_refs"] & dinfo["def_paths"]
                ):
                    candidates.add(def_mod)
            if not candidates and oinfo["impl_ar_paths"]:
                orphan_prefixes = {
                    p.rsplit("/", 1)[0] for p in oinfo["impl_ar_paths"] if "/" in p
                }
                for def_mod, dinfo in def_modules.items():
                    if orphan_prefixes & dinfo["pkg_prefixes"]:
                        candidates.add(def_mod)
            if not candidates and oinfo["components"]:
                for def_mod, dinfo in def_modules.items():
                    if oinfo["components"] & dinfo["components"]:
                        candidates.add(def_mod)
            if len(candidates) == 1:
                target_mod = next(iter(candidates))
                result[target_mod].extend(result.pop(orphan_mod))

        for module in list(result.keys()):
            result[module].sort(key=lambda f: str(f.path))
            if derivative_uuid:
                result[module] = self._filter_by_derivative_mapping(
                    module, result[module], derivative_uuid
                )

        return result

    def _filter_by_derivative_mapping(
        self, module_name: str, files: List[SipFile], derivative_uuid: str
    ) -> List[SipFile]:
        """Filter chip subdirectory files using ``DerivativeMapping_<Module>.xml``.

        Common module files directly under ``BSWMD/`` or ``BSWMD/<Module>/`` are
        always preserved; only files inside deeper chip-variant subdirectories are
        filtered by ``chip_folder``.
        """
        if not derivative_uuid or not files:
            return files

        component_roots = {parent.parent for f in files for parent in f.path.parents if parent.name == 'BSWMD'}
        folders = {}
        for component in sorted(component_roots, key=lambda p: p.as_posix()):
            mapping_file = component / 'GeneratorMsr' / f'DerivativeMapping_{module_name}.xml'
            if not mapping_file.is_file():
                continue
            try:
                chip_folder = self._get_chip_folder_from_mapping(mapping_file, derivative_uuid)
            except (etree.XMLSyntaxError, OSError) as exc:
                raise SipDerivativeMappingError(ar_path=f'/{module_name}',
                    reason=f'Failed to parse {mapping_file.name}: {exc}', file1=mapping_file) from exc
            if not chip_folder:
                raise SipDerivativeMappingError(ar_path=f'/{module_name}',
                    reason=f"Derivative UUID '{derivative_uuid}' not found in {mapping_file.name}", file1=mapping_file)
            folders[component] = chip_folder
        if not folders:
            return files
        if len(set(folders.values())) > 1:
            raise SipDerivativeMappingError(ar_path=f'/{module_name}',
                reason=f'Conflicting component derivative mappings: {folders}')

        filtered: List[SipFile] = []
        for f in files:
            component = next((parent.parent for parent in f.path.parents if parent.name == 'BSWMD'), None)
            chip_folder = folders.get(component)
            if chip_folder is None:
                filtered.append(f)
                continue
            parts = f.path.parts
            # Check relative path after BSWMD[/<module_name>]
            rel_parts: Tuple[str, ...] = ()
            for idx, part in enumerate(parts):
                if part == "BSWMD":
                    rel_parts = parts[idx + 1 :]
                    break
            if rel_parts and rel_parts[0] == module_name:
                rel_parts = rel_parts[1:]

            # Keep top-level common files (len <= 1) or files matching chip_folder
            folder_parts = tuple(chip_folder.replace('\\', '/').strip('/').split('/'))
            folder_matches = any(rel_parts[i:i + len(folder_parts)] == folder_parts for i in range(len(rel_parts)))
            if len(rel_parts) <= 1 or folder_matches:
                filtered.append(f)
        return filtered

    def scan_module(self, module_name: str, derivative_uuid: Optional[str] = None) -> List[SipFile]:
        """Get all SipFile for one module, optionally filtered by derivative UUID.

        If derivative_uuid is provided, loads only the chip folder specified in
        DerivativeMapping_<Module>.xml for that UUID (plus common BSWMD files).

        Args:
            module_name: Module name (e.g., "Os", "vBRS")
            derivative_uuid: Optional derivative UUID to filter chip folder

        Returns:
            List of SipFile matching the module and optional derivative
        """
        # Filter only the requested module so unrelated modules' mapping errors do not block single-module scans.
        all_by_module = self.scan_all_modules(derivative_uuid=None)
        files = all_by_module.get(module_name, [])
        if derivative_uuid:
            return self._filter_by_derivative_mapping(module_name, files, derivative_uuid)
        return files

    @staticmethod
    def _get_chip_folder_from_mapping(mapping_file: Path, derivative_uuid: str) -> Optional[str]:
        """从 DerivativeMapping XML 提取 UUID 对应的 chip 文件夹名。"""
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        tree = etree.parse(str(mapping_file), parser)
        root = tree.getroot()
        target_uuid = derivative_uuid.strip().lower()

        # Pattern 1: <Settings Name="<ChipFolder>"><Settings Name="<UUID>"><Setting Name="SIP_Folder" Value="..."/>
        for settings in root.iter():
            if not isinstance(settings.tag, str):
                continue
            if (settings.get("Name") or "").strip().lower() == target_uuid:
                for child in settings:
                    if (child.get("Name") or "") == "SIP_Folder" and child.get("Value"):
                        return child.get("Value").strip()
                parent = settings.getparent()
                if parent is not None and parent.get("Name"):
                    return parent.get("Name").strip()

        # Pattern 2: text node containing UUID
        for uuid_node in root.iter():
            if not isinstance(uuid_node.tag, str):
                continue
            if uuid_node.text and uuid_node.text.strip().lower() == target_uuid:
                chip_settings = uuid_node.getparent()
                if chip_settings is not None and chip_settings.get("Name"):
                    return chip_settings.get("Name").strip()

        return None

    @staticmethod
    def _extract_modules_and_roles(file_path: Path, warnings: Optional[List[str]] = None) -> List[Tuple[str, str]]:
        """Extract all module names present in an ARXML file with their role.

        Multi-definition BSWMD files such as ``Rte_bswmd.arxml`` (defining
        ``Rte``, ``RteCalculation``, ``RteChecks``) or ``LinIf_bswmd.arxml``
        (defining ``LinIf``, ``LinTp``) return every module they define in
        document order so callers can register and slice per module cleanly.
        """
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            tree = etree.parse(str(file_path), parser)
            root = tree.getroot()

            def_modules: List[str] = []
            impl_modules: List[str] = []
            cfg_modules: List[str] = []

            def _add_unique(lst: List[str], name: Optional[str]) -> None:
                if name and name not in lst:
                    lst.append(name)

            for elem in root.iter():
                if not isinstance(elem.tag, str):
                    continue

                tag = elem.tag.split('}')[-1] if '}' in elem.tag else elem.tag

                if tag == "ECUC-MODULE-DEF":
                    for child in elem:
                        c_tag = child.tag.split('}')[-1] if isinstance(child.tag, str) and '}' in child.tag else child.tag
                        if c_tag == "SHORT-NAME" and child.text:
                            _add_unique(def_modules, child.text.strip())
                            break

                elif tag == "BSW-IMPLEMENTATION":
                    vsmd_ref = None
                    impl_sn = None
                    for child in elem:
                        c_tag = child.tag.split('}')[-1] if isinstance(child.tag, str) and '}' in child.tag else child.tag
                        if c_tag == "VENDOR-SPECIFIC-MODULE-DEF-REFS":
                            for ref_child in child:
                                rc_tag = ref_child.tag.split('}')[-1] if isinstance(ref_child.tag, str) and '}' in ref_child.tag else ref_child.tag
                                if rc_tag == "VENDOR-SPECIFIC-MODULE-DEF-REF" and ref_child.text:
                                    vsmd_ref = ref_child.text.strip().rstrip("/")
                                    break
                        elif c_tag == "SHORT-NAME" and child.text:
                            impl_sn = child.text.strip()
                    if vsmd_ref:
                        _add_unique(impl_modules, vsmd_ref.rsplit("/", 1)[-1])
                    elif impl_sn:
                        _add_unique(impl_modules, impl_sn[:-5] if impl_sn.endswith("_Impl") else impl_sn)

                elif tag == "ECUC-MODULE-CONFIGURATION-VALUES":
                    cfg_mod = None
                    for child in elem:
                        c_tag = child.tag.split('}')[-1] if isinstance(child.tag, str) and '}' in child.tag else child.tag
                        if c_tag == "DEFINITION-REF" and child.text:
                            cfg_mod = child.text.strip().rstrip("/").rsplit("/", 1)[-1]
                            break
                    if not cfg_mod:
                        for child in elem:
                            c_tag = child.tag.split('}')[-1] if isinstance(child.tag, str) and '}' in child.tag else child.tag
                            if c_tag == "SHORT-NAME" and child.text:
                                cfg_mod = child.text.strip()
                                break
                    _add_unique(cfg_modules, cfg_mod)

            emitted: List[Tuple[str, str]] = []
            seen_mods: Set[str] = set()
            for m in def_modules:
                if m not in seen_mods:
                    emitted.append((m, "def"))
                    seen_mods.add(m)
            for m in impl_modules:
                if m not in seen_mods:
                    emitted.append((m, "def"))
                    seen_mods.add(m)
            for m in cfg_modules:
                if m not in seen_mods:
                    emitted.append((m, "config"))
                    seen_mods.add(m)
            return emitted

        except (etree.XMLSyntaxError, OSError) as exc:
            if warnings is not None:
                warnings.append(f"Cannot parse SIP file {file_path}: {exc}")
            return []

    @staticmethod
    def _extract_module_and_role(file_path: Path) -> tuple[Optional[str], str]:
        """Extract module name and classify the file's role.

        Returns:
            (module_name, role) where role is "def" if the file contains
            ECUC-MODULE-DEF or BSW-IMPLEMENTATION, or "config" if it only has
            CONFIGURATION-VALUES. Returns (None, "unknown") if no relevant elements.
        """
        entries = SipScanner._extract_modules_and_roles(file_path)
        return entries[0] if entries else (None, "unknown")

    @staticmethod
    def _extract_module_from_file(file_path: Path) -> Optional[str]:
        """Backward-compatible wrapper that returns module name."""
        name, _ = SipScanner._extract_module_and_role(file_path)
        return name

    @staticmethod
    def _element_ar_path(elem) -> Optional[str]:
        """Compute full AUTOSAR path ``/Pkg/.../ShortName`` for an ARXML element."""
        sn = None
        for child in elem:
            if isinstance(child.tag, str) and child.tag.rsplit("}", 1)[-1] == "SHORT-NAME" and child.text:
                sn = child.text.strip()
                break
        if not sn:
            return None
        segments = [sn]
        parent = elem.getparent()
        while parent is not None:
            if isinstance(parent.tag, str) and parent.tag.rsplit("}", 1)[-1] == "AR-PACKAGE":
                for child in parent:
                    if isinstance(child.tag, str) and child.tag.rsplit("}", 1)[-1] == "SHORT-NAME" and child.text:
                        segments.append(child.text.strip())
                        break
            parent = parent.getparent()
        return "/" + "/".join(reversed(segments))

    @staticmethod
    def _extract_file_partition_meta(
        sip_file: SipFile, module_name: Optional[str] = None
    ) -> Dict[str, List[str]]:
        """Extract definition, config, and BSW-IMPLEMENTATION paths/refs for variant partitioning."""
        empty: Dict[str, List[str]] = {
            "def_paths": [],
            "cfg_def_refs": [],
            "cfg_ar_paths": [],
            "impl_def_refs": [],
            "impl_ar_paths": [],
            "impl_cfg_refs": [],
        }
        if not sip_file.content:
            return empty
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.fromstring(sip_file.content, parser)
        except (etree.XMLSyntaxError, ValueError):
            return empty

        filter_def_impl = False
        filter_cfg = False
        if module_name:
            def_mods, impl_mods, cfg_mods = SipMerger._file_module_sets(root)
            filter_def_impl = len(def_mods) > 1 or (not def_mods and len(impl_mods) > 1)
            filter_cfg = filter_def_impl or len(cfg_mods) > 1

        def _append_unique(lst: List[str], value: Optional[str]) -> None:
            norm = value.strip().rstrip("/") if value else ""
            if norm and norm not in lst:
                lst.append(norm)

        meta = {k: [] for k in empty}
        for elem in root.iter():
            if not isinstance(elem.tag, str):
                continue
            tag = elem.tag.rsplit("}", 1)[-1]
            if tag == "ECUC-MODULE-DEF":
                if filter_def_impl and SipMerger._child_text(elem, "SHORT-NAME") != module_name:
                    continue
                _append_unique(meta["def_paths"], SipScanner._element_ar_path(elem))
            elif tag == "ECUC-MODULE-CONFIGURATION-VALUES":
                dref = None
                for child in elem:
                    if isinstance(child.tag, str) and child.tag.rsplit("}", 1)[-1] == "DEFINITION-REF" and child.text:
                        dref = child.text
                        break
                if filter_cfg:
                    cfg_mod = (
                        dref.strip().rstrip("/").rsplit("/", 1)[-1]
                        if dref and dref.strip()
                        else SipMerger._child_text(elem, "SHORT-NAME")
                    )
                    if cfg_mod != module_name:
                        continue
                _append_unique(meta["cfg_ar_paths"], SipScanner._element_ar_path(elem))
                if dref:
                    _append_unique(meta["cfg_def_refs"], dref)
            elif tag == "BSW-IMPLEMENTATION":
                if filter_def_impl and not SipMerger._impl_belongs_to_module(elem, module_name or ""):
                    continue
                _append_unique(meta["impl_ar_paths"], SipScanner._element_ar_path(elem))
                for child in elem:
                    if not isinstance(child.tag, str):
                        continue
                    c_tag = child.tag.rsplit("}", 1)[-1]
                    if c_tag == "VENDOR-SPECIFIC-MODULE-DEF-REFS":
                        for ref_child in child:
                            if isinstance(ref_child.tag, str) and ref_child.tag.rsplit("}", 1)[-1] == "VENDOR-SPECIFIC-MODULE-DEF-REF" and ref_child.text:
                                _append_unique(meta["impl_def_refs"], ref_child.text)
                    elif c_tag in ("PRECONFIGURED-CONFIGURATION-REFS", "RECOMMENDED-CONFIGURATION-REFS"):
                        for ref_child in child:
                            if isinstance(ref_child.tag, str) and ref_child.tag.rsplit("}", 1)[-1] in (
                                "PRECONFIGURED-CONFIGURATION-REF",
                                "RECOMMENDED-CONFIGURATION-REF",
                            ) and ref_child.text:
                                _append_unique(meta["impl_cfg_refs"], ref_child.text)
        return meta

    @staticmethod
    def _extract_file_def_and_cfg_refs(sip_file: SipFile) -> Tuple[List[str], List[str]]:
        """Extract ECUC-MODULE-DEF AR paths and ECUC-MODULE-CONFIGURATION-VALUES DEFINITION-REFs."""
        meta = SipScanner._extract_file_partition_meta(sip_file)
        return meta["def_paths"], meta["cfg_def_refs"]

    @staticmethod
    def _package_dir_name_for_def(mod_name: str, def_path: str, used: Set[str]) -> str:
        """Choose a filesystem-safe, unique package folder name for a definition AR path."""
        import re

        segs = [s for s in def_path.strip("/").split("/") if s]
        if len(segs) >= 3:
            qual = segs[-2]
            candidate = qual if qual.lower().startswith(mod_name.lower()) else f"{mod_name}__{qual}"
        elif len(segs) == 2:
            candidate = mod_name if segs[0] == "MICROSAR" else f"{mod_name}__{segs[0]}"
        else:
            candidate = mod_name

        candidate = re.sub(r"[^A-Za-z0-9_-]", "_", candidate) or mod_name
        unique = candidate
        idx = 2
        while unique in used:
            unique = f"{candidate}_{idx}"
            idx += 1
        used.add(unique)
        return unique

    @staticmethod
    def partition_module_files(
        mod_name: str, files: List[SipFile]
    ) -> List[Tuple[str, str, List[SipFile]]]:
        """Partition SIP files of ``mod_name`` into separate packages when multiple distinct
        ``ECUC-MODULE-DEF`` AR paths exist across different single-def files (e.g. ``CanTrcv``
        having ``CanTrcv_GenericCan``, ``CanTrcv_Tle9255``, etc.).

        Returns ``[(package_dir_name, module_short_name, files)]``.
        """
        meta: List[Tuple[SipFile, Dict[str, List[str]]]] = [
            (sf, SipScanner._extract_file_partition_meta(sf, module_name=mod_name))
            for sf in files
        ]

        def_groups: Dict[str, List[SipFile]] = {}
        def_group_metas: Dict[str, List[Dict[str, List[str]]]] = {}
        remaining: List[Tuple[SipFile, Dict[str, List[str]]]] = []
        for sf, m in meta:
            if len(m["def_paths"]) == 1:
                dp = m["def_paths"][0].rstrip("/")
                def_groups.setdefault(dp, []).append(sf)
                def_group_metas.setdefault(dp, []).append(m)
            else:
                remaining.append((sf, m))

        if len(def_groups) < 2:
            return [(mod_name, mod_name, list(files))]

        comp_to_defs: Dict[str, List[str]] = {}
        pkg_prefix_to_defs: Dict[str, List[str]] = {}
        impl_ar_to_defs: Dict[str, Set[str]] = {}
        impl_cfg_to_defs: Dict[str, Set[str]] = {}

        def _index_meta(dp: str, m: Dict[str, List[str]]) -> None:
            for ia in m["impl_ar_paths"]:
                impl_ar_to_defs.setdefault(ia, set()).add(dp)
            for cr in m["impl_cfg_refs"]:
                impl_cfg_to_defs.setdefault(cr, set()).add(dp)

        for dp in sorted(def_groups):
            if "/" in dp:
                pkg_prefix = dp.rsplit("/", 1)[0]
                pkg_prefix_to_defs.setdefault(pkg_prefix, [])
                if dp not in pkg_prefix_to_defs[pkg_prefix]:
                    pkg_prefix_to_defs[pkg_prefix].append(dp)
            for sf, m in zip(def_groups[dp], def_group_metas[dp]):
                _index_meta(dp, m)
                comp = SipMerger._component_name(sf.path)
                if comp:
                    lst = comp_to_defs.setdefault(comp, [])
                    if dp not in lst:
                        lst.append(dp)

        std_ref = f"/AUTOSAR/EcucDefs/{mod_name}"

        def _resolve_targets(sf: SipFile, m: Dict[str, List[str]], allow_fallback: bool) -> Tuple[List[str], bool]:
            explicit_refs = (set(m["cfg_def_refs"]) | set(m["impl_def_refs"])) - {std_ref}
            if explicit_refs:
                return [dp for dp in sorted(def_groups) if dp in explicit_refs], True

            matched: Set[str] = set()
            for ia in m["impl_ar_paths"]:
                matched.update(impl_ar_to_defs.get(ia, ()))
            for ca in m["cfg_ar_paths"]:
                matched.update(impl_cfg_to_defs.get(ca, ()))
            if matched:
                return sorted(matched), False

            if not allow_fallback:
                return [], False

            # Unique AR-package prefix match (e.g. /MICROSAR/CanTrcv_Tle9255)
            prefix_targets: Set[str] = set()
            for ar in m["impl_ar_paths"] + m["cfg_ar_paths"]:
                if "/" in ar:
                    prefix = ar.rsplit("/", 1)[0]
                    dps = pkg_prefix_to_defs.get(prefix, [])
                    if len(dps) == 1:
                        prefix_targets.add(dps[0])
            if prefix_targets:
                return sorted(prefix_targets), False

            comp = SipMerger._component_name(sf.path)
            if comp and comp in comp_to_defs:
                return list(comp_to_defs[comp]), False
            return [], False

        # Pass 1: assign explicitly-attributed fragments first so their BSW-IMPLEMENTATION
        # PRE/REC refs can inform Pass 2 for remaining fragments without explicit DEFINITION-REF.
        unresolved: List[Tuple[SipFile, Dict[str, List[str]]]] = []
        for sf, m in remaining:
            targets, had_explicit = _resolve_targets(sf, m, allow_fallback=False)
            if targets:
                for dp in targets:
                    def_groups[dp].append(sf)
                    _index_meta(dp, m)
            elif had_explicit:
                logger.warning(
                    "SIP partition for %s: skipping file %s with explicit ref(s) not matching any variant %s",
                    mod_name,
                    sf.path.name,
                    sorted((set(m["cfg_def_refs"]) | set(m["impl_def_refs"])) - {std_ref}),
                )
            else:
                unresolved.append((sf, m))

        for sf, m in unresolved:
            targets, _ = _resolve_targets(sf, m, allow_fallback=True)
            if targets:
                for dp in targets:
                    def_groups[dp].append(sf)
                    _index_meta(dp, m)
            else:
                logger.warning(
                    "SIP partition for %s: unmatched fragment %s left out of variant packages",
                    mod_name,
                    sf.path.name,
                )

        used_dirs: Set[str] = set()
        partitions: List[Tuple[str, str, List[SipFile]]] = []
        for dp in sorted(def_groups):
            pkg_dir = SipScanner._package_dir_name_for_def(mod_name, dp, used_dirs)
            grp_sorted = sorted(def_groups[dp], key=lambda f: str(f.path))
            partitions.append((pkg_dir, mod_name, grp_sorted))
        return partitions


class SipMerger:
    """Merge BSWMD files by AUTOSAR path with conflict detection."""

    _DEF_ELEMENT_TAGS = (
        "ECUC-MODULE-DEF",
        "BSW-IMPLEMENTATION",
        "ECUC-DEFINITION-COLLECTION",
        "MEMORY-SECTION-REFINEMENT",
    )
    _SCALAR_CONFLICT_FIELDS = (
        "SW-VERSION",
        "AR-RELEASE-VERSION",
        "VENDOR-ID",
        "VENDOR-API-INFIX",
    )
    _MERGEABLE_CONTAINER_TAGS = {
        "CONTAINERS",
        "RESOURCE-CONSUMPTION",
        "MEMORY-SECTIONS",
        "REQUIRED-ARTIFACTS",
        "ARTIFACT-DESCRIPTORS",
        "PRECONFIGURED-CONFIGURATION-REFS",
        "RECOMMENDED-CONFIGURATION-REFS",
        "SECTION-NAME-PREFIXS",
        "ADMIN-DATA",
        "SDGS",
    }

    @staticmethod
    def _component_name(path: Optional[Path]) -> Optional[str]:
        if path is None:
            return None
        parts = Path(path).parts
        for idx in reversed(range(len(parts))):
            if parts[idx] in _COMPONENT_DIRS and idx + 1 < len(parts):
                end = parts.index("BSWMD", idx) if "BSWMD" in parts[idx:] else idx + 2
                return "/".join(parts[idx:end])
        return None

    @staticmethod
    def _clone(elem) -> Any:
        return etree.fromstring(etree.tostring(elem))

    @staticmethod
    def _elem_signature(elem) -> bytes:
        try:
            return etree.tostring(elem, method="c14n")
        except Exception:
            return etree.tostring(elem)

    @staticmethod
    def _merge_collection_children(target_wrapper, src_wrapper) -> None:
        """Append non-duplicate children from src_wrapper into target_wrapper."""
        seen_signatures = {
            SipMerger._elem_signature(c)
            for c in target_wrapper if isinstance(c.tag, str)
        }
        existing_by_sn = {}
        for child in target_wrapper:
            if not isinstance(child.tag, str):
                continue
            sn = SipMerger._child_text(child, "SHORT-NAME")
            if sn:
                existing_by_sn[(SipMerger._local(child.tag), sn)] = child

        for child in src_wrapper:
            if not isinstance(child.tag, str):
                continue
            ctag = SipMerger._local(child.tag)
            sn = SipMerger._child_text(child, "SHORT-NAME")
            if sn and (ctag, sn) in existing_by_sn:
                # Recurse if container wrapper (e.g. MEMORY-SECTIONS inside RESOURCE-CONSUMPTION)
                existing_child = existing_by_sn[(ctag, sn)]
                if ctag in ("RESOURCE-CONSUMPTION", "ECUC-PARAM-CONF-CONTAINER-DEF"):
                    SipMerger._merge_def_children(existing_child, child)
                continue
            sig = SipMerger._elem_signature(child)
            if sig not in seen_signatures:
                seen_signatures.add(sig)
                target_wrapper.append(SipMerger._clone(child))

    @staticmethod
    def _merge_def_children(target_elem, src_elem) -> None:
        """Merge container-like child blocks of two compatible definition/impl elements."""
        existing_wrappers: Dict[str, Any] = {}
        for child in target_elem:
            if isinstance(child.tag, str):
                existing_wrappers[SipMerger._local(child.tag)] = child

        for child in src_elem:
            if not isinstance(child.tag, str):
                continue
            ctag = SipMerger._local(child.tag)
            if ctag in ("SHORT-NAME", *SipMerger._SCALAR_CONFLICT_FIELDS):
                if ctag not in existing_wrappers and (child.text or "").strip():
                    target_elem.append(SipMerger._clone(child))
                continue
            if ctag in SipMerger._MERGEABLE_CONTAINER_TAGS:
                if ctag not in existing_wrappers:
                    cloned = SipMerger._clone(child)
                    target_elem.append(cloned)
                    existing_wrappers[ctag] = cloned
                else:
                    if ctag == "RESOURCE-CONSUMPTION":
                        SipMerger._merge_def_children(existing_wrappers[ctag], child)
                    else:
                        SipMerger._merge_collection_children(existing_wrappers[ctag], child)
            elif ctag not in existing_wrappers:
                cloned = SipMerger._clone(child)
                target_elem.append(cloned)
                existing_wrappers[ctag] = cloned

    @staticmethod
    def _build_arxml_from_package_elements(
        root_tag: str,
        nsmap: Optional[dict],
        pkg_elements: Dict[str, List[Any]],
    ) -> bytes:
        """Assemble a normalized AUTOSAR XML document from {pkg_path: [elem, ...]}."""
        out_root = etree.Element(root_tag, nsmap=nsmap)
        root_pkgs = etree.SubElement(out_root, SipMerger._ns_tag(root_tag, "AR-PACKAGES"))
        pkg_nodes: Dict[str, Any] = {}

        def _ensure_package(pkg_path: str):
            norm = pkg_path.strip("/")
            if not norm:
                norm = "AUTOSAR"
            full = "/" + norm
            if full in pkg_nodes:
                return pkg_nodes[full]
            segments = norm.split("/")
            parent_pkgs = root_pkgs
            acc = ""
            node = None
            for seg in segments:
                acc = f"{acc}/{seg}"
                if acc not in pkg_nodes:
                    pkg_el = etree.SubElement(parent_pkgs, SipMerger._ns_tag(root_tag, "AR-PACKAGE"))
                    etree.SubElement(pkg_el, SipMerger._ns_tag(root_tag, "SHORT-NAME")).text = seg
                    pkg_nodes[acc] = pkg_el
                node = pkg_nodes[acc]
                # Find or prepare nested AR-PACKAGES only if more segments follow
                sub_pkgs = None
                for ch in node:
                    if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "AR-PACKAGES":
                        sub_pkgs = ch
                        break
                if sub_pkgs is None:
                    sub_pkgs = etree.SubElement(node, SipMerger._ns_tag(root_tag, "AR-PACKAGES"))
                parent_pkgs = sub_pkgs
            return node

        # Track order deterministically; clean unused trailing AR-PACKAGES wrappers afterward
        for pkg_path in sorted(pkg_elements):
            elems = pkg_elements[pkg_path]
            if not elems:
                continue
            pkg_el = _ensure_package(pkg_path)
            elements_el = None
            for ch in pkg_el:
                if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "ELEMENTS":
                    elements_el = ch
                    break
            if elements_el is None:
                # Insert ELEMENTS before AR-PACKAGES if AR-PACKAGES exists
                ar_pkgs_idx = next(
                    (i for i, ch in enumerate(pkg_el)
                     if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "AR-PACKAGES"),
                    None,
                )
                elements_el = etree.Element(SipMerger._ns_tag(root_tag, "ELEMENTS"))
                if ar_pkgs_idx is not None:
                    pkg_el.insert(ar_pkgs_idx, elements_el)
                else:
                    pkg_el.append(elements_el)
            for e in elems:
                elements_el.append(e)

        # Prune empty AR-PACKAGES elements
        for el in list(out_root.iter()):
            if isinstance(el.tag, str) and SipMerger._local(el.tag) == "AR-PACKAGES" and len(el) == 0:
                parent = el.getparent()
                if parent is not None:
                    parent.remove(el)

        return etree.tostring(out_root, encoding="utf-8", xml_declaration=True, pretty_print=True)

    @staticmethod
    def merge_module(files: List[SipFile], module_name: str) -> Optional[bytes]:
        """Merge multiple ARXML files for one module by AUTOSAR path.

        Raises SipMergeError on element type mismatch, scalar field conflicts,
        or duplicate ECUC-MODULE-DEF across different components.
        """
        if not files:
            return None

        merged = SipMerger.merge_definition(files, module_name)
        if merged is not None:
            return merged
        return files[0].content

    @staticmethod
    def _impl_vsmd_refs(impl_elem) -> List[str]:
        """Return normalized VENDOR-SPECIFIC-MODULE-DEF-REF strings for a BSW-IMPLEMENTATION."""
        refs: List[str] = []
        for child in impl_elem:
            if not isinstance(child.tag, str) or SipMerger._local(child.tag) != "VENDOR-SPECIFIC-MODULE-DEF-REFS":
                continue
            for ref_child in child:
                if (
                    isinstance(ref_child.tag, str)
                    and SipMerger._local(ref_child.tag) == "VENDOR-SPECIFIC-MODULE-DEF-REF"
                    and ref_child.text
                    and ref_child.text.strip()
                ):
                    refs.append(ref_child.text.strip().rstrip("/"))
        return refs

    @staticmethod
    def _impl_module_name(impl_elem) -> Optional[str]:
        """Derive the owning module short name for a BSW-IMPLEMENTATION element."""
        refs = SipMerger._impl_vsmd_refs(impl_elem)
        if refs:
            return refs[0].rsplit("/", 1)[-1] or None
        sn = SipMerger._child_text(impl_elem, "SHORT-NAME")
        if not sn:
            return None
        return sn[:-5] if sn.endswith("_Impl") else sn

    @staticmethod
    def _impl_belongs_to_module(impl_elem, module_name: str) -> bool:
        """Return True when a BSW-IMPLEMENTATION belongs to ``module_name``."""
        refs = SipMerger._impl_vsmd_refs(impl_elem)
        if refs:
            return any(r.rsplit("/", 1)[-1] == module_name for r in refs)
        sn = SipMerger._child_text(impl_elem, "SHORT-NAME")
        if not sn:
            return False
        derived = sn[:-5] if sn.endswith("_Impl") else sn
        return derived == module_name

    @staticmethod
    def _file_module_sets(root) -> Tuple[Set[str], Set[str], Set[str]]:
        """Collect distinct module names across defs, impls, and configs in one ARXML tree."""
        def_mods: Set[str] = set()
        impl_mods: Set[str] = set()
        cfg_mods: Set[str] = set()
        for elem in root.iter():
            if not isinstance(elem.tag, str):
                continue
            tag = SipMerger._local(elem.tag)
            if tag == "ECUC-MODULE-DEF":
                sn = SipMerger._child_text(elem, "SHORT-NAME")
                if sn:
                    def_mods.add(sn)
            elif tag == "BSW-IMPLEMENTATION":
                mod = SipMerger._impl_module_name(elem)
                if mod:
                    impl_mods.add(mod)
            elif tag == "ECUC-MODULE-CONFIGURATION-VALUES":
                dref = SipMerger._child_text(elem, "DEFINITION-REF")
                if dref:
                    leaf = dref.rstrip("/").rsplit("/", 1)[-1]
                    if leaf:
                        cfg_mods.add(leaf)
        return def_mods, impl_mods, cfg_mods

    @staticmethod
    def merge_definition(files: List[SipFile], module_name: str) -> Optional[bytes]:
        """Merge ECUC-MODULE-DEF / BSW-IMPLEMENTATION elements by AUTOSAR path.

        Detects conflicts:
        - Different element types at the same AUTOSAR path -> SipMergeError
        - Differing single-value fields (SW-VERSION, AR-RELEASE-VERSION, VENDOR-ID) -> SipMergeError
        - Duplicate ECUC-MODULE-DEF from different components -> SipMergeError
        """
        elements_by_ar_path: Dict[str, Tuple[str, Any, Optional[Path]]] = {}
        pkg_elements: Dict[str, List[Any]] = {}
        nsmap = None
        root_tag = None

        for sip_file in files:
            if not sip_file.content:
                continue
            try:
                parser = etree.XMLParser(resolve_entities=False, no_network=True)
                root = etree.fromstring(sip_file.content, parser)
            except (etree.XMLSyntaxError, ValueError):
                continue

            if nsmap is None:
                nsmap = root.nsmap
                root_tag = root.tag

            def_mods, impl_mods, _ = SipMerger._file_module_sets(root)
            is_multi = len(def_mods) > 1 or (not def_mods and len(impl_mods) > 1)

            for pkg in SipMerger._walk_packages(root):
                pkg_path = SipMerger._package_path(pkg)
                elements_el = None
                for ch in pkg:
                    if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "ELEMENTS":
                        elements_el = ch
                        break
                if elements_el is None:
                    continue

                for elem in elements_el:
                    if not isinstance(elem.tag, str):
                        continue
                    elem_tag = SipMerger._local(elem.tag)
                    if elem_tag == "ECUC-MODULE-CONFIGURATION-VALUES":
                        continue
                    if is_multi:
                        if elem_tag == "ECUC-MODULE-DEF":
                            if SipMerger._child_text(elem, "SHORT-NAME") != module_name:
                                continue
                        elif elem_tag == "BSW-IMPLEMENTATION":
                            if not SipMerger._impl_belongs_to_module(elem, module_name):
                                continue
                        else:
                            continue
                    if elem_tag not in SipMerger._DEF_ELEMENT_TAGS and not SipMerger._package_has_definition(pkg):
                        continue

                    sn = SipMerger._child_text(elem, "SHORT-NAME")
                    ar_path = f"{pkg_path}/{sn}" if sn else f"{pkg_path}/__{elem_tag}"

                    if ar_path not in elements_by_ar_path:
                        cloned = SipMerger._clone(elem)
                        elements_by_ar_path[ar_path] = (pkg_path, cloned, sip_file.path)
                        pkg_elements.setdefault(pkg_path, []).append(cloned)
                        continue

                    _, prev_elem, prev_file = elements_by_ar_path[ar_path]
                    if prev_file == sip_file.path:
                        continue

                    prev_tag = SipMerger._local(prev_elem.tag)
                    if prev_tag != elem_tag:
                        raise SipMergeError(
                            ar_path,
                            f"Element type mismatch ({prev_tag} vs {elem_tag})",
                            prev_file,
                            sip_file.path,
                        )

                    if elem_tag == "ECUC-MODULE-DEF":
                        c1 = SipMerger._component_name(prev_file)
                        c2 = SipMerger._component_name(sip_file.path)
                        if c1 and c2 and c1 != c2:
                            raise SipMergeError(
                                ar_path,
                                f"Duplicate ECUC-MODULE-DEF across components ({c1} vs {c2})",
                                prev_file,
                                sip_file.path,
                            )

                    for field_name in SipMerger._SCALAR_CONFLICT_FIELDS:
                        v1 = SipMerger._child_text(prev_elem, field_name)
                        v2 = SipMerger._child_text(elem, field_name)
                        if v1 is not None and v2 is not None and v1 != v2:
                            raise SipMergeError(
                                ar_path,
                                f"Conflicting {field_name} ({v1!r} vs {v2!r})",
                                prev_file,
                                sip_file.path,
                            )

                    SipMerger._merge_def_children(prev_elem, elem)

        if not pkg_elements or root_tag is None:
            return None

        return SipMerger._build_arxml_from_package_elements(root_tag, nsmap, pkg_elements)

    @staticmethod
    def _merge_xml_container_value(target_containers_el, src_container_el) -> None:
        """Recursively merge <ECUC-CONTAINER-VALUE> nodes by <SHORT-NAME>."""
        src_sn = SipMerger._child_text(src_container_el, "SHORT-NAME")
        existing = None
        if src_sn:
            for cand in target_containers_el:
                if not isinstance(cand.tag, str) or SipMerger._local(cand.tag) != "ECUC-CONTAINER-VALUE":
                    continue
                if SipMerger._child_text(cand, "SHORT-NAME") == src_sn:
                    existing = cand
                    break

        if existing is None:
            target_containers_el.append(SipMerger._clone(src_container_el))
            return

        def _ensure_child(parent, local_name: str):
            for ch in parent:
                if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == local_name:
                    return ch
            return etree.SubElement(parent, SipMerger._ns_tag(parent.tag, local_name))

        def _merge_value_children(
            src_wrapper,
            wrapper_tag: str,
            value_tag: str,
            kind_label: str,
        ) -> None:
            tgt_wrapper = _ensure_child(existing, wrapper_tag)
            tgt_elems = [e for e in tgt_wrapper if isinstance(e.tag, str)]
            src_elems = [e for e in src_wrapper if isinstance(e.tag, str)]

            # Count occurrences per DEFINITION-REF inside each side to detect multi-valued items
            tgt_def_counts: Dict[Optional[str], int] = {}
            for e in tgt_elems:
                d = SipMerger._child_text(e, "DEFINITION-REF")
                tgt_def_counts[d] = tgt_def_counts.get(d, 0) + 1
            src_def_counts: Dict[Optional[str], int] = {}
            for e in src_elems:
                d = SipMerger._child_text(e, "DEFINITION-REF")
                src_def_counts[d] = src_def_counts.get(d, 0) + 1

            seen_full = set()
            by_slot: Dict[Tuple[Optional[str], Optional[str]], Optional[str]] = {}
            for e in tgt_elems:
                d = SipMerger._child_text(e, "DEFINITION-REF")
                idx = SipMerger._child_text(e, "INDEX")
                val = SipMerger._child_text(e, value_tag)
                seen_full.add((d, idx, val))
                by_slot[(d, idx)] = val

            for e in src_elems:
                d = SipMerger._child_text(e, "DEFINITION-REF")
                idx = SipMerger._child_text(e, "INDEX")
                val = SipMerger._child_text(e, value_tag)
                full_sig = (d, idx, val)
                if full_sig in seen_full:
                    continue
                is_multi = (
                    idx is None
                    and (tgt_def_counts.get(d, 0) > 1 or src_def_counts.get(d, 0) > 1)
                )
                if not is_multi and (d, idx) in by_slot and by_slot[(d, idx)] != val:
                    raise SipMergeError(
                        f"{src_sn or ''}/{d or ''}",
                        f"Conflicting {kind_label} value ({by_slot[(d, idx)]!r} vs {val!r})",
                    )
                seen_full.add(full_sig)
                by_slot[(d, idx)] = val
                tgt_wrapper.append(SipMerger._clone(e))

        # Merge PARAMETER-VALUES
        src_params = next(
            (ch for ch in src_container_el
             if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "PARAMETER-VALUES"),
            None,
        )
        if src_params is not None:
            _merge_value_children(src_params, "PARAMETER-VALUES", "VALUE", "parameter")

        # Merge REFERENCE-VALUES
        src_refs = next(
            (ch for ch in src_container_el
             if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "REFERENCE-VALUES"),
            None,
        )
        if src_refs is not None:
            _merge_value_children(src_refs, "REFERENCE-VALUES", "VALUE-REF", "reference")

        # Merge SUB-CONTAINERS recursively
        src_subs = next(
            (ch for ch in src_container_el
             if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "SUB-CONTAINERS"),
            None,
        )
        if src_subs is not None:
            tgt_subs = _ensure_child(existing, "SUB-CONTAINERS")
            for sub in src_subs:
                if isinstance(sub.tag, str) and SipMerger._local(sub.tag) == "ECUC-CONTAINER-VALUE":
                    SipMerger._merge_xml_container_value(tgt_subs, sub)

    @staticmethod
    def _merge_xml_value_collection(target_elem, src_elem) -> None:
        """Merge a same-path ECUC-MODULE-CONFIGURATION-VALUES fragment into target_elem."""
        src_variant = SipMerger._child_text(src_elem, "IMPLEMENTATION-CONFIG-VARIANT")
        if src_variant and SipMerger._child_text(target_elem, "IMPLEMENTATION-CONFIG-VARIANT") is None:
            v_el = etree.Element(SipMerger._ns_tag(target_elem.tag, "IMPLEMENTATION-CONFIG-VARIANT"))
            v_el.text = src_variant
            target_elem.append(v_el)

        src_containers = next(
            (ch for ch in src_elem
             if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "CONTAINERS"),
            None,
        )
        if src_containers is None:
            return

        tgt_containers = next(
            (ch for ch in target_elem
             if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "CONTAINERS"),
            None,
        )
        if tgt_containers is None:
            tgt_containers = etree.SubElement(target_elem, SipMerger._ns_tag(target_elem.tag, "CONTAINERS"))

        for c in src_containers:
            if isinstance(c.tag, str) and SipMerger._local(c.tag) == "ECUC-CONTAINER-VALUE":
                SipMerger._merge_xml_container_value(tgt_containers, c)

    @staticmethod
    def _infer_value_collection_role(short_name: str) -> Optional[str]:
        """Conservatively infer 'pre' or 'rec' from an ECUC-MODULE-CONFIGURATION-VALUES SHORT-NAME."""
        sn_lower = (short_name or "").strip().lower()
        if not sn_lower:
            return None
        if (
            sn_lower.endswith("_pre")
            or "_pre_" in sn_lower
            or sn_lower.endswith("preconfiguration")
            or sn_lower.endswith("preconfig")
        ):
            return "pre"
        if (
            sn_lower.endswith("_rec")
            or "_rec_" in sn_lower
            or sn_lower.endswith("recconfiguration")
            or sn_lower.endswith("recommendedconfiguration")
            or sn_lower.endswith("recconfig")
        ):
            return "rec"
        return None

    @staticmethod
    def extract_value_collections(
        files: List[SipFile],
        module_name: str,
        *,
        warnings: Optional[List[str]] = None,
        skip_conflicting_unreferenced: bool = False,
    ) -> Dict[str, bytes]:
        """Split the value collections of all files into Pre / Rec / other documents.

        Same-path ``ECUC-MODULE-CONFIGURATION-VALUES`` across multiple files (e.g.
        multi-file Pre/Rec fragments) are merged recursively and preserved in their
        original ``AR-PACKAGE`` hierarchy.
        """
        pre_paths: Set[str] = set()
        rec_paths: Set[str] = set()
        raw_collections: Dict[str, List[Tuple[str, Any, Path, str]]] = {}
        nsmap = None
        root_tag = None

        for sip_file in files:
            if not sip_file.content:
                continue
            try:
                parser = etree.XMLParser(resolve_entities=False, no_network=True)
                root = etree.fromstring(sip_file.content, parser)
            except (etree.XMLSyntaxError, ValueError):
                continue

            if nsmap is None:
                nsmap = root.nsmap
                root_tag = root.tag

            def_mods, impl_mods, cfg_mods = SipMerger._file_module_sets(root)
            is_multi = len(def_mods) > 1 or len(cfg_mods) > 1 or (not def_mods and len(impl_mods) > 1)

            # Learn the Pre/Rec paths from every matching BSW-IMPLEMENTATION in the module
            for elem in root.iter():
                if not isinstance(elem.tag, str):
                    continue
                tag = SipMerger._local(elem.tag)
                if tag == "BSW-IMPLEMENTATION":
                    if is_multi and not SipMerger._impl_belongs_to_module(elem, module_name):
                        continue
                    for child in elem.iter():
                        if not isinstance(child.tag, str):
                            continue
                        c_tag = SipMerger._local(child.tag)
                        if c_tag == "PRECONFIGURED-CONFIGURATION-REF" and child.text:
                            norm = child.text.strip().rstrip("/")
                            if norm:
                                pre_paths.add(norm)
                        elif c_tag == "RECOMMENDED-CONFIGURATION-REF" and child.text:
                            norm = child.text.strip().rstrip("/")
                            if norm:
                                rec_paths.add(norm)

            # Collect all fragments per full AR path before role classification and merging
            for pkg in SipMerger._walk_packages(root):
                pkg_path = SipMerger._package_path(pkg)
                elements_el = next(
                    (ch for ch in pkg if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "ELEMENTS"),
                    None,
                )
                if elements_el is None:
                    continue
                for elem in elements_el:
                    if not isinstance(elem.tag, str):
                        continue
                    if SipMerger._local(elem.tag) != "ECUC-MODULE-CONFIGURATION-VALUES":
                        continue
                    short = SipMerger._child_text(elem, "SHORT-NAME")
                    if not short:
                        continue
                    if is_multi:
                        dref = SipMerger._child_text(elem, "DEFINITION-REF")
                        if dref:
                            if dref.rstrip("/").rsplit("/", 1)[-1] != module_name:
                                continue
                        elif not (short == module_name or short.startswith(f"{module_name}_")):
                            continue
                    ar_path = f"{pkg_path}/{short}" if pkg_path else f"/{short}"
                    raw_collections.setdefault(ar_path, []).append(
                        (pkg_path or f"/{module_name}", SipMerger._clone(elem), sip_file.path, short)
                    )

        if not raw_collections or root_tag is None:
            return {}

        has_auth_pre = any(p in raw_collections for p in pre_paths)
        has_auth_rec = any(p in raw_collections for p in rec_paths)

        buckets: Dict[str, Dict[str, List[Any]]] = {"pre": {}, "rec": {}, "values": {}}
        for ar_path in sorted(raw_collections):
            fragments = raw_collections[ar_path]
            pkg_path, merged_elem, _, short_name = fragments[0]
            inferred: Optional[str] = None
            if ar_path in pre_paths:
                role = "pre"
                is_auth = True
            elif ar_path in rec_paths:
                role = "rec"
                is_auth = True
            else:
                is_auth = False
                is_template = ar_path.startswith("/Templates/") or "_Template_" in short_name
                inferred = SipMerger._infer_value_collection_role(short_name)
                if is_template:
                    role = "values"
                elif inferred == "pre" and not has_auth_pre:
                    role = "pre"
                elif inferred == "rec" and not has_auth_rec:
                    role = "rec"
                else:
                    role = "values"

            try:
                for _, frag_elem, _, _ in fragments[1:]:
                    SipMerger._merge_xml_value_collection(merged_elem, frag_elem)
            except SipMergeError as exc:
                if is_auth or not skip_conflicting_unreferenced:
                    raise
                if warnings is not None:
                    src_names = ", ".join(sorted({frag[2].name for frag in fragments}))
                    warnings.append(
                        f"SIP 模块 {module_name} 跳过冲突的非权威值集合 {ar_path}（来源：{src_names}）：{exc}"
                    )
                continue

            if role == "values" and warnings is not None:
                src_names = ", ".join(sorted({frag[2].name for frag in fragments}))
                if ar_path.startswith("/Templates/") or "_Template_" in short_name:
                    warnings.append(
                        f"SIP 模块 {module_name} 跳过独立配置模板 {ar_path}（来源：{src_names}）"
                    )
                elif (inferred == "pre" and has_auth_pre) or (inferred == "rec" and has_auth_rec):
                    role_label = "Pre" if inferred == "pre" else "Rec"
                    warnings.append(
                        f"SIP 模块 {module_name} 跳过未关联的 {role_label} 值集合 {ar_path}（来源：{src_names}）："
                        f"已存在明确关联的 {role_label} 基线"
                    )
                else:
                    warnings.append(
                        f"SIP 模块 {module_name} 发现未关联且无法归类为 Pre/Rec 的值集合 {ar_path}（来源：{src_names}），已跳过基线导入"
                    )
            buckets[role].setdefault(pkg_path, []).append(merged_elem)

        result: Dict[str, bytes] = {}
        for role, grouped in buckets.items():
            if not grouped:
                continue
            result[role] = SipMerger._build_arxml_from_package_elements(root_tag, nsmap, grouped)
        return result

    @staticmethod
    def extract_bsw_implementation_metadata(
        files: List[SipFile], module_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """Extract structured BSW-IMPLEMENTATION metadata (W10) from SIP files.

        Returns a dict containing ``ar_path``, ``short_name``, ``sw_version``,
        ``ar_release_version``, ``vendor_id``, ``vendor_api_infix``,
        ``memory_sections``, ``required_artifacts``, ``preconfigured_refs``,
        and ``recommended_refs``. Empty dict if no ``BSW-IMPLEMENTATION`` is present.
        """
        meta: Dict[str, Any] = {}
        mem_sections: List[Dict[str, Any]] = []
        seen_sections: Set[str] = set()
        artifacts: List[Dict[str, Any]] = []
        seen_artifacts: Set[str] = set()
        pre_refs: List[str] = []
        rec_refs: List[str] = []

        for sip_file in files:
            if not sip_file.content:
                continue
            try:
                parser = etree.XMLParser(resolve_entities=False, no_network=True)
                root = etree.fromstring(sip_file.content, parser)
            except (etree.XMLSyntaxError, ValueError):
                continue

            is_multi = False
            if module_name:
                def_mods, impl_mods, _ = SipMerger._file_module_sets(root)
                is_multi = len(def_mods) > 1 or (not def_mods and len(impl_mods) > 1)

            for pkg in SipMerger._walk_packages(root):
                pkg_path = SipMerger._package_path(pkg)
                elements_el = next(
                    (ch for ch in pkg if isinstance(ch.tag, str) and SipMerger._local(ch.tag) == "ELEMENTS"),
                    None,
                )
                if elements_el is None:
                    continue
                for elem in elements_el:
                    if not isinstance(elem.tag, str) or SipMerger._local(elem.tag) != "BSW-IMPLEMENTATION":
                        continue
                    if is_multi and module_name and not SipMerger._impl_belongs_to_module(elem, module_name):
                        continue
                    sn = SipMerger._child_text(elem, "SHORT-NAME")
                    if sn and "short_name" not in meta:
                        meta["short_name"] = sn
                        meta["ar_path"] = f"{pkg_path}/{sn}" if pkg_path else f"/{sn}"
                    for field_key, tag_name in (
                        ("sw_version", "SW-VERSION"),
                        ("ar_release_version", "AR-RELEASE-VERSION"),
                        ("vendor_id", "VENDOR-ID"),
                        ("vendor_api_infix", "VENDOR-API-INFIX"),
                    ):
                        val = SipMerger._child_text(elem, tag_name)
                        if val and field_key not in meta:
                            meta[field_key] = val

                    for sub in elem.iter():
                        if not isinstance(sub.tag, str):
                            continue
                        stag = SipMerger._local(sub.tag)
                        if stag == "MEMORY-SECTION":
                            sec_name = SipMerger._child_text(sub, "SHORT-NAME") or ""
                            if sec_name and sec_name not in seen_sections:
                                seen_sections.add(sec_name)
                                opts = [
                                    (o.text or "").strip()
                                    for o in sub.iter()
                                    if isinstance(o.tag, str)
                                    and SipMerger._local(o.tag) == "OPTION"
                                    and (o.text or "").strip()
                                ]
                                mem_sections.append({
                                    "short_name": sec_name,
                                    "alignment": SipMerger._child_text(sub, "ALIGNMENT"),
                                    "sw_addr_method_ref": SipMerger._child_text(sub, "SW-ADDRMETHOD-REF"),
                                    "options": opts,
                                })
                        elif stag == "AUTOSAR-ENGINEERING-OBJECT":
                            art_label = SipMerger._child_text(sub, "SHORT-LABEL") or SipMerger._child_text(sub, "SHORT-NAME") or ""
                            art_cat = SipMerger._child_text(sub, "CATEGORY")
                            art_key = f"{art_label}|{art_cat or ''}"
                            if art_label and art_key not in seen_artifacts:
                                seen_artifacts.add(art_key)
                                artifacts.append({
                                    "short_label": art_label,
                                    "category": art_cat,
                                })
                        elif stag == "PRECONFIGURED-CONFIGURATION-REF" and sub.text:
                            ref = sub.text.strip()
                            if ref and ref not in pre_refs:
                                pre_refs.append(ref)
                        elif stag == "RECOMMENDED-CONFIGURATION-REF" and sub.text:
                            ref = sub.text.strip()
                            if ref and ref not in rec_refs:
                                rec_refs.append(ref)

        if not meta and not mem_sections and not artifacts and not pre_refs and not rec_refs:
            return {}

        meta["memory_sections"] = mem_sections
        meta["required_artifacts"] = artifacts
        meta["preconfigured_refs"] = pre_refs
        meta["recommended_refs"] = rec_refs
        return meta

    # --- small XML helpers -------------------------------------------------------------

    @staticmethod
    def _local(tag) -> str:
        return tag.split('}')[-1] if isinstance(tag, str) and '}' in tag else (tag if isinstance(tag, str) else "")

    @staticmethod
    def _ns_tag(root_tag: str, name: str) -> str:
        if isinstance(root_tag, str) and root_tag.startswith('{'):
            return '{' + root_tag[1:].split('}')[0] + '}' + name
        return name

    @staticmethod
    def _walk_packages(root):
        """Every AR-PACKAGE in document order (nested ones included)."""
        for elem in root.iter():
            if isinstance(elem.tag, str) and SipMerger._local(elem.tag) == "AR-PACKAGE":
                yield elem

    @staticmethod
    def _package_path(pkg) -> str:
        """Full AR path of a package, e.g. ``/MICROSAR/VTT``."""
        names = []
        node = pkg
        while node is not None:
            if isinstance(node.tag, str) and SipMerger._local(node.tag) == "AR-PACKAGE":
                short = SipMerger._child_text(node, "SHORT-NAME")
                if short:
                    names.append(short)
            node = node.getparent()
        return '/' + '/'.join(reversed(names)) if names else ''

    @staticmethod
    def _child_text(elem, name: str) -> Optional[str]:
        for child in elem:
            if isinstance(child.tag, str) and SipMerger._local(child.tag) == name:
                return (child.text or '').strip() or None
        return None

    @staticmethod
    def _package_has_definition(pkg) -> bool:
        for child in pkg:
            if not isinstance(child.tag, str):
                continue
            if SipMerger._local(child.tag) != "ELEMENTS":
                continue
            for elem in child:
                if not isinstance(elem.tag, str):
                    continue
                if SipMerger._local(elem.tag) in (
                        "ECUC-MODULE-DEF", "BSW-IMPLEMENTATION", "ECUC-DEFINITION-COLLECTION"):
                    return True
        return False

    @staticmethod
    def separate_definition_and_config(merged_arxml: bytes) -> tuple[Optional[bytes], Optional[bytes], Optional[bytes]]:
        """Backward-compatible helper: split one document into def / pre / rec.

        Only used by older call sites; the CLI uses :meth:`merge_definition` and
        :meth:`extract_value_collections`, which work across several files.
        """
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.fromstring(merged_arxml, parser)
            nsmap, root_tag = root.nsmap, root.tag

            # Build Pre/Rec path sets from BSW-IMPLEMENTATION references
            pre_paths: set = set()
            rec_paths: set = set()
            for elem in root.iter():
                if not isinstance(elem.tag, str):
                    continue
                tag = SipMerger._local(elem.tag)
                if tag == "BSW-IMPLEMENTATION":
                    for child in elem.iter():
                        if not isinstance(child.tag, str):
                            continue
                        c_tag = SipMerger._local(child.tag)
                        if c_tag == "PRECONFIGURED-CONFIGURATION-REF" and child.text:
                            pre_paths.add(child.text.strip())
                        elif c_tag == "RECOMMENDED-CONFIGURATION-REF" and child.text:
                            rec_paths.add(child.text.strip())

            def_has = False
            pre_elems: list = []
            rec_elems: list = []

            # Walk packages: separate definitions from value collections
            def_pkgs: list = []
            for pkg in SipMerger._walk_packages(root):
                has_def_child = SipMerger._package_has_definition(pkg)
                pkg_path = SipMerger._package_path(pkg)

                # Strip ECUC-MODULE-CONFIGURATION-VALUES out of def; collect them separately
                clean_pkg = etree.Element(pkg.tag, nsmap=pkg.nsmap)
                for child in pkg:
                    # Skip non-element nodes (comments, processing instructions) — their tag is a function
                    if not isinstance(child.tag, str):
                        continue
                    c_tag = SipMerger._local(child.tag)
                    if c_tag == "ELEMENTS":
                        elements_elem = etree.SubElement(clean_pkg, child.tag)
                        for sub in child:
                            # Skip non-element nodes
                            if not isinstance(sub.tag, str):
                                continue
                            s_tag = SipMerger._local(sub.tag)
                            if s_tag == "ECUC-MODULE-CONFIGURATION-VALUES":
                                # Route to pre/rec
                                sn = SipMerger._child_text(sub, "SHORT-NAME") or ""
                                ar_path = f"{pkg_path}/{sn}" if sn else ""
                                if ar_path and ar_path in pre_paths:
                                    pre_elems.append((etree.fromstring(etree.tostring(sub)), pkg_path))
                                elif ar_path and ar_path in rec_paths:
                                    rec_elems.append((etree.fromstring(etree.tostring(sub)), pkg_path))
                                # (If role unknown, skip — config files handle it)
                            else:
                                if s_tag in ("ECUC-MODULE-DEF", "BSW-IMPLEMENTATION", "ECUC-DEFINITION-COLLECTION"):
                                    def_has = True
                                elements_elem.append(etree.fromstring(etree.tostring(sub)))
                    else:
                        clean_pkg.append(etree.fromstring(etree.tostring(child)))

                if has_def_child:
                    def_pkgs.append(clean_pkg)

            # Build output documents
            def _make_doc(pairs_or_pkgs, is_packages=False):
                out = etree.Element(root_tag, nsmap=nsmap)
                packages = etree.SubElement(out, SipMerger._ns_tag(root_tag, "AR-PACKAGES"))
                if is_packages:
                    for pkg in pairs_or_pkgs:
                        packages.append(pkg)
                else:
                    # Group by package path
                    by_path: dict = {}
                    for elem, pkg_path in pairs_or_pkgs:
                        if pkg_path not in by_path:
                            by_path[pkg_path] = []
                        by_path[pkg_path].append(elem)
                    for path, elems in sorted(by_path.items()):
                        pkg_elem = etree.SubElement(packages, SipMerger._ns_tag(root_tag, "AR-PACKAGE"))
                        name = path.rsplit("/", 1)[-1] if "/" in path else path
                        etree.SubElement(pkg_elem, SipMerger._ns_tag(root_tag, "SHORT-NAME")).text = name
                        elements_elem = etree.SubElement(pkg_elem, SipMerger._ns_tag(root_tag, "ELEMENTS"))
                        for e in elems:
                            elements_elem.append(e)
                return etree.tostring(out, encoding='utf-8', xml_declaration=True, pretty_print=True)

            def_bytes = _make_doc(def_pkgs, is_packages=True) if def_has else None
            pre_bytes = _make_doc(pre_elems) if pre_elems else None
            rec_bytes = _make_doc(rec_elems) if rec_elems else None

            return def_bytes, pre_bytes, rec_bytes

        except Exception as e:
            logger.debug(f"Failed to separate ARXML: {e}")
            return None, None, None


class SipPackageWriter:
    """Write module package with correct schema."""

    @staticmethod
    def is_impl_only_without_def_ref(content: Optional[bytes]) -> bool:
        """Return True for implementation-only documents (e.g. *_MemMap.arxml) lacking any
        ECUC-MODULE-DEF or VENDOR-SPECIFIC-MODULE-DEF-REF."""
        if not content:
            return False
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.fromstring(content, parser)
        except (etree.XMLSyntaxError, ValueError):
            return False
        has_impl = False
        for elem in root.iter():
            tag = SipMerger._local(elem.tag)
            if tag == "ECUC-MODULE-DEF":
                return False
            if tag == "VENDOR-SPECIFIC-MODULE-DEF-REF" and (elem.text or "").strip():
                return False
            if tag == "BSW-IMPLEMENTATION":
                has_impl = True
        return has_impl

    @staticmethod
    def write_package(
        module_name: str,
        definition_content: bytes,
        pre_config: Optional[bytes] = None,
        rec_config: Optional[bytes] = None,
        output_dir: Optional[Path] = None,
        source_files: Optional[List[str]] = None,
        impl_metadata: Optional[Dict[str, Any]] = None,
        implementation_dir: Optional[str] = None,
        source_kind: str = "davinci",
        package_dir_name: Optional[str] = None,
    ) -> Path:
        """Write a module package with definition, pre, and rec unified under config/.

        Args:
            module_name: Module name (e.g., "Os")
            definition_content: ARXML bytes of ECUC-MODULE-DEF
            pre_config: Optional pre configuration ARXML
            rec_config: Optional rec configuration ARXML
            output_dir: Output directory; defaults to ./packages/<package_dir_name or module_name>
            source_files: Optional list of contributing SIP source file paths
            impl_metadata: Optional BSW-IMPLEMENTATION metadata dict
            implementation_dir: Optional POSIX path to SIP Implementation/ directory
            source_kind: Origin tag recorded under manifest ``origin.source``
            package_dir_name: Optional subdirectory name overriding ``module_name`` when
                multiple variant definitions share a module short name (e.g., ``CanTrcv_Tle9255``)

        Returns:
            Path to package root
        """
        dir_name = package_dir_name or module_name
        if output_dir is None:
            output_dir = Path.cwd() / "packages" / dir_name
        else:
            output_dir = Path(output_dir) / dir_name

        # Validate identity before any mkdir/write/unlink, including rewrites.
        # An implementation name/path alone is not evidence of a definition.
        identity_files = sorted(str(path) for path in (
            source_files or [output_dir / "config" / f"{module_name}.arxml"]
        ))
        try:
            def_ar_path = SipPackageWriter._extract_definition_path(definition_content, module_name) if definition_content else None
        except ValueError as exc:
            raise ValueError(f"{exc}; files {identity_files}") from exc
        if not def_ar_path:
            candidates: Set[str] = set()
            implementation_refs: Set[str] = set()
            try:
                parser = etree.XMLParser(resolve_entities=False, no_network=True)
                identity_root = etree.fromstring(definition_content, parser)
                for elem in identity_root.iter():
                    if SipMerger._local(elem.tag) == "ECUC-MODULE-DEF":
                        name = SipMerger._child_text(elem, "SHORT-NAME")
                        if name:
                            candidates.add(f"{SipMerger._package_path(elem)}/{name}")
                    elif SipMerger._local(elem.tag) == "BSW-IMPLEMENTATION":
                        for ref in elem.iter():
                            if SipMerger._local(ref.tag) == "VENDOR-SPECIFIC-MODULE-DEF-REF" and ref.text:
                                implementation_refs.add(ref.text.strip().replace("\\", "/").rstrip("/"))
            except (etree.XMLSyntaxError, ValueError):
                pass
            matching_refs = sorted(
                ref for ref in implementation_refs
                if ref.startswith("/") and ref.rsplit("/", 1)[-1] == module_name
            )
            # Only an implementation-only document may use external definition refs.
            if not candidates and len(matching_refs) == 1:
                def_ar_path = matching_refs[0]
                logger.warning(
                    "Module %s identity %s inferred from explicit VENDOR-SPECIFIC-MODULE-DEF-REF; files %s",
                    module_name, def_ar_path, identity_files,
                )
            else:
                raise ValueError(
                    f"Unresolved or ambiguous definition identity for module {module_name}; "
                    f"files {identity_files}; candidates {sorted(candidates | implementation_refs)}"
                )

        output_dir.mkdir(parents=True, exist_ok=True)
        config_dir = output_dir / "config"
        config_dir.mkdir(exist_ok=True)

        # Keep definition, Pre, and Rec files unified under config/
        files_list = []
        pre_list = []
        rec_list = []

        if definition_content:
            def_path = config_dir / f"{module_name}.arxml"
            def_path.write_bytes(definition_content)
            files_list.append(f"config/{module_name}.arxml")

        # Write pre/rec to config/ directory and index their AUTOSAR paths for manifest;
        # prune stale Pre/Rec files when absent on rewrite.
        pre_path = config_dir / f"{module_name}_Pre.arxml"
        if pre_config:
            pre_path.write_bytes(pre_config)
            files_list.append(f"config/{module_name}_Pre.arxml")
            pre_list.extend(SipPackageWriter._extract_collection_paths(pre_config))
        else:
            pre_path.unlink(missing_ok=True)

        rec_path = config_dir / f"{module_name}_Rec.arxml"
        if rec_config:
            rec_path.write_bytes(rec_config)
            files_list.append(f"config/{module_name}_Rec.arxml")
            rec_list.extend(SipPackageWriter._extract_collection_paths(rec_config))
        else:
            rec_path.unlink(missing_ok=True)

        if impl_metadata is None and definition_content:
            impl_metadata = SipMerger.extract_bsw_implementation_metadata(
                [SipFile(path=Path(f"{module_name}.arxml"), module=module_name, content=definition_content)],
                module_name=module_name,
            )

        manifest_path = output_dir / "module.json"
        existing_templates: Optional[str] = None
        if manifest_path.is_file():
            try:
                prev_data = json.loads(manifest_path.read_text(encoding="utf-8"))
                prev_templates = prev_data.get("templates")
                if isinstance(prev_templates, str) and prev_templates.strip():
                    if (output_dir / prev_templates).is_dir():
                        existing_templates = prev_templates
            except (OSError, ValueError, TypeError):
                pass

        # Write module.json matching load_manifest schema (replaces separate sources.json)
        manifest: Dict[str, Any] = {
            "schema": 1,
            "module": module_name,
            "definition": def_ar_path,
            "files": files_list,
            "pre": pre_list,
            "rec": rec_list,
        }
        if existing_templates is not None:
            manifest["templates"] = existing_templates
        elif (output_dir / "templates").is_dir():
            manifest["templates"] = "templates"
        if impl_metadata and impl_metadata.get("ar_path"):
            manifest["implementation_path"] = impl_metadata["ar_path"]
        if impl_metadata and impl_metadata.get("sw_version"):
            manifest["version"] = impl_metadata["sw_version"]
        if implementation_dir:
            manifest["implementation"] = str(implementation_dir).strip().replace("\\", "/")

        origin: Dict[str, Any] = {"source": source_kind}
        if source_files is not None:
            origin["source_files"] = sorted(str(s) for s in source_files)
        if impl_metadata:
            origin["implementation"] = impl_metadata
            if impl_metadata.get("sw_version"):
                origin["sw_version"] = impl_metadata["sw_version"]
        manifest["origin"] = origin

        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, sort_keys=True, ensure_ascii=False)
            f.write("\n")

        return output_dir

    @staticmethod
    def _extract_collection_paths(content: bytes) -> List[str]:
        """Extract full AUTOSAR paths of ECUC-MODULE-CONFIGURATION-VALUES elements."""
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.fromstring(content, parser)
        except (etree.XMLSyntaxError, ValueError):
            return []

        paths: List[str] = []
        for elem in root.iter():
            if not isinstance(elem.tag, str) or SipMerger._local(elem.tag) != "ECUC-MODULE-CONFIGURATION-VALUES":
                continue
            sn = SipMerger._child_text(elem, "SHORT-NAME")
            if not sn:
                continue
            segments = [sn]
            parent = elem.getparent()
            while parent is not None:
                if isinstance(parent.tag, str) and SipMerger._local(parent.tag) == "AR-PACKAGE":
                    pkg_sn = SipMerger._child_text(parent, "SHORT-NAME")
                    if pkg_sn:
                        segments.append(pkg_sn)
                parent = parent.getparent()
            ar_path = "/" + "/".join(reversed(segments))
            if ar_path not in paths:
                paths.append(ar_path)
        return paths

    @staticmethod
    def read_impl_metadata(package_dir: Path) -> Dict[str, Any]:
        """Read BSW-IMPLEMENTATION metadata (W10) for an ingested module package."""
        pkg_dir = Path(package_dir)

        manifest_path = pkg_dir / "module.json"
        if manifest_path.is_file():
            try:
                data = json.loads(manifest_path.read_text(encoding="utf-8"))
                origin = data.get("origin")
                if isinstance(origin, dict):
                    impl = origin.get("implementation")
                    if isinstance(impl, dict) and impl:
                        return impl
            except (OSError, ValueError, TypeError) as exc:
                logger.debug("Could not read implementation metadata from %s: %s", manifest_path, exc)

        # Backward compatibility for legacy packages that wrote sources.json
        sources_path = pkg_dir / "sources.json"
        if sources_path.is_file():
            try:
                data = json.loads(sources_path.read_text(encoding="utf-8"))
                impl = data.get("implementation")
                if isinstance(impl, dict) and impl:
                    return impl
            except (OSError, ValueError, TypeError) as exc:
                logger.debug("Could not read legacy sources.json from %s: %s", sources_path, exc)

        # Fallback: parse config/*.arxml and legacy def/*.arxml inside package_dir
        sip_files: List[SipFile] = []
        for sub_name in ("config", "def"):
            sub_dir = pkg_dir / sub_name
            if not sub_dir.is_dir():
                continue
            for arxml in sorted(sub_dir.glob("*.arxml")):
                try:
                    sip_files.append(SipFile(path=arxml, module=pkg_dir.name, content=arxml.read_bytes()))
                except OSError as exc:
                    logger.debug("Could not read %s for impl metadata: %s", arxml, exc)
        return SipMerger.extract_bsw_implementation_metadata(sip_files, module_name=pkg_dir.name) if sip_files else {}

    @staticmethod
    def _extract_definition_path(
        content: bytes, module_name: str, *, allow_unique_alternative: bool = False
    ) -> Optional[str]:
        """Resolve one complete definition identity, never by document order.

        A caller must explicitly permit a unique differently named definition.
        Distinct matching paths (or multiple unrelated alternatives) raise ValueError.
        """
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.fromstring(content, parser=parser)
        except (etree.XMLSyntaxError, ValueError):
            return None

        candidates: Set[str] = set()
        matching: Set[str] = set()
        for elem in root.iter():
            if SipMerger._local(elem.tag) != "ECUC-MODULE-DEF":
                continue
            name = SipMerger._child_text(elem, "SHORT-NAME")
            if not name:
                continue
            path = f"{SipMerger._package_path(elem)}/{name}"
            candidates.add(path)
            if name == module_name:
                matching.add(path)

        choices = matching or candidates
        if len(choices) > 1:
            raise ValueError(
                f"Ambiguous definition identity for module {module_name}: "
                f"candidates {sorted(choices)}"
            )
        if matching:
            return next(iter(matching))
        if candidates and allow_unique_alternative:
            path = next(iter(candidates))
            logger.warning(
                "Module %s uses explicitly permitted unique alternative definition %s",
                module_name, path,
            )
            return path
        return None


class McalResourceExtractor:
    """Extract MCAL resources from EB plugin Resource .properties files.

    Task 3：从 Components/<Module>/GeneratorMsr/resource/<chip>/ 的 .properties
    文件提取可用资源（如 Port.AvailableModule_0），生成 YAML 约束清单。
    """

    def __init__(self, sip_root: Path):
        """Initialize with SIP root directory.

        Args:
            sip_root: Path to SIP root (contains Components/, DemoComponents/)
        """
        self.sip_root = Path(sip_root)

    def extract_from_properties(
        self, properties_file: Path, record_source: bool = False
    ) -> Dict[str, Dict[str, str]]:
        """Extract resources from a single .properties file.

        Parses key=value or key:value format and groups by module name (prefix before dot).

        Args:
            properties_file: Path to .properties file
            record_source: When True, include ``"_source": <path>`` in each module dict.

        Returns:
            {module_name: {property_name: value, ...}, ...}
            Empty dict if file missing or parse error.
        """
        if not properties_file.exists():
            return {}

        resources: Dict[str, Dict[str, str]] = {}
        try:
            with open(properties_file, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    # Skip comments and empty lines
                    if not line or line.startswith("#"):
                        continue

                    # Parse key: value or key=value (EB format uses colons)
                    separator = None
                    if ":" in line:
                        separator = ":"
                    elif "=" in line:
                        separator = "="
                    else:
                        continue

                    key, value = line.split(separator, 1)
                    key = key.strip()
                    value = value.strip()

                    # Extract module name: "Port.AvailableModule_0" → ("Port", "AvailableModule_0")
                    if "." not in key:
                        continue

                    module_name, prop_name = key.split(".", 1)
                    if module_name not in resources:
                        resources[module_name] = {}

                    resources[module_name][prop_name] = value
        except Exception as e:
            logger.debug("Error parsing %s: %s", properties_file, e)

        if record_source:
            src = Path(properties_file).as_posix()
            for module_dict in resources.values():
                module_dict["_source"] = src

        return resources

    @staticmethod
    def _merge_chip_resources(
        all_resources: Dict[str, Dict[str, Dict[str, str]]],
        chip_name: str,
        resources: Dict[str, Dict[str, str]],
    ) -> None:
        chip_bucket = all_resources.setdefault(chip_name, {})
        for module_name, module_resources in resources.items():
            chip_bucket.setdefault(module_name, {}).update(module_resources)

    def _iter_resource_properties(self) -> List[Path]:
        """Find EB/SIP flat ``resource/*.properties`` files in bounded known locations."""
        if not self.sip_root.exists():
            return []

        candidates: List[Path] = []
        seen: set[Path] = set()

        def _collect_from_resource_dir(resource_dir: Path) -> None:
            if not resource_dir.is_dir():
                return
            for props_file in sorted(resource_dir.glob("*.properties"), key=lambda p: p.as_posix()):
                if not props_file.is_file():
                    continue
                if props_file.name == "resources.properties":
                    continue
                if props_file.name.casefold() == "build.properties":
                    continue
                resolved = props_file.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    candidates.append(props_file)

        _collect_from_resource_dir(self.sip_root / "resource")

        plugin_containers = (
            self.sip_root,
            self.sip_root / "plugins",
            self.sip_root / "Def" / "plugins",
            self.sip_root / "Define" / "EbPlugins" / "eclipse",
            self.sip_root / "Define" / "EbPlugins" / "eclipse" / "plugins",
            self.sip_root / "modules" / "eb",
            self.sip_root / "modules" / "davinci",
        )
        for container in plugin_containers:
            if not container.is_dir():
                continue
            for entry in sorted(container.iterdir(), key=lambda p: p.as_posix()):
                if entry.is_dir():
                    _collect_from_resource_dir(entry / "resource")

        for module_dir in _sip_components(self.sip_root):
            _collect_from_resource_dir(module_dir / "GeneratorMsr" / "resource")

        tp_dir = self.sip_root / "ThirdParty"
        if tp_dir.is_dir():
            for pkg_dir in sorted(tp_dir.iterdir(), key=lambda p: p.as_posix()):
                if not pkg_dir.is_dir():
                    continue
                for props_file in sorted(pkg_dir.rglob("*.properties"), key=lambda p: p.as_posix()):
                    if props_file.parent.name != "resource" or not props_file.is_file():
                        continue
                    if props_file.name == "resources.properties":
                        continue
                    if props_file.name.casefold() == "build.properties":
                        continue
                    resolved = props_file.resolve()
                    if resolved not in seen:
                        seen.add(resolved)
                        candidates.append(props_file)

        return sorted(candidates, key=lambda p: p.as_posix())

    def extract_all_chips_resources(self) -> Dict[str, Dict[str, Dict[str, str]]]:
        """Extract resources from SIP Components/DemoComponents GeneratorMsr/resource AND bounded EB resource/*.properties.

        Walks:
        1. ``Components/<Module>/GeneratorMsr/resource/<chip>/resources.properties`` and ``DemoComponents/...``
        2. Bounded ``resource/*.properties`` in SIP/plugin/ThirdParty directories (excluding ``resources.properties`` and ``build.properties``)

        Returns:
            {chip_name: {module_name: {property: value, ...}, ...}, ...}
        """
        from .hardware.tresos_properties_parser import parse_chip_name
        all_resources: Dict[str, Dict[str, Dict[str, str]]] = {}

        # 1. Walk each component's GeneratorMsr/resource/<chip>/resources.properties
        for module_dir in _sip_components(self.sip_root):
            resource_base = module_dir / "GeneratorMsr" / "resource"
            if not resource_base.is_dir():
                continue
            for chip_dir in sorted(resource_base.iterdir(), key=lambda p: p.as_posix()):
                if not chip_dir.is_dir():
                    continue
                chip_name = parse_chip_name(chip_dir.name).name
                props_file = chip_dir / "resources.properties"
                if props_file.exists():
                    resources = self.extract_from_properties(props_file)
                    if resources:
                        self._merge_chip_resources(all_resources, chip_name, resources)

        # 2. Walk bounded EB/SIP resource/*.properties layout
        for props_file in self._iter_resource_properties():
            chip_name = parse_chip_name(props_file.stem).name
            resources = self.extract_from_properties(props_file, record_source=True)
            if resources:
                self._merge_chip_resources(all_resources, chip_name, resources)

        return all_resources

    def extract_and_generate_yaml(
        self,
        chip_name: str,
        output_yaml: Path,
        all_resources: Optional[Dict[str, Dict[str, Dict[str, str]]]] = None,
    ) -> None:
        """Extract resources for one chip and generate YAML constraint file.

        Args:
            chip_name: Chip folder name (e.g., "Generic_CortexR52_ASIMD")
            output_yaml: Output YAML file path
            all_resources: Optional pre-extracted resources dict to avoid rescanning
        """
        if all_resources is None:
            all_resources = self.extract_all_chips_resources()

        if chip_name not in all_resources:
            logger.warning("Chip %s not found in resources", chip_name)
            chip_resources = {}
        else:
            chip_resources = all_resources[chip_name]

        # Generate YAML
        with open(output_yaml, "w", encoding="utf-8") as f:
            import yaml
            yaml.dump(chip_resources, f, default_flow_style=False, sort_keys=True)


@dataclass
class DaVinciImportReport:
    """Detailed report of a DaVinci project import (W12)."""

    source_dpa: str
    target_project: str
    project_file: str
    derivative_uuid: Optional[str] = None
    derivative_name: Optional[str] = None
    sip_root: Optional[str] = None
    mcal_source_dir: Optional[str] = None
    module_stats: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    skipped_mcal_modules: List[Dict[str, str]] = field(default_factory=list)
    skipped_existing_modules: List[Dict[str, str]] = field(default_factory=list)
    failed_modules: List[Tuple[str, str]] = field(default_factory=list)
    rejected_modules: List[str] = field(default_factory=list)
    unresolved_references: List[Dict[str, str]] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    mcal_resources_exported: List[str] = field(default_factory=list)
    report_files: List[str] = field(default_factory=list)
    pre_inconsistencies: List[Dict[str, Any]] = field(default_factory=list)
    version_mismatches: List[Dict[str, str]] = field(default_factory=list)
    value_diffs: List[Dict[str, Any]] = field(default_factory=list)
    external_model_files: List[str] = field(default_factory=list)
    external_model_elements: int = 0
    resolved_foreign_references: int = 0
    unresolved_foreign_references: List[Dict[str, str]] = field(default_factory=list)
    autoloaded_modules: List[Dict[str, str]] = field(default_factory=list)
    source_decisions: Dict[str, Dict[str, str]] = field(default_factory=dict)
    missing_ecuc_files: Dict[str, str] = field(default_factory=dict)

    @property
    def imported_count(self) -> int:
        return len(self.module_stats)

    def to_markdown(self) -> str:
        from datetime import datetime

        lines = [
            "# DaVinci 工程导入报告",
            "",
            f"- **生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"- **源工程 (.dpa)**：`{self.source_dpa}`",
            f"- **目标工程目录**：`{self.target_project}`",
            f"- **目标工程文件**：`{self.project_file}`",
            f"- **衍生芯片**：{self.derivative_name or '未指定'} (`{self.derivative_uuid or '无 UUID'}`)",
            f"- **SIP 根目录**：`{self.sip_root or '未指定'}`",
        ]
        if self.mcal_source_dir:
            lines.append(f"- **EB MCAL 来源**：`{self.mcal_source_dir}`")
        lines.extend([
            "",
            f"## 汇总：已导入 {self.imported_count} 个模块，"
            f"跳过 MCAL {len(self.skipped_mcal_modules)} 个，"
            + (
                f"跳过已有模块 {len(self.skipped_existing_modules)} 个，"
                if self.skipped_existing_modules
                else ""
            )
            + f"用户拒绝合并 {len(self.rejected_modules)} 个，"
            f"失败 {len(self.failed_modules)} 个，"
            f"Active/Pre 不一致 {len(self.pre_inconsistencies)} 处，"
            f"版本不一致 {len(self.version_mismatches)} 个，"
            f"逐参数核对差异 {len(self.value_diffs)} 处，"
            + (
                f"因引用补载 {len(self.autoloaded_modules)} 个，"
                if self.autoloaded_modules
                else ""
            )
            + f"未决引用 {len(self.unresolved_references)} 条",
            "",
        ])

        if self.module_stats:
            lines.extend([
                "## 已导入模块统计",
                "",
                "| 模块 | 配置来源 | 定义路径 | 容器数 | 参数数 | 引用数 |",
                "|---|---|---|---:|---:|---:|",
            ])
            for mod in sorted(self.module_stats):
                st = self.module_stats[mod]
                lines.append(
                    f"| {mod} | {st.get('config_source', '')} | "
                    f"`{st.get('definition', '')}` | {st.get('containers', 0)} | "
                    f"{st.get('parameters', 0)} | {st.get('references', 0)} |"
                )
            lines.append("")

        if self.autoloaded_modules:
            lines.extend([
                "## 因引用而补载的模块",
                "",
                "以下模块未在 .dpa 中启用，但被已导入模块引用，已使用 SIP 包的 Pre/Rec 基线补载：",
                "",
                "| 模块 | 引用方 | 引用路径 |",
                "|---|---|---|",
            ])
            for item in self.autoloaded_modules:
                lines.append(
                    f"| {item['module']} | {item['referenced_by']} | `{item['reference_path']}` |"
                )
            lines.append("")

        if self.skipped_mcal_modules:
            lines.extend(["## 已跳过的 DaVinci MCAL 模块", ""])
            for item in self.skipped_mcal_modules:
                lines.append(f"- **{item['module']}**：{item['reason']}")
            lines.append("")

        if self.skipped_existing_modules:
            lines.extend(["## 已跳过的已有模块", ""])
            for item in self.skipped_existing_modules:
                lines.append(f"- **{item['module']}**：{item['reason']}")
            lines.append("")

        if self.rejected_modules:
            lines.extend(["## 用户拒绝基线合并的模块", ""])
            for mod in self.rejected_modules:
                lines.append(f"- {mod}")
            lines.append("")

        if self.failed_modules:
            lines.extend(["## 导入失败的模块", ""])
            for mod, err in self.failed_modules:
                lines.append(f"- **{mod}**：{err}")
            lines.append("")

        if self.unresolved_references:
            lines.extend(["## 未决跨模块引用", ""])
            for ref in self.unresolved_references:
                lines.append(
                    f"- `{ref.get('module', '')}` / `{ref.get('container', '')}`."
                    f"`{ref.get('reference', '')}` -> `{ref.get('target', '')}`：{ref.get('message', '')}"
                )
            lines.append("")

        if self.warnings:
            lines.extend(["## 警告", ""])
            for w in self.warnings:
                lines.append(f"- {w}")
            lines.append("")

        if self.pre_inconsistencies:
            lines.extend([
                "## Active 与 Pre 不一致项",
                "",
                "| 模块 | 类型 | 路径键 | 源 Active 值 | Pre 预设值 |",
                "|---|---|---|---|---|",
            ])
            for item in self.pre_inconsistencies:
                lines.append(
                    f"| {item.get('module', '')} | {item.get('kind', '')} | "
                    f"`{item.get('key', '')}` | `{item.get('active', '')}` | `{item.get('pre', '')}` |"
                )
            lines.append("")

        if self.version_mismatches:
            lines.extend([
                "## BswImplSwVersion 版本不一致",
                "",
                "| 模块 | 定义路径 | DaVinci .dpa 版本 | 入库包版本 |",
                "|---|---|---|---|",
            ])
            for item in self.version_mismatches:
                lines.append(
                    f"| {item.get('module', '')} | `{item.get('definition', '')}` | "
                    f"`{item.get('dpa_version', '')}` | `{item.get('package_version', '')}` |"
                )
            lines.append("")

        if self.value_diffs:
            lines.extend([
                "## 导入配置逐参数核对差异",
                "",
                "| 模块 | 来源 | 差异类型 | 路径键 | 源值 | 导入后值 |",
                "|---|---|---|---|---|---|",
            ])
            for item in self.value_diffs:
                lines.append(
                    f"| {item.get('module', '')} | {item.get('source', '')} | {item.get('kind', '')} | "
                    f"`{item.get('key', '')}` | `{item.get('source_value', item.get('source', ''))}` | "
                    f"`{item.get('imported', '')}` |"
                )
            lines.append("")

        if (
            self.external_model_files
            or self.resolved_foreign_references
            or self.unresolved_foreign_references
        ):
            lines.extend([
                "## 外部非 ECUC 模型归档与外部引用解析",
                "",
                f"- **已归档外部 ARXML 文件数**：{len(self.external_model_files)}",
                f"- **已索引外部模型元素数**：{self.external_model_elements}",
                f"- **已解析外部引用 (Foreign/Instance Ref)**：{self.resolved_foreign_references}",
                f"- **未解析外部引用**：{len(self.unresolved_foreign_references)}",
                "",
            ])
            if self.unresolved_foreign_references:
                for item in self.unresolved_foreign_references[:30]:
                    lines.append(
                        f"- `{item.get('module', '')}` / `{item.get('container', '')}`."
                        f"`{item.get('reference', '')}` -> `{item.get('target', '')}`"
                    )
                if len(self.unresolved_foreign_references) > 30:
                    remaining = len(self.unresolved_foreign_references) - 30
                    lines.append(f"- ... 其余 {remaining} 条已省略")
                lines.append("")

        if self.source_decisions:
            lines.extend(['## 模块来源裁决', ''])
            for name, decision in sorted(self.source_decisions.items()):
                lines.append(f"- `{name}`: {decision['status']} / `{decision['definition']}` — {decision['reason']}")
            lines.append('')
        return "\n".join(lines)


class DaVinciProjectImporter:
    """Import a DaVinci XML .dpa project (BSW definitions + active ECUC values + optional EB MCAL) into Format 8."""

    @staticmethod
    def _locate_eb_plugins_dir(mcal_source_dir: Path) -> Optional[Path]:
        from . import eb_import

        discovery = eb_import.discover_plugins_dirs(Path(mcal_source_dir))
        if len(discovery.candidates) > 1:
            raise ValueError('Ambiguous EB plugin roots: ' + ', '.join(p.as_posix() for p in discovery.candidates))
        return discovery.candidates[0] if discovery.candidates else None

    @staticmethod
    def _extract_module_config(
        ecuc_file: Path,
        module_name: str,
        expected_def_ref: Optional[str],
        selected_ref: Optional[str] = None,
    ):
        """Parse ``ecuc_file`` and extract the configuration block(s) for ``module_name``."""
        from .config_manager import merge_module_configurations

        configs = _read_ecuc_configurations(ecuc_file, selected_ref, module_name)
        if not configs:
            return None

        norm_expected = (expected_def_ref or "").rstrip("/")
        canonical_module = (
            norm_expected.rsplit("/", 1)[-1] if norm_expected else module_name
        ) or module_name
        std_ref = f"/AUTOSAR/EcucDefs/{canonical_module}" if canonical_module else ""
        is_specific_def = bool(
            canonical_module
            and norm_expected
            and norm_expected != std_ref
            and not norm_expected.startswith("/__STUB__/")
        )

        if is_specific_def:
            exact_matches = [
                cfg for cfg in configs
                if (cfg.definition_ref or "").rstrip("/") == norm_expected
            ]
            if exact_matches:
                return merge_module_configurations(exact_matches)

        matches = []
        mismatched_vendor_defs = set()
        match_names = {n for n in (module_name, canonical_module) if n}
        for cfg in configs:
            cfg_def = (cfg.definition_ref or "").rstrip("/")
            def_leaf = cfg_def.rsplit("/", 1)[-1] if cfg_def else ""
            if not (cfg.short_name in match_names or def_leaf in match_names):
                continue
            if is_specific_def and cfg_def and cfg_def != std_ref:
                mismatched_vendor_defs.add(cfg_def)
                continue
            matches.append(cfg)

        if matches:
            return merge_module_configurations(matches)
        if mismatched_vendor_defs:
            raise ValueError(
                f"{ecuc_file.name}: no configuration matching variant definition "
                f"'{norm_expected}' (found incompatible vendor definition(s): "
                f"{', '.join(sorted(mismatched_vendor_defs))})"
            )
        return None

    @staticmethod
    def _count_module_items(configuration) -> Dict[str, int]:
        containers = 0
        parameters = 0
        references = 0

        def walk(c):
            nonlocal containers, parameters, references
            containers += 1
            parameters += len(c.parameter_values) + sum(
                len(v) for v in c.multi_parameter_values.values()
            )
            references += len(c.reference_values) + sum(
                len(v) for v in c.multi_reference_values.values()
            )
            for sub in c.sub_containers:
                walk(sub)

        parameters += len(getattr(configuration, "parameter_values", {}))
        for top in getattr(configuration, "containers", []):
            walk(top)
        return {
            "containers": containers,
            "parameters": parameters,
            "references": references,
        }

    @classmethod
    def import_project(
        cls,
        workspace_manager,
        dpa_path: Path,
        target_dir: Optional[Path] = None,
        project_name: Optional[str] = None,
        mcal_source_dir: Optional[Path] = None,
        eb_plugins_dir: Optional[Path] = None,
        eb_values_dir: Optional[Path] = None,
        selected_eb_modules: Optional[Set[str]] = None,
        include_resources: bool = False,
        sip_library_dir: Optional[Path] = None,
        confirm=None,
        into_project: Optional[Any] = None,
        on_conflict: str = "auto",
        autoload_referenced_modules: bool = True,
        reuse_eb_libraries: bool = True,
    ) -> Tuple[Any, DaVinciImportReport]:
        """Import a DaVinci .dpa project into a new or existing Format 8 WorkspaceProject."""
        from . import project_paths
        from .config_manager import ProjectType
        from .davinci_import_transaction import check_destination, import_transaction
        from .davinci_source_resolution import SipPackageChanges

        if on_conflict not in ("auto", "keep", "replace"):
            raise ValueError(
                f"Unknown conflict policy: {on_conflict!r} (expected 'auto', 'keep', or 'replace')"
            )

        dpa_path = Path(dpa_path)
        dv = DaVinciProject.from_file(dpa_path)
        if dv.main_ecuc_error:
            raise ValueError(dv.main_ecuc_error)
        if sip_library_dir is not None:
            if not Path(sip_library_dir).is_dir():
                raise FileNotFoundError(f"SIP library directory not found: {sip_library_dir}")
        elif not _is_sip_root(dv.sip_root):
            raise FileNotFoundError(f"SIP root not found for DaVinci project: {dv.sip_root}")
        # Reject ambiguous root intent before mutating an existing project's
        # metadata, directories, archives or library registrations.
        eff_plugins_dir = (
            Path(eb_plugins_dir)
            if eb_plugins_dir is not None
            else (Path(mcal_source_dir) if mcal_source_dir is not None else None)
        )
        eff_values_dir = (
            Path(eb_values_dir)
            if eb_values_dir is not None
            else (Path(mcal_source_dir) if mcal_source_dir is not None else None)
        )
        if eff_plugins_dir is not None:
            cls._locate_eb_plugins_dir(eff_plugins_dir)
        previous_wm_project = workspace_manager.current_project

        if into_project is not None:
            if getattr(into_project, "format_version", 0) < 8 or into_project.path is None:
                raise ValueError("只能合并到已保存的 Format 8 工程中")
            new_project = into_project
            out_dpa = new_project.path
            project_root = project_paths.project_root(new_project)
        else:
            if target_dir is None:
                raise ValueError("target_dir is required when into_project is not specified")
            proj_name = (project_name or dpa_path.stem or "DaVinciImport").strip()
            if not proj_name or proj_name in (".", "..") or Path(proj_name).name != proj_name or "\\" in proj_name:
                raise ValueError(f"无效的工程名称：{proj_name!r}")
            project_root = Path(target_dir) / proj_name
            out_dpa = project_root / f"{proj_name}.dpa"

        check_destination(dpa_path, out_dpa, merging=into_project is not None)
        try:
            if into_project is None:
                new_project = workspace_manager.create_project(name=proj_name, path=out_dpa, format_version=8)
                new_project.project_type = ProjectType.VECTOR
            with import_transaction(new_project, merging=into_project is not None):
                if dv.derivative_uuid:
                    new_project.derivative_uuid = dv.derivative_uuid
                if dv.derivative_name:
                    new_project.derivative_name = dv.derivative_name
                sip_changes = SipPackageChanges(new_project)
                try:
                    return cls._populate_davinci_project(
                        sip_changes=sip_changes,
                        workspace_manager=workspace_manager,
                        dv=dv,
                        dpa_path=dpa_path,
                        new_project=new_project,
                        project_root=project_root,
                        out_dpa=out_dpa,
                        mcal_source_dir=mcal_source_dir,
                        eb_plugins_dir=eff_plugins_dir,
                        eb_values_dir=eff_values_dir,
                        selected_eb_modules=set(selected_eb_modules) if selected_eb_modules is not None else None,
                        include_resources=include_resources,
                        sip_library_dir=sip_library_dir,
                        confirm=confirm,
                        into_project=into_project,
                        on_conflict=on_conflict,
                        autoload_referenced_modules=autoload_referenced_modules,
                        reuse_eb_libraries=reuse_eb_libraries,
                    )
                finally:
                    sip_changes.finish()
        except BaseException:
            workspace_manager.current_project = previous_wm_project
            raise

    @staticmethod
    def _detect_sip_implementation_dir(files: List[SipFile]) -> Optional[str]:
        """Locate the sibling ``Implementation/`` directory of the module's SIP component."""
        for sip_file in sorted(files, key=lambda f: f.path.as_posix()):
            for parent in sip_file.path.parents:
                if parent.name == "BSWMD":
                    candidate = parent.parent / "Implementation"
                    if candidate.is_dir():
                        return candidate.resolve().as_posix()
        return None

    @staticmethod
    def _referenced_module_refs(configuration) -> List[Tuple[str, str]]:
        """Return (module name, normalized path) for each ``/ActiveEcuC/<Module>`` reference."""
        from .model.ecuc_paths import (
            is_active_ecuc_path,
            normalize_ecuc_path,
            strip_active_ecuc_prefix,
        )

        found: List[Tuple[str, str]] = []

        def visit_ref(ref) -> None:
            raw = getattr(ref, "value_ref", "") or ""
            if not raw or not is_active_ecuc_path(raw):
                return
            parts = strip_active_ecuc_prefix(raw).split("/")
            if len(parts) == 2 and parts[1]:
                found.append((parts[1], normalize_ecuc_path(raw)))

        def visit(container) -> None:
            for ref in container.reference_values.values():
                visit_ref(ref)
            for refs in container.multi_reference_values.values():
                for ref in refs:
                    visit_ref(ref)
            for sub in container.sub_containers:
                visit(sub)

        for root_container in configuration.containers:
            visit(root_container)
        return found

    @classmethod
    def _autoload_referenced_modules(
        cls,
        *,
        new_project,
        report,
        dv,
        bsw_candidates_by_name,
        bsw_by_def,
        bsw_lib_index,
        mcal_names,
        mcal_source_dir,
        confirm,
        imported_at,
        source_decisions=None,
        existing_eb_providers=None,
    ) -> None:
        """Load inactive SIP modules that loaded modules reference via ``/ActiveEcuC/<Module>``.

        Repeats until no new referenced module appears. A module is loaded only when exactly
        one SIP package can be chosen; anything else is reported and left unloaded.
        """
        from . import eb_import
        if source_decisions is None:
            source_decisions = {}
        decided: Set[str] = set()
        failed_names = {name for name, _err in report.failed_modules} | set(report.rejected_modules)
        while True:
            pending: Dict[str, Tuple[str, str]] = {}
            for holder, mgr in sorted(new_project.module_managers.items()):
                for target, ref_path in cls._referenced_module_refs(mgr.configuration):
                    if (
                        target in decided
                        or target in failed_names
                        or target in new_project.module_managers
                        or target in new_project.module_entries
                    ):
                        continue
                    pending.setdefault(target, (holder, ref_path))
            if not pending:
                return

            for target, (holder, ref_path) in sorted(pending.items()):
                decided.add(target)
                where = f"{holder} 引用 {ref_path}"

                providers = (existing_eb_providers or {}).get(target, [])
                if providers and target not in (source_decisions or {}):
                    from .davinci_source_resolution import commit_eb_sources, SourceDecision
                    mapped = (dv.module_definitions.get(target) or '').rstrip('/')
                    exact = [(index, pkg) for index, pkg in providers if pkg.manifest.definition.rstrip('/') == mapped]
                    choices = exact or providers
                    if len(choices) == 1:
                        index, pkg = choices[0]
                        resolved = commit_eb_sources(new_project, report,
                            eb_import.PluginSurvey(packages=[pkg]), index, None,
                            policy='auto', merging=True, confirm=confirm)
                        if target in resolved:
                            source_decisions[target] = resolved[target]
                        if target in new_project.module_managers:
                            report.autoloaded_modules.append(dict(module=target, referenced_by=holder, reference_path=ref_path))
                            continue
                    else:
                        reason = 'Ambiguous existing EB providers for ' + target + ': ' + ', '.join(pkg.manifest.definition for _index, pkg in choices)
                        report.failed_modules.append((target, reason))
                        source_decisions[target] = SourceDecision('failed', reason=reason)
                decision = (source_decisions or {}).get(target)
                if decision is not None:
                    report.warnings.append(f"未从 SIP 补载 {target}（{where}）：EB source {decision.status}: {decision.reason}")
                    continue

                mapped_def = (dv.module_definitions.get(target) or "").rstrip("/")
                canonical = mapped_def.rsplit("/", 1)[-1] if mapped_def else target
                has_specific_def = bool(mapped_def and mapped_def != f"/AUTOSAR/EcucDefs/{canonical}")
                candidates = bsw_candidates_by_name.get(target) or bsw_candidates_by_name.get(canonical, [])

                pkg = None
                if has_specific_def:
                    pkg = bsw_by_def.get(mapped_def)
                    if pkg is None:
                        report.warnings.append(
                            f"未补载被引用模块 '{target}'（{where}）：SIP 中没有定义 {mapped_def}"
                        )
                        continue
                elif len(candidates) == 1:
                    pkg = candidates[0]
                elif len(candidates) > 1:
                    cand_defs = ", ".join(p.manifest.definition for p in candidates)
                    report.warnings.append(
                        f"未补载被引用模块 '{target}'（{where}）：存在多个变体包且无法判定（{cand_defs}）"
                    )
                    continue
                else:
                    report.warnings.append(
                        f"未补载被引用模块 '{target}'（{where}）：SIP 中没有该模块的包"
                    )
                    continue

                pkg_mod_name = pkg.manifest.module or target
                if (
                    pkg_mod_name in new_project.module_managers
                    or pkg_mod_name in new_project.module_entries
                ):
                    continue
                backup = new_project._capture_module_replace_backup(pkg_mod_name)
                try:
                    # Autoload adopts the SIP baseline. An earlier removal may
                    # have left a local Active and two companion files on disk.
                    if new_project.path is not None:
                        for local_file in backup["files"]:
                            local_file.unlink(missing_ok=True)
                    mgr = new_project.add_module_from_package(
                        pkg=pkg,
                        lib_index=bsw_lib_index,
                        persist=True,
                        confirm=confirm,
                        reconcile=True,
                    )
                except Exception as exc:
                    new_project._restore_module_replace_backup(backup)
                    report.failed_modules.append((target, f"补载失败（{where}）：{exc}"))
                    continue

                actual_name = mgr.module_def.short_name
                new_project.module_provenance[actual_name] = {
                    "origin": "davinci-import-autoload",
                    "source_epc": None,
                    "imported_at": imported_at,
                }
                stats = cls._count_module_items(mgr.configuration)
                stats["config_source"] = "sip_baseline"
                stats["definition"] = pkg.manifest.definition
                report.module_stats[actual_name] = stats
                report.autoloaded_modules.append({
                    "module": actual_name,
                    "referenced_by": holder,
                    "reference_path": ref_path,
                })

    @staticmethod
    def _archive_mcal_sync_metadata(
        sip_root: Optional[Path],
        mcal_source_dir: Optional[Path],
        system_dir: Path,
        report: DaVinciImportReport,
    ) -> None:
        """Archive MCAL synchronization Settings_*.xml and SchM_*.h headers into system/."""

        def _copy_mcal_resource(src_file: Path, rel_dest: str) -> None:
            dst_file = system_dir / rel_dest
            try:
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_file, dst_file)
                if rel_dest not in report.external_model_files:
                    report.external_model_files.append(rel_dest)
            except OSError as exc:
                report.warnings.append(f"复制 MCAL 同步资源失败 {src_file}: {exc}")

        def _archive_settings_file(src_file: Path) -> None:
            if not src_file.is_file():
                return
            try:
                if "<Synchronization" in src_file.read_text(encoding="utf-8", errors="ignore"):
                    _copy_mcal_resource(src_file, f"McalSettings/{src_file.name}")
            except OSError as exc:
                report.warnings.append(f"读取 MCAL 设置失败 {src_file}: {exc}")

        def _archive_schm_header(src_file: Path) -> None:
            if (
                src_file.is_file()
                and not src_file.name.endswith("_Type.h")
                and any(part.casefold() == "schm" for part in src_file.parts)
            ):
                _copy_mcal_resource(src_file, f"McalSchM/{src_file.name}")

        if sip_root is not None and sip_root.is_dir():
            for component in _sip_components(sip_root):
                for src_file in sorted(component.glob("GeneratorMsr/Settings_*.xml")):
                    _archive_settings_file(src_file)
            sip_tp_dir = sip_root / "ThirdParty"
            if sip_tp_dir.is_dir():
                for tp_pkg in sorted(sip_tp_dir.iterdir(), key=lambda p: p.as_posix()):
                    if not tp_pkg.is_dir():
                        continue
                    for src_file in sorted(tp_pkg.rglob("SchM_*.h"), key=lambda p: p.as_posix()):
                        _archive_schm_header(src_file)

        if mcal_source_dir is not None:
            mcal_root = Path(mcal_source_dir)
            if mcal_root.is_dir():
                for src_file in sorted(mcal_root.rglob("Settings_*.xml"), key=lambda p: p.as_posix()):
                    _archive_settings_file(src_file)
                for src_file in sorted(mcal_root.rglob("SchM_*.h"), key=lambda p: p.as_posix()):
                    _archive_schm_header(src_file)

    @classmethod
    def _populate_davinci_project(
        cls,
        *,
        sip_changes,
        workspace_manager,
        dv: DaVinciProject,
        dpa_path: Path,
        new_project: Any,
        project_root: Path,
        out_dpa: Path,
        mcal_source_dir: Optional[Path],
        include_resources: bool,
        sip_library_dir: Optional[Path],
        confirm,
        into_project: Optional[Any],
        on_conflict: str,
        autoload_referenced_modules: bool = True,
        reuse_eb_libraries: bool = True,
        eb_plugins_dir: Optional[Path] = None,
        eb_values_dir: Optional[Path] = None,
        selected_eb_modules: Optional[Set[str]] = None,
    ) -> Tuple[Any, DaVinciImportReport]:
        """Populate ``new_project`` with DaVinci SIP BSW modules, values, and optional EB MCAL."""
        from datetime import datetime
        from . import project_paths, eb_import
        from .baseline.merge import MergeKind
        from .packages.library import LibraryRef, scan_library
        from .packages.package import ModulePackage
        from .serializer.ecuc_serializer import EcucValueSerializer
        from .config_manager import ConfigurationManager, EpcFileScanner

        has_existing_eb_lib = any(
            lib.kind == "eb-plugins" for lib in new_project.module_libraries
        )

        # Ensure standard Format 8 subdirectories exist
        for dir_key in ["config", "base", "templates", "gen", "chips", "integration", "system", "history", "modules"]:
            dir_name = getattr(new_project.directories, dir_key)
            if dir_name:
                (project_root / dir_name).mkdir(parents=True, exist_ok=True)

        report = DaVinciImportReport(
            source_dpa=dpa_path.as_posix(),
            target_project=project_root.as_posix(),
            project_file=out_dpa.as_posix(),
            derivative_uuid=dv.derivative_uuid,
            derivative_name=dv.derivative_name,
            sip_root=dv.sip_root.as_posix() if dv.sip_root else None,
            mcal_source_dir=Path(mcal_source_dir).as_posix() if mcal_source_dir else None,
        )

        from .hardware.chip_identity import preview_chip_identity

        identity_sources = [p for p in (dv.sip_root, mcal_source_dir) if p is not None]
        identity = preview_chip_identity(
            new_project, source_dirs=identity_sources, derivative_uuid=dv.derivative_uuid,
            vector_derivative_id=dv.derivative_name, name=dv.derivative_name,
        )
        new_project.apply_import_chip_identity(identity)
        report.warnings.extend(new_project.chip_identity_diagnostics)

        report.warnings.extend(dv.discovery_warnings)
        # Archive non-ECUC AUTOSAR models (SwAddrMethods, _ib_bswmd, _swc, System, Developer) into system/
        import shutil
        system_dir = project_paths.resolve(new_project, "system")
        for rel_posix, src_file in dv.external_model_files():
            dst_file = system_dir / rel_posix
            try:
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_file, dst_file)
                report.external_model_files.append(rel_posix)
            except OSError as exc:
                report.warnings.append(f"复制外部模型文件失败 {src_file}: {exc}")

        # Archive MCAL SchM/synchronization metadata (Settings_*.xml and sample SchM_*.h) into system/
        cls._archive_mcal_sync_metadata(dv.sip_root, mcal_source_dir, system_dir, report)

        try:
            new_project.load_external_models()
            report.external_model_elements = new_project.external_models.count
        except Exception as exc:
            report.warnings.append(f"加载外部模型索引失败：{exc}")

        # Reserve the existing SIP library index without registering any packages.
        planned_sip_ref = LibraryRef(path=Path(sip_library_dir).as_posix(), kind='package') if sip_library_dir is not None else LibraryRef(
            path=project_paths.module_source_rel(new_project, project_paths.MODULE_SOURCE_DAVINCI), kind='package')
        new_project.ensure_module_library(planned_sip_ref)
        # EB providers commit before any SIP package is suppressed or registered.
        from .davinci_source_resolution import (
            collect_davinci_configured_definitions,
            commit_eb_sources,
            retained_eb_sources,
            filter_sip_definitions,
            incoming_eb_directory,
            preflight_eb_sources,
            SourceDecision,
            generated_package_removable,
        )
        davinci_configured_defs = collect_davinci_configured_definitions(dv)
        source_decisions = retained_eb_sources(new_project, on_conflict, into_project is not None)
        existing_eb_providers: Dict[str, List[Tuple[int, ModulePackage]]] = {}
        eff_plugins_root = Path(eb_plugins_dir) if eb_plugins_dir is not None else (Path(mcal_source_dir) if mcal_source_dir is not None else None)
        eff_values_root = Path(eb_values_dir) if eb_values_dir is not None else (Path(mcal_source_dir) if mcal_source_dir is not None else None)
        eb_plugins_dir = None
        eb_lib_index = None
        eb_survey = None
        if eff_plugins_root is not None and dv.explicit_empty_selection and not selected_eb_modules:
            report.warnings.append("活动 ECUC 集合为空，未从 EB 库添加模块")
        elif eff_plugins_root is not None:
            eb_plugins_dir = cls._locate_eb_plugins_dir(eff_plugins_root)
            if eb_plugins_dir is None:
                report.warnings.append(f"未在指定的 MCAL 目录中找到 EB 插件 (plugin.xml)：{eff_plugins_root}")
            else:
                source_survey = eb_import.survey_plugins(eb_plugins_dir)
                selected_sources, preflight_errors = preflight_eb_sources(
                    new_project, report, source_survey, eff_values_root,
                    selected_eb_modules=selected_eb_modules,
                    variant_hints=dv.module_definitions if selected_eb_modules is not None else None,
                )
                eb_import_dir = incoming_eb_directory(new_project, source_survey, into_project is not None, eb_plugins_dir)
                eb_import_dir_existed = eb_import_dir.exists()
                prev_lib_count = len(new_project.module_libraries)
                eb_import_dir.mkdir(parents=True, exist_ok=True)
                excluded = set(source_survey.exclude)
                copied = set()
                for package in selected_sources:
                    if package.root.name in excluded:
                        continue
                    destination = eb_import_dir / package.root.name
                    if package.root.resolve() != destination.resolve():
                        if into_project is not None and on_conflict == 'keep' and destination.exists():
                            copied.add(package.root.name)
                            continue
                        try:
                            shutil.copytree(package.root, destination, dirs_exist_ok=True, symlinks=True)
                        except (OSError, shutil.Error) as exc:
                            report.warnings.append(f"EB plugin copy failed {package.root}: {exc}")
                            continue
                    copied.add(package.root.name)
                # Verified resource directories, including resource-only plugins.
                # Exclude module provider plugins (even failed/ambiguous ones) so
                # copying resources never bypasses preflight_eb_sources().
                surveyed_pkg_names = {p.root.name for p in source_survey.packages}
                if not (eb_plugins_dir / eb_import.EB_PLUGIN_MARKER).is_file():
                    for child in sorted(eb_plugins_dir.iterdir(), key=lambda p: p.name):
                        if (
                            child.name in copied
                            or child.name in excluded
                            or child.name in surveyed_pkg_names
                            or not eb_import.is_resource_only_dir(child)
                        ):
                            continue
                        destination = eb_import_dir / child.name
                        if child.resolve() != destination.resolve():
                            try:
                                shutil.copytree(child, destination, dirs_exist_ok=True, symlinks=True)
                            except (OSError, shutil.Error) as exc:
                                report.warnings.append(f"EB resource copy failed {child}: {exc}")
                eb_survey = eb_import.survey_plugins(eb_import_dir)
                eb_lib_index = new_project.ensure_module_library(LibraryRef(
                    path=eb_import_dir.relative_to(project_root).as_posix(),
                    kind='eb-plugins', exclude=sorted(eb_survey.exclude)))
                source_decisions = commit_eb_sources(new_project, report, eb_survey, eb_lib_index,
                    eff_values_root, policy=on_conflict, merging=into_project is not None, confirm=confirm,
                    davinci_configured_defs=davinci_configured_defs,
                    selected_eb_modules=selected_eb_modules,
                    variant_hints=dv.module_definitions if selected_eb_modules is not None else None,
                    dv=dv)
                for name, reason in sorted(preflight_errors.items()):
                    if name not in source_decisions:
                        source_decisions[name] = SourceDecision('failed', reason=reason)
                        report.failed_modules.append((name, reason))
                lib_was_added = len(new_project.module_libraries) > prev_lib_count
                committed_to_lib = any(
                    entry.library == eb_lib_index for entry in new_project.module_entries.values()
                )
                if lib_was_added and not committed_to_lib:
                    new_project.module_libraries.pop(eb_lib_index)
                    eb_lib_index = None
                    if not eb_import_dir_existed:
                        shutil.rmtree(eb_import_dir, ignore_errors=True)
        if eff_plugins_root is None and reuse_eb_libraries and into_project is not None:
            # Existing libraries are providers too, but do not load unrelated EB
            # modules or replace existing modules without an incoming source.
            wanted = set(dv.active_modules)
            wanted.update(ref.rstrip('/').rsplit('/', 1)[-1] for name, ref in dv.module_definitions.items() if name in wanted)
            for name in sorted(dv.active_modules):
                config_file = dv.resolve_ecuc_file(name)
                if config_file is not None:
                    try:
                        for cfg in dv.read_configurations(config_file, name):
                            wanted.update(target for target, _path in cls._referenced_module_refs(cfg))
                    except (OSError, ValueError, etree.XMLSyntaxError) as exc:
                        report.warnings.append(f'Existing EB reference preflight {config_file}: {exc}')
            inventory = []
            for index, ref in enumerate(new_project.module_libraries):
                if ref.kind != 'eb-plugins':
                    continue
                for pkg in scan_library(ref, project_root):
                    name = pkg.manifest.module
                    existing_eb_providers.setdefault(name, []).append((index, pkg))
                    if name in wanted and name not in new_project.module_managers and name not in new_project.module_entries:
                        inventory.append((index, pkg))
            grouped: Dict[str, List[Tuple[int, ModulePackage]]] = {}
            for index, pkg in inventory:
                grouped.setdefault(pkg.manifest.module, []).append((index, pkg))
            for name, providers in sorted(grouped.items()):
                expected = {definition.rstrip('/') for alias, definition in dv.module_definitions.items()
                            if alias == name or definition.rstrip('/').rsplit('/', 1)[-1] == name}
                exact = [(index, pkg) for index, pkg in providers if pkg.manifest.definition.rstrip('/') in expected]
                choices = exact or providers
                if len(choices) != 1:
                    reason = f'Ambiguous existing EB providers for {name}: ' + ', '.join(pkg.manifest.definition for _index, pkg in choices)
                    source_decisions[name] = SourceDecision('failed', reason=reason)
                    report.failed_modules.append((name, reason))
                    continue
                index, pkg = choices[0]
                decisions = commit_eb_sources(new_project, report, eb_import.PluginSurvey(packages=[pkg]),
                    index, None, policy=on_conflict, merging=True, confirm=confirm,
                    davinci_configured_defs=davinci_configured_defs)
                if name in decisions:
                    source_decisions[name] = decisions[name]
        suppressed_definitions = {d.definition for d in source_decisions.values()
                                  if d.status in ('committed', 'retained') and d.definition}

        # 1. Obtain or ingest BSW SIP module packages
        if sip_library_dir is not None:
            lib_dir = Path(sip_library_dir)
            if not lib_dir.is_dir():
                raise FileNotFoundError(f"SIP library directory not found: {lib_dir}")
            bsw_lib_ref = LibraryRef(path=lib_dir.as_posix(), kind="package", exclude=[])
            bsw_packages_list = scan_library(bsw_lib_ref, project_root)
        else:
            if not _is_sip_root(dv.sip_root):
                raise FileNotFoundError(f"SIP root not found for DaVinci project: {dv.sip_root}")
            davinci_lib_rel = project_paths.module_source_rel(
                new_project, project_paths.MODULE_SOURCE_DAVINCI
            )
            davinci_import_dir = project_paths.module_source_dir(
                new_project, project_paths.MODULE_SOURCE_DAVINCI
            )
            davinci_import_dir.mkdir(parents=True, exist_ok=True)

            scanner = SipScanner(dv.sip_root)
            all_modules = scanner.scan_all_modules(derivative_uuid=dv.derivative_uuid)
            report.warnings.extend(scanner.warnings)
            written_pkg_dirs: Set[str] = set()
            written_def_paths: Set[str] = set()
            for mod_name in sorted(all_modules):
                files = filter_sip_definitions(all_modules[mod_name], suppressed_definitions)
                if not files:
                    continue

                partitions = SipScanner.partition_module_files(mod_name, files)
                if len(partitions) > 1:
                    # Clean up stale monolithic package dir from earlier imports so it cannot collide on scan
                    stale_dir = davinci_import_dir / mod_name
                    if (
                        mod_name not in {p[0] for p in partitions}
                        and stale_dir.is_dir()
                        and (stale_dir / "module.json").is_file()
                        and generated_package_removable(stale_dir)
                    ):
                        sip_changes.protect(stale_dir, mod_name)
                        shutil.rmtree(stale_dir, ignore_errors=True)

                for pkg_dir_name, pkg_mod_name, group_files in partitions:
                    def_files = [f for f in group_files if f.role == "def"]
                    try:
                        def_content = SipMerger.merge_definition(group_files, pkg_mod_name)
                        if not def_content and not def_files:
                            continue
                        if SipPackageWriter.is_impl_only_without_def_ref(def_content):
                            logger.debug(
                                "Skipping implementation-only SIP file(s) without ECUC-MODULE-DEF or def ref: %s",
                                pkg_dir_name,
                            )
                            continue
                        val_warnings: List[str] = []
                        value_docs = SipMerger.extract_value_collections(
                            group_files,
                            pkg_mod_name,
                            warnings=val_warnings,
                            skip_conflicting_unreferenced=True,
                        )
                        report.warnings.extend(val_warnings)
                    except SipMergeError as exc:
                        report.warnings.append(f"SIP 模块 {pkg_dir_name} 合并冲突，已跳过：{exc}")
                        continue
                    impl_meta = SipMerger.extract_bsw_implementation_metadata(
                        group_files, module_name=pkg_mod_name
                    )
                    rel_source_files: List[str] = []
                    for f in group_files:
                        try:
                            rel_source_files.append(f.path.resolve().relative_to(dv.sip_root.resolve()).as_posix())
                        except ValueError:
                            rel_source_files.append(f.path.name)
                    sip_changes.protect(davinci_import_dir / pkg_dir_name, pkg_mod_name)
                    try:
                        pkg_out = SipPackageWriter.write_package(
                            module_name=pkg_mod_name,
                            definition_content=def_content or b"",
                            pre_config=value_docs.get("pre"),
                            rec_config=value_docs.get("rec"),
                            output_dir=davinci_import_dir,
                            source_files=rel_source_files,
                            impl_metadata=impl_meta,
                            implementation_dir=None,
                            package_dir_name=pkg_dir_name,
                        )
                    except ValueError as exc:
                        report.warnings.append(f"SIP 模块 {pkg_dir_name} 定义身份无法确定，已跳过：{exc}")
                        continue
                    written_pkg_dirs.add(pkg_out.name)
                    manifest_file = pkg_out / "module.json"
                    if manifest_file.is_file():
                        try:
                            mdata = json.loads(manifest_file.read_text(encoding="utf-8"))
                            mdef = (mdata.get("definition") or "").rstrip("/")
                            if mdef:
                                written_def_paths.add(mdef)
                        except (OSError, ValueError, TypeError):
                            pass

            # Prune stale misnamed packages from earlier buggy imports whose definition collides
            # with a newly written package (e.g. an unoverwritten package pointing to /MICROSAR/Rte).
            if davinci_import_dir.is_dir() and written_def_paths:
                for sub in list(davinci_import_dir.iterdir()):
                    if not sub.is_dir() or sub.name in written_pkg_dirs:
                        continue
                    sub_manifest = sub / "module.json"
                    if not sub_manifest.is_file():
                        continue
                    try:
                        sub_data = json.loads(sub_manifest.read_text(encoding="utf-8"))
                        sub_def = (sub_data.get("definition") or "").rstrip("/")
                    except (OSError, ValueError, TypeError):
                        continue
                    if sub_def and sub_def in written_def_paths:
                        if generated_package_removable(sub):
                            sip_changes.protect(sub, sub_data.get("module") or sub.name)
                            shutil.rmtree(sub, ignore_errors=True)
                        else:
                            report.warnings.append(f'保留手工维护或带自定义模板的重复包：{sub}; definition={sub_def}')

            if include_resources:
                extractor = McalResourceExtractor(dv.sip_root)
                all_resources = extractor.extract_all_chips_resources()
                chips_dir = project_paths.resolve(new_project, "chips")
                chips_dir.mkdir(parents=True, exist_ok=True)
                for chip_name in sorted(all_resources):
                    yaml_file = chips_dir / f"resources_{chip_name}.yaml"
                    extractor.extract_and_generate_yaml(chip_name, yaml_file, all_resources=all_resources)
                    report.mcal_resources_exported.append(yaml_file.as_posix())

            bsw_lib_ref = LibraryRef(path=davinci_lib_rel, kind="package", exclude=[])
            bsw_packages_list = scan_library(bsw_lib_ref, project_root)

        bsw_lib_index = new_project.ensure_module_library(bsw_lib_ref)

        sip_providers: Dict[str, List[ModulePackage]] = {}
        for package in bsw_packages_list:
            sip_providers.setdefault(package.manifest.definition.rstrip('/'), []).append(package)
        ambiguous_sip_definitions = {definition: providers for definition, providers in sip_providers.items() if len(providers) > 1}
        bsw_by_def: Dict[str, ModulePackage] = {definition: providers[0]
            for definition, providers in sip_providers.items() if len(providers) == 1}
        bsw_candidates_by_name: Dict[str, List[ModulePackage]] = {}
        for p in sorted(
            bsw_packages_list,
            key=lambda pkg: (pkg.manifest.module, pkg.manifest.definition.rstrip("/")),
        ):
            bsw_candidates_by_name.setdefault(p.manifest.module, []).append(p)

        # 3. Determine active BSW modules & record skipped DaVinci MCAL modules
        # Respect dv.active_modules (from ECUC-VALUE-COLLECTION / EcucSplitter) rather than
        # unioning all 100+ unused ModuleDefinitionMappings entries.
        declared_modules = dv.active_modules
        # Source ownership is evidence-based; namespaces are not module roles.
        mcal_names = set(source_decisions)
        # Count declared instances per canonical module name so single aliases keep
        # canonical naming while dual-vendor instances (e.g. Wdg + Wdg_001) keep their
        # original .dpa instance keys.
        canonical_instance_counts: Dict[str, int] = {}
        for _m in declared_modules:
            _mapped = dv.module_definitions.get(_m, '').rstrip('/')
            _canon = (_mapped.rsplit('/', 1)[-1] if _mapped else _m) or _m
            canonical_instance_counts[_canon] = canonical_instance_counts.get(_canon, 0) + 1

        target_bsw: List[str] = []
        for mod_name in sorted(declared_modules):
            mapped = dv.module_definitions.get(mod_name, '').rstrip('/')
            canonical = mapped.rsplit('/', 1)[-1] if mapped else mod_name
            std_ref = f'/AUTOSAR/EcucDefs/{canonical}'
            decision = source_decisions.get(mod_name) or source_decisions.get(canonical)
            if decision is not None:
                dec_def = (decision.definition or '').rstrip('/')
                # Only suppress this DaVinci instance if the EB decision actually owns
                # the same definition (or DaVinci has no vendor-specific definition).
                same_owner = (
                    not dec_def
                    or not mapped
                    or mapped == std_ref
                    or mapped == dec_def
                )
                if not same_owner and mod_name in davinci_configured_defs:
                    target_bsw.append(mod_name)
                    continue
                if decision.status in ('committed', 'retained'):
                    report.skipped_mcal_modules.append(dict(module=mod_name,
                        reason=f'跳过 DaVinci 模块（已改用或保留 EB MCAL：{decision.definition}；{decision.reason}）'))
                else:
                    report.warnings.append(f'{mod_name}: EB source {decision.status}; SIP candidate retained but not substituted: {decision.reason}')
                continue
            target_bsw.append(mod_name)

        # 4. Import BSW modules with actual DaVinci ECUC configuration values
        serializer = EcucValueSerializer()
        imported_at = datetime.now().isoformat()

        for mod_name in target_bsw:
            expected_def = dv.module_definitions.get(mod_name)
            norm_expected = (expected_def or "").rstrip("/")
            canonical_module = (
                norm_expected.rsplit("/", 1)[-1] if norm_expected else mod_name
            ) or mod_name
            std_ref = f"/AUTOSAR/EcucDefs/{canonical_module}"
            has_specific_expected = bool(norm_expected and norm_expected != std_ref)
            ecuc_file = dv.resolve_ecuc_file(mod_name)
            candidates_for_mod = (
                bsw_candidates_by_name.get(mod_name)
                or bsw_candidates_by_name.get(canonical_module, [])
            )

            # ECUC DEFINITION-REF is the authoritative binding; the .dpa mapping is a
            # cached hint that DaVinci may leave stale after a variant switch/migration.
            if ecuc_file is not None and len(candidates_for_mod) > 1:
                ecuc_variant_defs: Set[str] = set()
                try:
                    for cfg in dv.read_configurations(ecuc_file, mod_name):
                        norm_dref = (cfg.definition_ref or "").rstrip("/")
                        leaf = norm_dref.rsplit("/", 1)[-1] if norm_dref else ""
                        if (
                            norm_dref
                            and norm_dref != std_ref
                            and norm_dref in bsw_by_def
                            and (
                                leaf in (mod_name, canonical_module)
                                or cfg.short_name in (mod_name, canonical_module)
                            )
                        ):
                            ecuc_variant_defs.add(norm_dref)
                except (OSError, ValueError, etree.XMLSyntaxError) as exc:
                    report.failed_modules.append((mod_name, f"{ecuc_file}: {exc}"))
                    continue
                if len(ecuc_variant_defs) == 1:
                    ecuc_def = next(iter(ecuc_variant_defs))
                    if ecuc_def != norm_expected:
                        report.warnings.append(
                            f"{mod_name}: DPA mapping {norm_expected or '(none)'} differs from "
                            f"ECUC DEFINITION-REF {ecuc_def}; using ECUC definition"
                        )
                        norm_expected = ecuc_def
                        has_specific_expected = True

            pkg: Optional[ModulePackage] = None
            if norm_expected in ambiguous_sip_definitions:
                providers = ambiguous_sip_definitions[norm_expected]
                report.failed_modules.append((mod_name, f'Ambiguous SIP definition {norm_expected}: ' + ', '.join(p.root.as_posix() for p in providers)))
                continue
            if has_specific_expected:
                pkg = bsw_by_def.get(norm_expected)
                if pkg is None:
                    avail = candidates_for_mod
                    if avail:
                        avail_defs = ", ".join(p.manifest.definition for p in avail)
                        msg = (
                            f"Module {mod_name} definition not found: {norm_expected} "
                            f"(available variant(s): {avail_defs})"
                        )
                    else:
                        msg = f"Module {mod_name} definition not found: {norm_expected}"
                    report.failed_modules.append((mod_name, msg))
                    continue
            else:
                candidates = candidates_for_mod
                if len(candidates) == 1:
                    pkg = candidates[0]
                elif len(candidates) > 1:
                    ecuc_defs: Set[str] = set()
                    if ecuc_file is not None:
                        try:
                            for cfg in dv.read_configurations(ecuc_file, mod_name):
                                sn, dref = cfg.short_name, cfg.definition_ref
                                norm_dref = (dref or "").rstrip("/")
                                leaf = norm_dref.rsplit("/", 1)[-1] if norm_dref else ""
                                if (
                                    leaf in (mod_name, canonical_module)
                                    or sn in (mod_name, canonical_module)
                                ) and norm_dref in bsw_by_def:
                                    ecuc_defs.add(norm_dref)
                        except (OSError, ValueError, etree.XMLSyntaxError) as exc:
                            report.failed_modules.append((mod_name, f"{ecuc_file}: {exc}"))
                            continue
                    if len(ecuc_defs) == 1:
                        pkg = bsw_by_def[next(iter(ecuc_defs))]
                    else:
                        cand_defs = ", ".join(p.manifest.definition for p in candidates)
                        msg = (
                            f"Ambiguous variant selection for '{mod_name}' "
                            f"(no specific <ModuleDefinitionMapping>; candidates: {cand_defs})"
                        )
                        report.failed_modules.append((mod_name, msg))
                        continue
                else:
                    msg = f"Module {mod_name} definition not found: {norm_expected or mod_name}"
                    report.failed_modules.append((mod_name, msg))
                    continue

            # Preserve the original .dpa instance name (e.g. Wdg_001) when a canonical
            # module has multiple declared instances, so dual-vendor instances can coexist.
            canon_key = pkg.manifest.module or mod_name
            preserve_instance_name = (
                bool(mod_name)
                and mod_name != canon_key
                and canonical_instance_counts.get(canon_key, 0) > 1
            )
            target_name = mod_name if preserve_instance_name else canon_key
            replace_backup = None
            replacing = into_project is not None and (
                target_name in new_project.module_managers or target_name in new_project.module_entries
            )
            if replacing:
                existing_entry = new_project.module_entries.get(target_name)
                existing_from_eb = (
                    existing_entry is not None
                    and 0 <= existing_entry.library < len(new_project.module_libraries)
                    and new_project.module_libraries[existing_entry.library].kind == "eb-plugins"
                )
                is_mcal = (mod_name in mcal_names) or (target_name in mcal_names)
                existing_mgr = new_project.module_managers.get(target_name)
                existing_has_config = (
                    existing_mgr is None  # conservative if entry exists without loaded manager
                    or bool(
                        getattr(existing_mgr.configuration, "containers", None)
                        or getattr(existing_mgr.configuration, "parameter_values", None)
                    )
                )
                if on_conflict == "keep":
                    keep_existing = True
                elif on_conflict == "auto":
                    if is_mcal:
                        keep_existing = True
                    elif existing_from_eb:
                        # Keep configured EB modules, but let DaVinci BSW modules (e.g. /MICROSAR/EcuC)
                        # replace empty unconfigured EB stub plugins (0 containers, 0 parameters).
                        keep_existing = existing_has_config
                    else:
                        keep_existing = False
                else:
                    keep_existing = False

                if keep_existing:
                    if existing_from_eb or is_mcal:
                        report.skipped_mcal_modules.append({
                            "module": target_name,
                            "reason": "保留当前工程中已有的 EB/MCAL 模块，跳过 DaVinci 同名模块",
                        })
                    else:
                        report.skipped_existing_modules.append({
                            "module": target_name,
                            "reason": "保留当前工程中已有模块（策略：保留已有）",
                        })
                    continue

            # Validate the incoming values before purging an existing module.
            extracted_cfg = None
            declared_file = dv.ecuc_split_map.get(mod_name) or dv.main_ecuc_file
            if ecuc_file is not None:
                effective_expected_def = norm_expected if has_specific_expected else pkg.manifest.definition
                try:
                    extracted_cfg = cls._extract_module_config(
                        ecuc_file, mod_name, effective_expected_def, dv.active_config_paths.get(mod_name)
                    )
                    if extracted_cfg is None:
                        ref = dv.active_config_paths.get(mod_name, mod_name)
                        raise ValueError(f"No matching ECUC configuration for {ref}")
                except Exception as exc:
                    report.failed_modules.append((target_name, f"{ecuc_file}: {exc}"))
                    continue
            elif replacing:
                report.failed_modules.append((
                    target_name, f"未找到 ECUC 配置 {declared_file or '（未指定文件）'}，保留已有模块"
                ))
                continue

            if replacing or extracted_cfg is not None:
                replace_backup = new_project._capture_module_replace_backup(target_name)
            if replacing:
                new_project._purge_module_for_replace(target_name)

            config_source = "sip_baseline"
            written_cfg_path: Optional[Path] = None
            merge_rejected = [False]
            if confirm is not None:
                def confirm_with_tracking(preview_text, merge_result):
                    accepted = bool(confirm(preview_text, merge_result))
                    if not accepted:
                        merge_rejected[0] = True
                    return accepted
                confirm_cb = confirm_with_tracking
            else:
                confirm_cb = None

            new_project.last_merge_results.pop(target_name, None)
            try:
                if extracted_cfg is not None:
                    target_cfg_path = project_paths.config_file(new_project, target_name)
                    target_cfg_path.parent.mkdir(parents=True, exist_ok=True)
                    written_cfg_path = target_cfg_path
                    serializer.serialize_to_file(extracted_cfg, target_cfg_path)
                    config_source = "davinci_ecuc"
                mgr = new_project.add_module_from_package(
                    pkg=pkg,
                    lib_index=bsw_lib_index,
                    persist=True,
                    confirm=confirm_cb,
                    reconcile=True,
                    instance_name=target_name if target_name != (pkg.manifest.module or "") else None,
                )
            except Exception as exc:
                if written_cfg_path is not None and written_cfg_path.is_file():
                    written_cfg_path.unlink(missing_ok=True)
                new_project._restore_module_replace_backup(replace_backup)
                report.failed_modules.append((target_name, str(exc)))
                continue

            if merge_rejected[0]:
                new_project.remove_module(target_name, archive=False)
                if written_cfg_path is not None and written_cfg_path.is_file():
                    written_cfg_path.unlink(missing_ok=True)
                new_project._restore_module_replace_backup(replace_backup)
                report.rejected_modules.append(target_name)
                continue

            actual_name = target_name
            sip_changes.committed.add(actual_name)
            if extracted_cfg is None and mgr.loaded_config_path is not None:
                config_source = "local_config"
            new_project.module_provenance[actual_name] = {
                "origin": "davinci-import",
                "source_epc": None,
                "imported_at": imported_at,
            }
            stats = cls._count_module_items(mgr.configuration)
            stats["config_source"] = config_source
            if extracted_cfg is None and declared_file:
                report.missing_ecuc_files[actual_name] = declared_file
                fallback = (
                    f"已加载本地配置 {mgr.loaded_config_path}"
                    if config_source == "local_config" else "仅使用 SIP 基线"
                )
                report.warnings.append(
                    f"{actual_name}: 未找到 ECUC 文件 {declared_file}，{fallback}，未导入原工程参数"
                )
            stats["definition"] = pkg.manifest.definition
            report.module_stats[actual_name] = stats
            source_decisions[actual_name] = SourceDecision('committed_sip', pkg.manifest.definition, config_source)

            # W12 verification 1: record Active vs Pre inconsistencies from baseline merge
            pre_forced_keys: Set[str] = set()
            merge_res = new_project.last_merge_results.get(actual_name)
            if merge_res is not None:
                for item in merge_res.items:
                    if item.kind == MergeKind.PRE_FORCED or (
                        config_source == "davinci_ecuc"
                        and item.kind == MergeKind.CREATE
                        and item.new_value is not None
                    ):
                        report.pre_inconsistencies.append({
                            "module": actual_name,
                            "kind": item.kind.value,
                            "key": item.key,
                            "active": item.active_value,
                            "pre": item.new_value,
                        })
                    if item.kind == MergeKind.PRE_FORCED:
                        pre_forced_keys.add(item.key)
                if confirm is None and merge_res.has_changes:
                    baseline_obj = new_project.baselines.get(actual_name)
                    baseline_applied = (
                        baseline_obj is not None and baseline_obj.base_config is not None
                    )
                    if not baseline_applied:
                        actionable = sum(
                            1
                            for item in merge_res.items
                            if item.kind in (MergeKind.PRE_FORCED, MergeKind.CREATE, MergeKind.ADOPT)
                        )
                        if actionable > 0:
                            report.warnings.append(
                                f"{actual_name}: 非交互导入（confirm=None）已跳过 {actionable} 项 Pre 基线合并，"
                                f"且未建立 Pre 锁定"
                            )

            # W12 verification 2: compare .dpa BswImplSwVersion against ingested package SW-VERSION
            def_key = pkg.manifest.definition.rstrip("/")
            dpa_ver = dv.bsw_impl_versions.get(def_key)
            pkg_ver = (
                pkg.read_impl_metadata().get("sw_version")
                or eb_import.package_record(pkg).get("sw_version")
            )
            if dpa_ver and pkg_ver and not versions_match(dpa_ver, str(pkg_ver)):
                report.version_mismatches.append({
                    "module": actual_name,
                    "definition": def_key,
                    "dpa_version": dpa_ver,
                    "package_version": str(pkg_ver),
                })

            # W12 verification 3: parameter-by-parameter comparison against source DaVinci ECUC
            if config_source == "davinci_ecuc" and extracted_cfg is not None:
                for diff in compare_module_values(
                    extracted_cfg,
                    mgr.configuration,
                    actual_name,
                    expected_pre_keys=pre_forced_keys,
                ):
                    report.value_diffs.append({
                        "module": actual_name,
                        "source": "davinci_ecuc",
                        "source_value": diff["source"],
                        **diff,
                    })

        # Restore kept, failed and rejected packages before rescanning libraries.
        sip_changes.finish()

        # 5b. Autoload inactive SIP modules that loaded modules reference (e.g. vSet -> CanNm)
        if autoload_referenced_modules and dv.active_modules:
            cls._autoload_referenced_modules(
                new_project=new_project,
                report=report,
                dv=dv,
                bsw_candidates_by_name=bsw_candidates_by_name,
                bsw_by_def=bsw_by_def,
                bsw_lib_index=bsw_lib_index,
                mcal_names=mcal_names,
                mcal_source_dir=mcal_source_dir,
                confirm=confirm,
                imported_at=imported_at,
                source_decisions=source_decisions,
                existing_eb_providers=existing_eb_providers,
            )

        new_project.deduplicate_library_definitions()

        prev_chips = set(new_project.available_chips)
        if new_project.selected_chip:
            prev_chips.add(new_project.selected_chip)
        discovered_chips = new_project.discover_available_chips()
        new_project.available_chips = sorted(prev_chips | set(discovered_chips))

        # Refresh ECU resources after all modules are loaded so apply_chip_expressions runs on each module_def
        if new_project.module_managers and (new_project.selected_chip or mcal_source_dir is not None):
            try:
                new_project.load_ecu_resources()
            except Exception as exc:
                report.warnings.append(f"刷新 ECU 资源表达式失败：{exc}")

        # Include BSW-IMPLEMENTATION paths from loaded module packages before resolving foreign refs.
        new_project.index_package_implementations()
        report.external_model_elements = new_project.external_models.count

        # 6. Resolve cross-module references & record unresolved ones
        if new_project.module_managers:
            try:
                new_project.resolve_all_references()
                new_project.build_reverse_reference_index()
            except Exception as exc:
                report.warnings.append(f"跨模块引用解析出现异常：{exc}")

            for m_name, mgr in sorted(new_project.module_managers.items()):
                for err in mgr.configuration.get_resolution_errors():
                    report.unresolved_references.append({
                        "module": m_name,
                        "container": "",
                        "reference": "",
                        "target": err.path,
                        "message": err.message,
                    })

            def _collect_foreign_refs(cont, mod_name: str) -> None:
                for rname, ref in cont.reference_values.items():
                    if ref.is_foreign_reference and ref.value_ref:
                        if ref.is_resolved or new_project.get_external_element(ref.value_ref) is not None:
                            report.resolved_foreign_references += 1
                        else:
                            report.unresolved_foreign_references.append({
                                "module": mod_name,
                                "container": cont.get_path(),
                                "reference": rname,
                                "target": ref.value_ref,
                            })
                for rname, ref_list in cont.multi_reference_values.items():
                    for ref in ref_list:
                        if ref.is_foreign_reference and ref.value_ref:
                            if ref.is_resolved or new_project.get_external_element(ref.value_ref) is not None:
                                report.resolved_foreign_references += 1
                            else:
                                report.unresolved_foreign_references.append({
                                    "module": mod_name,
                                    "container": cont.get_path(),
                                    "reference": rname,
                                    "target": ref.value_ref,
                                })
                for sub in cont.sub_containers:
                    _collect_foreign_refs(sub, mod_name)

            for m_name, mgr in sorted(new_project.module_managers.items()):
                for root_c in mgr.configuration.containers:
                    _collect_foreign_refs(root_c, m_name)

        # 7. Write a single timestamped Markdown report under .history/reports/ and persist project
        report.source_decisions = {name: dict(status=decision.status, definition=decision.definition, reason=decision.reason)
                                   for name, decision in sorted(source_decisions.items())}
        md_text = report.to_markdown()
        rpath = eb_import.report_path(new_project, kind="davinci_import")
        try:
            rpath.parent.mkdir(parents=True, exist_ok=True)
            rpath.write_text(md_text, encoding="utf-8")
            report.report_files.append(rpath.as_posix())
        except OSError as exc:
            report.warnings.append(f"写入导入报告失败 {rpath}: {exc}")

        workspace_manager.current_project = new_project
        workspace_manager.save_project()
        return new_project, report
