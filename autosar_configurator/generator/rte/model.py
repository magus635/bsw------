"""Typed IR models and generation report for Phase 1 RTE/SchM header synthesis."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple


@dataclass
class RteMeta:
    """Module version and core configuration flags for core RTE header generation."""

    sw_major: int = 4
    sw_minor: int = 0
    sw_patch: int = 0
    vendor_id: int = 30
    module_id: int = 2
    ar_major: int = 4
    ar_minor: int = 2
    ar_patch: int = 2
    enable_multi_core: bool = False
    enable_memory_protection: bool = False
    disable_rte_init_memory: bool = False
    dev_error_detect: bool = False
    enforce_ioc: bool = False
    enforce_queued_ioc: bool = False
    ioc_return_value: str = "RTE_IOC"


@dataclass
class SchedulableEntityModel:
    """BSW schedulable entity or SWC runnable whose prototype is declared in header."""

    short_name: str
    entry_name: str
    return_type: str = "void"
    port_arg_types: List[str] = field(default_factory=list)
    arguments: List["SwcClientCallArgModel"] = field(default_factory=list)
    written_ports: List[str] = field(default_factory=list)
    read_ports: List[str] = field(default_factory=list)


@dataclass
class ExclusiveAreaModel:
    """BSW exclusive area protection binding for ``SchM_Enter_*`` / ``SchM_Exit_*``."""

    short_name: str
    mechanism: str = "ALL_INTERRUPT_BLOCKING"
    os_resource: Optional[str] = None
    os_spinlock: Optional[str] = None
    generate_function: bool = False


@dataclass
class BswModuleSchmModel:
    """Resolved scheduler header model for a single active BSW module instance."""

    module_name: str
    api_name: str
    upper_prefix: str
    memmap_header: str
    schedulable_entities: List[SchedulableEntityModel] = field(default_factory=list)
    exclusive_areas: List[ExclusiveAreaModel] = field(default_factory=list)
    requires_os_header: bool = False
    implementation_ref: str = ""
    integration_order: int = 0
    configuration_variant: str = ""


@dataclass
class EventTriggerTarget:
    """OS Task / optional OS Event activated when an RTE data/mode trigger fires."""

    task_name: str
    os_event: Optional[str] = None
    pb_enable_field: str = ""
    pb_active_variants: List[int] = field(default_factory=list)


@dataclass
class RteTransformerStepModel:
    """Single step in an AUTOSAR DATA-TRANSFORMATION chain (e.g. ComXf, E2EXf)."""

    short_name: str
    transformer_class: str = "CUSTOM"  # "SERIALIZER" | "SAFETY" | "SECURITY" | "CUSTOM"
    protocol: str = ""
    module_prefix: str = ""
    header_name: str = ""
    tx_function: str = ""
    rx_function: str = ""
    in_place: bool = True
    header_length_bytes: int = 0
    is_serializer: bool = False
    e2e_profile: str = ""
    data_ids: List[int] = field(default_factory=list)
    data_length_bits: Optional[int] = None
    ecuc_mapped: bool = False


@dataclass
class ComGroupSignalBindingModel:
    """Mapping from a struct member or array element to a ``ComGroupSignal``."""

    group_signal_name: str
    group_signal_macro: str
    field_name: str = ""
    array_index: Optional[int] = None
    is_array_field: bool = False
    field_c_type: str = "uint8"
    system_signal_name: str = ""


@dataclass
class LdComChannelModel:
    """LdCom IF/TP IPdu buffer and callback descriptor emitted in Rte_Cbk.h & Rte.c."""

    pdu_name: str
    pdu_macro: str
    direction: str  # "TX" | "RX"
    api_type: str = "LDCOM_IF"  # "LDCOM_IF" | "LDCOM_TP"
    buffer_size: int = 8
    is_queued: bool = False
    queue_length: int = 0
    owner_os_application: str = "SystemApplication_OsCore0"
    rx_indication_cbk: str = ""
    tx_confirmation_cbk: str = ""
    trigger_transmit_cbk: str = ""
    tp_start_of_reception_cbk: str = ""
    tp_copy_rx_data_cbk: str = ""
    tp_rx_indication_cbk: str = ""
    tp_copy_tx_data_cbk: str = ""
    tp_tx_confirmation_cbk: str = ""
    targets: List[EventTriggerTarget] = field(default_factory=list)


@dataclass
class SwcDataEndpointModel:
    """Resolved SWC Sender-Receiver port data endpoint for Rte_<Swc>.h and Rte_<App>.c."""

    component_name: str
    swc_type_name: str
    port_name: str
    data_element_name: str
    direction: str  # "TX" | "RX"
    c_type: str = "uint8"
    init_value: str = "0U"
    binding_kind: str = "UNCONNECTED"  # "COM" | "COM_SIGNAL_GROUP" | "LDCOM" | "INTER_SWC" | "IOC" | "UNCONNECTED"
    com_signal_name: str = ""
    com_signal_macro: str = ""
    com_sg_array_access: bool = False
    com_group_signals: List[ComGroupSignalBindingModel] = field(default_factory=list)
    ldcom_pdu_name: str = ""
    ldcom_pdu_macro: str = ""
    ldcom_api_type: str = ""
    transformer_chain: List[RteTransformerStepModel] = field(default_factory=list)
    transformer_buffer_size: int = 0
    execute_despite_data_unavailability: bool = False
    shared_var_name: str = ""
    is_array: bool = False
    is_composite: bool = False
    is_queued: bool = False
    queue_length: int = 0
    queue_var_name: str = ""
    trigger_targets: List[EventTriggerTarget] = field(default_factory=list)
    is_accessed: bool = True
    has_init_value: bool = True
    const_init_name: str = ""
    ioc_channel_name: str = ""
    ioc_sender_id: Optional[int] = None
    ioc_targets: List[Tuple[str, Optional[int]]] = field(default_factory=list)
    is_pb_variant: bool = False
    pb_slot_name: str = ""
    pb_variant_endpoints: List[Tuple[str, "SwcDataEndpointModel"]] = field(default_factory=list)


@dataclass
class SwcClientCallArgModel:
    """Typed argument of a Client-Server operation."""

    name: str
    c_type: str = "uint8"
    direction: str = "IN"  # "IN" | "OUT" | "INOUT"


@dataclass
class SwcClientCallModel:
    """Resolved Client-Server R-Port operation call endpoint."""

    component_name: str
    swc_type_name: str
    port_name: str
    operation_name: str
    connected: bool = False
    server_component_name: str = ""
    server_port_name: str = ""
    server_symbol: str = ""
    server_instance_handle: str = ""
    port_defined_args: List[str] = field(default_factory=list)
    arguments: List[SwcClientCallArgModel] = field(default_factory=list)
    has_errors: bool = True
    is_pb_variant: bool = False
    pb_slot_name: str = ""
    pb_variant_calls: List[Tuple[str, "SwcClientCallModel"]] = field(default_factory=list)


@dataclass
class SwcModePointModel:
    """Mode-switch / mode-access endpoint on an SWC P/R port."""

    component_name: str
    swc_type_name: str
    port_name: str
    mode_group_name: str  # Prototype short name (e.g. BswM_MDGP_ESH_Mode)
    kind: str  # "SWITCH" | "ACCESS"
    initial_mode: str = ""
    modes: List[str] = field(default_factory=list)
    trigger_targets: List[EventTriggerTarget] = field(default_factory=list)
    mode_decl_group_name: str = ""
    mode_c_type: str = ""
    mode_values: List[Tuple[str, int]] = field(default_factory=list)
    on_transition_value: Optional[int] = None
    has_state_machine: bool = False
    state_var_name: str = ""
    is_pb_variant: bool = False
    pb_slot_name: str = ""
    pb_variant_modes: List[Tuple[str, "SwcModePointModel"]] = field(default_factory=list)
    mode_switch_ack: bool = False


@dataclass
class SwcPimModel:
    """Per-Instance Memory entry for an SWC."""

    short_name: str
    swc_type_name: str
    var_name: str
    c_type: str = "uint8"
    init_value: Optional[str] = None
    is_composite: bool = False
    is_array: bool = False


@dataclass
class SwcIrvModel:
    """Inter-Runnable Variable entry for an SWC."""

    short_name: str
    swc_type_name: str
    var_name: str
    c_type: str = "uint8"
    init_value: str = "0U"
    is_composite: bool = False
    is_array: bool = False
    is_implicit: bool = False
    reader_runnables: List[str] = field(default_factory=list)
    writer_runnables: List[str] = field(default_factory=list)


@dataclass
class SwcCalParamModel:
    """Per-instance or shared calibration parameter (``Rte_CData_*``) for an SWC."""

    short_name: str
    swc_type_name: str
    var_name: str
    c_type: str = "uint8"
    init_value: str = "0U"
    is_shared: bool = False
    is_composite: bool = False
    is_array: bool = False
    is_pb_variant: bool = False
    pb_slot_name: str = ""
    pb_variant_values: List[Tuple[str, str]] = field(default_factory=list)


@dataclass
class SwcQueueBufferModel:
    """Ring-buffer FIFO emitted for a queued inter-SWC S/R binding."""

    var_name: str
    type_name: str
    c_type: str
    queue_length: int
    owner_os_application: str
    is_composite: bool = False
    is_array: bool = False


@dataclass
class ComRxCallbackModel:
    """``Rte_COMCbk_<Signal>`` callback triggering mapped DataReceivedEvent tasks."""

    signal_name: str
    targets: List[EventTriggerTarget] = field(default_factory=list)
    callback_name: str = ""


@dataclass
class SwcSharedBufferModel:
    """Global inter-SWC shared variable emitted in owner OsApplication C file."""

    var_name: str
    c_type: str
    init_value: str
    owner_os_application: str
    is_composite: bool = False
    record_values: List[Tuple[str, str]] = field(default_factory=list)


@dataclass
class SwcComponentModel:
    """Phase 2/3 SWC component contract & implementation IR."""

    instance_name: str
    swc_type_name: str
    is_service: bool = False
    os_application: str = "SystemApplication_OsCore0"
    core_id: int = 0
    memmap_header: str = ""
    reads: List[SwcDataEndpointModel] = field(default_factory=list)
    writes: List[SwcDataEndpointModel] = field(default_factory=list)
    calls: List[SwcClientCallModel] = field(default_factory=list)
    mode_points: List[SwcModePointModel] = field(default_factory=list)
    runnables: List[SchedulableEntityModel] = field(default_factory=list)
    exclusive_areas: List[ExclusiveAreaModel] = field(default_factory=list)
    pims: List[SwcPimModel] = field(default_factory=list)
    irvs: List[SwcIrvModel] = field(default_factory=list)
    compu_literals: List[Tuple[str, int]] = field(default_factory=list)
    extra_mode_type_groups: List[SwcModePointModel] = field(default_factory=list)
    app_errors: List[Tuple[str, int]] = field(default_factory=list)
    type_limits: List[Tuple[str, str]] = field(default_factory=list)
    generate_memmap_file: bool = True
    implementation_ref: str = ""
    calibration_support_enabled: bool = False
    supports_multiple_instantiation: bool = False
    is_multi_instantiated: bool = False
    instance_names: List[str] = field(default_factory=list)
    cal_params: List[SwcCalParamModel] = field(default_factory=list)
    heterogeneous_eas: List[str] = field(default_factory=list)


@dataclass
class TaskCallEntry:
    """Ordered runnable or BSW schedulable entity invoked inside an OS Task body."""

    owner_name: str
    symbol: str
    position: Optional[int] = None
    is_swc: bool = False
    is_service: bool = False
    immediate_restart: bool = False
    os_event: Optional[str] = None
    instance_handle: str = ""
    pb_enable_field: str = ""
    pb_active_variants: List[int] = field(default_factory=list)


@dataclass
class OsTaskScheduleModel:
    """Executable OS Task schedule partitioned onto an OsApplication/Core."""

    task_name: str
    os_application: str = "SystemApplication_OsCore0"
    core_id: int = 0
    priority: int = 0
    task_type: str = "BASIC"
    is_init_task: bool = False
    os_events: List[str] = field(default_factory=list)
    calls: List[TaskCallEntry] = field(default_factory=list)


@dataclass
class OsActivationScheduleModel:
    """OS Alarm / ScheduleTable timing activation per Core/OsApplication."""

    name: str
    task_name: str
    os_application: str = "SystemApplication_OsCore0"
    core_id: int = 0
    alarm_name: Optional[str] = None
    schedule_table_name: Optional[str] = None
    offset_ms: float = 0.0
    period_ms: float = 10.0
    is_bsw: bool = True
    counter_name: str = ""


@dataclass
class RteConstInitializerModel:
    """Global CONST default initializer emitted in Rte.c for composite shared buffers."""

    name: str
    c_type: str
    field_inits: List[str] = field(default_factory=list)


@dataclass
class CounterTickMacroModel:
    """DaVinci OS counter tick conversion helper macros emitted in Rte.c & Rte_<OsApp>.c."""

    counter_name: str
    msec_values: List[int] = field(default_factory=list)
    sec_values: List[int] = field(default_factory=list)
    usec_values: List[int] = field(default_factory=list)


@dataclass
class RteTypeDefEntry:
    """C typedef entry emitted into full ``Rte_Type.h``."""

    name: str
    category: str  # "VALUE" | "TYPE_REFERENCE" | "ARRAY" | "STRUCTURE" | "UNION" | "DATA_REFERENCE"
    c_type: str = "uint8"
    array_size: Optional[int] = None
    fields: List[Tuple[str, str, Optional[int]]] = field(default_factory=list)
    enum_literals: List[Tuple[str, int]] = field(default_factory=list)
    referenced: bool = True
    dependencies: List[str] = field(default_factory=list)
    bit_masks: List[Tuple[str, str, int]] = field(default_factory=list)


@dataclass
class RteIocChannelModel:
    """OS IOC channel synthesized or matched for cross-partition S/R communication."""

    channel_name: str
    is_queued: bool = False
    queue_length: int = 0
    is_n_to_1: bool = False
    sender_endpoints: List[Tuple[str, str, str, int]] = field(default_factory=list)
    receiver_comp: str = ""
    receiver_port: str = ""
    data_element_name: str = ""
    receiver_os_app: str = ""
    data_type_name: str = ""
    data_type_ar_path: str = ""
    c_type: str = "uint8"
    is_composite: bool = False
    is_array: bool = False
    init_value: str = "0U"
    receiver_pull_cb: Optional[str] = None
    matched_os_ioc_name: Optional[str] = None
    os_ioc_app_mismatch: bool = False
    os_ioc_queue_mismatch: bool = False


@dataclass
class RtePbVariantModel:
    """Resolved Post-Build Selectable variant descriptor."""

    name: str
    c_name: str
    index: int
    ar_path: str = ""
    source: str = "arxml"  # "arxml" | "ecuc" | "overlay" | "project"
    criteria: Dict[str, int] = field(default_factory=dict)
    resolved: bool = True


@dataclass
class RteProjectModel:
    """Aggregated cross-module model for Phase 1-3 RTE/SchM generation."""

    meta: RteMeta
    bsw_modules: List[BswModuleSchmModel] = field(default_factory=list)
    os_cores: List[str] = field(default_factory=list)
    os_applications: List[str] = field(default_factory=list)
    has_com: bool = False
    swc_components: List[SwcComponentModel] = field(default_factory=list)
    task_schedules: List[OsTaskScheduleModel] = field(default_factory=list)
    os_activations: List[OsActivationScheduleModel] = field(default_factory=list)
    rte_type_defs: List[RteTypeDefEntry] = field(default_factory=list)
    shared_buffers: List[SwcSharedBufferModel] = field(default_factory=list)
    queue_buffers: List[SwcQueueBufferModel] = field(default_factory=list)
    com_rx_callbacks: List[ComRxCallbackModel] = field(default_factory=list)
    const_initializers: List[RteConstInitializerModel] = field(default_factory=list)
    counter_tick_macros: List[CounterTickMacroModel] = field(default_factory=list)
    ioc_channels: List[RteIocChannelModel] = field(default_factory=list)
    has_ldcom: bool = False
    has_transformers: bool = False
    ldcom_channels: List[LdComChannelModel] = field(default_factory=list)
    is_postbuild_selectable: bool = False
    pb_variants: List[RtePbVariantModel] = field(default_factory=list)
    pb_config_magic: int = 0x52544550


@dataclass
class RteGenerationReport:
    """Outcome summary and diagnostics produced by :class:`RteSchMGenerator`."""

    generated_files: List[Path] = field(default_factory=list)
    unchanged_files: List[Path] = field(default_factory=list)
    preserved_files: List[Path] = field(default_factory=list)
    overridden_files: List[Path] = field(default_factory=list)
    skipped_modules: List[Tuple[str, str]] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    # (code, message) pairs for SWC-input degradation; also mirrored into ``warnings``.
    swc_input_warnings: List[Tuple[str, str]] = field(default_factory=list)

    def add_swc_input_warning(self, code: str, message: str) -> None:
        self.swc_input_warnings.append((code, message))
        self.warnings.append(message)

    @property
    def ok(self) -> bool:
        return not self.errors


@dataclass
class RtePreviewFile:
    """In-memory preview entry for one Phase 1 RTE/SchM output file."""

    filename: str
    target_path: Path
    content: str
    status: str  # "new" | "updated" | "unchanged" | "preserved" | "overlay"
    source: str  # "model" | "stub" | "overlay"
