"""
Code Generator
Generates C/C++ code from ECUC configuration using EB Tresos Templates
Routes parameters to different files based on config_class:
- PRE-COMPILE -> Cfg.h (macro definitions)
- LINK-TIME -> Lcfg.c (const struct members)
- POST-BUILD -> PBcfg.c (PB struct members)

Improvements:
- External template files support
- Variant-aware generation
- Logging for debugging
"""
import hashlib
import json
import logging
import re
from typing import Dict, Any, List, Tuple, Optional
from pathlib import Path, PureWindowsPath
from ..core.model.configuration_model import EcucModuleConfiguration, EcucContainerValue
from ..core.model.ecuc_paths import strip_ecuc_prefixes
from ..core.model.definition_model import EcucModuleDef, EcucContainerDef, EcucParameterDef, EcucParameterType, ConfigClass
from .eb_template_engine import EBTemplateEngine, build_shared_eb_symbol_table
from .eb.errors import TemplateExecutionError
from ..core.hardware.tresos_properties_parser import TresosPropertiesParser, properties_file_eligible

# Setup logger
logger = logging.getLogger(__name__)
_UNSET = object()




class CodeGenerator:
    """Main code generator for AUTOSAR BSW modules

    Templates are resolved ONLY from the project overlay, the module package and
    user_template_dir.  There are no built-in default templates: silently
    generating from a template that doesn't match the user's vendor/chip/define
    version is worse than reporting the module as skipped.
    """

    # Non-C outputs that EB's TemplateBasedCodeGenerator also renders under the
    # template's own file name (e.g. Os_Arti.arxml, Os_Trace.orti). A whitelist,
    # so other module-prefixed files in a plugin directory are not picked up.
    NON_C_TEMPLATE_SUFFIXES = ('.arxml', '.orti')
    # Templates generated under their own file name, without the "<Module>_" prefix
    UNPREFIXED_TEMPLATE_SUFFIXES = ('.scat', '.sct', '.ld', '.lsl', '.icf', '.lcf')
    # Extra filename prefixes accepted for modules whose generated files
    # intentionally use a different prefix than the AUTOSAR module short_name
    # (e.g. THA6 MCAL Resource module generates Mcall_Cfg.h).
    # Matched files preserve their own filename as output_name (stripping optional .tpl).
    MODULE_EXTRA_PREFIXES: Dict[str, Tuple[str, ...]] = {
        'resource': ('mcall_',),
        'rte': ('schm_', 'rte.'),
    }
    # Part of the fingerprint: changes when the generator produces different output
    # for the same configuration and templates (2: definition ENABLE conditions,
    # 3: EB value semantics - Double numbers, string variables, XPath 1.0 comparison)
    GENERATOR_VERSION = 3

    def __init__(self, module_def: EcucModuleDef, configuration: EcucModuleConfiguration,
                 project_template_dir: Optional[Path] = None,
                 package_template_dir: Optional[Path] = None,
                 user_template_dir: Optional[Path] = None,
                 variant_overrides: Optional[Dict[str, Any]] = None,
                 variant_name: Optional[str] = None,
                 all_configurations: Optional[Dict[str, Any]] = None,
                 selected_chip: Optional[str] = None,
                 ecu_resources: Optional[Dict[str, Any]] = None,
                 project_root: Optional[Path] = None,
                 package_dir_name: Optional[str] = None,
                 project_variants: Optional[List[str]] = None,
                 chip_definition: Optional[Any] = None,
                 memory_map_config: Optional[Any] = None,
                 appl_source_dir: Optional[Path] = None,
                 create_userblock_backup: bool = True,
                 shared_eb_context: Optional[Tuple[Any, Any]] = None):
        """Initialize generator

        Args:
            module_def: Module definition
            configuration: Configuration instance
            project_template_dir: Optional project-specific template root; the module's
                templates live in its ``<Module>/`` subdirectory (or ``<package_dir_name>/``
                variant overlay subdirectory when set)
            package_template_dir: Optional module package template directory.  This IS
                the module's template dir (no ``<Module>/`` subdirectory inside it);
                searched after the project overlay and before the user directory.
            user_template_dir: Optional user-defined template directory (searched after project)
            variant_overrides: Optional dict of param_path -> value for variant-specific values
            variant_name: Optional name of the active variant
            all_configurations: Optional dict of module_name -> (module_def, configuration)
            selected_chip: Optional name of the selected chip variant (filters .properties files)
            ecu_resources: Optional pre-loaded ECU resources (overrides automatic scan)
            project_root: Optional project directory (where the .dpa lives). When given,
                the .properties scan uses it directly; when None the root is guessed by
                searching upwards from project_template_dir (legacy behaviour).
            package_dir_name: Optional Format 8 package directory name (e.g. ``CanTrcv_Tle9255``)
                for variant-scoped overlay resolution under ``project_template_dir``.
            project_variants: Optional list of project-defined variant names.
        """
        self.module_def = module_def
        self.project_root = Path(project_root) if project_root is not None else None
        self.configuration = configuration
        self.project_template_dir = project_template_dir
        self.package_template_dir = package_template_dir
        self.user_template_dir = user_template_dir
        self.variant_overrides = variant_overrides or {}
        self.variant_name = variant_name
        self.all_configurations = all_configurations or {}
        self.selected_chip = selected_chip
        self.package_dir_name = package_dir_name
        self.project_variants: List[str] = [v for v in (project_variants or []) if v]
        self.chip_definition = chip_definition
        self.memory_map_config = memory_map_config
        self.appl_source_dir = Path(appl_source_dir) if appl_source_dir is not None else None
        self.create_userblock_backup = bool(create_userblock_backup)
        self._shared_eb_context: Optional[Tuple[Any, Any]] = shared_eb_context
        self._local_eb_context: Optional[Tuple[Any, Any]] = None
        self._local_eb_context_key: Any = None
        self._template_module_names_cache: Optional[set] = None
        self.last_merge_results: List[Any] = []
        self._chip_def_cache_key: Any = _UNSET
        self._chip_def_cache_val: Any = None
        self._memmap_cfg_cache_key: Any = _UNSET
        self._memmap_cfg_cache_val: Any = None

        # Outcome of the last generate_all() call:
        # 'generated' | 'cached' | 'skipped' (no templates) | 'failed' | None (not run yet)
        self.last_status: Optional[str] = None
        # Warnings and errors of the last generate_all() call
        self.warnings: List[str] = []
        self.last_errors: List[str] = []
        self.last_error: Optional[str] = None
        self.memmap_batch_generated = False
        # Dependency tracking populated during generate_all() for incremental caching
        self._last_accessed_modules: set = set()
        self._last_included_files: set = set()
        self._used_non_eb_template: bool = False

        # Load ECU resources from .properties files in the project (if not provided)
        if ecu_resources is not None:
            self.ecu_resources = ecu_resources
        else:
            self.ecu_resources = self._load_ecu_resources()
        
        # Initialize EB Engine
        self.template_engine = EBTemplateEngine(strict=False)
        
        logger.info(f"CodeGenerator initialized for module: {configuration.short_name if configuration else 'None'}")
        if variant_name:
            logger.info(f"Active variant: {variant_name}")
        if project_template_dir:
            logger.debug(f"Project template directory: {project_template_dir}")
        else:
            logger.debug("Project template directory not set")
        if package_template_dir:
            logger.info(f"Package template directory: {package_template_dir}")
        if user_template_dir:
            logger.info(f"User template directory: {user_template_dir}")
        if variant_overrides:
            logger.info(f"Variant overrides: {len(variant_overrides)} parameters")

    def _load_ecu_resources(self) -> Dict[str, Any]:
        """Find and load ECU resources from .properties files in the project directory.
        
        If selected_chip is set, only load the matching chip's .properties file.
        """
        ecu_resources = {}
        if not (self.project_template_dir or self.package_template_dir
                or self.user_template_dir):
            # No templates: nothing to render, so nothing to scan for
            return ecu_resources
        project_root = getattr(self, "project_root", None)
        if project_root is not None:
            # The caller knows the project directory: no guessing
            project_root = Path(project_root)
        else:
            project_root = self._guess_project_root()

        logger.info(f"Scanning for ECU resources in project root: {project_root}")

        parser = TresosPropertiesParser()
        props_files = []

        # Search recursively for .properties files in Def and Define
        try:
            search_dirs = [project_root / "Def", project_root / "Define"]

            for def_dir in search_dirs:
                if not def_dir.exists():
                    continue

                logger.info(f"Searching for .properties in: {def_dir}")
                # Recursively find all properties files
                all_props = list(def_dir.rglob("*.properties"))

                # Apply the shared eligibility rule after collecting every source,
                # including template overlays; keep existing traversal/precedence.
                props_files.extend(all_props)

            # Also check the template sources for embedded properties. One precedence
            # with the templates: the project overlay is scanned LAST so that its
            # values override the package's and the user's (later files override
            # earlier ones below). Inactive sibling variant directories under
            # overlay roots are excluded, while the active variant overlay subdir
            # overrides the generic templates/<Module>/ dir.
            def _scan_overlay_properties(
                root: Path, active_mod: str, pkg_dir_name: Optional[str]
            ) -> List[Path]:
                if not active_mod:
                    return sorted(root.glob("**/*.properties"), key=lambda p: p.as_posix())
                mod_lower = active_mod.lower()
                pkg_lower = pkg_dir_name.lower() if pkg_dir_name else ""
                other_mods = {
                    k.lower() for k in (getattr(self, "all_configurations", None) or {})
                }
                regular: List[Path] = []
                deferred_variant: List[Path] = []
                for item in sorted(root.iterdir(), key=lambda p: p.as_posix()):
                    if item.is_file() and item.suffix.lower() == ".properties":
                        regular.append(item)
                        continue
                    if not item.is_dir():
                        continue
                    name_lower = item.name.lower()
                    if pkg_lower and pkg_lower != mod_lower and name_lower == pkg_lower:
                        deferred_variant.extend(
                            sorted(item.glob("**/*.properties"), key=lambda p: p.as_posix())
                        )
                    elif (
                        name_lower.startswith(f"{mod_lower}_")
                        and name_lower != pkg_lower
                        and name_lower not in other_mods
                    ):
                        continue
                    else:
                        regular.extend(
                            sorted(item.glob("**/*.properties"), key=lambda p: p.as_posix())
                        )
                return regular + deferred_variant

            pkg_tpl = getattr(self, "package_template_dir", None)
            if pkg_tpl and Path(pkg_tpl).is_dir():
                props_files.extend(
                    sorted(Path(pkg_tpl).glob("**/*.properties"), key=lambda p: p.as_posix())
                )

            cfg = getattr(self, "configuration", None)
            mdef = getattr(self, "module_def", None)
            mod_name = (
                cfg.short_name if cfg is not None else (mdef.short_name if mdef is not None else "")
            )
            pkg_dir_name = getattr(self, "package_dir_name", None)
            for template_root in (
                getattr(self, "user_template_dir", None),
                self.project_template_dir,
            ):
                if template_root and Path(template_root).is_dir():
                    props_files.extend(
                        _scan_overlay_properties(Path(template_root), mod_name, pkg_dir_name)
                    )
        except Exception as e:
            logger.warning(f"Error scanning for properties files: {e}")

        if not props_files:
            logger.info("No .properties files found for ECU resources.")
            return ecu_resources

        # Each parse_file() call replaces the parser's previous result, so merge
        # the per-file properties here (later files override earlier ones).
        for props_file in props_files:
            try:
                logger.debug(f"Parsing ECU resources from: {props_file}")
                parsed = parser.parse_file(props_file)
                eligible, reason = properties_file_eligible(props_file, self.selected_chip, parsed)
                if not eligible:
                    logger.warning("ECU resources deferred %s: %s", props_file, reason)
                    continue
                ecu_resources.update(parsed.properties)
            except Exception as e:
                logger.warning(f"Failed to parse {props_file}: {e}")

        if ecu_resources:
            logger.info(f"Loaded {len(ecu_resources)} ECU resources from {len(props_files)} files.")

        return ecu_resources

    def _guess_project_root(self) -> Path:
        """Legacy project root detection, used only when no project_root was given.

        Search upwards from project_template_dir (else package_template_dir, else
        user_template_dir) until we find a directory containing 'Def' or
        'Define', or we hit the filesystem root.
        """
        start = self.project_template_dir or self.package_template_dir or self.user_template_dir
        if not start:
            return Path.cwd()
        project_root = None
        current = Path(start).resolve()
        # Max search depth 5 to avoid traversing too far up
        for _ in range(5):
            if (current / "Def").exists() or (current / "Define").exists():
                project_root = current
                break
            if current.parent == current: # Root
                break
            current = current.parent

        if not project_root:
            # Fallback: the parent of a "templates" directory. No string guessing
            # otherwise - a package dir such as an EB plugin's generate_PB has no
            # project root above it that a name heuristic could find honestly.
            start = Path(start)
            if start.name.lower() == "templates":
                project_root = start.parent
            elif "templates" in str(start).lower() and self.project_template_dir:
                curr = start
                while curr.name.lower() != "templates" and curr.parent != curr:
                    curr = curr.parent
                project_root = curr.parent
            else:
                project_root = start.parent

        return project_root

    def _get_template_module_names(self) -> List[str]:
        """Get names of modules that should appear as MODULE-DEF in XDM enumeration
        (i.e., /AUTOSAR/TOP-LEVEL-PACKAGES/*/ELEMENTS/*).

        In EB Tresos, this returns all loaded BSW/MCAL module definitions.
        Infrastructure modules like EcuC (virtual ECU configuration collector)
        are excluded as they are not regular BSW modules.
        """
        # Known AUTOSAR infrastructure / virtual modules that are NOT regular BSW modules
        _INFRASTRUCTURE_MODULES = frozenset({'ecuc', 'ecum', 'bswm', 'det', 'os'})
        return [m_name for m_name in self.all_configurations
                if m_name.lower() not in _INFRASTRUCTURE_MODULES]

    def _load_template(self, template_name: str, module_name: str = None) -> Optional[str]:
        """Load template content, searching across project, user, and default directories.
        
        Args:
            template_name: Name of template (e.g., 'Cfg.h.tpl')
            module_name: Optional module name to narrow search
            
        Returns:
            Template content string or None
        """
        content, _ = self._load_template_with_path(template_name, module_name)
        return content
        
    def generate_all(self, output_dir: Path, force: bool = False,
                     variant: Optional[str] = None, flat: bool = False) -> bool:
        """Generate all code files by discovering templates in search directories"""
        output_dir = Path(output_dir)
        module_name = self.configuration.short_name
        def_name = (self.module_def.short_name if self.module_def is not None else module_name) or module_name
        self.warnings = []
        self.last_errors = []
        self.last_error = None
        self.memmap_batch_generated = False
        self.last_merge_results = []
        self._last_accessed_modules = set()
        self._last_included_files = set()
        self._used_non_eb_template = False

        # Update variant_name if provided - this ensures _prepare_context() gets the correct value
        if variant:
            self.variant_name = variant

        # Locate output directory (created only if there is something to generate)
        if flat:
            out_module_dir = output_dir
            if variant and variant != "Default":
                out_module_dir = out_module_dir / variant
                logger.info(f"Generating for variant: {variant}")
        else:
            out_module_dir = output_dir / def_name
            if variant and variant != "Default":
                out_module_dir = out_module_dir / variant
                logger.info(f"Generating for variant: {variant}")

        logger.info(f"Generating code for {module_name}...")

        # Get all templates to process
        template_types = self._discover_template_types(module_name)
        memmap_pack = self._memmap_pack(module_name)

        if not template_types and memmap_pack is None:
            searched = [str(d) for d in (self.project_template_dir, self.package_template_dir,
                                         self.user_template_dir) if d]
            logger.warning(
                "No templates found for module %s — skipped (searched: %s)",
                module_name, ", ".join(searched) if searched else "no template directories configured")
            self.last_status = 'skipped'
            return False

        self._startup_variables = {}
        if module_name in ("vBRS", "MemMap", "vLinkGen"):
            # A long-lived generator may be reused after saving the platform layout.
            self._memmap_cfg_cache_key = self._chip_def_cache_key = _UNSET
            from ..core.memmap.init_tables import GENERATE_INIT_TABLES_OPTION
            from .startup_inputs import memmap_compiler, validate_layout_chip, vbrs_template_variables
            try:
                layout = self._resolve_memory_map_config(strict=True)
                if module_name == "vLinkGen":
                    if layout is not None and layout.options.get(GENERATE_INIT_TABLES_OPTION, False):
                        from .startup_inputs import _BUILTIN_VLINKGEN_OUTPUTS, _template_minor_version

                        out_names = [t.get("output_name") or f"{module_name}_{t['type']}" for t in template_types]
                        collisions = [n for n in out_names if n.lower() in _BUILTIN_VLINKGEN_OUTPUTS]
                        if collisions:
                            ver = _template_minor_version(
                                [Path(t["original_path"]) for t in template_types if t.get("original_path")]
                            )
                            ver_note = (
                                f"（模板版本 {ver[0]}.{ver[1]} 与内置 2.19 不一致）"
                                if ver and ver != (2, 19)
                                else ""
                            )
                            raise ValueError(
                                "启动契约冲突：memorymap.json 已开启 generate_init_tables，"
                                f"与工程 vLinkGen 模板同时生成 {', '.join(sorted(collisions))}{ver_note}。"
                                "请关闭 generate_init_tables 或移除冲突模板"
                            )
                else:
                    self._startup_variables["Compiler"] = memmap_compiler(layout)
                    if module_name == "vBRS" and any(t.get("startup_inputs") == "vBRS" for t in template_types):
                        self._startup_variables.update(vbrs_template_variables(self))
                    elif module_name == "vBRS" and any(t.get("template_name") == "vBRS_Cfg.h" for t in template_types):
                        vbrs_template_variables(self, header_only=True)
                    else:
                        validate_layout_chip(layout, self.selected_chip, self._resolve_chip_definition(strict=True))
            except ValueError as exc:
                self.last_error = str(exc)
                self.last_errors.append(self.last_error)
                self.last_status = "failed"
                logger.error("Generation refused for %s: %s", module_name, exc)
                return False

        # Cross-module dependency-aware incremental cache check (when project_root is set
        # and force=False). Cache manifests live in <project_root>/.bsw_codegen_cache/,
        # never inside output_dir (gen/).
        eff_variant = self.variant_name
        eff_overrides = self._effective_variant_overrides(eff_variant)
        discovered_tpl_paths = [
            Path(t['original_path']) for t in template_types if t.get('original_path')
        ]
        extra_cache_files = self._collect_extra_cache_files(
            module_name, template_types, memmap_pack
        )
        all_mod_sig = (
            sorted(self.all_configurations.keys())
            if (memmap_pack is not None or module_name in ("vBRS", "MemMap", "vLinkGen"))
            else None
        )
        if not force and self.project_root is not None:
            from .incremental_cache import (
                compute_composite_fingerprint,
                load_cache_entry,
                verify_cached_outputs,
            )

            cached_entry = load_cache_entry(
                self.project_root, module_name, out_module_dir, eff_variant, flat
            )
            if cached_entry is not None:
                check_tpls = list(discovered_tpl_paths) + [
                    Path(p) for p in cached_entry.template_files
                ]
                check_extras = list(extra_cache_files) + [
                    Path(p) for p in cached_entry.extra_files
                ]
                cur_fp = compute_composite_fingerprint(
                    generator_version=self.GENERATOR_VERSION,
                    module_name=module_name,
                    def_name=def_name,
                    variant=eff_variant,
                    variant_overrides=eff_overrides,
                    selected_chip=self.selected_chip,
                    flat=flat,
                    appl_source_dir=self.appl_source_dir,
                    ecu_resources=self.ecu_resources,
                    dependencies=cached_entry.dependencies,
                    all_configurations=self.all_configurations,
                    primary_pair=(self.module_def, self.configuration),
                    template_files=check_tpls,
                    extra_files=check_extras,
                    all_module_names_signature=all_mod_sig,
                )
                if cur_fp is not None and cur_fp == cached_entry.fingerprint and verify_cached_outputs(cached_entry):
                    self.memmap_batch_generated = cached_entry.memmap_batch_generated
                    self.last_status = 'cached'
                    logger.info(
                        "Up-to-date (cached): %s (%d files, %d deps)",
                        module_name,
                        len(cached_entry.outputs),
                        len(cached_entry.dependencies),
                    )
                    return True

        # Render all templates in memory first so a refusal/error leaves zero partial files on disk.
        pending_writes: List[Tuple[Path, str, str, str, Path]] = []
        failed_files: List[str] = []

        for t_info in template_types:
            t_type = t_info['type']
            rel_dir = t_info['rel_dir']
            target_kind = t_info.get('target', 'gen')
            merge_mode = t_info.get('merge', 'overwrite')

            # Root-level templates are promoted into include/ and src/;
            # nested templates or explicit manifest rel_dir preserve their directory structure.
            if rel_dir == '.' and not t_info.get('explicit_rel_dir'):
                if t_type.endswith('.h'):
                    rel_dir = 'include'
                elif t_type.endswith('.c'):
                    rel_dir = 'src'

            if target_kind == 'appl_source':
                target_root = self.appl_source_dir if self.appl_source_dir is not None else out_module_dir
            else:
                target_root = out_module_dir

            out_name = t_info.get('output_name') or f"{module_name}_{t_type}"
            if rel_dir == '.':
                target_parent = target_root
                rel_path = out_name
            else:
                target_parent = target_root / rel_dir
                rel_path = f"{rel_dir}/{out_name}"

            rendered, err_msg = self._render_single_file(t_info)
            if rendered is None:
                failed_files.append(rel_path)
                if err_msg:
                    self.last_errors.append(err_msg)
            else:
                try:
                    resolved_root = target_root.resolve()
                    for name, text in self._rendered_outputs(t_info, out_name, rendered):
                        path = target_parent / name
                        try:
                            rel_to_root = path.resolve().relative_to(resolved_root).as_posix()
                        except ValueError as exc:
                            raise ValueError(
                                f"Output path escapes target root '{target_root}': {path}"
                            ) from exc
                        if target_kind == 'appl_source' and target_root != out_module_dir:
                            rel_key = f"appl_source:{rel_to_root}"
                        else:
                            rel_key = rel_to_root
                        pending_writes.append((path, text, rel_key, merge_mode, target_root))
                except ValueError as exc:
                    failed_files.append(rel_path)
                    self.last_errors.append(f"{rel_path}: {exc}")

        if any(t.get("split_files") for t in template_types):
            claimed_paths = set()
            for _, _, rel_path, _, _ in pending_writes:
                if rel_path.casefold() in claimed_paths:
                    failed_files.append(rel_path)
                    self.last_errors.append(f"Duplicate template output: {rel_path}")
                claimed_paths.add(rel_path.casefold())

        if memmap_pack is not None and not failed_files:
            from .memmap_eb import render_headers

            # EB determines the headers, including those shared by multiple
            # implementations. Validate the entire batch before writing.
            try:
                configs = dict(self.all_configurations)
                configs["MemMap"] = (self.module_def, self.configuration)
                headers = render_headers(
                    memmap_pack, self.project_root or memmap_pack.parent.parent,
                    configs, self.variant_name, self._effective_variant_overrides(self.variant_name),
                    compiler=self._startup_variables["Compiler"],
                )
                claimed = {rel.casefold() for _, _, rel, _, _ in pending_writes}
                for name, content in headers.items():
                    rel_path = f"include/{name}"
                    if rel_path.casefold() in claimed:
                        raise ValueError(f"Duplicate MemMap output: {name}")
                    pending_writes.append(
                        (out_module_dir / "include" / name, content, rel_path, "overwrite", out_module_dir)
                    )
            except Exception as exc:
                failed_files.append("MemMap_Files.m")
                self.last_errors.append(f"MemMap EB: {exc}")

        # Pre-validate all USERBLOCK merges in memory before writing ANY file to disk.
        if not failed_files and any(mode == 'userblock' for _, _, _, mode, _ in pending_writes):
            from .userblock_merge import UserBlockMergeError, merge_userblocks

            for output_file, rendered, rel_path, merge_mode, _ in pending_writes:
                if merge_mode != 'userblock':
                    continue
                existing_text: Optional[str] = None
                if output_file.is_file():
                    try:
                        existing_text = output_file.read_text(encoding='utf-8')
                    except UnicodeDecodeError:
                        existing_text = output_file.read_text(encoding='utf-8', errors='replace')
                    except OSError as exc:
                        failed_files.append(rel_path)
                        self.last_errors.append(f"{rel_path}: Failed to read existing file: {exc}")
                        continue
                try:
                    merge_userblocks(rendered, existing_text, source_label=output_file.name)
                except UserBlockMergeError as exc:
                    failed_files.append(rel_path)
                    self.last_errors.append(f"{rel_path}: {exc}")

        if failed_files:
            self.last_error = "; ".join(self.last_errors) if self.last_errors else f"Failed: {failed_files}"
            logger.error(
                f"Generation REFUSED/FAILED for {module_name} (0 files written): "
                f"{len(failed_files)} failed: {failed_files}"
            )
            self.last_status = 'failed'
            return False

        if any(target_root == out_module_dir for _, _, _, _, target_root in pending_writes):
            out_module_dir.mkdir(parents=True, exist_ok=True)
        generated_files: List[str] = []
        for output_file, rendered, rel_path, merge_mode, _ in pending_writes:
            try:
                if merge_mode == 'userblock':
                    from .userblock_merge import write_merged_userblock_file

                    merge_res = write_merged_userblock_file(
                        output_file,
                        rendered,
                        create_backup=self.create_userblock_backup,
                    )
                    self.last_merge_results.append(merge_res)
                    logger.debug(
                        "Merged (%s): %s (created=%s, written=%s, unchanged=%s)",
                        merge_mode,
                        output_file,
                        merge_res.created,
                        merge_res.written,
                        merge_res.unchanged,
                    )
                else:
                    output_file.parent.mkdir(parents=True, exist_ok=True)
                    with open(output_file, 'w', encoding='utf-8') as f:
                        f.write(rendered)
                    logger.debug(f"Generated: {output_file}")
                generated_files.append(rel_path)
            except Exception as e:
                err_msg = f"Failed to write generated file '{output_file}': {e}"
                logger.error(err_msg, exc_info=True)
                self.last_errors.append(err_msg)
                self.last_error = "; ".join(self.last_errors)
                self.last_status = 'failed'
                return False

        logger.info(f"Generated {len(generated_files)} files to {out_module_dir}")
        self.memmap_batch_generated = memmap_pack is not None
        self.last_status = 'generated'

        # Persist cross-module dependency cache manifest outside gen/
        if self.project_root is not None and pending_writes:
            from .incremental_cache import (
                CACHE_SCHEMA_VERSION,
                ModuleCacheEntry,
                _sha256_file,
                compute_composite_fingerprint,
                resolve_dependency_config_keys,
                save_cache_entry,
            )

            if self._used_non_eb_template or memmap_pack is not None:
                deps = tuple(sorted(set(self.all_configurations.keys()) | {module_name}))
            else:
                deps = resolve_dependency_config_keys(
                    self._last_accessed_modules, self.all_configurations, module_name
                )
            all_tpl_files = sorted(
                {str(Path(p).resolve()) for p in discovered_tpl_paths}
                | {str(Path(p).resolve()) for p in self._last_included_files}
            )
            all_extra_files = sorted({str(Path(p).resolve()) for p in extra_cache_files})
            outputs_map: Dict[str, str] = {}
            outputs_ok = True
            for output_file, _, _, _, _ in pending_writes:
                resolved_out = output_file.resolve()
                digest = _sha256_file(resolved_out)
                if digest is None:
                    outputs_ok = False
                    break
                outputs_map[str(resolved_out)] = digest

            if outputs_ok and outputs_map:
                fp = compute_composite_fingerprint(
                    generator_version=self.GENERATOR_VERSION,
                    module_name=module_name,
                    def_name=def_name,
                    variant=eff_variant,
                    variant_overrides=eff_overrides,
                    selected_chip=self.selected_chip,
                    flat=flat,
                    appl_source_dir=self.appl_source_dir,
                    ecu_resources=self.ecu_resources,
                    dependencies=deps,
                    all_configurations=self.all_configurations,
                    primary_pair=(self.module_def, self.configuration),
                    template_files=[Path(p) for p in all_tpl_files],
                    extra_files=[Path(p) for p in all_extra_files],
                    all_module_names_signature=all_mod_sig,
                )
                if fp is not None:
                    save_cache_entry(
                        self.project_root,
                        module_name,
                        out_module_dir,
                        eff_variant,
                        flat,
                        ModuleCacheEntry(
                            schema_version=CACHE_SCHEMA_VERSION,
                            fingerprint=fp,
                            dependencies=deps,
                            template_files=tuple(all_tpl_files),
                            extra_files=tuple(all_extra_files),
                            outputs=outputs_map,
                            memmap_batch_generated=self.memmap_batch_generated,
                        ),
                    )
        return True

    def _collect_extra_cache_files(
        self,
        module_name: str,
        template_types: List[Dict[str, Any]],
        memmap_pack: Optional[Path],
    ) -> List[Path]:
        """Collect auxiliary files affecting generation (outputs.json, memmap pack, startup layouts)."""
        extra: List[Path] = []
        seen: set = set()

        def _add(p: Optional[Path]) -> None:
            if p is None:
                return
            try:
                rp = Path(p).resolve()
            except OSError:
                return
            if rp.is_file() and str(rp) not in seen:
                seen.add(str(rp))
                extra.append(rp)

        for t_info in template_types:
            src_dir = t_info.get('source_dir')
            if src_dir:
                _add(Path(src_dir) / 'outputs.json')
        if memmap_pack is not None and memmap_pack.is_dir():
            for f in sorted(memmap_pack.rglob('*')):
                if f.is_file():
                    _add(f)
        if self.project_root is not None and module_name in ("vBRS", "MemMap", "vLinkGen"):
            for rel in (
                "memorymap.json",
                "IntegrationProject/linkedFile/memorymap.json",
                "system/memorymap.json",
            ):
                _add(self.project_root / rel)
            chips_dir = self.project_root / "chips"
            if chips_dir.is_dir():
                for f in sorted(chips_dir.rglob("*.yaml")) + sorted(chips_dir.rglob("*.yml")):
                    _add(f)
        return extra

    def _memmap_pack(self, module_name: str) -> Optional[Path]:
        if module_name != "MemMap":
            return None
        from .memmap_eb import find_pack

        return find_pack(self.project_template_dir, self.package_dir_name)

    def _overlay_subdir_names(self, module_name: str) -> List[str]:
        """Return overlay directory names in precedence order: variant-specific first, then module."""
        if (
            self.package_dir_name
            and self.package_dir_name.lower() != module_name.lower()
        ):
            return [self.package_dir_name, module_name]
        return [module_name]

    def _discover_template_types(self, module_name: str) -> List[Dict[str, Any]]:
        """Find all templates and their relative paths.

        Source precedence dominates: every template the project overlay provides
        wins outright, then the module package contributes the types the overlay
        does not have, then ``user_template_dir``.  Within ONE source the original
        rules hold: a ``rel_dir/type`` key is taken by the first match, and a type
        found more than once prefers the non-root ``rel_dir``.

        This matters because an EB plugin package nests its templates
        (``generate_PB/Dio/Dio_Cfg.h`` → rel_dir ``Dio``) while the project overlay
        is flat (``templates/Dio/Dio_Cfg.h`` → rel_dir ``.``): keyed together, both
        survive the first pass and a global type pass would pick the package.

        Returns list of dicts: [
           {'type': 'Cfg.h', 'rel_dir': '.', 'template_name': 'Os_Cfg.h.tpl', 'original_path': '/.../Os_Cfg.h.tpl'},
           {'type': 'alarm_Lcfg.c', 'rel_dir': 'alarm', 'template_name': 'Os_alarm_Lcfg.c', 'original_path': '/.../alarm/Os_alarm_Lcfg.c'},
           ...
        ]
        """

        def find_named_dir(base_dir: Path, dir_name: str) -> Optional[Path]:
            """``<base_dir>/<dir_name>`` (exact, then case-insensitive)."""
            try:
                named_dir = base_dir / dir_name
                if named_dir.exists():
                    return named_dir
                for item in sorted(base_dir.iterdir(), key=lambda p: p.name):
                    if item.name == '.DS_Store' or item.name.startswith('._'):
                        continue
                    try:
                        if item.is_dir() and item.name.lower() == dir_name.lower():
                            return item
                    except PermissionError:
                        continue
            except PermissionError:
                pass
            return None

        def find_variant_dir(mod_dir: Path) -> Optional[Path]:
            """``<mod_dir>/<variant>`` (exact, then case-insensitive)."""
            var_dir = mod_dir / self.variant_name
            if var_dir.exists():
                return var_dir
            try:
                for item in mod_dir.iterdir():
                    if item.name == '.DS_Store' or item.name.startswith('._'):
                        continue
                    try:
                        if item.is_dir() and item.name.lower() == self.variant_name.lower():
                            return item
                    except PermissionError:
                        continue
            except PermissionError:
                pass
            return None

        def _scan_manifest(md: Path, found: Dict[str, Dict[str, Any]]) -> set:
            """Load optional ``outputs.json`` explicit-output manifest from ``md``.

            Returns the set of resolved template paths claimed by the manifest so
            the recursive filename scan does not duplicate them.
            """
            claimed: set = set()
            manifest_file = md / "outputs.json"
            if not manifest_file.is_file():
                return claimed
            claimed.add(manifest_file.resolve())
            try:
                raw = json.loads(manifest_file.read_text(encoding="utf-8"))
            except Exception as e:
                logger.error(f"Failed to parse template manifest '{manifest_file}': {e}")
                return claimed
            entries = raw.get("outputs") if isinstance(raw, dict) else None
            if not isinstance(entries, list):
                logger.error(f"Invalid template manifest '{manifest_file}': expected 'outputs' list")
                return claimed

            md_resolved = md.resolve()
            for item in entries:
                if not isinstance(item, dict):
                    continue
                tpl_rel = item.get("template")
                out_name = item.get("output")
                if not isinstance(tpl_rel, str) or not tpl_rel.strip():
                    continue
                if not isinstance(out_name, str) or not out_name.strip():
                    continue
                out_name = out_name.strip()
                # Reject path separators or traversal in output filename
                if "/" in out_name or "\\" in out_name or out_name in (".", ".."):
                    logger.warning(f"Ignoring unsafe manifest output name '{out_name}' in '{manifest_file}'")
                    continue
                try:
                    tpl_path = (md_resolved / tpl_rel).resolve()
                except OSError:
                    continue
                try:
                    tpl_path.relative_to(md_resolved)
                except ValueError:
                    logger.warning(f"Ignoring manifest template outside pack dir: '{tpl_rel}' in '{manifest_file}'")
                    continue
                if not tpl_path.is_file():
                    logger.warning(f"Manifest template file not found: '{tpl_path}'")
                    continue

                if "rel_dir" in item and item["rel_dir"] is not None:
                    raw_rel = str(item["rel_dir"]).replace("\\", "/").strip()
                    raw_rel = raw_rel.rstrip("/") if raw_rel != "." else "."
                    if not raw_rel:
                        raw_rel = "."
                    parts = [p for p in raw_rel.split("/") if p]
                    if raw_rel.startswith("/") or ":" in raw_rel or ".." in parts:
                        logger.warning(f"Ignoring unsafe manifest rel_dir '{raw_rel}' in '{manifest_file}'")
                        continue
                    rel_dir = raw_rel
                else:
                    rel_dir = str(tpl_path.parent.relative_to(md_resolved)).replace("\\", "/")

                target = item.get("target", "gen")
                if not isinstance(target, str) or target not in ("gen", "appl_source"):
                    logger.warning(
                        f"Ignoring invalid manifest target '{target}' for '{out_name}' in '{manifest_file}'"
                    )
                    continue

                merge = item.get("merge", "overwrite")
                if not isinstance(merge, str) or merge not in ("overwrite", "userblock"):
                    logger.warning(
                        f"Ignoring invalid manifest merge mode '{merge}' for '{out_name}' in '{manifest_file}'"
                    )
                    continue

                claimed.add(tpl_path)
                dedup_key = f"{target}:{rel_dir}/{out_name}"
                if dedup_key not in found:
                    found[dedup_key] = {
                        'type': out_name,
                        'rel_dir': rel_dir,
                        'explicit_rel_dir': True,
                        'target': target,
                        'merge': merge,
                        'split_files': item.get('split_files') is True,
                        'skip_empty': item.get('skip_empty') is True,
                        'startup_inputs': raw.get('startup_inputs'),
                        'template_name': tpl_path.name,
                        'output_name': out_name,
                        'original_path': str(tpl_path),
                        'source_dir': str(md_resolved),
                    }
            return claimed

        def scan_module_dir(md: Path, found: Dict[str, Dict[str, Any]]):
            """Scan one module template dir into ``found`` (key ``rel_dir/type``)."""
            claimed_paths = _scan_manifest(md, found)
            try:
                for f in md.rglob("*"):
                    try:
                        if not f.is_file():
                            continue
                    except PermissionError:
                        continue

                    if f.name == '.DS_Store' or f.name.startswith('._'):
                        continue

                    if claimed_paths:
                        try:
                            if f.resolve() in claimed_paths:
                                continue
                        except OSError as exc:
                            logger.debug("Skipping path resolve check for '%s': %s", f, exc)

                    if f.suffix.lower() == '.m':
                        continue

                    name_lower = f.name.lower()
                    prefix_lower = f"{module_name}_".lower()
                    def_name = (self.module_def.short_name if self.module_def is not None else module_name) or module_name
                    def_prefix_lower = f"{def_name}_".lower() if def_name.lower() != module_name.lower() else ""
                    extra_prefixes = self.MODULE_EXTRA_PREFIXES.get(module_name.lower(), ())

                    if (not name_lower.startswith((prefix_lower, "module_"))
                            and not (def_prefix_lower and name_lower.startswith(def_prefix_lower))
                            and name_lower.endswith(self.UNPREFIXED_TEMPLATE_SUFFIXES)):
                        # Linker / scatter scripts (Os "scatter.scat"): generated
                        # under their own name, as EB does
                        rel_dir = str(f.parent.relative_to(md)).replace('\\', '/')
                        dedup_key = f"{rel_dir}/{f.name}"
                        if dedup_key not in found:
                            found[dedup_key] = {
                                'type': f.name,
                                'rel_dir': rel_dir,
                                'template_name': f.name,
                                'output_name': f.name,
                                'original_path': str(f.resolve()),
                                'source_dir': str(md.resolve())
                            }
                    elif extra_prefixes and name_lower.startswith(extra_prefixes):
                        if not (
                            name_lower.endswith('.tpl')
                            or name_lower.endswith(('.c', '.h'))
                            or name_lower.endswith(self.NON_C_TEMPLATE_SUFFIXES)
                        ):
                            continue
                        try:
                            rel_path = f.parent.relative_to(md)
                        except ValueError:
                            rel_path = Path('.')
                        rel_dir = str(rel_path).replace('\\', '/')
                        out_name = f.name[:-4] if name_lower.endswith('.tpl') else f.name
                        dedup_key = f"{rel_dir}/{out_name}"
                        if dedup_key not in found:
                            found[dedup_key] = {
                                'type': out_name,
                                'rel_dir': rel_dir,
                                'template_name': f.name,
                                'output_name': out_name,
                                'original_path': str(f.resolve()),
                                'source_dir': str(md.resolve())
                            }
                    elif (
                        name_lower.startswith(prefix_lower)
                        or name_lower.startswith("module_")
                        or (def_prefix_lower and name_lower.startswith(def_prefix_lower))
                    ):
                        try:
                            rel_path = f.parent.relative_to(md)
                        except ValueError:
                            rel_path = Path('.')

                        rel_dir = str(rel_path).replace('\\', '/')

                        preserve_output_name = False
                        if name_lower.startswith(prefix_lower):
                            suffix = f.name[len(module_name)+1:]
                        elif name_lower.startswith("module_"):
                            suffix = f.name[7:] # remove Module_
                        else:
                            suffix = f.name[len(def_name)+1:]
                            preserve_output_name = True

                        if suffix.endswith('.tpl'):
                            t_type = suffix[:-4]
                        elif suffix.endswith(('.c', '.h')) or suffix.lower().endswith(self.NON_C_TEMPLATE_SUFFIXES):
                            t_type = suffix
                        else:
                            continue

                        dedup_key = f"{rel_dir}/{t_type}"
                        if dedup_key not in found:
                            entry = {
                                'type': t_type,
                                'rel_dir': rel_dir,
                                'template_name': f.name,
                                'original_path': str(f.resolve()),
                                'source_dir': str(md.resolve())
                            }
                            if preserve_output_name:
                                entry['output_name'] = f.name[:-4] if name_lower.endswith('.tpl') else f.name
                            found[dedup_key] = entry
            except PermissionError:
                pass

        def finalize(found: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
            """The one-source result: same ordering and type dedup as before."""
            unique_templates = {}
            for t in sorted(found.values(),
                            key=lambda x: (x.get('target', 'gen'), x['type'], 0 if x['rel_dir'] != '.' else 1)):
                key = (t.get('target', 'gen'), t['type'])
                if key not in unique_templates:
                    unique_templates[key] = t
            return sorted(list(unique_templates.values()), key=lambda x: (x.get('target', 'gen'), x['type']))

        def scan_source(dirs_to_scan: List[Path]) -> List[Dict[str, Any]]:
            """Scan the module dir (+ variant dir) of one source, first match wins."""
            found: Dict[str, Dict[str, Any]] = {}
            for md in dirs_to_scan:
                scan_module_dir(md, found)
            return finalize(found)

        def module_dirs_for(base_dir: Path, dir_name: str) -> List[Path]:
            """``<base_dir>/<dir_name>`` (+ variant) of an overlay/user source."""
            if not base_dir or not base_dir.exists() or not base_dir.is_dir():
                return []
            mod_dir = find_named_dir(base_dir, dir_name)
            if mod_dir is None:
                return []
            dirs_to_scan = [mod_dir]
            # 2. Variant dir
            if self.variant_name:
                var_dir = find_variant_dir(mod_dir)
                if var_dir is not None:
                    dirs_to_scan.append(var_dir)
            return dirs_to_scan

        # Source precedence, highest first.  A package's template dir IS the module
        # dir (an EB plugin points at e.g. generate_PB): no <Module>/ inside it.
        sources: List[List[Path]] = []
        if self.project_template_dir:
            for sub_name in self._overlay_subdir_names(module_name):
                sources.append(module_dirs_for(self.project_template_dir, sub_name))
        if self.package_template_dir:
            package_dir = Path(self.package_template_dir)
            if package_dir.is_dir():
                dirs_to_scan = [package_dir]
                if self.variant_name:
                    var_dir = find_variant_dir(package_dir)
                    if var_dir is not None:
                        dirs_to_scan.append(var_dir)
                sources.append(dirs_to_scan)
        if self.user_template_dir:
            for sub_name in self._overlay_subdir_names(module_name):
                sources.append(module_dirs_for(self.user_template_dir, sub_name))

        # No built-in default templates and no string fallbacks: a module
        # without templates generates nothing and is reported as skipped.
        result: Dict[Any, Dict[str, Any]] = {}
        for dirs_to_scan in sources:
            for t in scan_source(dirs_to_scan):
                result.setdefault((t.get('target', 'gen'), t['type']), t)
        return sorted(result.values(), key=lambda x: (x.get('target', 'gen'), x['type']))

    def get_template_info(self, module_name: str) -> List[Dict[str, str]]:
        """
        Get info about all templates for a module.
        Returns a list of dicts: [{'type': 'Cfg.h', 'engine': 'EB', 'path': '...'}, ...]
        """
        template_types = self._discover_template_types(module_name)
        results = []
        pack = self._memmap_pack(module_name)
        if pack is not None:
            results.append({"type": "MemMap_Files.m", "engine": "EB", "path": str(pack / "MemMap_Files.m")})
        
        for t_info in template_types:
            original_path = t_info.get('original_path')
            engine = "Standard"
            source = original_path

            if original_path:
                try:
                    with open(original_path, 'r', encoding='utf-8') as f:
                        if "[!" in f.read(4000): # Check first 4000 bytes
                            engine = "EB"
                except Exception:
                    pass
            
            results.append({
                'type': t_info['type'],
                'engine': engine,
                'path': source
            })
            
        return results

    def _effective_variant_overrides(self, variant: Optional[str] = None) -> Dict[str, Any]:
        """Return merged variant overrides for ``variant`` (or ``self.variant_name``)."""
        from ..core.model.configuration_model import override_layer

        eff_var = variant if variant is not None else self.variant_name
        layer = override_layer(eff_var)
        merged: Dict[str, Any] = {}
        if layer and self.configuration is not None:
            cfg_ov = getattr(self.configuration, "variant_overrides", None)
            if isinstance(cfg_ov, dict) and isinstance(cfg_ov.get(layer), dict):
                merged.update(cfg_ov[layer])
        if self.variant_overrides:
            merged.update(self.variant_overrides)
        return merged

    def _resolve_chip_definition(self, *, strict: bool = False) -> Optional[Any]:
        """Return explicit chip_definition or lazily look up selected_chip (never inventing values)."""
        if self.chip_definition is not None:
            return self.chip_definition
        if not self.selected_chip:
            return None
        cache_key = (self.project_root, self.selected_chip)
        # Strict generation must re-read the project copy so an earlier permissive
        # lookup cannot hide a corrupt local definition behind a cached fallback.
        if not strict and self._chip_def_cache_key == cache_key:
            return self._chip_def_cache_val
        try:
            chip = None
            if self.project_root is not None:
                from ..core.hardware.project_chip_store import ProjectChipStore
                chip = ProjectChipStore(self.project_root).load(self.selected_chip, strict=strict)
            if chip is None:
                from ..core.hardware.chip_database import ChipDatabase
                builtin_dir = Path(__file__).resolve().parent.parent / "data" / "chips"
                chip = ChipDatabase(builtin_dir).get_chip(self.selected_chip)
        except Exception as e:
            if strict:
                raise ValueError(f"无法解析所选芯片 {self.selected_chip!r}：{e}") from e
            logger.warning(f"Failed to resolve chip definition '{self.selected_chip}': {e}")
            chip = None
        self._chip_def_cache_key = cache_key
        self._chip_def_cache_val = chip
        return chip

    def _resolve_memory_map_config(self, *, strict: bool = False) -> Optional[Any]:
        """Return explicit memory_map_config or lazily load project memorymap.json."""
        if self.memory_map_config is not None:
            return self.memory_map_config
        if self.project_root is None:
            return None
        cache_key = self.project_root
        if self._memmap_cfg_cache_key == cache_key and (
                self._memmap_cfg_cache_val is not None or not strict):
            return self._memmap_cfg_cache_val
        try:
            from ..core.memmap.config import config_path, load_config
            cfg_path = config_path(self.project_root)
            cfg = load_config(cfg_path) if cfg_path.is_file() else None
        except Exception as e:
            if strict:
                raise ValueError(f"Invalid memorymap.json: {e}") from e
            logger.warning(f"Failed to load memory map config from '{self.project_root}': {e}")
            cfg = None
        self._memmap_cfg_cache_key = cache_key
        self._memmap_cfg_cache_val = cfg
        return cfg

    def _prepare_context(self, variant: Optional[str] = None, for_eb: bool = False) -> Dict[str, Any]:
        """Prepare the complete generation context for template engines"""
        module_name = self.configuration.short_name if self.configuration else "Unknown"
        eff_variant = variant or self.variant_name
        eff_overrides = self._effective_variant_overrides(eff_variant)

        if self._template_module_names_cache is None:
            self._template_module_names_cache = self._get_template_module_names()

        context = {
            'module_def': self.module_def,
            'configuration': self.configuration,
            'containers': self.configuration.containers if self.configuration else [],
            'module_name': module_name,
            'resolve_ref': self.resolve_ref,
            'active_variant': eff_variant,
            'variant_overrides': eff_overrides,
            'project_variants': list(self.project_variants),
            'header_guard': f"{module_name.upper()}_CFG_H",
            'all_modules': self.all_configurations,  # Corrected: Include for cross-module access
            'template_module_names': self._template_module_names_cache,  # Modules with templates (MODULE-DEF)
            'chip_definition': self._resolve_chip_definition(),
            # A malformed project memorymap.json must stop generation.  A missing
            # file remains a valid absent configuration because strict resolution
            # only raises when the file exists and cannot be loaded.
            'memory_map_config': self._resolve_memory_map_config(strict=True),
        }
        if not for_eb:
            context['enums'] = self._get_enums()
            context['precompile_params'] = self._get_params_by_config_class(ConfigClass.PRE_COMPILE, variant=eff_variant) if self.configuration else []
            context['linktime_params'] = self._get_params_by_config_class(ConfigClass.LINK_TIME, variant=eff_variant) if self.configuration else []
            context['postbuild_params'] = self._get_params_by_config_class(ConfigClass.POST_BUILD, variant=eff_variant) if self.configuration else []
            context['references'] = self._get_references(variant=eff_variant) if self.configuration else []
        
        import datetime
        context['datetime'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Inject standard EB Tresos version variables
        if self.configuration:
            # Try to find version info from CommonPublishedInformation
            rel_major = "4"
            rel_minor = "4"
            rel_patch = "0"
            sw_major = "1"
            sw_minor = "0"
            sw_patch = "0"
            
            pub_info = next((c for c in self.configuration.containers if c.short_name == 'CommonPublishedInformation'), None)
            if pub_info:
                # helper to get param value
                def get_val(item, name, default):
                    # EcucContainerValue uses get_parameter_value or parameter_values
                    try:
                        if hasattr(item, 'get_parameter_value'):
                            val = item.get_parameter_value(name)
                            return str(val) if val is not None else default
                        elif hasattr(item, 'parameter_values') and name in item.parameter_values:
                            val = item.parameter_values[name].value
                            return str(val) if val is not None else default
                        # Also check children dict if present
                        elif hasattr(item, 'children') and name in item.children:
                            val = item.children[name].value
                            return str(val) if val is not None else default
                    except:
                        pass
                    return default
                
                rel_major = get_val(pub_info, 'ArMajorVersion', rel_major)
                rel_minor = get_val(pub_info, 'ArMinorVersion', rel_minor)
                rel_patch = get_val(pub_info, 'ArPatchVersion', rel_patch)
                sw_major = get_val(pub_info, 'SwMajorVersion', sw_major)
                sw_minor = get_val(pub_info, 'SwMinorVersion', sw_minor)
                sw_patch = get_val(pub_info, 'SwPatchVersion', sw_patch)
            
            context['moduleReleaseVer'] = f"AR {rel_major}.{rel_minor}.{rel_patch}"
            context['moduleSoftwareVer'] = f"{sw_major}.{sw_minor}.{sw_patch}"
            # Also add with $ prefix for direct variable lookup if engine supports it
            context['$moduleReleaseVer'] = context['moduleReleaseVer']
            context['$moduleSoftwareVer'] = context['moduleSoftwareVer']
            
        return context

    def _serialize_container_link(self, container: EcucContainerValue) -> Dict[str, Any]:
        """Convert container instance to a dictionary for template context"""
        res = {
            'name': container.short_name,
            'path': container.get_path(),
            'definition': container.definition_ref,
            'parameters': [],
            'references': [],
            'sub_containers': [self._serialize_container_link(s) for s in container.sub_containers]
        }
        
        # Parameters
        for name, val in container.parameter_values.items():
            res['parameters'].append({
                'name': name,
                'value': self._format_value(val.value),
                'raw_value': val.value
            })
            
        # References
        for name, ref in container.reference_values.items():
            res['references'].append({
                'name': name,
                'target': f"&{self.resolve_ref(ref.value_ref)}_Config" if ref.value_ref else "NULL",
                'path': ref.value_ref
            })
            
        return res

    def _format_value(self, value: Any) -> str:
        """Format value for C code output"""
        if value is None:
            return "NULL"
        if isinstance(value, bool):
            return "TRUE" if value else "FALSE"
        if isinstance(value, str):
            # If it looks like an identifier (all caps/numbers/underscore), don't quote it
            # This is a heuristic for enumeration literals
            if value.replace('_', '').isalnum() and (value.isupper() or value[0].isnumeric()):
                return value
            return f'"{value}"'
        return str(value)

    def _split_include_search_paths(
        self, module_name: str, template_source_dir: Optional[Path]
    ) -> Tuple[List[Path], List[Path]]:
        """Collect permitted INCLUDE directories split into priority overlays and fallbacks.

        Priority paths (``templates/<pkg_dir_name>/`` then ``templates/<Module>/``) are
        searched before ``template_source_dir``, and fallback paths (``template_source_dir``,
        ``package_template_dir`` and subdirs, ``user_template_dir``, overlay roots) are
        searched after ``template_source_dir``. Never exposes ``package_template_dir.parent``.
        """
        priority_paths: List[Path] = []
        fallback_paths: List[Path] = []
        seen = set()

        def add_dir(target: List[Path], d: Optional[Path]) -> None:
            if not d:
                return
            try:
                p = Path(d)
                if not p.is_dir():
                    return
                resolved = p.resolve()
            except OSError:
                return
            if resolved not in seen:
                seen.add(resolved)
                target.append(resolved)

        def add_named_dir_and_subdirs(
            target: List[Path], base_dir: Optional[Path], dir_name: str
        ) -> None:
            if not base_dir:
                return
            base = Path(base_dir)
            if not base.is_dir():
                return
            mod_dir = base / dir_name
            if not mod_dir.is_dir():
                mod_dir = None
                try:
                    for item in sorted(base.iterdir(), key=lambda p: p.name):
                        if item.is_dir() and item.name.lower() == dir_name.lower():
                            mod_dir = item
                            break
                except OSError:
                    mod_dir = None
            if mod_dir is not None and mod_dir.is_dir():
                add_dir(target, mod_dir)
                try:
                    for sub in sorted(mod_dir.iterdir(), key=lambda p: p.name):
                        if sub.is_dir():
                            add_dir(target, sub)
                except OSError:
                    pass

        for sub_name in self._overlay_subdir_names(module_name):
            add_named_dir_and_subdirs(priority_paths, self.project_template_dir, sub_name)

        if template_source_dir:
            add_dir(fallback_paths, template_source_dir)

        if self.package_template_dir:
            pkg_dir = Path(self.package_template_dir)
            add_dir(fallback_paths, pkg_dir)
            if pkg_dir.is_dir():
                try:
                    for sub in sorted(pkg_dir.iterdir(), key=lambda p: p.name):
                        if sub.is_dir():
                            add_dir(fallback_paths, sub)
                except OSError:
                    pass

        for sub_name in self._overlay_subdir_names(module_name):
            add_named_dir_and_subdirs(fallback_paths, self.user_template_dir, sub_name)

        add_dir(fallback_paths, self.project_template_dir)
        add_dir(fallback_paths, self.user_template_dir)
        return priority_paths, fallback_paths

    def _build_include_search_paths(
        self, module_name: str, template_source_dir: Optional[Path]
    ) -> List[Path]:
        """Collect permitted INCLUDE directories across overlay, package and user templates."""
        priority_paths, fallback_paths = self._split_include_search_paths(
            module_name, template_source_dir
        )
        return priority_paths + fallback_paths

    def _get_or_build_eb_context(self, context: Dict[str, Any]) -> Tuple[Any, Any]:
        """Return a reusable ``(symbol_table, enable_result)`` for EB rendering."""
        eff_overrides = context.get('variant_overrides') or {}
        if self._shared_eb_context is not None and not eff_overrides:
            return self._shared_eb_context

        eff_variant = context.get('active_variant') or ""
        proj_vars = tuple(v for v in (context.get('project_variants') or []) if v)
        ov_sig = tuple(sorted((k, repr(v)) for k, v in eff_overrides.items())) if eff_overrides else ()
        key = (eff_variant, proj_vars, ov_sig)
        if self._local_eb_context is not None and self._local_eb_context_key == key:
            return self._local_eb_context

        st, en = build_shared_eb_symbol_table(
            self.all_configurations,
            current_module=(self.module_def, self.configuration),
            active_variant=context.get('active_variant'),
            variant_overrides=eff_overrides or None,
            override_module_name=context.get('module_name'),
            project_variants=context.get('project_variants'),
            ecu_resources=self.ecu_resources,
            template_module_names=context.get('template_module_names'),
            strict=False,
        )
        self._local_eb_context = (st, en)
        self._local_eb_context_key = key
        return st, en

    def _render_single_file(self, t_info: Dict[str, Any]) -> Tuple[Optional[str], Optional[str]]:
        """Render one template into text without writing to disk.

        Returns ``(rendered_text, None)`` on success, or ``(None, error_message)`` on failure.
        """
        module_name = self.configuration.short_name
        template_type = t_info['type']

        template_name = t_info['template_name']
        original_path = t_info.get('original_path')
        template_content = None
        template_source_dir = None

        if original_path:
            try:
                with open(original_path, 'r', encoding='utf-8') as f:
                    template_content = f.read()
                template_source_dir = Path(t_info.get('source_dir'))
            except Exception as e:
                err_msg = f"Failed to read template '{original_path}': {e}"
                logger.error(err_msg)
                return None, err_msg

        is_eb = bool(template_content and "[!" in template_content)

        # Prepare context (skip Jinja-only parameter/enum dicts for EB templates)
        context = self._prepare_context(for_eb=is_eb)
        context.update(getattr(self, "_startup_variables", {}))
        context['header_guard'] = f"{module_name.upper()}_{template_type.replace('.', '_').upper()}"

        if template_content:
            # Automatic engine selection: EB syntax [! ... !] vs Standard
            if is_eb:
                logger.debug(f"Detected EB syntax in {template_name}, using EBTemplateEngine")
                priority_paths, fallback_paths = self._split_include_search_paths(
                    module_name, template_source_dir
                )
                shared_st, shared_en = self._get_or_build_eb_context(context)
                eb_engine = EBTemplateEngine(
                    strict=False,
                    template_dir=template_source_dir,
                    include_search_paths=fallback_paths,
                    priority_include_paths=priority_paths,
                    include_template_parent=False,
                    shared_symbol_table=shared_st,
                    shared_enable_result=shared_en,
                )
                context['all_modules'] = self.all_configurations
                try:
                    with eb_engine.renderer.symbol_table.track_access() as accessed:
                        rendered = eb_engine.render(
                            template_content,
                            context,
                            ecu_resources=self.ecu_resources,
                            template_file=original_path,
                        )
                    self._last_accessed_modules.update(accessed)
                    self._last_included_files.update(
                        getattr(eb_engine.renderer, '_included_files', ())
                    )
                    # EB ends every generated file with a line break, also when the template's
                    # last line has none (written in text mode: the platform's line break)
                    if rendered and not rendered.endswith(('\n', '\r')):
                        rendered += '\n'
                    for warning in getattr(eb_engine.enable_result, 'warnings', None) or []:
                        if warning not in self.warnings:
                            self.warnings.append(warning)
                            logger.warning(warning)
                    if hasattr(eb_engine.renderer, '_builtins') and eb_engine.renderer._builtins:
                        if eb_engine.renderer._builtins.unimplemented_calls:
                            funcs = ", ".join(sorted(eb_engine.renderer._builtins.unimplemented_calls))
                            logger.warning(
                                f"Template {template_name} referenced unimplemented function(s): {funcs}. "
                                "Fallbacks were used; please verify generated code."
                            )
                except TemplateExecutionError as e:
                    err_msg = f"Template Error in {e.template_file or template_name}:{e.line}:{e.column}: {e.message}"
                    logger.error(f"{err_msg}\n  Directive: {e.source_snippet}")
                    return None, err_msg
                except Exception as e:
                    err_msg = f"CRITICAL ERROR rendering {template_name}: {e}"
                    logger.error(err_msg, exc_info=True)
                    return None, err_msg
            else:
                self._used_non_eb_template = True
                from .template_engine import TemplateEngine
                engine = TemplateEngine()
                try:
                    rendered = engine.render(template_content, context)
                except Exception as e:
                    err_msg = f"CRITICAL ERROR rendering {template_name}: {e}"
                    logger.error(err_msg, exc_info=True)
                    return None, err_msg
        else:
            # No built-in fallbacks: every discovered template entry must have
            # a real file behind it.
            err_msg = f"No template content available for {template_type} (module {module_name})"
            logger.error(err_msg)
            return None, err_msg

        return rendered, None

    @staticmethod
    def _rendered_outputs(t_info: Dict[str, Any], name: str, text: str) -> List[Tuple[str, str]]:
        """Expand only opt-in outputs.json entries. The EB template supplies all names.

        A split template emits zero or more blocks starting with @@FILE <basename>.
        The manifest fixes the directory and extension. Validate the entire result
        before writing anything, including on case-insensitive filesystems.
        """
        if not t_info.get("split_files"):
            return [] if t_info.get("skip_empty") and not text.strip() else [(name, text)]
        parts = re.split(r"(?m)^@@FILE ([^\r\n]*)\r?$(?:\n)?", text)
        if parts[0].strip():
            raise ValueError("Expected @@FILE before output content")
        outputs = []
        seen = set()
        for filename, content in zip(parts[1::2], parts[2::2]):
            if (not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*", filename)
                    or Path(filename).suffix != Path(name).suffix
                    or PureWindowsPath(filename).is_reserved()):
                raise ValueError(f"Invalid output filename: {filename!r}")
            if filename.casefold() in seen:
                raise ValueError(f"Duplicate template output: {filename}")
            seen.add(filename.casefold())
            outputs.append((filename, content))
        return outputs

    def _generate_single_file(self, t_info: Dict[str, Any], output_parent: Path) -> bool:
        """Generate a single file from a template type"""
        module_name = self.configuration.short_name
        template_type = t_info['type']
        rendered, err_msg = self._render_single_file(t_info)
        if rendered is None:
            if err_msg:
                self.last_errors.append(err_msg)
                self.last_error = "; ".join(self.last_errors)
            return False

        output_name = t_info.get('output_name') or f"{module_name}_{template_type}"
        output_file = output_parent / output_name
        try:
            for name, text in self._rendered_outputs(t_info, output_name, rendered):
                output_file = output_parent / name
                output_file.write_text(text, encoding='utf-8')
        except Exception as e:
            err_msg = f"Failed to write generated file '{output_file}': {e}"
            logger.error(err_msg, exc_info=True)
            self.last_errors.append(err_msg)
            self.last_error = "; ".join(self.last_errors)
            return False
        logger.debug(f"Generated: {output_file}")
        return True
    
    def _load_template_with_path(self, template_name: str, module_name: str = None) -> Tuple[Optional[str], Optional[Path]]:
        """Load template and return both content and source directory.
        Now implemented as a wrapper over the new recursive discovery logic.
        """
        mod = module_name or (self.configuration.short_name if self.configuration else "")
        types = self._discover_template_types(mod)
        for t_info in types:
            if (
                t_info['template_name'] == template_name
                or t_info.get('output_name') == template_name
                or f"{mod}_{t_info['type']}" == template_name
                or f"{mod}_{t_info['type']}.tpl" == template_name
            ):
                orig_path = t_info.get('original_path')
                if orig_path:
                    try:
                        with open(orig_path, 'r', encoding='utf-8') as f:
                            return f.read(), Path(t_info.get('source_dir'))
                    except Exception as e:
                        logger.error(f"Error loading {orig_path}: {e}")
        
        logger.debug(f"No external template found for {template_name}, using fallback")
        return None, None

    def _calculate_fingerprint(self, variant: Optional[str] = None, template_types: Optional[List[Dict[str, Any]]] = None) -> str:
        """Calculate a hash of the current configuration content and templates"""
        import hashlib
        # We build a stable string representation of the config
        parts = [f"Generator:{self.GENERATOR_VERSION}"]

        # Add template info (to detect template changes)
        if template_types:
            for t_info in sorted(template_types, key=lambda x: f"{x['rel_dir']}/{x['type']}"):
                orig_path = t_info.get('original_path')
                if orig_path:
                    try:
                        with open(orig_path, 'rb') as f:
                            content = f.read()
                            parts.append(f"T:{t_info['type']}={hashlib.md5(content).hexdigest()}")
                    except:
                        pass
        
        # Add module info
        parts.append(f"Module:{self.configuration.short_name}")

        eff_variant = variant if variant is not None else self.variant_name
        eff_overrides = self._effective_variant_overrides(eff_variant)

        # Add variant info
        if eff_variant:
            parts.append(f"Variant:{eff_variant}")
        if self.project_variants:
            parts.append(f"ProjectVariants:{','.join(self.project_variants)}")

        consumed_overrides = set()

        # Recursively add containers (sorted for stability)
        def process_container(container: EcucContainerValue):
            parts.append(f"C:{container.short_name}")
            if getattr(container, 'variant', None):
                parts.append(f"CV:{container.variant}")

            # Parameters
            for name in sorted(container.parameter_values.keys()):
                val = container.parameter_values[name]
                # Check for variant override
                param_path = f"{container.get_path()}.{name}"
                short_path = f"{container.short_name}.{name}" if container.parent is None else None
                if param_path in eff_overrides:
                    parts.append(f"P:{name}={eff_overrides[param_path]}")
                    consumed_overrides.add(param_path)
                elif short_path and short_path in eff_overrides:
                    parts.append(f"P:{name}={eff_overrides[short_path]}")
                    consumed_overrides.add(short_path)
                else:
                    parts.append(f"P:{name}={val.value}")

            # References
            for name in sorted(container.reference_values.keys()):
                ref = container.reference_values[name]
                ref_path = f"{container.get_path()}.ref:{name}"
                short_ref_path = f"{container.short_name}.ref:{name}" if container.parent is None else None
                if ref_path in eff_overrides:
                    parts.append(f"R:{name}={eff_overrides[ref_path]}")
                    consumed_overrides.add(ref_path)
                elif short_ref_path and short_ref_path in eff_overrides:
                    parts.append(f"R:{name}={eff_overrides[short_ref_path]}")
                    consumed_overrides.add(short_ref_path)
                else:
                    parts.append(f"R:{name}={ref.value_ref}")

            # Multi-valued parameters
            for name in sorted(container.multi_parameter_values.keys()):
                for i, val in enumerate(container.multi_parameter_values[name]):
                    param_path = f"{container.get_path()}.{name}[{i}]"
                    if param_path in eff_overrides:
                        parts.append(f"MP:{name}[{i}]={eff_overrides[param_path]}")
                        consumed_overrides.add(param_path)
                    else:
                        parts.append(f"MP:{name}[{i}]={val.value}")

            # Multi-valued references
            for name in sorted(container.multi_reference_values.keys()):
                for i, ref in enumerate(container.multi_reference_values[name]):
                    ref_path = f"{container.get_path()}.ref:{name}[{i}]"
                    if ref_path in eff_overrides:
                        parts.append(f"MR:{name}[{i}]={eff_overrides[ref_path]}")
                        consumed_overrides.add(ref_path)
                    else:
                        parts.append(f"MR:{name}[{i}]={ref.value_ref}")

            # Sub-containers
            for sub in container.sub_containers:
                process_container(sub)

        # Top level containers
        for container in self.configuration.containers:
            process_container(container)

        for k in sorted(set(eff_overrides.keys()) - consumed_overrides):
            parts.append(f"VO:{k}={eff_overrides[k]}")

        # Hash the result
        content = "|".join(parts)
        return hashlib.sha256(content.encode('utf-8')).hexdigest()

    def _get_params_by_config_class(self, config_class: str, variant: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get parameters filtered by config_class, applying variant overrides"""
        from ..core.model.configuration_model import DEFAULT_VARIANT

        params = []
        eff_variant = variant or self.variant_name or DEFAULT_VARIANT
        eff_overrides = self._effective_variant_overrides(variant if variant is not None else self.variant_name)

        def _matches_active_variant(c: EcucContainerValue) -> bool:
            c_var = getattr(c, 'variant', None)
            if not c_var:
                return True
            return c_var == eff_variant

        def collect_from_container(container: EcucContainerValue, container_def: EcucContainerDef, path: str):
            if not _matches_active_variant(container):
                return
            for param_name in sorted(container_def.parameters.keys()):
                param_def = container_def.parameters[param_name]

                # When the definition omits config_class (a common omission in
                # vendor-supplied ARXML), do NOT silently guess PRE_COMPILE: that
                # would place LINK-TIME/POST-BUILD parameters into Cfg.h. Warn and
                # skip the parameter so it is not misclassified.
                param_config_class = getattr(param_def, 'config_class', None)
                if param_config_class is None:
                    logger.warning(
                        f"Parameter '{container.get_path()}.{param_name}' has no config_class; "
                        f"skipping to avoid misclassification."
                    )
                    continue
                if param_config_class == config_class:
                    param_path = f"{container.get_path()}.{param_name}"
                    short_path = f"{container.short_name}.{param_name}" if container.parent is None else None
                    if param_path in eff_overrides:
                        param_value = eff_overrides[param_path]
                    elif short_path and short_path in eff_overrides:
                        param_value = eff_overrides[short_path]
                    elif param_name in container.parameter_values:
                        param_value = container.parameter_values[param_name].value
                    else:
                        param_value = param_def.default_value

                    if param_value is not None:
                        # Format value for C output based on parameter type
                        formatted_value = self._format_param_value_for_c(param_value, param_def)
                        params.append((path, param_name, formatted_value))

            sub_container_map = {}
            for sub in container.sub_containers:
                base_name = sub.short_name.rsplit('_', 1)[0] if '_' in sub.short_name else sub.short_name
                sub_def = container_def.sub_containers.get(base_name)
                if sub_def:
                    if base_name not in sub_container_map:
                        sub_container_map[base_name] = (sub_def, [])
                    sub_container_map[base_name][1].append(sub)

            for base_name in sorted(sub_container_map.keys()):
                sub_def, instances = sub_container_map[base_name]
                for sub in sorted(instances, key=lambda x: x.short_name):
                    collect_from_container(sub, sub_def, f"{path}_{sub.short_name}")

        for container in sorted(self.configuration.containers, key=lambda x: x.short_name):
            base_name = container.short_name.rsplit('_', 1)[0] if '_' in container.short_name else container.short_name
            container_def = self.module_def.get_container_def(base_name)
            if container_def:
                collect_from_container(container, container_def, container.short_name)

        return params

    def _format_param_value_for_c(self, value: Any, param_def) -> str:
        """Format parameter value for C code output based on parameter type"""
        if value is None:
            return "0"

        # Handle boolean values
        if isinstance(value, bool):
            return "1" if value else "0"

        # Handle string values that might be booleans
        if isinstance(value, str):
            val_lower = value.lower()
            if val_lower in ('true', 'yes', 'on'):
                return "1"
            if val_lower in ('false', 'no', 'off'):
                return "0"

        # Handle enumeration parameters
        if param_def and param_def.param_type == EcucParameterType.ENUMERATION:
            if param_def.literals and isinstance(value, str):
                # Convert enum literal to its index
                try:
                    index = param_def.literals.index(value)
                    return str(index)
                except ValueError:
                    # Literal not found, return as-is (might be already an index)
                    pass

        # Handle integer values
        if isinstance(value, int):
            return str(value)

        # Handle float values
        if isinstance(value, float):
            return f"{value}f"

        # Default: return string representation
        return str(value)
        
    def _get_references(self, variant: Optional[str] = None) -> List[tuple]:
        """Collect all references from the configuration"""
        from ..core.model.configuration_model import DEFAULT_VARIANT

        refs = []
        eff_variant = variant or self.variant_name or DEFAULT_VARIANT
        eff_overrides = self._effective_variant_overrides(variant if variant is not None else self.variant_name)

        def collect_from_container(container: EcucContainerValue, path: str):
            c_var = getattr(container, 'variant', None)
            if c_var and c_var != eff_variant:
                return
            for ref_name in sorted(container.reference_values.keys()):
                ref_val = container.reference_values[ref_name]
                ref_path = f"{container.get_path()}.ref:{ref_name}"
                short_ref_path = f"{container.short_name}.ref:{ref_name}" if container.parent is None else None
                if ref_path in eff_overrides:
                    target = eff_overrides[ref_path]
                elif short_ref_path and short_ref_path in eff_overrides:
                    target = eff_overrides[short_ref_path]
                else:
                    target = ref_val.value_ref
                if target:
                    refs.append((path, ref_name, target))
            for sub in sorted(container.sub_containers, key=lambda x: x.short_name):
                collect_from_container(sub, f"{path}_{sub.short_name}")
        for container in sorted(self.configuration.containers, key=lambda x: x.short_name):
            collect_from_container(container, container.short_name)
        return refs

    def resolve_ref(self, ref_path: str) -> str:
        """Resolve a full ARXML path to a C identifier"""
        if not ref_path:
            return "NULL"
        stripped = strip_ecuc_prefixes(ref_path)
        parts = [p for p in stripped.strip('/').split('/') if p]
        if not parts:
            return "NULL"
        return "_".join(parts)

    def _get_enums(self) -> List[Dict[str, Any]]:
        """Extract all enumeration definitions from module definition"""
        from ..core.model.definition_model import EcucParameterType
        enums = []
        # Track seen enums by name and their literal sets for deduplication.
        seen_enums = {}   # short_name -> set(literals) of the first emitter
        seen_refs = set()  # definition_ref values already processed
        logger.debug(f"Extracting enums for module: {self.configuration.short_name}")

        def process_container_def(container_def):
            for param_name, param_def in container_def.parameters.items():
                if param_def.param_type == EcucParameterType.ENUMERATION:
                    literals = param_def.literals or []
                    literal_set = set(literals)

                    # A parameter is uniquely identified by its definition_ref
                    # (full EMF path). The same ref reached twice via different
                    # traversal is a genuine duplicate — skip silently.
                    ref = param_def.definition_ref
                    if ref and ref in seen_refs:
                        continue
                    if ref:
                        seen_refs.add(ref)

                    if param_def.short_name not in seen_enums:
                        seen_enums[param_def.short_name] = literal_set
                        enums.append({
                            'name': param_def.short_name,
                            'ref': param_def.definition_ref,
                            'literals': literals
                        })
                        logger.debug(f"Added enum: {param_def.short_name} with {len(literals)} literals")
                    else:
                        # Same short name on a DIFFERENT definition_ref. In EB
                        # Tresos this is legitimate: parameters are scoped by
                        # their container, so two unrelated containers may reuse
                        # an enum short name with different literal sets (e.g.
                        # Mcu's McuClockReferenceSelect for SYS/CPU vs CMU clocks).
                        # These definition-side enums are not emitted as C types,
                        # so keep the existing "first one wins" behaviour but do
                        # not raise a spurious warning.
                        if literal_set == seen_enums[param_def.short_name]:
                            logger.debug(f"Skipping identical duplicate enum: {param_def.short_name}")
                        else:
                            logger.debug(
                                f"Enum short name '{param_def.short_name}' reused in a "
                                f"different container with different literals; keeping first."
                            )
            
            for sub_def in container_def.sub_containers.values():
                process_container_def(sub_def)

        if self.module_def:
            logger.debug(f"Module definition found: {self.module_def.short_name}")
            for container_name, container_def in self.module_def.containers.items():
                process_container_def(container_def)
        else:
            logger.warning("No module definition available during enum extraction")
        
        logger.info(f"Extracted {len(enums)} unique enums from definition")
        return enums
