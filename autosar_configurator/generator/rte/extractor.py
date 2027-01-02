"""Cross-model synthesizer producing :class:`RteProjectModel` for Phase 1 generation."""

import copy
from dataclasses import dataclass, field
import logging
from pathlib import Path
import re
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

logger = logging.getLogger(__name__)

from ...core import project_paths
from ...core.model.configuration_model import normalize_config_variant
from ...core.model.ecuc_paths import strip_ecuc_prefixes
from .ib_parser import BswIbImplData, BswIbIndex, BswIbModuleData
from .model import (
    BswModuleSchmModel,
    ComGroupSignalBindingModel,
    ComRxCallbackModel,
    CounterTickMacroModel,
    EventTriggerTarget,
    ExclusiveAreaModel,
    LdComChannelModel,
    OsActivationScheduleModel,
    OsTaskScheduleModel,
    RteConstInitializerModel,
    RteGenerationReport,
    RteIocChannelModel,
    RteMeta,
    RtePbVariantModel,
    RteProjectModel,
    RteTransformerStepModel,
    RteTypeDefEntry,
    SchedulableEntityModel,
    SwcCalParamModel,
    SwcClientCallArgModel,
    SwcClientCallModel,
    SwcComponentModel,
    SwcDataEndpointModel,
    SwcIrvModel,
    SwcModePointModel,
    SwcPimModel,
    SwcQueueBufferModel,
    SwcSharedBufferModel,
    TaskCallEntry,
)
from .swc_parser import AssemblyConnectorData, SwcDataType, SwcSystemIndex, SwcTypeData, _norm_path

_STD_PRIMITIVE_TYPES = frozenset({
    "boolean",
    "uint8",
    "uint16",
    "uint32",
    "uint64",
    "sint8",
    "sint16",
    "sint32",
    "sint64",
    "float32",
    "float64",
    "Std_ReturnType",
    "void",
    "uint8_least",
    "uint16_least",
    "uint32_least",
    "sint8_least",
    "sint16_least",
    "sint32_least",
})

_VALID_EA_MECHANISMS = frozenset({
    "ALL_INTERRUPT_BLOCKING",
    "OS_INTERRUPT_BLOCKING",
    "OS_RESOURCE",
    "OS_SPINLOCK",
    "COOPERATIVE_RUNNABLE_PLACEMENT",
    "NONE",
    "CUSTOM",
})

_OS_HEADER_MECHANISMS = frozenset({
    "ALL_INTERRUPT_BLOCKING",
    "OS_INTERRUPT_BLOCKING",
    "OS_RESOURCE",
    "OS_SPINLOCK",
})


def _parse_version_triple(raw: Optional[str], default: Tuple[int, int, int]) -> Tuple[int, int, int]:
    if not raw:
        return default
    parts: List[int] = []
    for tok in str(raw).strip().split("."):
        tok = tok.strip()
        if tok.isdigit():
            parts.append(int(tok))
    while len(parts) < 3:
        parts.append(0)
    return parts[0], parts[1], parts[2]


def _parse_int(raw: Any, default: int) -> int:
    if raw is None:
        return default
    try:
        return int(str(raw).strip(), 0)
    except (ValueError, TypeError):
        return default


def _as_bool(raw: Any, default: bool = False) -> bool:
    if raw is None:
        return default
    if isinstance(raw, bool):
        return raw
    s = str(raw).strip().lower()
    if s in ("true", "1", "yes"):
        return True
    if s in ("false", "0", "no"):
        return False
    return default


def _ar_leaf(path: Optional[str]) -> Optional[str]:
    if not path:
        return None
    leaf = path.strip().rstrip("/").rsplit("/", 1)[-1]
    return leaf or None


def _c_ident(name: Optional[str]) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", name or "Unnamed")


@dataclass
class _PbVariantEvalSpec:
    """Internal per-variant criteria and overlay context for PB-S extraction."""

    name: str
    c_name: str
    index: int
    ar_path: str = ""
    source: str = "arxml"
    criteria_by_path: Dict[str, int] = field(default_factory=dict)
    criteria_by_name: Dict[str, int] = field(default_factory=dict)
    disabled_components: Set[str] = field(default_factory=set)
    disabled_runnables: Set[str] = field(default_factory=set)
    resolved: bool = True


def _matches_pb_conditions(
    conditions: Sequence[Tuple[str, int]],
    pb_spec: Optional[_PbVariantEvalSpec],
) -> bool:
    if not conditions or pb_spec is None:
        return True
    for crit_ref, req_val in conditions:
        norm_c = _norm_path(crit_ref)
        cleaf = _ar_leaf(norm_c) or ""
        if norm_c in pb_spec.criteria_by_path:
            actual = pb_spec.criteria_by_path[norm_c]
        elif cleaf in pb_spec.criteria_by_name:
            actual = pb_spec.criteria_by_name[cleaf]
        else:
            return False
        if actual != req_val:
            return False
    return True


class RteModelExtractor:
    """Synthesizes Phase 1 RTE/SchM generation IR from a :class:`WorkspaceProject`."""

    @classmethod
    def extract(
        cls,
        project: Any,
        *,
        ib_index: Optional[BswIbIndex] = None,
        swc_index: Optional[SwcSystemIndex] = None,
    ) -> Tuple[Optional[RteProjectModel], RteGenerationReport]:
        """Extract :class:`RteProjectModel` and diagnostics from ``project``."""
        report = RteGenerationReport()
        if project is None:
            report.errors.append("未提供工程对象，无法提取 RTE/SchM 模型")
            return None, report

        managers = getattr(project, "module_managers", {}) or {}
        rte_mgr = managers.get("Rte")
        if rte_mgr is None or rte_mgr.configuration is None:
            report.errors.append("当前工程未加载 Rte 模块或其配置为空")
            return None, report

        meta = cls._extract_rte_meta(project, rte_mgr.configuration)
        os_cores, os_apps = cls._extract_os_entities(managers.get("Os"))
        resolved_ib = ib_index if ib_index is not None else cls._load_ib_index(project)
        resolved_swc = swc_index if swc_index is not None else cls._load_swc_index(project)
        memmap_mods = cls._collect_memmap_modules(managers.get("MemMap"))

        bsw_modules: List[BswModuleSchmModel] = []
        seen_api_names: Set[str] = set()

        for container in getattr(rte_mgr.configuration, "containers", []) or []:
            if _ar_leaf(getattr(container, "definition_ref", None)) != "RteBswModuleInstance":
                continue

            cfg_ref_val = container.reference_values.get("RteBswModuleConfigurationRef")
            cfg_ref = cfg_ref_val.value_ref if cfg_ref_val else None
            target_mod = cls._resolve_target_module_name(cfg_ref, container.short_name)
            if not target_mod or target_mod == "Rte":
                continue

            # An ECUC alias can select a second implementation of a loaded
            # module. Resolve the exact implementation, never a name prefix.
            alternate = None
            if target_mod not in managers:
                alternate = cls._alternate_package(project, container, target_mod)
                if alternate is not None:
                    target_mod = alternate.manifest.module

            if target_mod not in managers or managers[target_mod].configuration is None:
                msg = f"跳过未加载模块 '{target_mod}' 的 SchM 头文件生成（RteBswModuleInstance/{container.short_name}）"
                report.skipped_modules.append((target_mod, "模块尚未加载到当前工程"))
                report.warnings.append(msg)
                continue

            if cls._is_inactive_autoload_module(project, target_mod, container):
                msg = (
                    f"跳过导入补载占位模块 '{target_mod}' 的 SchM 头文件生成"
                    f"（RteBswModuleInstance/{container.short_name} 未在活跃 ECU 配置中启用）"
                )
                report.skipped_modules.append((target_mod, "模块为导入补载占位，未在活跃 ECU 配置中启用"))
                report.warnings.append(msg)
                continue

            mod_model = cls._build_bsw_module_model(
                project=project,
                container=container,
                target_mod=target_mod,
                ib_index=resolved_ib,
                memmap_mods=memmap_mods,
                report=report,
                package=alternate,
            )
            if mod_model.api_name in seen_api_names:
                report.warnings.append(
                    f"检测到重复的 SchM API 名称 '{mod_model.api_name}'（容器 '{container.short_name}'），已忽略重复实例"
                )
                continue
            seen_api_names.add(mod_model.api_name)
            bsw_modules.append(mod_model)

        # Auto-discover function-mode SchM declarations for MCAL/integration modules not listed as RteBswModuleInstance
        # An SDK can ship IB stubs for every supported peripheral. Only projects
        # without an active module list use the stub itself as registration.
        use_ib_registration = not getattr(project, "module_entries", None)
        reg_ib_mods = getattr(resolved_ib, "registered_ib_modules", set()) or set()
        for mod_name in sorted(resolved_ib.by_module_name.keys()):
            if not mod_name or mod_name == "Rte" or mod_name in seen_api_names:
                continue
            cands = resolved_ib.by_module_name.get(mod_name) or []
            ib_data = next(
                (c for c in cands if getattr(c, "default_generate_function", False)),
                None,
            )
            if ib_data is None:
                continue
            if not (ib_data.exclusive_areas or ib_data.schedulable_entities):
                continue
            provenance = (getattr(project, "module_provenance", None) or {}).get(mod_name)
            has_loaded_cfg = (
                mod_name in managers
                and managers[mod_name].configuration is not None
                and not (
                    isinstance(provenance, dict)
                    and provenance.get("origin") == "davinci-import-autoload"
                    and not getattr(managers[mod_name].configuration, "is_modified", False)
                )
            )
            is_registered = use_ib_registration and mod_name in reg_ib_mods
            from_integ = bool(getattr(ib_data, "from_integration_header", False))
            integration_order = getattr(ib_data, "integration_order", 0)
            if not (has_loaded_cfg or is_registered or from_integ or integration_order):
                continue
            entities = [
                SchedulableEntityModel(short_name=entity_sn, entry_name=entry_name)
                for entity_sn, entry_name in sorted(ib_data.schedulable_entities, key=lambda x: x[1])
            ]
            area_names = list(dict.fromkeys(ib_data.exclusive_areas))
            eas = [
                ExclusiveAreaModel(short_name=ea_name, generate_function=True)
                for ea_name in (area_names if integration_order else sorted(area_names))
            ]
            mm_hdr = (
                f"{mod_name}_MemMap.h"
                if (mod_name in managers or mod_name in memmap_mods)
                else "MemMap.h"
            )
            seen_api_names.add(mod_name)
            bsw_modules.append(
                BswModuleSchmModel(
                    module_name=mod_name,
                    api_name=mod_name,
                    integration_order=integration_order,
                    upper_prefix=mod_name.upper(),
                    memmap_header=mm_hdr,
                    schedulable_entities=entities,
                    exclusive_areas=eas,
                    requires_os_header=False,
                )
            )

        bsw_modules.sort(key=lambda m: m.api_name)

        is_pb_active, pb_specs = cls._resolve_pb_variants(
            project=project,
            rte_cfg=rte_mgr.configuration,
            managers=managers,
            swc_index=resolved_swc,
            report=report,
        )

        if is_pb_active and pb_specs:
            per_variant_results: List[Tuple[_PbVariantEvalSpec, Tuple[Any, ...]]] = []
            for spec in pb_specs:
                v_report = RteGenerationReport()
                v_meta = copy.copy(meta)
                res = cls._extract_phase23_entities(
                    project=project,
                    rte_cfg=rte_mgr.configuration,
                    managers=managers,
                    bsw_modules=bsw_modules,
                    ib_index=resolved_ib,
                    swc_index=resolved_swc,
                    os_apps=os_apps,
                    memmap_mods=memmap_mods,
                    meta=v_meta,
                    report=v_report,
                    pb_spec=spec,
                )
                per_variant_results.append((spec, (res, v_report)))
            (
                swc_components,
                task_schedules,
                os_activations,
                rte_type_defs,
                shared_buffers,
                queue_buffers,
                com_rx_callbacks,
                const_initializers,
                counter_tick_macros,
                ioc_channels,
                ldcom_channels,
                has_transformers,
                pb_variant_models,
            ) = cls._merge_pb_variant_models(per_variant_results, report=report)
        else:
            pb_variant_models = []
            (
                swc_components,
                task_schedules,
                os_activations,
                rte_type_defs,
                shared_buffers,
                queue_buffers,
                com_rx_callbacks,
                const_initializers,
                counter_tick_macros,
                ioc_channels,
                ldcom_channels,
                has_transformers,
            ) = cls._extract_phase23_entities(
                project=project,
                rte_cfg=rte_mgr.configuration,
                managers=managers,
                bsw_modules=bsw_modules,
                ib_index=resolved_ib,
                swc_index=resolved_swc,
                os_apps=os_apps,
                memmap_mods=memmap_mods,
                meta=meta,
                report=report,
            )

        model = RteProjectModel(
            meta=meta,
            bsw_modules=bsw_modules,
            os_cores=os_cores,
            os_applications=os_apps,
            has_com=("Com" in managers and managers["Com"].configuration is not None),
            swc_components=swc_components,
            task_schedules=task_schedules,
            os_activations=os_activations,
            rte_type_defs=rte_type_defs,
            shared_buffers=shared_buffers,
            queue_buffers=queue_buffers,
            com_rx_callbacks=com_rx_callbacks,
            const_initializers=const_initializers,
            counter_tick_macros=counter_tick_macros,
            ioc_channels=ioc_channels,
            has_ldcom=("LdCom" in managers and managers["LdCom"].configuration is not None) or bool(ldcom_channels),
            has_transformers=has_transformers,
            ldcom_channels=ldcom_channels,
            is_postbuild_selectable=bool(is_pb_active and pb_variant_models),
            pb_variants=pb_variant_models,
        )
        return model, report

    @staticmethod
    def _resolve_target_module_name(cfg_ref: Optional[str], fallback: str) -> str:
        if cfg_ref:
            stripped = strip_ecuc_prefixes(cfg_ref).strip("/")
            if stripped:
                return stripped.split("/", 1)[0]
        return fallback

    @staticmethod
    def _extract_rte_meta(project: Any, rte_cfg: Any) -> RteMeta:
        impl: Dict[str, Any] = {}
        packages = getattr(project, "packages", {}) or {}
        rte_pkg = packages.get("Rte")
        if rte_pkg is not None:
            try:
                impl = rte_pkg.read_impl_metadata() or {}
            except Exception:
                impl = {}

        sw_maj, sw_min, sw_pat = _parse_version_triple(impl.get("sw_version"), (4, 0, 0))
        ar_maj, ar_min, ar_pat = _parse_version_triple(impl.get("ar_release_version"), (4, 2, 2))
        vendor_id = _parse_int(impl.get("vendor_id"), 30)

        enable_multi_core = False
        enable_mem_prot = False
        disable_init_mem = False
        dev_error_detect = False
        enforce_ioc = False
        enforce_queued_ioc = False
        ioc_return_value = "RTE_IOC"
        for c in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(c, "definition_ref", None)) != "RteGeneration":
                continue
            pvals = c.parameter_values
            if "RteEnableMultiCore" in pvals:
                enable_multi_core = _as_bool(pvals["RteEnableMultiCore"].value, False)
            if "RteEnableMemoryProtection" in pvals:
                enable_mem_prot = _as_bool(pvals["RteEnableMemoryProtection"].value, False)
            if "RteDisableRteInitMemory" in pvals:
                disable_init_mem = _as_bool(pvals["RteDisableRteInitMemory"].value, False)
            if "RteDevErrorDetect" in pvals:
                dev_error_detect = _as_bool(pvals["RteDevErrorDetect"].value, False)
            if "RteEnforceIoc" in pvals:
                enforce_ioc = _as_bool(pvals["RteEnforceIoc"].value, False)
            if "RteEnforceQueuedIoc" in pvals:
                enforce_queued_ioc = _as_bool(pvals["RteEnforceQueuedIoc"].value, False)
            if "RteIocInteractionReturnValue" in pvals and pvals["RteIocInteractionReturnValue"].value is not None:
                raw_ret = str(pvals["RteIocInteractionReturnValue"].value).strip().upper()
                if raw_ret in ("RTE_IOC", "RTE_COM"):
                    ioc_return_value = raw_ret
            break

        return RteMeta(
            sw_major=sw_maj,
            sw_minor=sw_min,
            sw_patch=sw_pat,
            vendor_id=vendor_id,
            module_id=2,
            ar_major=ar_maj,
            ar_minor=ar_min,
            ar_patch=ar_pat,
            enable_multi_core=enable_multi_core,
            enable_memory_protection=enable_mem_prot,
            disable_rte_init_memory=disable_init_mem,
            dev_error_detect=dev_error_detect,
            enforce_ioc=enforce_ioc,
            enforce_queued_ioc=enforce_queued_ioc,
            ioc_return_value=ioc_return_value,
        )

    @staticmethod
    def _extract_os_entities(os_mgr: Any) -> Tuple[List[str], List[str]]:
        if os_mgr is None or getattr(os_mgr, "configuration", None) is None:
            return [], []
        core_raw: List[str] = []
        apps: List[str] = []
        for c in getattr(os_mgr.configuration, "containers", []) or []:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "OsCore":
                core_raw.append(c.short_name)
            elif leaf == "OsApplication":
                apps.append(c.short_name)

        cores: List[str] = []
        for idx, name in enumerate(sorted(core_raw)):
            suffix = name[2:] if name.startswith("OsCore") else f"Core{idx}"
            if suffix and suffix not in cores:
                cores.append(suffix)
        return cores, sorted(set(apps))

    @staticmethod
    def _load_ib_index(project: Any) -> BswIbIndex:
        if getattr(project, "path", None) is None:
            return BswIbIndex()
        try:
            system_dir = project_paths.resolve(project, "system")
        except Exception:
            return BswIbIndex()
        extra_dirs: List[Path] = []
        try:
            integ_dir = project_paths.resolve(project, "integration")
            if Path(integ_dir).is_dir():
                extra_dirs.append(Path(integ_dir))
        except Exception:
            pass
        if not Path(system_dir).is_dir() and not extra_dirs:
            return BswIbIndex()
        if extra_dirs:
            return BswIbIndex.load_directory(Path(system_dir), extra_dirs=extra_dirs)
        return BswIbIndex.load_directory(Path(system_dir))

    @staticmethod
    def _collect_memmap_modules(memmap_mgr: Any) -> Set[str]:
        mods: Set[str] = set()
        if memmap_mgr is None or getattr(memmap_mgr, "configuration", None) is None:
            return mods

        def _scan_text(val: Any) -> None:
            if not val:
                return
            text = str(val).strip()
            for part in text.replace("\\", "/").split("/"):
                if not part:
                    continue
                if part.endswith("_MemMap"):
                    mods.add(part[:-7])
                elif part.endswith("MemMap.h") and len(part) > 9:
                    mods.add(part[:-9])
                elif part.endswith("_ib_bswmd"):
                    mods.add(part[:-9])
                elif part.endswith("_Impl"):
                    mods.add(part[:-5])

        def _walk_container(c: Any) -> None:
            _scan_text(c.short_name)
            if c.short_name and not c.short_name.startswith("MemMap"):
                mods.add(c.short_name)
            for p in getattr(c, "parameter_values", {}).values():
                _scan_text(getattr(p, "value", None))
            for plist in getattr(c, "multi_parameter_values", {}).values():
                for p in plist:
                    _scan_text(getattr(p, "value", None))
            for r in getattr(c, "reference_values", {}).values():
                _scan_text(getattr(r, "value_ref", None))
            for rlist in getattr(c, "multi_reference_values", {}).values():
                for r in rlist:
                    _scan_text(getattr(r, "value_ref", None))
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_container(sub)

        for top in getattr(memmap_mgr.configuration, "containers", []) or []:
            _walk_container(top)
        return mods

    @staticmethod
    def _is_inactive_autoload_module(project: Any, target_mod: str, container: Any) -> bool:
        """Return True when ``target_mod`` is an unmodified autoload placeholder with no active RTE mappings."""
        provenance = (getattr(project, "module_provenance", None) or {}).get(target_mod)
        if not isinstance(provenance, dict) or provenance.get("origin") != "davinci-import-autoload":
            return False
        mgr = (getattr(project, "module_managers", None) or {}).get(target_mod)
        cfg = getattr(mgr, "configuration", None) if mgr is not None else None
        if cfg is not None and getattr(cfg, "is_modified", False):
            return False
        if getattr(container, "sub_containers", None):
            return False
        return True

    @staticmethod
    def _collect_memmap_managed_swcs(memmap_mgr: Any) -> Set[str]:
        """Return SWC type names whose MemMap headers are owned by the MemMap module."""
        swcs: Set[str] = set()
        if memmap_mgr is None or getattr(memmap_mgr, "configuration", None) is None:
            return swcs
        for c in getattr(memmap_mgr.configuration, "containers", []) or []:
            sn = (getattr(c, "short_name", None) or "").strip()
            if sn.startswith("SWC_") and len(sn) > 4:
                swcs.add(sn[4:])
            elif _ar_leaf(getattr(c, "definition_ref", None)) == "MemMapModule" and sn.endswith("_MemMap") and len(sn) > 7:
                swcs.add(sn[:-7])
        return swcs

    @classmethod
    def _resolve_ib_data(
        cls,
        *,
        container: Any,
        target_mod: str,
        api_name: str,
        impl_data: Optional[BswIbImplData],
        ib_index: BswIbIndex,
    ) -> Optional[BswIbModuleData]:
        # 1. Exact EA reference in RteBswExclusiveAreaImpl
        for sub in getattr(container, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswExclusiveAreaImpl":
                continue
            ref_v = sub.reference_values.get("RteBswExclusiveAreaRef")
            if ref_v and ref_v.value_ref:
                hit = ib_index.by_ea_path.get(ref_v.value_ref.strip().rstrip("/"))
                if hit is not None:
                    return hit

        # 2. Exact Event reference in RteBswEventToTaskMapping
        for sub in getattr(container, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswEventToTaskMapping":
                continue
            ref_v = sub.reference_values.get("RteBswEventRef")
            if ref_v and ref_v.value_ref:
                hit = ib_index.by_event_path.get(ref_v.value_ref.strip().rstrip("/"))
                if hit is not None:
                    return hit

        # 3. BSW-IMPLEMENTATION BEHAVIOR-REF
        if impl_data is not None and impl_data.behavior_ref:
            hit = ib_index.by_behavior_path.get(impl_data.behavior_ref.strip().rstrip("/"))
            if hit is not None:
                return hit

        # 4. Module short name fallback (preferring API-name-matched file)
        candidates = ib_index.by_module_name.get(target_mod, [])
        if not candidates:
            return None
        for cand in candidates:
            if api_name != target_mod and api_name in cand.source_file:
                return cand
        for cand in candidates:
            if cand.schedulable_entities or cand.exclusive_areas:
                return cand
        return candidates[0]

    @staticmethod
    def _alternate_package(project: Any, container: Any, alias: str) -> Optional[Any]:
        from ...core.packages import PackageError, load_manifest
        from ...core.packages.package import ModulePackage

        ref = container.reference_values.get("RteBswImplementationRef")
        path = (ref.value_ref if ref else "") or ""
        parts = path.rstrip("/").split("/")
        if len(parts) < 3 or not re.fullmatch(r"\w+", parts[-2]):
            return None
        module = parts[-1].removesuffix("_Impl")
        loaded = (getattr(project, "packages", None) or {}).get(module)
        if not getattr(loaded, "root", None):
            return None
        folder = Path(loaded.root).parent / parts[-2]
        if not (folder / "module.json").is_file():
            return None
        try:
            manifest = load_manifest(folder)
            if manifest.module != module or manifest.implementation_path != path:
                return None
            package = ModulePackage(folder, manifest)
            impl = package.read_impl_metadata() or {}
        except (OSError, ValueError, PackageError):
            return None
        infix = impl.get("vendor_api_infix")
        if infix and alias in (f"{module}_{infix}", f"{module}_{impl.get('vendor_id')}_{infix}"):
            return package
        return None

    @classmethod
    def _build_bsw_module_model(
        cls,
        *,
        project: Any,
        container: Any,
        target_mod: str,
        ib_index: BswIbIndex,
        memmap_mods: Set[str],
        report: RteGenerationReport,
        package: Optional[Any] = None,
    ) -> BswModuleSchmModel:
        pkg = package or (getattr(project, "packages", {}) or {}).get(target_mod)
        pkg_impl: Dict[str, Any] = {}
        if pkg is not None:
            try:
                pkg_impl = pkg.read_impl_metadata() or {}
            except Exception:
                pkg_impl = {}

        impl_ref_v = container.reference_values.get("RteBswImplementationRef")
        impl_ref = impl_ref_v.value_ref.strip().rstrip("/") if impl_ref_v and impl_ref_v.value_ref else None
        ib_impl = ib_index.impls_by_path.get(impl_ref) if impl_ref else None
        if ib_impl is None and pkg_impl.get("ar_path"):
            ib_impl = ib_index.impls_by_path.get(str(pkg_impl["ar_path"]).strip().rstrip("/"))

        vendor_id = pkg_impl.get("vendor_id") or (ib_impl.vendor_id if ib_impl else None)
        vendor_infix = pkg_impl.get("vendor_api_infix") or (ib_impl.vendor_api_infix if ib_impl else None)
        if vendor_infix and vendor_id:
            api_name = f"{target_mod}_{str(vendor_id).strip()}_{str(vendor_infix).strip()}"
        else:
            api_name = target_mod
        upper_prefix = api_name.upper()

        ib_data = cls._resolve_ib_data(
            container=container,
            target_mod=target_mod,
            api_name=api_name,
            impl_data=ib_impl,
            ib_index=ib_index,
        )

        entities: List[SchedulableEntityModel] = []
        if ib_data is not None:
            for entity_sn, entry_name in sorted(ib_data.schedulable_entities, key=lambda x: x[1]):
                entities.append(SchedulableEntityModel(short_name=entity_sn, entry_name=entry_name))

        # Merge ExclusiveAreas from IB definition and Rte ECUC RteBswExclusiveAreaImpl
        configured_eas: Dict[str, ExclusiveAreaModel] = {}
        for sub in getattr(container, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswExclusiveAreaImpl":
                continue
            ea_ref_v = sub.reference_values.get("RteBswExclusiveAreaRef")
            ea_name = _ar_leaf(ea_ref_v.value_ref if ea_ref_v else None) or sub.short_name
            mech_p = sub.parameter_values.get("RteExclusiveAreaImplMechanism")
            mech = str(mech_p.value).strip() if mech_p and mech_p.value is not None else "ALL_INTERRUPT_BLOCKING"
            if mech not in _VALID_EA_MECHANISMS:
                report.errors.append(
                    f"模块 '{api_name}' ExclusiveArea '{ea_name}' 使用了未知机制 '{mech}'"
                )
            gen_fn_p = sub.parameter_values.get("RteExclusiveAreaGenerateFunction")
            gen_fn = _as_bool(gen_fn_p.value if gen_fn_p else None, False)
            res_v = sub.reference_values.get("RteBswExclusiveAreaOsResourceRef")
            spin_v = sub.reference_values.get("RteBswExclusiveAreaOsSpinlockRef")
            os_res = _ar_leaf(res_v.value_ref if res_v else None)
            os_spin = _ar_leaf(spin_v.value_ref if spin_v else None)

            if mech == "OS_RESOURCE" and not os_res:
                report.errors.append(
                    f"模块 '{api_name}' ExclusiveArea '{ea_name}' 机制为 OS_RESOURCE，但缺少 RteBswExclusiveAreaOsResourceRef"
                )
            if mech == "OS_SPINLOCK" and not os_spin:
                report.errors.append(
                    f"模块 '{api_name}' ExclusiveArea '{ea_name}' 机制为 OS_SPINLOCK，但缺少 RteBswExclusiveAreaOsSpinlockRef"
                )

            configured_eas[ea_name] = ExclusiveAreaModel(
                short_name=ea_name,
                mechanism=mech,
                os_resource=os_res,
                os_spinlock=os_spin,
                generate_function=gen_fn,
            )

        default_gen_fn = bool(getattr(ib_data, "default_generate_function", False)) if ib_data is not None else False
        ib_ea_names = list(ib_data.exclusive_areas) if ib_data is not None else []
        all_ea_names = sorted(set(configured_eas.keys()) | set(ib_ea_names))
        exclusive_areas: List[ExclusiveAreaModel] = []
        for ea_name in all_ea_names:
            if ea_name in configured_eas:
                exclusive_areas.append(configured_eas[ea_name])
            elif default_gen_fn:
                exclusive_areas.append(ExclusiveAreaModel(short_name=ea_name, generate_function=True))
            else:
                report.warnings.append(
                    f"模块 '{api_name}' ExclusiveArea '{ea_name}' 仅在 InternalBehavior 中声明，"
                    f"未在 Rte ECUC 配置 RteBswExclusiveAreaImpl，已按默认 ALL_INTERRUPT_BLOCKING 生成"
                )
                exclusive_areas.append(ExclusiveAreaModel(short_name=ea_name))

        requires_os_header = any(
            not ea.generate_function and ea.mechanism in _OS_HEADER_MECHANISMS
            for ea in exclusive_areas
        )

        # 3-tier MemMap header resolution
        explicit_artifact: Optional[str] = ib_impl.memmap_artifact_header if ib_impl else None
        if not explicit_artifact:
            for art in pkg_impl.get("required_artifacts", []) or []:
                if not isinstance(art, dict):
                    continue
                lbl = (art.get("short_label") or "").strip()
                cat = (art.get("category") or "").strip().upper()
                if lbl and (cat == "MEMMAP" or lbl.endswith("MemMap.h")):
                    explicit_artifact = lbl
                    break

        ar_rel_ver = pkg_impl.get("ar_release_version") or (ib_impl.ar_release_version if ib_impl else None)
        ar_triple = _parse_version_triple(ar_rel_ver, (0, 0, 0))
        pkg_mem_count = len(pkg_impl.get("memory_sections", []) or [])
        ib_mem_count = ib_impl.memory_section_count if ib_impl else 0

        if explicit_artifact:
            memmap_header = explicit_artifact
        elif (
            pkg_mem_count > 0
            or ib_mem_count > 0
            or target_mod in memmap_mods
            or api_name in memmap_mods
            or ar_triple >= (4, 3, 0)
        ):
            memmap_header = f"{api_name}_MemMap.h"
        else:
            memmap_header = "MemMap.h"

        # An implementation selected through a second package has its own
        # configuration. Never borrow the primary provider's variant.
        manager = (getattr(project, "module_managers", None) or {}).get(target_mod)
        config = getattr(manager, "configuration", None) if package is None else None
        return BswModuleSchmModel(
            module_name=target_mod,
            implementation_ref=impl_ref or "",
            configuration_variant=getattr(config, "implementation_config_variant", "") or "",
            api_name=api_name,
            upper_prefix=upper_prefix,
            memmap_header=memmap_header,
            schedulable_entities=entities,
            exclusive_areas=exclusive_areas,
            requires_os_header=requires_os_header,
        )

    # ------------------------------------------------------------------
    # Phase 2/3 SWC, Data Mapping, Service Connector & OsTask Extraction
    # ------------------------------------------------------------------

    @staticmethod
    def _load_swc_index(project: Any) -> SwcSystemIndex:
        if getattr(project, "path", None) is None:
            return SwcSystemIndex()
        try:
            system_dir = project_paths.resolve(project, "system")
        except Exception:
            return SwcSystemIndex()
        if not Path(system_dir).is_dir():
            return SwcSystemIndex()
        return SwcSystemIndex.load_directory(Path(system_dir))

    @staticmethod
    def _core_num(name: Optional[str], default: int = 0) -> int:
        if not name:
            return default
        m = re.search(r"(\d+)$", str(name).strip())
        return int(m.group(1)) if m else default

    @staticmethod
    def _collect_alarm_counters(os_mgr: Any, events: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        """Map OsAlarm short_name -> OsAlarmCounterRef short_name."""
        alarm_to_counter: Dict[str, str] = {}
        if os_mgr is None or getattr(os_mgr, "configuration", None) is None:
            return alarm_to_counter

        def _walk(c: Any) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "OsAlarm":
                cref = getattr(c, "reference_values", {}).get("OsAlarmCounterRef")
                cname = _ar_leaf(cref.value_ref if cref else None)
                if c.short_name and cname:
                    alarm_to_counter[c.short_name] = cname
                if events is not None:
                    for action in getattr(c, "sub_containers", []):
                        for event in getattr(action, "sub_containers", []):
                            ref = event.reference_values.get("OsAlarmSetEventRef")
                            if ref and ref.value_ref:
                                events[c.short_name] = _ar_leaf(ref.value_ref)
            for sub in getattr(c, "sub_containers", []) or []:
                _walk(sub)

        for top in getattr(os_mgr.configuration, "containers", []) or []:
            _walk(top)
        return alarm_to_counter

    @classmethod
    def _collect_os_partition_info(
        cls,
        os_mgr: Any,
        os_apps: List[str],
    ) -> Tuple[
        Dict[str, Dict[str, Any]],
        Dict[str, str],
        Dict[str, int],
        Dict[str, str],
        Dict[str, str],
        str,
    ]:
        """Extract OsTask metadata and OsApplication -> Core/Task/Alarm/ScheduleTable partitioning."""
        task_meta: Dict[str, Dict[str, Any]] = {}
        task_to_app: Dict[str, str] = {}
        app_to_core: Dict[str, int] = {}
        alarm_to_app: Dict[str, str] = {}
        schtbl_to_app: Dict[str, str] = {}
        default_app = os_apps[0] if os_apps else "SystemApplication_OsCore0"

        if os_mgr is None or getattr(os_mgr, "configuration", None) is None:
            if default_app:
                app_to_core[default_app] = 0
            return task_meta, task_to_app, app_to_core, alarm_to_app, schtbl_to_app, default_app

        def _all_refs(c: Any, ref_name: str) -> List[str]:
            out: List[str] = []
            single = getattr(c, "reference_values", {}).get(ref_name)
            if single and single.value_ref:
                out.append(single.value_ref)
            for rv in getattr(c, "multi_reference_values", {}).get(ref_name, []) or []:
                if rv.value_ref:
                    out.append(rv.value_ref)
            return out

        def _walk(c: Any) -> None:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "OsTask":
                prio_p = c.parameter_values.get("OsTaskPriority")
                type_p = c.parameter_values.get("OsTaskType")
                ev_refs = [_ar_leaf(r) for r in _all_refs(c, "OsTaskEventRef") if _ar_leaf(r)]
                name_low = c.short_name.lower()
                is_init = ("init" in name_low) and ("idle" not in name_low)
                task_meta[c.short_name] = {
                    "priority": _parse_int(prio_p.value if prio_p else None, 0),
                    "task_type": str(type_p.value).strip().upper() if type_p and type_p.value else (
                        "EXTENDED" if ev_refs else "BASIC"
                    ),
                    "events": ev_refs,
                    "is_init": is_init,
                }
            elif leaf == "OsApplication":
                core_refs = _all_refs(c, "OsApplicationCoreRef")
                core_id = cls._core_num(_ar_leaf(core_refs[0]) if core_refs else c.short_name, 0)
                app_to_core[c.short_name] = core_id
                for tref in _all_refs(c, "OsAppTaskRef"):
                    tname = _ar_leaf(tref)
                    if tname:
                        task_to_app[tname] = c.short_name
                for aref in _all_refs(c, "OsAppAlarmRef"):
                    aname = _ar_leaf(aref)
                    if aname:
                        alarm_to_app[aname] = c.short_name
                for sref in _all_refs(c, "OsAppScheduleTableRef"):
                    sname = _ar_leaf(sref)
                    if sname:
                        schtbl_to_app[sname] = c.short_name

            for sub in getattr(c, "sub_containers", []) or []:
                _walk(sub)

        for top in getattr(os_mgr.configuration, "containers", []) or []:
            _walk(top)

        if default_app and default_app not in app_to_core:
            app_to_core[default_app] = 0
        return task_meta, task_to_app, app_to_core, alarm_to_app, schtbl_to_app, default_app

    @staticmethod
    def _collect_os_app_protection(os_mgr: Any) -> Dict[str, Tuple[bool, bool]]:
        """Return ``OsApplication -> (os_trusted, trusted_with_protection)`` mapping."""
        app_prot: Dict[str, Tuple[bool, bool]] = {}
        if os_mgr is None or getattr(os_mgr, "configuration", None) is None:
            return app_prot

        def _walk(c: Any) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "OsApplication":
                tp = getattr(c, "parameter_values", {}).get("OsTrusted")
                pp = getattr(c, "parameter_values", {}).get("OsTrustedApplicationWithProtection")
                trusted = _as_bool(tp.value if tp else None, True)
                with_prot = _as_bool(pp.value if pp else None, False)
                app_prot[c.short_name] = (trusted, with_prot)
            for sub in getattr(c, "sub_containers", []) or []:
                _walk(sub)

        for top in getattr(os_mgr.configuration, "containers", []) or []:
            _walk(top)
        return app_prot

    @staticmethod
    def _collect_os_ioc_channels(os_mgr: Any) -> Dict[str, Dict[str, Any]]:
        """Collect configured ``Os/OsIoc/OsIocCommunication`` channels for matching & diagnostics."""
        channels: Dict[str, Dict[str, Any]] = {}
        if os_mgr is None or getattr(os_mgr, "configuration", None) is None:
            return channels

        def _walk(c: Any) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "OsIocCommunication":
                pvals = getattr(c, "parameter_values", {})
                rvals = getattr(c, "reference_values", {})
                buf_p = pvals.get("OsIocBufferLength")
                buf_len = _parse_int(buf_p.value if buf_p else None, 0)
                sp_r = rvals.get("OsIocSpinlock")
                spinlock = _ar_leaf(sp_r.value_ref) if sp_r and sp_r.value_ref else None
                sender_apps: List[str] = []
                sender_ids: List[Optional[int]] = []
                receiver_apps: List[str] = []
                receiver_pull_cbs: List[str] = []
                data_type_ref = ""
                data_type_name = ""

                for sub in getattr(c, "sub_containers", []) or []:
                    sleaf = _ar_leaf(getattr(sub, "definition_ref", None))
                    spvals = getattr(sub, "parameter_values", {})
                    srvals = getattr(sub, "reference_values", {})
                    if sleaf == "OsIocSenderProperties":
                        aref = srvals.get("OsIocSendingOsApplicationRef")
                        app_n = _ar_leaf(aref.value_ref) if aref and aref.value_ref else ""
                        if app_n:
                            sender_apps.append(app_n)
                        sid_p = spvals.get("OsIocSenderId")
                        sender_ids.append(_parse_int(sid_p.value, None) if sid_p and sid_p.value is not None else None)
                    elif sleaf == "OsIocReceiverProperties":
                        aref = srvals.get("OsIocReceivingOsApplicationRef")
                        app_n = _ar_leaf(aref.value_ref) if aref and aref.value_ref else ""
                        if app_n:
                            receiver_apps.append(app_n)
                        cb_p = spvals.get("OsIocReceiverPullCB")
                        if cb_p is not None and cb_p.value is not None:
                            cb_txt = str(cb_p.value).strip()
                            if cb_txt:
                                receiver_pull_cbs.append(cb_txt)
                    elif sleaf == "OsIocDataProperties":
                        dt_r = srvals.get("OsIocDataTypeRef")
                        if dt_r and dt_r.value_ref and not data_type_ref:
                            data_type_ref = dt_r.value_ref.strip().rstrip("/")
                        dt_p = spvals.get("OsIocDataType")
                        dt_txt = str(dt_p.value).strip() if (dt_p is not None and dt_p.value is not None) else ""
                        if not data_type_name:
                            data_type_name = _ar_leaf(data_type_ref) or dt_txt

                channels[c.short_name] = {
                    "short_name": c.short_name,
                    "buffer_length": buf_len,
                    "spinlock": spinlock,
                    "sender_apps": sender_apps,
                    "sender_ids": sender_ids,
                    "receiver_apps": receiver_apps,
                    "receiver_pull_cbs": receiver_pull_cbs,
                    "data_type_ref": data_type_ref,
                    "data_type_name": data_type_name,
                }
            for sub in getattr(c, "sub_containers", []) or []:
                _walk(sub)

        for top in getattr(os_mgr.configuration, "containers", []) or []:
            _walk(top)
        return channels

    @staticmethod
    def _param_int(c: Any, name: str) -> Optional[int]:
        p = (getattr(c, "parameter_values", {}) or {}).get(name)
        if p is None or p.value is None:
            return None
        try:
            return int(str(p.value).strip(), 0)
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _param_str(c: Any, name: str) -> str:
        p = (getattr(c, "parameter_values", {}) or {}).get(name)
        if p is None or p.value is None:
            return ""
        return str(p.value).strip()

    @staticmethod
    def collect_com_signal_catalog(
        com_mgr: Any,
        swc_index: SwcSystemIndex,
    ) -> Tuple[Dict[str, Dict[str, Any]], Dict[str, List[Dict[str, Any]]], Dict[str, List[Dict[str, Any]]]]:
        """Collect ``ComSignal`` and ``ComSignalGroup`` items with TX/RX direction and resolved SystemSignal path."""
        by_name: Dict[str, Dict[str, Any]] = {}
        by_sys_path: Dict[str, List[Dict[str, Any]]] = {}
        by_sys_leaf: Dict[str, List[Dict[str, Any]]] = {}

        if com_mgr is None or getattr(com_mgr, "configuration", None) is None:
            return by_name, by_sys_path, by_sys_leaf

        sig_dir: Dict[str, str] = {}
        sg_dir: Dict[str, str] = {}
        enable_sg_array_api = False

        # Index frame DLCs by SystemSignalGroup path/leaf for SignalGroup buffer sizing
        sg_frame_bytes_by_path: Dict[str, int] = {}
        sg_frame_bytes_by_name: Dict[str, int] = {}
        try:
            for f in swc_index.ipdu_frames(include_diag_tp=False):
                if f.dlc:
                    for g in getattr(f, "signal_groups", []) or []:
                        if g.system_signal_group_ref:
                            sg_frame_bytes_by_path.setdefault(g.system_signal_group_ref, f.dlc)
                        if g.system_signal_group_name:
                            sg_frame_bytes_by_name.setdefault(g.system_signal_group_name, f.dlc)
        except Exception:
            pass

        def _walk_com(c: Any) -> None:
            nonlocal enable_sg_array_api
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "ComGeneral":
                p = c.parameter_values.get("ComEnableSignalGroupArrayApi")
                if p is not None and p.value is not None:
                    enable_sg_array_api = _as_bool(p.value, False)
            elif leaf == "ComIPdu":
                dp = c.parameter_values.get("ComIPduDirection")
                d_raw = str(dp.value).upper() if dp and dp.value is not None else "SEND"
                direction = "RX" if ("REC" in d_raw or d_raw == "RX") else "TX"
                refs: List[Any] = []
                if "ComIPduSignalRef" in c.reference_values:
                    refs.append(c.reference_values["ComIPduSignalRef"])
                refs.extend(c.multi_reference_values.get("ComIPduSignalRef", []) or [])
                for rv in refs:
                    s_leaf = _ar_leaf(getattr(rv, "value_ref", None))
                    if s_leaf:
                        sig_dir[s_leaf] = direction
                grefs: List[Any] = []
                if "ComIPduSignalGroupRef" in c.reference_values:
                    grefs.append(c.reference_values["ComIPduSignalGroupRef"])
                grefs.extend(c.multi_reference_values.get("ComIPduSignalGroupRef", []) or [])
                for rv in grefs:
                    g_leaf = _ar_leaf(getattr(rv, "value_ref", None))
                    if g_leaf:
                        sg_dir[g_leaf] = direction
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_com(sub)

        for top in getattr(com_mgr.configuration, "containers", []) or []:
            _walk_com(top)

        def _index_entry(entry: Dict[str, Any]) -> None:
            by_name[entry["name"]] = entry
            resolved_sys = entry.get("resolved_sys", "")
            raw_sys = entry.get("raw_sys_ref", "")
            if resolved_sys:
                by_sys_path.setdefault(resolved_sys, []).append(entry)
                s_leaf = _ar_leaf(resolved_sys)
                if s_leaf:
                    by_sys_leaf.setdefault(s_leaf, []).append(entry)
            if raw_sys and raw_sys != resolved_sys:
                by_sys_path.setdefault(raw_sys, []).append(entry)
                r_leaf = _ar_leaf(raw_sys)
                if r_leaf:
                    by_sys_leaf.setdefault(r_leaf, []).append(entry)

        def _walk_sigs(c: Any) -> None:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "ComSignal":
                sn = c.short_name
                sys_ref_v = c.reference_values.get("ComSystemTemplateSystemSignalRef")
                raw_sys = (sys_ref_v.value_ref or "").strip().rstrip("/") if sys_ref_v else ""
                resolved_sys = swc_index.resolve_system_signal_for_com_ref(raw_sys) if raw_sys else ""
                direction = sig_dir.get(sn, "RX" if sn.endswith("_Rx") else ("TX" if sn.endswith("_Tx") else ""))
                notif = RteModelExtractor._param_str(c, "ComNotification")
                bit_pos = RteModelExtractor._param_int(c, "ComBitPosition")
                bit_size = RteModelExtractor._param_int(c, "ComBitSize")
                entry: Dict[str, Any] = {
                    "name": sn,
                    "kind": "COM_SIGNAL",
                    "direction": direction,
                    "raw_sys_ref": raw_sys,
                    "resolved_sys": resolved_sys,
                    "macro": f"ComConf_ComSignal_{sn}",
                    "notification": notif,
                    "bit_position": bit_pos,
                    "bit_size": bit_size,
                }
                _index_entry(entry)
            elif leaf == "ComSignalGroup":
                sn = c.short_name
                sys_ref_v = (
                    c.reference_values.get("ComSystemTemplateSignalGroupRef")
                    or c.reference_values.get("ComSystemTemplateSystemSignalRef")
                )
                raw_sys = (sys_ref_v.value_ref or "").strip().rstrip("/") if sys_ref_v else ""
                resolved_sys = swc_index.resolve_system_signal_for_com_ref(raw_sys) if raw_sys else ""
                direction = sg_dir.get(
                    sn,
                    sig_dir.get(sn, "RX" if sn.endswith("_Rx") else ("TX" if sn.endswith("_Tx") else "")),
                )
                arr_p = c.parameter_values.get("ComSignalGroupArrayAccess")
                arr_acc = _as_bool(arr_p.value, False) if arr_p is not None else False
                notif = RteModelExtractor._param_str(c, "ComNotification")
                gsigs: List[Dict[str, Any]] = []
                max_bit_end = 0
                for sub in getattr(c, "sub_containers", []) or []:
                    if _ar_leaf(getattr(sub, "definition_ref", None)) != "ComGroupSignal":
                        continue
                    gsn = sub.short_name
                    gref_v = sub.reference_values.get("ComSystemTemplateSystemSignalRef")
                    g_raw = (gref_v.value_ref or "").strip().rstrip("/") if gref_v else ""
                    g_res = swc_index.resolve_system_signal_for_com_ref(g_raw) if g_raw else ""
                    g_bpos = RteModelExtractor._param_int(sub, "ComBitPosition")
                    g_bsize = RteModelExtractor._param_int(sub, "ComBitSize")
                    if g_bpos is not None and g_bsize is not None:
                        max_bit_end = max(max_bit_end, g_bpos + g_bsize)
                    gsigs.append({
                        "name": gsn,
                        "macro": f"ComConf_ComGroupSignal_{gsn}",
                        "raw_sys_ref": g_raw,
                        "resolved_sys": g_res,
                        "bit_position": g_bpos,
                        "bit_size": g_bsize,
                    })
                byte_len = (max_bit_end + 7) // 8 if max_bit_end > 0 else 0
                if byte_len <= 0:
                    byte_len = (
                        sg_frame_bytes_by_path.get(resolved_sys, 0)
                        or sg_frame_bytes_by_name.get(_ar_leaf(resolved_sys), 0)
                    )
                entry = {
                    "name": sn,
                    "kind": "COM_SIGNAL_GROUP",
                    "direction": direction,
                    "raw_sys_ref": raw_sys,
                    "resolved_sys": resolved_sys,
                    "macro": f"ComConf_ComSignalGroup_{sn}",
                    "array_access": arr_acc,
                    "com_enable_sg_array_api": enable_sg_array_api,
                    "notification": notif,
                    "group_signals": gsigs,
                    "byte_length": byte_len,
                }
                _index_entry(entry)
                return
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_sigs(sub)

        for top in getattr(com_mgr.configuration, "containers", []) or []:
            _walk_sigs(top)

        return by_name, by_sys_path, by_sys_leaf

    @staticmethod
    def collect_ldcom_pdu_catalog(
        ldcom_mgr: Any,
        swc_index: SwcSystemIndex,
        ecuc_mgr: Any = None,
    ) -> Tuple[Dict[str, Dict[str, Any]], Dict[str, List[Dict[str, Any]]], Dict[str, List[Dict[str, Any]]]]:
        """Collect ``LdComIPdu`` definitions (IF & TP) with resolved SystemSignal/Group and PDU lengths."""
        by_name: Dict[str, Dict[str, Any]] = {}
        by_sys_path: Dict[str, List[Dict[str, Any]]] = {}
        by_sys_leaf: Dict[str, List[Dict[str, Any]]] = {}

        if ldcom_mgr is None or getattr(ldcom_mgr, "configuration", None) is None:
            return by_name, by_sys_path, by_sys_leaf

        ecuc_pdu_lens: Dict[str, int] = {}
        if ecuc_mgr is not None and getattr(ecuc_mgr, "configuration", None) is not None:
            def _walk_ecuc(c: Any) -> None:
                if _ar_leaf(getattr(c, "definition_ref", None)) == "Pdu":
                    plen = RteModelExtractor._param_int(c, "PduLength")
                    if plen is not None and plen > 0:
                        ecuc_pdu_lens[c.short_name] = plen
                        sys_pdu = (c.reference_values or {}).get("SysTPduToFrameTriggeringRef")
                        if sys_pdu and sys_pdu.value_ref:
                            ecuc_pdu_lens[_norm_path(sys_pdu.value_ref)] = plen
                for sub in getattr(c, "sub_containers", []) or []:
                    _walk_ecuc(sub)

            for top in getattr(ecuc_mgr.configuration, "containers", []) or []:
                _walk_ecuc(top)

        def _walk_ldcom(c: Any) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "LdComIPdu":
                sn = c.short_name
                api_type = (RteModelExtractor._param_str(c, "LdComApiType") or "LDCOM_IF").upper()
                d_raw = (RteModelExtractor._param_str(c, "LdComIPduDirection") or "").upper()
                if "REC" in d_raw or d_raw == "RX":
                    direction = "RX"
                elif "SEND" in d_raw or d_raw == "TX":
                    direction = "TX"
                else:
                    direction = "RX" if sn.endswith("_Rx") else "TX"

                sys_ref_v = (c.reference_values or {}).get("LdComSystemTemplateSignalRef")
                raw_sys = _norm_path(sys_ref_v.value_ref) if sys_ref_v and sys_ref_v.value_ref else ""
                resolved_sys = swc_index.resolve_system_signal_for_com_ref(raw_sys) if raw_sys else ""

                pdu_ref_v = (c.reference_values or {}).get("LdComPduRef")
                pdu_ref = _norm_path(pdu_ref_v.value_ref) if pdu_ref_v and pdu_ref_v.value_ref else ""
                byte_len = 0
                if pdu_ref:
                    byte_len = ecuc_pdu_lens.get(_ar_leaf(pdu_ref), 0) or ecuc_pdu_lens.get(pdu_ref, 0)
                    if not byte_len:
                        byte_len = swc_index.ipdu_length_by_path.get(pdu_ref, 0)
                    if not byte_len:
                        f = swc_index.ipdu_frame(pdu_ref)
                        if f is not None and f.dlc:
                            byte_len = f.dlc

                callbacks = {
                    "rx_indication": RteModelExtractor._param_str(c, "LdComRxIndication"),
                    "tx_confirmation": RteModelExtractor._param_str(c, "LdComTxConfirmation"),
                    "trigger_transmit": RteModelExtractor._param_str(c, "LdComTxTriggerTransmit"),
                    "tp_start_of_reception": RteModelExtractor._param_str(c, "LdComRxStartOfReception"),
                    "tp_copy_rx_data": RteModelExtractor._param_str(c, "LdComRxCopyRxData"),
                    "tp_rx_indication": RteModelExtractor._param_str(c, "LdComTpRxIndication"),
                    "tp_copy_tx_data": RteModelExtractor._param_str(c, "LdComTxCopyTxData"),
                    "tp_tx_confirmation": RteModelExtractor._param_str(c, "LdComTpTxConfirmation"),
                }
                entry: Dict[str, Any] = {
                    "name": sn,
                    "kind": "LDCOM_IPDU",
                    "direction": direction,
                    "api_type": api_type,
                    "raw_sys_ref": raw_sys,
                    "resolved_sys": resolved_sys,
                    "macro": f"LdComConf_LdComIPdu_{sn}",
                    "pdu_ref": pdu_ref,
                    "byte_length": byte_len,
                    "callbacks": callbacks,
                }
                by_name[sn] = entry
                if resolved_sys:
                    by_sys_path.setdefault(resolved_sys, []).append(entry)
                    s_leaf = _ar_leaf(resolved_sys)
                    if s_leaf:
                        by_sys_leaf.setdefault(s_leaf, []).append(entry)
                if raw_sys and raw_sys != resolved_sys:
                    by_sys_path.setdefault(raw_sys, []).append(entry)
                    r_leaf = _ar_leaf(raw_sys)
                    if r_leaf:
                        by_sys_leaf.setdefault(r_leaf, []).append(entry)
                return
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_ldcom(sub)

        for top in getattr(ldcom_mgr.configuration, "containers", []) or []:
            _walk_ldcom(top)
        return by_name, by_sys_path, by_sys_leaf

    @staticmethod
    def collect_xfrm_mapping_catalog(
        managers: Dict[str, Any],
        swc_index: SwcSystemIndex,
    ) -> List[Dict[str, Any]]:
        """Collect ``XfrmImplementationMapping`` entries across ``ComXf``, ``E2EXf``, ``SomeIpXf``, etc."""
        entries: List[Dict[str, Any]] = []
        skip_mods = {"Rte", "Os", "Com", "LdCom", "EcuC", "MemMap", "vSet", "vBaseEnv", "vLinkGen"}

        def _collect_refs_in_tree(node: Any, out: Dict[str, str]) -> None:
            for rname, rval in (getattr(node, "reference_values", {}) or {}).items():
                if rval and rval.value_ref and rname not in out:
                    out[rname] = _norm_path(rval.value_ref)
            for sub in getattr(node, "sub_containers", []) or []:
                _collect_refs_in_tree(sub, out)

        def _walk_mod(mod_name: str, c: Any) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "XfrmImplementationMapping":
                refs: Dict[str, str] = {}
                _collect_refs_in_tree(c, refs)
                isig_ref = refs.get("XfrmISignalRef", "")
                isig_grp_ref = refs.get("XfrmISignalGroupRef", "")
                resolved_sys = swc_index.resolve_system_signal_for_com_ref(isig_grp_ref or isig_ref)
                entries.append({
                    "module_name": mod_name,
                    "short_name": c.short_name,
                    "tech_ref": refs.get("XfrmTransformationTechnologyRef", ""),
                    "tech_leaf": _ar_leaf(refs.get("XfrmTransformationTechnologyRef", "")),
                    "tx_entry": _ar_leaf(refs.get("XfrmTransformerBswModuleEntryRef", "")),
                    "rx_entry": _ar_leaf(refs.get("XfrmInvTransformerBswModuleEntryRef", "")),
                    "isig_ref": isig_ref,
                    "isig_group_ref": isig_grp_ref,
                    "resolved_sys": resolved_sys,
                    "vdp_ref": refs.get("XfrmVariableDataPrototypeInstanceRef", ""),
                })
                return
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_mod(mod_name, sub)

        for mod_name in sorted(managers):
            if mod_name in skip_mods:
                continue
            mgr = managers[mod_name]
            cfg = getattr(mgr, "configuration", None)
            if cfg is None:
                continue
            for top in getattr(cfg, "containers", []) or []:
                _walk_mod(mod_name, top)
        return entries

    @classmethod
    def _estimate_dt_bytes(cls, swc_index: SwcSystemIndex, dt_obj: Optional[SwcDataType], depth: int = 0) -> int:
        if dt_obj is None or depth > 6:
            return 1
        cur = dt_obj
        seen: Set[str] = set()
        while cur is not None and cur.category == "TYPE_REFERENCE" and cur.impl_type_ref:
            if cur.ar_path in seen:
                break
            seen.add(cur.ar_path)
            nxt = swc_index.resolve_impl_type(cur.impl_type_ref)
            if nxt is None:
                break
            cur = nxt
        if cur is None:
            return 1
        if cur.category == "ARRAY":
            elem_dt = swc_index.resolve_impl_type(cur.element_type_ref) if cur.element_type_ref else None
            elem_b = cls._estimate_dt_bytes(swc_index, elem_dt, depth + 1)
            return max(1, (cur.array_size or 1) * elem_b)
        if cur.category in ("STRUCTURE", "UNION") and cur.fields:
            sizes: List[int] = []
            for f in cur.fields:
                f_dt = swc_index.resolve_impl_type(f.type_ref) if f.type_ref else None
                fb = cls._estimate_dt_bytes(swc_index, f_dt, depth + 1)
                if f.array_size and f.array_size > 0:
                    fb *= f.array_size
                sizes.append(fb)
            return max(1, max(sizes) if cur.category == "UNION" else sum(sizes))
        low = (cur.native_decl or cur.short_name or "").lower()
        if "64" in low or "float64" in low or "double" in low:
            return 8
        if "32" in low or "float" in low:
            return 4
        if "16" in low:
            return 2
        return 1

    @staticmethod
    def resolve_effective_instance_params(
        project: Any,
        pb_variant_name: str = "",
    ) -> Dict[Tuple[str, str], str]:
        """Return ``{(component_name, param_name): value_str}`` from ``project.rte_instance_params``."""
        resolved: Dict[Tuple[str, str], str] = {}
        pb_v = str(pb_variant_name or "").strip()
        base_ovs: List[Dict[str, Any]] = []
        var_ovs: List[Dict[str, Any]] = []
        for ov in getattr(project, "rte_instance_params", []) or []:
            if not isinstance(ov, dict):
                continue
            ov_var = str(ov.get("variant", "") or "").strip()
            if not ov_var:
                base_ovs.append(ov)
            elif pb_v and ov_var == pb_v:
                var_ovs.append(ov)
        for ov in base_ovs + var_ovs:
            comp = str(ov.get("component", "")).strip()
            param = str(ov.get("parameter", "")).strip()
            action = str(ov.get("action", "set")).strip().lower()
            if not comp or not param:
                continue
            if action == "clear":
                resolved.pop((comp, param), None)
            elif "value" in ov and ov.get("value") is not None:
                resolved[(comp, param)] = str(ov["value"]).strip()
        return resolved

    @staticmethod
    def resolve_effective_data_mappings(
        project: Any,
        swc_index: SwcSystemIndex,
        instance_to_type: Optional[Dict[str, str]] = None,
        pb_variant_name: str = "",
        pb_spec: Optional[_PbVariantEvalSpec] = None,
    ) -> Dict[Tuple[str, str], Dict[str, Any]]:
        """Merge read-only FlatExtract SR signal mappings with ``project.rte_data_mappings`` overlays."""
        effective: Dict[Tuple[str, str], Dict[str, Any]] = {}
        pb_v = str(pb_variant_name or (pb_spec.name if pb_spec is not None else "") or "").strip()
        type_map = instance_to_type or {}
        type_counts: Dict[str, int] = {}
        for _inst_n, _type_n in type_map.items():
            if _type_n:
                type_counts[_type_n] = type_counts.get(_type_n, 0) + 1
        multi_types = {t for t, cnt in type_counts.items() if cnt > 1}

        if pb_spec is not None:
            # Prefer conditional mappings matching pb_spec over unconditional mappings for the same (comp, port).
            matched_srs = [
                sr
                for sr in swc_index.sr_mappings
                if _matches_pb_conditions(getattr(sr, "pb_conditions", []), pb_spec)
                and sr.resolved_comp_name
                and sr.resolved_port_name
            ]
            matched_srs.sort(key=lambda s: (1 if getattr(s, "pb_conditions", []) else 0))
            for sr in matched_srs:
                effective[(sr.resolved_comp_name, sr.resolved_port_name)] = {
                    "component": sr.resolved_comp_name,
                    "port": sr.resolved_port_name,
                    "data_element": sr.resolved_data_element_name,
                    "system_signal_ref": sr.system_signal_ref,
                    "system_signal_name": sr.system_signal_name,
                    "com_signal": "",
                    "source": "arxml",
                    "is_signal_group": bool(getattr(sr, "is_signal_group", False)),
                    "element_signal_map": dict(getattr(sr, "element_signal_map", {}) or {}),
                    "data_transformation_ref": getattr(sr, "data_transformation_ref", ""),
                }
        else:
            for (comp, port), sr in swc_index.sr_mapping_by_comp_port.items():
                effective[(comp, port)] = {
                    "component": comp,
                    "port": port,
                    "data_element": sr.resolved_data_element_name,
                    "system_signal_ref": sr.system_signal_ref,
                    "system_signal_name": sr.system_signal_name,
                    "com_signal": "",
                    "source": "arxml",
                    "is_signal_group": bool(getattr(sr, "is_signal_group", False)),
                    "element_signal_map": dict(getattr(sr, "element_signal_map", {}) or {}),
                    "data_transformation_ref": getattr(sr, "data_transformation_ref", ""),
                }

        base_ovs: List[Dict[str, Any]] = []
        var_ovs: List[Dict[str, Any]] = []
        for ov in getattr(project, "rte_data_mappings", []) or []:
            if not isinstance(ov, dict):
                continue
            ov_var = str(ov.get("variant", "") or "").strip()
            if not ov_var:
                base_ovs.append(ov)
            elif pb_v and ov_var == pb_v:
                var_ovs.append(ov)

        for ov in base_ovs + var_ovs:
            comp = str(ov.get("component", "")).strip()
            port = str(ov.get("port", "")).strip()
            action = str(ov.get("action", "map")).strip().lower()
            if not comp or not port:
                continue
            keys_to_clear = [(comp, port)]
            # Only mirror type-level unmaps for single-instance SWC types
            for inst_n, type_n in type_map.items():
                if inst_n == comp and type_n not in multi_types:
                    keys_to_clear.append((type_n, port))
                elif type_n == comp and type_n not in multi_types:
                    keys_to_clear.append((inst_n, port))
            if action == "unmap":
                for k in keys_to_clear:
                    effective.pop(k, None)
            elif action == "map":
                effective[(comp, port)] = {
                    "component": comp,
                    "port": port,
                    "data_element": str(ov.get("data_element", "")).strip(),
                    "direction": str(ov.get("direction", "")).strip(),
                    "com_signal": str(ov.get("com_signal", "")).strip(),
                    "ldcom_pdu": str(ov.get("ldcom_pdu", "")).strip(),
                    "system_signal_ref": str(ov.get("system_signal_ref", "")).strip(),
                    "system_signal_name": str(ov.get("system_signal_name", "")).strip(),
                    "source": "overlay",
                    "is_signal_group": bool(ov.get("is_signal_group", False)),
                    "element_signal_map": dict(ov.get("element_signal_map", {}) or {}),
                    "data_transformation_ref": str(ov.get("data_transformation_ref", "")).strip(),
                }
        return effective

    @staticmethod
    def resolve_effective_connectors(
        project: Any,
        swc_index: SwcSystemIndex,
        pb_variant_name: str = "",
        pb_spec: Optional[_PbVariantEvalSpec] = None,
    ) -> List[AssemblyConnectorData]:
        """Merge read-only ARXML assembly connectors with ``project.rte_service_connectors`` overlays."""
        pb_v = str(pb_variant_name or (pb_spec.name if pb_spec is not None else "") or "").strip()
        raw_arxml = [
            c
            for c in swc_index.assembly_connectors
            if (pb_spec is None and not getattr(c, "pb_conditions", []))
            or _matches_pb_conditions(getattr(c, "pb_conditions", []), pb_spec)
        ]
        # Place unconditional connectors before conditional matches so conditional takes precedence in conn_by_req
        raw_arxml.sort(key=lambda c: (1 if getattr(c, "pb_conditions", []) else 0))
        conns = [
            AssemblyConnectorData(
                short_name=c.short_name,
                provider_comp_ref=c.provider_comp_ref,
                provider_port_ref=c.provider_port_ref,
                requester_comp_ref=c.requester_comp_ref,
                requester_port_ref=c.requester_port_ref,
                provider_comp_name=c.provider_comp_name,
                provider_port_name=c.provider_port_name,
                requester_comp_name=c.requester_comp_name,
                requester_port_name=c.requester_port_name,
                pb_conditions=list(getattr(c, "pb_conditions", []) or []),
            )
            for c in raw_arxml
        ]

        base_ovs: List[Dict[str, Any]] = []
        var_ovs: List[Dict[str, Any]] = []
        for ov in getattr(project, "rte_service_connectors", []) or []:
            if not isinstance(ov, dict):
                continue
            ov_var = str(ov.get("variant", "") or "").strip()
            if not ov_var:
                base_ovs.append(ov)
            elif pb_v and ov_var == pb_v:
                var_ovs.append(ov)

        for ov in base_ovs + var_ovs:
            req_c = str(ov.get("requester_component", "")).strip()
            req_p = str(ov.get("requester_port", "")).strip()
            prov_c = str(ov.get("provider_component", "")).strip()
            prov_p = str(ov.get("provider_port", "")).strip()
            action = str(ov.get("action", "map")).strip().lower()
            if not req_c or not req_p:
                continue
            conns = [
                c
                for c in conns
                if not (c.requester_comp_name == req_c and c.requester_port_name == req_p)
            ]
            if action == "map" and prov_c and prov_p:
                conns.append(
                    AssemblyConnectorData(
                        short_name=f"{prov_c}_{prov_p}_{req_c}_{req_p}",
                        provider_comp_ref="",
                        provider_port_ref="",
                        requester_comp_ref="",
                        requester_port_ref="",
                        provider_comp_name=prov_c,
                        provider_port_name=prov_p,
                        requester_comp_name=req_c,
                        requester_port_name=req_p,
                    )
                )
        return conns

    @staticmethod
    def _resolve_raw_init_value(
        raw_init: Optional[str],
        de_type_ref: str,
        dt_obj: Any,
        swc_index: Any,
    ) -> Optional[str]:
        if raw_init is None:
            return None
        text = str(raw_init).strip()
        if not text:
            return raw_init
        raw_dt = swc_index.types_by_path.get(_norm_path(de_type_ref))
        # 1. Resolve symbolic CompuMethod / ModeDeclaration literal (e.g. TEXT-VALUE-SPECIFICATION)
        is_num = True
        try:
            float(text)
        except ValueError:
            try:
                int(text, 0)
            except ValueError:
                is_num = False
        if not is_num:
            for cand_dt in (dt_obj, raw_dt):
                if cand_dt is None:
                    continue
                for sym, val in getattr(cand_dt, "compu_literals", []) or []:
                    if sym == text:
                        return str(val)
                # Check linked ModeDeclarationGroup via mode_request_type_map
                for dt_path, mg_path in (getattr(swc_index, "mode_request_type_map", {}) or {}).items():
                    if dt_path == getattr(cand_dt, "ar_path", "") or _ar_leaf(dt_path) == getattr(cand_dt, "short_name", ""):
                        mg = swc_index.mode_groups_by_path.get(mg_path)
                        if mg is not None:
                            for mname, mval in getattr(mg, "mode_values", []) or []:
                                if mname == text:
                                    return str(mval)
            return raw_init

        # 2. Convert physical init value -> internal raw value for ApplicationDataType with LINEAR CompuMethod
        if raw_dt is not None and (
            raw_dt.ar_path in getattr(swc_index, "app_to_impl_type", {})
            or str(getattr(raw_dt, "category", "")).upper() == "VALUE"
        ):
            cm_ref = getattr(raw_dt, "compu_method_ref", "")
            compu_linear = getattr(swc_index, "compu_linear", {}) or {}
            coeffs = compu_linear.get(cm_ref)
            if coeffs is None and cm_ref:
                cm_leaf = _ar_leaf(cm_ref)
                coeffs = next((v for k, v in compu_linear.items() if _ar_leaf(k) == cm_leaf), None)
            if coeffs is not None:
                num0, num1, denom = coeffs
                if num1 != 0.0:
                    internal = (float(text) * denom - num0) / num1
                    if abs(internal - round(internal)) < 1e-9:
                        return str(int(round(internal)))
        return raw_init

    @staticmethod
    def _format_c_init_literal(raw: Optional[str], c_type: str) -> str:
        text = (raw or "0").strip()
        if not text:
            return "0U"
        low = c_type.lower()
        if "boolean" in low:
            return "TRUE" if text.lower() in ("true", "1") else "FALSE"
        if "float" in low or "double" in low:
            is_f64 = ("float64" in low) or ("double" in low)
            body = text[:-1] if text.endswith(("f", "F")) else text
            if "." not in body and "e" not in body.lower():
                body = f"{body}.0"
            return body if is_f64 else f"{body}F"
        try:
            val = int(text, 0)
            if val >= 0 and not low.startswith("sint"):
                return f"{val}U"
            return str(val)
        except ValueError:
            return text

    @staticmethod
    def _safe_float_ms(param: Any, default_ms: float, context_name: str) -> float:
        if param is None or param.value is None:
            return default_ms
        text = str(param.value).strip()
        if not text:
            return default_ms
        try:
            return float(text) * 1000.0
        except (TypeError, ValueError) as exc:
            logger.warning("Invalid float value %r for %s; using default %.3f ms: %s", param.value, context_name, default_ms, exc)
            return default_ms

    @staticmethod
    def _resolve_underlying_category(swc_index: SwcSystemIndex, dt_obj: Optional[SwcDataType]) -> str:
        cur = dt_obj
        seen: Set[str] = set()
        while cur is not None and cur.category == "TYPE_REFERENCE" and cur.impl_type_ref:
            if cur.ar_path in seen:
                break
            seen.add(cur.ar_path)
            nxt = swc_index.resolve_impl_type(cur.impl_type_ref)
            if nxt is None:
                break
            cur = nxt
        return cur.category if cur is not None else ""

    @staticmethod
    def _resolve_primitive_c_type(swc_index: SwcSystemIndex, dt_obj: Optional[SwcDataType]) -> str:
        cur = dt_obj
        seen: Set[str] = set()
        while cur is not None and cur.category == "TYPE_REFERENCE" and cur.impl_type_ref:
            if cur.ar_path in seen:
                break
            seen.add(cur.ar_path)
            nxt = swc_index.resolve_impl_type(cur.impl_type_ref)
            if nxt is None:
                leaf = _ar_leaf(cur.impl_type_ref)
                return leaf or cur.native_decl or cur.short_name or "uint8"
            cur = nxt
        if cur is not None:
            return cur.native_decl or cur.short_name or "uint8"
        return "uint8"

    @staticmethod
    def _format_limit_literal(raw_val: Optional[str], prim_c_type: str) -> Optional[str]:
        if raw_val is None:
            return None
        text = str(raw_val).strip()
        if not text:
            return None
        upper = text.upper()
        if upper in ("INF", "+INF", "-INF", "INFINITY", "+INFINITY", "-INFINITY", "NAN"):
            return None
        low = (prim_c_type or "").lower()
        if "float" in low or "double" in low:
            try:
                float(text)
            except ValueError:
                return None
            is_f64 = ("float64" in low) or ("double" in low)
            body = text[:-1] if text.endswith(("f", "F")) else text
            if "." not in body and "e" not in body.lower():
                body = f"{body}.0"
            return body if is_f64 else f"{body}F"
        val: Optional[int] = None
        try:
            val = int(text, 0)
        except ValueError:
            try:
                fval = float(text)
                if fval.is_integer():
                    val = int(fval)
            except ValueError:
                val = None
        if val is None:
            return text
        if val < 0 or low.startswith("sint"):
            return str(val)
        return f"{val}U"

    @staticmethod
    def _ecuc_var_matches(c_obj: Any, pb_spec: Optional[_PbVariantEvalSpec]) -> bool:
        if pb_spec is None:
            return True
        cv = str(getattr(c_obj, "variant", None) or "").strip()
        return (not cv) or (cv == pb_spec.name)

    @classmethod
    def _resolve_pb_variants(
        cls,
        *,
        project: Any,
        rte_cfg: Any,
        managers: Dict[str, Any],
        swc_index: SwcSystemIndex,
        report: Optional[RteGenerationReport] = None,
    ) -> Tuple[bool, List[_PbVariantEvalSpec]]:
        """Detect PB-S activation and resolve ordered selectable variant specs."""
        ecuc_refs: List[str] = []
        for top in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) != "RtePostBuildVariantConfiguration":
                continue
            for rv in (getattr(top, "multi_reference_values", None) or {}).get(
                "RtePostBuildUsedPredefinedVariant", []
            ) or []:
                vr = _norm_path(getattr(rv, "value_ref", None))
                if vr and vr not in ecuc_refs:
                    ecuc_refs.append(vr)
            rv_single = (getattr(top, "reference_values", None) or {}).get("RtePostBuildUsedPredefinedVariant")
            if rv_single is not None and getattr(rv_single, "value_ref", None):
                vr = _norm_path(rv_single.value_ref)
                if vr and vr not in ecuc_refs:
                    ecuc_refs.append(vr)

        icv = normalize_config_variant(getattr(rte_cfg, "implementation_config_variant", ""))
        is_pb_icv = icv in ("VARIANT-POST-BUILD", "VARIANT-POST-BUILD-SELECTABLE")
        overlay_vars = [
            dict(x)
            for x in (getattr(project, "rte_pb_variants", []) or [])
            if isinstance(x, dict) and str(x.get("name", "")).strip()
        ]

        if not ecuc_refs and not is_pb_icv and not overlay_vars:
            return False, []

        overlay_by_name: Dict[str, Dict[str, Any]] = {}
        overlay_by_path: Dict[str, Dict[str, Any]] = {}
        for ov in overlay_vars:
            oname = str(ov.get("name", "")).strip()
            opath = _norm_path(ov.get("ar_path", ""))
            overlay_by_name[oname] = ov
            if opath:
                overlay_by_path[opath] = ov

        # Candidate list: (name, ar_path, source, overlay_dict)
        candidates: List[Tuple[str, str, str, Optional[Dict[str, Any]]]] = []
        seen_names: Set[str] = set()

        def _add_candidate(cname: str, cpath: str, src: str, ov_rec: Optional[Dict[str, Any]] = None) -> None:
            nm = cname.strip() or (_ar_leaf(cpath) or "")
            if not nm or nm in seen_names:
                return
            seen_names.add(nm)
            matched_ov = ov_rec or overlay_by_path.get(_norm_path(cpath)) or overlay_by_name.get(nm)
            candidates.append((nm, _norm_path(cpath), src, matched_ov))

        if ecuc_refs:
            for ref in ecuc_refs:
                pv = swc_index.predefined_variants_by_path.get(ref) or swc_index.predefined_variants_by_name.get(_ar_leaf(ref) or "")
                _add_candidate(pv.short_name if pv is not None else (_ar_leaf(ref) or ""), ref, "ecuc")
        else:
            ecuc_mgr = managers.get("EcuC")
            ecuc_cfg = getattr(ecuc_mgr, "configuration", None) if ecuc_mgr is not None else None
            ecuc_pb_refs: List[str] = []
            if ecuc_cfg is not None:
                for top in getattr(ecuc_cfg, "containers", []) or []:
                    if _ar_leaf(getattr(top, "definition_ref", None)) == "EcucPostBuildVariants":
                        for rv in (getattr(top, "multi_reference_values", None) or {}).get("EcucPostBuildVariantRef", []) or []:
                            vr = _norm_path(getattr(rv, "value_ref", None))
                            if vr and vr not in ecuc_pb_refs:
                                ecuc_pb_refs.append(vr)
                        rv1 = (getattr(top, "reference_values", None) or {}).get("EcucPostBuildVariantRef")
                        if rv1 is not None and getattr(rv1, "value_ref", None):
                            vr = _norm_path(rv1.value_ref)
                            if vr and vr not in ecuc_pb_refs:
                                ecuc_pb_refs.append(vr)
            if ecuc_pb_refs:
                for ref in ecuc_pb_refs:
                    pv = swc_index.predefined_variants_by_path.get(ref) or swc_index.predefined_variants_by_name.get(_ar_leaf(ref) or "")
                    _add_candidate(pv.short_name if pv is not None else (_ar_leaf(ref) or ""), ref, "ecuc")
            elif overlay_vars:
                for ov in overlay_vars:
                    _add_candidate(str(ov["name"]).strip(), str(ov.get("ar_path", "")).strip(), "overlay", ov)
            elif is_pb_icv and swc_index.predefined_variants_by_path:
                for pv in sorted(swc_index.predefined_variants_by_path.values(), key=lambda p: (p.short_name, p.ar_path)):
                    _add_candidate(pv.short_name, pv.ar_path, "arxml")
            elif is_pb_icv:
                for vname in getattr(project, "variants", []) or []:
                    vs = str(vname or "").strip()
                    if vs and vs != "Default":
                        _add_candidate(vs, "", "project")

        # Include any additional overlay variants not yet listed
        for ov in overlay_vars:
            oname = str(ov.get("name", "")).strip()
            opath = str(ov.get("ar_path", "")).strip()
            if oname and oname not in seen_names:
                _add_candidate(oname, opath, "overlay", ov)

        if not candidates:
            if report is not None:
                report.add_swc_input_warning(
                    "RTE_PB_NO_VARIANTS_CONFIGURED",
                    "已启用 Post-Build Selectable 变体模式，但未配置任何 PredefinedVariant 或变体覆盖层",
                )
            return False, []

        specs: List[_PbVariantEvalSpec] = []
        used_cnames: Set[str] = set()
        for idx, (vname, vpath, src, ov) in enumerate(candidates):
            pv = (
                swc_index.predefined_variants_by_path.get(vpath)
                if vpath
                else None
            ) or swc_index.predefined_variants_by_name.get(vname)
            crit_path: Dict[str, int] = {}
            crit_name: Dict[str, int] = {}
            resolved = False
            if pv is not None:
                crit_path.update(pv.resolved_criteria)
                crit_name.update(pv.resolved_criteria_by_name)
                if not vpath:
                    vpath = pv.ar_path
                resolved = True
            elif ov is not None or src == "project":
                resolved = True

            if ov is not None:
                raw_crit = ov.get("criteria") or {}
                if isinstance(raw_crit, dict):
                    for ck, cv in raw_crit.items():
                        try:
                            cval = int(cv, 0) if isinstance(cv, str) else int(cv)
                        except (TypeError, ValueError):
                            continue
                        nck = _norm_path(str(ck))
                        cleaf = _ar_leaf(nck) or nck
                        if "/" in nck:
                            crit_path[nck] = cval
                        if cleaf:
                            crit_name[cleaf] = cval

            if not resolved and src == "ecuc" and report is not None:
                report.add_swc_input_warning(
                    "RTE_PB_VARIANT_UNRESOLVED",
                    f"RtePostBuildUsedPredefinedVariant 引用 '{vpath or vname}' 未在 system/ PREDEFINED-VARIANT 中找到",
                )

            dis_comps = {
                str(c).strip()
                for c in (ov.get("disabled_components", []) if isinstance(ov, dict) else [])
                if str(c).strip()
            }
            dis_runs = {
                str(r).strip()
                for r in (ov.get("disabled_runnables", []) if isinstance(ov, dict) else [])
                if str(r).strip()
            }

            base_cn = _c_ident(vname)
            if not base_cn or base_cn[0].isdigit():
                base_cn = f"V_{base_cn}"
            cn = base_cn
            if cn in used_cnames:
                cn = f"{base_cn}_{idx}"
            used_cnames.add(cn)

            specs.append(
                _PbVariantEvalSpec(
                    name=vname,
                    c_name=cn,
                    index=idx,
                    ar_path=vpath,
                    source=src,
                    criteria_by_path=crit_path,
                    criteria_by_name=crit_name,
                    disabled_components=dis_comps,
                    disabled_runnables=dis_runs,
                    resolved=resolved,
                )
            )

        if len(specs) == 1 and report is not None:
            report.add_swc_input_warning(
                "RTE_PB_SINGLE_VARIANT_WARN",
                f"Post-Build Selectable 仅配置了 1 个变体 '{specs[0].name}'，建议配置至少 2 个可选变体以发挥可选择能力",
            )
        return True, specs

    @classmethod
    def _extract_phase23_entities(
        cls,
        *,
        project: Any,
        rte_cfg: Any,
        managers: Dict[str, Any],
        bsw_modules: List[BswModuleSchmModel],
        ib_index: BswIbIndex,
        swc_index: SwcSystemIndex,
        os_apps: List[str],
        memmap_mods: Set[str],
        meta: Optional[RteMeta] = None,
        report: Optional[RteGenerationReport] = None,
        pb_spec: Optional[_PbVariantEvalSpec] = None,
    ) -> Tuple[
        List[SwcComponentModel],
        List[OsTaskScheduleModel],
        List[OsActivationScheduleModel],
        List[RteTypeDefEntry],
        List[SwcSharedBufferModel],
        List[SwcQueueBufferModel],
        List[ComRxCallbackModel],
        List[RteConstInitializerModel],
        List[CounterTickMacroModel],
        List[RteIocChannelModel],
        List[LdComChannelModel],
        bool,
    ]:
        task_meta, task_to_app, app_to_core, alarm_to_app, schtbl_to_app, default_app = (
            cls._collect_os_partition_info(managers.get("Os"), os_apps)
        )
        alarm_events: Dict[str, str] = {}
        alarm_to_counter = cls._collect_alarm_counters(managers.get("Os"), alarm_events)
        os_loaded = bool(managers.get("Os") is not None and managers["Os"].configuration is not None and task_meta)
        com_by_name, com_by_sys_path, com_by_sys_leaf = cls.collect_com_signal_catalog(
            managers.get("Com"), swc_index
        )
        ldcom_by_name, ldcom_by_sys_path, ldcom_by_sys_leaf = cls.collect_ldcom_pdu_catalog(
            managers.get("LdCom"), swc_index, ecuc_mgr=managers.get("EcuC")
        )
        xfrm_mappings = cls.collect_xfrm_mapping_catalog(managers, swc_index)

        # Build unified task call lists across BSW & SWC mappings
        task_calls: Dict[str, List[TaskCallEntry]] = {t: [] for t in task_meta}
        task_periods_ms: Dict[str, List[float]] = {}
        event_periods_ms: Dict[Tuple[str, str], Set[float]] = {}
        symbol_period_ms: Dict[str, float] = {}
        ev_name_period_ms: Dict[str, float] = {}
        swc_inst_tasks: Dict[str, List[str]] = {}
        swc_ea_impls: Dict[str, Dict[str, ExclusiveAreaModel]] = {}
        swc_instances_ecuc: List[Tuple[str, Any, Optional[SwcTypeData]]] = []
        swc_type_cfg_by_path: Dict[str, Dict[str, Any]] = {}
        swc_type_cfg_by_name: Dict[str, Dict[str, Any]] = {}
        instance_to_type: Dict[str, str] = {}
        dre_targets: Dict[Tuple[str, str, str], List[EventTriggerTarget]] = {}
        modesw_targets: Dict[Tuple[str, str, str], List[EventTriggerTarget]] = {}
        inactive_components: Set[str] = set()
        missing_system_warned = False

        bsw_api_by_inst: Dict[str, str] = {}
        for bm in bsw_modules:
            bsw_api_by_inst[bm.module_name] = bm.api_name

        # Pre-scan RteSwComponentInstance containers to detect multi-instantiated SwcTypes
        type_instances: Dict[str, List[str]] = {}
        type_supports_multi: Dict[str, bool] = {}
        for top in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) != "RteSwComponentInstance":
                continue
            inst_ref_v = top.reference_values.get("RteSoftwareComponentInstanceRef")
            inst_ref = inst_ref_v.value_ref.strip().rstrip("/") if inst_ref_v and inst_ref_v.value_ref else ""
            proto_name = _ar_leaf(inst_ref) or top.short_name
            swc_t = swc_index.resolve_swc_type_for_instance(inst_ref, proto_name)
            if swc_t is None:
                continue
            plist = type_instances.setdefault(swc_t.short_name, [])
            if proto_name not in plist:
                plist.append(proto_name)
            type_supports_multi[swc_t.short_name] = bool(
                type_supports_multi.get(swc_t.short_name, False)
                or getattr(swc_t, "supports_multiple_instantiation", False)
            )
        multi_inst_types: Set[str] = {
            tname
            for tname, insts in type_instances.items()
            if len(insts) > 1 and type_supports_multi.get(tname, False)
        }
        for tname, insts in sorted(type_instances.items()):
            if len(insts) > 1 and not type_supports_multi.get(tname, False) and report is not None:
                report.add_swc_input_warning(
                    "RTE_MULTI_INST_NOT_SUPPORTED",
                    f"SWC 类型 '{tname}' 存在 {len(insts)} 个实例 ({', '.join(insts)})，但 SUPPORTS-MULTIPLE-INSTANTIATION 为 false",
                )

        for top in getattr(rte_cfg, "containers", []) or []:
            if not cls._ecuc_var_matches(top, pb_spec):
                continue
            dleaf = _ar_leaf(getattr(top, "definition_ref", None))
            if dleaf == "RteBswModuleInstance":
                cfg_ref_v = top.reference_values.get("RteBswModuleConfigurationRef")
                mod_name = cls._resolve_target_module_name(cfg_ref_v.value_ref if cfg_ref_v else None, top.short_name)
                if not mod_name or mod_name == "Rte":
                    continue
                if mod_name not in managers or managers[mod_name].configuration is None:
                    continue
                if cls._is_inactive_autoload_module(project, mod_name, top):
                    continue
                for sub in getattr(top, "sub_containers", []) or []:
                    if not cls._ecuc_var_matches(sub, pb_spec):
                        continue
                    if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswEventToTaskMapping":
                        continue
                    tref = sub.reference_values.get("RteBswMappedToTaskRef")
                    tname = _ar_leaf(tref.value_ref if tref else None)
                    if not tname:
                        continue
                    eref = sub.reference_values.get("RteBswEventRef")
                    epath = eref.value_ref.strip().rstrip("/") if eref and eref.value_ref else ""
                    ev_obj = ib_index.events_by_path.get(epath)
                    symbol = (ev_obj.entity_name if ev_obj and ev_obj.entity_name else _ar_leaf(epath)) or sub.short_name
                    pos_p = sub.parameter_values.get("RteBswPositionInTask")
                    pos = _parse_int(pos_p.value if pos_p else None, None) if pos_p and pos_p.value is not None else None
                    imm_p = sub.parameter_values.get("RteBswImmediateRestart")
                    imm = _as_bool(imm_p.value if imm_p else None, False)
                    ev_ref_v = sub.reference_values.get("RteBswUsedOsEventRef")
                    os_ev = _ar_leaf(ev_ref_v.value_ref) if ev_ref_v and ev_ref_v.value_ref else None
                    if ev_obj and ev_obj.period_sec and ev_obj.period_sec > 0:
                        p_ms = float(ev_obj.period_sec) * 1000.0
                        task_periods_ms.setdefault(tname, []).append(p_ms)
                        if os_ev:
                            event_periods_ms.setdefault((tname, os_ev), set()).add(p_ms)
                        symbol_period_ms.setdefault(symbol, p_ms)
                        ev_name_period_ms.setdefault(ev_obj.short_name, p_ms)
                    task_calls.setdefault(tname, []).append(
                        TaskCallEntry(
                            owner_name=mod_name,
                            symbol=symbol,
                            position=pos,
                            is_swc=False,
                            is_service=True,
                            immediate_restart=imm,
                            os_event=os_ev or None,
                        )
                    )
            elif dleaf == "RteSwComponentInstance":
                inst_ref_v = top.reference_values.get("RteSoftwareComponentInstanceRef")
                inst_ref = inst_ref_v.value_ref.strip().rstrip("/") if inst_ref_v and inst_ref_v.value_ref else ""
                proto_name = _ar_leaf(inst_ref) or top.short_name
                swc_type, resolve_method = swc_index.resolve_swc_type_with_method(inst_ref, proto_name)
                if report is not None:
                    ref_txt = inst_ref or "(空)"
                    if swc_type is None:
                        if not swc_index.swc_types_by_name:
                            if not missing_system_warned:
                                missing_system_warned = True
                                report.add_swc_input_warning(
                                    "SWC_SYSTEM_MISSING",
                                    "已配置 RteSwComponentInstance，但工程 system/ 目录缺失或未解析到任何 SWC 类型，"
                                    "Phase 2/3 输出可能不完整"
                                )
                        else:
                            report.add_swc_input_warning(
                                "SWC_TYPE_UNRESOLVED",
                                f"SWC 实例 '{proto_name}' 无法解析 SWC 类型（引用 {ref_txt}），已跳过"
                            )
                    elif resolve_method == "name_fallback":
                        report.add_swc_input_warning(
                            "SWC_TYPE_NAME_FALLBACK",
                            f"SWC 实例 '{proto_name}' 的引用 {ref_txt} 未能直接解析，"
                            f"按名称猜测为 SWC 类型 '{swc_type.short_name}'，请确认"
                        )
                swc_instances_ecuc.append((proto_name, top, swc_type))
                if swc_type is not None:
                    instance_to_type[proto_name] = swc_type.short_name

                proto_obj = swc_index.prototypes_by_path.get(inst_ref) or swc_index.prototypes_by_name.get(proto_name)
                comp_active = True
                if pb_spec is not None:
                    if proto_name in pb_spec.disabled_components:
                        comp_active = False
                    elif proto_obj is not None and not _matches_pb_conditions(getattr(proto_obj, "pb_conditions", []), pb_spec):
                        comp_active = False
                if not comp_active:
                    inactive_components.add(proto_name)

                mapped_tasks: List[str] = []
                for sub in getattr(top, "sub_containers", []) or []:
                    if not cls._ecuc_var_matches(sub, pb_spec):
                        continue
                    sleaf = _ar_leaf(getattr(sub, "definition_ref", None))
                    if sleaf == "RteEventToTaskMapping":
                        tref = sub.reference_values.get("RteMappedToTaskRef")
                        tname = _ar_leaf(tref.value_ref if tref else None)
                        if not comp_active:
                            if tname and (not os_loaded or tname in task_meta):
                                mapped_tasks.append(tname)
                            continue
                        eref = sub.reference_values.get("RteEventRef")
                        epath = eref.value_ref.strip().rstrip("/") if eref and eref.value_ref else ""
                        eref_dest = getattr(eref, "value_ref_dest", None) if eref else None
                        ev_obj = swc_index.event_by_path.get(epath)
                        if pb_spec is not None and ev_obj is not None:
                            if not _matches_pb_conditions(getattr(ev_obj, "pb_conditions", []), pb_spec):
                                continue
                            ev_rsym = ev_obj.runnable_symbol or ""
                            ev_rleaf = _ar_leaf(ev_obj.runnable_ref) or ""
                            if (
                                f"{proto_name}.{ev_rsym}" in pb_spec.disabled_runnables
                                or (ev_rleaf and f"{proto_name}.{ev_rleaf}" in pb_spec.disabled_runnables)
                                or (ev_rsym and ev_rsym in pb_spec.disabled_runnables)
                                or (ev_obj.short_name in pb_spec.disabled_runnables)
                            ):
                                continue
                        if not tname or (os_loaded and tname not in task_meta):
                            if ev_obj is not None and ev_obj.event_kind in ("DATA-RECEIVED-EVENT", "SWC-MODE-SWITCH-EVENT") and report is not None:
                                report.add_swc_input_warning(
                                    "DRE_INVALID_TASK",
                                    f"SWC '{proto_name}' 事件 '{ev_obj.short_name}' ({ev_obj.event_kind}) "
                                    f"未绑定到有效的 OsTask（当前：{tname or '(空)'}），已忽略调度触发",
                                )
                            continue
                        mapped_tasks.append(tname)
                        if (ev_obj is not None and ev_obj.event_kind == "OPERATION-INVOKED-EVENT") or (
                            eref_dest == "OPERATION-INVOKED-EVENT"
                        ):
                            continue
                        symbol = (ev_obj.runnable_symbol if ev_obj and ev_obj.runnable_symbol else "")
                        if not symbol:
                            # Fallback strip common Event prefixes
                            ev_leaf = _ar_leaf(epath) or sub.short_name
                            symbol = re.sub(r"^(?:Timer|OIE|DRE|InitEvent|ModeSw)_", "", ev_leaf)
                        if pb_spec is not None and (
                            f"{proto_name}.{symbol}" in pb_spec.disabled_runnables
                            or symbol in pb_spec.disabled_runnables
                        ):
                            continue
                        pos_p = sub.parameter_values.get("RtePositionInTask")
                        pos = _parse_int(pos_p.value if pos_p else None, None) if pos_p and pos_p.value is not None else None
                        imm_p = sub.parameter_values.get("RteImmediateRestart")
                        imm = _as_bool(imm_p.value if imm_p else None, False)
                        ev_ref_v = sub.reference_values.get("RteUsedOsEventRef")
                        os_ev = _ar_leaf(ev_ref_v.value_ref) if ev_ref_v and ev_ref_v.value_ref else None
                        if ev_obj is not None:
                            if ev_obj.event_kind == "TIMING-EVENT" and ev_obj.period_sec and ev_obj.period_sec > 0:
                                p_ms = float(ev_obj.period_sec) * 1000.0
                                task_periods_ms.setdefault(tname, []).append(p_ms)
                                if os_ev:
                                    event_periods_ms.setdefault((tname, os_ev), set()).add(p_ms)
                                symbol_period_ms.setdefault(symbol, p_ms)
                                ev_name_period_ms.setdefault(ev_obj.short_name, p_ms)
                            trig = EventTriggerTarget(task_name=tname, os_event=os_ev or None)
                            if ev_obj.event_kind == "DATA-RECEIVED-EVENT":
                                p_leaf = _ar_leaf(ev_obj.port_ref)
                                de_leaf = _ar_leaf(ev_obj.data_elem_ref)
                                if p_leaf:
                                    dre_targets.setdefault((proto_name, p_leaf, de_leaf), []).append(trig)
                            elif ev_obj.event_kind == "SWC-MODE-SWITCH-EVENT":
                                p_leaf = _ar_leaf(ev_obj.port_ref)
                                mg_leaf = _ar_leaf(ev_obj.mode_group_ref)
                                if p_leaf:
                                    modesw_targets.setdefault((proto_name, p_leaf, mg_leaf), []).append(trig)
                        inst_handle = (
                            f"Rte_Inst_{_c_ident(proto_name)}"
                            if (swc_type is not None and swc_type.short_name in multi_inst_types)
                            else ""
                        )
                        task_calls.setdefault(tname, []).append(
                            TaskCallEntry(
                                owner_name=proto_name,
                                symbol=symbol,
                                position=pos,
                                is_swc=True,
                                is_service=bool(swc_type is not None and swc_type.is_service),
                                immediate_restart=imm,
                                os_event=os_ev or None,
                                instance_handle=inst_handle,
                            )
                        )
                    elif sleaf == "RteExclusiveAreaImplementation":
                        ea_ref_v = sub.reference_values.get("RteExclusiveAreaRef")
                        ea_name = _ar_leaf(ea_ref_v.value_ref if ea_ref_v else None) or sub.short_name
                        mech_p = sub.parameter_values.get("RteExclusiveAreaImplMechanism")
                        mech = str(mech_p.value).strip() if mech_p and mech_p.value else "ALL_INTERRUPT_BLOCKING"
                        res_v = (
                            sub.reference_values.get("RteExclusiveAreaOsResourceRef")
                            or sub.reference_values.get("RteBswExclusiveAreaOsResourceRef")
                        )
                        spin_v = (
                            sub.reference_values.get("RteExclusiveAreaOsSpinlockRef")
                            or sub.reference_values.get("RteBswExclusiveAreaOsSpinlockRef")
                        )
                        gen_fn_p = sub.parameter_values.get("RteExclusiveAreaGenerateFunction")
                        swc_ea_impls.setdefault(proto_name, {})[ea_name] = ExclusiveAreaModel(
                            short_name=ea_name,
                            mechanism=mech,
                            os_resource=_ar_leaf(res_v.value_ref) if res_v and res_v.value_ref else None,
                            os_spinlock=_ar_leaf(spin_v.value_ref) if spin_v and spin_v.value_ref else None,
                            generate_function=_as_bool(gen_fn_p.value if gen_fn_p else None, False),
                        )
                swc_inst_tasks[proto_name] = mapped_tasks
            elif dleaf == "RteSwComponentType":
                type_ref_v = top.reference_values.get("RteComponentTypeRef")
                type_ref = type_ref_v.value_ref.strip().rstrip("/") if type_ref_v and type_ref_v.value_ref else ""
                impl_ref_v = top.reference_values.get("RteImplementationRef")
                impl_ref = impl_ref_v.value_ref.strip().rstrip("/") if impl_ref_v and impl_ref_v.value_ref else ""
                mm_param = top.parameter_values.get("RteSwcMemMapGeneration")
                mm_gen: Optional[bool] = (
                    _as_bool(mm_param.value, True)
                    if (mm_param is not None and mm_param.value is not None)
                    else None
                )
                cal_enabled = False
                for sub in getattr(top, "sub_containers", []) or []:
                    if _ar_leaf(getattr(sub, "definition_ref", None)) == "RteComponentTypeCalibration":
                        cal_p = sub.parameter_values.get("RteCalibrationSupportEnabled")
                        if cal_p is not None and cal_p.value is not None:
                            cal_enabled = _as_bool(cal_p.value, False)
                cfg_entry: Dict[str, Any] = {
                    "memmap_generation": mm_gen,
                    "implementation_ref": impl_ref,
                    "calibration_support_enabled": cal_enabled,
                }
                if type_ref:
                    swc_type_cfg_by_path[type_ref] = cfg_entry
                    swc_type_cfg_by_name[_ar_leaf(type_ref)] = cfg_entry
                elif top.short_name:
                    swc_type_cfg_by_name[top.short_name] = cfg_entry

        # Build OsTaskScheduleModel list (deduplicated per task+event+instance, omitting empty tasks)
        task_schedules: List[OsTaskScheduleModel] = []
        for tname in sorted(task_calls):
            raw_calls = task_calls[tname]
            raw_calls.sort(key=lambda c: (c.position is None, c.position or 0, c.is_swc, c.owner_name, c.symbol))
            deduped_calls: List[TaskCallEntry] = []
            by_sym_ev: Dict[Tuple[str, Optional[str], str], TaskCallEntry] = {}
            for c in raw_calls:
                k = (c.symbol, c.os_event, getattr(c, "instance_handle", ""))
                existing = by_sym_ev.get(k)
                if existing is None:
                    by_sym_ev[k] = c
                    deduped_calls.append(c)
                else:
                    if c.is_service:
                        existing.is_service = True
                    if not c.is_swc:
                        existing.is_swc = False
            task_calls[tname] = deduped_calls
            if not deduped_calls:
                continue
            tinfo = task_meta.get(tname, {})
            app = task_to_app.get(tname, default_app)
            cid = app_to_core.get(app, cls._core_num(tname, 0))
            merged_events = list(tinfo.get("events", []))
            for c in deduped_calls:
                if c.os_event and c.os_event not in merged_events:
                    merged_events.append(c.os_event)
            task_schedules.append(
                OsTaskScheduleModel(
                    task_name=tname,
                    os_application=app,
                    core_id=cid,
                    priority=tinfo.get("priority", 0),
                    task_type=tinfo.get("task_type", "BASIC"),
                    is_init_task=bool(tinfo.get("is_init", False)),
                    os_events=merged_events,
                    calls=deduped_calls,
                )
            )

        # Build OsActivationScheduleModel list from RteOsInteraction/RteUsedOsActivation
        os_activations: List[OsActivationScheduleModel] = []
        counter_ticks: Dict[str, Tuple[Set[int], Set[int], Set[int]]] = {}

        def _resolve_activation_period_ms(tname: str, aname: Optional[str]) -> float:
            if aname:
                periods = event_periods_ms.get((tname, alarm_events.get(aname, "")), set())
                if len(periods) == 1:
                    return next(iter(periods))
                for sym, pms in symbol_period_ms.items():
                    if aname.endswith(f"_{sym}"):
                        return pms
                for ename, pms in ev_name_period_ms.items():
                    if aname.endswith(f"_{ename}"):
                        return pms
            if tname and task_periods_ms.get(tname):
                return min(task_periods_ms[tname])
            for candidate in (tname, aname or ""):
                m_ms = re.search(r"(\d+)\s*ms(?:_|$)", candidate, re.IGNORECASE)
                if m_ms:
                    return float(int(m_ms.group(1)))
                m_s = re.search(r"(\d+)\s*s(?:_|$)", candidate, re.IGNORECASE)
                if m_s:
                    return float(int(m_s.group(1)) * 1000)
            return 10.0

        for top in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) != "RteOsInteraction":
                continue
            for sub in getattr(top, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteUsedOsActivation":
                    continue
                t_v = sub.reference_values.get("RteActivationOsTaskRef")
                a_v = sub.reference_values.get("RteActivationOsAlarmRef")
                s_v = sub.reference_values.get("RteActivationOsSchTblRef")
                tname = _ar_leaf(t_v.value_ref if t_v else None) or ""
                aname = _ar_leaf(a_v.value_ref if a_v else None)
                sname = _ar_leaf(s_v.value_ref if s_v else None)
                dur_p = sub.parameter_values.get("RteExpectedTickDuration")
                off_p = sub.parameter_values.get("RteExpectedActivationOffset")
                dur_ms = cls._safe_float_ms(dur_p, 10.0, f"{sub.short_name}.RteExpectedTickDuration")
                if dur_ms <= 0.0:
                    dur_ms = _resolve_activation_period_ms(tname, aname)
                off_ms = cls._safe_float_ms(off_p, 0.0, f"{sub.short_name}.RteExpectedActivationOffset")
                app = (
                    (alarm_to_app.get(aname) if aname else None)
                    or (schtbl_to_app.get(sname) if sname else None)
                    or task_to_app.get(tname)
                    or default_app
                )
                cid = app_to_core.get(app, cls._core_num(app, 0))
                cname = alarm_to_counter.get(aname, "") if aname else ""
                # Match events and exact module tokens. A component name can
                # contain the name of a BSW module (e.g. an Ethernet client).
                event = alarm_events.get(aname or "")
                targets = [c for c in task_calls.get(tname, []) if not event or c.os_event == event]
                is_bsw = any(c.is_service for c in targets) if targets else any(
                    sub.short_name.startswith(f"Rte_Al_TE_{m.module_name}_") for m in bsw_modules
                )
                os_activations.append(
                    OsActivationScheduleModel(
                        name=sub.short_name,
                        task_name=tname,
                        os_application=app,
                        core_id=cid,
                        alarm_name=aname,
                        schedule_table_name=sname,
                        offset_ms=off_ms,
                        period_ms=dur_ms,
                        is_bsw=is_bsw,
                        counter_name=cname,
                    )
                )
                if aname and cname:
                    ms_set, s_set, us_set = counter_ticks.setdefault(cname, (set(), set(), set()))
                    if dur_ms >= 1000.0 and abs(dur_ms % 1000.0) < 1e-6 and abs(off_ms % 1000.0) < 1e-6:
                        s_set.add(int(round(off_ms / 1000.0)))
                        s_set.add(int(round(dur_ms / 1000.0)))
                    elif (
                        dur_ms < 1.0
                        or abs(dur_ms - round(dur_ms)) > 1e-6
                        or (off_ms > 0.0 and abs(off_ms - round(off_ms)) > 1e-6)
                    ):
                        us_set.add(int(round(off_ms * 1000.0)))
                        us_set.add(int(round(dur_ms * 1000.0)))
                    else:
                        ms_set.add(int(round(off_ms)))
                        ms_set.add(int(round(dur_ms)))

        counter_tick_macros = [
            CounterTickMacroModel(
                counter_name=cn,
                msec_values=sorted(ms),
                sec_values=sorted(sc),
                usec_values=sorted(us),
            )
            for cn, (ms, sc, us) in sorted(counter_ticks.items())
        ]

        # Effective data mappings & assembly connectors
        eff_data_maps = cls.resolve_effective_data_mappings(
            project,
            swc_index,
            instance_to_type,
            pb_variant_name=(pb_spec.name if pb_spec is not None else ""),
            pb_spec=pb_spec,
        )
        eff_connectors = [
            ac
            for ac in cls.resolve_effective_connectors(
                project,
                swc_index,
                pb_variant_name=(pb_spec.name if pb_spec is not None else ""),
                pb_spec=pb_spec,
            )
            if ac.provider_comp_name not in inactive_components
            and ac.requester_comp_name not in inactive_components
        ]

        # Index connectors by provider & requester
        conn_by_req: Dict[Tuple[str, str], AssemblyConnectorData] = {}
        conn_by_req_all: Dict[Tuple[str, str], List[AssemblyConnectorData]] = {}
        conn_by_prov: Dict[Tuple[str, str], List[AssemblyConnectorData]] = {}
        seen_req_prov: Set[Tuple[str, str, str, str]] = set()
        for ac in eff_connectors:
            if ac.requester_comp_name and ac.requester_port_name:
                conn_by_req[(ac.requester_comp_name, ac.requester_port_name)] = ac
                rk = (ac.requester_comp_name, ac.requester_port_name, ac.provider_comp_name, ac.provider_port_name)
                if rk not in seen_req_prov:
                    seen_req_prov.add(rk)
                    conn_by_req_all.setdefault((ac.requester_comp_name, ac.requester_port_name), []).append(ac)
            if ac.provider_comp_name and ac.provider_port_name:
                conn_by_prov.setdefault((ac.provider_comp_name, ac.provider_port_name), []).append(ac)
        for _rk, _conns in conn_by_req_all.items():
            _conns.sort(key=lambda a: (a.provider_comp_name, a.provider_port_name))

        # Lookup SWC type by instance name
        inst_swc_map: Dict[str, SwcTypeData] = {
            proto: stype for proto, _ecuc, stype in swc_instances_ecuc if stype is not None
        }

        # Reverse map: implementation data type AR path -> ModeGroupData objects linked via MODE-REQUEST-TYPE-MAP
        impl_to_mode_groups: Dict[str, List[Any]] = {}
        for mg_path, imp_path in (getattr(swc_index, "mode_request_type_map", {}) or {}).items():
            mg_obj = swc_index.mode_groups_by_path.get(mg_path)
            if mg_obj is not None and imp_path:
                impl_to_mode_groups.setdefault(imp_path, []).append(mg_obj)

        def _match_comm_target(
            comp_name: str, swc_type_name: str, port_name: str, direction: str
        ) -> Tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
            """Return ``(eff_data_mapping_rec, com_or_ldcom_entry)`` for a COM/SignalGroup/LdCom port."""
            if swc_type_name in multi_inst_types:
                rec = eff_data_maps.get((comp_name, port_name))
            else:
                rec = eff_data_maps.get((comp_name, port_name)) or eff_data_maps.get((swc_type_name, port_name))
            if not rec:
                return None, None
            explicit_ldcom = rec.get("ldcom_pdu", "")
            if explicit_ldcom and explicit_ldcom in ldcom_by_name:
                return rec, ldcom_by_name[explicit_ldcom]
            explicit_name = rec.get("com_signal", "")
            if explicit_name:
                if explicit_name in com_by_name:
                    return rec, com_by_name[explicit_name]
                if explicit_name in ldcom_by_name:
                    return rec, ldcom_by_name[explicit_name]
                return rec, None
            sys_ref = rec.get("system_signal_ref", "")
            sys_name = rec.get("system_signal_name", "")
            for s_path, s_leaf in ((com_by_sys_path, com_by_sys_leaf), (ldcom_by_sys_path, ldcom_by_sys_leaf)):
                cands = s_path.get(sys_ref) or s_leaf.get(sys_name) or []
                if cands:
                    for cand in cands:
                        if not cand.get("direction") or cand.get("direction") == direction:
                            return rec, cand
                    return rec, cands[0]
            return rec, None

        def _match_com_sig(comp_name: str, swc_type_name: str, port_name: str, direction: str) -> Optional[Dict[str, Any]]:
            return _match_comm_target(comp_name, swc_type_name, port_name, direction)[1]

        def _classify_xfrm_module(
            protocol: str, xclass: str, mapped_mod: str = ""
        ) -> Tuple[str, str, bool]:
            pu = (protocol or "").strip().upper()
            cu = (xclass or "").strip().upper()
            mu = (mapped_mod or "").strip()
            if "E2E" in pu or cu == "SAFETY" or mu.upper() == "E2EXF":
                return "E2EXf", "E2EXf.h", False
            if "COM" in pu or cu == "SERIALIZER" or mu.upper() == "COMXF":
                pfx = "SomeIpXf" if "SOMEIP" in pu else (mu or "ComXf")
                return pfx, f"{pfx}.h", True
            if "SOMEIP" in pu or mu.upper() == "SOMEIPXF":
                return "SomeIpXf", "SomeIpXf.h", True
            pfx = mu or re.sub(r"[^A-Za-z0-9_]", "", protocol or "") or "CustomXf"
            if not pfx.endswith("Xf") and pfx not in ("E2E",):
                pfx = f"{pfx}Xf"
            return pfx, f"{pfx}.h", (cu == "SERIALIZER")

        def _resolve_transformer_chain(
            rec: Optional[Dict[str, Any]],
            target_entry: Optional[Dict[str, Any]],
            direction: str,
            dt_obj: Optional[SwcDataType],
            port_name: str,
        ) -> Tuple[List[RteTransformerStepModel], int, bool]:
            if target_entry is None:
                return [], 0, False
            raw_sys = _norm_path(target_entry.get("raw_sys_ref", ""))
            res_sys = _norm_path(
                target_entry.get("resolved_sys", "") or (rec.get("system_signal_ref", "") if rec else "")
            )
            isig_path = (
                swc_index.isig_mapping_to_isig.get(raw_sys, "")
                or (raw_sys if raw_sys in swc_index.isignal_to_sys_sig else "")
                or swc_index.sys_sig_to_isig.get(res_sys, "")
            )
            grp_mapped = swc_index.isig_group_mapping_paths.get(raw_sys, "")
            isig_grp = (
                swc_index.isig_group_by_path.get(grp_mapped)
                or swc_index.isig_group_by_path.get(raw_sys)
                or swc_index.isig_group_by_ssg.get(res_sys)
            )

            # Find DATA-TRANSFORMATION ref
            dt_xfrm_refs: List[str] = []
            if rec and rec.get("data_transformation_ref"):
                dt_xfrm_refs.append(_norm_path(rec["data_transformation_ref"]))
            if isig_grp is not None:
                for xr in getattr(isig_grp, "data_transformation_refs", []) or []:
                    if xr and xr not in dt_xfrm_refs:
                        dt_xfrm_refs.append(xr)
            if isig_path:
                for xr in swc_index.isig_data_xfrm_refs.get(isig_path, []):
                    if xr and xr not in dt_xfrm_refs:
                        dt_xfrm_refs.append(xr)

            dt_xfrm = None
            for xref in dt_xfrm_refs:
                dt_xfrm = swc_index.data_xfrm_by_path.get(xref)
                if dt_xfrm is None:
                    xl = _ar_leaf(xref)
                    dt_xfrm = next((v for v in swc_index.data_xfrm_by_path.values() if v.short_name == xl), None)
                if dt_xfrm is not None:
                    break

            target_paths = {p for p in (isig_path, isig_grp.ar_path if isig_grp else "", raw_sys, res_sys) if p}
            target_leaves = {_ar_leaf(p) for p in target_paths if _ar_leaf(p)}
            target_name = target_entry.get("name") or _ar_leaf(res_sys) or port_name
            target_suffix = re.sub(r"[^A-Za-z0-9_]", "_", target_name or port_name)

            # Props attached to I-SIGNAL / I-SIGNAL-GROUP
            sig_props = list(
                (getattr(isig_grp, "transformation_props", []) or [])
                if isig_grp is not None
                else []
            ) + list(swc_index.isig_xfrm_props.get(isig_path, []))

            def _match_ecuc_xfrm(t_ref: str, t_name: str) -> Optional[Dict[str, Any]]:
                t_norm = _norm_path(t_ref)
                t_leaf = t_name or _ar_leaf(t_norm)
                exact_tech = [
                    m for m in xfrm_mappings
                    if (t_norm and m["tech_ref"] == t_norm) or (t_leaf and m["tech_leaf"] == t_leaf)
                ]
                sig_matched = [
                    m for m in exact_tech
                    if (m["isig_ref"] and (m["isig_ref"] in target_paths or _ar_leaf(m["isig_ref"]) in target_leaves))
                    or (m["isig_group_ref"] and (m["isig_group_ref"] in target_paths or _ar_leaf(m["isig_group_ref"]) in target_leaves))
                    or (m["resolved_sys"] and (m["resolved_sys"] in target_paths or _ar_leaf(m["resolved_sys"]) in target_leaves))
                ]
                if sig_matched:
                    return sig_matched[0]
                if len(exact_tech) == 1 and not (exact_tech[0]["isig_ref"] or exact_tech[0]["isig_group_ref"]):
                    return exact_tech[0]
                return None

            steps: List[RteTransformerStepModel] = []
            exec_despite_unavail = bool(dt_xfrm.execute_despite_data_unavailability) if dt_xfrm is not None else False
            if dt_xfrm is not None and dt_xfrm.transformer_chain_refs:
                for tech_ref in dt_xfrm.transformer_chain_refs:
                    t_norm = _norm_path(tech_ref)
                    tech = swc_index.xfrm_tech_by_path.get(t_norm)
                    if tech is None:
                        tl = _ar_leaf(t_norm)
                        tech = next((v for v in swc_index.xfrm_tech_by_path.values() if v.short_name == tl), None)
                    t_name = tech.short_name if tech is not None else _ar_leaf(t_norm)
                    ecuc_m = _match_ecuc_xfrm(t_norm, t_name)
                    mapped_mod = ecuc_m["module_name"] if ecuc_m else ""
                    protocol = tech.protocol if tech is not None else mapped_mod
                    xclass = (tech.transformer_class if tech is not None else "") or (
                        "SAFETY" if mapped_mod.upper() == "E2EXF" else ("SERIALIZER" if mapped_mod.upper() == "COMXF" else "CUSTOM")
                    )
                    pfx, hdr, is_ser = _classify_xfrm_module(protocol, xclass, mapped_mod)
                    tx_fn = ecuc_m["tx_entry"] if (ecuc_m and ecuc_m.get("tx_entry")) else ""
                    rx_fn = ecuc_m["rx_entry"] if (ecuc_m and ecuc_m.get("rx_entry")) else ""
                    dir_mapped = bool(tx_fn) if direction == "TX" else bool(rx_fn)
                    if not tx_fn:
                        tx_fn = f"{pfx}_{t_name}_{target_suffix}"
                    if not rx_fn:
                        rx_fn = f"{pfx}_Inv_{t_name}_{target_suffix}"
                    if not dir_mapped and report is not None:
                        report.add_swc_input_warning(
                            "RTE_XFRM_MAPPING_MISSING",
                            f"转换链步骤 '{t_name}'（目标 '{target_name}'，方向 {direction}）缺少 ECUC XfrmImplementationMapping，已按 '{tx_fn if direction == 'TX' else rx_fn}' 合成原型",
                        )
                    d_ids: List[int] = []
                    d_len_bits: Optional[int] = None
                    for sp in sig_props:
                        if not sp.transformer_ref or sp.transformer_ref == t_norm or _ar_leaf(sp.transformer_ref) == t_name:
                            if sp.data_ids:
                                d_ids = list(sp.data_ids)
                            if sp.data_length_bits is not None:
                                d_len_bits = sp.data_length_bits
                    hdr_bytes = ((tech.header_length_bits + 7) // 8) if (tech is not None and tech.header_length_bits > 0) else 0
                    steps.append(
                        RteTransformerStepModel(
                            short_name=t_name,
                            transformer_class=xclass or "CUSTOM",
                            protocol=protocol,
                            module_prefix=pfx,
                            header_name=hdr,
                            tx_function=tx_fn,
                            rx_function=rx_fn,
                            in_place=bool(tech.in_place) if tech is not None else True,
                            header_length_bytes=hdr_bytes,
                            is_serializer=is_ser,
                            e2e_profile=tech.e2e_profile if tech is not None else "",
                            data_ids=d_ids,
                            data_length_bits=d_len_bits,
                            ecuc_mapped=dir_mapped,
                        )
                    )
            else:
                # Fallback: orphan ECUC XfrmImplementationMapping targeting this signal/group without DATA-TRANSFORMATION
                matched_ecuc = [
                    m for m in xfrm_mappings
                    if (m["isig_ref"] and (m["isig_ref"] in target_paths or _ar_leaf(m["isig_ref"]) in target_leaves))
                    or (m["isig_group_ref"] and (m["isig_group_ref"] in target_paths or _ar_leaf(m["isig_group_ref"]) in target_leaves))
                    or (m["resolved_sys"] and (m["resolved_sys"] in target_paths or _ar_leaf(m["resolved_sys"]) in target_leaves))
                ]
                # Order SERIALIZER (ComXf) before SAFETY (E2EXf)
                def _ecuc_sort_key(m: Dict[str, Any]) -> Tuple[int, str, str]:
                    mu = m["module_name"].upper()
                    rank = 0 if "COM" in mu or "SOMEIP" in mu else (1 if "E2E" in mu else 2)
                    return (rank, m["module_name"], m["short_name"])

                for m in sorted(matched_ecuc, key=_ecuc_sort_key):
                    pfx, hdr, is_ser = _classify_xfrm_module(m["module_name"], "", m["module_name"])
                    xclass = "SAFETY" if pfx == "E2EXf" else ("SERIALIZER" if is_ser else "CUSTOM")
                    tx_fn = m["tx_entry"] or f"{pfx}_{m['short_name']}_{target_suffix}"
                    rx_fn = m["rx_entry"] or f"{pfx}_Inv_{m['short_name']}_{target_suffix}"
                    steps.append(
                        RteTransformerStepModel(
                            short_name=m["tech_leaf"] or m["short_name"],
                            transformer_class=xclass,
                            protocol=m["module_name"],
                            module_prefix=pfx,
                            header_name=hdr,
                            tx_function=tx_fn,
                            rx_function=rx_fn,
                            in_place=True,
                            is_serializer=is_ser,
                            ecuc_mapped=bool(m["tx_entry"] if direction == "TX" else m["rx_entry"]),
                        )
                    )

            buf_cands: List[int] = [cls._estimate_dt_bytes(swc_index, dt_obj)]
            if target_entry.get("byte_length"):
                buf_cands.append(int(target_entry["byte_length"]))
            if isig_path and isig_path in swc_index.isignal_bit_length:
                buf_cands.append((swc_index.isignal_bit_length[isig_path] + 7) // 8)
            for st in steps:
                if st.data_length_bits:
                    buf_cands.append((st.data_length_bits + 7) // 8)
            hdr_total = sum(st.header_length_bytes for st in steps)
            buf_size = max(max(buf_cands, default=8), buf_cands[0] + hdr_total, 8)
            return steps, buf_size, exec_despite_unavail

        # Track custom ComNotification names & LdCom channels
        com_cbk_name_map: Dict[str, str] = {}
        ldcom_ch_map: Dict[str, LdComChannelModel] = {}
        has_transformers = False

        # Resolve owner OsApplication for each SWC instance
        swc_app_map: Dict[str, Tuple[str, int]] = {}
        for proto_name, _ecuc, _stype in swc_instances_ecuc:
            tlist = swc_inst_tasks.get(proto_name, [])
            chosen_app = next((task_to_app[t] for t in tlist if t in task_to_app), None)
            if not chosen_app:
                core_guess = cls._core_num(proto_name, 0)
                chosen_app = next((a for a, c in app_to_core.items() if c == core_guess), default_app)
            swc_app_map[proto_name] = (chosen_app, app_to_core.get(chosen_app, cls._core_num(chosen_app, 0)))

        # Build SwcComponentModels and collect shared buffers & used data types
        swc_components: List[SwcComponentModel] = []
        shared_buf_map: Dict[str, SwcSharedBufferModel] = {}
        queue_buf_map: Dict[str, SwcQueueBufferModel] = {}
        com_cbk_map: Dict[str, List[EventTriggerTarget]] = {}
        referenced_type_names: Set[str] = set()

        def _append_unique_targets(dst: List[EventTriggerTarget], items: Sequence[EventTriggerTarget]) -> None:
            seen = {(t.task_name, t.os_event) for t in dst}
            for item in items:
                k = (item.task_name, item.os_event)
                if k not in seen:
                    seen.add(k)
                    dst.append(item)

        def _lookup_dre(comp_name: str, port_name: str, de_name: str) -> List[EventTriggerTarget]:
            out: List[EventTriggerTarget] = []
            _append_unique_targets(out, dre_targets.get((comp_name, port_name, de_name), []))
            _append_unique_targets(out, dre_targets.get((comp_name, port_name, ""), []))
            return out

        def _lookup_modesw(comp_name: str, port_name: str, mg_name: str) -> List[EventTriggerTarget]:
            out: List[EventTriggerTarget] = []
            _append_unique_targets(out, modesw_targets.get((comp_name, port_name, mg_name), []))
            _append_unique_targets(out, modesw_targets.get((comp_name, port_name, ""), []))
            if not out:
                for (tc, tp, _), targets in modesw_targets.items():
                    if tc == comp_name and tp == port_name:
                        _append_unique_targets(out, targets)
            return out

        def _port_qlen(p_obj: Optional[Any], de_name: str) -> Tuple[bool, Optional[int]]:
            if p_obj is None:
                return False, None
            qmap = getattr(p_obj, "queue_length_by_de", {}) or {}
            if de_name in qmap:
                return True, qmap[de_name]
            if "*" in qmap:
                return True, qmap["*"]
            return bool(getattr(p_obj, "is_queued", False)), None

        def _normalize_queued_length(
            queued_flag: bool,
            primary_qlen: Optional[int],
            fallback_qlen: Optional[int],
        ) -> Tuple[bool, int, Optional[int]]:
            """Resolve ``(is_queued, effective_qlen, invalid_raw_qlen)`` for a queued S/R link."""
            raw_qlen = primary_qlen if primary_qlen is not None else fallback_qlen
            qlen = 1 if raw_qlen is None else raw_qlen
            if queued_flag and qlen <= 0:
                return False, 0, qlen
            return queued_flag, qlen, None

        def _resolve_server_runnable(prov_swc: Optional[SwcTypeData], prov_port_name: str, op_name: str) -> str:
            if prov_swc is None:
                return op_name
            oie_events = [ev for ev in prov_swc.events if ev.event_kind == "OPERATION-INVOKED-EVENT" and ev.runnable_symbol]
            # Exact (port, operation) match prevents misrouting multi-operation CS ports.
            for ev in oie_events:
                if _ar_leaf(ev.port_ref) == prov_port_name and _ar_leaf(ev.operation_ref) == op_name:
                    return ev.runnable_symbol
            # Partial fallbacks only when the event omitted the complementary ref.
            for ev in oie_events:
                if not _ar_leaf(ev.port_ref) and _ar_leaf(ev.operation_ref) == op_name:
                    return ev.runnable_symbol
            for ev in oie_events:
                if _ar_leaf(ev.port_ref) == prov_port_name and not _ar_leaf(ev.operation_ref):
                    return ev.runnable_symbol
            # ServiceComponent fallback: check runnables matching operation name
            for r in prov_swc.runnables:
                if r.short_name == op_name or r.symbol == op_name or r.short_name.endswith(f"_{op_name}"):
                    return r.symbol or r.short_name
            return ""

        # Precompute runnable accessed (port, element/op) sets per SWC instance
        inst_access_sets: Dict[str, Tuple[Set[Tuple[str, str]], Set[Tuple[str, str]], Set[Tuple[str, str]]]] = {}
        for proto_name, _ecuc, swc_type in swc_instances_ecuc:
            if swc_type is None:
                continue
            rd_set = {(a.port_ref.rsplit("/", 1)[-1], a.target_ref.rsplit("/", 1)[-1]) for r in swc_type.runnables for a in r.reads}
            wr_set = {(a.port_ref.rsplit("/", 1)[-1], a.target_ref.rsplit("/", 1)[-1]) for r in swc_type.runnables for a in r.writes}
            cs_set = {(c.port_ref.rsplit("/", 1)[-1], c.target_ref.rsplit("/", 1)[-1]) for r in swc_type.runnables for c in r.calls}
            inst_access_sets[proto_name] = (rd_set, wr_set, cs_set)

        def _req_de_accessed(req_c: str, req_p: str, de_name: str, prov_swc: Optional[SwcTypeData]) -> bool:
            r_sets = inst_access_sets.get(req_c)
            if r_sets is None:
                return True
            r_rd = r_sets[0]
            if not r_rd:
                return True
            if (req_p, de_name) in r_rd:
                return True
            req_swc = inst_swc_map.get(req_c) or swc_index.swc_types_by_name.get(req_c)
            if req_swc and req_p in req_swc.ports:
                r_iface = swc_index.interfaces_by_path.get(req_swc.ports[req_p].interface_ref.strip().rstrip("/"))
                if r_iface and len(r_iface.data_elements) == 1:
                    only_de = next(iter(r_iface.data_elements))
                    return (req_p, only_de) in r_rd
            return False

        memmap_managed_swcs = cls._collect_memmap_managed_swcs(managers.get("MemMap"))
        bsw_owned_memmap_names = (
            {bm.module_name for bm in bsw_modules}
            | {bm.api_name for bm in bsw_modules}
            | {
                m
                for m, mgr in managers.items()
                if getattr(mgr, "configuration", None) is not None
                and m not in {"MemMap", "EcuC", "vBaseEnv", "vLinkGen"}
            }
        )

        # Pre-plan cross-partition S/R IOC channels
        app_prot = cls._collect_os_app_protection(managers.get("Os"))
        os_ioc_catalog = cls._collect_os_ioc_channels(managers.get("Os"))
        ioc_by_rx: Dict[Tuple[str, str, str], RteIocChannelModel] = {}
        ioc_tx_map: Dict[Tuple[str, str, str], List[Tuple[str, Optional[int], str, str, str]]] = {}
        claimed_os_iocs: Set[str] = set()

        for req_c, _ecuc, req_swc in swc_instances_ecuc:
            if req_swc is None or req_c in inactive_components:
                continue
            req_rd_set = inst_access_sets.get(req_c, (set(), set(), set()))[0]
            req_app = swc_app_map.get(req_c, (default_app, 0))[0]
            for req_port in sorted(req_swc.ports.values(), key=lambda p: p.short_name):
                if req_port.direction not in ("R", "PR"):
                    continue
                iface = swc_index.interfaces_by_path.get(req_port.interface_ref.strip().rstrip("/")) if req_port.interface_ref else None
                if iface is None or iface.kind != "SR":
                    continue
                if _match_com_sig(req_c, req_swc.short_name, req_port.short_name, "RX") is not None:
                    continue
                req_conns = conn_by_req_all.get((req_c, req_port.short_name), [])
                if not req_conns:
                    continue

                for de_name, de in sorted(iface.data_elements.items()):
                    rx_accessed = (not req_rd_set) or ((req_port.short_name, de_name) in req_rd_set)
                    rx_has_dre = bool(_lookup_dre(req_c, req_port.short_name, de_name))
                    if not rx_accessed and not rx_has_dre:
                        continue

                    senders: List[Tuple[str, str, str, str]] = []
                    sender_queued = False
                    sender_qlen: Optional[int] = None
                    for ac in req_conns:
                        prov_c = ac.provider_comp_name
                        prov_p = ac.provider_port_name
                        prov_swc = inst_swc_map.get(prov_c)
                        if prov_c not in swc_app_map or prov_swc is None:
                            continue
                        prov_de = de_name
                        if prov_p in prov_swc.ports:
                            p_iface = swc_index.interfaces_by_path.get(
                                prov_swc.ports[prov_p].interface_ref.strip().rstrip("/")
                            )
                            if p_iface and prov_de not in p_iface.data_elements and p_iface.data_elements:
                                prov_de = next(iter(p_iface.data_elements))
                            pq, pl = _port_qlen(prov_swc.ports[prov_p], prov_de)
                            if pq:
                                sender_queued = True
                            if pl is not None and sender_qlen is None:
                                sender_qlen = pl
                        p_app = swc_app_map[prov_c][0]
                        senders.append((prov_c, prov_p, prov_de, p_app))

                    if not senders:
                        continue

                    self_queued, self_qlen = _port_qlen(req_port, de_name)
                    is_queued, qlen, _ = _normalize_queued_length(
                        bool(getattr(de, "is_queued", False) or self_queued or sender_queued),
                        self_qlen,
                        sender_qlen,
                    )

                    has_cross_part = any(p_app != req_app for _pc, _pp, _pde, p_app in senders)
                    if not has_cross_part:
                        continue

                    is_n_to_1 = len(senders) > 1
                    involved_apps = {req_app} | {p_app for _pc, _pp, _pde, p_app in senders}
                    needs_mp_ioc = bool(
                        meta is not None
                        and meta.enable_memory_protection
                        and any(
                            (not app_prot.get(a, (True, False))[0]) or app_prot.get(a, (True, False))[1]
                            for a in involved_apps
                        )
                    )
                    if is_queued:
                        use_ioc = bool(
                            (meta is not None and (meta.enforce_queued_ioc or meta.enforce_ioc))
                            or needs_mp_ioc
                            or is_n_to_1
                        )
                    else:
                        use_ioc = bool((meta is not None and meta.enforce_ioc) or needs_mp_ioc or is_n_to_1)
                    if not use_ioc:
                        continue

                    c_type = swc_index.resolve_c_type_name(de.type_ref, "uint8")
                    dt_obj = swc_index.resolve_impl_type(de.type_ref)
                    dt_ar_path = (
                        (dt_obj.ar_path if dt_obj is not None else "")
                        or (de.type_ref.strip().rstrip("/") if de.type_ref else "")
                    )
                    dt_short = dt_obj.short_name if dt_obj is not None and dt_obj.short_name else c_type
                    underlying_cat = cls._resolve_underlying_category(swc_index, dt_obj)
                    is_arr = underlying_cat == "ARRAY"
                    is_composite = underlying_cat in ("ARRAY", "STRUCTURE", "UNION")
                    resolved_raw_init = cls._resolve_raw_init_value(
                        req_port.init_values.get(de_name), de.type_ref, dt_obj, swc_index
                    )
                    init_lit = "{0}" if is_composite else cls._format_c_init_literal(resolved_raw_init, c_type)

                    canon = re.sub(r"[^A-Za-z0-9_]", "_", f"Rte_Ioc_{req_c}_{req_port.short_name}_{de_name}")
                    exp_sender_apps = {s_app for _pc, _pp, _pde, s_app in senders}
                    dt_names = {c_type, dt_short}
                    matched_name: Optional[str] = None
                    if canon in os_ioc_catalog and canon not in claimed_os_iocs:
                        matched_name = canon
                    else:
                        sem_matches = [
                            oname
                            for oname, oentry in os_ioc_catalog.items()
                            if oname not in claimed_os_iocs
                            and req_app in oentry["receiver_apps"]
                            and set(oentry["sender_apps"]) == exp_sender_apps
                            and (oentry["buffer_length"] > 0) == is_queued
                            and (
                                (oentry["data_type_name"] in dt_names)
                                or (dt_ar_path and oentry["data_type_ref"] == dt_ar_path)
                            )
                        ]
                        if len(sem_matches) == 1:
                            matched_name = sem_matches[0]

                    app_mismatch = False
                    queue_mismatch = False
                    pull_cb: Optional[str] = None
                    if matched_name is not None:
                        claimed_os_iocs.add(matched_name)
                        os_entry = os_ioc_catalog[matched_name]
                        app_mismatch = (req_app not in os_entry["receiver_apps"]) or (
                            not exp_sender_apps.issubset(set(os_entry["sender_apps"]))
                        )
                        queue_mismatch = (is_queued and os_entry["buffer_length"] != qlen) or (
                            not is_queued and os_entry["buffer_length"] > 0
                        )
                        if os_entry["receiver_pull_cbs"]:
                            pull_cb = os_entry["receiver_pull_cbs"][0]

                    channel_name = matched_name or canon
                    sender_endpoints = [(pc, pp, p_app, idx) for idx, (pc, pp, _pde, p_app) in enumerate(senders)]
                    ch_model = RteIocChannelModel(
                        channel_name=channel_name,
                        is_queued=is_queued,
                        queue_length=qlen if is_queued else 0,
                        is_n_to_1=is_n_to_1,
                        sender_endpoints=sender_endpoints,
                        receiver_comp=req_c,
                        receiver_port=req_port.short_name,
                        data_element_name=de_name,
                        receiver_os_app=req_app,
                        data_type_name=dt_short,
                        data_type_ar_path=dt_ar_path,
                        c_type=c_type,
                        is_composite=is_composite,
                        is_array=is_arr,
                        init_value=init_lit,
                        receiver_pull_cb=pull_cb,
                        matched_os_ioc_name=matched_name,
                        os_ioc_app_mismatch=app_mismatch,
                        os_ioc_queue_mismatch=queue_mismatch,
                    )
                    ioc_by_rx[(req_c, req_port.short_name, de_name)] = ch_model
                    for idx, (pc, pp, pde, _p_app) in enumerate(senders):
                        ioc_tx_map.setdefault((pc, pp, pde), []).append(
                            (channel_name, idx if is_n_to_1 else None, req_c, req_port.short_name, de_name)
                        )

                    if report is not None:
                        if matched_name is None:
                            report.add_swc_input_warning(
                                "RTE_IOC_CHANNEL_MISSING_IN_OS",
                                f"RTE 跨分区通信 '{req_c}.{req_port.short_name}.{de_name}' 需要 IOC 通道 '{channel_name}'，但 Os/OsIoc 中未配置",
                            )
                        if app_mismatch:
                            report.add_swc_input_warning(
                                "RTE_IOC_APP_MISMATCH",
                                f"Os IOC 通道 '{channel_name}' 的发送/接收 OsApplication 与 RTE 连接不匹配",
                            )
                        if queue_mismatch:
                            report.add_swc_input_warning(
                                "RTE_IOC_QUEUE_LENGTH_MISMATCH",
                                f"Os IOC 通道 '{channel_name}' 的队列长度配置与 RTE 端口不匹配（期望 {qlen if is_queued else 0}）",
                            )

        for proto_name, _ecuc, swc_type in swc_instances_ecuc:
            if swc_type is None:
                continue
            app_name, core_id = swc_app_map.get(proto_name, (default_app, 0))
            rd_set, wr_set, cs_set = inst_access_sets.get(proto_name, (set(), set(), set()))
            reads: List[SwcDataEndpointModel] = []
            writes: List[SwcDataEndpointModel] = []
            calls: List[SwcClientCallModel] = []
            mode_points: List[SwcModePointModel] = []
            swc_ref_dts: List[SwcDataType] = []
            swc_app_errors_map: Dict[str, int] = {}
            swc_raw_type_refs: List[str] = []

            for dt_ref in getattr(swc_type, "included_data_type_refs", []) or []:
                swc_raw_type_refs.append(dt_ref)
                inc_dt = swc_index.resolve_impl_type(dt_ref)
                if inc_dt is not None:
                    swc_ref_dts.append(inc_dt)
                    if inc_dt.short_name not in _STD_PRIMITIVE_TYPES:
                        referenced_type_names.add(inc_dt.short_name)

            for port in sorted(swc_type.ports.values(), key=lambda p: p.short_name):
                iface = swc_index.interfaces_by_path.get(port.interface_ref.strip().rstrip("/")) if port.interface_ref else None
                if iface is None:
                    continue

                if iface.kind == "SR":
                    is_comp_active = proto_name not in inactive_components
                    if port.direction == "P":
                        sr_dirs = ("TX",)
                    elif port.direction == "R":
                        sr_dirs = ("RX",)
                    else:
                        pr_dirs: List[str] = []
                        if (
                            any(pn == port.short_name for pn, _ in wr_set)
                            or (proto_name, port.short_name) in conn_by_prov
                            or (
                                is_comp_active
                                and _match_comm_target(proto_name, swc_type.short_name, port.short_name, "TX")[1] is not None
                            )
                        ):
                            pr_dirs.append("TX")
                        if (
                            any(pn == port.short_name for pn, _ in rd_set)
                            or (proto_name, port.short_name) in conn_by_req
                            or any((proto_name, port.short_name, dn) in ioc_by_rx for dn in iface.data_elements)
                            or (
                                is_comp_active
                                and _match_comm_target(proto_name, swc_type.short_name, port.short_name, "RX")[1] is not None
                            )
                        ):
                            pr_dirs.append("RX")
                        sr_dirs = tuple(pr_dirs) if pr_dirs else ("TX", "RX")
                    for direction in sr_dirs:
                        com_rec, com_entry = (
                            _match_comm_target(proto_name, swc_type.short_name, port.short_name, direction)
                            if is_comp_active
                            else (None, None)
                        )

                        for de_name, de in sorted(iface.data_elements.items()):
                            is_accessed = (
                                ((not rd_set) or ((port.short_name, de_name) in rd_set))
                                if direction == "RX"
                                else ((not wr_set) or ((port.short_name, de_name) in wr_set))
                            )
                            c_type = swc_index.resolve_c_type_name(de.type_ref, "uint8")
                            if de.type_ref:
                                swc_raw_type_refs.append(de.type_ref)
                            dt_obj = swc_index.resolve_impl_type(de.type_ref)
                            if dt_obj is not None:
                                swc_ref_dts.append(dt_obj)
                                if is_accessed and dt_obj.short_name not in _STD_PRIMITIVE_TYPES:
                                    referenced_type_names.add(dt_obj.short_name)
                            underlying_cat = cls._resolve_underlying_category(swc_index, dt_obj)
                            is_arr = underlying_cat == "ARRAY"
                            is_composite = underlying_cat in ("ARRAY", "STRUCTURE", "UNION")
                            resolved_raw_init = cls._resolve_raw_init_value(
                                port.init_values.get(de_name), de.type_ref, dt_obj, swc_index
                            )
                            init_lit = "{0}" if is_composite else cls._format_c_init_literal(resolved_raw_init, c_type)

                            self_queued, self_qlen = _port_qlen(port, de_name)
                            peer_queued = False
                            peer_qlen: Optional[int] = None
                            if direction == "TX":
                                for ac in conn_by_prov.get((proto_name, port.short_name), []):
                                    r_swc = inst_swc_map.get(ac.requester_comp_name) or swc_index.swc_types_by_name.get(ac.requester_comp_name)
                                    r_port = r_swc.ports.get(ac.requester_port_name) if r_swc else None
                                    rq, rl = _port_qlen(r_port, de_name)
                                    if rq:
                                        peer_queued = True
                                    if rl is not None and peer_qlen is None:
                                        peer_qlen = rl
                            else:
                                ac_r = conn_by_req.get((proto_name, port.short_name))
                                if ac_r is not None:
                                    p_swc = inst_swc_map.get(ac_r.provider_comp_name) or swc_index.swc_types_by_name.get(ac_r.provider_comp_name)
                                    p_port = p_swc.ports.get(ac_r.provider_port_name) if p_swc else None
                                    pq, pl = _port_qlen(p_port, de_name)
                                    if pq:
                                        peer_queued = True
                                    if pl is not None:
                                        peer_qlen = pl

                            is_queued_raw = bool(getattr(de, "is_queued", False) or self_queued or peer_queued)
                            primary_qlen, fallback_qlen = (
                                (self_qlen, peer_qlen) if direction == "RX" else (peer_qlen, self_qlen)
                            )
                            is_queued, qlen, invalid_qlen = _normalize_queued_length(
                                is_queued_raw, primary_qlen, fallback_qlen
                            )
                            if invalid_qlen is not None and is_accessed and report is not None:
                                msg = (
                                    f"SWC '{proto_name}' 队列端口 '{port.short_name}.{de_name}' 的 "
                                    f"QUEUE-LENGTH={invalid_qlen} 非法（必须 > 0），已跳过队列缓冲生成"
                                )
                                report.errors.append(msg)
                                report.add_swc_input_warning("QUEUED_SR_INVALID_LENGTH", msg)

                            binding_kind = "UNCONNECTED"
                            shared_var = ""
                            queue_var = ""
                            com_sig_name = ""
                            com_sig_macro = ""
                            com_sg_array_access = False
                            com_group_signals: List[ComGroupSignalBindingModel] = []
                            ldcom_pdu_name = ""
                            ldcom_pdu_macro = ""
                            ldcom_api_type = ""
                            xfrm_chain: List[RteTransformerStepModel] = []
                            xfrm_buf_size = 0
                            exec_despite_unavail = False
                            ioc_channel_name = ""
                            ioc_sender_id: Optional[int] = None
                            ioc_targets: List[Tuple[str, Optional[int]]] = []
                            trig_targets: List[EventTriggerTarget] = []

                            if is_accessed and is_comp_active and com_entry is not None:
                                xfrm_chain, xfrm_buf_size, exec_despite_unavail = _resolve_transformer_chain(
                                    com_rec, com_entry, direction, dt_obj, port.short_name
                                )
                                if xfrm_chain:
                                    has_transformers = True
                                entry_kind = com_entry.get("kind", "COM_SIGNAL")

                                if entry_kind == "LDCOM_IPDU":
                                    binding_kind = "LDCOM"
                                    ldcom_pdu_name = com_entry["name"]
                                    ldcom_pdu_macro = com_entry["macro"]
                                    ldcom_api_type = com_entry.get("api_type", "LDCOM_IF")
                                    pdu_len = max(
                                        int(com_entry.get("byte_length") or 0),
                                        xfrm_buf_size or cls._estimate_dt_bytes(swc_index, dt_obj),
                                    )
                                    xfrm_buf_size = max(xfrm_buf_size, pdu_len)
                                    raw_cbks = com_entry.get("callbacks", {}) or {}
                                    if report is not None:
                                        for cb_k, cb_v in raw_cbks.items():
                                            if cb_v and not cb_v.startswith("Rte_LdComCbk"):
                                                report.add_swc_input_warning(
                                                    "RTE_LDCOM_CALLBACK_MISMATCH",
                                                    f"LdComIPdu '{ldcom_pdu_name}' 的回调 {cb_k}='{cb_v}' 不符合 AUTOSAR 'Rte_LdComCbk*' 命名规范",
                                                )
                                    rx_dres = _lookup_dre(proto_name, port.short_name, de_name) if direction == "RX" else []
                                    ch_m = ldcom_ch_map.get(ldcom_pdu_name)
                                    if ch_m is None:
                                        if ldcom_api_type == "LDCOM_TP":
                                            ch_m = LdComChannelModel(
                                                pdu_name=ldcom_pdu_name,
                                                pdu_macro=ldcom_pdu_macro,
                                                direction=direction,
                                                api_type=ldcom_api_type,
                                                buffer_size=pdu_len,
                                                is_queued=bool(is_queued and direction == "RX"),
                                                queue_length=(qlen if (is_queued and direction == "RX") else 0),
                                                owner_os_application=app_name,
                                                tp_start_of_reception_cbk=(
                                                    raw_cbks.get("tp_start_of_reception")
                                                    or (f"Rte_LdComCbkStartOfReception_{ldcom_pdu_name}" if direction == "RX" else "")
                                                ),
                                                tp_copy_rx_data_cbk=(
                                                    raw_cbks.get("tp_copy_rx_data")
                                                    or (f"Rte_LdComCbkCopyRxData_{ldcom_pdu_name}" if direction == "RX" else "")
                                                ),
                                                tp_rx_indication_cbk=(
                                                    raw_cbks.get("tp_rx_indication")
                                                    or (f"Rte_LdComCbkTpRxIndication_{ldcom_pdu_name}" if direction == "RX" else "")
                                                ),
                                                tp_copy_tx_data_cbk=(
                                                    raw_cbks.get("tp_copy_tx_data")
                                                    or (f"Rte_LdComCbkCopyTxData_{ldcom_pdu_name}" if direction == "TX" else "")
                                                ),
                                                tp_tx_confirmation_cbk=(
                                                    raw_cbks.get("tp_tx_confirmation")
                                                    or (f"Rte_LdComCbkTpTxConfirmation_{ldcom_pdu_name}" if direction == "TX" else "")
                                                ),
                                            )
                                        else:
                                            ch_m = LdComChannelModel(
                                                pdu_name=ldcom_pdu_name,
                                                pdu_macro=ldcom_pdu_macro,
                                                direction=direction,
                                                api_type=ldcom_api_type,
                                                buffer_size=pdu_len,
                                                is_queued=bool(is_queued and direction == "RX"),
                                                queue_length=(qlen if (is_queued and direction == "RX") else 0),
                                                owner_os_application=app_name,
                                                rx_indication_cbk=(
                                                    raw_cbks.get("rx_indication")
                                                    or (f"Rte_LdComCbkRxIndication_{ldcom_pdu_name}" if direction == "RX" else "")
                                                ),
                                                tx_confirmation_cbk=raw_cbks.get("tx_confirmation", ""),
                                                trigger_transmit_cbk=raw_cbks.get("trigger_transmit", ""),
                                            )
                                        ldcom_ch_map[ldcom_pdu_name] = ch_m
                                    else:
                                        ch_m.buffer_size = max(ch_m.buffer_size, pdu_len)
                                    if rx_dres:
                                        _append_unique_targets(ch_m.targets, rx_dres)

                                elif entry_kind == "COM_SIGNAL_GROUP":
                                    binding_kind = "COM_SIGNAL_GROUP"
                                    com_sig_name = com_entry["name"]
                                    com_sig_macro = com_entry["macro"]
                                    com_sg_array_access = bool(com_entry.get("array_access", False) or xfrm_chain)
                                    if com_sg_array_access:
                                        if (
                                            not com_entry.get("com_enable_sg_array_api", False)
                                            or not com_entry.get("array_access", False)
                                        ) and report is not None:
                                            report.add_swc_input_warning(
                                                "RTE_SG_ARRAY_API_DISABLED",
                                                f"ComSignalGroup '{com_sig_name}' 需要 Array API 访问（已挂载转换器或 ArrayAccess），但 ComEnableSignalGroupArrayApi / ComSignalGroupArrayAccess 未全部启用",
                                            )
                                    else:
                                        # Bind struct fields / array elements to ComGroupSignals for shadow buffer mode
                                        u_dt = dt_obj
                                        seen_udt: Set[str] = set()
                                        while (
                                            u_dt is not None
                                            and u_dt.category == "TYPE_REFERENCE"
                                            and u_dt.impl_type_ref
                                            and u_dt.ar_path not in seen_udt
                                        ):
                                            seen_udt.add(u_dt.ar_path)
                                            nxt_dt = swc_index.resolve_impl_type(u_dt.impl_type_ref)
                                            if nxt_dt is None:
                                                break
                                            u_dt = nxt_dt
                                        gsigs = list(com_entry.get("group_signals", []) or [])
                                        gsig_by_sys = {g["resolved_sys"]: g for g in gsigs if g.get("resolved_sys")}
                                        gsig_by_sys_leaf = {_ar_leaf(g["resolved_sys"]): g for g in gsigs if g.get("resolved_sys")}
                                        gsig_by_name = {g["name"]: g for g in gsigs}
                                        elem_sig_map = (com_rec.get("element_signal_map", {}) or {}) if com_rec else {}

                                        def _find_gsig(key_name: str, fallback_idx: Optional[int] = None) -> Optional[Dict[str, Any]]:
                                            if key_name in elem_sig_map:
                                                mref = elem_sig_map[key_name]
                                                hit = gsig_by_sys.get(mref) or gsig_by_sys_leaf.get(_ar_leaf(mref))
                                                if hit is not None:
                                                    return hit
                                            if key_name in gsig_by_name:
                                                return gsig_by_name[key_name]
                                            if key_name in gsig_by_sys_leaf:
                                                return gsig_by_sys_leaf[key_name]
                                            for g in gsigs:
                                                if g["name"].endswith(f"_{key_name}") or g["name"].lower().endswith(key_name.lower()):
                                                    return g
                                            if fallback_idx is not None and len(gsigs) > fallback_idx:
                                                return gsigs[fallback_idx]
                                            return None

                                        if u_dt is not None and u_dt.category in ("STRUCTURE", "UNION") and u_dt.fields:
                                            for f_idx, fld in enumerate(u_dt.fields):
                                                ghit = _find_gsig(fld.name, f_idx if len(gsigs) == len(u_dt.fields) else None)
                                                if ghit is None:
                                                    if report is not None:
                                                        report.add_swc_input_warning(
                                                            "RTE_SG_MEMBER_UNMAPPED",
                                                            f"ComSignalGroup '{com_sig_name}' 的成员 '{fld.name}' 未匹配到对应的 ComGroupSignal",
                                                        )
                                                    continue
                                                fld_dt = swc_index.resolve_impl_type(fld.type_ref) if fld.type_ref else None
                                                fld_ctype = swc_index.resolve_c_type_name(fld.type_ref, "uint8")
                                                fld_is_arr = bool(
                                                    (fld.array_size is not None and fld.array_size > 0)
                                                    or cls._resolve_underlying_category(swc_index, fld_dt) == "ARRAY"
                                                )
                                                com_group_signals.append(
                                                    ComGroupSignalBindingModel(
                                                        group_signal_name=ghit["name"],
                                                        group_signal_macro=ghit["macro"],
                                                        field_name=fld.name,
                                                        is_array_field=fld_is_arr,
                                                        field_c_type=fld_ctype,
                                                        system_signal_name=_ar_leaf(ghit.get("resolved_sys", "")),
                                                    )
                                                )
                                        elif u_dt is not None and u_dt.category == "ARRAY" and (u_dt.array_size or 0) > 0:
                                            elem_ctype = swc_index.resolve_c_type_name(u_dt.element_type_ref, "uint8")
                                            for arr_idx in range(u_dt.array_size or 0):
                                                ghit = _find_gsig(str(arr_idx), arr_idx if len(gsigs) == (u_dt.array_size or 0) else None)
                                                if ghit is None:
                                                    if report is not None:
                                                        report.add_swc_input_warning(
                                                            "RTE_SG_MEMBER_UNMAPPED",
                                                            f"ComSignalGroup '{com_sig_name}' 的数组元素 [{arr_idx}] 未匹配到对应的 ComGroupSignal",
                                                        )
                                                    continue
                                                com_group_signals.append(
                                                    ComGroupSignalBindingModel(
                                                        group_signal_name=ghit["name"],
                                                        group_signal_macro=ghit["macro"],
                                                        array_index=arr_idx,
                                                        is_array_field=False,
                                                        field_c_type=elem_ctype,
                                                        system_signal_name=_ar_leaf(ghit.get("resolved_sys", "")),
                                                    )
                                                )
                                    if direction == "RX" and com_sig_name:
                                        if com_entry.get("notification"):
                                            com_cbk_name_map[com_sig_name] = com_entry["notification"]
                                        rx_dres = _lookup_dre(proto_name, port.short_name, de_name)
                                        if rx_dres:
                                            _append_unique_targets(com_cbk_map.setdefault(com_sig_name, []), rx_dres)

                                else:
                                    binding_kind = "COM"
                                    com_sig_name = com_entry["name"]
                                    com_sig_macro = com_entry["macro"]
                                    if direction == "RX" and com_sig_name:
                                        if com_entry.get("notification"):
                                            com_cbk_name_map[com_sig_name] = com_entry["notification"]
                                        rx_dres = _lookup_dre(proto_name, port.short_name, de_name)
                                        if rx_dres:
                                            _append_unique_targets(com_cbk_map.setdefault(com_sig_name, []), rx_dres)
                            elif is_accessed and is_comp_active and direction == "TX" and (proto_name, port.short_name) in conn_by_prov:
                                for ac in conn_by_prov[(proto_name, port.short_name)]:
                                    _append_unique_targets(
                                        trig_targets,
                                        _lookup_dre(ac.requester_comp_name, ac.requester_port_name, de_name),
                                    )
                                tx_ioc_entries = ioc_tx_map.get((proto_name, port.short_name, de_name), [])
                                if tx_ioc_entries:
                                    ioc_rx_keys = {(rc, rp) for _cn, _sid, rc, rp, _rde in tx_ioc_entries}
                                    tx_ioc_targets = [(cn, sid) for cn, sid, _rc, _rp, _rde in tx_ioc_entries]
                                    has_local_consumer = any(
                                        (ac.requester_comp_name, ac.requester_port_name) not in ioc_rx_keys
                                        and (
                                            is_queued
                                            or bool(_lookup_dre(ac.requester_comp_name, ac.requester_port_name, de_name))
                                            or _req_de_accessed(ac.requester_comp_name, ac.requester_port_name, de_name, swc_type)
                                        )
                                        for ac in conn_by_prov[(proto_name, port.short_name)]
                                    )
                                    ioc_channel_name = tx_ioc_targets[0][0]
                                    ioc_sender_id = tx_ioc_targets[0][1]
                                    ioc_targets = tx_ioc_targets
                                    if has_local_consumer:
                                        binding_kind = "INTER_SWC"
                                        if is_queued:
                                            queue_var = f"Rte_Q_{proto_name}_{port.short_name}_{de_name}"
                                            q_type = f"Rte_QType_{proto_name}_{port.short_name}_{de_name}"
                                            queue_buf_map.setdefault(
                                                queue_var,
                                                SwcQueueBufferModel(
                                                    var_name=queue_var,
                                                    type_name=q_type,
                                                    c_type=c_type,
                                                    queue_length=qlen,
                                                    owner_os_application=app_name,
                                                    is_composite=is_composite,
                                                    is_array=is_arr,
                                                ),
                                            )
                                        else:
                                            shared_var = f"Rte_{proto_name}_{port.short_name}_{de_name}"
                                            shared_buf_map.setdefault(
                                                shared_var,
                                                SwcSharedBufferModel(
                                                    var_name=shared_var,
                                                    c_type=c_type,
                                                    init_value=init_lit,
                                                    owner_os_application=app_name,
                                                    is_composite=is_composite,
                                                ),
                                            )
                                    else:
                                        binding_kind = "IOC"
                                else:
                                    has_consumer = is_queued or bool(trig_targets) or any(
                                        _req_de_accessed(ac.requester_comp_name, ac.requester_port_name, de_name, swc_type)
                                        for ac in conn_by_prov[(proto_name, port.short_name)]
                                    )
                                    if has_consumer:
                                        binding_kind = "INTER_SWC"
                                        if is_queued:
                                            queue_var = f"Rte_Q_{proto_name}_{port.short_name}_{de_name}"
                                            q_type = f"Rte_QType_{proto_name}_{port.short_name}_{de_name}"
                                            queue_buf_map.setdefault(
                                                queue_var,
                                                SwcQueueBufferModel(
                                                    var_name=queue_var,
                                                    type_name=q_type,
                                                    c_type=c_type,
                                                    queue_length=qlen,
                                                    owner_os_application=app_name,
                                                    is_composite=is_composite,
                                                    is_array=is_arr,
                                                ),
                                            )
                                        else:
                                            shared_var = f"Rte_{proto_name}_{port.short_name}_{de_name}"
                                            shared_buf_map.setdefault(
                                                shared_var,
                                                SwcSharedBufferModel(
                                                    var_name=shared_var,
                                                    c_type=c_type,
                                                    init_value=init_lit,
                                                    owner_os_application=app_name,
                                                    is_composite=is_composite,
                                                ),
                                            )
                            elif is_accessed and is_comp_active and direction == "RX" and (proto_name, port.short_name, de_name) in ioc_by_rx:
                                rx_ioc = ioc_by_rx[(proto_name, port.short_name, de_name)]
                                binding_kind = "IOC"
                                ioc_channel_name = rx_ioc.channel_name
                                ioc_sender_id = None
                                ioc_targets = [(rx_ioc.channel_name, None)]
                            elif is_accessed and is_comp_active and direction == "RX" and (proto_name, port.short_name) in conn_by_req:
                                ac = conn_by_req[(proto_name, port.short_name)]
                                prov_c = ac.provider_comp_name
                                prov_p = ac.provider_port_name
                                prov_swc = inst_swc_map.get(prov_c) or swc_index.swc_types_by_name.get(prov_c)
                                prov_de = de_name
                                if prov_swc and prov_p in prov_swc.ports:
                                    p_iface = swc_index.interfaces_by_path.get(prov_swc.ports[prov_p].interface_ref.strip().rstrip("/"))
                                    if p_iface and prov_de not in p_iface.data_elements and p_iface.data_elements:
                                        prov_de = next(iter(p_iface.data_elements))
                                binding_kind = "INTER_SWC"
                                prov_app = swc_app_map.get(prov_c, (app_name, core_id))[0]
                                if is_queued:
                                    queue_var = f"Rte_Q_{prov_c}_{prov_p}_{prov_de}"
                                    q_type = f"Rte_QType_{prov_c}_{prov_p}_{prov_de}"
                                    queue_buf_map.setdefault(
                                        queue_var,
                                        SwcQueueBufferModel(
                                            var_name=queue_var,
                                            type_name=q_type,
                                            c_type=c_type,
                                            queue_length=qlen,
                                            owner_os_application=prov_app,
                                            is_composite=is_composite,
                                            is_array=is_arr,
                                        ),
                                    )
                                else:
                                    shared_var = f"Rte_{prov_c}_{prov_p}_{prov_de}"
                                    shared_buf_map.setdefault(
                                        shared_var,
                                        SwcSharedBufferModel(
                                            var_name=shared_var,
                                            c_type=c_type,
                                            init_value=init_lit,
                                            owner_os_application=prov_app,
                                            is_composite=is_composite,
                                        ),
                                    )

                            record = getattr(port, "record_values", {}).get(de_name)
                            if record and shared_var in shared_buf_map:
                                buffer = shared_buf_map[shared_var]
                                if direction == "TX" or not buffer.record_values:
                                    buffer.record_values = list(record)

                            ep = SwcDataEndpointModel(
                                component_name=proto_name,
                                swc_type_name=swc_type.short_name,
                                port_name=port.short_name,
                                data_element_name=de_name,
                                direction=direction,
                                c_type=c_type,
                                init_value=init_lit,
                                binding_kind=binding_kind,
                                com_signal_name=com_sig_name,
                                com_signal_macro=com_sig_macro,
                                com_sg_array_access=com_sg_array_access,
                                com_group_signals=com_group_signals,
                                ldcom_pdu_name=ldcom_pdu_name,
                                ldcom_pdu_macro=ldcom_pdu_macro,
                                ldcom_api_type=ldcom_api_type,
                                transformer_chain=xfrm_chain,
                                transformer_buffer_size=xfrm_buf_size,
                                execute_despite_data_unavailability=exec_despite_unavail,
                                shared_var_name=shared_var,
                                is_array=is_arr,
                                is_composite=is_composite,
                                is_queued=is_queued,
                                queue_length=qlen if is_queued else 0,
                                queue_var_name=queue_var,
                                trigger_targets=trig_targets,
                                is_accessed=is_accessed,
                                has_init_value=(de_name in (getattr(port, "init_values", {}) or {})),
                                ioc_channel_name=ioc_channel_name,
                                ioc_sender_id=ioc_sender_id,
                                ioc_targets=ioc_targets,
                            )
                            if direction == "TX":
                                writes.append(ep)
                            else:
                                reads.append(ep)

                elif iface.kind == "CS":
                    provided = {
                        _ar_leaf(ev.operation_ref) for ev in swc_type.events
                        if ev.event_kind == "OPERATION-INVOKED-EVENT" and _ar_leaf(ev.port_ref) == port.short_name
                    }
                    requested = {op for pn, op in cs_set if pn == port.short_name}
                    operations = (
                        requested if port.direction == "R"
                        else ((provided | requested) if port.direction == "PR" else provided)
                    )
                    possible = {
                        error for op_name, op in iface.operations.items() if op_name in operations
                        for error in getattr(op, "error_names", [])
                    }
                    for err_name, err_code in getattr(iface, "application_errors", []) or []:
                        # The success code is implicit even if POSSIBLE-ERROR-REFS
                        # enumerates only failure cases.
                        if possible and err_code != 0 and err_name not in possible:
                            continue
                        swc_app_errors_map.setdefault(f"RTE_E_{iface.short_name}_{err_name}", err_code)
                    for op in iface.operations.values():
                        for arg in op.arguments:
                            if arg.type_ref:
                                swc_raw_type_refs.append(arg.type_ref)
                    if port.direction == "P":
                        continue
                    ac = None if proto_name in inactive_components else conn_by_req.get((proto_name, port.short_name))
                    prov_c = ac.provider_comp_name if ac else ""
                    prov_p = ac.provider_port_name if ac else ""
                    prov_swc = (inst_swc_map.get(prov_c) or swc_index.swc_types_by_name.get(prov_c)) if prov_c else None
                    port_def_args: List[str] = []
                    if prov_swc and prov_p in prov_swc.ports:
                        for vt_ref, val in prov_swc.ports[prov_p].port_arg_values:
                            vt_type = swc_index.resolve_c_type_name(vt_ref, "uint8")
                            vt_dt = swc_index.resolve_impl_type(vt_ref)
                            if vt_dt is not None:
                                swc_ref_dts.append(vt_dt)
                            port_def_args.append(cls._format_c_init_literal(val, vt_type))

                    for op_name, op in sorted(iface.operations.items()):
                        if (cs_set or port.direction == "PR") and (port.short_name, op_name) not in cs_set:
                            continue
                        args_m: List[SwcClientCallArgModel] = []
                        for arg in op.arguments:
                            at = swc_index.resolve_c_type_name(arg.type_ref, "uint8")
                            dt_obj = swc_index.resolve_impl_type(arg.type_ref)
                            if dt_obj is not None:
                                swc_ref_dts.append(dt_obj)
                                if dt_obj.short_name not in _STD_PRIMITIVE_TYPES:
                                    referenced_type_names.add(dt_obj.short_name)
                            args_m.append(SwcClientCallArgModel(name=arg.name, c_type=at, direction=arg.direction))
                        server_sym = _resolve_server_runnable(prov_swc, prov_p, op_name) if ac else ""
                        server_handle = (
                            f"Rte_Inst_{_c_ident(prov_c)}"
                            if (ac is not None and prov_swc is not None and prov_swc.short_name in multi_inst_types)
                            else ""
                        )
                        calls.append(
                            SwcClientCallModel(
                                component_name=proto_name,
                                swc_type_name=swc_type.short_name,
                                port_name=port.short_name,
                                operation_name=op_name,
                                connected=ac is not None and bool(server_sym),
                                server_component_name=prov_c,
                                server_port_name=prov_p,
                                server_symbol=server_sym,
                                server_instance_handle=server_handle,
                                port_defined_args=list(port_def_args),
                                arguments=args_m,
                                has_errors=op.has_errors,
                            )
                        )

                elif iface.kind == "MODE":
                    mg = swc_index.mode_groups_by_path.get(iface.mode_group_ref.strip().rstrip("/"))
                    mg_proto_name = iface.mode_group_prototype_name or (mg.short_name if mg else iface.mode_group_name) or port.short_name
                    mg_decl_name = (mg.short_name if mg else iface.mode_group_name) or mg_proto_name
                    mode_vals = (
                        list(mg.mode_values)
                        if (mg and getattr(mg, "mode_values", None))
                        else [(m, idx) for idx, m in enumerate(mg.modes if mg else [])]
                    )
                    mode_impl_ref = swc_index.mode_request_type_map.get(mg.ar_path, "") if mg else ""
                    mode_dt = swc_index.resolve_impl_type(mode_impl_ref) if mode_impl_ref else None
                    if mode_dt is not None:
                        swc_ref_dts.append(mode_dt)
                        if mode_dt.short_name not in _STD_PRIMITIVE_TYPES:
                            referenced_type_names.add(mode_dt.short_name)
                    mode_c_type = (
                        mode_dt.short_name
                        if (mode_dt is not None and mode_dt.short_name)
                        else f"Rte_ModeType_{mg_decl_name}"
                    )
                    mp_kind = "SWITCH" if port.direction == "P" else "ACCESS"
                    mp_triggers: List[EventTriggerTarget] = []
                    if mp_kind == "SWITCH" and proto_name not in inactive_components:
                        _append_unique_targets(mp_triggers, _lookup_modesw(proto_name, port.short_name, mg_proto_name))
                        _append_unique_targets(mp_triggers, _lookup_modesw(proto_name, port.short_name, mg_decl_name))
                        for ac in conn_by_prov.get((proto_name, port.short_name), []):
                            _append_unique_targets(
                                mp_triggers,
                                _lookup_modesw(ac.requester_comp_name, ac.requester_port_name, mg_proto_name),
                            )
                            _append_unique_targets(
                                mp_triggers,
                                _lookup_modesw(ac.requester_comp_name, ac.requester_port_name, mg_decl_name),
                            )
                    mode_points.append(
                        SwcModePointModel(
                            component_name=proto_name,
                            swc_type_name=swc_type.short_name,
                            port_name=port.short_name,
                            mode_group_name=mg_proto_name,
                            kind=mp_kind,
                            initial_mode=mg.initial_mode if mg else "",
                            modes=list(mg.modes) if mg else [],
                            trigger_targets=mp_triggers,
                            mode_decl_group_name=mg_decl_name,
                            mode_switch_ack=getattr(port, "mode_switch_ack", False),
                            mode_c_type=mode_c_type,
                            mode_values=mode_vals,
                            on_transition_value=getattr(mg, "on_transition_value", None) if mg else None,
                        )
                    )

            # Extract Per-Instance Memory (PIM), Inter-Runnable Variables (IRV), and Calibration Params
            is_multi = swc_type.short_name in multi_inst_types
            eff_inst_params = cls.resolve_effective_instance_params(
                project,
                pb_variant_name=(pb_spec.name if pb_spec is not None else ""),
            )
            inst_ident = _c_ident(proto_name)
            pim_models: List[SwcPimModel] = []
            for pm in getattr(swc_type, "pims", []) or []:
                if pm.is_ar_typed and pm.type_ref:
                    pm_c_type = swc_index.resolve_c_type_name(pm.type_ref, "uint8")
                    pm_dt = swc_index.resolve_impl_type(pm.type_ref)
                    if pm_dt is not None:
                        swc_ref_dts.append(pm_dt)
                        if pm_dt.short_name not in _STD_PRIMITIVE_TYPES:
                            referenced_type_names.add(pm_dt.short_name)
                    pm_cat = cls._resolve_underlying_category(swc_index, pm_dt)
                else:
                    pm_c_type = pm.type_decl or "uint8"
                    pm_cat = ""
                pm_is_arr = pm_cat == "ARRAY"
                pm_is_comp = pm_cat in ("ARRAY", "STRUCTURE", "UNION")
                if pm.init_value is not None:
                    pm_init: Optional[str] = (
                        "{0}" if pm_is_comp else cls._format_c_init_literal(pm.init_value, pm_c_type)
                    )
                else:
                    pm_init = None
                pim_var = f"Rte_{inst_ident}_{pm.short_name}" if is_multi else f"Rte_{swc_type.short_name}_{pm.short_name}"
                pim_models.append(
                    SwcPimModel(
                        short_name=pm.short_name,
                        swc_type_name=swc_type.short_name,
                        var_name=pim_var,
                        c_type=pm_c_type,
                        init_value=pm_init,
                        is_composite=pm_is_comp,
                        is_array=pm_is_arr,
                    )
                )

            irv_models: List[SwcIrvModel] = []
            for irv in getattr(swc_type, "irvs", []) or []:
                irv_c_type = swc_index.resolve_c_type_name(irv.type_ref, "uint8")
                irv_dt = swc_index.resolve_impl_type(irv.type_ref)
                if irv_dt is not None:
                    swc_ref_dts.append(irv_dt)
                    if irv_dt.short_name not in _STD_PRIMITIVE_TYPES:
                        referenced_type_names.add(irv_dt.short_name)
                irv_cat = cls._resolve_underlying_category(swc_index, irv_dt)
                irv_is_arr = irv_cat == "ARRAY"
                irv_is_comp = irv_cat in ("ARRAY", "STRUCTURE", "UNION")
                irv_init = "{0}" if irv_is_comp else cls._format_c_init_literal(irv.init_value, irv_c_type)
                readers = [r.short_name for r in swc_type.runnables if irv.short_name in (getattr(r, "irv_reads", None) or [])]
                writers = [r.short_name for r in swc_type.runnables if irv.short_name in (getattr(r, "irv_writes", None) or [])]
                irv_var = f"Rte_Irv_{inst_ident}_{irv.short_name}" if is_multi else f"Rte_Irv_{swc_type.short_name}_{irv.short_name}"
                irv_models.append(
                    SwcIrvModel(
                        short_name=irv.short_name,
                        swc_type_name=swc_type.short_name,
                        var_name=irv_var,
                        c_type=irv_c_type,
                        init_value=irv_init,
                        is_composite=irv_is_comp,
                        is_array=irv_is_arr,
                        is_implicit=irv.is_implicit,
                        reader_runnables=readers,
                        writer_runnables=writers,
                    )
                )

            cal_param_models: List[SwcCalParamModel] = []
            cp_by_name: Dict[str, Any] = {}
            cp_order: List[str] = []
            for cp in getattr(swc_type, "cal_params", []) or []:
                if pb_spec is not None and not _matches_pb_conditions(getattr(cp, "pb_conditions", []), pb_spec):
                    continue
                if cp.short_name not in cp_by_name:
                    cp_order.append(cp.short_name)
                    cp_by_name[cp.short_name] = cp
                elif getattr(cp, "pb_conditions", []):
                    cp_by_name[cp.short_name] = cp
            for cp_name in cp_order:
                cp = cp_by_name[cp_name]
                cp_c_type = swc_index.resolve_c_type_name(cp.type_ref, "uint8")
                cp_dt = swc_index.resolve_impl_type(cp.type_ref)
                if cp_dt is not None:
                    swc_ref_dts.append(cp_dt)
                    if cp_dt.short_name not in _STD_PRIMITIVE_TYPES:
                        referenced_type_names.add(cp_dt.short_name)
                cp_cat = cls._resolve_underlying_category(swc_index, cp_dt)
                cp_is_arr = cp_cat == "ARRAY"
                cp_is_comp = cp_cat in ("ARRAY", "STRUCTURE", "UNION")
                raw_cp_val = cp.init_value
                if pb_spec is not None:
                    for v_conds, v_val in getattr(cp, "variant_init_values", []) or []:
                        if _matches_pb_conditions(v_conds, pb_spec):
                            raw_cp_val = v_val
                if not cp.is_shared:
                    if (proto_name, cp.short_name) in eff_inst_params:
                        raw_cp_val = eff_inst_params[(proto_name, cp.short_name)]
                    elif not is_multi and (swc_type.short_name, cp.short_name) in eff_inst_params:
                        raw_cp_val = eff_inst_params[(swc_type.short_name, cp.short_name)]
                else:
                    if (swc_type.short_name, cp.short_name) in eff_inst_params:
                        raw_cp_val = eff_inst_params[(swc_type.short_name, cp.short_name)]
                    elif not is_multi and (proto_name, cp.short_name) in eff_inst_params:
                        raw_cp_val = eff_inst_params[(proto_name, cp.short_name)]
                if cp_is_comp:
                    cp_init = (
                        str(raw_cp_val).strip()
                        if (raw_cp_val is not None and str(raw_cp_val).strip().startswith("{"))
                        else "{0}"
                    )
                else:
                    cp_init = cls._format_c_init_literal(raw_cp_val, cp_c_type)
                cp_var = (
                    f"Rte_Calprm_{swc_type.short_name}_{cp.short_name}"
                    if (cp.is_shared or not is_multi)
                    else f"Rte_Calprm_{inst_ident}_{cp.short_name}"
                )
                cal_param_models.append(
                    SwcCalParamModel(
                        short_name=cp.short_name,
                        swc_type_name=swc_type.short_name,
                        var_name=cp_var,
                        c_type=cp_c_type,
                        init_value=cp_init,
                        is_shared=bool(cp.is_shared),
                        is_composite=cp_is_comp,
                        is_array=cp_is_arr,
                    )
                )

            # Map server runnable symbols -> C/S signature from OPERATION-INVOKED-EVENTs
            srv_sigs: Dict[str, Tuple[str, List[str], List[SwcClientCallArgModel]]] = {}
            for ev in swc_type.events:
                if ev.event_kind != "OPERATION-INVOKED-EVENT":
                    continue
                p_name = _ar_leaf(ev.port_ref)
                op_name = _ar_leaf(ev.operation_ref)
                r_sym = ev.runnable_symbol or op_name
                p_obj = swc_type.ports.get(p_name)
                if p_obj is None:
                    continue
                p_iface = swc_index.interfaces_by_path.get(p_obj.interface_ref.strip().rstrip("/")) if p_obj.interface_ref else None
                if p_iface is None or op_name not in p_iface.operations:
                    continue
                op_def = p_iface.operations[op_name]
                p_arg_types: List[str] = []
                for vt_ref, _val in p_obj.port_arg_values:
                    vt_dt = swc_index.resolve_impl_type(vt_ref)
                    if vt_dt is not None:
                        swc_ref_dts.append(vt_dt)
                    p_arg_types.append(swc_index.resolve_c_type_name(vt_ref, "uint8"))
                op_args = []
                for arg in op_def.arguments:
                    arg_dt = swc_index.resolve_impl_type(arg.type_ref)
                    if arg_dt is not None:
                        swc_ref_dts.append(arg_dt)
                    op_args.append(
                        SwcClientCallArgModel(
                            name=arg.name,
                            c_type=swc_index.resolve_c_type_name(arg.type_ref, "uint8"),
                            direction=arg.direction,
                        )
                    )
                ret_t = "Std_ReturnType" if op_def.has_errors else "void"
                srv_sigs[r_sym] = (ret_t, p_arg_types, op_args)

            runnable_models = []
            for r in swc_type.runnables:
                sym = r.symbol or r.short_name
                if sym in srv_sigs:
                    ret_t, p_arg_t, op_a = srv_sigs[sym]
                    runnable_models.append(
                        SchedulableEntityModel(
                            short_name=r.short_name,
                            entry_name=sym,
                            return_type=ret_t,
                            port_arg_types=p_arg_t,
                            arguments=op_a,
                        )
                    )
                else:
                    runnable_models.append(SchedulableEntityModel(short_name=r.short_name, entry_name=sym))
                runnable_models[-1].written_ports = [
                    _ar_leaf(access.port_ref) for access in getattr(r, "writes", []) if access.port_ref
                ]
                runnable_models[-1].read_ports = [
                    _ar_leaf(access.port_ref) for access in getattr(r, "reads", []) if access.port_ref
                ]
            ea_impls = swc_ea_impls.get(proto_name, {})
            runnable_ea_refs = {
                _ar_leaf(ref)
                for r in swc_type.runnables
                for ref in (getattr(r, "exclusive_area_refs", None) or [])
                if _ar_leaf(ref)
            }
            eas = [
                ea_impls.get(ea_name, ExclusiveAreaModel(short_name=ea_name))
                for ea_name in sorted(set(swc_type.exclusive_areas.values()) | runnable_ea_refs | set(ea_impls.keys()))
            ]
            mem_hdr = f"{swc_type.short_name}_MemMap.h"
            swc_ar_path = (getattr(swc_type, "ar_path", "") or "").strip().rstrip("/")
            type_cfg = swc_type_cfg_by_path.get(swc_ar_path) or swc_type_cfg_by_name.get(swc_type.short_name) or {}
            explicit_mm_gen = type_cfg.get("memmap_generation")
            if explicit_mm_gen is not None:
                generate_memmap_file = bool(explicit_mm_gen)
            else:
                handled_by_memmap = (
                    (swc_type.is_service and swc_type.short_name in bsw_owned_memmap_names)
                    or (swc_type.short_name in memmap_managed_swcs)
                )
                generate_memmap_file = not handled_by_memmap

            # Collect component-scoped CompuMethod enumeration literals
            swc_lits: List[Tuple[str, int]] = []
            seen_lit_syms: Set[str] = set()
            seen_dt_paths: Set[str] = set()

            def _visit_compu_dt(cur_dt: Optional[SwcDataType]) -> None:
                if cur_dt is None or cur_dt.ar_path in seen_dt_paths:
                    return
                seen_dt_paths.add(cur_dt.ar_path)
                for sym, val in cur_dt.compu_literals:
                    if sym and sym not in seen_lit_syms:
                        seen_lit_syms.add(sym)
                        swc_lits.append((sym, val))
                for rref in [cur_dt.impl_type_ref, cur_dt.element_type_ref] + [f.type_ref for f in cur_dt.fields]:
                    if rref:
                        _visit_compu_dt(swc_index.resolve_impl_type(rref))

            for sdt in swc_ref_dts:
                _visit_compu_dt(sdt)

            # Mode declaration groups referenced solely via MODE-REQUEST-TYPE-MAP, DATA-TYPE-MAPPING-REFS, or INCLUDED-MODE-DECLARATION-GROUP-SETS
            existing_decl_mgs = {mp.mode_decl_group_name or mp.mode_group_name for mp in mode_points}
            extra_mode_groups: List[SwcModePointModel] = []

            def _append_extra_mg(mg_obj: Any, mode_dt: Optional[SwcDataType]) -> None:
                if mg_obj is None or mg_obj.short_name in existing_decl_mgs:
                    return
                existing_decl_mgs.add(mg_obj.short_name)
                mvals = (
                    list(mg_obj.mode_values)
                    if getattr(mg_obj, "mode_values", None)
                    else [(m, idx) for idx, m in enumerate(mg_obj.modes)]
                )
                mc_name = (
                    mode_dt.short_name
                    if (mode_dt is not None and mode_dt.short_name)
                    else f"Rte_ModeType_{mg_obj.short_name}"
                )
                if mode_dt is not None:
                    swc_ref_dts.append(mode_dt)
                    _visit_compu_dt(mode_dt)
                    if mode_dt.short_name not in _STD_PRIMITIVE_TYPES:
                        referenced_type_names.add(mode_dt.short_name)
                extra_mode_groups.append(
                    SwcModePointModel(
                        component_name=proto_name,
                        swc_type_name=swc_type.short_name,
                        port_name="",
                        mode_group_name=mg_obj.short_name,
                        kind="TYPE_ONLY",
                        initial_mode=mg_obj.initial_mode,
                        modes=list(mg_obj.modes),
                        mode_decl_group_name=mg_obj.short_name,
                        mode_c_type=mc_name,
                        mode_values=mvals,
                        on_transition_value=getattr(mg_obj, "on_transition_value", None),
                    )
                )

            for sdt in list(swc_ref_dts):
                for mg_obj in impl_to_mode_groups.get(sdt.ar_path, []):
                    _append_extra_mg(mg_obj, sdt)
            for dtm_ref in getattr(swc_type, "data_type_mapping_refs", []) or []:
                for app_ref, imp_ref in (getattr(swc_index, "mapping_set_data_maps", {}) or {}).get(dtm_ref, []):
                    swc_raw_type_refs.append(app_ref)
                    mapped_type = swc_index.resolve_impl_type(imp_ref)
                    if mapped_type is not None:
                        referenced_type_names.add(mapped_type.short_name)
                for imp_ref, mg_ref in (getattr(swc_index, "mapping_set_mode_maps", {}) or {}).get(dtm_ref, []):
                    mg_obj = swc_index.mode_groups_by_path.get(mg_ref)
                    imp_dt = swc_index.resolve_impl_type(imp_ref) if imp_ref else None
                    _append_extra_mg(mg_obj, imp_dt)
            for mg_ref in getattr(swc_type, "included_mode_group_refs", []) or []:
                mg_obj = swc_index.mode_groups_by_path.get(mg_ref)
                imp_ref = swc_index.mode_request_type_map.get(mg_ref, "")
                imp_dt = swc_index.resolve_impl_type(imp_ref) if imp_ref else None
                _append_extra_mg(mg_obj, imp_dt)

            referenced_type_names.update(dt.short_name for dt in swc_ref_dts)
            # Collect ApplicationDataType DATA-CONSTR LowerLimit/UpperLimit macros
            type_limits_pairs: List[Tuple[str, int, str, str]] = []
            seen_lim_macros: Set[str] = set()
            seen_raw_refs: Set[str] = set()
            for tref in swc_raw_type_refs:
                ntref = tref.strip().rstrip("/")
                if not ntref or ntref in seen_raw_refs:
                    continue
                seen_raw_refs.add(ntref)
                raw_dt = swc_index.types_by_path.get(ntref)
                if raw_dt is None or raw_dt.category != "APPLICATION" or not raw_dt.data_constr_ref:
                    continue
                bounds = swc_index.data_constrs_by_path.get(raw_dt.data_constr_ref)
                if bounds is None:
                    continue
                impl_dt = swc_index.resolve_impl_type(ntref)
                prim_c = cls._resolve_primitive_c_type(swc_index, impl_dt)
                for bound_idx, (suffix, raw_lim) in enumerate((("LowerLimit", bounds[0]), ("UpperLimit", bounds[1]))):
                    lit = cls._format_limit_literal(raw_lim, prim_c)
                    if lit is None:
                        continue
                    mname = f"{raw_dt.short_name}_{suffix}"
                    if mname not in seen_lim_macros:
                        seen_lim_macros.add(mname)
                        type_limits_pairs.append((raw_dt.short_name, bound_idx, mname, lit))
            type_limits_pairs.sort(key=lambda item: (item[0], item[1]))
            type_limits = [(mname, lit) for _base, _bidx, mname, lit in type_limits_pairs]

            swc_components.append(
                SwcComponentModel(
                    instance_name=proto_name,
                    swc_type_name=swc_type.short_name,
                    is_service=swc_type.is_service,
                    os_application=app_name,
                    core_id=core_id,
                    memmap_header=mem_hdr,
                    reads=reads,
                    writes=writes,
                    calls=calls,
                    mode_points=mode_points,
                    runnables=runnable_models,
                    exclusive_areas=eas,
                    pims=pim_models,
                    irvs=irv_models,
                    compu_literals=swc_lits,
                    extra_mode_type_groups=extra_mode_groups,
                    app_errors=sorted(swc_app_errors_map.items()),
                    type_limits=type_limits,
                    generate_memmap_file=generate_memmap_file,
                    implementation_ref=type_cfg.get("implementation_ref", ""),
                    calibration_support_enabled=bool(type_cfg.get("calibration_support_enabled", False)),
                    supports_multiple_instantiation=bool(getattr(swc_type, "supports_multiple_instantiation", False)),
                    is_multi_instantiated=is_multi,
                    instance_names=sorted(type_instances.get(swc_type.short_name, [proto_name])),
                    cal_params=cal_param_models,
                )
            )

        # Bind mode switch state machines between P-port SWITCH providers and connected R-port ACCESS consumers
        mp_owner_multi: Dict[str, bool] = {s.instance_name: s.is_multi_instantiated for s in swc_components}
        mp_by_inst_port: Dict[Tuple[str, str], SwcModePointModel] = {
            (mp.component_name, mp.port_name): mp
            for swc_m in swc_components
            for mp in swc_m.mode_points
        }
        for swc_m in swc_components:
            for mp in swc_m.mode_points:
                if mp.kind != "SWITCH":
                    continue
                connected_consumers = [
                    mp_by_inst_port[(ac.requester_comp_name, ac.requester_port_name)]
                    for ac in conn_by_prov.get((mp.component_name, mp.port_name), [])
                    if (ac.requester_comp_name, ac.requester_port_name) in mp_by_inst_port
                    and mp_by_inst_port[(ac.requester_comp_name, ac.requester_port_name)].kind == "ACCESS"
                ]
                if connected_consumers or mp.trigger_targets:
                    mp.has_state_machine = True
                    mm_owner = _c_ident(mp.component_name) if mp_owner_multi.get(mp.component_name, False) else mp.swc_type_name
                    mp.state_var_name = f"Rte_ModeMachine_{mm_owner}_{mp.port_name}_{mp.mode_group_name}"
                    for cmp in connected_consumers:
                        cmp.has_state_machine = True
                        cmp.state_var_name = mp.state_var_name

        # Post-pass for multi-instantiated SWC groups: unify queued flags, detect heterogeneous EAs, check concurrency
        multi_groups: Dict[str, List[SwcComponentModel]] = {}
        for swc_m in swc_components:
            if swc_m.is_multi_instantiated:
                multi_groups.setdefault(swc_m.swc_type_name, []).append(swc_m)
        for tname, group in sorted(multi_groups.items()):
            q_slots: Set[Tuple[str, str, str]] = {
                (ep.direction, ep.port_name, ep.data_element_name)
                for inst in group
                for ep in (list(inst.reads) + list(inst.writes))
                if ep.is_queued
            }
            for inst in group:
                for ep in list(inst.reads) + list(inst.writes):
                    if (ep.direction, ep.port_name, ep.data_element_name) in q_slots:
                        ep.is_queued = True

            ea_sigs_by_name: Dict[str, Set[Tuple[str, Optional[str], Optional[str]]]] = {}
            for inst in group:
                for ea in inst.exclusive_areas:
                    ea_sigs_by_name.setdefault(ea.short_name, set()).add(
                        (ea.mechanism, ea.os_resource, ea.os_spinlock)
                    )
            het_eas = sorted(en for en, sigs in ea_sigs_by_name.items() if len(sigs) > 1)
            for inst in group:
                inst.heterogeneous_eas = list(het_eas)

            cores = {s.core_id for s in group}
            mapped_tasks = {t for s in group for t in swc_inst_tasks.get(s.instance_name, [])}
            if len(cores) > 1 or len(mapped_tasks) > 1:
                swc_t = inst_swc_map.get(group[0].instance_name)
                if swc_t is not None:
                    inst_set = {s.instance_name for s in group}
                    mapped_run_syms = {
                        tc.symbol
                        for t in mapped_tasks
                        for tc in task_calls.get(t, [])
                        if tc.owner_name in inst_set
                    }
                    oie_syms = {
                        ev.runnable_symbol
                        for ev in swc_t.events
                        if ev.event_kind == "OPERATION-INVOKED-EVENT" and ev.runnable_symbol
                    }
                    active_syms = mapped_run_syms | oie_syms
                    for rn in swc_t.runnables:
                        rsym = rn.symbol or rn.short_name
                        if rsym in active_syms and not rn.can_be_concurrent and report is not None:
                            report.add_swc_input_warning(
                                "RTE_MULTI_INST_CONCURRENCY_WARN",
                                f"多实例 SWC 类型 '{tname}' 的 Runnable '{rn.short_name}' 跨核/多任务执行，但 CAN-BE-INVOKED-CONCURRENTLY 为 false",
                            )

        rte_type_defs = cls._collect_sorted_rte_types(swc_index, referenced_type_names)

        # Collect CONST default initializers for composite struct inter-SWC shared buffers
        td_by_name = {td.name: td for td in rte_type_defs}
        const_inits_map: Dict[str, RteConstInitializerModel] = {}

        def _struct_field_inits(type_name: str, seen: Set[str]) -> List[str]:
            td = td_by_name.get(type_name)
            if td is None or not td.fields:
                return ["0U"]
            inits: List[str] = []
            for _fn, f_ctype, f_arr in td.fields:
                if f_arr is not None and f_arr > 0:
                    inits.append("{ 0U }")
                elif f_ctype in td_by_name:
                    sub_td = td_by_name[f_ctype]
                    if sub_td.category in ("STRUCTURE", "UNION") and f_ctype not in seen:
                        inits.append("{ " + ", ".join(_struct_field_inits(f_ctype, seen | {f_ctype})) + " }")
                    elif sub_td.category == "ARRAY":
                        inits.append("{ 0U }")
                    else:
                        inits.append(cls._format_c_init_literal("0", sub_td.c_type))
                else:
                    inits.append(cls._format_c_init_literal("0", f_ctype))
            return inits

        for swc_m in swc_components:
            for ep in list(swc_m.writes) + list(swc_m.reads):
                if (
                    ep.is_accessed
                    and ep.binding_kind == "INTER_SWC"
                    and ep.shared_var_name
                    and ep.is_composite
                    and not ep.is_array
                ):
                    cname = f"Rte_C_{ep.c_type}_Default"
                    ep.const_init_name = cname
                    if cname not in const_inits_map:
                        const_inits_map[cname] = RteConstInitializerModel(
                            name=cname,
                            c_type=ep.c_type,
                            field_inits=_struct_field_inits(ep.c_type, {ep.c_type}),
                        )
                    sb = shared_buf_map.get(ep.shared_var_name)
                    if sb is not None and const_inits_map[cname].field_inits:
                        sb.init_value = "{ " + ", ".join(const_inits_map[cname].field_inits) + " }"

        shared_buffers = sorted(shared_buf_map.values(), key=lambda b: b.var_name)
        queue_buffers = sorted(queue_buf_map.values(), key=lambda b: b.var_name)
        const_initializers = sorted(const_inits_map.values(), key=lambda c: c.name)
        com_rx_callbacks = [
            ComRxCallbackModel(
                signal_name=sig_name,
                targets=com_cbk_map[sig_name],
                callback_name=com_cbk_name_map.get(sig_name, ""),
            )
            for sig_name in sorted(com_cbk_map)
        ]
        swc_components.sort(key=lambda s: (s.swc_type_name, s.instance_name))
        ioc_channels = sorted(ioc_by_rx.values(), key=lambda c: c.channel_name)
        ldcom_channels = sorted(ldcom_ch_map.values(), key=lambda c: c.pdu_name)
        return (
            swc_components,
            task_schedules,
            os_activations,
            rte_type_defs,
            shared_buffers,
            queue_buffers,
            com_rx_callbacks,
            const_initializers,
            counter_tick_macros,
            ioc_channels,
            ldcom_channels,
            has_transformers,
        )

    @classmethod
    def _merge_pb_variant_models(
        cls,
        per_variant_results: List[Tuple[_PbVariantEvalSpec, Tuple[Tuple[Any, ...], RteGenerationReport]]],
        *,
        report: Optional[RteGenerationReport] = None,
    ) -> Tuple[
        List[SwcComponentModel],
        List[OsTaskScheduleModel],
        List[OsActivationScheduleModel],
        List[RteTypeDefEntry],
        List[SwcSharedBufferModel],
        List[SwcQueueBufferModel],
        List[ComRxCallbackModel],
        List[RteConstInitializerModel],
        List[CounterTickMacroModel],
        List[RteIocChannelModel],
        List[LdComChannelModel],
        bool,
        List[RtePbVariantModel],
    ]:
        """Merge independently extracted per-variant models into a unified PB-S model."""
        if report is not None:
            seen_errs: Set[str] = set()
            seen_warns: Set[str] = set()
            seen_swc_warns: Set[Tuple[str, str]] = set()
            for _spec, (_res, vrep) in per_variant_results:
                for e in vrep.errors:
                    if e not in seen_errs:
                        seen_errs.add(e)
                        report.errors.append(e)
                for code, msg in vrep.swc_input_warnings:
                    if (code, msg) not in seen_swc_warns:
                        seen_swc_warns.add((code, msg))
                        report.add_swc_input_warning(code, msg)
                        seen_warns.add(msg)
                for w in vrep.warnings:
                    if w not in seen_warns:
                        seen_warns.add(w)
                        report.warnings.append(w)

        specs = [s for s, _ in per_variant_results]
        results = [r for _s, (r, _vr) in per_variant_results]
        num_vars = len(specs)

        def _sr_sig(ep: SwcDataEndpointModel) -> Tuple[Any, ...]:
            return (
                ep.binding_kind,
                ep.com_signal_name,
                ep.com_signal_macro,
                ep.com_sg_array_access,
                tuple(
                    (gs.group_signal_name, gs.group_signal_macro, gs.field_name, gs.array_index, gs.is_array_field)
                    for gs in (getattr(ep, "com_group_signals", []) or [])
                ),
                ep.ldcom_pdu_name,
                ep.ldcom_pdu_macro,
                ep.ldcom_api_type,
                tuple(
                    (st.short_name, st.tx_function, st.rx_function, st.in_place, st.is_serializer)
                    for st in (getattr(ep, "transformer_chain", []) or [])
                ),
                ep.transformer_buffer_size,
                ep.execute_despite_data_unavailability,
                ep.shared_var_name,
                ep.is_array,
                ep.is_composite,
                ep.is_queued,
                ep.queue_length,
                ep.queue_var_name,
                ep.ioc_channel_name,
                ep.ioc_sender_id,
                tuple(getattr(ep, "ioc_targets", []) or []),
                tuple((t.task_name, t.os_event) for t in (getattr(ep, "trigger_targets", []) or [])),
                ep.init_value,
            )

        def _cs_sig(c: SwcClientCallModel) -> Tuple[Any, ...]:
            return (
                c.connected,
                c.server_component_name,
                c.server_port_name,
                c.server_symbol,
                getattr(c, "server_instance_handle", ""),
                tuple(getattr(c, "port_defined_args", []) or []),
                c.has_errors,
            )

        def _mode_sig(mp: SwcModePointModel) -> Tuple[Any, ...]:
            return (
                mp.has_state_machine,
                mp.state_var_name,
                tuple((t.task_name, t.os_event) for t in (getattr(mp, "trigger_targets", []) or [])),
                mp.initial_mode,
                mp.mode_c_type,
            )

        # Union of non-SWC tables
        rte_type_defs: List[RteTypeDefEntry] = []
        seen_td: Set[str] = set()
        shared_buf_map: Dict[str, SwcSharedBufferModel] = {}
        queue_buf_map: Dict[str, SwcQueueBufferModel] = {}
        const_init_map: Dict[str, RteConstInitializerModel] = {}
        tick_map: Dict[str, Tuple[Set[int], Set[int], Set[int]]] = {}
        act_map: Dict[Tuple[str, str], OsActivationScheduleModel] = {}
        ioc_map: Dict[str, RteIocChannelModel] = {}
        ldcom_map: Dict[str, LdComChannelModel] = {}
        cbk_targets: Dict[str, Dict[Tuple[str, Optional[str]], Tuple[EventTriggerTarget, Set[int]]]] = {}
        cbk_names: Dict[str, str] = {}
        has_transformers = False

        # Track tasks across variants
        task_info: Dict[str, OsTaskScheduleModel] = {}
        task_events: Dict[str, List[str]] = {}
        task_call_map: Dict[str, Dict[Tuple[str, str, Optional[str], str], Tuple[TaskCallEntry, Set[int]]]] = {}

        for v_idx, res in enumerate(results):
            (
                _swcs,
                t_scheds,
                os_acts,
                tds,
                sbufs,
                qbufs,
                cbks,
                cinits,
                ticks,
                iocs,
                ldcoms,
                h_xfrm,
            ) = res
            has_transformers = has_transformers or bool(h_xfrm)
            for td in tds:
                if td.name not in seen_td:
                    seen_td.add(td.name)
                    rte_type_defs.append(td)
            for sb in sbufs:
                shared_buf_map.setdefault(sb.var_name, sb)
            for qb in qbufs:
                prev_qb = queue_buf_map.get(qb.var_name)
                if prev_qb is None or qb.queue_length > prev_qb.queue_length:
                    queue_buf_map[qb.var_name] = copy.copy(qb)
            for ci in cinits:
                const_init_map.setdefault(ci.name, ci)
            for tm in ticks:
                ms_s, s_s, us_s = tick_map.setdefault(tm.counter_name, (set(), set(), set()))
                ms_s.update(tm.msec_values)
                s_s.update(tm.sec_values)
                us_s.update(tm.usec_values)
            for act in os_acts:
                act_map.setdefault((act.name, act.task_name), act)
            for ch in iocs:
                ioc_map.setdefault(ch.channel_name, ch)
            for lch in ldcoms:
                ldcom_map.setdefault(lch.pdu_name, lch)
            for cbk in cbks:
                if cbk.callback_name and cbk.signal_name not in cbk_names:
                    cbk_names[cbk.signal_name] = cbk.callback_name
                tmap = cbk_targets.setdefault(cbk.signal_name, {})
                for tgt in cbk.targets:
                    tk = (tgt.task_name, tgt.os_event)
                    if tk not in tmap:
                        tmap[tk] = (copy.copy(tgt), {v_idx})
                    else:
                        tmap[tk][1].add(v_idx)
            for t in t_scheds:
                task_info.setdefault(t.task_name, t)
                ev_l = task_events.setdefault(t.task_name, [])
                for ev in t.os_events:
                    if ev not in ev_l:
                        ev_l.append(ev)
                cmap = task_call_map.setdefault(t.task_name, {})
                for c in t.calls:
                    ck = (c.owner_name, c.symbol, c.os_event, getattr(c, "instance_handle", ""))
                    if ck not in cmap:
                        cmap[ck] = (copy.copy(c), {v_idx})
                    else:
                        existing_c, vset = cmap[ck]
                        vset.add(v_idx)
                        if c.is_service:
                            existing_c.is_service = True
                        if not c.is_swc:
                            existing_c.is_swc = False

        com_rx_callbacks: List[ComRxCallbackModel] = []
        for sig_name in sorted(cbk_targets):
            cbk_sym = cbk_names.get(sig_name, "") or f"Rte_COMCbk_{sig_name}"
            cbk_id = _c_ident(cbk_sym)
            targets_out: List[EventTriggerTarget] = []
            for t_idx, (_tk, (tgt, vset)) in enumerate(cbk_targets[sig_name].items()):
                tgt.pb_active_variants = sorted(vset)
                tgt.pb_enable_field = f"EnableComCbk_{cbk_id}_{t_idx}" if len(vset) < num_vars else ""
                targets_out.append(tgt)
            com_rx_callbacks.append(
                ComRxCallbackModel(
                    signal_name=sig_name,
                    targets=targets_out,
                    callback_name=cbk_names.get(sig_name, ""),
                )
            )

        task_schedules: List[OsTaskScheduleModel] = []
        for tname in sorted(task_call_map):
            tmeta = task_info[tname]
            entries = list(task_call_map[tname].values())
            entries.sort(
                key=lambda item: (
                    item[0].position is None,
                    item[0].position or 0,
                    item[0].is_swc,
                    item[0].owner_name,
                    item[0].symbol,
                    getattr(item[0], "instance_handle", ""),
                )
            )
            tid = _c_ident(tname)
            calls_out: List[TaskCallEntry] = []
            for c_idx, (c, vset) in enumerate(entries):
                c.pb_active_variants = sorted(vset)
                c.pb_enable_field = f"EnableTaskCall_{tid}_{c_idx}" if len(vset) < num_vars else ""
                calls_out.append(c)
            task_schedules.append(
                OsTaskScheduleModel(
                    task_name=tname,
                    os_application=tmeta.os_application,
                    core_id=tmeta.core_id,
                    priority=tmeta.priority,
                    task_type=tmeta.task_type,
                    is_init_task=tmeta.is_init_task,
                    os_events=list(task_events.get(tname, [])),
                    calls=calls_out,
                )
            )

        # Merge SWC components across variants
        swc_by_inst_per_var: List[Dict[str, SwcComponentModel]] = [
            {s.instance_name: s for s in res[0]} for res in results
        ]
        inst_order: List[str] = []
        seen_insts: Set[str] = set()
        for swc_map in swc_by_inst_per_var:
            for iname in swc_map:
                if iname not in seen_insts:
                    seen_insts.add(iname)
                    inst_order.append(iname)

        merged_swcs: List[SwcComponentModel] = []
        for iname in inst_order:
            var_swcs: List[Tuple[_PbVariantEvalSpec, Optional[SwcComponentModel]]] = [
                (spec, smap.get(iname)) for spec, smap in zip(specs, swc_by_inst_per_var)
            ]
            first_swc = next(s for _sp, s in var_swcs if s is not None)
            base_swc = copy.deepcopy(first_swc)
            is_multi = bool(base_swc.is_multi_instantiated)
            fn_owner = _c_ident(base_swc.instance_name) if is_multi else base_swc.swc_type_name

            def _merge_sr_list(attr: str) -> None:
                base_list = getattr(base_swc, attr)
                by_key_per_var: List[Dict[Tuple[str, str], SwcDataEndpointModel]] = [
                    {(e.port_name, e.data_element_name): e for e in getattr(vs, attr)} if vs is not None else {}
                    for _sp, vs in var_swcs
                ]
                for ep in base_list:
                    ek = (ep.port_name, ep.data_element_name)
                    v_eps: List[Tuple[str, SwcDataEndpointModel]] = []
                    queued_vals: Set[bool] = set()
                    sigs: Set[Tuple[Any, ...]] = set()
                    for spec, emap in zip(specs, by_key_per_var):
                        cand = emap.get(ek)
                        if cand is None:
                            cand = SwcDataEndpointModel(
                                component_name=ep.component_name,
                                swc_type_name=ep.swc_type_name,
                                port_name=ep.port_name,
                                data_element_name=ep.data_element_name,
                                direction=ep.direction,
                                c_type=ep.c_type,
                                init_value=ep.init_value,
                                binding_kind="UNCONNECTED",
                                is_array=ep.is_array,
                                is_composite=ep.is_composite,
                                is_queued=ep.is_queued,
                                queue_length=ep.queue_length,
                                is_accessed=ep.is_accessed,
                                has_init_value=ep.has_init_value,
                            )
                        else:
                            cand = copy.deepcopy(cand)
                        queued_vals.add(bool(cand.is_queued))
                        v_eps.append((spec.c_name, cand))
                    if len(queued_vals) > 1 and report is not None:
                        report.add_swc_input_warning(
                            "RTE_PB_QUEUED_MISMATCH",
                            f"SWC '{ep.component_name}' 端口 '{ep.port_name}.{ep.data_element_name}' 在不同 PB 变体中队列属性不一致，已统一为 queued",
                        )
                        ep.is_queued = True
                        for _vn, vc in v_eps:
                            vc.is_queued = True
                    for _vn, vc in v_eps:
                        sigs.add(_sr_sig(vc))
                    if len(sigs) > 1:
                        ep.is_pb_variant = True
                        if ep.direction == "TX":
                            pfx = "Send" if ep.is_queued else "Write"
                        else:
                            pfx = "Receive" if ep.is_queued else "Read"
                        ep.pb_slot_name = f"{pfx}_{fn_owner}_{ep.port_name}_{ep.data_element_name}"
                        ep.pb_variant_endpoints = v_eps

            _merge_sr_list("reads")
            _merge_sr_list("writes")

            # Client-Server calls
            calls_per_var: List[Dict[Tuple[str, str], SwcClientCallModel]] = [
                {(c.port_name, c.operation_name): c for c in vs.calls} if vs is not None else {}
                for _sp, vs in var_swcs
            ]
            for call in base_swc.calls:
                ck = (call.port_name, call.operation_name)
                v_calls: List[Tuple[str, SwcClientCallModel]] = []
                sigs_c: Set[Tuple[Any, ...]] = set()
                for spec, cmap in zip(specs, calls_per_var):
                    cand = cmap.get(ck)
                    if cand is None:
                        cand = SwcClientCallModel(
                            component_name=call.component_name,
                            swc_type_name=call.swc_type_name,
                            port_name=call.port_name,
                            operation_name=call.operation_name,
                            connected=False,
                            arguments=list(call.arguments),
                            has_errors=call.has_errors,
                        )
                    else:
                        cand = copy.deepcopy(cand)
                    sigs_c.add(_cs_sig(cand))
                    v_calls.append((spec.c_name, cand))
                if len(sigs_c) > 1:
                    call.is_pb_variant = True
                    call.pb_slot_name = f"Call_{fn_owner}_{call.port_name}_{call.operation_name}"
                    call.pb_variant_calls = v_calls

            # Mode points
            modes_per_var: List[Dict[Tuple[str, str, str], SwcModePointModel]] = [
                {(mp.port_name, mp.mode_group_name, mp.kind): mp for mp in vs.mode_points} if vs is not None else {}
                for _sp, vs in var_swcs
            ]
            for mp in base_swc.mode_points:
                mk = (mp.port_name, mp.mode_group_name, mp.kind)
                v_modes: List[Tuple[str, SwcModePointModel]] = []
                sigs_m: Set[Tuple[Any, ...]] = set()
                for spec, mmap in zip(specs, modes_per_var):
                    cand = mmap.get(mk)
                    if cand is None:
                        cand = SwcModePointModel(
                            component_name=mp.component_name,
                            swc_type_name=mp.swc_type_name,
                            port_name=mp.port_name,
                            mode_group_name=mp.mode_group_name,
                            kind=mp.kind,
                            initial_mode=mp.initial_mode,
                            modes=list(mp.modes),
                            mode_decl_group_name=mp.mode_decl_group_name,
                            mode_c_type=mp.mode_c_type,
                            mode_values=list(mp.mode_values),
                            on_transition_value=mp.on_transition_value,
                        )
                    else:
                        cand = copy.deepcopy(cand)
                    sigs_m.add(_mode_sig(cand))
                    v_modes.append((spec.c_name, cand))
                if len(sigs_m) > 1:
                    mp.is_pb_variant = True
                    mp_pfx = "Switch" if mp.kind == "SWITCH" else "Mode"
                    mp.pb_slot_name = f"{mp_pfx}_{fn_owner}_{mp.port_name}_{mp.mode_group_name}"
                    mp.pb_variant_modes = v_modes

            # Calibration parameters (CData)
            cals_per_var: List[Dict[str, SwcCalParamModel]] = [
                {cp.short_name: cp for cp in vs.cal_params} if vs is not None else {}
                for _sp, vs in var_swcs
            ]
            seen_cp_names = {cp.short_name for cp in base_swc.cal_params}
            for _sp, vs in var_swcs:
                if vs is None:
                    continue
                for cp in vs.cal_params:
                    if cp.short_name not in seen_cp_names:
                        seen_cp_names.add(cp.short_name)
                        base_swc.cal_params.append(copy.deepcopy(cp))
            for cp in base_swc.cal_params:
                v_vals: List[Tuple[str, str]] = []
                val_set: Set[str] = set()
                for spec, cpmap in zip(specs, cals_per_var):
                    cand = cpmap.get(cp.short_name)
                    ival = cand.init_value if cand is not None else cp.init_value
                    val_set.add(ival)
                    v_vals.append((spec.c_name, ival))
                if len(val_set) > 1:
                    cp.is_pb_variant = True
                    cp_owner = (
                        _c_ident(base_swc.swc_type_name)
                        if (cp.is_shared or not is_multi)
                        else _c_ident(base_swc.instance_name)
                    )
                    cp.pb_slot_name = f"CData_{cp_owner}_{cp.short_name}"
                    cp.pb_variant_values = v_vals

            merged_err_map: Dict[str, int] = dict(getattr(base_swc, "app_errors", []) or [])
            merged_lim_map: Dict[str, str] = dict(getattr(base_swc, "type_limits", []) or [])
            for _sp, vs in var_swcs:
                if vs is None:
                    continue
                for err_m, err_c in getattr(vs, "app_errors", []) or []:
                    merged_err_map.setdefault(err_m, err_c)
                for lim_m, lim_v in getattr(vs, "type_limits", []) or []:
                    merged_lim_map.setdefault(lim_m, lim_v)
            base_swc.app_errors = sorted(merged_err_map.items())
            base_swc.type_limits = [
                (k, merged_lim_map[k])
                for k in sorted(
                    merged_lim_map,
                    key=lambda s: (s.rsplit("_", 1)[0], 0 if s.endswith("_LowerLimit") else 1, s),
                )
            ]

            merged_swcs.append(base_swc)

        # Ensure uniform struct Rte_CDS_<SwcType> layout for multi-instantiated SWCs
        multi_by_type: Dict[str, List[SwcComponentModel]] = {}
        for swc_m in merged_swcs:
            if swc_m.is_multi_instantiated:
                multi_by_type.setdefault(swc_m.swc_type_name, []).append(swc_m)
        for _tname, grp in sorted(multi_by_type.items()):
            varying_nonshared = {
                cp.short_name
                for inst in grp
                for cp in inst.cal_params
                if not cp.is_shared and cp.is_pb_variant
            }
            if not varying_nonshared:
                continue
            for inst in grp:
                inst_id = _c_ident(inst.instance_name)
                for cp in inst.cal_params:
                    if not cp.is_shared and cp.short_name in varying_nonshared and not cp.is_pb_variant:
                        cp.is_pb_variant = True
                        cp.pb_slot_name = f"CData_{inst_id}_{cp.short_name}"
                        cp.pb_variant_values = [(spec.c_name, cp.init_value) for spec in specs]

        merged_swcs.sort(key=lambda s: (s.swc_type_name, s.instance_name))
        shared_buffers = sorted(shared_buf_map.values(), key=lambda b: b.var_name)
        queue_buffers = sorted(queue_buf_map.values(), key=lambda b: b.var_name)
        const_initializers = sorted(const_init_map.values(), key=lambda c: c.name)
        counter_tick_macros = [
            CounterTickMacroModel(
                counter_name=cn,
                msec_values=sorted(ms_s),
                sec_values=sorted(s_s),
                usec_values=sorted(us_s),
            )
            for cn, (ms_s, s_s, us_s) in sorted(tick_map.items())
        ]
        os_activations = list(act_map.values())
        ioc_channels = sorted(ioc_map.values(), key=lambda c: c.channel_name)
        ldcom_channels = sorted(ldcom_map.values(), key=lambda c: c.pdu_name)

        pb_variant_models: List[RtePbVariantModel] = []
        for spec in specs:
            merged_crit = dict(spec.criteria_by_name)
            for k, v in spec.criteria_by_path.items():
                merged_crit.setdefault(k, v)
            pb_variant_models.append(
                RtePbVariantModel(
                    name=spec.name,
                    c_name=spec.c_name,
                    index=spec.index,
                    ar_path=spec.ar_path,
                    source=spec.source,
                    criteria=merged_crit,
                    resolved=spec.resolved,
                )
            )

        return (
            merged_swcs,
            task_schedules,
            os_activations,
            rte_type_defs,
            shared_buffers,
            queue_buffers,
            com_rx_callbacks,
            const_initializers,
            counter_tick_macros,
            ioc_channels,
            ldcom_channels,
            has_transformers,
            pb_variant_models,
        )

    @classmethod
    def _collect_sorted_rte_types(
        cls,
        swc_index: SwcSystemIndex,
        seed_names: Set[str],
    ) -> List[RteTypeDefEntry]:
        """Collect and topologically sort needed ``IMPLEMENTATION-DATA-TYPE`` typedefs."""
        if not swc_index.types_by_path:
            return []

        needed: Dict[str, SwcDataType] = {}

        def _is_external_emitter(dt: SwcDataType) -> bool:
            em = (getattr(dt, "type_emitter", "") or "").strip()
            return bool(em) and em.upper() != "RTE"

        def _visit(dt: Optional[SwcDataType]) -> None:
            if dt is None or dt.category == "APPLICATION" or dt.short_name in _STD_PRIMITIVE_TYPES:
                return
            if _is_external_emitter(dt):
                return
            if dt.short_name in needed:
                return
            needed[dt.short_name] = dt
            if dt.impl_type_ref:
                _visit(swc_index.resolve_impl_type(dt.impl_type_ref))
            if dt.element_type_ref:
                _visit(swc_index.resolve_impl_type(dt.element_type_ref))
            for f in dt.fields:
                _visit(swc_index.resolve_impl_type(f.type_ref))

        for name in sorted(seed_names):
            _visit(swc_index.types_by_name.get(name))
        referenced = set(needed)

        # Also include user-defined Developer STRUCTURE / UNION / ARRAY / VALUE / TYPE_REFERENCE definitions
        for dt in swc_index.types_by_path.values():
            if dt.category in ("VALUE", "TYPE_REFERENCE", "ARRAY", "STRUCTURE", "UNION", "DATA_REFERENCE"):
                if (
                    "Developer/" in dt.source_file
                    or "ServiceComponents/" in dt.source_file
                    or dt.short_name.startswith("dtRef_")
                ):
                    _visit(dt)

        # Topological sort: dependencies before dependents
        ordered: List[RteTypeDefEntry] = []
        visiting: Set[str] = set()
        done: Set[str] = set()

        def _emit(dt: SwcDataType) -> None:
            if dt.short_name in done or dt.short_name in visiting:
                return
            visiting.add(dt.short_name)
            deps: List[SwcDataType] = []
            for ref in [dt.impl_type_ref, dt.element_type_ref] + [f.type_ref for f in dt.fields]:
                if ref:
                    dep_dt = swc_index.resolve_impl_type(ref)
                    if dep_dt and dep_dt.short_name in needed:
                        deps.append(dep_dt)
            for dep_dt in deps:
                _emit(dep_dt)

            base_c = dt.native_decl or (swc_index.resolve_c_type_name(dt.impl_type_ref, "uint8") if dt.impl_type_ref else "uint8")
            if dt.category == "ARRAY":
                elem_c = swc_index.resolve_c_type_name(dt.element_type_ref, "uint8")
                ordered.append(
                    RteTypeDefEntry(
                        name=dt.short_name,
                        category="ARRAY",
                        c_type=elem_c,
                        array_size=dt.array_size or 1,
                    )
                )
            elif dt.category in ("STRUCTURE", "UNION"):
                fields_c = [
                    (f.name, swc_index.resolve_c_type_name(f.type_ref, "uint8"), f.array_size)
                    for f in dt.fields
                ]
                ordered.append(
                    RteTypeDefEntry(
                        name=dt.short_name,
                        category=dt.category,
                        c_type=dt.short_name,
                        fields=fields_c,
                    )
                )
            else:
                ordered.append(
                    RteTypeDefEntry(
                        name=dt.short_name,
                        category=dt.category,
                        c_type=base_c or "uint8",
                        enum_literals=list(dt.compu_literals),
                    )
                )
            ordered[-1].referenced = dt.short_name in referenced
            ordered[-1].dependencies = list(dict.fromkeys(dep.short_name for dep in deps))
            ordered[-1].bit_masks = list(getattr(swc_index, "compu_masks", {}).get(dt.compu_method_ref, []))
            visiting.discard(dt.short_name)
            done.add(dt.short_name)

        for dt_name in sorted(needed):
            _emit(needed[dt_name])

        return ordered
