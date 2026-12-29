"""
Configuration Manager - Manages user-created configuration instances
Provides CRUD operations for container instances with validation
"""
from typing import Optional, List, Dict, Tuple, Any
from pathlib import Path
import copy
import logging
import os
from enum import Enum
from dataclasses import dataclass

logger = logging.getLogger(__name__)

from .model.definition_model import (
    EcucModuleDef,
    EcucContainerDef,
    EcucParameterDef,
    EcucParameterType
)
from .model.configuration_model import (
    EcucModuleConfiguration,
    EcucContainerValue,
    EcucParameterValue
)
from .model import definition_refs as defrefs


class ValidationError(Exception):
    """Custom exception for configuration validation errors"""
    pass


def find_container_def(module_def: Optional[EcucModuleDef], rec_container: EcucContainerValue) -> Optional[EcucContainerDef]:
    """Find container definition by DEFINITION-REF, handling scope and EB suffixes.

    Uses matches_container_def to handle:
    - EB Tresos _N instance suffixes
    - Container names without full paths
    - Same name in different scopes (e.g., vBRS/vBRSMemLayoutHwRegion vs vBaseEnv/vBRSMemLayoutHwRegion)

    Args:
        module_def: The module definition
        rec_container: The container instance being imported

    Returns:
        Matching EcucContainerDef, or None

    Raises:
        ValidationError: If definition is found in multiple scopes (ambiguous)
    """
    if not module_def or not rec_container.definition_ref:
        # Fallback: lookup by short name
        return module_def.containers.get(rec_container.short_name) if module_def else None

    hits = [d for d in module_def.containers.values()
            if defrefs.matches_container_def(rec_container.definition_ref, d.definition_ref,
                                             rec_container.short_name, module_def.short_name)]

    if len(hits) == 1:
        return hits[0]
    if len(hits) > 1:
        raise ValidationError(
            f"Container definition {rec_container.definition_ref!r} matches {len(hits)} definitions "
            f"in module {module_def.short_name}; cannot determine which scope"
        )

    # Fallback: try short name
    return module_def.containers.get(rec_container.short_name) if module_def else None


def merge_module_configurations(configs: List[EcucModuleConfiguration]) -> Optional[EcucModuleConfiguration]:
    """Merge multiple module configuration blocks into one.

    Combines containers (recursively by short_name), parameters, and references;
    raises ValidationError on value conflicts.

    Args:
        configs: List of EcucModuleConfiguration blocks (same module, different SHORT-NAME)

    Returns:
        Single merged EcucModuleConfiguration, or None if empty

    Raises:
        ValidationError: If the same parameter or reference has conflicting values
    """
    if not configs:
        return None
    if len(configs) == 1:
        return configs[0]

    def _merge_containers(target: EcucContainerValue, src: EcucContainerValue) -> None:
        # 1. Single parameter values
        for name, val in src.parameter_values.items():
            if name in target.parameter_values:
                existing = target.parameter_values[name]
                if existing.value != val.value:
                    raise ValidationError(
                        f"Parameter conflict for '{name}' in '{target.short_name}': "
                        f"'{existing.value}' vs '{val.value}'"
                    )
            else:
                target.parameter_values[name] = val

        # 2. Multi-valued parameters
        for name, vals in src.multi_parameter_values.items():
            if name in target.multi_parameter_values:
                existing_vals = [p.value for p in target.multi_parameter_values[name]]
                new_vals = [p.value for p in vals]
                if existing_vals != new_vals:
                    raise ValidationError(
                        f"Multi-parameter conflict for '{name}' in '{target.short_name}': "
                        f"{existing_vals!r} vs {new_vals!r}"
                    )
            else:
                target.multi_parameter_values[name] = list(vals)

        # 3. Single reference values
        for name, val in src.reference_values.items():
            if name in target.reference_values:
                existing = target.reference_values[name]
                if existing.value_ref != val.value_ref:
                    raise ValidationError(
                        f"Reference conflict for '{name}' in '{target.short_name}': "
                        f"'{existing.value_ref}' vs '{val.value_ref}'"
                    )
            else:
                target.reference_values[name] = val

        # 4. Multi-valued references
        for name, vals in src.multi_reference_values.items():
            if name in target.multi_reference_values:
                existing_refs = [r.value_ref for r in target.multi_reference_values[name]]
                new_refs = [r.value_ref for r in vals]
                if existing_refs != new_refs:
                    raise ValidationError(
                        f"Multi-reference conflict for '{name}' in '{target.short_name}': "
                        f"{existing_refs!r} vs {new_refs!r}"
                    )
            else:
                target.multi_reference_values[name] = list(vals)

        # 5. Sub-containers (recursive)
        for sub in src.sub_containers:
            existing_sub = next(
                (c for c in target.sub_containers if c.short_name == sub.short_name),
                None,
            )
            if existing_sub is not None:
                _merge_containers(existing_sub, sub)
            else:
                target.add_sub_container(sub)

    # Merge into first config
    result = configs[0]

    for cfg in configs[1:]:
        # Containers: recursive union by short_name
        for sub in cfg.containers:
            existing_c = next(
                (c for c in result.containers if c.short_name == sub.short_name),
                None,
            )
            if existing_c is not None:
                _merge_containers(existing_c, sub)
            else:
                result.add_container(sub)

        # Parameters: union with conflict detection
        for name, value in cfg.parameter_values.items():
            if name in result.parameter_values:
                existing = result.parameter_values[name]
                if existing.value != value.value:
                    raise ValidationError(
                        f"Parameter conflict for '{name}': "
                        f"'{existing.value}' vs '{value.value}'"
                    )
            else:
                result.parameter_values[name] = value

        # Variant overrides: union per variant
        for var_name, ov_map in (getattr(cfg, "variant_overrides", None) or {}).items():
            if isinstance(ov_map, dict) and ov_map:
                result.variant_overrides.setdefault(var_name, {}).update(ov_map)

    return result


class PreLockedError(ValueError):
    """A Pre (preconfigured) value the user may not edit, per design §6.5 (D1: locked).

    Raised by :meth:`ConfigurationManager.check_editable` and by every undo command
    constructor in ``ui/commands.py``: a blocked edit never reaches the model, so the undo
    stack never learns about it. ``key`` is the ``ValueKey`` the lock refused
    (``"C:/<M>/…"``, ``"P:/<M>/…"`` or ``"R:/<M>/…"``); the UI names it in the status bar.

    A ``ValueError``, so a caller that already catches ``ValueError`` around an edit keeps
    working, and one that must tell the two apart can.
    """

    def __init__(self, key: str, message: Optional[str] = None):
        self.key = key
        super().__init__(message or f"该值是预配置（PRE），已锁定：{key}")


class ProjectType(Enum):
    VECTOR = "Vector DaVinci"
    EB_TRESOS = "EB Tresos"
    UNKNOWN = "Unknown"


class ProjectTypeDetector:
    """Detects the type of AUTOSAR project (Vector vs EB)"""
    
    @staticmethod
    def detect(project_root: Path) -> ProjectType:
        """Detect project type based on marker files"""
        if not project_root.exists():
            return ProjectType.UNKNOWN

        # Check for .dpa file — but read stored metadata first, because EB imports
        # also save as .dpa with "project_type" set to "EB Tresos".  Extension-only
        # detection would wrongly reclassify those as Vector on re-open.
        dpa_files = list(project_root.glob("*.dpa"))
        if dpa_files:
            # Try to read the saved project_type from the first .dpa file found.
            stored_type = ProjectTypeDetector._read_stored_project_type(dpa_files[0])
            if stored_type is not None:
                return stored_type
            # Metadata absent or unreadable — fall back to extension heuristic.
            return ProjectType.VECTOR

        # Check for EB Tresos markers
        if (project_root / ".tresos").exists() or (project_root / ".project").exists():
            # Could check content of .project for tresos nature, but existence is a strong hint
            return ProjectType.EB_TRESOS

        return ProjectType.UNKNOWN

    @staticmethod
    def _read_stored_project_type(dpa_path: Path) -> Optional['ProjectType']:
        """Read the project_type field saved inside a .dpa JSON file.

        Returns the matching ProjectType if the field is present and recognised,
        or None if the file cannot be read or the field is missing.
        """
        import json
        try:
            with open(dpa_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            raw = data.get("project_type", "")
            if not isinstance(raw, str):
                return None
            raw_lower = raw.lower()
            if "eb" in raw_lower or "tresos" in raw_lower:
                return ProjectType.EB_TRESOS
            if "vector" in raw_lower or "davinci" in raw_lower:
                return ProjectType.VECTOR
            return None
        except Exception:
            return None


class ConfigLoader:
    """Helper to load Definitions and Configurations based on Project Type"""
    
    @staticmethod
    def get_def_search_paths(project_root: Path) -> List[Path]:
        """Get list of paths to search for ECUC-MODULE-DEF files"""
        paths = [project_root]
        
        project_type = ProjectTypeDetector.detect(project_root)
        
        if project_type == ProjectType.EB_TRESOS:
            # Add TRESOS_PLUGINS_PATH
            tresos_plugins = os.environ.get('TRESOS_PLUGINS_PATH')
            if tresos_plugins:
                plugin_path = Path(tresos_plugins)
                if plugin_path.exists():
                    paths.append(plugin_path)
                    # Also search inside subdirectories of plugins often
                    # But globbing handles that usually. 
                    # For now, just adding the root plugins path is a good step.
        
        return paths


class RecFileScanner:
    """Scanner for recommended configuration (*_rec.arxml) files"""
    
    @staticmethod
    def find_rec_files(project_root: Path) -> Dict[str, Path]:
        """Find all _rec.arxml files in project directory
        
        Args:
            project_root: Path to project root directory
            
        Returns:
            Dict mapping module name to rec file path
        """
        rec_files = {}
        
        # Search for *_rec.arxml files
        for rec_path in project_root.rglob("*_rec.arxml"):
            # Extract module name from filename
            # e.g., "CanNm_rec.arxml" -> "CanNm"
            filename = rec_path.stem  # e.g., "CanNm_rec"
            if filename.endswith("_rec"):
                module_name = filename[:-4]  # Remove "_rec" suffix
                rec_files[module_name] = rec_path
        
        return rec_files
    
    @staticmethod
    def find_rec_for_module(project_root: Path, module_name: str) -> Optional[Path]:
        """Find the rec file for a specific module
        
        Args:
            project_root: Path to project root directory
            module_name: Name of the module to find rec file for
            
        Returns:
            Path to rec file if found, None otherwise
        """
        # Try common patterns
        patterns = [
            f"{module_name}_rec.arxml",
            f"{module_name.lower()}_rec.arxml",
            f"{module_name}_Rec.arxml",
        ]
        
        for pattern in patterns:
            matches = list(project_root.rglob(pattern))
            if matches:
                return matches[0]

        return None

    @staticmethod
    def modules_in_file(rec_file_path: Path) -> List[str]:
        """Names of the modules a recommended-values file configures, sorted.

        A module's name is the last segment of its DEFINITION-REF, else its SHORT-NAME
        without a ``_Pre``/``_Rec`` suffix.  Empty when the file cannot be read.
        """
        import lxml.etree as etree

        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.parse(str(rec_file_path), parser).getroot()
        except (OSError, etree.XMLSyntaxError):
            return []

        def child_text(elem, tag):
            child = next((c for c in elem if etree.QName(c).localname == tag), None)
            return (child.text or "").strip() if child is not None else ""

        names = set()
        for elem in root.iter():
            if not isinstance(elem.tag, str) or etree.QName(elem).localname != "ECUC-MODULE-CONFIGURATION-VALUES":
                continue
            def_ref = child_text(elem, "DEFINITION-REF").rstrip("/")
            name = def_ref.rsplit("/", 1)[-1] if def_ref else child_text(elem, "SHORT-NAME")
            for suffix in ("_Pre", "_Rec"):
                if not def_ref and name.endswith(suffix):
                    name = name[:-len(suffix)]
            if name:
                names.add(name)
        return sorted(names)


class DefFileScanner:
    """Scanner for module definition files (*.arxml, *.xdm)"""
    
    @staticmethod
    def find_def_files(search_paths: List[Path]) -> Dict[str, Path]:
        """Find all definition files in search paths
        
        Args:
            search_paths: List of paths to search (files or directories)
            
        Returns:
            Dict mapping module name (from filename) to file path
        """
        def_files = {}
        
        for search_path in search_paths:
            if not search_path.exists():
                continue
                
            if search_path.is_file():
                # Single file
                if search_path.suffix in ['.arxml', '.xdm']:
                    # Heuristic: filename is module name (e.g. Adc.xdm -> Adc)
                    module_name = search_path.stem
                    # Filter out config files (e.g. *_Config.arxml, *_rec.arxml)
                    if not module_name.endswith("_Config") and not module_name.endswith("_rec"):
                        def_files[module_name] = search_path
            else:
                # Directory search
                for ext in ['*.arxml', '*.xdm']:
                    for file_path in search_path.rglob(ext):
                        module_name = file_path.stem
                        # Filter out config/rec files
                        if not module_name.endswith("_Config") and not module_name.endswith("_rec"):
                            # Avoid duplicates (wins first found, but could optimize)
                            if module_name not in def_files:
                                def_files[module_name] = file_path
                                
        return def_files


@dataclass
class EpcValueCandidate:
    """A parsed value block with its source identity, before package binding."""
    file: Path
    short_name: str
    definition_ref: Optional[str]
    source_chip: Optional[str]
    configuration: EcucModuleConfiguration


class EpcFileScanner:
    """Discover value sources without discarding provenance or ambiguity."""

    @staticmethod
    def _source_chip(path: Path) -> Optional[str]:
        # Inspect ancestors as well: the caller may explicitly select an output dir.
        for parent in path.parents:
            if parent.name == "output" and parent.parent.parent.name == "Config":
                return parent.parent.name
        return None

    @staticmethod
    def discover_value_candidates(
        project_root: Path, chip_name: Optional[str] = None,
        diagnostics: Optional[List[str]] = None,
    ) -> List[EpcValueCandidate]:
        """All eligible parsed blocks; recursive fallback never bypasses chip bounds.

        Unknown-chip values must reside outside plugin packages, in the explicitly
        designated source tree. XDM discovery stays at its selected directory's
        top level so plugin definitions/Pre values cannot masquerade as Active.
        """
        from . import eb_import
        from lxml import etree

        root = Path(project_root)
        notices = diagnostics if diagnostics is not None else []
        if not root.is_dir():
            return []
        paths = set(root.rglob("*.epc")) | set(root.rglob("*_Config.arxml"))
        paths.update(root.glob("*.xdm"))
        candidates: List[EpcValueCandidate] = []
        for path in sorted(paths, key=lambda p: p.as_posix()):
            source_chip = EpcFileScanner._source_chip(path)
            if chip_name and source_chip and source_chip.casefold() != chip_name.casefold():
                notices.append(f"Excluded other-chip value source {path.as_posix()} (chip={source_chip}, selected={chip_name})")
                continue
            # Never include native plugin configuration defaults as user Active.
            parents = [p for p in path.parents if p == root or root in p.parents]
            if any((p / "plugin.xml").is_file() for p in parents):
                notices.append(f"Excluded plugin value source {path.as_posix()}")
                continue
            try:
                configs = eb_import.parse_value_configurations(path)
            except (OSError, ValueError, etree.XMLSyntaxError) as exc:
                notices.append(f"Cannot read value source {path.as_posix()}: {exc}")
                continue
            if not configs:
                notices.append(f"No module configuration in {path.as_posix()}")
            for cfg in configs:
                candidates.append(EpcValueCandidate(
                    path, cfg.short_name, (cfg.definition_ref or "").rstrip("/") or None,
                    source_chip, cfg,
                ))
        return candidates

    @staticmethod
    def find_epc_files(project_root: Path, chip_name: Optional[str] = None) -> Dict[str, Path]:
        """Compatibility projection: no first-file choice for ambiguous sources.

        Importers use discover_value_candidates to merge validated fragments.
        This legacy single-path interface rejects any module needing more than
        one source file; it cannot represent that data without losing values.
        """
        from . import eb_import

        candidates = EpcFileScanner.discover_value_candidates(project_root, chip_name)
        _resolved, errors = eb_import.resolve_value_candidates(candidates)
        if errors:
            raise ValueError("; ".join(errors[name] for name in sorted(errors)))
        groups: Dict[str, List[EpcValueCandidate]] = {}
        for candidate in candidates:
            name = (candidate.definition_ref or "").rsplit("/", 1)[-1] or candidate.short_name
            groups.setdefault(name, []).append(candidate)
        result: Dict[str, Path] = {}
        for name, items in sorted(groups.items()):
            paths = {item.file for item in items}
            definitions = {item.definition_ref for item in items}
            if len(paths) != 1 or len(definitions) != 1:
                raise ValueError(f"Ambiguous value sources for {name}: " + ", ".join(
                    f"{item.file.as_posix()} ({item.definition_ref}, chip={item.source_chip})"
                    for item in items))
            result[name] = items[0].file
        return result

    @staticmethod
    def list_module_names(value_file: Path) -> List[str]:
        """List module names of all module configurations inside a value file.

        EB value files may bundle several ECUC-MODULE-CONFIGURATION-VALUES
        elements; import must consider every one, not just the filename stem.

        A module name is the last segment of the block's DEFINITION-REF
        (``/MICROSAR/vBRS`` -> ``vBRS``), so blocks whose SHORT-NAME differs from
        the module (``vBRS_Pre``, ``vBRS_Rec``) still gate as ``vBRS``. Files
        without a DEFINITION-REF fall back to their SHORT-NAME.

        Returns an empty list when the file is not a standard ARXML value file.
        """
        import lxml.etree as etree
        names: List[str] = []
        try:
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            root = etree.parse(str(value_file), parser).getroot()
            for tag in ('{http://autosar.org/schema/r4.0}ECUC-MODULE-CONFIGURATION-VALUES',
                        'ECUC-MODULE-CONFIGURATION-VALUES'):
                for elem in root.iter(tag):
                    def_ref = None
                    for ref_tag in ('{http://autosar.org/schema/r4.0}DEFINITION-REF', 'DEFINITION-REF'):
                        ref_elem = elem.find(ref_tag)
                        if ref_elem is not None and ref_elem.text:
                            def_ref = ref_elem.text.strip()
                            break

                    if def_ref:
                        name = def_ref.rstrip('/').rsplit('/', 1)[-1]
                    else:
                        name = None
                        for sn_tag in ('{http://autosar.org/schema/r4.0}SHORT-NAME', 'SHORT-NAME'):
                            sn = elem.find(sn_tag)
                            if sn is not None and sn.text:
                                name = sn.text.strip()
                                break

                    if name and name not in names:
                        names.append(name)
                if names:
                    break
        except (etree.XMLSyntaxError, OSError) as e:
            logger.debug("list_module_names(%s) failed: %s", value_file, e)
        return names

    @staticmethod
    def detect_available_chips(project_root: Path) -> List[str]:
        """Detect available chips from Config/ subdirectories"""
        chips = []
        config_dir = project_root / "Config"
        if config_dir.is_dir():
            for chip_dir in sorted(config_dir.iterdir()):
                if chip_dir.is_dir() and (chip_dir / "output").exists():
                    chips.append(chip_dir.name)
        return chips


class ConfigurationManager:
    """Manages ECUC configuration instances based on definitions"""
    
    def __init__(self, module_def: EcucModuleDef, project_context=None, def_missing: bool = False):
        """Initialize configuration manager
        
        Args:
            module_def: Module definition (template)
            project_context: Optional reference to WorkspaceProject
            def_missing: True if the definition file was missing and this is a stub
        """
        self.module_def = module_def
        self.project_context = project_context
        self.def_missing = def_missing
        self.loaded_config_path: Optional[Path] = None
        
        # Create empty configuration
        cfg_kwargs = {}
        if module_def is not None and hasattr(module_def, "default_config_variant"):
            cfg_kwargs["implementation_config_variant"] = module_def.default_config_variant()
        self.configuration = EcucModuleConfiguration(
            short_name=module_def.short_name,
            definition_ref=module_def.definition_ref,
            **cfg_kwargs,
        )
        
        # Instance counters for auto-naming
        self._instance_counters: Dict[str, int] = {}
        
        # Custom rules
        self.custom_rule_files: List[Path] = []

    # --- Pre read-only lock (design §6.5 D1, §6.8) ------------------------------

    def _baseline_lock_info(self):
        """``(baseline, unlocked, root)`` for the Pre lock, or ``None`` when there is no
        baseline to enforce.

        The baseline and the unlock list come from the project context — the same objects
        the merge and the origin computation read, so the lock cannot disagree with them:
        a key the merge forces back is exactly a key this rejects.

        The one predicate that also decides the UI badge is :func:`baseline.display.module_note`:
        when it has something to say about the module (``基线不可用``), nothing is known to be
        Pre and this answers ``None``. The panel therefore cannot enforce a lock while it
        suppresses the lock marker, or the other way round.

        Returns:
            ``(baseline, set(entry.pre_unlocked), root)``, or ``None`` when there is no
            ``project_context``, no module entry, no baseline for this module, or the
            baseline cannot speak for its values (layers dropped, or a snapshot without
            layers): then nothing is known to be Pre and the lock stays off, as §6.5's
            migrated-project rule requires.
        """
        from .baseline.display import module_note

        project = self.project_context
        if project is None:
            return None
        name = self.module_def.short_name if self.module_def is not None else None
        if not name:
            return None
        baseline = getattr(project, "baselines", {}).get(name)
        if baseline is None or module_note(baseline) is not None:
            return None
        entry = getattr(project, "module_entries", {}).get(name)
        unlocked = set(getattr(entry, "pre_unlocked", None) or ())
        # Every key is built re-rooted on the name the baseline used; a baseline composed
        # for a name other than the module's own would otherwise never match.
        return baseline, unlocked, baseline.module_name or name

    def _edit_key(self, instance, name: Optional[str]) -> Optional[str]:
        """The ``ValueKey`` of the value an edit would write, rooted like the baseline's.

        ``name`` is a parameter, a reference, or ``None`` for the container itself. Keys are
        built by the ``value_index`` helpers and then re-rooted, never formatted by hand:
        the lock compares them as strings with the baseline's ``pre_keys``.

        Returns:
            The key, or ``None`` when the name cannot be keyed: no container definition
            resolves, so nothing says whether an unrecognised name is a parameter (``P:``)
            or a reference (``R:``). Keying it as a parameter would invent a key the value
            file never wrote and could unlock or badge the wrong value — and with a locked
            Pre key a wrong ``P:`` guess would also let the edit through, since no ``P:``
            key is in ``pre_keys``. A caller that must not care (``check_editable``, where
            the module def is the one the whole lock is built on) keeps working.
        """
        from .baseline.values import (
            container_key, module_param_key, param_key, ref_key)

        if isinstance(instance, EcucModuleConfiguration):
            # rooted on the configuration's own name; the caller re-roots the key
            return module_param_key(instance.short_name, name or "")
        if name is None:
            return container_key(instance)
        container_def = self.get_container_def(instance.definition_ref)
        if container_def is None:
            return None
        if name in container_def.references:
            return ref_key(instance, name)
        return param_key(instance, name)

    def check_editable(self, instance, name: Optional[str] = None) -> None:
        """Raise :class:`PreLockedError` when this edit touches a locked Pre value.

        Args:
            instance: The container the edit writes (or deletes, renames, moves), or an
                :class:`EcucModuleConfiguration` for a module-level parameter.
            name: The parameter or reference name; ``None`` checks the container itself.

        Raises:
            PreLockedError: the key is in the baseline's Pre ownership set
                (``baseline.pre_keys``) and not in the module's ``pre_unlocked`` list.

        No ``project_context``, no baseline for the module, or a baseline whose layers were
        dropped ⇒ nothing is locked (a format ≤7 module edits exactly as before, and a
        dropped layer set means nothing is known to be Pre).
        """
        info = self._baseline_lock_info()
        if info is None:
            return
        baseline, unlocked, root = info
        key = self._reroot_key(self._edit_key(instance, name), root)
        if key in baseline.pre_keys and key not in unlocked:
            raise PreLockedError(key)

    def _reroot_key(self, key: Optional[str], root: str) -> Optional[str]:
        """``key`` with its module segment replaced by ``root`` (a no-op when equal)."""
        from .baseline.values import re_root_key

        if isinstance(key, str) and len(key) > 1 and key[1] == ":":
            return re_root_key(key, root)
        return key

    def pre_lock_key(self, instance, name: Optional[str] = None) -> Optional[str]:
        """The Pre ``ValueKey`` a value is stored under, when Pre owns it at all.

        Returns the key whether or not it is locked — the panel needs it to unlock and to
        re-lock again — or ``None`` when the key is not in the module's Pre ownership set,
        there is no baseline, or the baseline's layers were dropped.
        """
        key = self.value_key(instance, name)
        if key is None:
            return None
        baseline, _, _ = self._baseline_lock_info()
        return key if key in baseline.pre_keys else None

    def value_key(self, instance, name: Optional[str] = None) -> Optional[str]:
        """The baseline key space key of a value, or ``None`` without a baseline.

        This is the one place a live value becomes a ``ValueKey``: built with the
        ``value_index`` helpers and re-rooted on the name the baseline used, so it compares
        as a string with ``pre_keys`` and the layer map.

        ``None`` when the name cannot be keyed at all — no baseline, or a container whose
        definition does not resolve, so nothing says whether the name is a parameter (``P:``)
        or a reference (``R:``). Guessing ``P:`` would invent a key no value file wrote and
        could badge or unlock the wrong value; a caller that gets ``None`` shows nothing.
        """
        info = self._baseline_lock_info()
        if info is None:
            return None
        return self._reroot_key(self._edit_key(instance, name), info[2])

    def pre_unlock_state(self, instance,
                         name: Optional[str] = None) -> Optional[str]:
        """``"locked"``, ``"unlocked"``, or ``None`` (Pre does not own this value).

        The panel greys a value for ``"locked"`` only: an unlocked Pre value is the user's to
        edit even though ``origin`` still has no unlocked-Pre member (see :mod:`origin`).
        """
        key = self.pre_lock_key(instance, name)
        if key is None:
            return None
        baseline, unlocked, _ = self._baseline_lock_info()
        return "unlocked" if key in unlocked else "locked"

    def set_pre_unlocked(self, instance, name: Optional[str] = None,
                         unlocked: bool = True) -> bool:
        """Record (or clear) the unlock of one Pre key in ``.dpa``; False when Pre owns none.

        The list is kept sorted and free of duplicates, so the project file is stable. The
        project is marked modified: the unlock is a decision the user made and has to save.

        Returns:
            Whether the value is Pre-owned and now in the requested state.
        """
        key = self.pre_lock_key(instance, name)
        project = self.project_context
        if key is None or project is None:
            return False
        module = self.module_def.short_name
        entry = getattr(project, "module_entries", {}).get(module)
        if entry is None:
            return False
        keys = set(getattr(entry, "pre_unlocked", None) or ())
        if unlocked:
            if key in keys:
                return True
            keys.add(key)
        else:
            keys.discard(key)
        entry.pre_unlocked = sorted(keys)
        project.is_modified = True
        return True

    def value_origin(self, instance, name: Optional[str] = None, origins=None):
        """The :class:`~core.baseline.origin.Origin` of one value, for the panel to show.

        Args:
            instance: The container (or module configuration) the value lives in.
            name: The parameter or reference; ``None`` for the container itself.
            origins: An optional ``{ValueKey: Origin}`` map for the whole module, from
                :meth:`origins`. The panel passes one per populate: computing it per value
                would flatten the module twice for every row.

        Returns:
            The origin, or ``None`` when there is no baseline to compare with, when the
            baseline's layers were dropped (``基线不可用``: every value would be ``USER``,
            which is not an origin the user can act on), or when the value is not set.
        """
        if origins is not None:
            key = self.value_key(instance, name)
        else:
            info = self._baseline_lock_info()
            if info is None:
                return None
            key = self._reroot_key(self._edit_key(instance, name), info[2])
            if key is not None:
                origins = self.origins()
        return None if key is None else origins.get(key)

    def origins(self) -> Dict[str, Any]:
        """``{ValueKey: Origin}`` for every value of this module, computed once.

        Two flattens (Active and Base) and the layer map, as :func:`origins_for` does it;
        an empty dict when there is no baseline or its layers were dropped. Meant to be
        called once per panel populate and looked up per row.
        """
        from .baseline.display import module_note
        from .baseline.origin import origins_for

        info = self._baseline_lock_info()
        if info is None:
            return {}
        baseline, unlocked, root = info
        if module_note(baseline) is not None:
            return {}
        return origins_for(self.configuration, baseline.base_config, baseline.layers,
                           unlocked, baseline.pre_keys, root)

    def locked_keys(self, instances) -> List[str]:
        """The locked keys among ``(instance, name)`` pairs, sorted (batch edit report)."""
        from .baseline.display import partition_locked

        return partition_locked(self, instances)[1]
    
    def create_container_instance(self,
                                  container_def: EcucContainerDef,
                                  parent: Optional[EcucContainerValue] = None,
                                  instance_name: Optional[str] = None) -> EcucContainerValue:
        """Create a new container instance based on definition
        
        Args:
            container_def: Container definition (template)
            parent: Parent container instance (None for top-level)
            instance_name: Custom name, or auto-generate if None
            
        Returns:
            Created EcucContainerValue instance
            
        Raises:
            ValidationError if constraints are violated
        """
        # Check multiplicity constraints
        if parent:
            self._check_multiplicity_before_add(container_def, parent)
        else:
            self._check_multiplicity_before_add_toplevel(container_def)
        
        # Generate instance name if not provided
        if not instance_name:
            instance_name = self._generate_instance_name(container_def, parent)
        
        # Check for duplicate name
        self._check_duplicate_name(instance_name, container_def, parent)
        
        # Create instance (DEFINITION-REF: absolute path in the definition file)
        instance = EcucContainerValue(
            short_name=instance_name,
            definition_ref=defrefs.absolute_ref(self.module_def, container_def.definition_ref),
            index=self._get_next_index(container_def.short_name)
        )
        instance.def_dest_type = defrefs.container_dest(container_def)

        # Initialize with the defaults the definition gives.  A parameter without any default
        # gets no invented value: a required one is the user's to set (validation reports it),
        # an optional one stays unset, as EB leaves it disabled.
        computed = []
        for param_name, param_def in container_def.parameters.items():
            if param_def.default_value is not None:
                instance.set_parameter_value(
                    param_name,
                    param_def.default_value,
                    defrefs.absolute_ref(self.module_def, param_def.definition_ref)
                )
                instance.parameter_values[param_name].dest_type = defrefs.parameter_dest(param_def)
            elif param_def.default_expr:
                computed.append(param_name)     # needs the instance in its place: below

        # Add to parent or top-level; roll back tree/registry side effects on error
        prev_parent_dirty = (parent.is_modified, parent.last_modified) if parent else None
        prev_cfg_dirty = self.configuration.is_modified
        try:
            if parent:
                parent.add_sub_container(instance)
            else:
                self.configuration.add_container(instance)

            if computed:
                self._apply_computed_defaults(instance, container_def, computed)

            self._apply_package_rec_defaults(instance, container_def, computed_names=set(computed))
        except Exception:
            self.configuration._unregister_instance(instance)
            if parent:
                parent.sub_containers[:] = [c for c in parent.sub_containers if c is not instance]
                parent.is_modified, parent.last_modified = prev_parent_dirty
            else:
                self.configuration.containers[:] = [
                    c for c in self.configuration.containers if c is not instance
                ]
            self.configuration.is_modified = prev_cfg_dirty
            instance.parent = None
            instance.module_config = None
            raise

        return instance

    def _apply_package_rec_defaults(
        self,
        instance: EcucContainerValue,
        container_def: EcucContainerDef,
        computed_names: Optional[set] = None,
    ) -> None:
        """Populate initial parameter values on a new container instance from package REC (W5)."""
        project = self.project_context
        if project is None or getattr(project, "format_version", 0) < 8 or self.module_def is None:
            return
        pkg = (getattr(project, "packages", None) or {}).get(self.module_def.short_name)
        if pkg is None or not getattr(pkg.manifest, "rec", None):
            return

        chip = getattr(project, "selected_chip", None)
        cache_key = (pkg.root, chip)
        cache = getattr(self, "_rec_defaults_cache", None)
        if cache is None or cache[0] != cache_key:
            try:
                rec_configs = pkg.load_rec(chip)
            except Exception:
                return
            self._rec_defaults_cache = (cache_key, rec_configs)
        else:
            rec_configs = cache[1]
        if not rec_configs:
            return

        target_def_ref = container_def.definition_ref
        mod_name = self.module_def.short_name

        def _find_matching_rec(containers: List[EcucContainerValue]) -> Optional[EcucContainerValue]:
            fallback: Optional[EcucContainerValue] = None
            for rc in containers:
                if rc.definition_ref and defrefs.matches_container_def(
                    rc.definition_ref, target_def_ref, rc.short_name, mod_name
                ):
                    if rc.short_name == instance.short_name:
                        return rc
                    if fallback is None:
                        fallback = rc
                nested = _find_matching_rec(rc.sub_containers)
                if nested is not None:
                    if nested.short_name == instance.short_name:
                        return nested
                    if fallback is None:
                        fallback = nested
            return fallback

        matched_rec: Optional[EcucContainerValue] = None
        for rec_cfg in rec_configs:
            candidate = _find_matching_rec(rec_cfg.containers)
            if candidate is not None:
                matched_rec = candidate
                if candidate.short_name == instance.short_name:
                    break
        if matched_rec is None:
            return

        computed_names = computed_names or set()
        for param_name, rec_param in matched_rec.parameter_values.items():
            if rec_param.value is None or param_name in computed_names:
                continue
            if self.pre_unlock_state(instance, param_name) == "locked":
                continue
            param_def = container_def.parameters.get(param_name)
            static_default = param_def.default_value if param_def is not None else None
            existing_val = instance.parameter_values.get(param_name)
            if existing_val is not None and existing_val.value != static_default:
                continue
            try:
                self.set_parameter_value(instance, param_name, rec_param.value, enforce_lock=False)
            except Exception:
                pass

    def _apply_computed_defaults(self, instance: EcucContainerValue, container_def: EcucContainerDef,
                                 names: List[str]):
        """Evaluate the XPath defaults (EB XDM DEFAULT type="XPath") of a new instance in its
        place in the configuration.  One that cannot be evaluated leaves its parameter unset
        and is logged."""
        project = self.project_context
        managers = list(getattr(project, "module_managers", {}).values()) if project else []
        if self not in managers:
            managers.append(self)
        modules = [(m.module_def, m.configuration) for m in managers
                   if m.module_def is not None and not getattr(m, "def_missing", False)]
        resources = getattr(project, "ecu_resources", None) or {}
        try:
            # The EB XPath engine lives in the generator package; importing it inside the
            # guard keeps a broken generator (or a missing optional import) from stopping
            # the container creation, exactly like a failed evaluation.
            from ..generator.eb.computed_defaults import computed_defaults

            values, failures = computed_defaults(modules, instance, container_def, names, resources)
        except Exception as e:  # noqa: BLE001 - computing defaults must never stop the creation
            values, failures = {}, {name: f"{type(e).__name__}: {e}" for name in names}
        for name, value in values.items():
            try:
                # A computed default is DERIVED, not a user edit: it is computed for a new
                # instance and the merge treats it as the baseline's. Without the bypass a
                # Pre-owned key would raise out of create_container_instance — and thus out
                # of PasteContainerCommand.redo — for a value the user never touched.
                self.set_parameter_value(instance, name, value, enforce_lock=False)
            except ValidationError as e:
                failures[name] = str(e)
        for name, why in sorted(failures.items()):
            logger.warning("Default of %s/%s not computed, left unset: %s", instance.get_path(), name, why)
    
    def delete_container_instance(self,
                                  instance: EcucContainerValue,
                                  parent: Optional[EcucContainerValue] = None,
                                  enforce_lock: bool = True,
                                  *,
                                  ignore_ref_values: Optional[set] = None):
        """Delete a container instance

        Args:
            instance: Instance to delete
            parent: Parent container (None for top-level)
            enforce_lock: Check the Pre lock first (the default). The one caller that
                passes False undoes a container *this run* created for an edit the lock
                then refused — that is cleanup, not a user deleting a Pre container, and
                refusing it would leave an empty container behind.
            ignore_ref_values: Optional set of ``id(EcucReferenceValue)`` entries
                to exclude (used only by CreateContainerCommand undo for pre-existing
                dangling references that it reverts safely).

        Raises:
            ValidationError if constraints are violated
            PreLockedError if the container is a locked Pre container and ``enforce_lock``
        """
        if enforce_lock:
            self.check_editable(instance)      # a Pre container is not the user's to delete
        # Get container definition
        container_def = self.get_container_def(instance.definition_ref)
        if not container_def:
            raise ValidationError(f"Container definition not found: {instance.definition_ref}")
        
        # Note: lower_multiplicity check is skipped to give users more flexibility
        # Validation will warn about missing required instances separately
        
        
        # Check if instance is referenced by other containers
        refs = self._find_references_to(instance, ignore_ref_values=ignore_ref_values)
        if refs:
            ref_details = ', '.join([f"{src.short_name}.{ref_name}" for src, ref_name in refs])
            raise ValidationError(
                f"Cannot delete {instance.short_name}: "
                f"Referenced by {len(refs)} other container(s): {ref_details}"
            )
        
        # Remove instance
        if parent:
            parent.remove_sub_container(instance)
            # Unregister from configuration registry
            self.configuration._unregister_instance(instance)
        else:
            self.configuration.remove_container(instance)
            
        # Clean up outgoing references from this container tree (important for project-level reverse indexing)
        if self.project_context:
            self.project_context.unregister_container_references(instance)
            
    def add_container_instance(self, instance: EcucContainerValue, parent: Optional[EcucContainerValue] = None):
        """Add an existing container instance (e.g. from paste/undo)
        
        Args:
            instance: Instance to add
            parent: Parent container (None for top-level)
        
        Note:
            Multiplicity validation should be performed by the caller before invoking this method.
            For paste operations, use _check_multiplicity_before_add() beforehand.
            For undo operations, the previous state is assumed valid.
        """
        prev_parent = instance.parent
        prev_mod_name = instance.module_name
        prev_mod_cfg = instance.module_config
        prev_parent_dirty = (parent.is_modified, parent.last_modified) if parent else None
        prev_cfg_dirty = self.configuration.is_modified
        try:
            if parent:
                parent.add_sub_container(instance)
                # Register in configuration registry
                self.configuration._register_instance(instance)
            else:
                self.configuration.add_container(instance)
        except Exception:
            self.configuration._unregister_instance(instance)
            if parent:
                parent.sub_containers[:] = [c for c in parent.sub_containers if c is not instance]
                parent.is_modified, parent.last_modified = prev_parent_dirty
            else:
                self.configuration.containers[:] = [
                    c for c in self.configuration.containers if c is not instance
                ]
            self.configuration.is_modified = prev_cfg_dirty
            instance.parent = prev_parent
            instance.module_name = prev_mod_name
            instance.module_config = prev_mod_cfg
            raise
    
    def set_parameter_value(self,
                           container: EcucContainerValue,
                           param_name: str,
                           value: Any,
                           enforce_lock: bool = True):
        """Set parameter value with validation and type conversion

        Args:
            container: Container instance
            param_name: Parameter name
            value: New value (will be converted to appropriate type)
            enforce_lock: Check the Pre lock first (the default). Undo/redo passes False:
                the lock gates *new* edits only — replaying an edit that was legal when it
                was made must not fail because the user has since re-locked the value.

        Raises:
            ValidationError if parameter not found or value invalid
            PreLockedError if the parameter is a locked Pre value and ``enforce_lock``
        """
        if enforce_lock:
            self.check_editable(container, param_name)
        value = self.convert_parameter_value(container, param_name, value)
        param_def = self.get_container_def(container.definition_ref).parameters[param_name]

        # Set value in container (DEFINITION-REF: absolute path, DEST: the parameter type)
        had_param = param_name in container.parameter_values
        prev_param = container.parameter_values.get(param_name)
        prev_fields = (
            (
                prev_param.definition_ref,
                copy.deepcopy(prev_param.value),
                prev_param.index,
                prev_param.dest_type,
                prev_param.is_modified,
                prev_param.last_modified,
            )
            if prev_param is not None
            else None
        )
        prev_dirty = (container.is_modified, container.last_modified)
        try:
            container.set_parameter_value(param_name, value,
                                          defrefs.absolute_ref(self.module_def, param_def.definition_ref))
            param_value = container.parameter_values[param_name]
            if defrefs.needs_repair(self.module_def, param_value.definition_ref):
                param_value.definition_ref = defrefs.absolute_ref(self.module_def, param_value.definition_ref)
            if param_value.dest_type in (None, defrefs.GENERIC_PARAM_DEST):
                param_value.dest_type = defrefs.parameter_dest(param_def)
        except Exception:
            if had_param and prev_param is not None and prev_fields is not None:
                (
                    prev_param.definition_ref,
                    prev_param.value,
                    prev_param.index,
                    prev_param.dest_type,
                    prev_param.is_modified,
                    prev_param.last_modified,
                ) = prev_fields
                container.parameter_values[param_name] = prev_param
            else:
                container.parameter_values.pop(param_name, None)
            container.is_modified, container.last_modified = prev_dirty
            raise

    def convert_parameter_value(self,
                                container: EcucContainerValue,
                                param_name: str,
                                value: Any) -> Any:
        """``value`` converted to the parameter's type and checked against its definition;
        nothing is changed.

        Raises:
            ValidationError if parameter not found or value invalid
        """
        # Get container definition
        container_def = self.get_container_def(container.definition_ref)
        if not container_def:
            raise ValidationError(f"Container definition not found: {container.definition_ref}")

        # Get parameter definition
        param_def = container_def.parameters.get(param_name)
        if not param_def:
            raise ValidationError(
                f"Parameter '{param_name}' not found in {container_def.short_name}"
            )
        
        # Type conversion and validation
        try:
            if param_def.param_type == EcucParameterType.INTEGER:
                # Fuzzy string conversion (handle 'true'/'false' from ARXML)
                if isinstance(value, str):
                    val_lower = value.strip().lower()
                    if val_lower == 'true': value = 1
                    elif val_lower == 'false': value = 0
                
                value = self._integer_from_input(value, param_def)
                if param_def.min_value is not None and value < param_def.min_value:
                    raise ValidationError(f"{param_name}: value {value} < minimum {param_def.min_value}")
                if param_def.max_value is not None and value > param_def.max_value:
                    raise ValidationError(f"{param_name}: value {value} > maximum {param_def.max_value}")
                    
            elif param_def.param_type == EcucParameterType.FLOAT:
                value = float(value)
                if param_def.min_value is not None and value < param_def.min_value:
                    raise ValidationError(f"{param_name}: value {value} < minimum {param_def.min_value}")
                if param_def.max_value is not None and value > param_def.max_value:
                    raise ValidationError(f"{param_name}: value {value} > maximum {param_def.max_value}")
                    
            elif param_def.param_type == EcucParameterType.BOOLEAN:
                # Convert to bool (handle various inputs)
                if isinstance(value, str):
                    lower_val = value.lower()
                    if lower_val in ('true', '1', 'yes'):
                        value = True
                    elif lower_val in ('false', '0', 'no'):
                        value = False
                    else:
                        raise ValidationError(
                            f"{param_name}: invalid boolean string '{value}', "
                            f"expected one of: true/false, 1/0, yes/no"
                        )
                else:
                    value = bool(value)
                    
            elif param_def.param_type == EcucParameterType.ENUMERATION:
                value = str(value)
                if param_def.literals and value not in param_def.literals:
                    raise ValidationError(
                        f"{param_name}: '{value}' not in allowed values: {param_def.literals}"
                    )
                    
            elif param_def.param_type in (
                EcucParameterType.STRING,
                EcucParameterType.MULTILINE_STRING,
                EcucParameterType.LINKER_SYMBOL,
                EcucParameterType.FUNCTION,
                EcucParameterType.ADD_INFO,
            ):
                value = str(value)
                
        except (ValueError, TypeError) as e:
            raise ValidationError(f"{param_name}: Invalid value type - {e}")

        return value

    @staticmethod
    def _integer_from_input(value: Any, param_def: EcucParameterDef) -> int:
        """An integer value from an int or from text typed by the user.

        Text with a 0x prefix is hexadecimal, and so is every text typed into a
        parameter the definition asks to show in hex (ADMIN-DATA DV:Display
        DefaultFormat=HEX); any other text is decimal.
        """
        if isinstance(value, str):
            text = value.strip()
            if text[:2].lower() == '0x':
                return int(text, 16)
            if param_def.display_format == 'HEX':
                return int(text, 16)
            return int(text)
        return int(value)

    def get_container_def(self, definition_ref: str) -> Optional[EcucContainerDef]:
        """Get container definition by reference path

        Args:
            definition_ref: Definition reference path (absolute or relative)

        Returns:
            EcucContainerDef or None
        """
        if not definition_ref:
            return None

        # Check if it's a relative path (doesn't start with /)
        if not definition_ref.startswith('/'):
            return self.module_def.get_container_def(definition_ref)

        # Parse absolute path: /PackageName/ModuleName/ContainerPath...
        parts = definition_ref.split('/')
        if len(parts) < 3:  # Minimum: ['', 'Package', 'Module']
            return None

        # Try to find module name in path and extract container path
        module_name = self.module_def.short_name
        try:
            module_idx = parts.index(module_name)
            # Container path is everything after module name
            relative_path = '/'.join(parts[module_idx + 1:])
            if relative_path:
                return self.module_def.get_container_def(relative_path)
        except ValueError:
            # Module name not found in path
            pass

        # Fallback: assume format /Package/Module/Container...
        # Take parts after position 2 (skip '', PackageName, ModuleName)
        if len(parts) >= 4:
            relative_path = '/'.join(parts[3:])
            if relative_path:
                return self.module_def.get_container_def(relative_path)

        return None
    
    def _get_parameter_def(self, container: EcucContainerValue, param_name: str) -> Optional[EcucParameterDef]:
        """Get parameter definition from container's definition"""
        container_def = self.get_container_def(container.definition_ref)
        if not container_def:
            return None
        return container_def.parameters.get(param_name)
    
    def _validate_parameter_value(self, param_def: EcucParameterDef, value: Any):
        """Validate parameter value against definition
        
        Raises:
            ValidationError if value is invalid
        """
        if param_def.param_type == EcucParameterType.INTEGER:
            if not isinstance(value, int):
                raise ValidationError(f"{param_def.short_name}: Expected integer, got {type(value).__name__}")
            
            if param_def.min_value is not None and value < param_def.min_value:
                raise ValidationError(
                    f"{param_def.short_name}: Value {value} below minimum {param_def.min_value}"
                )
            
            if param_def.max_value is not None and value > param_def.max_value:
                raise ValidationError(
                    f"{param_def.short_name}: Value {value} above maximum {param_def.max_value}"
                )
        
        elif param_def.param_type == EcucParameterType.ENUMERATION:
            if value not in param_def.literals:
                raise ValidationError(
                    f"{param_def.short_name}: Value '{value}' not in allowed literals: {param_def.literals}"
                )
        
        elif param_def.param_type == EcucParameterType.BOOLEAN:
            if not isinstance(value, bool):
                raise ValidationError(f"{param_def.short_name}: Expected boolean, got {type(value).__name__}")
    
    def _active_variant_for_multiplicity(self) -> Optional[str]:
        if self.project_context is None:
            return None
        return getattr(self.project_context, "active_variant", None)

    @staticmethod
    def _container_visible_in_variant(
        container: EcucContainerValue, active_variant: Optional[str]
    ) -> bool:
        if active_variant is None:
            return True
        c_var = getattr(container, "variant", None)
        return c_var in (None, "") or c_var == active_variant

    def _check_multiplicity_before_add(self, container_def: EcucContainerDef, parent: EcucContainerValue):
        """Check if adding another instance would violate multiplicity"""
        active_variant = self._active_variant_for_multiplicity()
        current_count = self._count_instances_in_parent(
            container_def, parent, active_variant=active_variant
        )
        
        if container_def.upper_multiplicity != -1:  # -1 means unlimited
            if current_count >= container_def.upper_multiplicity:
                raise ValidationError(
                    f"Cannot add more instances: maximum {container_def.upper_multiplicity} "
                    f"instances of {container_def.short_name} allowed"
                )
    
    def _check_multiplicity_before_add_toplevel(self, container_def: EcucContainerDef):
        """Check multiplicity for top-level containers"""
        mod_name = self.module_def.short_name if self.module_def else None
        active_variant = self._active_variant_for_multiplicity()
        current_count = sum(
            1 for c in self.configuration.containers
            if defrefs.same_definition(c.definition_ref, container_def.definition_ref, mod_name)
            and self._container_visible_in_variant(c, active_variant)
        )
        
        if container_def.upper_multiplicity != -1:
            if current_count >= container_def.upper_multiplicity:
                raise ValidationError(
                    f"Cannot add more instances: maximum {container_def.upper_multiplicity} "
                    f"instances of {container_def.short_name} allowed"
                )
    
    def _count_instances_in_parent(
        self,
        container_def: EcucContainerDef,
        parent: EcucContainerValue,
        active_variant: Optional[str] = None,
    ) -> int:
        """Count existing instances of a container definition in parent"""
        mod_name = self.module_def.short_name if self.module_def else None
        return sum(
            1 for c in parent.sub_containers
            if defrefs.same_definition(c.definition_ref, container_def.definition_ref, mod_name)
            and self._container_visible_in_variant(c, active_variant)
        )
    
    def _generate_instance_name(self, container_def: EcucContainerDef, parent: Optional[EcucContainerValue] = None) -> str:
        """Auto-generate unique instance name (e.g., AdcHwUnit_0, AdcHwUnit_1)"""
        base_name = container_def.short_name
        
        if not container_def.is_multiple:
            return base_name
            
        # Find next available index
        counter = 0
        while True:
            candidate_name = f"{base_name}_{counter}"
            if not self._instance_exists(candidate_name, container_def, parent):
                return candidate_name
            counter += 1
    
    def _instance_exists(self, name: str, container_def: EcucContainerDef, parent: Optional[EcucContainerValue] = None) -> bool:
        """Check if instance with name exists in the same scope (name must be unique among siblings)"""
        # Get siblings
        if parent:
            siblings = parent.sub_containers
        else:
            siblings = self.configuration.containers
            
        # Check for name match - AUTOSAR requires short_name to be unique within parent
        for sibling in siblings:
            if sibling.short_name == name:
                return True
        return False


    def _check_duplicate_name(self, name: str, container_def: EcucContainerDef, parent: Optional[EcucContainerValue] = None):
        """Check if name is duplicate and raise ValidationError"""
        if self._instance_exists(name, container_def, parent):
            raise ValidationError(f"Instance with name '{name}' already exists")

    def _get_next_index(self, container_name: str) -> int:
        """Get and increment the instance counter for container_name."""
        idx = self._instance_counters.get(container_name, 0)
        self._instance_counters[container_name] = idx + 1
        return idx
    
    def add_custom_rule_file(self, file_path: Path):
        """Add a custom rule file"""
        if file_path not in self.custom_rule_files:
            self.custom_rule_files.append(file_path)

    def validate_configuration(self) -> 'ValidationResult':
        """Validate current configuration"""
        from .validation_engine import ValidationEngine, ValidationResult, ValidationMessage, ValidationSeverity

        # When the definition file is missing we have no schema to validate against.
        # Running type/range/multiplicity rules would produce hundreds of false
        # "Container definition not found" errors – one per config container.
        # Instead, emit a single warning and skip deep structural validation.
        if self.def_missing:
            result = ValidationResult()
            result.add_message(ValidationMessage(
                severity=ValidationSeverity.WARNING,
                message=(
                    f"Module definition file not found for '{self.module_def.short_name}'. "
                    f"Type, range and multiplicity validation skipped. "
                    f"Please add the corresponding .xdm / .arxml definition file to the project."
                ),
                rule_name="ValidationEngine"
            ))
            return result

        engine = ValidationEngine(self.module_def, self.configuration, project_context=self.project_context)
        engine.register_default_rules()

        failed_rules = []
        # Load custom rules
        for rule_file in self.custom_rule_files:
            try:
                engine.load_custom_rules(rule_file)
            except Exception as e:
                import logging
                logging.getLogger(__name__).warning(
                    f"Failed to load custom rules from {rule_file}: {e}"
                )
                failed_rules.append((rule_file, e))

        result = engine.validate()
        for rule_file, e in failed_rules:
            result.add_message(ValidationMessage(
                severity=ValidationSeverity.WARNING,
                message=f"Custom rule file '{rule_file}' failed to load: {e}. "
                        f"Constraints defined in this file were NOT checked.",
                rule_name="CustomRuleLoader"
            ))
        return result

    def _rebuild_instance_registry(self):
        """Rebuild the instance registry after structural changes (rename/move)."""
        self.configuration._instance_registry.clear()
        for container in self.configuration.containers:
            self.configuration._register_instance(container)

    def save_configuration(self, file_path: Path):
        """Save configuration to ARXML file
        
        Args:
            file_path: Output file path
        """
        from .serializer.ecuc_serializer import EcucValueSerializer

        # Values created anywhere in the tool get their absolute DEFINITION-REF and DEST here
        repaired = self.repair_definition_refs()
        if repaired:
            logger.debug("%s: %d definition reference(s) completed before saving",
                         self.module_def.short_name if self.module_def else "?", repaired)

        serializer = EcucValueSerializer()
        serializer.serialize_to_file(self.configuration, file_path)
        
        # Mark as saved to reset is_modified flag
        self.configuration.mark_saved()
        
    def load_configuration(self, file_path: Path, skip_cleanup: bool = False):
        """Load configuration from ARXML file
        
        Args:
            file_path: Input file path
            skip_cleanup: If True, skip cleaning up parameters that don't match the definition
                          (useful when the definition file is missing or a stub)
        """
        from .parser.arxml_parser import ArxmlParser
        from .parser.xdm_config_parser import XdmConfigParser
        import lxml.etree as etree
        
        parser = ArxmlParser()
        new_config = None
        
        try:
            _xml_parser = etree.XMLParser(resolve_entities=False, no_network=True)
            tree = etree.parse(str(file_path), _xml_parser)
            root = tree.getroot()

            # Parse ALL module configurations in the file (EB value files may
            # bundle several modules) and select the one for this manager.
            all_configs = parser.parse_all_module_configurations(root)

            if all_configs:
                module_name = self.module_def.short_name if self.module_def else None
                module_ar_path = (
                    getattr(self.module_def, "ar_path", None)
                    or getattr(self.module_def, "definition_ref", None)
                    or ""
                ).rstrip("/")
                std_ref = f"/AUTOSAR/EcucDefs/{module_name}" if module_name else ""
                is_specific_def = bool(
                    not self.def_missing
                    and module_name
                    and module_ar_path
                    and module_ar_path != std_ref
                    and not module_ar_path.startswith("/__STUB__/")
                )

                matching_configs = []
                if is_specific_def:
                    matching_configs = [
                        cfg for cfg in all_configs
                        if (cfg.definition_ref or "").rstrip("/") == module_ar_path
                    ]

                mismatched_vendor_defs = set()
                if not matching_configs and module_name:
                    for cfg in all_configs:
                        cfg_def = (cfg.definition_ref or "").rstrip("/")
                        # Match by config short-name or by the module segment
                        # of its DEFINITION-REF (/Pkg/Module)
                        def_module = cfg_def.rsplit('/', 1)[-1]
                        if not (cfg.short_name == module_name or def_module == module_name):
                            continue
                        if is_specific_def and cfg_def and cfg_def != std_ref:
                            mismatched_vendor_defs.add(cfg_def)
                            continue
                        matching_configs.append(cfg)

                if matching_configs:
                    # Task 2 改法：多块自动合并
                    new_config = merge_module_configurations(matching_configs)
                    skipped = [c.short_name for c in all_configs if c not in matching_configs]
                elif mismatched_vendor_defs:
                    raise ValueError(
                        f"{file_path.name}: no configuration matching variant definition "
                        f"'{module_ar_path}' (found incompatible vendor definition(s): "
                        f"{', '.join(sorted(mismatched_vendor_defs))})"
                    )
                else:
                    new_config = all_configs[0]
                    skipped = [c.short_name for c in all_configs if c is not new_config]
                    if module_name and len(all_configs) > 1:
                        logger.warning(
                            "%s: no configuration matching module '%s'; using first ('%s')",
                            file_path.name, module_name, new_config.short_name)
                if skipped:
                    logger.warning(
                        "%s contains %d additional module configuration(s) not loaded here: %s",
                        file_path.name, len(skipped), ", ".join(skipped))
            else:
                # Fallback to XDM config parser if no standard ARXML element found
                xdm_parser = XdmConfigParser()
                new_config = xdm_parser.parse_file(file_path)
                if not new_config:
                    raise ValueError("No standard configuration or valid XDM configuration found in file")

            if new_config:
                self.configuration = new_config
                # Reset counters
                self._instance_counters.clear()
                # Rebuild counters based on loaded configuration
                for container in self.configuration.containers:
                    self._update_counters_recursive(container)

                # Normalize definition_refs: EB Tresos exports sometimes use
                # instance short names in DEFINITION-REF instead of definition
                # container names.  Fix them before cleanup runs.
                if self.module_def and not skip_cleanup:
                    remapped = self._normalize_definition_refs()
                    if remapped:
                        logger.info("%s: corrected %d DEFINITION-REF(s) naming an instance "
                                    "instead of its definition in %s; saved on the next save",
                                    self.module_def.short_name, remapped, file_path.name)
                    # Relative / wrongly prefixed DEFINITION-REFs and generic DESTs written by
                    # earlier versions: corrected in memory, written on the next save
                    repaired = self.repair_definition_refs()
                    if repaired:
                        logger.info("%s: corrected %d definition reference(s) of %s "
                                    "(relative path, module path or DEST); saved on the next save",
                                    self.module_def.short_name, repaired, file_path.name)

                # Clean up invalid parameters (parameters in wrong container level)
                # Skip if requested (e.g. for stub modules where definition is empty)
                if self.module_def and not skip_cleanup:
                    cleanup_count = self._cleanup_invalid_parameters()
                    if cleanup_count > 0:
                        logger.warning(
                            "Preserved %d unrecognised parameter(s) in unknown_parameters (not deleted)",
                            cleanup_count)
                    qualified = self._qualify_bare_references()
                    if qualified:
                        logger.info("%s: %d reference(s) naming the target by its short name "
                                    "given the target's path in %s; saved on the next save",
                                    self.module_def.short_name, qualified, file_path.name)

                # Mark as saved (just loaded, no modifications)
                self.configuration.mark_saved()
                self.loaded_config_path = Path(file_path)
                    
        except Exception as e:
            raise ValueError(f"Failed to load configuration: {e}")

    def _qualify_bare_references(self) -> int:
        """Give a reference naming its target by short name only (the vendor RegionSelect
        text 'EX_CODE' taken as MemoryBlockRef) the target's path, when exactly one
        instance of the reference's destination in this module has that name. Returns the
        number of qualified references."""
        module_name = self.module_def.short_name

        def qualify(ref_value, ref_def) -> int:
            name = ref_value.value_ref
            if not name or name.startswith('/') or ref_def is None or not getattr(ref_def, 'targets_container', True):
                return 0
            destinations = [d for d in [ref_def.destination_ref, *(ref_def.choice_destination_refs or [])]
                            if d and module_name in d.split('/')]
            targets = [c for d in destinations for c in self.configuration.get_all_instances_of_def(d)
                       if c.short_name == name]
            if len(targets) != 1:
                return 0
            ref_value.value_ref = targets[0].get_path()
            return 1

        def walk(container) -> int:
            container_def = self.get_container_def(container.definition_ref)
            refs = container_def.references if container_def is not None else {}
            n = sum(qualify(value, refs.get(name)) for name, value in container.reference_values.items())
            n += sum(qualify(value, refs.get(name))
                     for name, values in container.multi_reference_values.items() for value in values)
            return n + sum(walk(sub) for sub in container.sub_containers)

        return sum(walk(container) for container in self.configuration.containers)

    def repair_definition_refs(self) -> int:
        """Give every value the DEFINITION-REF and DEST a value file needs: the absolute path
        under the module's path in its definition file (module_def.ar_path) and the specific
        type of the definition element, the value typed as that DEST reads it. References
        that are already right (EB values) are left as they are. Returns the number of
        corrected items."""
        from .parser.arxml_parser import ArxmlParser
        from .serializer.ecuc_serializer import _param_value_tag

        md = self.module_def
        cfg = self.configuration
        if md is None or cfg is None:
            return 0
        count = 0

        base = defrefs.module_path(md)
        if not cfg.definition_ref or defrefs.needs_repair(md, cfg.definition_ref):
            cfg.definition_ref = base
            count += 1

        def fix_path(value) -> int:
            if defrefs.needs_repair(md, value.definition_ref):
                value.definition_ref = defrefs.absolute_ref(md, value.definition_ref)
                return 1
            return 0

        def retyped(value):
            """The value as reading it back under its new DEST gives it: read under the
            generic DEST, an enumeration literal 64 was a number and a boolean 1 an int."""
            if value.value is None:
                return None
            text = (('true' if value.value else 'false') if isinstance(value.value, bool)
                    else str(value.value))
            numerical = _param_value_tag(value) == 'ECUC-NUMERICAL-PARAM-VALUE'
            return ArxmlParser.typed_value(text, value.dest_type, numerical)

        def fix_param(value, param_def) -> int:
            n = fix_path(value)
            dest = defrefs.parameter_dest(param_def) if param_def is not None else None
            if dest and getattr(value, 'dest_type', None) in (None, defrefs.GENERIC_PARAM_DEST):
                value.dest_type = dest
                value.value = retyped(value)
                n += 1
            return n

        def fix_ref(value, ref_def) -> int:
            n = fix_path(value)
            if ref_def is not None and getattr(value, 'dest_type', None) is None:
                dest = defrefs.reference_dest(ref_def)
                if dest != defrefs.REFERENCE_DEST:
                    value.dest_type = dest
                    if dest == defrefs.INSTANCE_REFERENCE_DEST:
                        value.is_instance_reference = True
                    n += 1
            return n

        def walk(container) -> int:
            n = fix_path(container)
            cdef = self.get_container_def(container.definition_ref)
            if cdef is not None and getattr(container, 'def_dest_type', None) is None \
                    and getattr(cdef, 'is_choice', False):
                container.def_dest_type = defrefs.CHOICE_CONTAINER_DEST
                n += 1
            params = cdef.parameters if cdef is not None else {}
            refs = cdef.references if cdef is not None else {}
            for name, value in container.parameter_values.items():
                n += fix_param(value, params.get(name))
            for name, values in (getattr(container, 'multi_parameter_values', None) or {}).items():
                for value in values:
                    n += fix_param(value, params.get(name))
            for name, value in container.reference_values.items():
                n += fix_ref(value, refs.get(name))
            for name, values in (getattr(container, 'multi_reference_values', None) or {}).items():
                for value in values:
                    n += fix_ref(value, refs.get(name))
            for sub in container.sub_containers:
                n += walk(sub)
            return n

        for container in cfg.containers:
            count += walk(container)
        return count

    def _cleanup_invalid_parameters(self) -> int:
        """Identify parameters that don't belong to their container definition.

        Parameters are NOT deleted — they are moved to container.unknown_parameters
        so callers can present a warning in the UI without causing data loss.
        This handles cases where configuration files have parameters stored at the
        wrong container level (e.g., from import or older versions).

        Returns:
            Number of unrecognised parameters preserved in unknown_parameters
        """
        total_preserved = 0

        def cleanup_container(container: EcucContainerValue) -> int:
            preserved = 0
            container_def = self.get_container_def(container.definition_ref)

            if container_def:
                # Find parameters that don't exist in the container definition.
                # We warn but DO NOT delete: the DEF may be incomplete (stub, partial
                # import, wrong path) and silently dropping values would cause
                # irreversible data loss.  Callers can inspect container.unknown_parameters
                # to decide whether to present a warning in the UI.
                # Values stay in parameter_values (the generator and the
                # serializer read from there — removing them would drop real
                # data whenever the DEF is incomplete, e.g. vendor Os defs).
                # unknown_parameters is an index of flagged names for UI
                # warnings and export tooling.
                for param_name, param_val in container.parameter_values.items():
                    if param_name not in container_def.parameters:
                        # Check if this parameter matches a reference definition (vendor pattern
                        # where a reference is serialized as a textual parameter, e.g. RegionSelect
                        # storing MemoryBlockRef target).
                        ref_def_name = container_def.vendor_reference(param_name)
                        if ref_def_name:
                            logger.debug(
                                "'%s' in '%s' matches vendor reference '%s' in DEF '%s'",
                                param_name, container.short_name, ref_def_name, container_def.short_name
                            )
                            if ref_def_name not in container.reference_values:
                                ref_target = getattr(param_val, 'value', str(param_val))
                                ref_def = container_def.references.get(ref_def_name)
                                ref_definition_ref = (
                                    ref_def.definition_ref if ref_def and ref_def.definition_ref
                                    else f"{container.definition_ref}/{ref_def_name}"
                                )
                                ref_kwargs = {}
                                if ref_def is not None and not getattr(ref_def, 'targets_container', True):
                                    ref_kwargs['dest_type'] = defrefs.reference_dest(ref_def)
                                    ref_kwargs['is_instance_reference'] = (getattr(ref_def, 'reference_kind', 'CONTAINER') == 'INSTANCE')
                                container.set_reference_value(ref_def_name, ref_target, ref_definition_ref, **ref_kwargs)
                        else:
                            container.unknown_parameters[param_name] = param_val
                            preserved += 1
                            logger.warning(
                                "'%s' in '%s' is not in DEF '%s' — flagged in unknown_parameters (kept)",
                                param_name, container.short_name, container_def.short_name)

                # Same preservation guarantee for multi-valued parameters.
                for param_name, param_list in container.multi_parameter_values.items():
                    if param_name not in container_def.parameters:
                        if param_name in container_def.references:
                            logger.debug(
                                "multi-param '%s' in '%s' matches multi-reference in DEF '%s'",
                                param_name, container.short_name, container_def.short_name
                            )
                        else:
                            container.unknown_parameters[param_name] = param_list
                            preserved += 1
                            logger.warning(
                                "multi-param '%s' in '%s' is not in DEF '%s' — flagged in unknown_parameters (kept)",
                                param_name, container.short_name, container_def.short_name)
            else:
                for param_name, param_val in container.parameter_values.items():
                    container.unknown_parameters[param_name] = param_val
                    preserved += 1
                    logger.warning(
                        "'%s' in unknown container '%s' is not in active DEF — flagged in unknown_parameters (kept)",
                        param_name, container.short_name)
                for param_name, param_list in container.multi_parameter_values.items():
                    container.unknown_parameters[param_name] = param_list
                    preserved += 1
                    logger.warning(
                        "multi-param '%s' in unknown container '%s' is not in active DEF — flagged in unknown_parameters (kept)",
                        param_name, container.short_name)

            # Recursively process sub-containers
            for sub in container.sub_containers:
                preserved += cleanup_container(sub)

            return preserved

        for container in self.configuration.containers:
            total_preserved += cleanup_container(container)

        return total_preserved

    def _normalize_definition_refs(self):
        """Normalize definition_refs that use instance names instead of definition names.

        EB Tresos exports sometimes produce DEFINITION-REF values like
        ``/THA6_ASR21/Os/OsCounter_Software`` where ``OsCounter_Software`` is
        the *instance* short-name rather than the *definition* container name
        (``OsCounter``).  This method remaps them to the correct definition
        path after the config is loaded.

        Strategy (applied at each hierarchy level, candidates constrained to
        the parent container definition's sub-containers):
        1. If the definition_ref names its definition (not merely resolving
           through the ``_N`` instance-suffix fallback, not under a parent
           that was remapped) → keep it.
        2. **Exact match**: the ref's leaf segment or the instance short-name
           equals a candidate definition name (including one level through
           choice containers).
        3. **Heuristic fallback** (logged as a warning): score candidates by
           parameter/sub-container overlap and name-prefix match.
        4. **List instance**: an instance the scoring cannot place (only
           references, or no values at all), see ``_list_instance_def``.

        Returns the number of corrected references (containers and their values).
        """
        # Extract the definition_ref prefix (everything up to and including the
        # module name).  E.g. for ``/THA6_ASR21/Os/Foo`` the prefix is
        # ``/THA6_ASR21/Os``.
        module_name = self.module_def.short_name

        def _extract_prefix(def_ref: str) -> str:
            """Return the prefix portion of a definition_ref up to and including the module name."""
            parts = def_ref.split('/')
            try:
                idx = parts.index(module_name)
                return '/'.join(parts[:idx + 1])
            except ValueError:
                # Fallback: use first 3 segments
                if len(parts) >= 3:
                    return '/'.join(parts[:3])
                return '/'.join(parts)

        def _exact_match_def(container, candidate_defs: dict):
            """Structural (non-heuristic) match at this level.

            Returns (matched_def, choice_segment): choice_segment is the name
            of the intermediate choice container when the match was found one
            level below a choice definition, else None.
            """
            if not candidate_defs:
                return None, None

            leaf = container.definition_ref.rstrip('/').rsplit('/', 1)[-1]

            def _name_candidates():
                """Full names first, then progressively stripped '_suffix'
                forms (instance names like 'OsCounter_Software' map
                deterministically to the def name 'OsCounter')."""
                seen = set()
                for name in (leaf, container.short_name):
                    parts = name.split('_')
                    for i in range(len(parts), 0, -1):
                        candidate = '_'.join(parts[:i])
                        if candidate and candidate not in seen:
                            seen.add(candidate)
                            yield candidate

            names = list(_name_candidates())
            for name in names:
                if name in candidate_defs:
                    return candidate_defs[name], None

            # Choice-container transparency: EB refs sometimes omit or rename
            # the choice level; look one level deeper.
            for choice_name, cdef in candidate_defs.items():
                if getattr(cdef, 'is_choice', False):
                    for name in names:
                        if name in cdef.sub_containers:
                            return cdef.sub_containers[name], choice_name
            return None, None

        def _best_match_def(container, candidate_defs: dict) -> Optional[EcucContainerDef]:
            """Find the best matching definition for *container* among *candidate_defs*.

            Returns the matching EcucContainerDef, or None.
            """
            if not candidate_defs:
                return None

            param_names = set(container.parameter_values.keys())
            sub_names = {s.short_name for s in container.sub_containers}
            instance_name = container.short_name

            best_def = None
            best_score = -1

            for def_name, cdef in candidate_defs.items():
                score = 0
                # Parameter overlap score
                if param_names:
                    overlap = param_names & set(cdef.parameters.keys())
                    score += len(overlap) * 2  # weight parameter matches
                # Sub-container overlap score
                if sub_names:
                    sub_overlap = sub_names & set(cdef.sub_containers.keys())
                    score += len(sub_overlap)
                # Prefix bonus: definition name is a prefix of instance name
                if instance_name.startswith(def_name):
                    score += len(def_name)

                if score > best_score:
                    best_score = score
                    best_def = cdef

            # Require at least some evidence of a match
            if best_score > 0:
                return best_def
            return None

        def _leaf(ref: str) -> str:
            return ref.rstrip('/').rsplit('/', 1)[-1]

        def _list_instance_def(container, candidate_defs: dict) -> Optional[EcucContainerDef]:
            """Definition of an instance of a list (EB ``d:lst``) written with its
            own name as the last DEFINITION-REF segment, as earlier versions did
            (``/THA6_ASR21/Os/CODE_QM_CORE0`` for an ``OsMemoryMap`` holding only a
            reference, ``/THA6_ASR21/Os/OSTRUSTAPP01MODE`` for an empty ``OsAppMode``).

            Candidates are the multi-instance definitions defining everything the
            instance holds; of those, the one defining the least. None unless that
            leaves a single definition.
            """
            if _leaf(container.definition_ref) != container.short_name:
                return None
            held = (set(container.parameter_values) | set(container.multi_parameter_values)
                    | set(container.reference_values) | set(container.multi_reference_values)
                    | {_leaf(s.definition_ref) for s in container.sub_containers})

            def defined(cdef):
                return set(cdef.parameters) | set(cdef.references) | set(cdef.sub_containers)

            fits = [cdef for cdef in candidate_defs.values()
                    if (cdef.upper_multiplicity != 1 or cdef.upper_multiplicity_expr)
                    and held <= defined(cdef)]
            if not fits:
                return None
            least = min(len(defined(cdef)) for cdef in fits)
            smallest = [cdef for cdef in fits if len(defined(cdef)) == least]
            return smallest[0] if len(smallest) == 1 else None

        def _rebase_values(container, container_ref: str) -> int:
            """Value references follow their container's definition: one under another
            container (an instance name, a remapped container) is rewritten. Returns the
            number of rewritten values."""
            values = list(container.parameter_values.items()) + list(container.reference_values.items())
            for name, multi in (list(container.multi_parameter_values.items())
                                + list(container.multi_reference_values.items())):
                values += [(name, value) for value in multi]
            count = 0
            for name, value in values:
                parent = (value.definition_ref or '').rpartition('/')[0]
                if not defrefs.same_definition(parent, container_ref, module_name):
                    value.definition_ref = f"{container_ref}/{name}"
                    count += 1
            return count

        remapped = 0

        def _normalize_container(container, parent_def: Optional[EcucContainerDef],
                                parent_normalized_ref: Optional[str] = None):
            """Normalize a single container and its sub-containers recursively.

            Args:
                container: The container value to normalize.
                parent_def: The EcucContainerDef of the parent (or None for top-level).
                parent_normalized_ref: The already-corrected definition_ref of the
                    PARENT container (or None for top-level).  Used to build
                    sub-container refs when the parent name was also remapped.
            """
            nonlocal remapped
            # Determine the pool of candidate definitions at this level
            if parent_def is not None:
                candidate_defs = parent_def.sub_containers
            else:
                candidate_defs = self.module_def.containers

            # Keep a definition_ref that names its definition. One resolving only
            # through the '_N' fallback (OsAlarm_0 for OsAlarm), or still carrying
            # the stale name of a remapped parent, is rewritten below.
            resolved_def = self.get_container_def(container.definition_ref)
            parent_ref, _, leaf = container.definition_ref.rstrip('/').rpartition('/')
            if resolved_def is not None and leaf == resolved_def.short_name and (
                    parent_normalized_ref is None
                    or defrefs.same_definition(parent_ref, parent_normalized_ref, module_name)):
                # Already valid – its values may still name an instance (written before
                # the container itself was corrected); recurse using this container's ref
                remapped += _rebase_values(container, container.definition_ref)
                for sub in container.sub_containers:
                    _normalize_container(sub, resolved_def, container.definition_ref)
                return

            # Try to find the correct definition: exact structural match
            # first, heuristic scoring and list instances only as a last resort.
            matched_def, choice_segment = _exact_match_def(container, candidate_defs)
            how = 'Exact'
            if matched_def is None:
                matched_def = _best_match_def(container, candidate_defs)
                how = 'Heuristic'
            if matched_def is None:
                matched_def = _list_instance_def(container, candidate_defs)
                how = 'List-instance'

            if matched_def is not None:
                # Build the correct definition_ref.
                # If the parent was also remapped we must use the already-corrected
                # parent ref as the base, not the stale parent name that is still
                # baked into container.definition_ref.
                if parent_normalized_ref is not None:
                    # Sub-container: base off the normalized parent ref
                    base_ref = parent_normalized_ref
                elif parent_def is not None:
                    # Sub-container: parent was valid, just replace last segment
                    base_ref = container.definition_ref.rsplit('/', 1)[0]
                elif container.definition_ref.startswith('/'):
                    # Top-level container
                    base_ref = _extract_prefix(container.definition_ref)
                else:
                    base_ref = defrefs.module_path(self.module_def)
                if choice_segment:
                    new_ref = f"{base_ref}/{choice_segment}/{matched_def.short_name}"
                else:
                    new_ref = f"{base_ref}/{matched_def.short_name}"

                log = logger.warning if how == 'Heuristic' else logger.debug
                log("%s DEFINITION-REF remap for container '%s': %s -> %s",
                    how, container.short_name, container.definition_ref, new_ref)
                container.definition_ref = new_ref
                remapped += 1 + _rebase_values(container, new_ref)

                # Recurse with matched definition context, passing the new ref
                for sub in container.sub_containers:
                    _normalize_container(sub, matched_def, new_ref)
            else:
                # Could not match – recurse anyway (sub-containers might still match)
                for sub in container.sub_containers:
                    _normalize_container(sub, None, None)

        for container in self.configuration.containers:
            _normalize_container(container, None)
        return remapped

    def _update_counters_recursive(self, container: EcucContainerValue):
        """Update instance counters based on existing container"""
        # Parse index from name (e.g. Unit_0 -> 0)
        try:
            base_name = container.short_name.rsplit('_', 1)[0]
            index = int(container.short_name.rsplit('_', 1)[1])
            
            current_max = self._instance_counters.get(base_name, 0)
            if index >= current_max:
                self._instance_counters[base_name] = index + 1
        except (ValueError, IndexError):
            pass
            
        for sub in container.sub_containers:
            self._update_counters_recursive(sub)
    
    def _validate_container_multiplicity(self, container_def: EcucContainerDef, parent: Optional[EcucContainerValue]) -> List[str]:
        """Validate container multiplicity constraints"""
        errors = []
        
        if parent:
            count = self._count_instances_in_parent(container_def, parent)
        else:
            mod_name = self.module_def.short_name if self.module_def else None
            count = sum(
                1 for c in self.configuration.containers
                if defrefs.same_definition(c.definition_ref, container_def.definition_ref, mod_name)
            )
        
        if count < container_def.lower_multiplicity:
            errors.append(
                f"{container_def.short_name}: Requires at least {container_def.lower_multiplicity} "
                f"instances, but only {count} exist"
            )
        
        if container_def.upper_multiplicity != -1 and count > container_def.upper_multiplicity:
            errors.append(
                f"{container_def.short_name}: Allows at most {container_def.upper_multiplicity} "
                f"instances, but {count} exist"
            )
        
        return errors
    
    def _validate_container_instance(self, container: EcucContainerValue, _evaluator=None) -> List[str]:
        """Validate a single container instance"""
        errors = []
        
        # Get definition
        container_def = self.get_container_def(container.definition_ref)
        if not container_def:
            errors.append(f"{container.short_name}: Definition not found")
            return errors

        if _evaluator is None:
            from ..generator.eb.enable_conditions import EnableConditionEvaluator
            _evaluator = EnableConditionEvaluator(self.module_def, self.configuration, self.project_context)

        # Validate required parameters
        for param_name, param_def in container_def.parameters.items():
            if param_def.is_required:
                if param_name not in container.parameter_values:
                    if param_def.enable_expr and not _evaluator.is_param_enabled(container, param_def):
                        continue
                    if param_def.has_enable_or_default:
                        errors.append(
                            f"{container.short_name}.{param_name}: Required parameter missing "
                            f"(definition carries an ENABLE condition/default; may be "
                            f"conditionally optional)"
                        )
                    else:
                        errors.append(f"{container.short_name}.{param_name}: Required parameter missing")
        
        # Recursively validate sub-containers
        for sub_container in container.sub_containers:
            errors.extend(self._validate_container_instance(sub_container, _evaluator=_evaluator))
        
        return errors
    
    def _find_references_to(
        self,
        target_container: EcucContainerValue,
        *,
        ignore_ref_values: Optional[set] = None,
    ) -> List[Tuple[EcucContainerValue, str]]:
        """Find all references pointing to a specific container
        
        This implements the TODO check: finds which containers reference the target,
        preventing deletion if any references exist.
        
        Args:
            target_container: Container to search references for
            ignore_ref_values: Optional set of ``id(EcucReferenceValue)`` entries
                to exclude (used only for pre-existing dangling refs during undo).
            
        Returns:
            List of tuples (source_container, reference_name) that reference the target
        """
        # If we have a project context, use it for cross-module search
        if self.project_context:
            return self.project_context.find_global_references_to(
                target_container, ignore_ref_values=ignore_ref_values
            )
            
        from .rules.reference_rules import ReferenceIntegrityRule
        return ReferenceIntegrityRule.find_references_to(
            target_container, self.configuration, ignore_ref_values=ignore_ref_values
        )
    
    # ========== Recommended Values Support ==========
    
    def load_recommended_values(self, rec_file_path: Path) -> Optional['EcucModuleConfiguration']:
        """Load recommended values from a _rec.arxml file
        
        Args:
            rec_file_path: Path to the _rec.arxml file
            
        Returns:
            EcucModuleConfiguration with recommended values, or None if failed
        """
        from .parser.arxml_parser import ArxmlParser
        import lxml.etree as etree
        
        try:
            _xml_parser = etree.XMLParser(resolve_entities=False, no_network=True)
            tree = etree.parse(str(rec_file_path), _xml_parser)
            root = tree.getroot()
            
            # Find all ECUC-MODULE-CONFIGURATION-VALUES (file may contain both _Pre and _Rec blocks)
            config_elems = root.findall('.//{http://autosar.org/schema/r4.0}ECUC-MODULE-CONFIGURATION-VALUES')
            if not config_elems:
                config_elems = root.findall('.//ECUC-MODULE-CONFIGURATION-VALUES')
            
            if not config_elems:
                return None
            
            def _elem_ar_path(elem, short_name: str) -> str:
                segs = [short_name]
                parent = elem.getparent()
                while parent is not None:
                    if isinstance(parent.tag, str) and etree.QName(parent).localname == "AR-PACKAGE":
                        sn = next(
                            ((c.text or "").strip() for c in parent
                             if isinstance(c.tag, str) and etree.QName(c).localname == "SHORT-NAME"),
                            "",
                        )
                        if sn:
                            segs.append(sn)
                    parent = parent.getparent()
                return "/" + "/".join(reversed(segs))

            parser = ArxmlParser()
            parsed_pairs = []
            for elem in config_elems:
                cfg = parser.parse_ecuc_configuration_values(elem)
                if cfg is not None:
                    parsed_pairs.append((cfg, _elem_ar_path(elem, cfg.short_name)))
            if not parsed_pairs:
                return None

            # Filter configs that match current module if module_def is present
            matching_pairs = []
            module_name = self.module_def.short_name if self.module_def else None
            for cfg, ar_p in parsed_pairs:
                if module_name:
                    def_module = cfg.definition_ref.rstrip('/').rsplit('/', 1)[-1] if cfg.definition_ref else None
                    if (cfg.short_name == module_name or
                        def_module == module_name or
                        cfg.short_name.startswith(f"{module_name}_")):
                        matching_pairs.append((cfg, ar_p))
                else:
                    matching_pairs.append((cfg, ar_p))

            if not matching_pairs:
                # Names did not match: accept only blocks whose containers this module defines,
                # never another module's values.
                known = set(self.module_def.containers) if self.module_def else set()
                matching_pairs = [
                    (c, ar_p) for c, ar_p in parsed_pairs
                    if not self.module_def or any(t.short_name in known for t in c.containers)
                ]

            # Exclude Pre blocks: Load Recommended Values must only apply REC, never mix Pre (W5).
            pre_paths: set = set()
            pre_names: set = set()
            if self.project_context is not None and module_name:
                pkg = (getattr(self.project_context, "packages", None) or {}).get(module_name)
                if pkg is not None and getattr(pkg, "manifest", None) is not None:
                    pre_paths = {p.rstrip("/") for p in (pkg.manifest.pre or ()) if p}
                    pre_names = {p.rsplit("/", 1)[-1] for p in pre_paths}

            def _is_pre_block(cfg: 'EcucModuleConfiguration', ar_path: str) -> bool:
                return (
                    cfg.short_name.endswith("_Pre")
                    or cfg.short_name in pre_names
                    or ar_path.rstrip("/") in pre_paths
                    or (getattr(cfg, "ar_path", None) or "").rstrip("/") in pre_paths
                )

            matching_configs = [c for c, ar_p in matching_pairs if not _is_pre_block(c, ar_p)]
            if not matching_configs:
                return None

            def merge_containers(target: EcucContainerValue, src: EcucContainerValue):
                for p_name, p_val in src.parameter_values.items():
                    if p_name not in target.parameter_values:
                        target.parameter_values[p_name] = p_val
                for s_sub in src.sub_containers:
                    t_sub = next((s for s in target.sub_containers if s.short_name == s_sub.short_name), None)
                    if t_sub:
                        merge_containers(t_sub, s_sub)
                    else:
                        target.sub_containers.append(s_sub)

            merged = matching_configs[0]
            for cfg in matching_configs[1:]:
                for c in cfg.containers:
                    t_c = next((tc for tc in merged.containers if tc.short_name == c.short_name), None)
                    if t_c:
                        merge_containers(t_c, c)
                    else:
                        merged.containers.append(c)
            
            return merged
            
        except Exception as e:
            print(f"Warning: Failed to load recommended values from {rec_file_path}: {e}")
            return None
    
    def get_recommended_value_comparison(self, rec_config: 'EcucModuleConfiguration') -> List[Dict]:
        """Compare recommended values with current configuration
        
        Args:
            rec_config: Recommended configuration loaded from _rec.arxml
            
        Returns:
            List of dicts with 'param_path', 'current_value', 'recommended_value', 'differs'
        """
        comparisons = []
        
        def compare_container(current: Optional[EcucContainerValue], recommended: EcucContainerValue, path_prefix: str):
            for param_name, rec_param_obj in recommended.parameter_values.items():
                current_param_obj = current.parameter_values.get(param_name) if current else None
                
                # Extract actual values
                current_value = current_param_obj.value if current_param_obj else None
                rec_value = rec_param_obj.value
                
                param_path = f"{path_prefix}/{param_name}"
                
                comparisons.append({
                    'param_path': param_path,
                    'param_name': param_name,
                    'current_value': current_value,
                    'recommended_value': rec_value,
                    'differs': current_value != rec_value
                })
            
            # Recurse into sub-containers
            for rec_sub in recommended.sub_containers:
                current_sub = None
                if current:
                    current_sub = next(
                        (c for c in current.sub_containers if c.short_name == rec_sub.short_name),
                        None
                    )
                compare_container(current_sub, rec_sub, f"{path_prefix}/{rec_sub.short_name}")
        
        # Compare top-level containers
        for rec_container in rec_config.containers:
            current_container = next(
                (c for c in self.configuration.containers if c.short_name == rec_container.short_name),
                None
            )
            compare_container(current_container, rec_container, rec_container.short_name)
        
        return comparisons
    
    def apply_recommended_values(self, rec_config: 'EcucModuleConfiguration', only_empty: bool = False) -> int:
        """Apply recommended values to current configuration
        
        Args:
            rec_config: Recommended configuration loaded from _rec.arxml
            only_empty: If True, only apply to parameters with no current value
            
        Returns:
            Number of parameters updated. A locked Pre value is skipped, not written: the
            merge owns it, and reporting it as "applied" would be wrong.
        """
        updated_count = 0
        # A locked Pre value is not applied by this path: the merge forces it back anyway,
        # and the count must not claim it was written (see the except below).

        def apply_to_container(current: EcucContainerValue, recommended: EcucContainerValue, is_new_container: bool = False):
            nonlocal updated_count

            for param_name, rec_param_obj in recommended.parameter_values.items():
                current_param_obj = current.parameter_values.get(param_name)
                
                current_value = current_param_obj.value if current_param_obj else None
                rec_value = rec_param_obj.value
                
                # Apply if: container was just auto-created, OR not only_empty, OR current value is None/empty
                should_apply = is_new_container or not only_empty or current_value is None or current_value == ""
                
                if should_apply and rec_value is not None:
                    try:
                        self.set_parameter_value(current, param_name, rec_value)
                    except PreLockedError:
                        continue                     # a Pre value: only the merge may set it
                    except Exception:
                        def_ref = rec_param_obj.definition_ref
                        current.set_parameter_value(param_name, rec_value, def_ref)
                    updated_count += 1
            
            # Recurse into sub-containers
            for rec_sub in recommended.sub_containers:
                current_sub = next(
                    (c for c in current.sub_containers if c.short_name == rec_sub.short_name),
                    None
                )
                sub_is_new = False
                if not current_sub and self.module_def:
                    curr_c_def = self.get_container_def(current.definition_ref)
                    sub_c_def = curr_c_def.sub_containers.get(rec_sub.short_name) if curr_c_def else None
                    if sub_c_def:
                        try:
                            current_sub = self.create_container_instance(sub_c_def, parent=current, instance_name=rec_sub.short_name)
                            sub_is_new = True
                        except Exception:
                            current_sub = None
                if current_sub:
                    apply_to_container(current_sub, rec_sub, is_new_container=sub_is_new)
        
        # Apply to top-level containers
        for rec_container in rec_config.containers:
            current_container = next(
                (c for c in self.configuration.containers if c.short_name == rec_container.short_name),
                None
            )
            container_is_new = False
            if not current_container and self.module_def:
                # P1 改法：用 find_container_def 按 DEFINITION-REF 查找，处理作用域 + EB 后缀
                c_def = find_container_def(self.module_def, rec_container)
                if c_def:
                    try:
                        current_container = self.create_container_instance(c_def, instance_name=rec_container.short_name)
                        container_is_new = True
                    except Exception:
                        current_container = None
            if current_container:
                apply_to_container(current_container, rec_container, is_new_container=container_is_new)
        
        return updated_count
