"""Pure-Python domain service backing the 4-tab RTE / SchM Configuration Workbench."""

import copy
import difflib
import os
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from ...core import project_paths
from ...core.config_manager import PreLockedError
from ...core.model.configuration_model import (
    EcucContainerValue,
    EcucParameterValue,
    EcucReferenceValue,
)
from ...core.model.ecuc_paths import strip_ecuc_prefixes
from .extractor import RteModelExtractor, _ar_leaf, _as_bool, _parse_int
from .generator import (
    RteSchMGenerator,
    has_project_overlay_templates,
    run_rte_schm_pipeline,
)
from .ib_parser import BswIbEventData, BswIbImplData, BswIbIndex, BswIbModuleData
from .model import (
    LdComChannelModel,
    RteGenerationReport,
    RteIocChannelModel,
    RtePreviewFile,
    RteTransformerStepModel,
)
from .swc_parser import SwcSystemIndex, SwcTypeData

EA_MECHANISMS: Tuple[str, ...] = (
    "ALL_INTERRUPT_BLOCKING",
    "OS_INTERRUPT_BLOCKING",
    "OS_RESOURCE",
    "OS_SPINLOCK",
    "COOPERATIVE_RUNNABLE_PLACEMENT",
    "NONE",
    "CUSTOM",
)
GENERATION_MODES: Tuple[str, ...] = ("COMPATIBILITY_MODE", "VENDOR_MODE")
OPTIMIZATION_MODES: Tuple[str, ...] = ("RUNTIME", "MEMORY", "NONE")
_NON_BSW_AUTO_SUGGEST = frozenset({"Rte", "Os", "EcuC", "MemMap"})


@dataclass
class BswInstanceRow:
    """Summary row for Tab 1 (BSW instances vs loaded modules and IB metadata)."""

    module_name: str
    instance_name: str
    status: str  # "active" | "unloaded" | "unregistered"
    api_name: str
    memmap_header: str
    entity_count: int
    ea_configured_count: int
    ea_ib_count: int
    mapping_count: int
    ib_source: str


@dataclass
class ExclusiveAreaRow:
    """Matrix row for Tab 2 (SchM ExclusiveArea protection settings)."""

    module_name: str
    api_name: str
    instance_name: str
    ea_name: str
    ea_ref: Optional[str]
    configured: bool
    mechanism: str
    os_resource: Optional[str]
    os_spinlock: Optional[str]
    generate_function: bool
    validation_error: Optional[str] = None


@dataclass
class OsTaskInfo:
    """OS Task metadata for Tab 3 (Event-to-Task mapping)."""

    name: str
    priority: Optional[int] = None
    task_type: Optional[str] = None
    stack_size: Optional[int] = None
    missing_in_os: bool = False
    is_init: bool = False


@dataclass
class TaskEventMappingRow:
    """Mapping row for Tab 3 (mapped BSW/SWC events and unmapped BSW events)."""

    instance_name: str
    module_name: str
    api_name: str
    mapping_name: str
    event_name: str
    event_ref: Optional[str]
    event_kind: str
    entity_name: Optional[str]
    period_sec: Optional[float]
    task_name: Optional[str]
    position: Optional[int]
    immediate_restart: bool
    is_swc: bool = False
    has_ecuc_container: bool = True
    used_os_event: Optional[str] = None
    used_os_alarm: Optional[str] = None
    used_os_schtbl_ep: Optional[str] = None


@dataclass
class OsActivationInfo:
    """Stage-3 ``RteOsInteraction/RteUsedOsActivation`` summary row."""

    name: str
    container_path: str
    task_name: Optional[str] = None
    alarm_name: Optional[str] = None
    schedule_table_name: Optional[str] = None
    expected_tick_duration: Optional[float] = None
    expected_offset: Optional[float] = None
    resolved_task_names: Tuple[str, ...] = ()


@dataclass
class RteSchmDiagnostic:
    """Structured diagnostic emitted by :meth:`RteWorkbenchService.collect_diagnostics`."""

    severity: str  # "error" | "warning" | "info"
    code: str
    message: str
    container_path: str
    parameter_name: Optional[str] = None
    workbench_tab: int = 0
    suggested_fix: Optional[str] = None
    solving_action_id: Optional[str] = None
    solving_action_label: Optional[str] = None
    # Component + port, plus the data element for sender/receiver mappings.
    target_key: Optional[Tuple[str, ...]] = None


@dataclass
class RteGenerationSettings:
    """Global flags from ``RteGeneration`` and ``RteBswGeneral`` for Tab 4."""

    enable_multi_core: bool = False
    enable_memory_protection: bool = False
    dev_error_detect: bool = False
    dev_error_detect_uninit: bool = False
    disable_rte_init_memory: bool = False
    vfb_trace_enabled: bool = False
    schm_version_info_api: bool = False
    generation_mode: str = "COMPATIBILITY_MODE"
    optimization_mode: str = "RUNTIME"
    enforce_ioc: bool = False
    enforce_queued_ioc: bool = False
    ioc_return_value: str = "RTE_IOC"


@dataclass
class RteConfigSnapshot:
    """Deep-cloned snapshot of ``Rte`` top-level containers, module metadata, dirty flag, and Phase 2/3 overlays."""

    containers: List[EcucContainerValue]
    is_modified: bool
    data_mappings: List[Dict[str, Any]] = field(default_factory=list)
    service_connectors: List[Dict[str, Any]] = field(default_factory=list)
    instance_params: List[Dict[str, Any]] = field(default_factory=list)
    project_is_modified: Optional[bool] = None
    module_parameter_values: Dict[str, EcucParameterValue] = field(default_factory=dict)
    variant_overrides: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    os_containers: Optional[List[EcucContainerValue]] = None
    os_is_modified: Optional[bool] = None
    com_containers: Optional[List[EcucContainerValue]] = None
    com_is_modified: Optional[bool] = None
    pb_variants: List[Dict[str, Any]] = field(default_factory=list)
    implementation_config_variant: Optional[str] = None


def _clone_param_value(param: EcucParameterValue) -> EcucParameterValue:
    return EcucParameterValue(
        definition_ref=param.definition_ref,
        value=param.value[:] if isinstance(param.value, list) else param.value,
        index=param.index,
        dest_type=param.dest_type,
        is_modified=param.is_modified,
        last_modified=param.last_modified,
    )


def _clone_ref_value(ref: EcucReferenceValue) -> EcucReferenceValue:
    return EcucReferenceValue(
        definition_ref=ref.definition_ref,
        value_ref=ref.value_ref,
        dest_type=ref.dest_type,
        value_ref_dest=ref.value_ref_dest,
        context_element_refs=list(ref.context_element_refs),
        is_instance_reference=ref.is_instance_reference,
        index=ref.index,
        is_modified=ref.is_modified,
    )


def _clone_container_tree(src: EcucContainerValue) -> EcucContainerValue:
    """Clone an ``EcucContainerValue`` tree preserving ARXML metadata without runtime pointers."""
    cloned = EcucContainerValue(
        short_name=src.short_name,
        definition_ref=src.definition_ref,
        def_dest_type=src.def_dest_type,
        index=src.index,
        variant=src.variant,
        uuid=src.uuid,
        is_modified=src.is_modified,
        last_modified=src.last_modified,
        unknown_parameters=copy.deepcopy(src.unknown_parameters),
    )
    for pname, pval in src.parameter_values.items():
        cloned.parameter_values[pname] = _clone_param_value(pval)
    for pname, plist in src.multi_parameter_values.items():
        cloned.multi_parameter_values[pname] = [_clone_param_value(p) for p in plist]
    for rname, rval in src.reference_values.items():
        cloned.reference_values[rname] = _clone_ref_value(rval)
    for rname, rlist in src.multi_reference_values.items():
        cloned.multi_reference_values[rname] = [_clone_ref_value(r) for r in rlist]
    for sub in getattr(src, "sub_containers", []) or []:
        cloned.add_sub_container(_clone_container_tree(sub))
    cloned.is_modified = src.is_modified
    cloned.last_modified = src.last_modified
    return cloned


def _snapshot_module_cfg(project: Any, module_name: str) -> Tuple[Optional[List[EcucContainerValue]], Optional[bool]]:
    if project is None:
        return None, None
    mgr = (getattr(project, "module_managers", None) or {}).get(module_name)
    cfg = getattr(mgr, "configuration", None) if mgr is not None else None
    if cfg is None:
        return None, None
    return (
        [_clone_container_tree(c) for c in getattr(cfg, "containers", []) or []],
        bool(getattr(cfg, "is_modified", False)),
    )


def _restore_module_cfg(
    project: Any,
    module_name: str,
    containers: Optional[List[EcucContainerValue]],
    is_modified: Optional[bool],
) -> None:
    if project is None or containers is None:
        return
    mgr = (getattr(project, "module_managers", None) or {}).get(module_name)
    cfg = getattr(mgr, "configuration", None) if mgr is not None else None
    if cfg is None:
        return
    if hasattr(project, "unregister_container_references"):
        for existing in list(getattr(cfg, "containers", []) or []):
            project.unregister_container_references(existing)
    cfg.containers.clear()
    if hasattr(cfg, "_instance_registry"):
        cfg._instance_registry.clear()
    for snap_c in containers:
        cfg.add_container(_clone_container_tree(snap_c))
    if is_modified is not None:
        cfg.is_modified = is_modified


def snapshot_rte_config(rte_cfg: Any, *, project: Any = None) -> RteConfigSnapshot:
    """Capture an isolated snapshot of ``rte_cfg`` containers, module params/variants, dirty flag, and overlays."""
    mappings = [copy.deepcopy(x) for x in (getattr(project, "rte_data_mappings", []) or [])] if project is not None else []
    connectors = [copy.deepcopy(x) for x in (getattr(project, "rte_service_connectors", []) or [])] if project is not None else []
    inst_params = [copy.deepcopy(x) for x in (getattr(project, "rte_instance_params", []) or [])] if project is not None else []
    mod_params = {
        k: _clone_param_value(v)
        for k, v in (getattr(rte_cfg, "parameter_values", {}) or {}).items()
    }
    var_overrides = copy.deepcopy(getattr(rte_cfg, "variant_overrides", {}) or {})
    proj_mod = (
        bool(getattr(project, "is_modified", False))
        if project is not None and hasattr(project, "is_modified")
        else None
    )
    os_containers, os_is_modified = _snapshot_module_cfg(project, "Os")
    com_containers, com_is_modified = _snapshot_module_cfg(project, "Com")
    pb_variants = [copy.deepcopy(x) for x in (getattr(project, "rte_pb_variants", []) or [])] if project is not None else []
    icv = getattr(rte_cfg, "implementation_config_variant", None)
    return RteConfigSnapshot(
        containers=[_clone_container_tree(c) for c in getattr(rte_cfg, "containers", []) or []],
        is_modified=bool(getattr(rte_cfg, "is_modified", False)),
        data_mappings=mappings,
        service_connectors=connectors,
        instance_params=inst_params,
        project_is_modified=proj_mod,
        module_parameter_values=mod_params,
        variant_overrides=var_overrides,
        os_containers=os_containers,
        os_is_modified=os_is_modified,
        com_containers=com_containers,
        com_is_modified=com_is_modified,
        pb_variants=pb_variants,
        implementation_config_variant=icv,
    )


def restore_rte_config(
    rte_cfg: Any,
    snapshot: RteConfigSnapshot,
    *,
    project: Any = None,
) -> None:
    """Restore ``rte_cfg`` containers/registry, module params/variants, and Phase 2/3 overlays to ``snapshot``."""
    if project is not None and hasattr(project, "unregister_container_references"):
        for existing in list(getattr(rte_cfg, "containers", []) or []):
            project.unregister_container_references(existing)
    rte_cfg.containers.clear()
    if hasattr(rte_cfg, "_instance_registry"):
        rte_cfg._instance_registry.clear()
    for snap_c in snapshot.containers:
        rte_cfg.add_container(_clone_container_tree(snap_c))
    if hasattr(rte_cfg, "parameter_values") and isinstance(rte_cfg.parameter_values, dict):
        rte_cfg.parameter_values.clear()
        for k, v in (getattr(snapshot, "module_parameter_values", {}) or {}).items():
            rte_cfg.parameter_values[k] = _clone_param_value(v)
    if hasattr(rte_cfg, "variant_overrides"):
        rte_cfg.variant_overrides = copy.deepcopy(getattr(snapshot, "variant_overrides", {}) or {})
    if hasattr(rte_cfg, "implementation_config_variant"):
        rte_cfg.implementation_config_variant = getattr(snapshot, "implementation_config_variant", None)
    rte_cfg.is_modified = snapshot.is_modified
    if project is not None:
        if snapshot.project_is_modified is not None and hasattr(project, "is_modified"):
            project.is_modified = snapshot.project_is_modified
        if hasattr(project, "rte_data_mappings"):
            project.rte_data_mappings = [copy.deepcopy(x) for x in (getattr(snapshot, "data_mappings", []) or [])]
        if hasattr(project, "rte_service_connectors"):
            project.rte_service_connectors = [copy.deepcopy(x) for x in (getattr(snapshot, "service_connectors", []) or [])]
        if hasattr(project, "rte_instance_params"):
            project.rte_instance_params = [copy.deepcopy(x) for x in (getattr(snapshot, "instance_params", []) or [])]
        if hasattr(project, "rte_pb_variants"):
            project.rte_pb_variants = [copy.deepcopy(x) for x in (getattr(snapshot, "pb_variants", []) or [])]
        _restore_module_cfg(project, "Os", getattr(snapshot, "os_containers", None), getattr(snapshot, "os_is_modified", None))
        _restore_module_cfg(project, "Com", getattr(snapshot, "com_containers", None), getattr(snapshot, "com_is_modified", None))
        resolve_fn = getattr(project, "resolve_all_references", None)
        if callable(resolve_fn):
            resolve_fn(force=True)
        build_fn = getattr(project, "build_reverse_reference_index", None)
        if callable(build_fn):
            build_fn()


@dataclass
class SyncSummary:
    """Result counts returned by :meth:`RteWorkbenchService.sync_bsw_instances`."""

    added_instances: int = 0
    added_exclusive_areas: int = 0
    removed_instances: int = 0
    skipped_locked: List[str] = field(default_factory=list)


@dataclass
class DataMappingRow:
    """Tab 4 row mapping an SWC SR P/R port to a ComSignal or inter-SWC connector."""

    component_name: str
    swc_type_name: str
    port_name: str
    data_element_name: str
    direction: str  # "TX" | "RX"
    c_type: str
    system_signal_name: str = ""
    system_signal_ref: str = ""
    com_signal_name: str = ""
    com_signal_direction: str = ""
    status: str = "unmapped"  # "mapped" | "inter_swc" | "unmapped" | "broken_com" | "direction_mismatch"
    source: str = "none"  # "arxml" | "overlay" | "none"
    binding_target_kind: str = "COM_SIGNAL"  # "COM_SIGNAL" | "COM_SIGNAL_GROUP" | "LDCOM_IPDU"
    transformer_summary: str = ""

    @property
    def target_key(self) -> Tuple[str, str, str]:
        return self.component_name, self.port_name, self.data_element_name


@dataclass
class ServicePortRow:
    """Tab 5 row describing an SWC Client/Mode/Service R-Port and its connected provider."""

    requester_component: str
    requester_swc_type: str
    requester_port: str
    interface_name: str
    interface_kind: str  # "CS" | "MODE" | "SR"
    is_service: bool
    provider_component: str = ""
    provider_port: str = ""
    server_symbol: str = ""
    status: str = "unconnected"  # "connected" | "unconnected" | "broken"
    source: str = "none"  # "arxml" | "overlay" | "none"

    @property
    def target_key(self) -> Tuple[str, str]:
        return self.requester_component, self.requester_port


@dataclass
class SwcInstanceSummaryRow:
    """Summary of SWC instances, OsApplication core partitioning, mappings, and health."""

    instance_name: str
    swc_type_name: str
    is_service: bool
    os_application: str
    core_id: int
    port_count: int
    runnable_count: int
    mapped_events: int
    unmapped_events: int
    supports_multiple_instantiation: bool = False
    registered_in_ecuc: bool = True
    health_status: str = "ok"
    health_issue_count: int = 0


@dataclass
class SystemInputStatus:
    """Summary of ``system/`` description files, SWC inventory, and IB modules."""

    system_dir: Optional[str]
    system_dir_exists: bool
    arxml_file_count: int
    swc_type_count: int
    swc_prototype_count: int
    registered_swc_count: int
    unregistered_swc_count: int
    ib_module_count: int


@dataclass
class SwcPortDetailRow:
    """Contextual SR port row displayed inside the SWC Ports & Data Mapping sub-tab."""

    port_name: str
    direction: str  # "TX" | "RX"
    interface_name: str
    interface_kind: str
    data_element_name: str
    c_type: str
    comspec_kind: str  # "QUEUED" | "NONQUEUED"
    access_kind: str  # "EXPLICIT" | "IMPLICIT" | "MIXED" | "-"
    is_queued: bool = False
    queue_length: int = 0
    target_summary: str = ""
    status: str = "unmapped"
    data_mapping_row: Optional[DataMappingRow] = None


@dataclass
class SwcServiceDetailRow:
    """Contextual CS / Mode / Service port row inside the SWC Service Mapping sub-tab."""

    port_name: str
    direction: str  # "R" | "P"
    interface_name: str
    interface_kind: str
    is_service: bool
    peer_component: str = ""
    peer_port: str = ""
    server_symbol: str = ""
    port_defined_args: str = ""
    status: str = "unconnected"
    service_port_row: Optional[ServicePortRow] = None


@dataclass
class SwcRunnableEventRow:
    """Contextual runnable & triggering event row inside the SWC Runnables & Events sub-tab."""

    runnable_name: str
    symbol: str
    can_be_concurrent: bool
    event_name: str
    event_kind: str
    trigger_summary: str
    task_name: Optional[str] = None
    position: Optional[int] = None
    os_event: Optional[str] = None


@dataclass
class SwcInternalDataRow:
    """Contextual PIM / IRV entry inside the SWC Internal Data sub-tab."""

    kind: str  # "PIM" | "IRV (Explicit)" | "IRV (Implicit)"
    short_name: str
    c_type: str
    init_value: str
    access_summary: str
    generated_api: str


@dataclass
class SwcExclusiveAreaRow:
    """Contextual ExclusiveArea row inside the SWC ExclusiveAreas sub-tab."""

    instance_name: str
    ea_name: str
    ea_ref: Optional[str]
    configured: bool
    mechanism: str
    os_resource: Optional[str]
    os_spinlock: Optional[str]
    referencing_runnables: List[str] = field(default_factory=list)


@dataclass
class SwcComponentDetail:
    """Aggregated detail payload for a single selected SWC prototype."""

    instance_name: str
    ecuc_container_name: str
    swc_type_name: str
    is_service: bool
    supports_multiple_instantiation: bool
    os_application: str
    core_id: int
    registered_in_ecuc: bool
    health_status: str
    health_summary: str
    ports: List[SwcPortDetailRow] = field(default_factory=list)
    services: List[SwcServiceDetailRow] = field(default_factory=list)
    runnable_events: List[SwcRunnableEventRow] = field(default_factory=list)
    internal_data: List[SwcInternalDataRow] = field(default_factory=list)
    exclusive_areas: List[SwcExclusiveAreaRow] = field(default_factory=list)


@dataclass
class BswSchedulableEntityRow:
    """Schedulable entity & mapped event summary for BSW Master-Detail view."""

    module_name: str
    entity_name: str
    symbol: str
    event_name: str
    event_kind: str
    period_sec: Optional[float]
    task_name: Optional[str]
    position: Optional[int]


def format_period_label(period_sec: Optional[float]) -> str:
    """Format a timing period in seconds into a human-friendly ``ms`` / ``s`` label."""
    if period_sec is None:
        return "-"
    if period_sec == 0:
        return "0 s"
    if period_sec < 1.0:
        return f"{period_sec * 1000:g} ms"
    return f"{period_sec:g} s"


def compute_preview_diff(preview_file: RtePreviewFile) -> str:
    """Compute a non-mutating unified diff against the existing file on disk."""
    if preview_file.status == "unchanged":
        return "/* 与磁盘现有文件完全一致，无差异 */\n"
    if preview_file.status == "preserved":
        return "/* 磁盘已存在既有桩文件，生成时将保留原文件不覆盖 */\n"

    new_lines = preview_file.content.splitlines()
    if preview_file.status == "new" or not preview_file.target_path.is_file():
        diff_lines = list(
            difflib.unified_diff(
                [],
                new_lines,
                fromfile="/dev/null",
                tofile=f"generated/{preview_file.filename}",
                lineterm="",
            )
        )
    else:
        old_lines = preview_file.target_path.read_text(encoding="utf-8", errors="replace").splitlines()
        diff_lines = list(
            difflib.unified_diff(
                old_lines,
                new_lines,
                fromfile=f"disk/{preview_file.filename}",
                tofile=f"generated/{preview_file.filename}",
                lineterm="",
            )
        )
        if not diff_lines:
            return "/* 与磁盘现有文件完全一致，无差异 */\n"

    return ("\n".join(diff_lines) + "\n") if diff_lines else ""


class RteWorkbenchService:
    """Qt-free ECUC/InternalBehavior coordinator for the RTE/SchM Workbench."""

    def __init__(self, project: Any) -> None:
        self.project = project
        self._ib_cache: Optional[BswIbIndex] = None
        self._swc_cache: Optional[SwcSystemIndex] = None

    # ------------------------------------------------------------------
    # Internal lookups & ARXML write-back helpers
    # ------------------------------------------------------------------

    def _managers(self) -> Dict[str, Any]:
        return getattr(self.project, "module_managers", {}) or {}

    def _rte_manager(self) -> Optional[Any]:
        return self._managers().get("Rte")

    def _rte_cfg(self) -> Optional[Any]:
        mgr = self._rte_manager()
        return getattr(mgr, "configuration", None) if mgr is not None else None

    def has_rte_module(self) -> bool:
        return self._rte_cfg() is not None

    def reload_ib_index(self) -> BswIbIndex:
        self._ib_cache = RteModelExtractor._load_ib_index(self.project)
        return self._ib_cache

    def _ib_index(self) -> BswIbIndex:
        if self._ib_cache is None:
            return self.reload_ib_index()
        return self._ib_cache

    def reload_swc_index(self) -> SwcSystemIndex:
        self._swc_cache = RteModelExtractor._load_swc_index(self.project)
        return self._swc_cache

    def _swc_index(self) -> SwcSystemIndex:
        if self._swc_cache is None:
            return self.reload_swc_index()
        return self._swc_cache

    def _base_def(self) -> str:
        rte_cfg = self._rte_cfg()
        dref = getattr(rte_cfg, "definition_ref", None) if rte_cfg is not None else None
        return (dref or "/MICROSAR/Rte").rstrip("/")

    def _mark_rte_modified(self) -> None:
        rte_cfg = self._rte_cfg()
        if rte_cfg is not None:
            rte_cfg.is_modified = True
        if self.project is not None and hasattr(self.project, "is_modified"):
            self.project.is_modified = True

    def _check_editable(self, instance: Any, name: Optional[str] = None) -> None:
        rte_mgr = self._rte_manager()
        checker = getattr(rte_mgr, "check_editable", None) if rte_mgr is not None else None
        if callable(checker):
            checker(instance, name)

    def _module_ref_prefix(self, module_name: str, container_name: Optional[str] = None) -> str:
        proj_type = getattr(self.project, "project_type", None)
        type_name = getattr(proj_type, "name", "")
        if type_name == "EB_TRESOS":
            return f"/{module_name}/{container_name}" if container_name else f"/{module_name}/{module_name}"
        return f"/ActiveEcuC/{module_name}/{container_name}" if container_name else f"/ActiveEcuC/{module_name}"

    def capture_snapshot(self) -> Optional[RteConfigSnapshot]:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return None
        return snapshot_rte_config(rte_cfg, project=self.project)

    def restore_snapshot(self, snapshot: Optional[RteConfigSnapshot]) -> None:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None or snapshot is None:
            return
        restore_rte_config(rte_cfg, snapshot, project=self.project)

    def _set_param(
        self,
        container: EcucContainerValue,
        name: str,
        value: Any,
        dest_type: str,
    ) -> None:
        self._check_editable(container, name)
        base = (container.definition_ref or self._base_def()).rstrip("/")
        container.set_parameter_value(name, value, f"{base}/{name}")
        pval = container.parameter_values[name]
        pval.dest_type = dest_type
        self._mark_rte_modified()

    def _set_ref(
        self,
        container: EcucContainerValue,
        name: str,
        value_ref: str,
        *,
        dest_type: str,
        value_ref_dest: str,
    ) -> None:
        self._check_editable(container, name)
        base = (container.definition_ref or self._base_def()).rstrip("/")
        container.set_reference_value(
            name,
            value_ref,
            f"{base}/{name}",
            dest_type=dest_type,
            value_ref_dest=value_ref_dest,
        )
        self._mark_rte_modified()

    def _remove_ref(self, container: EcucContainerValue, name: str) -> bool:
        if name in container.reference_values:
            self._check_editable(container, name)
            del container.reference_values[name]
            container.mark_modified()
            self._mark_rte_modified()
            return True
        return False

    def _bsw_instance_containers(self) -> List[EcucContainerValue]:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return []
        return [
            c
            for c in getattr(rte_cfg, "containers", []) or []
            if _ar_leaf(getattr(c, "definition_ref", None)) == "RteBswModuleInstance"
        ]

    def _swc_instance_containers(self) -> List[EcucContainerValue]:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return []
        return [
            c
            for c in getattr(rte_cfg, "containers", []) or []
            if _ar_leaf(getattr(c, "definition_ref", None)) == "RteSwComponentInstance"
        ]

    @staticmethod
    def _target_mod_of_instance(container: EcucContainerValue) -> str:
        cfg_ref_v = container.reference_values.get("RteBswModuleConfigurationRef")
        cfg_ref = cfg_ref_v.value_ref if cfg_ref_v else None
        return RteModelExtractor._resolve_target_module_name(cfg_ref, container.short_name)

    def _find_bsw_instance(self, instance_name: str) -> Optional[EcucContainerValue]:
        for c in self._bsw_instance_containers():
            if c.short_name == instance_name:
                return c
        return None

    def _find_or_create_top_container(self, short_name: str, def_leaf: str) -> EcucContainerValue:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            raise ValueError("当前工程未加载 Rte 模块或其配置为空")
        for c in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(c, "definition_ref", None)) == def_leaf:
                return c
        inst = EcucContainerValue(
            short_name=short_name,
            definition_ref=f"{self._base_def()}/{def_leaf}",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        self._check_editable(rte_cfg, None)
        rte_cfg.add_container(inst)
        self._mark_rte_modified()
        return inst

    def _pkg_impl_meta(self, module_name: str) -> Dict[str, Any]:
        pkg = (getattr(self.project, "packages", {}) or {}).get(module_name)
        if pkg is None:
            return {}
        try:
            return pkg.read_impl_metadata() or {}
        except Exception:
            return {}

    def _resolve_module_impl_and_ib(
        self,
        module_name: str,
        container: Optional[EcucContainerValue] = None,
        ib_index: Optional[BswIbIndex] = None,
    ) -> Tuple[str, Optional[BswIbImplData], Optional[BswIbModuleData], Dict[str, Any]]:
        idx = ib_index or self._ib_index()
        pkg_impl = self._pkg_impl_meta(module_name)

        impl_ref: Optional[str] = None
        if container is not None:
            impl_v = container.reference_values.get("RteBswImplementationRef")
            if impl_v and impl_v.value_ref:
                impl_ref = impl_v.value_ref.strip().rstrip("/")
        ib_impl = idx.impls_by_path.get(impl_ref) if impl_ref else None
        if ib_impl is None and pkg_impl.get("ar_path"):
            ib_impl = idx.impls_by_path.get(str(pkg_impl["ar_path"]).strip().rstrip("/"))
        if ib_impl is None:
            for cand in idx.impls_by_path.values():
                if cand.short_name in (f"{module_name}_Impl", module_name):
                    ib_impl = cand
                    break

        vendor_id = pkg_impl.get("vendor_id") or (ib_impl.vendor_id if ib_impl else None)
        vendor_infix = pkg_impl.get("vendor_api_infix") or (ib_impl.vendor_api_infix if ib_impl else None)
        if vendor_infix and vendor_id:
            api_name = f"{module_name}_{str(vendor_id).strip()}_{str(vendor_infix).strip()}"
        else:
            api_name = module_name

        if container is not None:
            ib_data = RteModelExtractor._resolve_ib_data(
                container=container,
                target_mod=module_name,
                api_name=api_name,
                impl_data=ib_impl,
                ib_index=idx,
            )
        else:
            ib_data = None
            if ib_impl is not None and ib_impl.behavior_ref:
                ib_data = idx.by_behavior_path.get(ib_impl.behavior_ref.strip().rstrip("/"))
            if ib_data is None:
                cands = idx.by_module_name.get(module_name, [])
                if cands:
                    ib_data = cands[0]
        return api_name, ib_impl, ib_data, pkg_impl

    # ------------------------------------------------------------------
    # Tab 1: BSW Module Instances & Sync
    # ------------------------------------------------------------------

    def list_bsw_instance_rows(self) -> List[BswInstanceRow]:
        """List active, unloaded, and unregistered loaded BSW modules."""
        if not self.has_rte_module():
            return []
        managers = self._managers()
        ib_index = self._ib_index()
        memmap_mods = RteModelExtractor._collect_memmap_modules(managers.get("MemMap"))

        rows: List[BswInstanceRow] = []
        registered_mods: Set[str] = set()

        for container in self._bsw_instance_containers():
            target_mod = self._target_mod_of_instance(container)
            if not target_mod or target_mod == "Rte":
                continue
            registered_mods.add(target_mod)
            is_loaded = target_mod in managers and getattr(managers[target_mod], "configuration", None) is not None

            ea_subs = [
                sub
                for sub in getattr(container, "sub_containers", []) or []
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "RteBswExclusiveAreaImpl"
            ]
            mapped_ev_count = sum(
                1
                for sub in getattr(container, "sub_containers", []) or []
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "RteBswEventToTaskMapping"
                and (
                    sub.reference_values.get("RteBswMappedToTaskRef") is not None
                    and bool(sub.reference_values["RteBswMappedToTaskRef"].value_ref)
                )
            )

            api_name, ib_impl, ib_data, _ = self._resolve_module_impl_and_ib(
                target_mod, container=container, ib_index=ib_index
            )
            if is_loaded:
                mod_model = RteModelExtractor._build_bsw_module_model(
                    project=self.project,
                    container=container,
                    target_mod=target_mod,
                    ib_index=ib_index,
                    memmap_mods=memmap_mods,
                    report=RteGenerationReport(),
                )
                rows.append(
                    BswInstanceRow(
                        module_name=target_mod,
                        instance_name=container.short_name,
                        status="active",
                        api_name=mod_model.api_name,
                        memmap_header=mod_model.memmap_header,
                        entity_count=len(mod_model.schedulable_entities),
                        ea_configured_count=len(ea_subs),
                        ea_ib_count=len(ib_data.exclusive_areas) if ib_data else 0,
                        mapping_count=mapped_ev_count,
                        ib_source=ib_data.source_file if ib_data else "",
                    )
                )
            else:
                rows.append(
                    BswInstanceRow(
                        module_name=target_mod,
                        instance_name=container.short_name,
                        status="unloaded",
                        api_name=api_name,
                        memmap_header="-",
                        entity_count=len(ib_data.schedulable_entities) if ib_data else 0,
                        ea_configured_count=len(ea_subs),
                        ea_ib_count=len(ib_data.exclusive_areas) if ib_data else 0,
                        mapping_count=mapped_ev_count,
                        ib_source=ib_data.source_file if ib_data else "",
                    )
                )

        for mod_name in sorted(managers):
            if mod_name in registered_mods:
                continue
            mgr = managers[mod_name]
            if getattr(mgr, "configuration", None) is None:
                continue
            api_name, ib_impl, ib_data, _ = self._resolve_module_impl_and_ib(
                mod_name, container=None, ib_index=ib_index
            )
            has_ib_behavior = bool(
                ib_data and (ib_data.schedulable_entities or ib_data.exclusive_areas or ib_data.events)
            )
            if mod_name in _NON_BSW_AUTO_SUGGEST and not has_ib_behavior:
                continue
            rows.append(
                BswInstanceRow(
                    module_name=mod_name,
                    instance_name="",
                    status="unregistered",
                    api_name=api_name,
                    memmap_header=ib_impl.memmap_artifact_header if (ib_impl and ib_impl.memmap_artifact_header) else f"{api_name}_MemMap.h",
                    entity_count=len(ib_data.schedulable_entities) if ib_data else 0,
                    ea_configured_count=0,
                    ea_ib_count=len(ib_data.exclusive_areas) if ib_data else 0,
                    mapping_count=0,
                    ib_source=ib_data.source_file if ib_data else "",
                )
            )

        status_order = {"active": 0, "unloaded": 1, "unregistered": 2}
        rows.sort(key=lambda r: (status_order.get(r.status, 9), r.module_name))
        return rows

    def add_bsw_instance(
        self,
        module_name: str,
        *,
        populate_exclusive_areas: bool = True,
    ) -> EcucContainerValue:
        """Create and register an ``RteBswModuleInstance`` container for ``module_name``."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            raise ValueError("当前工程未加载 Rte 模块或其配置为空")

        for existing in self._bsw_instance_containers():
            if existing.short_name == module_name or self._target_mod_of_instance(existing) == module_name:
                return existing

        ib_index = self._ib_index()
        _, ib_impl, ib_data, pkg_impl = self._resolve_module_impl_and_ib(
            module_name, container=None, ib_index=ib_index
        )
        impl_ref = pkg_impl.get("ar_path") or (ib_impl.ar_path if ib_impl else None)

        inst = EcucContainerValue(
            short_name=module_name,
            definition_ref=f"{self._base_def()}/RteBswModuleInstance",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        self._check_editable(rte_cfg, None)
        rte_cfg.add_container(inst)
        try:
            self._set_ref(
                inst,
                "RteBswModuleConfigurationRef",
                self._module_ref_prefix(module_name),
                dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                value_ref_dest="ECUC-MODULE-CONFIGURATION-VALUES",
            )
            if impl_ref:
                self._set_ref(
                    inst,
                    "RteBswImplementationRef",
                    str(impl_ref).strip(),
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="BSW-IMPLEMENTATION",
                )
            if populate_exclusive_areas and ib_data is not None:
                path_by_ea = {ea_sn: ea_path for ea_path, ea_sn in ib_data.exclusive_area_paths.items()}
                for ea_name in ib_data.exclusive_areas:
                    self._create_exclusive_area_sub(inst, ea_name, ea_ref=path_by_ea.get(ea_name))
        except PreLockedError:
            rte_cfg.remove_container(inst)
            raise

        self._mark_rte_modified()
        return inst

    def remove_bsw_instance(self, instance_name: str) -> bool:
        """Remove the named ``RteBswModuleInstance`` from ``Rte`` configuration."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return False
        inst = self._find_bsw_instance(instance_name)
        if inst is None:
            return False
        self._check_editable(inst, None)
        rte_cfg.remove_container(inst)
        rte_mgr = self._rte_manager()
        if rte_mgr is not None and getattr(rte_mgr, "project_context", None) is not None:
            rte_mgr.project_context.unregister_container_references(inst)
        self._mark_rte_modified()
        return True

    def sync_bsw_instances(
        self,
        *,
        add_missing_modules: bool = False,
        sync_exclusive_areas: bool = True,
        remove_unloaded: bool = False,
    ) -> SyncSummary:
        """Synchronize ``RteBswModuleInstance`` rows and IB ExclusiveAreas."""
        summary = SyncSummary()
        rows = self.list_bsw_instance_rows()

        if remove_unloaded:
            for row in rows:
                if row.status != "unloaded":
                    continue
                try:
                    if self.remove_bsw_instance(row.instance_name):
                        summary.removed_instances += 1
                except PreLockedError as exc:
                    summary.skipped_locked.append(str(exc))

        if add_missing_modules:
            for row in rows:
                if row.status != "unregistered":
                    continue
                try:
                    self.add_bsw_instance(row.module_name, populate_exclusive_areas=False)
                    summary.added_instances += 1
                except PreLockedError as exc:
                    summary.skipped_locked.append(str(exc))

        if sync_exclusive_areas:
            added_ea, locked_ea = self._sync_missing_exclusive_areas_detailed()
            summary.added_exclusive_areas = added_ea
            summary.skipped_locked.extend(locked_ea)

        return summary

    # ------------------------------------------------------------------
    # Tab 2: SchM ExclusiveArea Matrix
    # ------------------------------------------------------------------

    def list_bsw_schedulable_entities(self, module_name: str) -> List[BswSchedulableEntityRow]:
        """Return IB schedulable entities and event-to-task bindings for ``module_name``."""
        if not module_name:
            return []
        ib_index = self._ib_index()
        container = next(
            (c for c in self._bsw_instance_containers() if self._target_mod_of_instance(c) == module_name),
            None,
        )
        _, _, ib_data, _ = self._resolve_module_impl_and_ib(
            module_name, container=container, ib_index=ib_index
        )
        mapped_by_task, unmapped = self.list_task_mappings(include_swc=False)
        ev_by_entity: Dict[str, List[TaskEventMappingRow]] = {}
        for task_rows in mapped_by_task.values():
            for row in task_rows:
                if row.module_name == module_name and row.entity_name:
                    ev_by_entity.setdefault(row.entity_name, []).append(row)
        for row in unmapped:
            if row.module_name == module_name and row.entity_name:
                ev_by_entity.setdefault(row.entity_name, []).append(row)

        rows: List[BswSchedulableEntityRow] = []
        seen_entities: Set[str] = set()
        if ib_data is not None:
            for entity_sn, entry_name in sorted(
                ib_data.schedulable_entities, key=lambda pair: (pair[1] or pair[0])
            ):
                sym = entry_name or entity_sn
                seen_entities.add(entity_sn)
                seen_entities.add(sym)
                ev_matches = ev_by_entity.get(entity_sn) or ev_by_entity.get(sym) or []
                if ev_matches:
                    for m in ev_matches:
                        rows.append(
                            BswSchedulableEntityRow(
                                module_name=module_name,
                                entity_name=entity_sn,
                                symbol=sym,
                                event_name=m.event_name,
                                event_kind=m.event_kind,
                                period_sec=m.period_sec,
                                task_name=m.task_name,
                                position=m.position,
                            )
                        )
                else:
                    rows.append(
                        BswSchedulableEntityRow(
                            module_name=module_name,
                            entity_name=entity_sn,
                            symbol=sym,
                            event_name="-",
                            event_kind="-",
                            period_sec=None,
                            task_name=None,
                            position=None,
                        )
                    )
        for ent_name, ev_rows in sorted(ev_by_entity.items()):
            if ent_name in seen_entities:
                continue
            for m in ev_rows:
                rows.append(
                    BswSchedulableEntityRow(
                        module_name=module_name,
                        entity_name=ent_name,
                        symbol=ent_name,
                        event_name=m.event_name,
                        event_kind=m.event_kind,
                        period_sec=m.period_sec,
                        task_name=m.task_name,
                        position=m.position,
                    )
                )
        return rows

    def list_os_resources(self) -> List[str]:
        return self._list_os_names("OsResource")

    def list_os_spinlocks(self) -> List[str]:
        return self._list_os_names("OsSpinlock")

    def _list_os_names(self, def_leaf: str) -> List[str]:
        os_mgr = self._managers().get("Os")
        os_cfg = getattr(os_mgr, "configuration", None) if os_mgr is not None else None
        if os_cfg is None:
            return []
        names: List[str] = []
        seen: Set[str] = set()

        def _walk(c: EcucContainerValue) -> None:
            if _ar_leaf(getattr(c, "definition_ref", None)) == def_leaf:
                if c.short_name and c.short_name not in seen:
                    seen.add(c.short_name)
                    names.append(c.short_name)
            for sub in getattr(c, "sub_containers", []) or []:
                _walk(sub)

        for top in getattr(os_cfg, "containers", []) or []:
            _walk(top)
        return sorted(names)

    def _create_exclusive_area_sub(
        self,
        inst: EcucContainerValue,
        ea_name: str,
        *,
        ea_ref: Optional[str] = None,
        mechanism: str = "ALL_INTERRUPT_BLOCKING",
        os_resource: Optional[str] = None,
        os_spinlock: Optional[str] = None,
        generate_function: bool = False,
    ) -> EcucContainerValue:
        self._check_editable(inst, None)
        sub = EcucContainerValue(
            short_name=ea_name,
            definition_ref=f"{inst.definition_ref.rstrip('/')}/RteBswExclusiveAreaImpl",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        inst.add_sub_container(sub)
        try:
            if ea_ref:
                self._set_ref(
                    sub,
                    "RteBswExclusiveAreaRef",
                    ea_ref,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="EXCLUSIVE-AREA",
                )
            self._apply_ea_fields(
                sub,
                mechanism=mechanism,
                os_resource=os_resource,
                os_spinlock=os_spinlock,
                generate_function=generate_function,
            )
        except PreLockedError:
            inst.remove_sub_container(sub)
            rte_cfg = self._rte_cfg()
            if rte_cfg is not None:
                rte_cfg._unregister_instance(sub)
            raise
        return sub

    def _apply_ea_fields(
        self,
        sub: EcucContainerValue,
        *,
        mechanism: str,
        os_resource: Optional[str],
        os_spinlock: Optional[str],
        generate_function: bool,
    ) -> None:
        mech = mechanism.strip()
        if mech not in EA_MECHANISMS:
            raise ValueError(f"不支持的临界区保护机制: {mech}")
        effective_gen_fn = True if mech == "CUSTOM" else bool(generate_function)
        self._set_param(sub, "RteExclusiveAreaImplMechanism", mech, "ECUC-ENUMERATION-PARAM-DEF")
        self._set_param(
            sub,
            "RteExclusiveAreaGenerateFunction",
            effective_gen_fn,
            "ECUC-BOOLEAN-PARAM-DEF",
        )
        if mech == "OS_RESOURCE":
            self._remove_ref(sub, "RteBswExclusiveAreaOsSpinlockRef")
            if os_resource:
                self._set_ref(
                    sub,
                    "RteBswExclusiveAreaOsResourceRef",
                    self._module_ref_prefix("Os", os_resource),
                    dest_type="ECUC-REFERENCE-DEF",
                    value_ref_dest="ECUC-CONTAINER-VALUE",
                )
            else:
                self._remove_ref(sub, "RteBswExclusiveAreaOsResourceRef")
        elif mech == "OS_SPINLOCK":
            self._remove_ref(sub, "RteBswExclusiveAreaOsResourceRef")
            if os_spinlock:
                self._set_ref(
                    sub,
                    "RteBswExclusiveAreaOsSpinlockRef",
                    self._module_ref_prefix("Os", os_spinlock),
                    dest_type="ECUC-REFERENCE-DEF",
                    value_ref_dest="ECUC-CONTAINER-VALUE",
                )
            else:
                self._remove_ref(sub, "RteBswExclusiveAreaOsSpinlockRef")
        else:
            self._remove_ref(sub, "RteBswExclusiveAreaOsResourceRef")
            self._remove_ref(sub, "RteBswExclusiveAreaOsSpinlockRef")

    def list_exclusive_area_rows(self) -> List[ExclusiveAreaRow]:
        """Collect all configured and IB-declared ExclusiveAreas for active BSW instances."""
        if not self.has_rte_module():
            return []
        managers = self._managers()
        ib_index = self._ib_index()
        rows: List[ExclusiveAreaRow] = []

        for container in self._bsw_instance_containers():
            target_mod = self._target_mod_of_instance(container)
            if not target_mod or target_mod == "Rte":
                continue
            if target_mod not in managers or getattr(managers[target_mod], "configuration", None) is None:
                continue

            api_name, _, ib_data, _ = self._resolve_module_impl_and_ib(
                target_mod, container=container, ib_index=ib_index
            )
            ib_ea_paths: Dict[str, str] = (
                {ea_sn: ea_path for ea_path, ea_sn in ib_data.exclusive_area_paths.items()}
                if ib_data is not None
                else {}
            )

            configured_subs: Dict[str, EcucContainerValue] = {}
            for sub in getattr(container, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswExclusiveAreaImpl":
                    continue
                ea_ref_v = sub.reference_values.get("RteBswExclusiveAreaRef")
                ea_name = _ar_leaf(ea_ref_v.value_ref if ea_ref_v else None) or sub.short_name
                configured_subs[ea_name] = sub

            ib_names = list(ib_data.exclusive_areas) if ib_data is not None else []
            for ea_name in sorted(set(configured_subs) | set(ib_names)):
                sub = configured_subs.get(ea_name)
                if sub is not None:
                    ea_ref_v = sub.reference_values.get("RteBswExclusiveAreaRef")
                    ea_ref = (ea_ref_v.value_ref if ea_ref_v and ea_ref_v.value_ref else None) or ib_ea_paths.get(ea_name)
                    mech_p = sub.parameter_values.get("RteExclusiveAreaImplMechanism")
                    mech = (
                        str(mech_p.value).strip()
                        if mech_p and mech_p.value is not None
                        else "ALL_INTERRUPT_BLOCKING"
                    )
                    gen_fn_p = sub.parameter_values.get("RteExclusiveAreaGenerateFunction")
                    gen_fn = _as_bool(gen_fn_p.value if gen_fn_p else None, False)
                    res_v = sub.reference_values.get("RteBswExclusiveAreaOsResourceRef")
                    spin_v = sub.reference_values.get("RteBswExclusiveAreaOsSpinlockRef")
                    os_res = _ar_leaf(res_v.value_ref if res_v else None)
                    os_spin = _ar_leaf(spin_v.value_ref if spin_v else None)
                    err: Optional[str] = None
                    if mech not in EA_MECHANISMS:
                        err = f"未知机制 '{mech}'"
                    elif mech == "OS_RESOURCE" and not os_res:
                        err = "机制为 OS_RESOURCE 但缺少 RteBswExclusiveAreaOsResourceRef"
                    elif mech == "OS_SPINLOCK" and not os_spin:
                        err = "机制为 OS_SPINLOCK 但缺少 RteBswExclusiveAreaOsSpinlockRef"
                    rows.append(
                        ExclusiveAreaRow(
                            module_name=target_mod,
                            api_name=api_name,
                            instance_name=container.short_name,
                            ea_name=ea_name,
                            ea_ref=ea_ref,
                            configured=True,
                            mechanism=mech,
                            os_resource=os_res,
                            os_spinlock=os_spin,
                            generate_function=gen_fn,
                            validation_error=err,
                        )
                    )
                else:
                    rows.append(
                        ExclusiveAreaRow(
                            module_name=target_mod,
                            api_name=api_name,
                            instance_name=container.short_name,
                            ea_name=ea_name,
                            ea_ref=ib_ea_paths.get(ea_name),
                            configured=False,
                            mechanism="ALL_INTERRUPT_BLOCKING",
                            os_resource=None,
                            os_spinlock=None,
                            generate_function=False,
                            validation_error=None,
                        )
                    )

        rows.sort(key=lambda r: (r.api_name, r.ea_name))
        return rows

    def update_exclusive_area(
        self,
        instance_name: str,
        ea_name: str,
        *,
        mechanism: str,
        os_resource: Optional[str] = None,
        os_spinlock: Optional[str] = None,
        generate_function: bool = False,
        ea_ref: Optional[str] = None,
    ) -> EcucContainerValue:
        """Create or update an ``RteBswExclusiveAreaImpl`` sub-container."""
        inst = self._find_bsw_instance(instance_name)
        if inst is None:
            raise ValueError(f"未找到 BSW 实例 '{instance_name}'")

        target_sub: Optional[EcucContainerValue] = None
        for sub in getattr(inst, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswExclusiveAreaImpl":
                continue
            ref_v = sub.reference_values.get("RteBswExclusiveAreaRef")
            cand_name = _ar_leaf(ref_v.value_ref if ref_v else None) or sub.short_name
            if cand_name == ea_name or sub.short_name == ea_name:
                target_sub = sub
                break

        resolved_ea_ref = ea_ref
        if not resolved_ea_ref:
            target_mod = self._target_mod_of_instance(inst)
            _, _, ib_data, _ = self._resolve_module_impl_and_ib(target_mod, container=inst)
            if ib_data is not None:
                for p, sn in ib_data.exclusive_area_paths.items():
                    if sn == ea_name:
                        resolved_ea_ref = p
                        break

        if target_sub is None:
            return self._create_exclusive_area_sub(
                inst,
                ea_name,
                ea_ref=resolved_ea_ref,
                mechanism=mechanism,
                os_resource=os_resource,
                os_spinlock=os_spinlock,
                generate_function=generate_function,
            )

        if resolved_ea_ref and "RteBswExclusiveAreaRef" not in target_sub.reference_values:
            self._set_ref(
                target_sub,
                "RteBswExclusiveAreaRef",
                resolved_ea_ref,
                dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                value_ref_dest="EXCLUSIVE-AREA",
            )
        self._apply_ea_fields(
            target_sub,
            mechanism=mechanism,
            os_resource=os_resource,
            os_spinlock=os_spinlock,
            generate_function=generate_function,
        )
        return target_sub

    def _sync_missing_exclusive_areas_detailed(self) -> Tuple[int, List[str]]:
        created = 0
        locked: List[str] = []
        for row in self.list_exclusive_area_rows():
            if row.configured:
                continue
            try:
                self.update_exclusive_area(
                    row.instance_name,
                    row.ea_name,
                    mechanism="ALL_INTERRUPT_BLOCKING",
                    generate_function=False,
                    ea_ref=row.ea_ref,
                )
                created += 1
            except PreLockedError as exc:
                locked.append(str(exc))
        return created, locked

    def sync_missing_exclusive_areas(self) -> int:
        """Create default ``RteBswExclusiveAreaImpl`` entries for IB-only ExclusiveAreas."""
        created, _ = self._sync_missing_exclusive_areas_detailed()
        return created

    def batch_set_mechanism(
        self,
        targets: List[Tuple[str, str]],
        mechanism: str,
        *,
        os_resource: Optional[str] = None,
        os_spinlock: Optional[str] = None,
        generate_function: Optional[bool] = None,
    ) -> int:
        """Apply a protection mechanism to multiple ``(instance_name, ea_name)`` targets."""
        existing_map = {
            (r.instance_name, r.ea_name): r for r in self.list_exclusive_area_rows()
        }
        updated = 0
        for instance_name, ea_name in targets:
            prev = existing_map.get((instance_name, ea_name))
            gen_fn = prev.generate_function if (generate_function is None and prev is not None) else bool(generate_function)
            try:
                self.update_exclusive_area(
                    instance_name,
                    ea_name,
                    mechanism=mechanism,
                    os_resource=os_resource if mechanism == "OS_RESOURCE" else None,
                    os_spinlock=os_spinlock if mechanism == "OS_SPINLOCK" else None,
                    generate_function=gen_fn,
                    ea_ref=prev.ea_ref if prev is not None else None,
                )
                updated += 1
            except PreLockedError:
                continue
        return updated

    # ------------------------------------------------------------------
    # Tab 3: OS Task Event Mapping & Execution Order
    # ------------------------------------------------------------------

    def list_os_tasks(self) -> List[OsTaskInfo]:
        """List OS tasks from ``Os`` module plus any referenced-only tasks."""
        tasks: Dict[str, OsTaskInfo] = {}
        os_mgr = self._managers().get("Os")
        os_cfg = getattr(os_mgr, "configuration", None) if os_mgr is not None else None
        if os_cfg is not None:
            def _walk(c: EcucContainerValue) -> None:
                if _ar_leaf(getattr(c, "definition_ref", None)) == "OsTask":
                    prio_p = c.parameter_values.get("OsTaskPriority")
                    type_p = c.parameter_values.get("OsTaskType")
                    stack_p = c.parameter_values.get("OsTaskStackSize")
                    prio = _parse_int(prio_p.value, -1) if prio_p and prio_p.value is not None else None
                    stack = _parse_int(stack_p.value, -1) if stack_p and stack_p.value is not None else None
                    task_type = str(type_p.value).strip() if type_p and type_p.value is not None else None
                    has_autostart = any(
                        _ar_leaf(getattr(sub, "definition_ref", None)) == "OsTaskAutostart"
                        for sub in getattr(c, "sub_containers", []) or []
                    )
                    name_low = c.short_name.lower()
                    is_init = (("init" in name_low) and ("idle" not in name_low)) or (
                        has_autostart and (task_type or "").upper() != "EXTENDED"
                    )
                    tasks[c.short_name] = OsTaskInfo(
                        name=c.short_name,
                        priority=None if prio == -1 else prio,
                        task_type=task_type,
                        stack_size=None if stack == -1 else stack,
                        missing_in_os=False,
                        is_init=is_init,
                    )
                for sub in getattr(c, "sub_containers", []) or []:
                    _walk(sub)

            for top in getattr(os_cfg, "containers", []) or []:
                _walk(top)

        mapped_by_task, _ = self.list_task_mappings(include_swc=True)
        for task_name in mapped_by_task:
            if task_name and task_name not in tasks:
                tasks[task_name] = OsTaskInfo(name=task_name, missing_in_os=True)

        return [tasks[k] for k in sorted(tasks)]

    def list_task_mappings(
        self,
        *,
        include_swc: bool = True,
        include_unmapped_swc: bool = False,
    ) -> Tuple[Dict[str, List[TaskEventMappingRow]], List[TaskEventMappingRow]]:
        """Return ``(mapped_by_task, unmapped_events)`` across ``Rte``, IB, and SWC models."""
        if not self.has_rte_module():
            return {}, []

        managers = self._managers()
        ib_index = self._ib_index()
        mapped_by_task: Dict[str, List[TaskEventMappingRow]] = {}
        unmapped_events: List[TaskEventMappingRow] = []

        for container in self._bsw_instance_containers():
            target_mod = self._target_mod_of_instance(container)
            if not target_mod or target_mod == "Rte":
                continue
            is_loaded = target_mod in managers and getattr(managers[target_mod], "configuration", None) is not None
            api_name, _, ib_data, _ = self._resolve_module_impl_and_ib(
                target_mod, container=container, ib_index=ib_index
            )
            ib_events_by_name: Dict[str, BswIbEventData] = (
                {ev.short_name: ev for ev in ib_data.events} if ib_data is not None else {}
            )

            seen_event_refs: Set[str] = set()
            seen_mapping_names: Set[str] = set()

            for sub in getattr(container, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswEventToTaskMapping":
                    continue
                ev_ref_v = sub.reference_values.get("RteBswEventRef")
                ev_ref = ev_ref_v.value_ref.strip().rstrip("/") if ev_ref_v and ev_ref_v.value_ref else None
                ev_name = _ar_leaf(ev_ref) or sub.short_name
                if ev_ref:
                    seen_event_refs.add(ev_ref)
                seen_mapping_names.add(sub.short_name)
                seen_mapping_names.add(ev_name)

                ib_ev = (
                    ib_index.events_by_path.get(ev_ref) if ev_ref else None
                ) or ib_events_by_name.get(ev_name)

                task_ref_v = sub.reference_values.get("RteBswMappedToTaskRef")
                task_name = _ar_leaf(task_ref_v.value_ref) if task_ref_v and task_ref_v.value_ref else None
                pos_p = sub.parameter_values.get("RteBswPositionInTask")
                pos: Optional[int] = None
                if pos_p and pos_p.value is not None:
                    try:
                        pos = int(pos_p.value)
                    except (ValueError, TypeError):
                        pos = None
                imm_p = sub.parameter_values.get("RteBswImmediateRestart")
                imm = _as_bool(imm_p.value if imm_p else None, False)
                used_ev_v = sub.reference_values.get("RteBswUsedOsEventRef")
                used_al_v = sub.reference_values.get("RteBswUsedOsAlarmRef")
                used_ep_v = sub.reference_values.get("RteBswUsedOsSchTblExpiryPointRef")

                row = TaskEventMappingRow(
                    instance_name=container.short_name,
                    module_name=target_mod,
                    api_name=api_name,
                    mapping_name=sub.short_name,
                    event_name=ev_name,
                    event_ref=ev_ref,
                    event_kind=ib_ev.event_kind if ib_ev else (ev_ref_v.value_ref_dest or "BSW-TIMING-EVENT" if ev_ref_v else "BSW-TIMING-EVENT"),
                    entity_name=ib_ev.entity_name if ib_ev else None,
                    period_sec=ib_ev.period_sec if ib_ev else None,
                    task_name=task_name,
                    position=pos,
                    immediate_restart=imm,
                    is_swc=False,
                    has_ecuc_container=True,
                    used_os_event=_ar_leaf(used_ev_v.value_ref) if used_ev_v and used_ev_v.value_ref else None,
                    used_os_alarm=_ar_leaf(used_al_v.value_ref) if used_al_v and used_al_v.value_ref else None,
                    used_os_schtbl_ep=_ar_leaf(used_ep_v.value_ref) if used_ep_v and used_ep_v.value_ref else None,
                )
                if task_name:
                    mapped_by_task.setdefault(task_name, []).append(row)
                else:
                    unmapped_events.append(row)

            if is_loaded and ib_data is not None:
                for ib_ev in ib_data.events:
                    if ib_ev.ar_path in seen_event_refs or ib_ev.short_name in seen_mapping_names:
                        continue
                    unmapped_events.append(
                        TaskEventMappingRow(
                            instance_name=container.short_name,
                            module_name=target_mod,
                            api_name=api_name,
                            mapping_name=ib_ev.short_name,
                            event_name=ib_ev.short_name,
                            event_ref=ib_ev.ar_path,
                            event_kind=ib_ev.event_kind,
                            entity_name=ib_ev.entity_name,
                            period_sec=ib_ev.period_sec,
                            task_name=None,
                            position=None,
                            immediate_restart=False,
                            is_swc=False,
                            has_ecuc_container=False,
                        )
                    )

        if include_swc:
            swc_index = self._swc_index()
            for swc_inst in self._swc_instance_containers():
                inst_ref_v = swc_inst.reference_values.get("RteSoftwareComponentInstanceRef")
                inst_ref = inst_ref_v.value_ref.strip().rstrip("/") if inst_ref_v and inst_ref_v.value_ref else ""
                proto_name = _ar_leaf(inst_ref) or swc_inst.short_name
                swc_type = swc_index.resolve_swc_type_for_instance(inst_ref, proto_name)
                seen_swc_ev_refs: Set[str] = set()
                seen_swc_map_names: Set[str] = set()
                for sub in getattr(swc_inst, "sub_containers", []) or []:
                    if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteEventToTaskMapping":
                        continue
                    ev_ref_v = sub.reference_values.get("RteEventRef")
                    ev_ref = ev_ref_v.value_ref.strip().rstrip("/") if ev_ref_v and ev_ref_v.value_ref else None
                    ev_name = _ar_leaf(ev_ref) or sub.short_name
                    if ev_ref:
                        seen_swc_ev_refs.add(ev_ref)
                    seen_swc_map_names.add(sub.short_name)
                    seen_swc_map_names.add(ev_name)
                    swc_ev = swc_index.event_by_path.get(ev_ref) if ev_ref else None

                    task_ref_v = sub.reference_values.get("RteMappedToTaskRef")
                    task_name = _ar_leaf(task_ref_v.value_ref) if task_ref_v and task_ref_v.value_ref else None
                    pos_p = sub.parameter_values.get("RtePositionInTask")
                    pos = None
                    if pos_p and pos_p.value is not None:
                        try:
                            pos = int(pos_p.value)
                        except (ValueError, TypeError):
                            pos = None
                    imm_p = sub.parameter_values.get("RteImmediateRestart")
                    imm = _as_bool(imm_p.value if imm_p else None, False)
                    row = TaskEventMappingRow(
                        instance_name=swc_inst.short_name,
                        module_name=proto_name,
                        api_name=swc_type.short_name if swc_type else proto_name,
                        mapping_name=sub.short_name,
                        event_name=ev_name,
                        event_ref=ev_ref,
                        event_kind=(
                            swc_ev.event_kind
                            if swc_ev is not None
                            else (ev_ref_v.value_ref_dest if ev_ref_v and ev_ref_v.value_ref_dest else "SWC-EVENT")
                        ),
                        entity_name=swc_ev.runnable_symbol if swc_ev is not None else None,
                        period_sec=swc_ev.period_sec if swc_ev is not None else None,
                        task_name=task_name,
                        position=pos,
                        immediate_restart=imm,
                        is_swc=True,
                        has_ecuc_container=True,
                    )
                    if task_name:
                        mapped_by_task.setdefault(task_name, []).append(row)
                    elif include_unmapped_swc:
                        unmapped_events.append(row)

                if include_unmapped_swc and swc_type is not None:
                    for swc_ev in swc_type.events:
                        if swc_ev.event_kind == "OPERATION-INVOKED-EVENT":
                            continue
                        if swc_ev.ar_path in seen_swc_ev_refs or swc_ev.short_name in seen_swc_map_names:
                            continue
                        unmapped_events.append(
                            TaskEventMappingRow(
                                instance_name=swc_inst.short_name,
                                module_name=proto_name,
                                api_name=swc_type.short_name,
                                mapping_name=swc_ev.short_name,
                                event_name=swc_ev.short_name,
                                event_ref=swc_ev.ar_path,
                                event_kind=swc_ev.event_kind,
                                entity_name=swc_ev.runnable_symbol,
                                period_sec=swc_ev.period_sec,
                                task_name=None,
                                position=None,
                                immediate_restart=False,
                                is_swc=True,
                                has_ecuc_container=False,
                            )
                        )

        for task_name, task_rows in mapped_by_task.items():
            task_rows.sort(
                key=lambda r: (
                    r.position is None,
                    r.position if r.position is not None else 0,
                    r.is_swc,
                    r.module_name,
                    r.event_name,
                )
            )
        unmapped_events.sort(key=lambda r: (r.module_name, r.event_name))
        return mapped_by_task, unmapped_events

    def _find_mapping_sub(
        self,
        inst: EcucContainerValue,
        mapping_or_event_name: str,
    ) -> Optional[EcucContainerValue]:
        for sub in getattr(inst, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteBswEventToTaskMapping":
                continue
            ev_ref_v = sub.reference_values.get("RteBswEventRef")
            ev_leaf = _ar_leaf(ev_ref_v.value_ref if ev_ref_v else None)
            if sub.short_name == mapping_or_event_name or ev_leaf == mapping_or_event_name:
                return sub
        return None

    def map_event_to_task(
        self,
        instance_name: str,
        event_name: str,
        task_name: str,
        *,
        event_ref: Optional[str] = None,
        event_kind: Optional[str] = None,
        position: Optional[int] = None,
    ) -> EcucContainerValue:
        """Assign a BSW event to ``task_name`` at ``position`` (appending after max if None)."""
        inst = self._find_bsw_instance(instance_name)
        if inst is None:
            raise ValueError(f"未找到 BSW 实例 '{instance_name}'")
        if not task_name:
            raise ValueError("必须指定目标 OsTask")

        if position is None:
            mapped_by_task, _ = self.list_task_mappings(include_swc=True)
            existing_pos = [
                r.position
                for r in mapped_by_task.get(task_name, [])
                if r.position is not None
            ]
            position = (max(existing_pos) + 1) if existing_pos else 0

        sub = self._find_mapping_sub(inst, event_name)
        created_new = sub is None
        if sub is None:
            self._check_editable(inst, None)
            sub = EcucContainerValue(
                short_name=event_name,
                definition_ref=f"{inst.definition_ref.rstrip('/')}/RteBswEventToTaskMapping",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            inst.add_sub_container(sub)

        try:
            if created_new:
                self._set_param(sub, "RteBswImmediateRestart", False, "ECUC-BOOLEAN-PARAM-DEF")
                if event_ref:
                    self._set_ref(
                        sub,
                        "RteBswEventRef",
                        event_ref,
                        dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                        value_ref_dest=event_kind or "BSW-TIMING-EVENT",
                    )
            elif event_ref and "RteBswEventRef" not in sub.reference_values:
                self._set_ref(
                    sub,
                    "RteBswEventRef",
                    event_ref,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest=event_kind or "BSW-TIMING-EVENT",
                )

            self._set_ref(
                sub,
                "RteBswMappedToTaskRef",
                self._module_ref_prefix("Os", task_name),
                dest_type="ECUC-REFERENCE-DEF",
                value_ref_dest="ECUC-CONTAINER-VALUE",
            )
            self._set_param(sub, "RteBswPositionInTask", int(position), "ECUC-INTEGER-PARAM-DEF")
        except PreLockedError:
            if created_new:
                inst.remove_sub_container(sub)
                rte_cfg = self._rte_cfg()
                if rte_cfg is not None:
                    rte_cfg._unregister_instance(sub)
            raise
        return sub

    def unmap_event(self, instance_name: str, mapping_name: str) -> bool:
        """Clear task mapping reference and position while retaining the mapping container."""
        inst = self._find_bsw_instance(instance_name)
        if inst is None:
            return False
        sub = self._find_mapping_sub(inst, mapping_name)
        if sub is None:
            return False
        if "RteBswMappedToTaskRef" in sub.reference_values:
            self._check_editable(sub, "RteBswMappedToTaskRef")
        if "RteBswPositionInTask" in sub.parameter_values:
            self._check_editable(sub, "RteBswPositionInTask")
        changed = self._remove_ref(sub, "RteBswMappedToTaskRef")
        if sub.remove_parameter_value("RteBswPositionInTask"):
            changed = True
            self._mark_rte_modified()
        return changed

    def set_event_position(self, instance_name: str, mapping_name: str, position: int) -> bool:
        """Update ``RteBswPositionInTask`` on a BSW event mapping."""
        inst = self._find_bsw_instance(instance_name)
        if inst is None:
            return False
        sub = self._find_mapping_sub(inst, mapping_name)
        if sub is None:
            return False
        self._set_param(sub, "RteBswPositionInTask", int(position), "ECUC-INTEGER-PARAM-DEF")
        return True

    def _find_swc_instance(self, instance_or_proto: str) -> Optional[EcucContainerValue]:
        for inst in self._swc_instance_containers():
            if inst.short_name == instance_or_proto:
                return inst
            ref_v = inst.reference_values.get("RteSoftwareComponentInstanceRef")
            if ref_v and _ar_leaf(ref_v.value_ref) == instance_or_proto:
                return inst
        return None

    @staticmethod
    def _find_swc_mapping_sub(inst: EcucContainerValue, mapping_or_event: str) -> Optional[EcucContainerValue]:
        for sub in getattr(inst, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteEventToTaskMapping":
                continue
            ev_ref_v = sub.reference_values.get("RteEventRef")
            ev_leaf = _ar_leaf(ev_ref_v.value_ref if ev_ref_v else None)
            if sub.short_name == mapping_or_event or ev_leaf == mapping_or_event:
                return sub
        return None

    def map_swc_event_to_task(
        self,
        instance_name: str,
        event_name: str,
        task_name: str,
        *,
        event_ref: Optional[str] = None,
        event_kind: Optional[str] = None,
        position: Optional[int] = None,
    ) -> EcucContainerValue:
        """Assign an SWC runnable event to ``task_name`` inside ``RteSwComponentInstance``."""
        inst = self._find_swc_instance(instance_name)
        if inst is None:
            raise ValueError(f"未找到 SWC 实例 '{instance_name}'")
        if not task_name:
            raise ValueError("必须指定目标 OsTask")

        if position is None:
            mapped_by_task, _ = self.list_task_mappings(include_swc=True)
            existing_pos = [
                r.position
                for r in mapped_by_task.get(task_name, [])
                if r.position is not None
            ]
            position = (max(existing_pos) + 1) if existing_pos else 0

        sub = self._find_swc_mapping_sub(inst, event_name)
        created_new = sub is None
        if sub is None:
            self._check_editable(inst, None)
            sub = EcucContainerValue(
                short_name=event_name,
                definition_ref=f"{inst.definition_ref.rstrip('/')}/RteEventToTaskMapping",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            inst.add_sub_container(sub)

        try:
            if created_new:
                self._set_param(sub, "RteImmediateRestart", False, "ECUC-BOOLEAN-PARAM-DEF")
                if event_ref:
                    self._set_ref(
                        sub,
                        "RteEventRef",
                        event_ref,
                        dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                        value_ref_dest=event_kind or "TIMING-EVENT",
                    )
            elif event_ref and "RteEventRef" not in sub.reference_values:
                self._set_ref(
                    sub,
                    "RteEventRef",
                    event_ref,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest=event_kind or "TIMING-EVENT",
                )
            self._set_ref(
                sub,
                "RteMappedToTaskRef",
                self._module_ref_prefix("Os", task_name),
                dest_type="ECUC-REFERENCE-DEF",
                value_ref_dest="ECUC-CONTAINER-VALUE",
            )
            self._set_param(sub, "RtePositionInTask", int(position), "ECUC-INTEGER-PARAM-DEF")
        except PreLockedError:
            if created_new:
                inst.remove_sub_container(sub)
                rte_cfg = self._rte_cfg()
                if rte_cfg is not None:
                    rte_cfg._unregister_instance(sub)
            raise
        return sub

    def unmap_swc_event(self, instance_name: str, mapping_name: str) -> bool:
        """Clear SWC task mapping reference and position on ``RteEventToTaskMapping``."""
        inst = self._find_swc_instance(instance_name)
        if inst is None:
            return False
        sub = self._find_swc_mapping_sub(inst, mapping_name)
        if sub is None:
            return False
        if "RteMappedToTaskRef" in sub.reference_values:
            self._check_editable(sub, "RteMappedToTaskRef")
        if "RtePositionInTask" in sub.parameter_values:
            self._check_editable(sub, "RtePositionInTask")
        changed = self._remove_ref(sub, "RteMappedToTaskRef")
        if sub.remove_parameter_value("RtePositionInTask"):
            changed = True
            self._mark_rte_modified()
        return changed

    def move_swc_event_in_task(
        self,
        task_name: str,
        instance_name: str,
        mapping_name: str,
        delta: int,
    ) -> bool:
        """Move an SWC event earlier (``delta < 0``) or later (``delta > 0``) among SWC siblings in ``task_name``."""
        if delta == 0:
            return False
        mapped_by_task, _ = self.list_task_mappings(include_swc=True)
        swc_rows = [r for r in mapped_by_task.get(task_name, []) if r.is_swc]
        idx = next(
            (i for i, r in enumerate(swc_rows) if r.instance_name == instance_name and r.mapping_name == mapping_name),
            -1,
        )
        if idx < 0:
            return False
        target_idx = idx + (-1 if delta < 0 else 1)
        if target_idx < 0 or target_idx >= len(swc_rows):
            return False

        row_a = swc_rows[idx]
        row_b = swc_rows[target_idx]
        inst_a = self._find_swc_instance(row_a.instance_name)
        inst_b = self._find_swc_instance(row_b.instance_name)
        if inst_a is None or inst_b is None:
            return False
        sub_a = self._find_swc_mapping_sub(inst_a, row_a.mapping_name)
        sub_b = self._find_swc_mapping_sub(inst_b, row_b.mapping_name)
        if sub_a is None or sub_b is None:
            return False

        positions: List[int] = [r.position if r.position is not None else i for i, r in enumerate(swc_rows)]
        for i in range(1, len(positions)):
            if positions[i] <= positions[i - 1]:
                positions[i] = positions[i - 1] + 1
        positions[idx], positions[target_idx] = positions[target_idx], positions[idx]
        self._set_param(sub_a, "RtePositionInTask", int(positions[idx]), "ECUC-INTEGER-PARAM-DEF")
        self._set_param(sub_b, "RtePositionInTask", int(positions[target_idx]), "ECUC-INTEGER-PARAM-DEF")
        return True

    # ------------------------------------------------------------------
    # Tab 4 & Tab 5: SWC Data Mapping (ComSignal) & Service Port Connections
    # ------------------------------------------------------------------

    def _resolve_swc_entries(self) -> List[Tuple[str, Optional[EcucContainerValue], Optional[SwcTypeData], List[str]]]:
        """Collect active SWC prototypes + their Ecuc container, SwcTypeData, and mapped tasks."""
        swc_index = self._swc_index()
        entries: List[Tuple[str, Optional[EcucContainerValue], Optional[SwcTypeData], List[str]]] = []
        seen_protos: Set[str] = set()
        for inst in self._swc_instance_containers():
            ref_v = inst.reference_values.get("RteSoftwareComponentInstanceRef")
            ref_p = ref_v.value_ref.strip().rstrip("/") if ref_v and ref_v.value_ref else ""
            proto_name = _ar_leaf(ref_p) or inst.short_name
            swc_type = swc_index.resolve_swc_type_for_instance(ref_p, proto_name)
            mapped_tasks: List[str] = []
            for sub in getattr(inst, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "RteEventToTaskMapping":
                    tv = sub.reference_values.get("RteMappedToTaskRef")
                    if tv and tv.value_ref:
                        tname = _ar_leaf(tv.value_ref)
                        if tname:
                            mapped_tasks.append(tname)
            entries.append((proto_name, inst, swc_type, mapped_tasks))
            seen_protos.add(proto_name)

        if not entries and swc_index.prototypes_by_name:
            for pname in sorted(swc_index.prototypes_by_name):
                if pname in seen_protos:
                    continue
                stype = swc_index.resolve_swc_type_for_instance(swc_index.prototypes_by_name[pname].ar_path, pname)
                entries.append((pname, None, stype, []))
        return entries

    def list_available_com_signals(self, direction: Optional[str] = None) -> List[Tuple[str, str, str]]:
        """Return sorted ``[(com_or_ldcom_name, direction, system_signal_leaf)]`` tuples."""
        swc_index = self._swc_index()
        by_name, _, _ = RteModelExtractor.collect_com_signal_catalog(self._managers().get("Com"), swc_index)
        ld_by_name, _, _ = RteModelExtractor.collect_ldcom_pdu_catalog(
            self._managers().get("LdCom"), swc_index, ecuc_mgr=self._managers().get("EcuC")
        )
        merged = dict(by_name)
        for k, v in ld_by_name.items():
            merged.setdefault(k, v)
        items: List[Tuple[str, str, str]] = []
        for sig_name in sorted(merged):
            info = merged[sig_name]
            sdir = info["direction"]
            if direction and sdir and sdir != direction:
                continue
            sys_leaf = _ar_leaf(info["resolved_sys"]) or _ar_leaf(info["raw_sys_ref"])
            items.append((sig_name, sdir, sys_leaf))
        return items

    def list_data_mapping_rows(self) -> List[DataMappingRow]:
        """List all SWC Sender-Receiver ports joined against ComSignals/ComSignalGroups/LdComIPdus & inter-SWC connectors."""
        swc_index = self._swc_index()
        entries = self._resolve_swc_entries()
        inst_to_type = {p: st.short_name for p, _c, st, _t in entries if st is not None}
        type_counts: Dict[str, int] = {}
        for tname in inst_to_type.values():
            type_counts[tname] = type_counts.get(tname, 0) + 1
        multi_types = {t for t, cnt in type_counts.items() if cnt > 1}
        eff_maps = RteModelExtractor.resolve_effective_data_mappings(self.project, swc_index, inst_to_type)
        eff_conns = RteModelExtractor.resolve_effective_connectors(self.project, swc_index)
        inter_ports: Set[Tuple[str, str]] = set()
        for ac in eff_conns:
            if ac.provider_comp_name and ac.provider_port_name:
                inter_ports.add((ac.provider_comp_name, ac.provider_port_name))
            if ac.requester_comp_name and ac.requester_port_name:
                inter_ports.add((ac.requester_comp_name, ac.requester_port_name))

        com_by_name, com_by_sys_path, com_by_sys_leaf = RteModelExtractor.collect_com_signal_catalog(
            self._managers().get("Com"), swc_index
        )
        ld_by_name, ld_by_sys_path, ld_by_sys_leaf = RteModelExtractor.collect_ldcom_pdu_catalog(
            self._managers().get("LdCom"), swc_index, ecuc_mgr=self._managers().get("EcuC")
        )

        xfrm_by_ep: Dict[Tuple[str, str, str], str] = {}
        try:
            ext_model, _ = RteModelExtractor.extract(
                self.project, ib_index=self._ib_index(), swc_index=swc_index
            )
            if ext_model is not None:
                for swc_m in ext_model.swc_components:
                    for ep in list(swc_m.reads) + list(swc_m.writes):
                        chain = getattr(ep, "transformer_chain", []) or []
                        if chain:
                            xfrm_by_ep[(ep.component_name, ep.port_name, ep.data_element_name)] = " -> ".join(
                                st.module_prefix or st.short_name for st in chain
                            )
        except Exception:
            pass

        rows: List[DataMappingRow] = []
        for proto_name, _ecuc, swc_type, _tasks in entries:
            if swc_type is None:
                continue
            for port in sorted(swc_type.ports.values(), key=lambda p: p.short_name):
                iface = swc_index.interfaces_by_path.get(port.interface_ref.strip().rstrip("/")) if port.interface_ref else None
                if iface is None or iface.kind != "SR":
                    continue
                direction = "TX" if port.direction == "P" else "RX"
                for de_name, de in sorted(iface.data_elements.items()):
                    c_type = swc_index.resolve_c_type_name(de.type_ref, "uint8")
                    if swc_type.short_name in multi_types:
                        rec = eff_maps.get((proto_name, port.short_name))
                    else:
                        rec = eff_maps.get((proto_name, port.short_name)) or eff_maps.get((swc_type.short_name, port.short_name))
                    if rec is None:
                        status = "inter_swc" if (proto_name, port.short_name) in inter_ports else "unmapped"
                        rows.append(
                            DataMappingRow(
                                component_name=proto_name,
                                swc_type_name=swc_type.short_name,
                                port_name=port.short_name,
                                data_element_name=de_name,
                                direction=direction,
                                c_type=c_type,
                                status=status,
                                source="none",
                            )
                        )
                        continue

                    sys_ref = rec.get("system_signal_ref", "")
                    sys_name = rec.get("system_signal_name", "")
                    src = rec.get("source", "arxml")
                    explicit_ldcom = rec.get("ldcom_pdu", "")
                    explicit_com = rec.get("com_signal", "")
                    com_entry: Optional[Dict[str, Any]] = None
                    status = "mapped"
                    com_sig_name = explicit_ldcom or explicit_com
                    com_dir = ""
                    target_kind = "LDCOM_IPDU" if explicit_ldcom else "COM_SIGNAL"

                    if explicit_ldcom:
                        com_entry = ld_by_name.get(explicit_ldcom)
                        if com_entry is None:
                            status = "broken_com"
                        else:
                            com_dir = com_entry["direction"]
                            if com_dir and com_dir != direction:
                                status = "direction_mismatch"
                            sys_name = sys_name or _ar_leaf(com_entry["resolved_sys"])
                            sys_ref = sys_ref or com_entry["resolved_sys"]
                            target_kind = com_entry.get("kind", "LDCOM_IPDU")
                    elif explicit_com:
                        com_entry = com_by_name.get(explicit_com) or ld_by_name.get(explicit_com)
                        if com_entry is None:
                            status = "broken_com"
                        else:
                            com_dir = com_entry["direction"]
                            if com_dir and com_dir != direction:
                                status = "direction_mismatch"
                            sys_name = sys_name or _ar_leaf(com_entry["resolved_sys"])
                            sys_ref = sys_ref or com_entry["resolved_sys"]
                            target_kind = com_entry.get("kind", "COM_SIGNAL")
                    else:
                        cands = (
                            com_by_sys_path.get(sys_ref)
                            or com_by_sys_leaf.get(sys_name)
                            or ld_by_sys_path.get(sys_ref)
                            or ld_by_sys_leaf.get(sys_name)
                            or []
                        )
                        dir_matches = [c for c in cands if (not c["direction"] or c["direction"] == direction)]
                        if dir_matches:
                            com_entry = dir_matches[0]
                            com_sig_name = com_entry["name"]
                            com_dir = com_entry["direction"]
                            target_kind = com_entry.get("kind", "COM_SIGNAL")
                        elif cands:
                            com_entry = cands[0]
                            com_sig_name = com_entry["name"]
                            com_dir = com_entry["direction"]
                            target_kind = com_entry.get("kind", "COM_SIGNAL")
                            status = "direction_mismatch"
                        else:
                            status = "broken_com"

                    rows.append(
                        DataMappingRow(
                            component_name=proto_name,
                            swc_type_name=swc_type.short_name,
                            port_name=port.short_name,
                            data_element_name=de_name,
                            direction=direction,
                            c_type=c_type,
                            system_signal_name=sys_name,
                            system_signal_ref=sys_ref,
                            com_signal_name=com_sig_name,
                            com_signal_direction=com_dir,
                            status=status,
                            source=src,
                            binding_target_kind=target_kind,
                            transformer_summary=xfrm_by_ep.get((proto_name, port.short_name, de_name), ""),
                        )
                    )
        rows.sort(key=lambda r: (r.component_name, r.direction, r.port_name, r.data_element_name))
        return rows

    def set_data_mapping(
        self,
        component_name: str,
        port_name: str,
        com_signal: str,
        *,
        data_element: str = "",
        direction: str = "",
        system_signal_ref: str = "",
        variant: str = "",
    ) -> None:
        """Persist a Data Mapping binding in ``project.rte_data_mappings``."""
        if not hasattr(self.project, "rte_data_mappings"):
            self.project.rte_data_mappings = []
        entries = self._resolve_swc_entries()
        inst_to_type = {p: st.short_name for p, _c, st, _t in entries if st is not None}
        type_counts: Dict[str, int] = {}
        for tname in inst_to_type.values():
            type_counts[tname] = type_counts.get(tname, 0) + 1
        aliases = {component_name}
        tname = inst_to_type.get(component_name)
        if tname and type_counts.get(tname, 0) <= 1:
            aliases.add(tname)

        norm_v = str(variant or "").strip()
        self.project.rte_data_mappings = [
            x
            for x in self.project.rte_data_mappings
            if not (
                x.get("component") in aliases
                and x.get("port") == port_name
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        rec: Dict[str, Any] = {
            "component": component_name,
            "port": port_name,
            "data_element": data_element,
            "direction": direction,
            "com_signal": com_signal,
            "system_signal_ref": system_signal_ref,
            "action": "map",
        }
        if norm_v:
            rec["variant"] = norm_v
        self.project.rte_data_mappings.append(rec)
        self._mark_rte_modified()

    def clear_data_mapping(
        self,
        component_name: str,
        port_name: str,
        variant: str = "",
    ) -> bool:
        """Unbind an SWC port's Data Mapping (overriding ARXML mapping if inherited)."""
        if not hasattr(self.project, "rte_data_mappings"):
            self.project.rte_data_mappings = []
        swc_index = self._swc_index()
        entries = self._resolve_swc_entries()
        inst_to_type = {p: st.short_name for p, _c, st, _t in entries if st is not None}
        type_counts: Dict[str, int] = {}
        for tname in inst_to_type.values():
            type_counts[tname] = type_counts.get(tname, 0) + 1
        aliases = {component_name}
        tname = inst_to_type.get(component_name)
        if tname and type_counts.get(tname, 0) <= 1:
            aliases.add(tname)

        norm_v = str(variant or "").strip()
        has_base_map = bool(norm_v) and any(
            x.get("component") in aliases
            and x.get("port") == port_name
            and not str(x.get("variant", "") or "").strip()
            and str(x.get("action", "map")).strip().lower() == "map"
            for x in self.project.rte_data_mappings
        )
        prev_len = len(self.project.rte_data_mappings)
        self.project.rte_data_mappings = [
            x
            for x in self.project.rte_data_mappings
            if not (
                x.get("component") in aliases
                and x.get("port") == port_name
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        has_arxml = any((a, port_name) in swc_index.sr_mapping_by_comp_port for a in aliases)
        if has_arxml or has_base_map:
            tomb: Dict[str, Any] = {"component": component_name, "port": port_name, "action": "unmap"}
            if norm_v:
                tomb["variant"] = norm_v
            self.project.rte_data_mappings.append(tomb)
            self._mark_rte_modified()
            return True
        if len(self.project.rte_data_mappings) != prev_len:
            self._mark_rte_modified()
            return True
        return False

    @staticmethod
    def _signal_token(text: str) -> str:
        t = re.sub(r"^(?:SigPP|SigRP|PpSignal|RpSignal|Pp|Rp|DeSignal|Sig_VarDataProto)_(?:Proto_)?", "", text or "")
        t = re.sub(r"_(?:Tx|Rx)$", "", t)
        t = re.sub(r"_o[^_]+(?:_[0-9a-fA-F]{6,12})?$", "", t)
        return re.sub(r"[^A-Za-z0-9]", "", t).lower()

    def _signal_candidates(self, rows: Sequence[DataMappingRow]) -> Dict[Tuple[str, ...], Set[str]]:
        """Use the same direction-aware lookup for diagnostics and execution."""
        # The overlay is keyed by component and port. An element-level auto-fix on
        # a multi-element port would replace the binding for its siblings.
        counts = Counter((row.component_name, row.port_name) for row in rows)
        eligible = [
            r for r in rows
            if r.status in ("unmapped", "broken_com") and counts[r.component_name, r.port_name] == 1
        ]
        if not eligible:
            return {}
        index: Dict[Tuple[str, str], Set[str]] = {}
        for name, direction, leaf in self.list_available_com_signals():
            for token in (self._signal_token(name), self._signal_token(leaf)):
                if token:
                    index.setdefault((direction or "", token), set()).add(name)
        matches = {}
        for row in eligible:
            candidates = set()
            for field_name in (row.system_signal_name, row.port_name, row.data_element_name):
                token = self._signal_token(field_name)
                candidates.update(index.get((row.direction, token), ()))
                candidates.update(index.get(("", token), ()))
            matches[row.target_key] = candidates
        return matches

    def auto_match_data_mappings(self, target_keys: Optional[Set[Tuple[str, ...]]] = None) -> int:
        """Bind only unambiguous SR mappings within the requested selection."""
        rows = self.list_data_mapping_rows()
        matches = self._signal_candidates(rows)
        matched = 0
        for r in rows:
            if target_keys is not None and r.target_key not in target_keys:
                continue
            candidates = matches.get(r.target_key, ())
            if len(candidates) == 1:
                (chosen,) = candidates
                self.set_data_mapping(
                    r.component_name,
                    r.port_name,
                    chosen,
                    data_element=r.data_element_name,
                    direction=r.direction,
                )
                matched += 1
        return matched

    def list_swc_instance_rows(self) -> List[SwcInstanceSummaryRow]:
        """List SWC / ServiceComponent instances, OsApplication core assignment, and event counts."""
        swc_index = self._swc_index()
        entries = self._resolve_swc_entries()
        os_apps: List[str] = []
        os_mgr = self._managers().get("Os")
        if os_mgr and getattr(os_mgr, "configuration", None):
            for c in getattr(os_mgr.configuration, "containers", []) or []:
                if _ar_leaf(getattr(c, "definition_ref", None)) == "OsApplication":
                    os_apps.append(c.short_name)
        _, task_to_app, app_to_core, _, _, default_app = RteModelExtractor._collect_os_partition_info(os_mgr, os_apps)

        rows: List[SwcInstanceSummaryRow] = []
        dm_rows = self.list_data_mapping_rows()
        sp_rows = self.list_service_port_rows()
        dm_err_by_comp: Dict[str, int] = {}
        for dm in dm_rows:
            if dm.status in ("broken_com", "direction_mismatch"):
                dm_err_by_comp[dm.component_name] = dm_err_by_comp.get(dm.component_name, 0) + 1
        sp_err_by_comp: Dict[str, int] = {}
        sp_warn_by_comp: Dict[str, int] = {}
        for sp in sp_rows:
            if sp.status == "broken":
                sp_err_by_comp[sp.requester_component] = sp_err_by_comp.get(sp.requester_component, 0) + 1
            elif sp.status == "unconnected" and (sp.is_service or sp.interface_kind in ("CS", "MODE")):
                sp_warn_by_comp[sp.requester_component] = sp_warn_by_comp.get(sp.requester_component, 0) + 1

        seen_comps: Set[str] = set()
        for proto_name, ecuc_inst, swc_type, mapped_tasks in entries:
            seen_comps.add(proto_name)
            chosen_app = next((task_to_app[t] for t in mapped_tasks if t in task_to_app), None)
            if not chosen_app:
                guess_c = RteModelExtractor._core_num(proto_name, 0)
                chosen_app = next((a for a, cid in app_to_core.items() if cid == guess_c), default_app)
            cid = app_to_core.get(chosen_app, RteModelExtractor._core_num(chosen_app, 0))
            mapped_cnt = len(mapped_tasks)
            total_sched = 0
            if swc_type is not None:
                total_sched = sum(1 for e in swc_type.events if e.event_kind != "OPERATION-INVOKED-EVENT")
            unmapped_ev = max(0, total_sched - mapped_cnt)
            err_cnt = dm_err_by_comp.get(proto_name, 0) + sp_err_by_comp.get(proto_name, 0)
            warn_cnt = sp_warn_by_comp.get(proto_name, 0) + unmapped_ev + (0 if ecuc_inst is not None else 1)
            if swc_type is None:
                err_cnt += 1
            health = "error" if err_cnt > 0 else ("warning" if warn_cnt > 0 else "ok")
            rows.append(
                SwcInstanceSummaryRow(
                    instance_name=proto_name,
                    swc_type_name=swc_type.short_name if swc_type else proto_name,
                    is_service=bool(swc_type.is_service) if swc_type else False,
                    os_application=chosen_app,
                    core_id=cid,
                    port_count=len(swc_type.ports) if swc_type else 0,
                    runnable_count=len(swc_type.runnables) if swc_type else 0,
                    mapped_events=mapped_cnt,
                    unmapped_events=unmapped_ev,
                    supports_multiple_instantiation=bool(getattr(swc_type, "supports_multiple_instantiation", False)) if swc_type else False,
                    registered_in_ecuc=(ecuc_inst is not None),
                    health_status=health,
                    health_issue_count=err_cnt + warn_cnt,
                )
            )

        for proto_name, proto_path, _ in self.discover_unregistered_swc_prototypes():
            if proto_name in seen_comps:
                continue
            swc_type = swc_index.resolve_swc_type_for_instance(proto_path, proto_name)
            guess_c = RteModelExtractor._core_num(proto_name, 0)
            chosen_app = next((a for a, cid in app_to_core.items() if cid == guess_c), default_app)
            cid = app_to_core.get(chosen_app, guess_c)
            total_sched = (
                sum(1 for e in swc_type.events if e.event_kind != "OPERATION-INVOKED-EVENT")
                if swc_type is not None
                else 0
            )
            rows.append(
                SwcInstanceSummaryRow(
                    instance_name=proto_name,
                    swc_type_name=swc_type.short_name if swc_type else proto_name,
                    is_service=bool(swc_type.is_service) if swc_type else False,
                    os_application=chosen_app,
                    core_id=cid,
                    port_count=len(swc_type.ports) if swc_type else 0,
                    runnable_count=len(swc_type.runnables) if swc_type else 0,
                    mapped_events=0,
                    unmapped_events=total_sched,
                    supports_multiple_instantiation=bool(getattr(swc_type, "supports_multiple_instantiation", False)) if swc_type else False,
                    registered_in_ecuc=False,
                    health_status="warning",
                    health_issue_count=max(1, total_sched + 1),
                )
            )
        rows.sort(key=lambda r: (not r.registered_in_ecuc, r.is_service, r.core_id, r.instance_name))
        return rows

    def get_system_input_status(self) -> SystemInputStatus:
        """Return ``system/`` description scan summary and SWC / IB inventory counts."""
        sys_dir: Optional[Path] = None
        if getattr(self.project, "path", None) is not None:
            try:
                sys_dir = Path(project_paths.resolve(self.project, "system"))
            except Exception:
                sys_dir = None
        sys_exists = bool(sys_dir is not None and sys_dir.is_dir())
        arxml_count = 0
        if sys_exists and sys_dir is not None:
            visited: Set[Path] = set()
            for dirpath, dirnames, filenames in os.walk(sys_dir, followlinks=True):
                real_dp = Path(dirpath).resolve()
                if real_dp in visited:
                    dirnames[:] = []
                    continue
                visited.add(real_dp)
                for fname in filenames:
                    if fname.lower().endswith(".arxml") and (Path(dirpath) / fname).is_file():
                        arxml_count += 1
        swc_index = self._swc_index()
        ib_index = self._ib_index()
        unreg = self.discover_unregistered_swc_prototypes()
        return SystemInputStatus(
            system_dir=str(sys_dir) if sys_dir is not None else None,
            system_dir_exists=sys_exists,
            arxml_file_count=arxml_count,
            swc_type_count=len(swc_index.swc_types_by_name),
            swc_prototype_count=len(swc_index.prototypes_by_path),
            registered_swc_count=len(self._swc_instance_containers()),
            unregistered_swc_count=len(unreg),
            ib_module_count=len(ib_index.by_module_name),
        )

    def discover_unregistered_swc_prototypes(self) -> List[Tuple[str, str, str]]:
        """Return ``[(proto_name, proto_ar_path, swc_type_name)]`` not registered as ``RteSwComponentInstance``."""
        swc_index = self._swc_index()
        if not swc_index.prototypes_by_path:
            return []
        registered_refs: Set[str] = set()
        registered_leaves: Set[str] = set()
        for inst in self._swc_instance_containers():
            rv = inst.reference_values.get("RteSoftwareComponentInstanceRef")
            if rv and rv.value_ref:
                norm_r = rv.value_ref.strip().rstrip("/")
                registered_refs.add(norm_r)
                registered_leaves.add(_ar_leaf(norm_r))
            elif inst.short_name:
                registered_leaves.add(inst.short_name)

        missing: List[Tuple[str, str, str]] = []
        for proto_path, proto in sorted(swc_index.prototypes_by_path.items(), key=lambda kv: (kv[1].short_name, kv[0])):
            if proto_path in registered_refs or proto.short_name in registered_leaves:
                continue
            swc_t = swc_index.resolve_swc_type_for_instance(proto_path, proto.short_name)
            t_name = swc_t.short_name if swc_t is not None else (_ar_leaf(proto.type_ref) or proto.short_name)
            missing.append((proto.short_name, proto.ar_path, t_name))
        return missing

    def sync_swc_instances_from_composition(self) -> int:
        """Create ``RteSwComponentInstance`` containers for unregistered composition prototypes."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return 0
        missing = self.discover_unregistered_swc_prototypes()
        if not missing:
            return 0
        existing_names = {c.short_name for c in getattr(rte_cfg, "containers", []) or []}
        added = 0
        for proto_name, proto_path, _tname in missing:
            cand = f"{proto_name}_EcuSwComposition"
            if cand in existing_names:
                cand = proto_name
            idx = 2
            base = cand
            while cand in existing_names:
                cand = f"{base}_{idx}"
                idx += 1
            inst = EcucContainerValue(
                short_name=cand,
                definition_ref=f"{self._base_def()}/RteSwComponentInstance",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            try:
                self._check_editable(rte_cfg, None)
                rte_cfg.add_container(inst)
                self._set_ref(
                    inst,
                    "RteSoftwareComponentInstanceRef",
                    proto_path,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="SW-COMPONENT-PROTOTYPE",
                )
                existing_names.add(cand)
                added += 1
            except PreLockedError:
                if inst in getattr(rte_cfg, "containers", []):
                    rte_cfg.remove_container(inst)
                continue
        if added > 0:
            self._mark_rte_modified()
        return added

    def update_swc_exclusive_area(
        self,
        instance_name: str,
        ea_name: str,
        *,
        mechanism: str,
        os_resource: Optional[str] = None,
        os_spinlock: Optional[str] = None,
        ea_ref: Optional[str] = None,
    ) -> EcucContainerValue:
        """Create or update an SWC ``RteExclusiveAreaImplementation`` sub-container."""
        inst = self._find_swc_instance(instance_name)
        if inst is None:
            raise ValueError(f"未找到已登记的 SWC 实例 '{instance_name}'，请先自动发现并登记")
        mech = mechanism.strip()
        if mech not in EA_MECHANISMS:
            raise ValueError(f"不支持的临界区保护机制: {mech}")

        target_sub: Optional[EcucContainerValue] = None
        for sub in getattr(inst, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteExclusiveAreaImplementation":
                continue
            ref_v = sub.reference_values.get("RteExclusiveAreaRef")
            cand = _ar_leaf(ref_v.value_ref if ref_v else None) or sub.short_name
            if cand == ea_name or sub.short_name == ea_name:
                target_sub = sub
                break

        created_new = target_sub is None
        if target_sub is None:
            self._check_editable(inst, None)
            target_sub = EcucContainerValue(
                short_name=ea_name,
                definition_ref=f"{inst.definition_ref.rstrip('/')}/RteExclusiveAreaImplementation",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            inst.add_sub_container(target_sub)

        try:
            if ea_ref and "RteExclusiveAreaRef" not in target_sub.reference_values:
                self._set_ref(
                    target_sub,
                    "RteExclusiveAreaRef",
                    ea_ref,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="EXCLUSIVE-AREA",
                )
            self._set_param(target_sub, "RteExclusiveAreaImplMechanism", mech, "ECUC-ENUMERATION-PARAM-DEF")
            if mech == "OS_RESOURCE":
                self._remove_ref(target_sub, "RteExclusiveAreaOsSpinlockRef")
                if os_resource:
                    self._set_ref(
                        target_sub,
                        "RteExclusiveAreaOsResourceRef",
                        self._module_ref_prefix("Os", os_resource),
                        dest_type="ECUC-REFERENCE-DEF",
                        value_ref_dest="ECUC-CONTAINER-VALUE",
                    )
                else:
                    self._remove_ref(target_sub, "RteExclusiveAreaOsResourceRef")
            elif mech == "OS_SPINLOCK":
                self._remove_ref(target_sub, "RteExclusiveAreaOsResourceRef")
                if os_spinlock:
                    self._set_ref(
                        target_sub,
                        "RteExclusiveAreaOsSpinlockRef",
                        self._module_ref_prefix("Os", os_spinlock),
                        dest_type="ECUC-REFERENCE-DEF",
                        value_ref_dest="ECUC-CONTAINER-VALUE",
                    )
                else:
                    self._remove_ref(target_sub, "RteExclusiveAreaOsSpinlockRef")
            else:
                self._remove_ref(target_sub, "RteExclusiveAreaOsResourceRef")
                self._remove_ref(target_sub, "RteExclusiveAreaOsSpinlockRef")
        except PreLockedError:
            if created_new:
                inst.remove_sub_container(target_sub)
                rte_cfg = self._rte_cfg()
                if rte_cfg is not None:
                    rte_cfg._unregister_instance(target_sub)
            raise
        return target_sub

    def get_swc_component_detail(self, instance_name: str) -> Optional[SwcComponentDetail]:
        """Return contextual ports, services, runnables, internal data, and EAs for ``instance_name``."""
        if not instance_name:
            return None
        swc_index = self._swc_index()
        summary = next((s for s in self.list_swc_instance_rows() if s.instance_name == instance_name), None)
        entries = self._resolve_swc_entries()
        entry = next((e for e in entries if e[0] == instance_name), None)
        ecuc_inst = entry[1] if entry else None
        swc_type = entry[2] if entry else None
        if swc_type is None and summary is not None:
            proto = swc_index.prototypes_by_name.get(instance_name)
            swc_type = swc_index.resolve_swc_type_for_instance(proto.ar_path if proto else "", instance_name)
        if summary is None and swc_type is None:
            return None

        ecuc_name = ecuc_inst.short_name if ecuc_inst is not None else instance_name
        swc_type_name = swc_type.short_name if swc_type else (summary.swc_type_name if summary else instance_name)
        is_service = bool(swc_type.is_service) if swc_type else (summary.is_service if summary else False)
        multi = bool(getattr(swc_type, "supports_multiple_instantiation", False)) if swc_type else False
        os_app = summary.os_application if summary else ""
        core_id = summary.core_id if summary else 0
        registered = bool(summary.registered_in_ecuc) if summary else (ecuc_inst is not None)
        health_status = summary.health_status if summary else "ok"

        eff_conns = RteModelExtractor.resolve_effective_connectors(self.project, swc_index)
        dm_by_key = {
            (dm.port_name, dm.data_element_name): dm
            for dm in self.list_data_mapping_rows()
            if dm.component_name == instance_name
        }
        sp_by_port = {
            sp.requester_port: sp
            for sp in self.list_service_port_rows()
            if sp.requester_component == instance_name
        }
        conns_by_prov: Dict[str, List[Any]] = {}
        conns_by_req: Dict[str, Any] = {}
        for ac in eff_conns:
            if ac.provider_comp_name == instance_name and ac.provider_port_name:
                conns_by_prov.setdefault(ac.provider_port_name, []).append(ac)
            if ac.requester_comp_name == instance_name and ac.requester_port_name:
                conns_by_req[ac.requester_port_name] = ac

        # 1. Contextual Ports & Data Mapping
        access_by_port_de: Dict[Tuple[str, str], Set[str]] = {}
        if swc_type is not None:
            for r in swc_type.runnables:
                for acc in list(r.reads) + list(r.writes):
                    p_leaf = _ar_leaf(acc.port_ref)
                    de_leaf = _ar_leaf(acc.target_ref)
                    lbl = "IMPLICIT" if getattr(acc, "is_implicit", False) else "EXPLICIT"
                    access_by_port_de.setdefault((p_leaf, de_leaf), set()).add(lbl)

        port_rows: List[SwcPortDetailRow] = []
        service_rows: List[SwcServiceDetailRow] = []
        if swc_type is not None:
            for port in sorted(swc_type.ports.values(), key=lambda p: p.short_name):
                iface = (
                    swc_index.interfaces_by_path.get(port.interface_ref.strip().rstrip("/"))
                    if port.interface_ref
                    else None
                )
                iface_kind = iface.kind if iface is not None else (port.interface_kind or "")
                iface_name = iface.short_name if iface is not None else (_ar_leaf(port.interface_ref) or "-")
                if iface_kind == "SR":
                    direction = "TX" if port.direction == "P" else "RX"
                    elems = iface.data_elements.items() if iface is not None and iface.data_elements else []
                    for de_name, de in sorted(elems):
                        dm = dm_by_key.get((port.short_name, de_name))
                        c_type = dm.c_type if dm else swc_index.resolve_c_type_name(de.type_ref, "uint8")
                        qmap = getattr(port, "queue_length_by_de", {}) or {}
                        qlen = qmap.get(de_name, qmap.get("*", 0))
                        is_q = bool(getattr(de, "is_queued", False) or getattr(port, "is_queued", False))
                        if is_q and qlen == 0 and port.direction == "R" and port.short_name in conns_by_req:
                            qlen = 1
                        comspec_kind = "QUEUED" if is_q else "NONQUEUED"
                        acc_set = access_by_port_de.get((port.short_name, de_name), set())
                        if len(acc_set) > 1:
                            acc_str = "MIXED"
                        elif len(acc_set) == 1:
                            acc_str = next(iter(acc_set))
                        else:
                            acc_str = "-"
                        status = dm.status if dm is not None else "unmapped"
                        target_summary = ""
                        if dm is not None and dm.com_signal_name:
                            target_summary = f"COM: {dm.com_signal_name}"
                        elif port.direction == "P" and port.short_name in conns_by_prov:
                            peers = [f"{a.requester_comp_name}.{a.requester_port_name}" for a in conns_by_prov[port.short_name]]
                            target_summary = "-> " + ", ".join(peers)
                            if status == "unmapped":
                                status = "inter_swc"
                        elif port.direction == "R" and port.short_name in conns_by_req:
                            ac = conns_by_req[port.short_name]
                            target_summary = f"<- {ac.provider_comp_name}.{ac.provider_port_name}"
                            if status == "unmapped":
                                status = "inter_swc"
                        port_rows.append(
                            SwcPortDetailRow(
                                port_name=port.short_name,
                                direction=direction,
                                interface_name=iface_name,
                                interface_kind="SR",
                                data_element_name=de_name,
                                c_type=c_type,
                                comspec_kind=comspec_kind,
                                access_kind=acc_str,
                                is_queued=is_q,
                                queue_length=qlen if is_q else 0,
                                target_summary=target_summary or "-",
                                status=status,
                                data_mapping_row=dm,
                            )
                        )
                elif iface_kind in ("CS", "MODE") or port.is_service:
                    pargs = [
                        f"{swc_index.resolve_c_type_name(vt, 'uint8')}={val}"
                        for vt, val in (getattr(port, "port_arg_values", None) or [])
                    ]
                    parg_str = ", ".join(pargs) if pargs else "-"
                    if port.direction == "R":
                        sp = sp_by_port.get(port.short_name)
                        service_rows.append(
                            SwcServiceDetailRow(
                                port_name=port.short_name,
                                direction="R",
                                interface_name=sp.interface_name if sp else iface_name,
                                interface_kind=sp.interface_kind if sp else (iface_kind or "-"),
                                is_service=sp.is_service if sp else bool(port.is_service),
                                peer_component=sp.provider_component if sp else "",
                                peer_port=sp.provider_port if sp else "",
                                server_symbol=sp.server_symbol if sp else "",
                                port_defined_args=parg_str,
                                status=sp.status if sp else "unconnected",
                                service_port_row=sp,
                            )
                        )
                    else:
                        peers = conns_by_prov.get(port.short_name, [])
                        peer_c = ", ".join(a.requester_comp_name for a in peers) if peers else ""
                        peer_p = ", ".join(a.requester_port_name for a in peers) if peers else ""
                        oie_syms = [
                            ev.runnable_symbol
                            for ev in swc_type.events
                            if ev.event_kind == "OPERATION-INVOKED-EVENT" and _ar_leaf(ev.port_ref) == port.short_name and ev.runnable_symbol
                        ]
                        service_rows.append(
                            SwcServiceDetailRow(
                                port_name=port.short_name,
                                direction="P",
                                interface_name=iface_name,
                                interface_kind=iface_kind or "-",
                                is_service=bool(port.is_service or (iface.is_service if iface else False)),
                                peer_component=peer_c,
                                peer_port=peer_p,
                                server_symbol=", ".join(sorted(set(oie_syms))) or "-",
                                port_defined_args=parg_str,
                                status="connected" if peers else "provider",
                                service_port_row=None,
                            )
                        )

        # 2. Runnables & Events
        mapped_by_task, _ = self.list_task_mappings(include_swc=True, include_unmapped_swc=False)
        ev_map_info: Dict[str, TaskEventMappingRow] = {}
        for trows in mapped_by_task.values():
            for tr in trows:
                if tr.is_swc and (tr.instance_name == ecuc_name or tr.module_name == instance_name):
                    ev_map_info[tr.event_name] = tr
                    if tr.event_ref:
                        ev_map_info[tr.event_ref.strip().rstrip("/")] = tr
        if ecuc_inst is not None:
            for sub in getattr(ecuc_inst, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteEventToTaskMapping":
                    continue
                ev_v = sub.reference_values.get("RteEventRef")
                t_v = sub.reference_values.get("RteMappedToTaskRef")
                oe_v = sub.reference_values.get("RteUsedOsEventRef")
                pos_p = sub.parameter_values.get("RtePositionInTask")
                epath = ev_v.value_ref.strip().rstrip("/") if ev_v and ev_v.value_ref else ""
                ekey = _ar_leaf(epath) or sub.short_name
                if ekey in ev_map_info and oe_v and oe_v.value_ref and not ev_map_info[ekey].used_os_event:
                    ev_map_info[ekey].used_os_event = _ar_leaf(oe_v.value_ref)
                elif ekey not in ev_map_info and t_v and t_v.value_ref:
                    pos_val = _parse_int(pos_p.value if pos_p else None, None) if pos_p else None
                    ev_map_info[ekey] = TaskEventMappingRow(
                        instance_name=ecuc_name,
                        module_name=instance_name,
                        api_name=swc_type_name,
                        mapping_name=sub.short_name,
                        event_name=ekey,
                        event_ref=epath or None,
                        event_kind="SWC-EVENT",
                        entity_name=None,
                        period_sec=None,
                        task_name=_ar_leaf(t_v.value_ref),
                        position=None if pos_val == -1 else pos_val,
                        immediate_restart=False,
                        is_swc=True,
                        has_ecuc_container=True,
                        used_os_event=_ar_leaf(oe_v.value_ref) if oe_v and oe_v.value_ref else None,
                    )

        runnable_rows: List[SwcRunnableEventRow] = []
        if swc_type is not None:
            events_by_run: Dict[str, List[Any]] = {}
            for ev in swc_type.events:
                r_key = _ar_leaf(ev.runnable_ref)
                events_by_run.setdefault(r_key, []).append(ev)
            for rn in swc_type.runnables:
                evs = events_by_run.get(rn.short_name, [])
                if not evs:
                    runnable_rows.append(
                        SwcRunnableEventRow(
                            runnable_name=rn.short_name,
                            symbol=rn.symbol or rn.short_name,
                            can_be_concurrent=rn.can_be_concurrent,
                            event_name="-",
                            event_kind="-",
                            trigger_summary="-",
                        )
                    )
                    continue
                for ev in evs:
                    mr = ev_map_info.get(ev.ar_path) or ev_map_info.get(ev.short_name)
                    if ev.event_kind == "TIMING-EVENT":
                        trig = format_period_label(ev.period_sec)
                    elif ev.event_kind == "DATA-RECEIVED-EVENT":
                        trig = f"{_ar_leaf(ev.port_ref)}.{_ar_leaf(ev.data_elem_ref)}".strip(".")
                    elif ev.event_kind == "SWC-MODE-SWITCH-EVENT":
                        trig = f"{_ar_leaf(ev.port_ref)} -> {_ar_leaf(ev.mode_decl_ref or ev.mode_group_ref)}"
                    elif ev.event_kind == "OPERATION-INVOKED-EVENT":
                        trig = f"{_ar_leaf(ev.port_ref)}.{_ar_leaf(ev.operation_ref)}".strip(".")
                    else:
                        trig = ev.event_kind
                    os_ev = mr.used_os_event if mr else None
                    if not os_ev and ecuc_inst is not None:
                        for sub in getattr(ecuc_inst, "sub_containers", []) or []:
                            if _ar_leaf(getattr(sub, "definition_ref", None)) == "RteEventToTaskMapping":
                                ev_v = sub.reference_values.get("RteEventRef")
                                if _ar_leaf(ev_v.value_ref if ev_v else None) == ev.short_name:
                                    oe_v = sub.reference_values.get("RteUsedOsEventRef")
                                    os_ev = _ar_leaf(oe_v.value_ref) if oe_v and oe_v.value_ref else None
                                    break
                    runnable_rows.append(
                        SwcRunnableEventRow(
                            runnable_name=rn.short_name,
                            symbol=rn.symbol or rn.short_name,
                            can_be_concurrent=rn.can_be_concurrent,
                            event_name=ev.short_name,
                            event_kind=ev.event_kind,
                            trigger_summary=trig,
                            task_name=mr.task_name if mr else None,
                            position=mr.position if mr else None,
                            os_event=os_ev,
                        )
                    )

        # 3. Internal Data (PIM, IRV, Calibration Parameters)
        same_type_count = sum(
            1 for _p, _c, st, _t in entries if st is not None and st.short_name == swc_type_name
        )
        is_active_multi = bool(multi and same_type_count > 1)
        internal_rows: List[SwcInternalDataRow] = []
        if swc_type is not None:
            for pm in getattr(swc_type, "pims", []) or []:
                c_type = (
                    swc_index.resolve_c_type_name(pm.type_ref, "uint8")
                    if pm.is_ar_typed and pm.type_ref
                    else (pm.type_decl or "uint8")
                )
                internal_rows.append(
                    SwcInternalDataRow(
                        kind="PIM",
                        short_name=pm.short_name,
                        c_type=c_type,
                        init_value=str(pm.init_value) if pm.init_value is not None else "-",
                        access_summary="AR-TYPED" if pm.is_ar_typed else "TYPE-DEFINITION",
                        generated_api=f"Rte_Pim_{pm.short_name}({'self' if is_active_multi else ''})",
                    )
                )
            for irv in getattr(swc_type, "irvs", []) or []:
                c_type = swc_index.resolve_c_type_name(irv.type_ref, "uint8")
                readers = [r.short_name for r in swc_type.runnables if irv.short_name in (getattr(r, "irv_reads", None) or [])]
                writers = [r.short_name for r in swc_type.runnables if irv.short_name in (getattr(r, "irv_writes", None) or [])]
                acc_parts: List[str] = []
                if readers:
                    acc_parts.append(f"读: {', '.join(readers)}")
                if writers:
                    acc_parts.append(f"写: {', '.join(writers)}")
                if is_active_multi:
                    gen_api = f"Rte_IrvRead_*_{irv.short_name}(self) / Rte_IrvWrite_*_{irv.short_name}(self, ...)"
                else:
                    gen_api = f"Rte_IrvRead_*_{irv.short_name} / Rte_IrvWrite_*_{irv.short_name}"
                internal_rows.append(
                    SwcInternalDataRow(
                        kind="IRV (Implicit)" if irv.is_implicit else "IRV (Explicit)",
                        short_name=irv.short_name,
                        c_type=c_type,
                        init_value=str(irv.init_value) if irv.init_value is not None else "0",
                        access_summary=" | ".join(acc_parts) or "-",
                        generated_api=gen_api,
                    )
                )
            eff_inst_params = RteModelExtractor.resolve_effective_instance_params(self.project)
            for cp in getattr(swc_type, "cal_params", []) or []:
                c_type = swc_index.resolve_c_type_name(cp.type_ref, "uint8")
                raw_val = (
                    cp.init_value
                    if cp.is_shared
                    else eff_inst_params.get((instance_name, cp.short_name), cp.init_value)
                )
                internal_rows.append(
                    SwcInternalDataRow(
                        kind="CData (Shared)" if cp.is_shared else "CData (Per-Instance)",
                        short_name=cp.short_name,
                        c_type=c_type,
                        init_value=str(raw_val) if raw_val is not None else "0",
                        access_summary="SHARED" if cp.is_shared else "PER-INSTANCE",
                        generated_api=f"Rte_CData_{cp.short_name}({'self' if is_active_multi else ''})",
                    )
                )

        # 4. SWC ExclusiveAreas
        ea_runnables: Dict[str, List[str]] = {}
        ea_paths_by_name: Dict[str, str] = {}
        if swc_type is not None:
            for ep, ename in swc_type.exclusive_areas.items():
                ea_paths_by_name[ename] = ep
            for rn in swc_type.runnables:
                for ref in getattr(rn, "exclusive_area_refs", None) or []:
                    en = _ar_leaf(ref)
                    if en:
                        ea_paths_by_name.setdefault(en, ref.strip().rstrip("/"))
                        ea_runnables.setdefault(en, []).append(rn.short_name)

        ecuc_ea_subs: Dict[str, EcucContainerValue] = {}
        if ecuc_inst is not None:
            for sub in getattr(ecuc_inst, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteExclusiveAreaImplementation":
                    continue
                ref_v = sub.reference_values.get("RteExclusiveAreaRef")
                en = _ar_leaf(ref_v.value_ref if ref_v else None) or sub.short_name
                ecuc_ea_subs[en] = sub

        ea_rows: List[SwcExclusiveAreaRow] = []
        for ea_name in sorted(set(ea_paths_by_name) | set(ecuc_ea_subs)):
            sub = ecuc_ea_subs.get(ea_name)
            if sub is not None:
                mech_p = sub.parameter_values.get("RteExclusiveAreaImplMechanism")
                mech = str(mech_p.value).strip() if mech_p and mech_p.value else "ALL_INTERRUPT_BLOCKING"
                res_v = sub.reference_values.get("RteExclusiveAreaOsResourceRef") or sub.reference_values.get("RteBswExclusiveAreaOsResourceRef")
                spin_v = sub.reference_values.get("RteExclusiveAreaOsSpinlockRef") or sub.reference_values.get("RteBswExclusiveAreaOsSpinlockRef")
                ref_v = sub.reference_values.get("RteExclusiveAreaRef")
                ea_rows.append(
                    SwcExclusiveAreaRow(
                        instance_name=instance_name,
                        ea_name=ea_name,
                        ea_ref=(ref_v.value_ref if ref_v and ref_v.value_ref else None) or ea_paths_by_name.get(ea_name),
                        configured=True,
                        mechanism=mech,
                        os_resource=_ar_leaf(res_v.value_ref) if res_v and res_v.value_ref else None,
                        os_spinlock=_ar_leaf(spin_v.value_ref) if spin_v and spin_v.value_ref else None,
                        referencing_runnables=ea_runnables.get(ea_name, []),
                    )
                )
            else:
                ea_rows.append(
                    SwcExclusiveAreaRow(
                        instance_name=instance_name,
                        ea_name=ea_name,
                        ea_ref=ea_paths_by_name.get(ea_name),
                        configured=False,
                        mechanism="ALL_INTERRUPT_BLOCKING",
                        os_resource=None,
                        os_spinlock=None,
                        referencing_runnables=ea_runnables.get(ea_name, []),
                    )
                )

        health_parts: List[str] = []
        if not registered:
            health_parts.append("尚未在 RteSwComponentInstance 登记")
        if summary and summary.unmapped_events > 0:
            health_parts.append(f"未映射事件 {summary.unmapped_events} 个")
        if any(p.status in ("broken_com", "direction_mismatch") for p in port_rows):
            health_parts.append("存在 SR 映射错误")
        if any(s.status == "broken" or (s.status == "unconnected" and (s.is_service or s.interface_kind in ("CS", "MODE"))) for s in service_rows):
            health_parts.append("存在未连/失效服务或模式端口")

        return SwcComponentDetail(
            instance_name=instance_name,
            ecuc_container_name=ecuc_name,
            swc_type_name=swc_type_name,
            is_service=is_service,
            supports_multiple_instantiation=multi,
            os_application=os_app,
            core_id=core_id,
            registered_in_ecuc=registered,
            health_status=health_status,
            health_summary="；".join(health_parts) if health_parts else "配置完整",
            ports=port_rows,
            services=service_rows,
            runnable_events=runnable_rows,
            internal_data=internal_rows,
            exclusive_areas=ea_rows,
        )

    def list_service_port_rows(self) -> List[ServicePortRow]:
        """List R-Ports across SWCs (Client-Server, Mode, and inter-SWC SR) with connected provider status."""
        swc_index = self._swc_index()
        entries = self._resolve_swc_entries()
        eff_conns = RteModelExtractor.resolve_effective_connectors(self.project, swc_index)
        eff_data_maps = RteModelExtractor.resolve_effective_data_mappings(
            self.project,
            swc_index,
            {p: st.short_name for p, _c, st, _t in entries if st is not None},
        )
        swc_by_inst: Dict[str, SwcTypeData] = {p: st for p, _c, st, _t in entries if st is not None}

        overlay_keys = {
            (str(x.get("requester_component", "")).strip(), str(x.get("requester_port", "")).strip())
            for x in (getattr(self.project, "rte_service_connectors", []) or [])
            if isinstance(x, dict) and x.get("action", "map") == "map"
        }

        conn_by_req = {
            (ac.requester_comp_name, ac.requester_port_name): ac
            for ac in eff_conns
            if ac.requester_comp_name and ac.requester_port_name
        }

        type_counts_sp: Dict[str, int] = {}
        for _p, _c, st, _t in entries:
            if st is not None:
                type_counts_sp[st.short_name] = type_counts_sp.get(st.short_name, 0) + 1
        multi_types_sp = {t for t, cnt in type_counts_sp.items() if cnt > 1}

        rows: List[ServicePortRow] = []
        for proto_name, _ecuc, swc_type, _tasks in entries:
            if swc_type is None:
                continue
            for port in sorted(swc_type.ports.values(), key=lambda p: p.short_name):
                if port.direction != "R":
                    continue
                iface = swc_index.interfaces_by_path.get(port.interface_ref.strip().rstrip("/")) if port.interface_ref else None
                if iface is None:
                    continue
                # Skip SR ports mapped cleanly to a ComSignal
                is_mapped_sr = (proto_name, port.short_name) in eff_data_maps or (
                    swc_type.short_name not in multi_types_sp and (swc_type.short_name, port.short_name) in eff_data_maps
                )
                if iface.kind == "SR" and is_mapped_sr:
                    continue

                ac = conn_by_req.get((proto_name, port.short_name))
                src = "overlay" if (proto_name, port.short_name) in overlay_keys else ("arxml" if ac else "none")
                prov_c = ac.provider_comp_name if ac else ""
                prov_p = ac.provider_port_name if ac else ""
                prov_swc = swc_by_inst.get(prov_c) or swc_index.swc_types_by_name.get(prov_c) if prov_c else None

                status = "unconnected"
                server_sym = ""
                if ac is not None:
                    if prov_swc is None or prov_p not in prov_swc.ports:
                        status = "broken"
                    else:
                        p_port = prov_swc.ports[prov_p]
                        if p_port.interface_kind and iface.kind and p_port.interface_kind != iface.kind:
                            status = "broken"
                        else:
                            status = "connected"
                            if iface.kind == "CS":
                                syms = [
                                    ev.runnable_symbol
                                    for ev in prov_swc.events
                                    if ev.event_kind == "OPERATION-INVOKED-EVENT" and _ar_leaf(ev.port_ref) == prov_p
                                ]
                                server_sym = ", ".join(sorted({s for s in syms if s})) or ", ".join(sorted(iface.operations.keys()))

                rows.append(
                    ServicePortRow(
                        requester_component=proto_name,
                        requester_swc_type=swc_type.short_name,
                        requester_port=port.short_name,
                        interface_name=iface.short_name,
                        interface_kind=iface.kind,
                        is_service=bool(iface.is_service or (prov_swc.is_service if prov_swc else False)),
                        provider_component=prov_c,
                        provider_port=prov_p,
                        server_symbol=server_sym,
                        status=status,
                        source=src,
                    )
                )
        rows.sort(key=lambda r: (not r.is_service, r.interface_kind, r.requester_component, r.requester_port))
        return rows

    def list_compatible_provider_ports(
        self, requester_component: str, requester_port: str
    ) -> List[Tuple[str, str, str]]:
        """Return compatible provider P-ports ``[(provider_comp, provider_port, interface_name)]``."""
        swc_index = self._swc_index()
        entries = self._resolve_swc_entries()
        swc_by_inst: Dict[str, SwcTypeData] = {p: st for p, _c, st, _t in entries if st is not None}
        req_swc = swc_by_inst.get(requester_component)
        if req_swc is None or requester_port not in req_swc.ports:
            return []
        req_port = req_swc.ports[requester_port]
        req_iface = swc_index.interfaces_by_path.get(req_port.interface_ref.strip().rstrip("/")) if req_port.interface_ref else None
        req_kind = req_iface.kind if req_iface else req_port.interface_kind
        req_iface_name = req_iface.short_name if req_iface else _ar_leaf(req_port.interface_ref)
        req_ops = set(req_iface.operations.keys()) if req_iface else set()

        cands: List[Tuple[int, str, str, str]] = []
        for proto_name, _ecuc, swc_type, _tasks in entries:
            if swc_type is None:
                continue
            for p_name, port in sorted(swc_type.ports.items()):
                if port.direction != "P":
                    continue
                if proto_name == requester_component and p_name == requester_port:
                    continue
                p_iface = swc_index.interfaces_by_path.get(port.interface_ref.strip().rstrip("/")) if port.interface_ref else None
                p_kind = p_iface.kind if p_iface else port.interface_kind
                if req_kind and p_kind and req_kind != p_kind:
                    continue
                p_iface_name = p_iface.short_name if p_iface else _ar_leaf(port.interface_ref)
                p_ops = set(p_iface.operations.keys()) if p_iface else set()
                # Score exact interface ref match > exact op set match > same kind
                score = 2
                if p_iface_name == req_iface_name:
                    score = 0
                elif req_ops and req_ops.issubset(p_ops):
                    score = 1
                cands.append((score, proto_name, p_name, p_iface_name))
        cands.sort(key=lambda x: (x[0], x[1], x[2]))
        return [(c, p, ifn) for _, c, p, ifn in cands]

    def connect_ports(
        self,
        requester_component: str,
        requester_port: str,
        provider_component: str,
        provider_port: str,
        variant: str = "",
    ) -> None:
        """Persist an assembly/service port connection in ``project.rte_service_connectors``."""
        if not hasattr(self.project, "rte_service_connectors"):
            self.project.rte_service_connectors = []
        norm_v = str(variant or "").strip()
        self.project.rte_service_connectors = [
            x
            for x in self.project.rte_service_connectors
            if not (
                x.get("requester_component") == requester_component
                and x.get("requester_port") == requester_port
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        rec: Dict[str, Any] = {
            "requester_component": requester_component,
            "requester_port": requester_port,
            "provider_component": provider_component,
            "provider_port": provider_port,
            "action": "map",
        }
        if norm_v:
            rec["variant"] = norm_v
        self.project.rte_service_connectors.append(rec)
        self._mark_rte_modified()

    def disconnect_port(
        self,
        requester_component: str,
        requester_port: str,
        variant: str = "",
    ) -> bool:
        """Disconnect an assembly/service R-Port via ``project.rte_service_connectors``."""
        if not hasattr(self.project, "rte_service_connectors"):
            self.project.rte_service_connectors = []
        swc_index = self._swc_index()
        norm_v = str(variant or "").strip()
        has_base_map = bool(norm_v) and any(
            x.get("requester_component") == requester_component
            and x.get("requester_port") == requester_port
            and not str(x.get("variant", "") or "").strip()
            and str(x.get("action", "map")).strip().lower() == "map"
            for x in self.project.rte_service_connectors
        )
        prev_len = len(self.project.rte_service_connectors)
        self.project.rte_service_connectors = [
            x
            for x in self.project.rte_service_connectors
            if not (
                x.get("requester_component") == requester_component
                and x.get("requester_port") == requester_port
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        has_arxml = any(
            ac.requester_comp_name == requester_component and ac.requester_port_name == requester_port
            for ac in swc_index.assembly_connectors
        )
        if has_arxml or has_base_map:
            tomb: Dict[str, Any] = {
                "requester_component": requester_component,
                "requester_port": requester_port,
                "action": "unmap",
            }
            if norm_v:
                tomb["variant"] = norm_v
            self.project.rte_service_connectors.append(tomb)
            self._mark_rte_modified()
            return True
        if len(self.project.rte_service_connectors) != prev_len:
            self._mark_rte_modified()
            return True
        return False

    def _provider_candidates(self, row: ServicePortRow) -> List[Tuple[str, str, str]]:
        cands = self.list_compatible_provider_ports(row.requester_component, row.requester_port)
        exact = [c for c in cands if c[2] == row.interface_name or c[1] == row.requester_port]
        if len(exact) == 1:
            return exact
        if row.requester_port.startswith("UR_"):
            comm = [c for c in cands if c[0] == "ComM"]
            if len(comm) == 1:
                return comm
            if len(cands) == 1:
                return []  # A non-ComM provider without an exact match needs manual review.
        return cands

    def auto_connect_service_ports(self, target_keys: Optional[Set[Tuple[str, ...]]] = None) -> int:
        """Connect unconnected R-ports when a clear compatible Service or single provider port exists."""
        rows = self.list_service_port_rows()
        connected = 0
        for r in rows:
            if r.status not in ("unconnected", "broken"):
                continue
            if target_keys is not None and r.target_key not in target_keys:
                continue
            candidates = self._provider_candidates(r)
            if len(candidates) == 1:
                chosen = candidates[0]
                self.connect_ports(r.requester_component, r.requester_port, chosen[0], chosen[1])
                connected += 1
        return connected

    def move_event_in_task(
        self,
        task_name: str,
        instance_name: str,
        mapping_name: str,
        delta: int,
    ) -> bool:
        """Move a BSW event up (``delta < 0``) or down (``delta > 0``) among BSW siblings in ``task_name``."""
        if delta == 0:
            return False
        mapped_by_task, _ = self.list_task_mappings(include_swc=False)
        bsw_rows = mapped_by_task.get(task_name, [])
        idx = next(
            (
                i
                for i, r in enumerate(bsw_rows)
                if r.instance_name == instance_name and r.mapping_name == mapping_name
            ),
            None,
        )
        if idx is None:
            return False
        target_idx = idx + (-1 if delta < 0 else 1)
        if target_idx < 0 or target_idx >= len(bsw_rows):
            return False

        positions: List[int] = []
        raw_positions = [r.position for r in bsw_rows]
        if any(p is None for p in raw_positions) or len(set(raw_positions)) < len(raw_positions):
            positions = list(range(len(bsw_rows)))
        else:
            positions = [int(p) for p in raw_positions if p is not None]

        positions[idx], positions[target_idx] = positions[target_idx], positions[idx]
        for row, new_pos in zip(bsw_rows, positions):
            self.set_event_position(row.instance_name, row.mapping_name, new_pos)
        return True

    def batch_map_events_to_task(
        self,
        events: List[TaskEventMappingRow],
        task_name: str,
    ) -> Tuple[int, List[str]]:
        """Map multiple unmapped BSW events sequentially to ``task_name``, skipping Pre-locked items."""
        mapped_count = 0
        skipped_locked: List[str] = []
        for ev in events:
            try:
                self.map_event_to_task(
                    ev.instance_name,
                    ev.event_name,
                    task_name,
                    event_ref=ev.event_ref,
                    event_kind=ev.event_kind,
                )
                mapped_count += 1
            except PreLockedError as exc:
                skipped_locked.append(str(exc))
        return mapped_count, skipped_locked

    @staticmethod
    def _period_task_patterns(period_sec: float) -> List[re.Pattern]:
        def _tokens(val: float) -> List[str]:
            rounded = round(val, 6)
            base = (
                f"{int(round(rounded))}"
                if abs(rounded - round(rounded)) < 1e-6
                else f"{rounded:g}"
            )
            toks = [base]
            if "." in base:
                toks.append(base.replace(".", "_"))
            return [re.escape(t) for t in toks]

        patterns: List[re.Pattern] = []
        ms_tokens = _tokens(period_sec * 1000.0)
        if period_sec < 1.0:
            patterns.append(
                re.compile(rf"(?<![0-9])(?:{'|'.join(ms_tokens)})\s*ms(?![a-z0-9])", re.IGNORECASE)
            )
        else:
            s_tokens = _tokens(period_sec)
            patterns.append(
                re.compile(rf"(?<![0-9])(?:{'|'.join(s_tokens)})\s*s(?![a-z0-9])", re.IGNORECASE)
            )
            patterns.append(
                re.compile(rf"(?<![0-9])(?:{'|'.join(ms_tokens)})\s*ms(?![a-z0-9])", re.IGNORECASE)
            )
        return patterns

    def recommend_task_for_events(
        self,
        events: List[TaskEventMappingRow],
        tasks: Optional[List[OsTaskInfo]] = None,
        mapped_by_task: Optional[Dict[str, List[TaskEventMappingRow]]] = None,
    ) -> Tuple[Optional[str], str]:
        """Recommend a target ``OsTask`` for ``events`` based on period consistency and naming."""
        if not events:
            return None, "请选择一个或多个未映射 BSW 事件，再点击映射到目标 OsTask（支持 Ctrl/Shift 多选）"

        if tasks is None:
            tasks = self.list_os_tasks()
        if mapped_by_task is None:
            mapped_by_task, _ = self.list_task_mappings(include_swc=False)

        valid_tasks = [t for t in tasks if not t.missing_in_os] or list(tasks)

        distinct_periods: List[float] = []
        seen_periods: Set[float] = set()
        for ev in events:
            if ev.period_sec is None:
                continue
            rounded = round(float(ev.period_sec), 9)
            if rounded not in seen_periods:
                seen_periods.add(rounded)
                distinct_periods.append(rounded)
        distinct_periods.sort()

        if len(distinct_periods) > 1:
            labels = [format_period_label(p) for p in distinct_periods]
            return (
                None,
                f"提示：所选事件包含多种周期（{' / '.join(labels)}），建议按相同周期分批映射到对应 OsTask",
            )

        if len(distinct_periods) == 1:
            p = distinct_periods[0]
            p_label = format_period_label(p)
            periodic_tasks = [t for t in valid_tasks if not getattr(t, "is_init", False)] or valid_tasks
            patterns = self._period_task_patterns(p)
            name_matches = [
                t for t in periodic_tasks if any(pat.search(t.name) for pat in patterns)
            ]
            if name_matches:
                best = sorted(
                    name_matches,
                    key=lambda t: (0 if ("bsw" in t.name.lower() or "schm" in t.name.lower()) else 1, t.name),
                )[0]
                return best.name, f"智能推荐：所选事件周期为 {p_label}，匹配任务名 {best.name}"

            mapped_candidates: List[Tuple[int, int, str]] = []
            for t in periodic_tasks:
                bsw_rows = [r for r in mapped_by_task.get(t.name, []) if not r.is_swc]
                same_cnt = sum(
                    1
                    for r in bsw_rows
                    if r.period_sec is not None and abs(round(float(r.period_sec), 9) - p) <= 1e-9
                )
                if same_cnt <= 0:
                    continue
                conflict_cnt = sum(
                    1
                    for r in bsw_rows
                    if r.period_sec is not None and abs(round(float(r.period_sec), 9) - p) > 1e-9
                )
                mapped_candidates.append((0 if conflict_cnt == 0 else 1, -same_cnt, t.name))
            if mapped_candidates:
                best_task = sorted(mapped_candidates)[0][2]
                return best_task, f"智能推荐：与同周期 ({p_label}) 已映射 BSW 事件同属 {best_task}"

            return None, f"所选事件周期：{p_label}（未匹配到同名周期 Task，请手动选择目标 OsTask）"

        bsw_tasks = [t for t in valid_tasks if "bsw" in t.name.lower()]
        if bsw_tasks:
            best = sorted(
                bsw_tasks,
                key=lambda t: (
                    0 if any(k in t.name.lower() for k in ("init", "event", "async")) else 1,
                    t.name,
                ),
            )[0]
            return best.name, f"智能推荐：所选事件无固定周期，匹配 BSW 任务 {best.name}"
        return None, "所选事件无固定周期，请按触发类型手动选择目标 OsTask"

    # ------------------------------------------------------------------
    # Stage-3 OS Activation & Cross-Subsystem Diagnostics
    # ------------------------------------------------------------------

    def has_os_module(self) -> bool:
        os_mgr = self._managers().get("Os")
        return os_mgr is not None and getattr(os_mgr, "configuration", None) is not None

    def list_os_events(self) -> List[str]:
        return self._list_os_names("OsEvent")

    def list_os_alarms(self) -> List[str]:
        return self._list_os_names("OsAlarm")

    def list_os_schedule_tables(self) -> List[str]:
        return self._list_os_names("OsScheduleTable")

    def _collect_os_activation_targets(self) -> Tuple[Dict[str, Set[str]], Dict[str, Set[str]]]:
        """Map ``OsAlarm`` and ``OsScheduleTable`` names to target ``OsTask`` names."""
        alarm_tasks: Dict[str, Set[str]] = {}
        schtbl_tasks: Dict[str, Set[str]] = {}
        os_mgr = self._managers().get("Os")
        os_cfg = getattr(os_mgr, "configuration", None) if os_mgr is not None else None
        if os_cfg is None:
            return alarm_tasks, schtbl_tasks

        def _ref_leaves(c: EcucContainerValue, ref_name: str) -> List[str]:
            leaves: List[str] = []
            single = getattr(c, "reference_values", {}).get(ref_name)
            if single and single.value_ref:
                leaf = _ar_leaf(single.value_ref)
                if leaf:
                    leaves.append(leaf)
            for rv in getattr(c, "multi_reference_values", {}).get(ref_name, []) or []:
                if rv and rv.value_ref:
                    leaf = _ar_leaf(rv.value_ref)
                    if leaf:
                        leaves.append(leaf)
            return leaves

        def _walk_alarm(c: EcucContainerValue, out: Set[str]) -> None:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "OsAlarmActivateTask":
                out.update(_ref_leaves(c, "OsAlarmActivateTaskRef"))
            elif leaf == "OsAlarmSetEvent":
                out.update(_ref_leaves(c, "OsAlarmSetEventTaskRef"))
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_alarm(sub, out)

        def _walk_schtbl(c: EcucContainerValue, out: Set[str]) -> None:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "OsScheduleTableTaskActivation":
                out.update(_ref_leaves(c, "OsScheduleTableActivateTaskRef"))
            elif leaf == "OsScheduleTableEventSetting":
                out.update(_ref_leaves(c, "OsScheduleTableSetEventTaskRef"))
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_schtbl(sub, out)

        def _walk_top(c: EcucContainerValue) -> None:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "OsAlarm":
                targets = alarm_tasks.setdefault(c.short_name, set())
                _walk_alarm(c, targets)
                return
            if leaf == "OsScheduleTable":
                targets = schtbl_tasks.setdefault(c.short_name, set())
                _walk_schtbl(c, targets)
                return
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_top(sub)

        for top in getattr(os_cfg, "containers", []) or []:
            _walk_top(top)
        return alarm_tasks, schtbl_tasks

    def list_os_activations(self) -> List[OsActivationInfo]:
        """Collect ``RteOsInteraction/RteUsedOsActivation`` entries from ``Rte`` configuration."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return []

        alarm_tasks, schtbl_tasks = self._collect_os_activation_targets()
        activations: List[OsActivationInfo] = []
        for top in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) != "RteOsInteraction":
                continue
            for sub in getattr(top, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) != "RteUsedOsActivation":
                    continue
                task_v = sub.reference_values.get("RteActivationOsTaskRef")
                alarm_v = sub.reference_values.get("RteActivationOsAlarmRef")
                schtbl_v = (
                    sub.reference_values.get("RteActivationOsSchTblRef")
                    or sub.reference_values.get("RteActivationOsScheduleTableRef")
                )

                def _float_p(name: str) -> Optional[float]:
                    pv = sub.parameter_values.get(name)
                    if pv is None or pv.value is None or str(pv.value).strip() == "":
                        return None
                    try:
                        return float(pv.value)
                    except (ValueError, TypeError):
                        return None

                c_path = (
                    sub.get_path()
                    if hasattr(sub, "get_path") and callable(sub.get_path)
                    else f"/Rte/{top.short_name}/{sub.short_name}"
                )
                task_name = _ar_leaf(task_v.value_ref) if task_v and task_v.value_ref else None
                alarm_name = _ar_leaf(alarm_v.value_ref) if alarm_v and alarm_v.value_ref else None
                schtbl_name = _ar_leaf(schtbl_v.value_ref) if schtbl_v and schtbl_v.value_ref else None
                resolved: List[str] = []
                if task_name:
                    resolved.append(task_name)
                if alarm_name:
                    for tname in sorted(alarm_tasks.get(alarm_name, ())):
                        if tname not in resolved:
                            resolved.append(tname)
                if schtbl_name:
                    for tname in sorted(schtbl_tasks.get(schtbl_name, ())):
                        if tname not in resolved:
                            resolved.append(tname)

                activations.append(
                    OsActivationInfo(
                        name=sub.short_name,
                        container_path=c_path,
                        task_name=task_name,
                        alarm_name=alarm_name,
                        schedule_table_name=schtbl_name,
                        expected_tick_duration=_float_p("RteExpectedTickDuration"),
                        expected_offset=_float_p("RteExpectedActivationOffset"),
                        resolved_task_names=tuple(resolved),
                    )
                )
        return activations

    def collect_diagnostics(self) -> List[RteSchmDiagnostic]:
        """Collect all RTE/SchM readiness and Stage-3 OS-interaction diagnostics."""
        if not self.has_rte_module():
            return []

        diags: List[RteSchmDiagnostic] = []

        # Tab 2 (index 1): BSW instances & ExclusiveAreas
        for row in self.list_bsw_instance_rows():
            if row.status == "unloaded":
                diags.append(
                    RteSchmDiagnostic(
                        severity="warning",
                        code="UNLOADED_INSTANCE",
                        message=f"Rte 中登记了未加载模块 '{row.module_name}'，生成时将跳过",
                        container_path=f"/Rte/{row.instance_name}",
                        parameter_name="RteBswModuleConfigurationRef",
                        workbench_tab=1,
                        suggested_fix="在 RTE / SchM 工作台页签 2 中移除未加载实例或在工程中加载对应模块",
                        solving_action_id="clean_unloaded_bsw",
                        solving_action_label="⚡ 清理未加载实例",
                    )
                )

        for row in self.list_exclusive_area_rows():
            if row.validation_error:
                if row.mechanism == "OS_RESOURCE":
                    p_name = "RteBswExclusiveAreaOsResourceRef"
                elif row.mechanism == "OS_SPINLOCK":
                    p_name = "RteBswExclusiveAreaOsSpinlockRef"
                else:
                    p_name = "RteExclusiveAreaImplMechanism"
                diags.append(
                    RteSchmDiagnostic(
                        severity="error",
                        code="EA_INVALID_CONFIG",
                        message=f"{row.module_name}.{row.ea_name}：{row.validation_error}",
                        container_path=f"/Rte/{row.instance_name}/{row.ea_name}",
                        parameter_name=p_name,
                        workbench_tab=1,
                        suggested_fix="在 RTE / SchM 工作台页签 2 中修正临界区保护机制或补选目标 OsResource / OsSpinlock",
                        solving_action_id="goto_tab",
                        solving_action_label="⚡ 前往临界区修复",
                    )
                )
            elif not row.configured:
                diags.append(
                    RteSchmDiagnostic(
                        severity="warning",
                        code="EA_UNCONFIGURED",
                        message=f"{row.module_name}.{row.ea_name} 仅在 IB 中声明，尚未同步到 Rte ECUC",
                        container_path=f"/Rte/{row.instance_name}",
                        parameter_name=None,
                        workbench_tab=1,
                        suggested_fix="在 RTE / SchM 工作台页签 2 点击「同步缺失临界区」",
                        solving_action_id="sync_missing_ea",
                        solving_action_label="⚡ 同步缺失临界区",
                    )
                )

        # Tab 3 (index 2): Task mappings & Stage-3 RteOsInteraction checks (BSW + mapped SWC events)
        tasks = self.list_os_tasks()
        task_map = {t.name: t for t in tasks}
        mapped_by_task, unmapped = self.list_task_mappings(include_swc=True)
        os_loaded = self.has_os_module()

        for ev in unmapped:
            c_path = (
                f"/Rte/{ev.instance_name}/{ev.mapping_name}"
                if ev.has_ecuc_container
                else f"/Rte/{ev.instance_name}"
            )
            diags.append(
                RteSchmDiagnostic(
                    severity="warning",
                    code="UNMAPPED_EVENT",
                    message=f"BSW 调度事件 {ev.module_name}.{ev.event_name} 尚未映射到 OsTask",
                    container_path=c_path,
                    parameter_name="RteBswMappedToTaskRef" if ev.has_ecuc_container else None,
                    workbench_tab=2,
                    suggested_fix="在 RTE / SchM 工作台页签 3 将该事件分配到目标 OsTask",
                    solving_action_id="goto_tab",
                    solving_action_label="⚡ 前往 Task 调度映射",
                )
            )

        os_events = set(self.list_os_events()) if os_loaded else set()
        os_alarms = set(self.list_os_alarms()) if os_loaded else set()
        os_schtbls = set(self.list_os_schedule_tables()) if os_loaded else set()

        for task_name, rows in mapped_by_task.items():
            if not rows:
                continue
            task_info = task_map.get(task_name)

            if os_loaded and task_info is not None and task_info.missing_in_os:
                for r in rows:
                    kind_label = "SWC" if r.is_swc else "BSW"
                    task_ref_param = "RteMappedToTaskRef" if r.is_swc else "RteBswMappedToTaskRef"
                    diags.append(
                        RteSchmDiagnostic(
                            severity="warning",
                            code="MISSING_OS_TASK",
                            message=f"{kind_label} 事件 {r.module_name}.{r.event_name} 引用的 OsTask '{task_name}' 在 Os 模块中未定义",
                            container_path=f"/Rte/{r.instance_name}/{r.mapping_name}",
                            parameter_name=task_ref_param,
                            workbench_tab=2,
                            suggested_fix="在 RTE / SchM 工作台页签 3 改派至已存在的 OsTask 或在 Os 中创建该任务",
                            solving_action_id="goto_tab",
                            solving_action_label="⚡ 前往 Task 调度映射",
                        )
                    )

            bsw_rows = [r for r in rows if not r.is_swc]
            distinct_periods = sorted({
                round(float(r.period_sec), 9)
                for r in bsw_rows
                if r.period_sec is not None and r.period_sec > 0
            })
            if len(distinct_periods) > 1:
                labels = [format_period_label(p) for p in distinct_periods]
                diags.append(
                    RteSchmDiagnostic(
                        severity="warning",
                        code="MIXED_TASK_PERIOD",
                        message=f"OsTask '{task_name}' 同时挂载了不同周期的 BSW 定时事件（{' / '.join(labels)}）",
                        container_path=f"/Rte/{bsw_rows[0].instance_name}/{bsw_rows[0].mapping_name}",
                        parameter_name="RteBswMappedToTaskRef",
                        workbench_tab=2,
                        suggested_fix="建议按周期拆分到独立 OsTask 或确认调度分频逻辑",
                        solving_action_id="goto_tab",
                        solving_action_label="⚡ 前往 Task 调度映射",
                    )
                )

            is_extended = bool(task_info is not None and task_info.task_type == "EXTENDED")
            for r in rows:
                kind_label = "SWC" if r.is_swc else "BSW"
                ev_ref_param = "RteUsedOsEventRef" if r.is_swc else "RteBswUsedOsEventRef"
                m_path = f"/Rte/{r.instance_name}/{r.mapping_name}"
                if r.used_os_event:
                    if os_loaded and r.used_os_event not in os_events:
                        diags.append(
                            RteSchmDiagnostic(
                                severity="warning",
                                code="DANGLING_OS_EVENT",
                                message=f"{kind_label} 事件 {r.module_name}.{r.event_name} 引用的 OsEvent '{r.used_os_event}' 在 Os 模块中未定义",
                                container_path=m_path,
                                parameter_name=ev_ref_param,
                                workbench_tab=2,
                                suggested_fix=f"在 Os 模块补充对应 OsEvent 或修正 {ev_ref_param}",
                                solving_action_id="goto_tab",
                                solving_action_label="⚡ 前往 Task 调度映射",
                            )
                        )
                elif is_extended:
                    diags.append(
                        RteSchmDiagnostic(
                            severity="warning",
                            code="EXTENDED_TASK_MISSING_EVENT",
                            message=f"{kind_label} 事件 {r.module_name}.{r.event_name} 映射到 EXTENDED 任务 '{task_name}'，但缺少 {ev_ref_param}",
                            container_path=m_path,
                            parameter_name=ev_ref_param,
                            workbench_tab=2,
                            suggested_fix="为该映射绑定 OsEvent（面向 WaitEvent 调度生成）",
                            solving_action_id="goto_tab",
                            solving_action_label="⚡ 前往 Task 调度映射",
                        )
                    )

        activations = self.list_os_activations()
        activated_tasks: Set[str] = set()
        for act in activations:
            target_tasks = act.resolved_task_names or ((act.task_name,) if act.task_name else ())
            if act.alarm_name or act.schedule_table_name:
                activated_tasks.update(target_tasks)

            if not act.alarm_name and not act.schedule_table_name:
                diags.append(
                    RteSchmDiagnostic(
                        severity="warning",
                        code="ACTIVATION_MISSING_SOURCE",
                        message=f"RteUsedOsActivation '{act.name}' 未关联 RteActivationOsAlarmRef 或 RteActivationOsSchTblRef",
                        container_path=act.container_path,
                        parameter_name="RteActivationOsAlarmRef",
                        workbench_tab=2,
                        suggested_fix="在 RteOsInteraction 中补充关联 OsAlarm 或 OsScheduleTable",
                        solving_action_id="goto_tab",
                        solving_action_label="⚡ 前往 Task 调度映射",
                    )
                )

            if os_loaded:
                if act.task_name and (act.task_name not in task_map or task_map[act.task_name].missing_in_os):
                    diags.append(
                        RteSchmDiagnostic(
                            severity="warning",
                            code="DANGLING_OS_ACTIVATION",
                            message=f"RteUsedOsActivation '{act.name}' 引用的 OsTask '{act.task_name}' 在 Os 模块中未定义",
                            container_path=act.container_path,
                            parameter_name="RteActivationOsTaskRef",
                            workbench_tab=2,
                            suggested_fix="核对 Os 模块中的 OsTask 名称并更新 RteActivationOsTaskRef",
                            solving_action_id="goto_tab",
                            solving_action_label="⚡ 前往 Task 调度映射",
                        )
                    )
                if act.alarm_name and act.alarm_name not in os_alarms:
                    diags.append(
                        RteSchmDiagnostic(
                            severity="warning",
                            code="DANGLING_OS_ACTIVATION",
                            message=f"RteUsedOsActivation '{act.name}' 引用的 OsAlarm '{act.alarm_name}' 在 Os 模块中未定义",
                            container_path=act.container_path,
                            parameter_name="RteActivationOsAlarmRef",
                            workbench_tab=2,
                            suggested_fix="核对 Os 模块中的 OsAlarm 名称并更新 RteActivationOsAlarmRef",
                            solving_action_id="goto_tab",
                            solving_action_label="⚡ 前往 Task 调度映射",
                        )
                    )
                if act.schedule_table_name and act.schedule_table_name not in os_schtbls:
                    diags.append(
                        RteSchmDiagnostic(
                            severity="warning",
                            code="DANGLING_OS_ACTIVATION",
                            message=f"RteUsedOsActivation '{act.name}' 引用的 OsScheduleTable '{act.schedule_table_name}' 在 Os 模块中未定义",
                            container_path=act.container_path,
                            parameter_name="RteActivationOsSchTblRef",
                            workbench_tab=2,
                            suggested_fix="核对 Os 模块中的 OsScheduleTable 名称并更新 RteActivationOsSchTblRef",
                            solving_action_id="goto_tab",
                            solving_action_label="⚡ 前往 Task 调度映射",
                        )
                    )

            if act.expected_tick_duration is not None and act.expected_tick_duration > 0:
                for target_task in target_tasks:
                    task_bsw = [r for r in mapped_by_task.get(target_task, []) if not r.is_swc]
                    tick_periods = sorted({
                        round(float(r.period_sec), 9)
                        for r in task_bsw
                        if r.period_sec is not None and r.period_sec > 0
                    })
                    for p in tick_periods:
                        ratio = p / act.expected_tick_duration
                        if p < act.expected_tick_duration - 1e-6 or abs(ratio - round(ratio)) > 1e-3:
                            diags.append(
                                RteSchmDiagnostic(
                                    severity="warning",
                                    code="ACTIVATION_PERIOD_MISMATCH",
                                    message=(
                                        f"RteUsedOsActivation '{act.name}' 的期望周期 "
                                        f"{format_period_label(act.expected_tick_duration)} 与任务 '{target_task}' "
                                        f"下事件周期 {format_period_label(p)} 不成整数倍关系"
                                    ),
                                    container_path=act.container_path,
                                    parameter_name="RteExpectedTickDuration",
                                    workbench_tab=2,
                                    suggested_fix="调整 RteExpectedTickDuration 或将不匹配周期的事件迁移至对应 Task",
                                    solving_action_id="goto_tab",
                                    solving_action_label="⚡ 前往 Task 调度映射",
                                )
                            )

        if os_loaded:
            for task_name, rows in mapped_by_task.items():
                task_info = task_map.get(task_name)
                if task_info is None or task_info.missing_in_os:
                    continue
                periodic_bsw = [
                    r
                    for r in rows
                    if (not r.is_swc) and r.period_sec is not None and r.period_sec > 0
                ]
                if not periodic_bsw:
                    continue
                covered = (task_name in activated_tasks) or all(
                    r.used_os_alarm or r.used_os_schtbl_ep for r in periodic_bsw
                )
                if not covered:
                    periods_str = ", ".join(
                        sorted({format_period_label(r.period_sec) for r in periodic_bsw})
                    )
                    if getattr(task_info, "is_init", False):
                        diags.append(
                            RteSchmDiagnostic(
                                severity="warning",
                                code="PERIODIC_EVENT_ON_INIT_TASK",
                                message=(
                                    f"初始化/自启动任务 '{task_name}' 挂载了定时 BSW 事件（{periods_str}），"
                                    "该任务仅在启动时运行一次，无法周期调度"
                                ),
                                container_path=f"/Rte/{periodic_bsw[0].instance_name}/{periodic_bsw[0].mapping_name}",
                                parameter_name="RteBswMappedToTaskRef",
                                workbench_tab=2,
                                suggested_fix=f"将定时事件从 '{task_name}' 迁移至对应的周期 OsTask（不要为初始化任务配置周期 Alarm）",
                                solving_action_id="goto_tab",
                                solving_action_label="⚡ 前往 Task 调度映射",
                            )
                        )
                    else:
                        diags.append(
                            RteSchmDiagnostic(
                                severity="warning",
                                code="TASK_MISSING_ACTIVATION",
                                message=(
                                    f"周期任务 '{task_name}' 挂载了定时 BSW 事件（{periods_str}），"
                                    "但未在 RteOsInteraction/RteUsedOsActivation 中配置 OsAlarm 或 OsScheduleTable 激活源"
                                ),
                                container_path=f"/Rte/{periodic_bsw[0].instance_name}/{periodic_bsw[0].mapping_name}",
                                parameter_name=None,
                                workbench_tab=2,
                                suggested_fix="在 RteOsInteraction/RteUsedOsActivation 中为该任务关联 OsAlarm 或 OsScheduleTable",
                                solving_action_id="goto_tab",
                                solving_action_label="⚡ 前往 Task 调度映射",
                            )
                        )

        # Tab 1 (index 0): Unregistered SWC prototypes discovered from Composition
        unreg_swcs = self.discover_unregistered_swc_prototypes()
        for proto_name, proto_path, swc_type_name in unreg_swcs:
            diags.append(
                RteSchmDiagnostic(
                    severity="info",
                    code="SWC_UNREGISTERED_PROTOTYPE",
                    message=f"Composition 中发现未登记的 SWC 原型 '{proto_name}' ({swc_type_name})",
                    container_path=proto_path or "/Rte",
                    parameter_name="RteSoftwareComponentInstanceRef",
                    workbench_tab=0,
                    suggested_fix="在页签 1「ECU 软件组件」点击「从 Composition 自动发现并登记 SWC」",
                    solving_action_id="discover_swc_instances",
                    solving_action_label="⚡ 自动登记 SWC 实例",
                )
            )

        # Tab 4 (index 3): SWC Data Mapping & Service Port diagnostics (when SWCs or overlays exist)
        has_swc_ctx = bool(self._swc_index()) or bool(getattr(self.project, "rte_data_mappings", None)) or bool(
            getattr(self.project, "rte_service_connectors", None)
        )
        if has_swc_ctx:
            data_rows = self.list_data_mapping_rows()
            matches = self._signal_candidates(data_rows)
            for dm in data_rows:
                if dm.status == "direction_mismatch":
                    diags.append(
                        RteSchmDiagnostic(
                            severity="error",
                            code="DATA_MAPPING_DIRECTION_MISMATCH",
                            message=f"SWC 端口 {dm.component_name}.{dm.port_name} ({dm.direction}) 与 ComSignal '{dm.com_signal_name}' ({dm.com_signal_direction}) 收发方向不一致",
                            container_path=f"/Rte/{dm.component_name}",
                            workbench_tab=3,
                            suggested_fix="在 RTE 工作台页签 4「批量映射与连接助手」重新绑定方向匹配的 ComSignal",
                            solving_action_id="goto_tab",
                            solving_action_label="前往数据映射检查",
                            target_key=dm.target_key,
                        )
                    )
                    continue
                if dm.status not in ("unmapped", "broken_com"):
                    continue
                broken = dm.status == "broken_com"
                candidates = matches.get(dm.target_key, ())
                auto = len(candidates) == 1
                if auto:
                    hint = f"将此数据元素绑定到 {next(iter(candidates))}"
                elif dm.target_key not in matches:
                    hint = "该端口含多个数据元素，绑定会影响整个端口，请手动确认映射"
                else:
                    reason = "有多个匹配的 ComSignal" if candidates else "未找到同名且方向兼容的 ComSignal"
                    hint = f"{reason}，请手动选择信号或在端口与服务连接助手中配置 SWC 连接"
                diags.append(
                    RteSchmDiagnostic(
                        severity="error" if broken else "info",
                        code="DATA_MAPPING_BROKEN_COM_SIGNAL" if broken else "SWC_PORT_UNMAPPED_COM",
                        message=(
                            f"SWC 数据端口 {dm.component_name}.{dm.port_name} 引用的 ComSignal '{dm.com_signal_name or dm.system_signal_name}' 不存在或未绑定"
                            if broken else
                            f"SWC SR 端口 {dm.component_name}.{dm.port_name} ({dm.direction}) 尚未映射到 ComSignal 或 SWC 连接"
                        ),
                        container_path=f"/Rte/{dm.component_name}",
                        workbench_tab=3,
                        suggested_fix=hint,
                        solving_action_id="auto_match_data_mapping" if auto else "goto_tab",
                        solving_action_label="⚡ 自动匹配 ComSignal" if auto else "前往数据映射",
                        target_key=dm.target_key,
                    )
                )

            for sp in self.list_service_port_rows():
                broken = sp.status == "broken"
                if not broken and not (sp.status == "unconnected" and (sp.is_service or sp.interface_kind in ("CS", "MODE"))):
                    continue
                providers = self._provider_candidates(sp)
                auto = len(providers) == 1
                if auto:
                    hint = f"将此端口连接到 {providers[0][0]}.{providers[0][1]}"
                else:
                    hint = "有多个兼容的提供方端口，请手动选择" if providers else "未找到兼容的提供方端口，请检查 SWC 输入和接口定义"
                diags.append(
                    RteSchmDiagnostic(
                        severity="error" if broken else "warning",
                        code="SERVICE_CONNECTOR_BROKEN" if broken else "SERVICE_PORT_UNCONNECTED",
                        message=(
                            f"端口连接 {sp.requester_component}.{sp.requester_port} -> {sp.provider_component}.{sp.provider_port} 无效或接口类型不匹配"
                            if broken else
                            f"{'服务' if sp.is_service else ''}请求端口 {sp.requester_component}.{sp.requester_port} ({sp.interface_name}) 尚未连接到提供方端口"
                        ),
                        container_path=f"/Rte/{sp.requester_component}",
                        workbench_tab=3,
                        suggested_fix=hint,
                        solving_action_id="auto_connect_services" if auto else "goto_tab",
                        solving_action_label="⚡ 自动连接服务端口" if auto else "前往服务连接",
                        target_key=sp.target_key,
                    )
                )

        # SWC input degradation, invalid queued length, and DRE mapping warnings
        try:
            _model, _report = RteModelExtractor.extract(self.project)
        except Exception:  # diagnostics must never break validation
            _report = None
        for code, message in (_report.swc_input_warnings if _report is not None else []):
            if code == "QUEUED_SR_INVALID_LENGTH":
                severity = "error"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "将发送端/接收端端口 ComSpec 的 QUEUE-LENGTH 设为大于 0 的整数"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 前往数据映射检查"
            elif code == "DRE_INVALID_TASK":
                severity = "warning"
                workbench_tab = 2
                parameter_name = "RteMappedToTaskRef"
                suggested_fix = "在 RTE 工作台页签 3 为事件触发的 Runnable 绑定有效的 OS Task"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 前往 Task 调度映射"
            elif code in ("SWC_SYSTEM_MISSING", "SWC_SYSTEM_DIR_MISSING"):
                severity = "warning"
                workbench_tab = 4
                parameter_name = "RteSoftwareComponentInstanceRef"
                suggested_fix = "检查工程 system/ 目录及 *.arxml 文件后点击「重新扫描输入」"
                solving_action_id = "rescan_inputs"
                solving_action_label = "⚡ 重新扫描输入文件"
            elif code in ("RTE_IOC_CHANNEL_MISSING_IN_OS", "RTE_IOC_APP_MISMATCH", "RTE_IOC_QUEUE_LENGTH_MISMATCH"):
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "将 RTE 跨分区 IOC 通道同步至 Os/OsIoc 配置"
                solving_action_id = "sync_ioc_to_os"
                solving_action_label = "⚡ 同步 IOC 通道到 Os 配置"
            elif code == "RTE_SG_ARRAY_API_DISABLED":
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "在 Com 模块启用 ComEnableSignalGroupArrayApi 及对应 ComSignalGroupArrayAccess"
                solving_action_id = "sync_com_sg_array_api"
                solving_action_label = "⚡ 启用 Com SignalGroup Array API"
            elif code == "RTE_SG_MEMBER_UNMAPPED":
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "补全 SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING <TYPE-MAPPING> 或 ComGroupSignal 映射"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 前往数据映射检查"
            elif code == "RTE_XFRM_MAPPING_MISSING":
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "在 ComXf / E2EXf 中补充对应的 XfrmImplementationMapping 容器与 BswModuleEntry"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查 Transformer 映射"
            elif code == "RTE_LDCOM_CALLBACK_MISMATCH":
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "将 LdComIPdu 回调函数名设置为以 'Rte_LdComCbk' 开头的标准名称"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查 LdCom 回调配置"
            elif code == "RTE_MULTI_INST_NOT_SUPPORTED":
                severity = "error"
                workbench_tab = 0
                parameter_name = None
                suggested_fix = "在 SWC-INTERNAL-BEHAVIOR 中将 SUPPORTS-MULTIPLE-INSTANTIATION 设为 true，或移除多余实例"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查多实例 SWC"
            elif code == "RTE_MULTI_INST_CONCURRENCY_WARN":
                severity = "warning"
                workbench_tab = 2
                parameter_name = None
                suggested_fix = "确认跨核/多任务执行的可重入性，并在 SWC 描述中启用 CAN-BE-INVOKED-CONCURRENTLY"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查 Task 调度与并发"
            elif code == "RTE_PB_NO_VARIANTS_CONFIGURED":
                severity = "error"
                workbench_tab = 4
                parameter_name = "RtePostBuildUsedPredefinedVariant"
                suggested_fix = "在 RtePostBuildVariantConfiguration 中选择至少 2 个 PredefinedVariant 或添加 PB 变体覆盖层"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 配置 Post-Build 变体"
            elif code == "RTE_PB_VARIANT_UNRESOLVED":
                severity = "warning"
                workbench_tab = 4
                parameter_name = "RtePostBuildUsedPredefinedVariant"
                suggested_fix = "确认 RtePostBuildUsedPredefinedVariant 指向 system/ 中存在的 PREDEFINED-VARIANT 路径"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查 PredefinedVariant 引用"
            elif code == "RTE_PB_SINGLE_VARIANT_WARN":
                severity = "warning"
                workbench_tab = 4
                parameter_name = "RtePostBuildUsedPredefinedVariant"
                suggested_fix = "建议配置至少 2 个可选 PredefinedVariant 以发挥 Post-Build Selectable 切换能力"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 管理 Post-Build 变体"
            elif code == "RTE_PB_QUEUED_MISMATCH":
                severity = "warning"
                workbench_tab = 3
                parameter_name = None
                suggested_fix = "统一同一 SWC 端口在各 PB 变体中的 QUEUED / NONQUEUED 通信语义"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 检查变体端口队列配置"
            else:
                severity = "warning"
                workbench_tab = 0
                parameter_name = "RteSoftwareComponentInstanceRef"
                suggested_fix = "检查工程 system/ 目录及 RteSoftwareComponentInstanceRef 引用"
                solving_action_id = "goto_tab"
                solving_action_label = "⚡ 前往 SWC 检查引用"
            diags.append(
                RteSchmDiagnostic(
                    severity=severity,
                    code=code,
                    message=message,
                    container_path="/Rte",
                    parameter_name=parameter_name,
                    workbench_tab=workbench_tab,
                    suggested_fix=suggested_fix,
                    solving_action_id=solving_action_id,
                    solving_action_label=solving_action_label,
                )
            )

        return diags

    def preview_solving_action(
        self,
        action_id: str,
        diag: Optional[RteSchmDiagnostic] = None,
        *,
        target_keys: Optional[Set[Tuple[str, ...]]] = None,
        max_items: int = 15,
    ) -> List[str]:
        """Compute read-only concrete change lines for ``action_id`` before applying it."""
        if target_keys is None and getattr(diag, "target_key", None) is not None:
            target_keys = {diag.target_key}

        def _cap(lines: List[str]) -> List[str]:
            if len(lines) <= max_items:
                return lines
            extra = len(lines) - max_items
            return lines[:max_items] + [f"• …… 以及另外 {extra} 项变更"]

        if action_id == "clean_unloaded_bsw":
            unloaded = [r.instance_name for r in self.list_bsw_instance_rows() if r.status == "unloaded"]
            if not unloaded:
                return ["• 当前未发现可清理的未加载 BSW 实例（执行后不会修改配置）"]
            return _cap([f"• 删除未加载的 RteBswModuleInstance：{name}" for name in unloaded])

        if action_id == "sync_missing_ea":
            missing = [r for r in self.list_exclusive_area_rows() if not r.configured]
            if not missing:
                return ["• 当前无缺失的 BSW ExclusiveArea（执行后不会修改配置）"]
            return _cap([
                f"• 新增 RteBswExclusiveAreaImpl：{r.instance_name}/{r.ea_name}（默认机制：ALL_INTERRUPT_BLOCKING）"
                for r in missing
            ])

        if action_id == "discover_swc_instances":
            missing = self.discover_unregistered_swc_prototypes()
            if not missing:
                return ["• 当前无未登记的 Composition SWC 原型（执行后不会修改配置）"]
            return _cap([
                f"• 新增 RteSwComponentInstance：{proto_name}（原型路径：{proto_path}，类型：{tname or '未知'}）"
                for proto_name, proto_path, tname in missing
            ])

        if action_id == "auto_match_data_mapping":
            rows = self.list_data_mapping_rows()
            matches = self._signal_candidates(rows)
            lines: List[str] = []
            for r in rows:
                if target_keys is not None and r.target_key not in target_keys:
                    continue
                candidates = matches.get(r.target_key, ())
                if len(candidates) == 1:
                    (chosen,) = candidates
                    elem = f".{r.data_element_name}" if r.data_element_name else ""
                    lines.append(
                        f"• 映射数据端口：{r.component_name}.{r.port_name}{elem} ({r.direction}) → ComSignal: {chosen}"
                    )
            if not lines:
                return ["• 当前未找到可唯一匹配的 ComSignal（执行后不会修改配置）"]
            return _cap(lines)

        if action_id == "auto_connect_services":
            rows = self.list_service_port_rows()
            lines = []
            for r in rows:
                if r.status not in ("unconnected", "broken"):
                    continue
                if target_keys is not None and r.target_key not in target_keys:
                    continue
                candidates = self._provider_candidates(r)
                if len(candidates) == 1:
                    chosen = candidates[0]
                    prov_comp, prov_port = chosen[0], chosen[1]
                    lines.append(
                        f"• 连接服务端口：{r.requester_component}.{r.requester_port} → {prov_comp}.{prov_port}"
                    )
            if not lines:
                return ["• 当前未找到可唯一匹配的兼容提供方端口（执行后不会修改配置）"]
            return _cap(lines)

        if action_id == "sync_ioc_to_os":
            os_mgr = self._managers().get("Os")
            os_cfg = getattr(os_mgr, "configuration", None) if os_mgr is not None else None
            if os_cfg is None:
                return ["• 未加载 Os 模块配置，无法同步 IOC 通道"]
            model, _ = RteModelExtractor.extract(
                self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
            )
            channels = list(getattr(model, "ioc_channels", []) or []) if model is not None else []
            lines = []
            for ch in channels:
                if ch.matched_os_ioc_name is None:
                    lines.append(f"• 新增 Os/OsIoc/OsIocCommunication：{ch.channel_name}")
                elif ch.os_ioc_app_mismatch or ch.os_ioc_queue_mismatch:
                    reasons = []
                    if ch.os_ioc_app_mismatch:
                        reasons.append("收发 OsApplication 映射")
                    if ch.os_ioc_queue_mismatch:
                        reasons.append("队列长度")
                    lines.append(
                        f"• 更新 Os/OsIoc/OsIocCommunication：{ch.matched_os_ioc_name}（对齐{'、'.join(reasons)}）"
                    )
            if not lines:
                return ["• 当前所有 IOC 通道已与 Os 配置一致（执行后不会修改配置）"]
            return _cap(lines)

        if action_id == "sync_com_sg_array_api":
            com_mgr = self._managers().get("Com")
            com_cfg = getattr(com_mgr, "configuration", None) if com_mgr is not None else None
            if com_cfg is None:
                return ["• 未加载 Com 模块配置，无法同步 SignalGroup Array API"]
            model, _ = RteModelExtractor.extract(
                self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
            )
            if model is None:
                return ["• 无法提取 RTE 模型，暂无法预览 Com 变更"]
            needed_sgs: Set[str] = {
                ep.com_signal_name
                for swc in model.swc_components
                for ep in list(swc.reads) + list(swc.writes)
                if ep.binding_kind == "COM_SIGNAL_GROUP" and ep.com_sg_array_access and ep.com_signal_name
            }
            if not needed_sgs:
                return ["• 当前无需开启 Com SignalGroup Array API（执行后不会修改配置）"]
            lines = []
            has_general = False

            def _scan(c: EcucContainerValue) -> None:
                nonlocal has_general
                leaf = _ar_leaf(getattr(c, "definition_ref", None))
                if leaf == "ComGeneral":
                    has_general = True
                    cur_p = c.parameter_values.get("ComEnableSignalGroupArrayApi")
                    if cur_p is None or not _as_bool(cur_p.value, False):
                        old_v = "未配置" if cur_p is None else str(cur_p.value)
                        lines.append(f"• Com/ComGeneral/ComEnableSignalGroupArrayApi：{old_v} → True")
                elif leaf == "ComSignalGroup" and c.short_name in needed_sgs:
                    cur_p = c.parameter_values.get("ComSignalGroupArrayAccess")
                    if cur_p is None or not _as_bool(cur_p.value, False):
                        old_v = "未配置" if cur_p is None else str(cur_p.value)
                        lines.append(f"• Com/ComSignalGroup/{c.short_name}/ComSignalGroupArrayAccess：{old_v} → True")
                for sub in getattr(c, "sub_containers", []) or []:
                    _scan(sub)

            for top in getattr(com_cfg, "containers", []) or []:
                _scan(top)
            if not has_general:
                lines.insert(0, "• 新增 Com/ComGeneral 并设置 ComEnableSignalGroupArrayApi = True")
            if not lines:
                return ["• Com SignalGroup Array API 开关已全部启用（执行后不会修改配置）"]
            return _cap(lines)

        return []

    def apply_solving_action(
        self,
        action_id: str,
        diag: Optional[RteSchmDiagnostic] = None,
        *,
        target_keys: Optional[Set[Tuple[str, ...]]] = None,
    ) -> Tuple[bool, str]:
        """Execute a structured ``solving_action_id`` and return ``(mutated, detail_message)``."""
        if target_keys is None and getattr(diag, "target_key", None) is not None:
            target_keys = {diag.target_key}
        if action_id == "clean_unloaded_bsw":
            summary = self.sync_bsw_instances(remove_unloaded=True, sync_exclusive_areas=False)
            return summary.removed_instances > 0, f"已清理 {summary.removed_instances} 个未加载 BSW 实例"
        if action_id == "sync_missing_ea":
            created, locked = self._sync_missing_exclusive_areas_detailed()
            msg = f"已同步 {created} 项缺失临界区"
            if locked:
                msg += f"（跳过 {len(locked)} 项 Pre 锁保护项）"
            return created > 0, msg
        if action_id == "auto_match_data_mapping":
            matched = self.auto_match_data_mappings(target_keys)
            if not matched:
                return False, "未找到待修复且能唯一匹配 ComSignal 的数据元素，请检查数据映射"
            return True, f"已自动匹配 {matched} 个数据元素到 ComSignal"
        if action_id == "auto_connect_services":
            connected = self.auto_connect_service_ports(target_keys)
            if not connected:
                return False, "未找到待修复且能唯一匹配提供方的端口，请检查服务连接"
            return True, f"已自动连接 {connected} 个服务/端口"
        if action_id == "discover_swc_instances":
            added = self.sync_swc_instances_from_composition()
            return added > 0, f"已从 Composition 自动登记 {added} 个 SWC 实例"
        if action_id == "sync_ioc_to_os":
            synced = self.sync_ioc_channels_to_os()
            return synced > 0, f"已同步 {synced} 个 IOC 通道到 Os 配置"
        if action_id == "sync_com_sg_array_api":
            updated = self.sync_com_signal_group_array_access()
            return updated > 0, f"已同步 {updated} 项 Com SignalGroup Array API 配置"
        if action_id == "rescan_inputs":
            self.reload_ib_index()
            self.reload_swc_index()
            status = self.get_system_input_status()
            return False, f"已重新扫描输入（{status.arxml_file_count} 个 ARXML，{status.swc_prototype_count} 个 SWC 原型）"
        if action_id == "goto_tab":
            msg = diag.suggested_fix if diag and diag.suggested_fix else "已定位到对应配置页签"
            return False, msg
        return False, f"未知修复动作: {action_id}"

    # ------------------------------------------------------------------
    # Tab 4: Global RteGeneration Settings, Live Preview & Generation
    # ------------------------------------------------------------------

    def read_rte_generation_settings(self) -> RteGenerationSettings:
        """Read ``RteGeneration`` and ``RteBswGeneral`` parameter values."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return RteGenerationSettings()

        gen_c: Optional[EcucContainerValue] = None
        bsw_gen_c: Optional[EcucContainerValue] = None
        for c in getattr(rte_cfg, "containers", []) or []:
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "RteGeneration" and gen_c is None:
                gen_c = c
            elif leaf == "RteBswGeneral" and bsw_gen_c is None:
                bsw_gen_c = c

        def _bool_p(c: Optional[EcucContainerValue], key: str, default: bool = False) -> bool:
            if c is None or key not in c.parameter_values:
                return default
            return _as_bool(c.parameter_values[key].value, default)

        def _str_p(c: Optional[EcucContainerValue], key: str, default: str) -> str:
            if c is None or key not in c.parameter_values or c.parameter_values[key].value is None:
                return default
            text = str(c.parameter_values[key].value).strip()
            return text or default

        return RteGenerationSettings(
            enable_multi_core=_bool_p(gen_c, "RteEnableMultiCore", False),
            enable_memory_protection=_bool_p(gen_c, "RteEnableMemoryProtection", False),
            dev_error_detect=_bool_p(gen_c, "RteDevErrorDetect", False),
            dev_error_detect_uninit=_bool_p(gen_c, "RteDevErrorDetectUninit", False),
            disable_rte_init_memory=_bool_p(gen_c, "RteDisableRteInitMemory", False),
            vfb_trace_enabled=_bool_p(gen_c, "RteVfbTraceEnabled", False),
            schm_version_info_api=_bool_p(bsw_gen_c, "RteSchMVersionInfoApi", False),
            generation_mode=_str_p(gen_c, "RteGenerationMode", "COMPATIBILITY_MODE"),
            optimization_mode=_str_p(gen_c, "RteOptimizationMode", "RUNTIME"),
            enforce_ioc=_bool_p(gen_c, "RteEnforceIoc", False),
            enforce_queued_ioc=_bool_p(gen_c, "RteEnforceQueuedIoc", False),
            ioc_return_value=_str_p(gen_c, "RteIocInteractionReturnValue", "RTE_IOC"),
        )

    def update_rte_generation_settings(self, settings: RteGenerationSettings) -> None:
        """Persist ``RteGenerationSettings`` into ``RteGeneration`` and ``RteBswGeneral``."""
        gen_c = self._find_or_create_top_container("RteGeneration", "RteGeneration")
        bsw_gen_c = self._find_or_create_top_container("RteBswGeneral", "RteBswGeneral")

        self._set_param(gen_c, "RteEnableMultiCore", bool(settings.enable_multi_core), "ECUC-BOOLEAN-PARAM-DEF")
        self._set_param(
            gen_c,
            "RteEnableMemoryProtection",
            bool(settings.enable_memory_protection),
            "ECUC-BOOLEAN-PARAM-DEF",
        )
        self._set_param(gen_c, "RteDevErrorDetect", bool(settings.dev_error_detect), "ECUC-BOOLEAN-PARAM-DEF")
        self._set_param(
            gen_c,
            "RteDevErrorDetectUninit",
            bool(settings.dev_error_detect_uninit),
            "ECUC-BOOLEAN-PARAM-DEF",
        )
        self._set_param(
            gen_c,
            "RteDisableRteInitMemory",
            bool(settings.disable_rte_init_memory),
            "ECUC-BOOLEAN-PARAM-DEF",
        )
        self._set_param(gen_c, "RteVfbTraceEnabled", bool(settings.vfb_trace_enabled), "ECUC-BOOLEAN-PARAM-DEF")
        self._set_param(
            gen_c,
            "RteGenerationMode",
            settings.generation_mode or "COMPATIBILITY_MODE",
            "ECUC-ENUMERATION-PARAM-DEF",
        )
        self._set_param(
            gen_c,
            "RteOptimizationMode",
            settings.optimization_mode or "RUNTIME",
            "ECUC-ENUMERATION-PARAM-DEF",
        )
        self._set_param(gen_c, "RteEnforceIoc", bool(settings.enforce_ioc), "ECUC-BOOLEAN-PARAM-DEF")
        self._set_param(gen_c, "RteEnforceQueuedIoc", bool(settings.enforce_queued_ioc), "ECUC-BOOLEAN-PARAM-DEF")
        self._set_param(
            gen_c,
            "RteIocInteractionReturnValue",
            (settings.ioc_return_value or "RTE_IOC").strip().upper(),
            "ECUC-ENUMERATION-PARAM-DEF",
        )
        self._set_param(
            bsw_gen_c,
            "RteSchMVersionInfoApi",
            bool(settings.schm_version_info_api),
            "ECUC-BOOLEAN-PARAM-DEF",
        )

    def list_ioc_channels(self) -> List[RteIocChannelModel]:
        """Return cross-partition S/R IOC channels resolved from the current project."""
        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None:
            return []
        return list(getattr(model, "ioc_channels", []) or [])

    def sync_ioc_channels_to_os(self, *, update_existing: bool = True) -> int:
        """Create or update ``Os/OsIoc/OsIocCommunication`` entries for RTE IOC channels."""
        os_mgr = self._managers().get("Os")
        os_cfg = getattr(os_mgr, "configuration", None) if os_mgr is not None else None
        if os_cfg is None:
            return 0

        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        channels = list(getattr(model, "ioc_channels", []) or []) if model is not None else []
        if not channels:
            return 0

        os_def = (getattr(os_cfg, "definition_ref", None) or "/MICROSAR/Os").rstrip("/")
        os_ioc_c: Optional[EcucContainerValue] = None
        for top in getattr(os_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) == "OsIoc" or top.short_name == "OsIoc":
                os_ioc_c = top
                break
        if os_ioc_c is None:
            os_ioc_c = EcucContainerValue(
                short_name="OsIoc",
                definition_ref=f"{os_def}/OsIoc",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            os_cfg.add_container(os_ioc_c)

        def _remove_existing_comm(target_name: str) -> None:
            def _prune(subs: List[EcucContainerValue]) -> None:
                for item in list(subs):
                    if _ar_leaf(getattr(item, "definition_ref", None)) == "OsIocCommunication" and item.short_name == target_name:
                        if hasattr(self.project, "unregister_container_references"):
                            self.project.unregister_container_references(item)
                        if hasattr(os_cfg, "_unregister_instance"):
                            os_cfg._unregister_instance(item)
                        subs.remove(item)
                    else:
                        _prune(getattr(item, "sub_containers", []) or [])

            _prune(getattr(os_cfg, "containers", []) or [])

        changed = 0
        for ch in channels:
            needs_sync = ch.matched_os_ioc_name is None or (
                update_existing and (ch.os_ioc_app_mismatch or ch.os_ioc_queue_mismatch)
            )
            if not needs_sync:
                continue

            target_name = ch.matched_os_ioc_name or ch.channel_name
            _remove_existing_comm(target_name)

            comm_def = f"{os_def}/OsIoc/OsIocCommunication"
            comm_c = EcucContainerValue(
                short_name=target_name,
                definition_ref=comm_def,
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            if ch.is_queued:
                comm_c.set_parameter_value("OsIocBufferLength", int(ch.queue_length), f"{comm_def}/OsIocBufferLength")
                comm_c.parameter_values["OsIocBufferLength"].dest_type = "ECUC-INTEGER-PARAM-DEF"
            else:
                comm_c.set_parameter_value("OsIocBufferLength", 0, f"{comm_def}/OsIocBufferLength")
                comm_c.parameter_values["OsIocBufferLength"].dest_type = "ECUC-INTEGER-PARAM-DEF"

            data_def = f"{comm_def}/OsIocDataProperties"
            data_c = EcucContainerValue(
                short_name="OsIocDataProperties_0",
                definition_ref=data_def,
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            data_c.set_parameter_value("OsIocDataPropertyIndex", 0, f"{data_def}/OsIocDataPropertyIndex")
            data_c.parameter_values["OsIocDataPropertyIndex"].dest_type = "ECUC-INTEGER-PARAM-DEF"
            data_c.set_parameter_value("OsIocDataType", ch.c_type, f"{data_def}/OsIocDataType")
            data_c.parameter_values["OsIocDataType"].dest_type = "ECUC-STRING-PARAM-DEF"
            data_c.set_parameter_value("OsIocInitValue", ch.init_value, f"{data_def}/OsIocInitValue")
            data_c.parameter_values["OsIocInitValue"].dest_type = "ECUC-STRING-PARAM-DEF"
            data_c.set_parameter_value("OsIocDataTypeIsAtomic", not ch.is_composite, f"{data_def}/OsIocDataTypeIsAtomic")
            data_c.parameter_values["OsIocDataTypeIsAtomic"].dest_type = "ECUC-BOOLEAN-PARAM-DEF"
            if ch.data_type_ar_path:
                data_c.set_reference_value(
                    "OsIocDataTypeRef",
                    ch.data_type_ar_path,
                    f"{data_def}/OsIocDataTypeRef",
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="IMPLEMENTATION-DATA-TYPE",
                )
            comm_c.add_sub_container(data_c)

            snd_def = f"{comm_def}/OsIocSenderProperties"
            for _comp, _port, sender_app, sid in ch.sender_endpoints:
                snd_name = f"OsIocSenderProperties_{sid}" if ch.is_n_to_1 else "OsIocSenderProperties"
                snd_c = EcucContainerValue(
                    short_name=snd_name,
                    definition_ref=snd_def,
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                snd_c.set_reference_value(
                    "OsIocSendingOsApplicationRef",
                    self._module_ref_prefix("Os", sender_app),
                    f"{snd_def}/OsIocSendingOsApplicationRef",
                    dest_type="ECUC-REFERENCE-DEF",
                    value_ref_dest="ECUC-CONTAINER-VALUE",
                )
                if ch.is_n_to_1:
                    snd_c.set_parameter_value("OsIocSenderId", int(sid), f"{snd_def}/OsIocSenderId")
                    snd_c.parameter_values["OsIocSenderId"].dest_type = "ECUC-INTEGER-PARAM-DEF"
                comm_c.add_sub_container(snd_c)

            rcv_def = f"{comm_def}/OsIocReceiverProperties"
            rcv_c = EcucContainerValue(
                short_name="OsIocReceiverProperties",
                definition_ref=rcv_def,
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            rcv_c.set_reference_value(
                "OsIocReceivingOsApplicationRef",
                self._module_ref_prefix("Os", ch.receiver_os_app),
                f"{rcv_def}/OsIocReceivingOsApplicationRef",
                dest_type="ECUC-REFERENCE-DEF",
                value_ref_dest="ECUC-CONTAINER-VALUE",
            )
            comm_c.add_sub_container(rcv_c)

            os_ioc_c.add_sub_container(comm_c)
            if hasattr(os_cfg, "_register_instance"):
                os_cfg._register_instance(comm_c)
            changed += 1

        if changed > 0:
            os_cfg.is_modified = True
            if self.project is not None and hasattr(self.project, "is_modified"):
                self.project.is_modified = True
            resolve_fn = getattr(self.project, "resolve_all_references", None)
            if callable(resolve_fn):
                resolve_fn(force=True)
            build_fn = getattr(self.project, "build_reverse_reference_index", None)
            if callable(build_fn):
                build_fn()

        return changed

    def list_transformer_chains(self) -> List[Dict[str, Any]]:
        """Return extracted endpoints that configure AUTOSAR DATA-TRANSFORMATION / Xfrm chains."""
        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None:
            return []
        rows: List[Dict[str, Any]] = []
        for swc in model.swc_components:
            for ep in list(swc.writes) + list(swc.reads):
                chain = list(getattr(ep, "transformer_chain", []) or [])
                if not chain:
                    continue
                target_name = ep.com_signal_name or ep.ldcom_pdu_name
                rows.append({
                    "component": ep.component_name,
                    "port": ep.port_name,
                    "data_element": ep.data_element_name,
                    "direction": ep.direction,
                    "binding_kind": ep.binding_kind,
                    "target_name": target_name,
                    "buffer_size": ep.transformer_buffer_size,
                    "execute_despite_data_unavailability": ep.execute_despite_data_unavailability,
                    "steps": [
                        {
                            "short_name": st.short_name,
                            "module_prefix": st.module_prefix,
                            "transformer_class": st.transformer_class,
                            "in_place": st.in_place,
                            "tx_function": st.tx_function,
                            "rx_function": st.rx_function,
                            "ecuc_mapped": st.ecuc_mapped,
                        }
                        for st in chain
                    ],
                })
        return rows

    def list_ldcom_channels(self) -> List[LdComChannelModel]:
        """Return resolved LdCom IF/TP channels from the current project."""
        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None:
            return []
        return list(getattr(model, "ldcom_channels", []) or [])

    def set_instance_param_value(
        self,
        component_name: str,
        param_name: str,
        value: str,
        variant: str = "",
    ) -> None:
        """Persist a per-instance ``PER-INSTANCE-PARAMETERS`` override in ``project.rte_instance_params``."""
        comp = str(component_name or "").strip()
        prm = str(param_name or "").strip()
        norm_v = str(variant or "").strip()
        if not comp or not prm:
            return
        if not hasattr(self.project, "rte_instance_params"):
            self.project.rte_instance_params = []
        self.project.rte_instance_params = [
            x
            for x in self.project.rte_instance_params
            if not (
                x.get("component") == comp
                and x.get("parameter") == prm
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        rec: Dict[str, Any] = {
            "component": comp,
            "parameter": prm,
            "value": str(value).strip(),
            "action": "set",
        }
        if norm_v:
            rec["variant"] = norm_v
        self.project.rte_instance_params.append(rec)
        self._mark_rte_modified()

    def clear_instance_param_value(
        self,
        component_name: str,
        param_name: str,
        variant: str = "",
    ) -> bool:
        """Clear a per-instance parameter override so ARXML default applies."""
        comp = str(component_name or "").strip()
        prm = str(param_name or "").strip()
        norm_v = str(variant or "").strip()
        if not hasattr(self.project, "rte_instance_params"):
            self.project.rte_instance_params = []
        prev_len = len(self.project.rte_instance_params)
        self.project.rte_instance_params = [
            x
            for x in self.project.rte_instance_params
            if not (
                x.get("component") == comp
                and x.get("parameter") == prm
                and str(x.get("variant", "") or "").strip() == norm_v
            )
        ]
        if len(self.project.rte_instance_params) != prev_len:
            self._mark_rte_modified()
            return True
        return False

    def _find_pb_config_container(self) -> Optional[EcucContainerValue]:
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            return None
        for c in getattr(rte_cfg, "containers", []) or []:
            if _ar_leaf(getattr(c, "definition_ref", None)) == "RtePostBuildVariantConfiguration":
                return c
        return None

    def _get_pb_used_variant_refs(self) -> List[str]:
        pb_c = self._find_pb_config_container()
        if pb_c is None:
            return []
        refs: List[str] = []
        for rv in pb_c.multi_reference_values.get("RtePostBuildUsedPredefinedVariant", []) or []:
            vr = str(getattr(rv, "value_ref", "") or "").strip()
            if vr and vr not in refs:
                refs.append(vr)
        rv1 = pb_c.reference_values.get("RtePostBuildUsedPredefinedVariant")
        if rv1 is not None and getattr(rv1, "value_ref", None):
            vr = str(rv1.value_ref).strip()
            if vr and vr not in refs:
                refs.append(vr)
        return refs

    def _set_pb_used_variant_refs(self, container: EcucContainerValue, refs: Sequence[str]) -> None:
        clean_refs: List[str] = []
        seen: Set[str] = set()
        for raw in refs:
            r = str(raw or "").strip()
            if r and r not in seen:
                seen.add(r)
                clean_refs.append(r)
        self._check_editable(container, "RtePostBuildUsedPredefinedVariant")
        container.reference_values.pop("RtePostBuildUsedPredefinedVariant", None)
        container.multi_reference_values.pop("RtePostBuildUsedPredefinedVariant", None)
        base = (container.definition_ref or f"{self._base_def()}/RtePostBuildVariantConfiguration").rstrip("/")
        if len(clean_refs) == 1:
            self._set_ref(
                container,
                "RtePostBuildUsedPredefinedVariant",
                clean_refs[0],
                dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                value_ref_dest="PREDEFINED-VARIANT",
            )
        elif len(clean_refs) >= 2:
            container.multi_reference_values["RtePostBuildUsedPredefinedVariant"] = [
                EcucReferenceValue(
                    definition_ref=f"{base}/RtePostBuildUsedPredefinedVariant",
                    value_ref=ref,
                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                    value_ref_dest="PREDEFINED-VARIANT",
                    index=idx,
                    is_modified=True,
                )
                for idx, ref in enumerate(clean_refs)
            ]
            container.mark_modified()
            self._mark_rte_modified()
        else:
            container.mark_modified()
            self._mark_rte_modified()

    def set_postbuild_selectable(
        self,
        enabled: bool,
        variant_names: Optional[Sequence[str]] = None,
    ) -> None:
        """Enable or disable Post-Build Selectable mode and optionally configure ``RtePostBuildUsedPredefinedVariant``."""
        rte_cfg = self._rte_cfg()
        if rte_cfg is None:
            raise ValueError("当前工程未加载 Rte 模块或其配置为空")

        if enabled:
            self._check_editable(rte_cfg, None)
            rte_cfg.implementation_config_variant = "VARIANT-POST-BUILD-SELECTABLE"
            pb_c = self._find_or_create_top_container(
                "RtePostBuildVariantConfiguration",
                "RtePostBuildVariantConfiguration",
            )
            if variant_names is not None:
                swc_index = self._swc_index()
                refs: List[str] = []
                for vn in variant_names:
                    s = str(vn or "").strip()
                    if not s:
                        continue
                    norm_s = s.rstrip("/")
                    if norm_s in swc_index.predefined_variants_by_path:
                        refs.append(swc_index.predefined_variants_by_path[norm_s].ar_path)
                    elif s in swc_index.predefined_variants_by_name:
                        refs.append(swc_index.predefined_variants_by_name[s].ar_path)
                    elif s.startswith("/"):
                        refs.append(norm_s)
                    else:
                        refs.append(f"/PredefinedVariants/{s}")
                self._set_pb_used_variant_refs(pb_c, refs)
            else:
                self._mark_rte_modified()
        else:
            self._check_editable(rte_cfg, None)
            rte_cfg.implementation_config_variant = "VARIANT-PRE-COMPILE"
            pb_c = self._find_pb_config_container()
            if pb_c is not None:
                self._set_pb_used_variant_refs(pb_c, [])
            if self.project is not None:
                self.project.rte_pb_variants = []
            self._mark_rte_modified()

    def add_pb_variant(
        self,
        name: str,
        *,
        ar_path: str = "",
        criteria: Optional[Dict[str, int]] = None,
        disabled_components: Optional[Sequence[str]] = None,
        disabled_runnables: Optional[Sequence[str]] = None,
    ) -> None:
        """Register or update a PB-S variant record in ``project.rte_pb_variants``."""
        vname = str(name or "").strip()
        if not vname:
            raise ValueError("变体名称不能为空")
        if not hasattr(self.project, "rte_pb_variants") or self.project.rte_pb_variants is None:
            self.project.rte_pb_variants = []

        resolved_path = str(ar_path or "").strip()
        if not resolved_path:
            pv = self._swc_index().predefined_variants_by_name.get(vname)
            if pv is not None:
                resolved_path = pv.ar_path

        entry: Dict[str, Any] = {
            "name": vname,
            "ar_path": resolved_path,
            "criteria": {str(k).strip(): int(v) for k, v in (criteria or {}).items() if str(k).strip()},
            "disabled_components": [str(x).strip() for x in (disabled_components or []) if str(x).strip()],
            "disabled_runnables": [str(x).strip() for x in (disabled_runnables or []) if str(x).strip()],
        }
        self.project.rte_pb_variants = [
            x for x in self.project.rte_pb_variants if str(x.get("name", "")).strip() != vname
        ]
        self.project.rte_pb_variants.append(entry)

        pb_c = self._find_pb_config_container()
        rte_cfg = self._rte_cfg()
        icv = str(getattr(rte_cfg, "implementation_config_variant", "") or "").strip()
        if resolved_path and (pb_c is not None or icv in ("VARIANT-POST-BUILD", "VARIANT-POST-BUILD-SELECTABLE")):
            if pb_c is None:
                pb_c = self._find_or_create_top_container(
                    "RtePostBuildVariantConfiguration",
                    "RtePostBuildVariantConfiguration",
                )
            cur_refs = self._get_pb_used_variant_refs()
            if resolved_path not in cur_refs:
                self._set_pb_used_variant_refs(pb_c, cur_refs + [resolved_path])
                return

        self._mark_rte_modified()

    def remove_pb_variant(self, name: str) -> bool:
        """Remove a PB-S variant from ``rte_pb_variants``, ECUC refs, and variant-scoped overlays."""
        vname = str(name or "").strip()
        if not vname:
            return False
        changed = False

        if hasattr(self.project, "rte_pb_variants") and self.project.rte_pb_variants is not None:
            prev = len(self.project.rte_pb_variants)
            self.project.rte_pb_variants = [
                x for x in self.project.rte_pb_variants if str(x.get("name", "")).strip() != vname
            ]
            if len(self.project.rte_pb_variants) != prev:
                changed = True

        pb_c = self._find_pb_config_container()
        if pb_c is not None:
            cur_refs = self._get_pb_used_variant_refs()
            kept_refs = [r for r in cur_refs if r != vname and _ar_leaf(r) != vname]
            if len(kept_refs) != len(cur_refs):
                self._set_pb_used_variant_refs(pb_c, kept_refs)
                changed = True

        for attr in ("rte_data_mappings", "rte_service_connectors", "rte_instance_params"):
            lst = getattr(self.project, attr, None)
            if isinstance(lst, list):
                prev_l = len(lst)
                filtered = [x for x in lst if str(x.get("variant", "") or "").strip() != vname]
                if len(filtered) != prev_l:
                    setattr(self.project, attr, filtered)
                    changed = True

        if changed:
            self._mark_rte_modified()
        return changed

    def list_pb_variants(self) -> List[Dict[str, Any]]:
        """List active Post-Build Selectable variants extracted from the current project."""
        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None or not getattr(model, "is_postbuild_selectable", False):
            return []
        return [
            {
                "name": v.name,
                "c_name": v.c_name,
                "index": v.index,
                "ar_path": v.ar_path,
                "source": v.source,
                "criteria": dict(v.criteria),
                "resolved": bool(v.resolved),
            }
            for v in (getattr(model, "pb_variants", []) or [])
        ]

    def get_pb_variant_diff(self) -> Dict[str, Any]:
        """Return a structured comparison of variant-dependent RTE endpoints, calls, modes, CData, tasks, and COM callbacks."""
        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None:
            return {
                "is_postbuild_selectable": False,
                "variants": [],
                "endpoints": [],
                "calls": [],
                "mode_points": [],
                "cal_params": [],
                "task_calls": [],
                "com_callbacks": [],
            }
        variants = list(getattr(model, "pb_variants", []) or [])
        vname_by_idx = {v.index: v.name for v in variants}

        def _ep_target(ep: Any) -> str:
            bk = getattr(ep, "binding_kind", "")
            if bk in ("COM", "COM_SIGNAL_GROUP"):
                return getattr(ep, "com_signal_name", "") or ""
            if bk == "LDCOM":
                return getattr(ep, "ldcom_pdu_name", "") or ""
            if bk == "IOC":
                return getattr(ep, "ioc_channel_name", "") or ""
            if bk == "INTER_SWC":
                return getattr(ep, "shared_var_name", "") or getattr(ep, "queue_var_name", "") or ""
            return ""

        endpoints: List[Dict[str, Any]] = []
        calls: List[Dict[str, Any]] = []
        mode_points: List[Dict[str, Any]] = []
        cal_params: List[Dict[str, Any]] = []
        for swc in model.swc_components:
            for ep in list(swc.reads) + list(swc.writes):
                if not getattr(ep, "is_pb_variant", False):
                    continue
                per_var: Dict[str, Any] = {}
                for v_cn, vep in getattr(ep, "pb_variant_endpoints", []) or []:
                    per_var[v_cn] = {
                        "binding_kind": vep.binding_kind,
                        "target": _ep_target(vep),
                        "init_value": vep.init_value,
                        "is_queued": bool(vep.is_queued),
                    }
                endpoints.append({
                    "component": swc.instance_name,
                    "port": ep.port_name,
                    "data_element": ep.data_element_name,
                    "direction": ep.direction,
                    "slot": ep.pb_slot_name,
                    "per_variant": per_var,
                })
            for call in swc.calls:
                if not getattr(call, "is_pb_variant", False):
                    continue
                per_var_c: Dict[str, Any] = {}
                for v_cn, vc in getattr(call, "pb_variant_calls", []) or []:
                    per_var_c[v_cn] = {
                        "connected": bool(vc.connected),
                        "server_component": vc.server_component_name,
                        "server_port": vc.server_port_name,
                        "server_symbol": vc.server_symbol,
                    }
                calls.append({
                    "component": swc.instance_name,
                    "port": call.port_name,
                    "operation": call.operation_name,
                    "slot": call.pb_slot_name,
                    "per_variant": per_var_c,
                })
            for mp in swc.mode_points:
                if not getattr(mp, "is_pb_variant", False):
                    continue
                per_var_m: Dict[str, Any] = {}
                for v_cn, vmp in getattr(mp, "pb_variant_modes", []) or []:
                    per_var_m[v_cn] = {
                        "has_state_machine": bool(vmp.has_state_machine),
                        "initial_mode": vmp.initial_mode,
                        "triggers": [(t.task_name, t.os_event) for t in (vmp.trigger_targets or [])],
                    }
                mode_points.append({
                    "component": swc.instance_name,
                    "port": mp.port_name,
                    "mode_group": mp.mode_group_name,
                    "kind": mp.kind,
                    "slot": mp.pb_slot_name,
                    "per_variant": per_var_m,
                })
            for cp in getattr(swc, "cal_params", []) or []:
                if not getattr(cp, "is_pb_variant", False):
                    continue
                cal_params.append({
                    "component": swc.swc_type_name if cp.is_shared else swc.instance_name,
                    "parameter": cp.short_name,
                    "is_shared": bool(cp.is_shared),
                    "slot": cp.pb_slot_name,
                    "per_variant": dict(getattr(cp, "pb_variant_values", []) or []),
                })

        task_calls: List[Dict[str, Any]] = []
        for task in model.task_schedules:
            for tc in task.calls:
                fld = getattr(tc, "pb_enable_field", "")
                if not fld:
                    continue
                active_names = [
                    vname_by_idx[i] for i in (getattr(tc, "pb_active_variants", []) or []) if i in vname_by_idx
                ]
                task_calls.append({
                    "pb_enable_field": fld,
                    "task": task.task_name,
                    "owner": tc.owner_name,
                    "symbol": tc.symbol,
                    "active_variants": active_names,
                })

        com_callbacks: List[Dict[str, Any]] = []
        for cbk in getattr(model, "com_rx_callbacks", []) or []:
            for tgt in cbk.targets:
                fld = getattr(tgt, "pb_enable_field", "")
                if not fld:
                    continue
                active_names = [
                    vname_by_idx[i] for i in (getattr(tgt, "pb_active_variants", []) or []) if i in vname_by_idx
                ]
                com_callbacks.append({
                    "pb_enable_field": fld,
                    "signal": cbk.signal_name,
                    "task": tgt.task_name,
                    "os_event": tgt.os_event,
                    "active_variants": active_names,
                })

        return {
            "is_postbuild_selectable": bool(getattr(model, "is_postbuild_selectable", False)),
            "variants": [v.name for v in variants],
            "endpoints": endpoints,
            "calls": calls,
            "mode_points": mode_points,
            "cal_params": cal_params,
            "task_calls": task_calls,
            "com_callbacks": com_callbacks,
        }

    def list_multi_instance_groups(self) -> List[Dict[str, Any]]:
        """Summarize SWC types with multiple instances or ``supports_multiple_instantiation=True``."""
        entries = self._resolve_swc_entries()
        summaries = {r.instance_name: r for r in self.list_swc_instance_rows()}
        eff_params = RteModelExtractor.resolve_effective_instance_params(self.project)
        groups: Dict[str, Dict[str, Any]] = {}
        for proto_name, _ecuc, swc_type, _mapped_tasks in entries:
            if swc_type is None:
                continue
            tname = swc_type.short_name
            row = summaries.get(proto_name)
            chosen_app = row.os_application if row is not None else "SystemApplication_OsCore0"
            cid = row.core_id if row is not None else 0
            grp = groups.setdefault(
                tname,
                {
                    "swc_type_name": tname,
                    "supports_multiple_instantiation": bool(getattr(swc_type, "supports_multiple_instantiation", False)),
                    "instance_names": [],
                    "os_applications": [],
                    "core_ids": [],
                    "per_instance_params": {},
                },
            )
            if proto_name not in grp["instance_names"]:
                grp["instance_names"].append(proto_name)
            if chosen_app not in grp["os_applications"]:
                grp["os_applications"].append(chosen_app)
            if cid not in grp["core_ids"]:
                grp["core_ids"].append(cid)
            pvals: Dict[str, str] = {}
            for cp in getattr(swc_type, "cal_params", []) or []:
                if cp.is_shared:
                    continue
                val = eff_params.get((proto_name, cp.short_name), cp.init_value)
                pvals[cp.short_name] = str(val) if val is not None else "0"
            grp["per_instance_params"][proto_name] = pvals
        out: List[Dict[str, Any]] = []
        for tname in sorted(groups):
            grp = groups[tname]
            cnt = len(grp["instance_names"])
            if cnt > 1 or grp["supports_multiple_instantiation"]:
                grp["active_multi_instantiation"] = bool(cnt > 1 and grp["supports_multiple_instantiation"])
                grp["core_ids"] = sorted(grp["core_ids"])
                out.append(grp)
        return out

    def sync_com_signal_group_array_access(self) -> int:
        """Enable ``ComEnableSignalGroupArrayApi`` and ``ComSignalGroupArrayAccess`` for array-accessed SignalGroups."""
        com_mgr = self._managers().get("Com")
        com_cfg = getattr(com_mgr, "configuration", None) if com_mgr is not None else None
        if com_cfg is None:
            return 0

        model, _ = RteModelExtractor.extract(
            self.project, ib_index=self._ib_index(), swc_index=self._swc_index()
        )
        if model is None:
            return 0

        needed_sgs: Set[str] = {
            ep.com_signal_name
            for swc in model.swc_components
            for ep in list(swc.reads) + list(swc.writes)
            if ep.binding_kind == "COM_SIGNAL_GROUP" and ep.com_sg_array_access and ep.com_signal_name
        }
        if not needed_sgs:
            return 0

        com_def = (getattr(com_cfg, "definition_ref", None) or "/MICROSAR/Com").rstrip("/")
        com_checker = getattr(com_mgr, "check_editable", None)
        changed = 0

        def _set_com_bool(c: EcucContainerValue, param_name: str) -> None:
            if callable(com_checker):
                com_checker(c, param_name)
            base = (c.definition_ref or com_def).rstrip("/")
            c.set_parameter_value(param_name, True, f"{base}/{param_name}")
            c.parameter_values[param_name].dest_type = "ECUC-BOOLEAN-PARAM-DEF"

        def _walk_update(c: EcucContainerValue) -> None:
            nonlocal changed
            leaf = _ar_leaf(getattr(c, "definition_ref", None))
            if leaf == "ComGeneral":
                cur_p = c.parameter_values.get("ComEnableSignalGroupArrayApi")
                if cur_p is None or not _as_bool(cur_p.value, False):
                    _set_com_bool(c, "ComEnableSignalGroupArrayApi")
                    changed += 1
            elif leaf == "ComSignalGroup" and c.short_name in needed_sgs:
                cur_p = c.parameter_values.get("ComSignalGroupArrayAccess")
                if cur_p is None or not _as_bool(cur_p.value, False):
                    _set_com_bool(c, "ComSignalGroupArrayAccess")
                    changed += 1
            for sub in getattr(c, "sub_containers", []) or []:
                _walk_update(sub)

        has_general = False
        for top in getattr(com_cfg, "containers", []) or []:
            if _ar_leaf(getattr(top, "definition_ref", None)) == "ComGeneral":
                has_general = True
            _walk_update(top)

        if not has_general:
            if callable(com_checker):
                com_checker(com_cfg, None)
            gen_c = EcucContainerValue(
                short_name="ComGeneral",
                definition_ref=f"{com_def}/ComGeneral",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            gen_c.set_parameter_value(
                "ComEnableSignalGroupArrayApi", True, f"{com_def}/ComGeneral/ComEnableSignalGroupArrayApi"
            )
            gen_c.parameter_values["ComEnableSignalGroupArrayApi"].dest_type = "ECUC-BOOLEAN-PARAM-DEF"
            com_cfg.add_container(gen_c)
            changed += 1

        if changed > 0:
            com_cfg.is_modified = True
            if self.project is not None and hasattr(self.project, "is_modified"):
                self.project.is_modified = True
        return changed

    def default_output_layout(self) -> Tuple[Path, bool, Optional[Path], Optional[str]]:
        """Resolve ``(gen_dir, is_flat, overlay_root, package_dir_name)`` for this project."""
        gen_dir = (
            project_paths.resolve(self.project, "gen")
            if getattr(self.project, "path", None) is not None
            else Path.cwd() / project_paths.dirs(self.project).gen
        )
        is_flat = project_paths.dirs(self.project).gen_layout == project_paths.GEN_LAYOUT_FLAT
        overlay_root: Optional[Path] = None
        if getattr(self.project, "path", None) is not None:
            candidate_overlay, _ = project_paths.template_sources(self.project, "Rte")
            if candidate_overlay.exists():
                overlay_root = candidate_overlay
        pkg_dir_name = project_paths.package_dir_name(self.project, "Rte")
        return gen_dir, is_flat, overlay_root, pkg_dir_name

    def preview_generation(
        self,
        *,
        output_dir: Optional[Path] = None,
        flat: Optional[bool] = None,
        generate_type_stub: bool = True,
        include_phase2_3: bool = True,
        apply_overlay: bool = True,
        contract_only: bool = False,
    ) -> Tuple[List[RtePreviewFile], RteGenerationReport]:
        """Compute non-mutating Phase 1-3 file previews and extraction diagnostics."""
        default_dir, default_flat, overlay_root, pkg_dir_name = self.default_output_layout()
        target_dir = Path(output_dir) if output_dir is not None else default_dir
        is_flat = default_flat if flat is None else flat
        gen = RteSchMGenerator(
            self.project,
            generate_type_stub=generate_type_stub,
            include_phase2_3=include_phase2_3,
        )
        return gen.preview(
            target_dir,
            flat=is_flat,
            overlay_root=overlay_root if apply_overlay else None,
            package_dir_name=pkg_dir_name,
            ib_index=self._ib_index(),
            swc_index=self._swc_index(),
            contract_only=contract_only,
        )

    def run_generation(
        self,
        *,
        output_dir: Optional[Path] = None,
        flat: Optional[bool] = None,
        generate_type_stub: bool = True,
        include_phase2_3: bool = True,
        force: bool = False,
        apply_overlay: bool = True,
        contract_only: bool = False,
    ) -> Tuple[bool, RteGenerationReport, str]:
        """Execute Phase 1-3 RTE/SchM generation (with optional overlay override pass)."""
        default_dir, default_flat, overlay_root, pkg_dir_name = self.default_output_layout()
        target_dir = Path(output_dir) if output_dir is not None else default_dir
        is_flat = default_flat if flat is None else flat

        rte_mgr = self._rte_manager()
        all_configs = {}
        for name, mgr in self._managers().items():
            if getattr(mgr, "module_def", None) and getattr(mgr, "configuration", None):
                all_configs[name] = (mgr.module_def, mgr.configuration)

        variant_name = getattr(self.project, "active_variant", None)
        project_variants = list(getattr(self.project, "variants", None) or []) or None
        variant_overrides: Dict[str, Any] = {}
        if variant_name and rte_mgr is not None and getattr(rte_mgr, "configuration", None) is not None:
            from ...core.model.configuration_model import override_layer

            layer = override_layer(variant_name)
            if layer:
                variant_overrides = rte_mgr.configuration.variant_overrides.get(layer, {})

        ecu_resources: Optional[Dict[str, Any]] = None
        if hasattr(self.project, "load_ecu_resources"):
            try:
                res = self.project.load_ecu_resources()
                ecu_resources = dict(res) if res else None
            except Exception:
                ecu_resources = None

        project_root = (
            project_paths.project_root(self.project)
            if getattr(self.project, "path", None) is not None
            else None
        )
        ok, report, detail = run_rte_schm_pipeline(
            self.project,
            target_dir,
            flat=is_flat,
            generate_type_stub=generate_type_stub,
            include_phase2_3=include_phase2_3,
            force=force,
            apply_overlay=apply_overlay,
            overlay_root=overlay_root if (apply_overlay and has_project_overlay_templates(overlay_root, "Rte", pkg_dir_name)) else None,
            variant_name=variant_name,
            variant_overrides=variant_overrides,
            project_variants=project_variants,
            all_configs=all_configs,
            selected_chip=getattr(self.project, "selected_chip", None),
            ecu_resources=ecu_resources,
            project_root=project_root,
            package_dir_name=pkg_dir_name,
            module_def=getattr(rte_mgr, "module_def", None) if rte_mgr else None,
            configuration=getattr(rte_mgr, "configuration", None) if rte_mgr else None,
            ib_index=self._ib_index(),
            swc_index=self._swc_index(),
            contract_only=contract_only,
        )
        return ok, report, detail
