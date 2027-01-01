"""Read-only parser indexing SWC types, interfaces, ports, runnables, connectors, and SR mappings."""

from dataclasses import dataclass, field
import logging
import os
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from lxml import etree

logger = logging.getLogger(__name__)

_SWC_TYPE_TAGS = frozenset({
    "APPLICATION-SW-COMPONENT-TYPE",
    "SERVICE-SW-COMPONENT-TYPE",
    "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE",
    "ECU-ABSTRACTION-SW-COMPONENT-TYPE",
    "SENSOR-ACTUATOR-SW-COMPONENT-TYPE",
    "PARAMETER-SW-COMPONENT-TYPE",
    "NV-BLOCK-SW-COMPONENT-TYPE",
})


def _local(tag) -> str:
    if not isinstance(tag, str):
        return ""
    return tag.rsplit("}", 1)[-1]


def _child_text(elem: Optional[etree._Element], tag_name: str) -> Optional[str]:
    if elem is None:
        return None
    for ch in elem:
        if _local(ch.tag) == tag_name and ch.text:
            text = ch.text.strip()
            if text:
                return text
    return None


def _descendant_text(elem: Optional[etree._Element], tag_name: str) -> Optional[str]:
    if elem is None:
        return None
    for ch in elem.iter():
        if _local(ch.tag) == tag_name and ch.text:
            text = ch.text.strip()
            if text:
                return text
    return None


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _norm_path(path: Optional[str]) -> str:
    return path.strip().rstrip("/") if path else ""


def _ar_path(elem: etree._Element) -> Optional[str]:
    sn = _child_text(elem, "SHORT-NAME")
    if not sn:
        return None
    segments = [sn]
    parent = elem.getparent()
    while parent is not None:
        anc_sn = _child_text(parent, "SHORT-NAME")
        if anc_sn:
            segments.append(anc_sn)
        parent = parent.getparent()
    return "/" + "/".join(reversed(segments))


def _descendant_int(elem: Optional[etree._Element], tag_name: str) -> Optional[int]:
    """Read the first descendant ``<tag_name>`` as an integer (hex-aware), or None."""
    if elem is None:
        return None
    for ch in elem.iter():
        if _local(ch.tag) == tag_name and ch.text:
            text = ch.text.strip()
            if not text:
                continue
            try:
                return int(text, 0)
            except ValueError:
                continue
    return None


def _child_int(elem: Optional[etree._Element], tag_name: str) -> Optional[int]:
    """Read direct child ``<tag_name>`` as an integer (hex-aware), or None."""
    text = _child_text(elem, tag_name)
    if not text:
        return None
    try:
        return int(text, 0)
    except ValueError:
        return None


def _normalize_byte_order(raw: Optional[str]) -> str:
    """Normalize AUTOSAR 4.x PACKING-BYTE-ORDER / BYTE-ORDER to Com endianness."""
    text = (raw or "").strip().upper()
    if not text:
        return ""
    if text in ("MOST-SIGNIFICANT-BYTE-FIRST", "BIG_ENDIAN", "BIG-ENDIAN"):
        return "BIG_ENDIAN"
    if text in ("MOST-SIGNIFICANT-BYTE-LAST", "LITTLE_ENDIAN", "LITTLE-ENDIAN"):
        return "LITTLE_ENDIAN"
    if text == "OPAQUE":
        return "OPAQUE"
    return ""


def _descendant_text_skip_vp(elem: Optional[etree._Element], tag_name: str) -> Optional[str]:
    """Read the first descendant ``<tag_name>`` skipping any ``<VARIATION-POINT>`` subtree."""
    if elem is None:
        return None
    for ch in elem:
        ct = _local(ch.tag)
        if ct == "VARIATION-POINT":
            continue
        if ct == tag_name and ch.text:
            text = ch.text.strip()
            if text:
                return text
        nested = _descendant_text_skip_vp(ch, tag_name)
        if nested is not None:
            return nested
    return None


def _extract_pb_conditions(elem: Optional[etree._Element]) -> List[Tuple[str, int]]:
    """Extract direct-child ``<VARIATION-POINT>/<POST-BUILD-VARIANT-CONDITIONS>`` pairs."""
    if elem is None:
        return []
    conds: List[Tuple[str, int]] = []
    for ch in elem:
        if _local(ch.tag) != "VARIATION-POINT":
            continue
        for sub in ch:
            if _local(sub.tag) != "POST-BUILD-VARIANT-CONDITIONS":
                continue
            for cond_el in sub:
                if _local(cond_el.tag) != "POST-BUILD-VARIANT-CONDITION":
                    continue
                cref = _norm_path(_child_text(cond_el, "MATCHING-CRITERION-REF"))
                vtxt = _child_text(cond_el, "VALUE")
                if cref and vtxt is not None:
                    try:
                        conds.append((cref, int(vtxt, 0)))
                    except ValueError:
                        continue
    return conds


def _ancestor_ecu_name(elem: Optional[etree._Element]) -> str:
    """Walk up parents from a comm port to find the owning ECU-INSTANCE short-name."""
    cur = elem.getparent() if elem is not None else None
    while cur is not None:
        if _local(cur.tag) == "ECU-INSTANCE":
            return _child_text(cur, "SHORT-NAME") or ""
        cur = cur.getparent()
    return ""


@dataclass
class StructFieldDef:
    name: str
    type_ref: str = ""
    array_size: Optional[int] = None


@dataclass
class SwcDataType:
    """Indexed AUTOSAR IMPLEMENTATION-DATA-TYPE or APPLICATION-PRIMITIVE-DATA-TYPE descriptor."""

    ar_path: str
    short_name: str
    category: str  # "VALUE" | "TYPE_REFERENCE" | "ARRAY" | "STRUCTURE" | "UNION" | "DATA-REFERENCE" | "APPLICATION"
    base_type_ref: str = ""
    native_decl: str = ""
    impl_type_ref: str = ""
    array_size: Optional[int] = None
    element_type_ref: str = ""
    fields: List[StructFieldDef] = field(default_factory=list)
    compu_method_ref: str = ""
    compu_literals: List[Tuple[str, int]] = field(default_factory=list)
    data_constr_ref: str = ""
    type_emitter: str = ""
    source_file: str = ""


@dataclass
class DataElementDef:
    name: str
    ar_path: str
    type_ref: str = ""
    is_queued: bool = False


@dataclass
class CsArgumentDef:
    name: str
    type_ref: str = ""
    direction: str = "IN"  # "IN" | "OUT" | "INOUT"


@dataclass
class CsOperationDef:
    name: str
    ar_path: str
    arguments: List[CsArgumentDef] = field(default_factory=list)
    has_errors: bool = False
    error_names: List[str] = field(default_factory=list)


@dataclass
class PortInterfaceData:
    ar_path: str
    short_name: str
    kind: str  # "SR" | "CS" | "MODE"
    is_service: bool = False
    data_elements: Dict[str, DataElementDef] = field(default_factory=dict)
    operations: Dict[str, CsOperationDef] = field(default_factory=dict)
    mode_group_ref: str = ""
    mode_group_name: str = ""
    mode_group_prototype_name: str = ""
    application_errors: List[Tuple[str, int]] = field(default_factory=list)


@dataclass
class SwcPimData:
    short_name: str
    ar_path: str
    type_ref: str = ""
    type_decl: str = ""
    init_value: Optional[str] = None
    is_ar_typed: bool = True


@dataclass
class SwcIrvData:
    short_name: str
    ar_path: str
    type_ref: str = ""
    init_value: Optional[str] = None
    is_implicit: bool = False


@dataclass
class SwcCalParamData:
    short_name: str
    ar_path: str
    type_ref: str = ""
    init_value: Optional[str] = None
    is_shared: bool = False
    pb_conditions: List[Tuple[str, int]] = field(default_factory=list)
    variant_init_values: List[Tuple[List[Tuple[str, int]], str]] = field(default_factory=list)


@dataclass
class SwcPortData:
    short_name: str
    ar_path: str
    direction: str  # "P" | "R"
    interface_ref: str = ""
    interface_kind: str = ""  # "SR" | "CS" | "MODE"
    is_service: bool = False
    is_queued: bool = False
    queue_length_by_de: Dict[str, int] = field(default_factory=dict)  # data_elem_name (or "*") -> queue length
    init_values: Dict[str, str] = field(default_factory=dict)  # data_elem_name -> init_val str
    port_arg_values: List[Tuple[str, str]] = field(default_factory=list)  # (type_ref, literal_val)
    mode_switch_ack: bool = False
    # Per data element, preserve the declared field order and any SHORT-LABELs.
    record_values: Dict[str, List[Tuple[str, str]]] = field(default_factory=dict)


@dataclass
class SwcAccessRef:
    port_ref: str
    target_ref: str  # DATA-ELEMENT / OPERATION / MODE ref
    access_kind: str  # "READ_EXPLICIT" | "READ_IMPLICIT" | "WRITE_EXPLICIT" | "WRITE_IMPLICIT" | "CALL_SYNC" | "CALL_ASYNC" | "MODE_SWITCH" | "MODE_ACCESS"

    @property
    def is_explicit(self) -> bool:
        return self.access_kind in ("READ_EXPLICIT", "WRITE_EXPLICIT", "READ", "WRITE")

    @property
    def is_implicit(self) -> bool:
        return self.access_kind in ("READ_IMPLICIT", "WRITE_IMPLICIT")


@dataclass
class SwcRunnableData:
    short_name: str
    ar_path: str
    symbol: str
    can_be_concurrent: bool = False
    reads: List[SwcAccessRef] = field(default_factory=list)
    writes: List[SwcAccessRef] = field(default_factory=list)
    calls: List[SwcAccessRef] = field(default_factory=list)
    mode_switches: List[SwcAccessRef] = field(default_factory=list)
    mode_accesses: List[SwcAccessRef] = field(default_factory=list)
    exclusive_area_refs: List[str] = field(default_factory=list)
    irv_reads: List[str] = field(default_factory=list)
    irv_writes: List[str] = field(default_factory=list)


@dataclass
class SwcEventData:
    short_name: str
    ar_path: str
    event_kind: str  # "TIMING-EVENT" | "INIT-EVENT" | "OPERATION-INVOKED-EVENT" | "DATA-RECEIVED-EVENT" | "SWC-MODE-SWITCH-EVENT" | ...
    runnable_ref: str = ""
    runnable_symbol: str = ""
    period_sec: Optional[float] = None
    port_ref: str = ""
    operation_ref: str = ""
    data_elem_ref: str = ""
    mode_group_ref: str = ""
    mode_decl_ref: str = ""
    pb_conditions: List[Tuple[str, int]] = field(default_factory=list)


@dataclass
class SwcTypeData:
    ar_path: str
    short_name: str
    category_tag: str
    is_service: bool
    ports: Dict[str, SwcPortData] = field(default_factory=dict)
    runnables: List[SwcRunnableData] = field(default_factory=list)
    events: List[SwcEventData] = field(default_factory=list)
    exclusive_areas: Dict[str, str] = field(default_factory=dict)  # ar_path -> short_name
    pims: List[SwcPimData] = field(default_factory=list)
    irvs: List[SwcIrvData] = field(default_factory=list)
    cal_params: List[SwcCalParamData] = field(default_factory=list)
    supports_multiple_instantiation: bool = False
    included_data_type_refs: List[str] = field(default_factory=list)
    data_type_mapping_refs: List[str] = field(default_factory=list)
    included_mode_group_refs: List[str] = field(default_factory=list)
    source_file: str = ""

    @property
    def runnables_by_path(self) -> Dict[str, SwcRunnableData]:
        return {r.ar_path: r for r in self.runnables}


@dataclass
class SwcPrototypeData:
    short_name: str
    ar_path: str
    type_ref: str = ""
    composition_path: str = ""
    pb_conditions: List[Tuple[str, int]] = field(default_factory=list)


@dataclass
class AssemblyConnectorData:
    short_name: str
    provider_comp_ref: str
    provider_port_ref: str
    requester_comp_ref: str
    requester_port_ref: str
    provider_comp_name: str = ""
    provider_port_name: str = ""
    requester_comp_name: str = ""
    requester_port_name: str = ""
    pb_conditions: List[Tuple[str, int]] = field(default_factory=list)


@dataclass
class PostBuildCriterionData:
    short_name: str
    ar_path: str
    compu_method_ref: str = ""


@dataclass
class PostBuildCriterionValueSetData:
    short_name: str
    ar_path: str
    values: Dict[str, int] = field(default_factory=dict)


@dataclass
class PredefinedVariantData:
    short_name: str
    ar_path: str
    value_set_refs: List[str] = field(default_factory=list)
    included_variant_refs: List[str] = field(default_factory=list)
    inline_criteria: Dict[str, int] = field(default_factory=dict)
    resolved_criteria: Dict[str, int] = field(default_factory=dict)
    resolved_criteria_by_name: Dict[str, int] = field(default_factory=dict)


@dataclass
class DelegationConnectorData:
    short_name: str
    direction: str  # "P" | "R"
    inner_comp_ref: str
    inner_port_ref: str
    outer_port_ref: str
    inner_comp_name: str = ""
    inner_port_name: str = ""
    outer_port_name: str = ""


@dataclass
class TransformationTechnologyData:
    """AUTOSAR ``TRANSFORMATION-TECHNOLOGY`` extracted from System Extract ARXML."""

    short_name: str
    ar_path: str = ""
    protocol: str = ""
    transformer_class: str = ""  # "SERIALIZER" | "SAFETY" | "SECURITY" | "CUSTOM"
    version: str = ""
    header_length_bits: int = 0
    in_place: bool = True
    e2e_profile: str = ""
    min_data_length: Optional[int] = None
    max_data_length: Optional[int] = None
    offset_bits: Optional[int] = None


@dataclass
class DataTransformationData:
    """AUTOSAR ``DATA-TRANSFORMATION`` ordered chain of transformer technologies."""

    short_name: str
    ar_path: str = ""
    execute_despite_data_unavailability: bool = False
    transformer_chain_refs: List[str] = field(default_factory=list)


@dataclass
class TransformationISignalPropsData:
    """Per-signal / per-group transformation properties (DATA-IDs, length)."""

    transformer_ref: str = ""
    data_ids: List[int] = field(default_factory=list)
    data_length_bits: Optional[int] = None


@dataclass
class SrSignalMappingData:
    context_comp_ref: str
    context_port_ref: str
    target_data_ref: str
    system_signal_ref: str
    resolved_comp_name: str = ""
    resolved_port_name: str = ""
    resolved_data_element_name: str = ""
    system_signal_name: str = ""
    is_signal_group: bool = False
    element_signal_map: Dict[str, str] = field(default_factory=dict)
    data_transformation_ref: str = ""
    pb_conditions: List[Tuple[str, int]] = field(default_factory=list)


@dataclass
class ModeGroupData:
    ar_path: str
    short_name: str
    modes: List[str] = field(default_factory=list)
    initial_mode: str = ""
    mode_values: List[Tuple[str, int]] = field(default_factory=list)
    on_transition_value: Optional[int] = None


@dataclass
class ExtractSignalData:
    """A signal belonging to a System Extract PDU, resolved to its SystemSignal."""

    short_name: str
    ar_path: str = ""
    system_signal_ref: str = ""
    system_signal_name: str = ""
    # Bit layout, when present on the I-SIGNAL-TO-I-PDU-MAPPING.
    bit_position: Optional[int] = None
    bit_size: Optional[int] = None
    byte_order: str = ""  # "BIG_ENDIAN" | "LITTLE_ENDIAN" | ""


@dataclass
class ExtractSignalGroupData:
    """An I-SIGNAL-GROUP / SYSTEM-SIGNAL-GROUP resolved to member SystemSignals."""

    short_name: str
    ar_path: str = ""
    system_signal_group_ref: str = ""
    system_signal_group_name: str = ""
    pdu_short_name: str = ""
    member_isignal_refs: List[str] = field(default_factory=list)
    member_system_signal_refs: List[str] = field(default_factory=list)
    member_system_signal_names: List[str] = field(default_factory=list)
    data_transformation_refs: List[str] = field(default_factory=list)
    transformation_props: List[TransformationISignalPropsData] = field(default_factory=list)


@dataclass
class ExtractFrameData:
    """A System Extract PDU resolved to CAN frame metadata for BSW derivation.

    ``can_id`` may be None when the Extract carries no CAN-FRAME-TRIGGERING /
    CAN-IPDU frame ID; callers then fall back to PDU short-name matching.
    """

    pdu_short_name: str
    ar_path: str = ""
    can_id: Optional[int] = None
    is_extended: bool = False
    is_fd: bool = False
    dlc: int = 0
    direction: str = ""  # "TX" | "RX" | "" (TX/RX are ECU-relative, set by the caller)
    signals: List[ExtractSignalData] = field(default_factory=list)
    signal_groups: List[ExtractSignalGroupData] = field(default_factory=list)
    ecu_directions: Dict[str, List[str]] = field(default_factory=dict)
    is_diag_tp: bool = False


class SwcSystemIndex:
    """In-memory read-only index across SWCs, interfaces, data types, connectors, and signals."""

    def __init__(self) -> None:
        self.base_types_by_path: Dict[str, str] = {}
        self.types_by_path: Dict[str, SwcDataType] = {}
        self.types_by_name: Dict[str, SwcDataType] = {}
        self.app_to_impl_type: Dict[str, str] = {}
        self.mode_request_type_map: Dict[str, str] = {}
        self.mapping_set_mode_maps: Dict[str, List[Tuple[str, str]]] = {}
        self.mapping_set_data_maps: Dict[str, List[Tuple[str, str]]] = {}
        self.constants_by_path: Dict[str, str] = {}
        self.data_constrs_by_path: Dict[str, Tuple[Optional[str], Optional[str]]] = {}
        self.compu_methods: Dict[str, List[Tuple[str, int]]] = {}
        self.compu_masks: Dict[str, List[Tuple[str, str, int]]] = {}
        self.compu_linear: Dict[str, Tuple[float, float, float]] = {}
        self.mode_groups_by_path: Dict[str, ModeGroupData] = {}
        self.interfaces_by_path: Dict[str, PortInterfaceData] = {}
        self.swc_types_by_path: Dict[str, SwcTypeData] = {}
        self.swc_types_by_name: Dict[str, SwcTypeData] = {}
        self.prototypes_by_path: Dict[str, SwcPrototypeData] = {}
        self.prototypes_by_name: Dict[str, SwcPrototypeData] = {}
        self.assembly_connectors: List[AssemblyConnectorData] = []
        self.delegation_connectors: List[DelegationConnectorData] = []
        self.sr_mappings: List[SrSignalMappingData] = []
        self.isignal_to_sys_sig: Dict[str, str] = {}
        self.isig_mapping_to_isig: Dict[str, str] = {}
        self.isig_mapping_to_sys_sig: Dict[str, str] = {}
        self.sys_sig_to_isig_mappings: Dict[str, List[str]] = {}
        self.sr_mapping_by_comp_port: Dict[Tuple[str, str], SrSignalMappingData] = {}
        self.event_by_path: Dict[str, SwcEventData] = {}
        self.event_owner_by_path: Dict[str, SwcTypeData] = {}
        self.source_files: List[str] = []
        # System Extract CAN/PDU metadata for BSW communication derivation.
        self.ecu_instances: List[str] = []
        self.ipdu_by_path: Dict[str, str] = {}  # I-SIGNAL-I-PDU ar_path -> short_name
        self.ipdu_length_by_path: Dict[str, int] = {}
        self.non_com_pdu_paths: Set[str] = set()
        self.isignal_bit_length: Dict[str, int] = {}
        self.can_frame_defs: Dict[str, Tuple[int, str, str]] = {}
        self.pdu_triggerings: Dict[str, Tuple[str, str, List[str]]] = {}
        self.comm_port_ecu_dir: Dict[str, Tuple[str, str]] = {}
        self.ipdu_group_dir_pdus: Dict[str, Tuple[str, List[str]]] = {}
        self.ecu_ipdu_group_refs: Dict[str, List[str]] = {}
        self._ipdu_ecu_dirs: Dict[str, Dict[str, List[str]]] = {}
        self._raw_frame_triggerings: List[Dict[str, object]] = []
        self.frame_by_path: Dict[str, ExtractFrameData] = {}  # frame/pdu ar_path -> metadata
        self.signal_by_isig_mapping: Dict[str, ExtractSignalData] = {}  # mapping ar_path -> signal
        self.sys_sig_group_members: Dict[str, List[str]] = {}  # SYSTEM-SIGNAL-GROUP ar_path -> member SYSTEM-SIGNAL-REFs
        self.isig_group_by_path: Dict[str, ExtractSignalGroupData] = {}  # I-SIGNAL-GROUP ar_path -> data
        self.isig_group_by_ssg: Dict[str, ExtractSignalGroupData] = {}  # SYSTEM-SIGNAL-GROUP ar_path -> data
        self.isig_group_mapping_paths: Dict[str, str] = {}  # mapping ar_path -> I-SIGNAL-GROUP ar_path
        self.sys_sig_to_isig: Dict[str, str] = {}  # SYSTEM-SIGNAL ar_path -> I-SIGNAL ar_path
        self.xfrm_tech_by_path: Dict[str, TransformationTechnologyData] = {}
        self.data_xfrm_by_path: Dict[str, DataTransformationData] = {}
        self.isig_data_xfrm_refs: Dict[str, List[str]] = {}
        self.isig_xfrm_props: Dict[str, List[TransformationISignalPropsData]] = {}
        self.pb_criteria_by_path: Dict[str, PostBuildCriterionData] = {}
        self.pb_value_sets_by_path: Dict[str, PostBuildCriterionValueSetData] = {}
        self.predefined_variants_by_path: Dict[str, PredefinedVariantData] = {}
        self.predefined_variants_by_name: Dict[str, PredefinedVariantData] = {}

    def __bool__(self) -> bool:
        return bool(
            self.swc_types_by_path
            or self.sr_mappings
            or self.assembly_connectors
            or self.ipdu_by_path
            or self.frame_by_path
            or self.isig_group_by_path
            or self.sys_sig_group_members
            or self.ecu_instances
            or self.predefined_variants_by_path
            or self.pb_criteria_by_path
        )

    @classmethod
    def load_directory(cls, system_dir: Path) -> "SwcSystemIndex":
        """Scan ``system_dir/**/*.arxml`` (excluding BSW ``*_ib_bswmd.arxml``) and finalize."""
        idx = cls()
        root_dir = Path(system_dir)
        if not root_dir.is_dir():
            return idx
        arxml_candidates: List[Path] = []
        visited_dirs: Set[Path] = set()
        for dirpath, dirnames, filenames in os.walk(root_dir, followlinks=True):
            real_dp = Path(dirpath).resolve()
            if real_dp in visited_dirs:
                dirnames[:] = []
                continue
            visited_dirs.add(real_dp)
            dirnames.sort()
            for fname in sorted(filenames):
                if fname.lower().endswith(".arxml") and not fname.lower().endswith("_ib_bswmd.arxml"):
                    p = Path(dirpath) / fname
                    if p.is_file():
                        arxml_candidates.append(p)
        arxml_files = sorted(arxml_candidates, key=lambda p: p.relative_to(root_dir).as_posix())
        for p in arxml_files:
            idx.index_file(p, rel_source=p.relative_to(root_dir).as_posix())
        idx.finalize()
        return idx

    def index_file(self, arxml_path: Path, rel_source: Optional[str] = None) -> None:
        source_label = rel_source or Path(arxml_path).as_posix()
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        try:
            tree = etree.parse(str(arxml_path), parser)
        except (etree.XMLSyntaxError, OSError, ValueError) as exc:
            logger.debug("Skipping unreadable SWC/System ARXML %s: %s", arxml_path, exc)
            return

        root = tree.getroot()
        if root is None:
            return
        if source_label not in self.source_files:
            self.source_files.append(source_label)

        for elem in root.iter():
            tag = _local(elem.tag)
            if not tag:
                continue
            if tag == "SW-BASE-TYPE":
                self._parse_base_type(elem)
            elif tag == "IMPLEMENTATION-DATA-TYPE":
                self._parse_impl_data_type(elem, source_label)
            elif tag in ("APPLICATION-PRIMITIVE-DATA-TYPE", "APPLICATION-RECORD-DATA-TYPE", "APPLICATION-ARRAY-DATA-TYPE"):
                self._parse_app_data_type(elem, source_label)
            elif tag == "DATA-TYPE-MAPPING-SET":
                self._parse_data_type_mapping_set(elem)
            elif tag == "DATA-TYPE-MAP":
                app_ref = _norm_path(_descendant_text(elem, "APPLICATION-DATA-TYPE-REF"))
                imp_ref = _norm_path(_descendant_text(elem, "IMPLEMENTATION-DATA-TYPE-REF"))
                if app_ref and imp_ref:
                    self.app_to_impl_type[app_ref] = imp_ref
            elif tag == "MODE-REQUEST-TYPE-MAP":
                mg_ref = _norm_path(
                    _descendant_text(elem, "MODE-GROUP-REF")
                    or _descendant_text(elem, "MODE-DECLARATION-GROUP-REF")
                )
                imp_ref = _norm_path(_descendant_text(elem, "IMPLEMENTATION-DATA-TYPE-REF"))
                if mg_ref and imp_ref:
                    self.mode_request_type_map[mg_ref] = imp_ref
            elif tag == "CONSTANT-SPECIFICATION":
                self._parse_constant_spec(elem)
            elif tag == "DATA-CONSTR":
                self._parse_data_constr(elem)
            elif tag == "COMPU-METHOD":
                self._parse_compu_method(elem)
            elif tag == "MODE-DECLARATION-GROUP":
                self._parse_mode_group(elem)
            elif tag == "SENDER-RECEIVER-INTERFACE":
                self._parse_sr_interface(elem)
            elif tag == "CLIENT-SERVER-INTERFACE":
                self._parse_cs_interface(elem)
            elif tag == "MODE-SWITCH-INTERFACE":
                self._parse_mode_interface(elem)
            elif tag in _SWC_TYPE_TAGS:
                self._parse_swc_type(elem, tag, source_label)
            elif tag == "COMPOSITION-SW-COMPONENT-TYPE":
                self._parse_composition(elem)
            elif tag in ("SENDER-RECEIVER-TO-SIGNAL-MAPPING", "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING"):
                self._parse_sr_mapping(elem)
            elif tag == "ECU-INSTANCE":
                sn = _child_text(elem, "SHORT-NAME")
                if sn:
                    if sn not in self.ecu_instances:
                        self.ecu_instances.append(sn)
                    grefs = [
                        _norm_path(ch.text)
                        for ch in elem.iter()
                        if _local(ch.tag) == "ASSOCIATED-COM-I-PDU-GROUP-REF" and ch.text and ch.text.strip()
                    ]
                    if grefs:
                        self.ecu_ipdu_group_refs.setdefault(sn, []).extend(grefs)
            elif tag in ("FRAME-PORT", "I-PDU-PORT"):
                p = _norm_path(_ar_path(elem))
                raw_dir = (_child_text(elem, "COMMUNICATION-DIRECTION") or "").upper()
                norm_dir = "TX" if raw_dir == "OUT" else ("RX" if raw_dir == "IN" else "")
                ecu_sn = _ancestor_ecu_name(elem)
                if p and ecu_sn and norm_dir:
                    self.comm_port_ecu_dir[p] = (ecu_sn, norm_dir)
            elif tag == "I-SIGNAL-I-PDU-GROUP":
                p = _norm_path(_ar_path(elem))
                raw_dir = (_child_text(elem, "COMMUNICATION-DIRECTION") or "").upper()
                norm_dir = "TX" if raw_dir == "OUT" else ("RX" if raw_dir == "IN" else "")
                if p and norm_dir:
                    pdu_refs = [
                        _norm_path(ch.text)
                        for ch in elem.iter()
                        if _local(ch.tag) == "I-SIGNAL-I-PDU-REF" and ch.text and ch.text.strip()
                    ]
                    self.ipdu_group_dir_pdus[p] = (norm_dir, pdu_refs)
            elif tag == "SYSTEM-SIGNAL-GROUP":
                p = _norm_path(_ar_path(elem))
                if p:
                    srefs: List[str] = []
                    for sub in elem.iter():
                        if _local(sub.tag) == "SYSTEM-SIGNAL-REF" and sub.text:
                            sr = _norm_path(sub.text)
                            if sr and sr not in srefs:
                                srefs.append(sr)
                    self.sys_sig_group_members[p] = srefs
            elif tag == "TRANSFORMATION-TECHNOLOGY":
                self._parse_transformation_technology(elem)
            elif tag == "DATA-TRANSFORMATION":
                self._parse_data_transformation(elem)
            elif tag == "I-SIGNAL":
                p = _norm_path(_ar_path(elem))
                sys_ref = _norm_path(_descendant_text(elem, "SYSTEM-SIGNAL-REF"))
                if p and sys_ref:
                    self.isignal_to_sys_sig[p] = sys_ref
                bit_len = _child_int(elem, "LENGTH")
                if p and bit_len is not None:
                    self.isignal_bit_length[p] = bit_len
                if p:
                    x_refs, x_props = self._extract_xfrm_refs_and_props(elem)
                    if x_refs:
                        self.isig_data_xfrm_refs[p] = x_refs
                    if x_props:
                        self.isig_xfrm_props[p] = x_props
            elif tag == "I-SIGNAL-GROUP":
                p = _norm_path(_ar_path(elem))
                if p:
                    sn = _child_text(elem, "SHORT-NAME") or _ar_leaf(p)
                    ssg_ref = _norm_path(_descendant_text(elem, "SYSTEM-SIGNAL-GROUP-REF"))
                    irefs: List[str] = []
                    for sub in elem.iter():
                        if _local(sub.tag) == "I-SIGNAL-REF" and sub.text:
                            ir = _norm_path(sub.text)
                            if ir and ir not in irefs:
                                irefs.append(ir)
                    x_refs, x_props = self._extract_xfrm_refs_and_props(elem)
                    self.isig_group_by_path[p] = ExtractSignalGroupData(
                        short_name=sn,
                        ar_path=p,
                        system_signal_group_ref=ssg_ref,
                        system_signal_group_name=_ar_leaf(ssg_ref),
                        member_isignal_refs=irefs,
                        data_transformation_refs=x_refs,
                        transformation_props=x_props,
                    )
            elif tag == "I-SIGNAL-I-PDU":
                p = _norm_path(_ar_path(elem))
                if p:
                    self.ipdu_by_path[p] = _child_text(elem, "SHORT-NAME") or _ar_leaf(p)
                    pdu_len = _child_int(elem, "LENGTH")
                    if pdu_len is not None:
                        self.ipdu_length_by_path[p] = pdu_len
            elif tag in ("DCM-I-PDU", "N-PDU"):
                p = _norm_path(_ar_path(elem))
                if p:
                    self.non_com_pdu_paths.add(p)
            elif tag == "CAN-FRAME":
                p = _norm_path(_ar_path(elem))
                if p:
                    flen = _child_int(elem, "LENGTH")
                    if flen is None:
                        flen = _child_int(elem, "FRAME-LENGTH")
                    pdu_ref = ""
                    pdu_dest = ""
                    for ch in elem.iter():
                        if _local(ch.tag) == "PDU-REF" and ch.text and ch.text.strip():
                            pdu_ref = _norm_path(ch.text)
                            pdu_dest = (ch.get("DEST") or "").upper()
                            break
                    self.can_frame_defs[p] = (flen or 0, pdu_ref, pdu_dest)
            elif tag == "PDU-TRIGGERING":
                p = _norm_path(_ar_path(elem))
                if p:
                    ipdu_ref = ""
                    ipdu_dest = ""
                    port_refs: List[str] = []
                    for ch in elem.iter():
                        ctag = _local(ch.tag)
                        if ctag == "I-PDU-REF" and ch.text and ch.text.strip() and not ipdu_ref:
                            ipdu_ref = _norm_path(ch.text)
                            ipdu_dest = (ch.get("DEST") or "").upper()
                        elif ctag == "I-PDU-PORT-REF" and ch.text and ch.text.strip():
                            pr = _norm_path(ch.text)
                            if pr and pr not in port_refs:
                                port_refs.append(pr)
                    self.pdu_triggerings[p] = (ipdu_ref, ipdu_dest, port_refs)
            elif tag == "I-SIGNAL-TO-I-PDU-MAPPING":
                p = _norm_path(_ar_path(elem))
                isig_ref = _norm_path(_descendant_text(elem, "I-SIGNAL-REF"))
                grp_ref = _norm_path(_descendant_text(elem, "I-SIGNAL-GROUP-REF"))
                if p:
                    if grp_ref and not isig_ref:
                        self.isig_group_mapping_paths[p] = grp_ref
                    else:
                        self.isig_mapping_to_isig[p] = isig_ref
                        bit_pos = _descendant_int(elem, "START-POSITION")
                        if bit_pos is None:
                            bit_pos = _descendant_int(elem, "BIT-POSITION")
                        byte_order = _normalize_byte_order(
                            _child_text(elem, "PACKING-BYTE-ORDER")
                            or _child_text(elem, "BYTE-ORDER")
                            or ""
                        )
                        sig = ExtractSignalData(
                            short_name=_child_text(elem, "SHORT-NAME") or _ar_leaf(p),
                            ar_path=p,
                            system_signal_ref="",
                            bit_position=bit_pos,
                            bit_size=_descendant_int(elem, "SIGNAL-LENGTH"),
                            byte_order=byte_order,
                        )
                        self.signal_by_isig_mapping[p] = sig
            elif tag == "CAN-IPDU":
                p = _norm_path(_ar_path(elem))
                if p:
                    dlc = _descendant_int(elem, "LENGTH") or 0
                    # CAN-IPDU is the PDU layer; the frame layer may carry the CAN ID.
                    self.ipdu_by_path[p] = _child_text(elem, "SHORT-NAME") or _ar_leaf(p)
                    if dlc:
                        self.ipdu_length_by_path.setdefault(p, dlc)
                    if p not in self.frame_by_path or self.frame_by_path[p].dlc == 0:
                        self.frame_by_path[p] = ExtractFrameData(
                            pdu_short_name=_child_text(elem, "SHORT-NAME") or _ar_leaf(p),
                            ar_path=p,
                            is_fd=(dlc > 8),
                            dlc=dlc,
                        )
            elif tag == "CAN-FRAME-TRIGGERING":
                self._parse_can_frame_triggering(elem)
            elif tag == "POST-BUILD-VARIANT-CRITERION":
                self._parse_pb_criterion(elem)
            elif tag == "POST-BUILD-VARIANT-CRITERION-VALUE-SET":
                self._parse_pb_value_set(elem)
            elif tag == "PREDEFINED-VARIANT":
                self._parse_predefined_variant(elem)

    def finalize(self) -> None:
        # Link COMPU-METHOD literals onto data types regardless of file parse order
        compu_by_leaf: Dict[str, List[Tuple[str, int]]] = {}
        for cm_path, lits in self.compu_methods.items():
            leaf = _ar_leaf(cm_path)
            if leaf:
                compu_by_leaf.setdefault(leaf, lits)

        for dt in self.types_by_path.values():
            if dt.compu_method_ref and not dt.compu_literals:
                lits = self.compu_methods.get(dt.compu_method_ref) or compu_by_leaf.get(_ar_leaf(dt.compu_method_ref))
                if lits:
                    dt.compu_literals = list(lits)

        for app_ref, imp_ref in self.app_to_impl_type.items():
            app_dt = self.types_by_path.get(app_ref)
            imp_dt = self.types_by_path.get(imp_ref)
            if app_dt is not None and imp_dt is not None and app_dt.compu_literals and not imp_dt.compu_literals:
                imp_dt.compu_literals = list(app_dt.compu_literals)

        # Resolve I-SIGNAL-TO-I-PDU-MAPPING -> SYSTEM-SIGNAL and backfill I-SIGNAL LENGTH
        for mpath, isig_path in self.isig_mapping_to_isig.items():
            sys_sig = self.isignal_to_sys_sig.get(isig_path)
            if not sys_sig and isig_path:
                sys_sig = isig_path
            if sys_sig:
                self.isig_mapping_to_sys_sig[mpath] = sys_sig
                self.sys_sig_to_isig_mappings.setdefault(sys_sig, []).append(mpath)
            sig_obj = self.signal_by_isig_mapping.get(mpath)
            if sig_obj is not None and sig_obj.bit_size is None and isig_path in self.isignal_bit_length:
                sig_obj.bit_size = self.isignal_bit_length[isig_path]

        for mpath, grp_ref in self.isig_group_mapping_paths.items():
            grp = self.isig_group_by_path.get(grp_ref)
            sys_sig = (
                grp.system_signal_group_ref
                if grp is not None and grp.system_signal_group_ref
                else grp_ref
            )
            if sys_sig:
                self.isig_mapping_to_sys_sig[mpath] = sys_sig
                self.sys_sig_to_isig_mappings.setdefault(sys_sig, []).append(mpath)

        self.sys_sig_to_isig.clear()
        for ipath, sref in self.isignal_to_sys_sig.items():
            if sref:
                self.sys_sig_to_isig.setdefault(sref, ipath)

        self.isig_group_by_ssg.clear()
        for grp in self.isig_group_by_path.values():
            resolved_refs: List[str] = []
            for iref in grp.member_isignal_refs:
                sref = self.isignal_to_sys_sig.get(iref, iref)
                if sref and sref not in resolved_refs:
                    resolved_refs.append(sref)
            if grp.system_signal_group_ref:
                for sref in self.sys_sig_group_members.get(grp.system_signal_group_ref, []):
                    if sref and sref not in resolved_refs:
                        resolved_refs.append(sref)
                self.isig_group_by_ssg.setdefault(grp.system_signal_group_ref, grp)
            grp.member_system_signal_refs = resolved_refs
            grp.member_system_signal_names = [
                _ar_leaf(r) for r in resolved_refs if _ar_leaf(r)
            ]

        # Build ECU-relative directions per I-PDU path from PDU-TRIGGERING ports & I-SIGNAL-I-PDU-GROUP
        ipdu_ecu_dirs: Dict[str, Dict[str, List[str]]] = {}

        def _add_ecu_dir(pdu_p: str, ecu_sn: str, d: str) -> None:
            if not (pdu_p and ecu_sn and d):
                return
            per_ecu = ipdu_ecu_dirs.setdefault(pdu_p, {})
            d_list = per_ecu.setdefault(ecu_sn, [])
            if d not in d_list:
                d_list.append(d)
                d_list.sort()

        for pt_ipdu, _pt_dest, pt_ports in self.pdu_triggerings.values():
            if not pt_ipdu:
                continue
            for pr in pt_ports:
                hit = self.comm_port_ecu_dir.get(pr)
                if hit is not None:
                    _add_ecu_dir(pt_ipdu, hit[0], hit[1])

        for ecu_sn, grefs in self.ecu_ipdu_group_refs.items():
            for gref in grefs:
                grp_info = self.ipdu_group_dir_pdus.get(gref)
                if grp_info is None:
                    continue
                gdir, gpdu_refs = grp_info
                for pdu_p in gpdu_refs:
                    _add_ecu_dir(pdu_p, ecu_sn, gdir)

        self._ipdu_ecu_dirs = ipdu_ecu_dirs

        # Resolve deferred CAN-FRAME-TRIGGERING entries against CAN-FRAME / PDU-TRIGGERING / PORTS
        for raw in self._raw_frame_triggerings:
            frame_path = str(raw["frame_path"])
            can_id = raw["can_id"]  # Optional[int]
            pdu_ref = str(raw["direct_pdu_ref"])
            pdu_dest = ""
            dlc = int(raw["direct_dlc"] or 0)
            port_refs = list(raw["frame_port_refs"])

            frame_ref = str(raw["frame_ref"])
            if frame_ref and frame_ref in self.can_frame_defs:
                cf_len, cf_pdu, cf_dest = self.can_frame_defs[frame_ref]
                if not dlc and cf_len:
                    dlc = cf_len
                if not pdu_ref and cf_pdu:
                    pdu_ref = cf_pdu
                    pdu_dest = cf_dest

            for pt_ref in raw["pdu_trig_refs"]:
                pt = self.pdu_triggerings.get(pt_ref)
                if pt is None:
                    continue
                pt_pdu, pt_dest, pt_ports = pt
                for pr in pt_ports:
                    if pr not in port_refs:
                        port_refs.append(pr)
                if pt_pdu and (not pdu_ref or pt_dest == "I-SIGNAL-I-PDU"):
                    pdu_ref = pt_pdu
                    pdu_dest = pt_dest

            if not dlc and pdu_ref in self.ipdu_length_by_path:
                dlc = self.ipdu_length_by_path[pdu_ref]

            is_diag_tp = bool(
                pdu_dest in ("DCM-I-PDU", "N-PDU") or pdu_ref in self.non_com_pdu_paths
            )
            ecu_dirs: Dict[str, List[str]] = {}
            for pr in port_refs:
                hit = self.comm_port_ecu_dir.get(pr)
                if hit is not None:
                    d_list = ecu_dirs.setdefault(hit[0], [])
                    if hit[1] not in d_list:
                        d_list.append(hit[1])
                        d_list.sort()
            if pdu_ref and pdu_ref in ipdu_ecu_dirs:
                for ecu_sn, dirs in ipdu_ecu_dirs[pdu_ref].items():
                    d_list = ecu_dirs.setdefault(ecu_sn, [])
                    for d in dirs:
                        if d not in d_list:
                            d_list.append(d)
                    d_list.sort()

            addr_mode = str(raw["addressing_mode"])
            frame_type = str(raw["frame_type"])
            is_fd = bool(raw["fd_support"] or ("FD" in frame_type) or (dlc > 8))
            is_ext = bool(
                ("EXTENDED" in addr_mode)
                or ("EXTENDED" in frame_type)
                or (can_id is not None and can_id > 0x7FF)
            )
            target_path = pdu_ref or frame_path
            prev = self.frame_by_path.get(target_path)
            if prev is not None:
                eff_dlc = dlc if dlc else prev.dlc
                eff_can_id = can_id if can_id is not None else prev.can_id
                merged_dirs: Dict[str, List[str]] = {k: list(v) for k, v in prev.ecu_directions.items()}
                for ecu_sn, dirs in ecu_dirs.items():
                    d_list = merged_dirs.setdefault(ecu_sn, [])
                    for d in dirs:
                        if d not in d_list:
                            d_list.append(d)
                    d_list.sort()
                self.frame_by_path[target_path] = ExtractFrameData(
                    pdu_short_name=_ar_leaf(target_path),
                    ar_path=target_path,
                    can_id=eff_can_id,
                    is_extended=bool(is_ext or prev.is_extended),
                    is_fd=bool(is_fd or prev.is_fd or eff_dlc > 8),
                    dlc=eff_dlc,
                    direction=prev.direction,
                    ecu_directions=merged_dirs,
                    is_diag_tp=bool(is_diag_tp or prev.is_diag_tp),
                )
            else:
                self.frame_by_path[target_path] = ExtractFrameData(
                    pdu_short_name=_ar_leaf(target_path),
                    ar_path=target_path,
                    can_id=can_id,
                    is_extended=is_ext,
                    is_fd=is_fd,
                    dlc=dlc or 0,
                    ecu_directions=ecu_dirs,
                    is_diag_tp=is_diag_tp,
                )

        # Link delegation connectors (outer composition port -> inner SWC prototype + port)
        deleg_by_outer: Dict[str, DelegationConnectorData] = {}
        for dc in self.delegation_connectors:
            dc.inner_comp_name = _ar_leaf(dc.inner_comp_ref)
            dc.inner_port_name = _ar_leaf(dc.inner_port_ref)
            dc.outer_port_name = _ar_leaf(dc.outer_port_ref)
            if dc.outer_port_ref:
                deleg_by_outer[_norm_path(dc.outer_port_ref)] = dc

        # Resolve SR signal mappings
        self.sr_mapping_by_comp_port.clear()
        for m in self.sr_mappings:
            deleg = deleg_by_outer.get(_norm_path(m.context_port_ref))
            if deleg is not None:
                m.resolved_comp_name = deleg.inner_comp_name
                m.resolved_port_name = deleg.inner_port_name
            else:
                m.resolved_comp_name = _ar_leaf(m.context_comp_ref)
                m.resolved_port_name = _ar_leaf(m.context_port_ref)
            m.resolved_data_element_name = _ar_leaf(m.target_data_ref)
            m.system_signal_name = _ar_leaf(m.system_signal_ref)
            if m.resolved_comp_name and m.resolved_port_name:
                key = (m.resolved_comp_name, m.resolved_port_name)
                if key not in self.sr_mapping_by_comp_port or not m.pb_conditions:
                    self.sr_mapping_by_comp_port[key] = m

        # Resolve PredefinedVariant criterion values (recursive INCLUDED-VARIANT-REF + VALUE-SET overrides)
        vs_by_name: Dict[str, PostBuildCriterionValueSetData] = {}
        for _vsp, _vso in self.pb_value_sets_by_path.items():
            if _vso.short_name:
                vs_by_name.setdefault(_vso.short_name, _vso)

        def _resolve_pv_criteria(pv: PredefinedVariantData, visiting: Set[str]) -> Tuple[Dict[str, int], Dict[str, int]]:
            if pv.ar_path in visiting:
                return {}, {}
            visiting.add(pv.ar_path)
            by_path: Dict[str, int] = {}
            by_name: Dict[str, int] = {}
            for inc_ref in pv.included_variant_refs:
                inc = self.predefined_variants_by_path.get(_norm_path(inc_ref)) or self.predefined_variants_by_name.get(_ar_leaf(inc_ref))
                if inc is not None:
                    sub_p, sub_n = _resolve_pv_criteria(inc, visiting)
                    by_path.update(sub_p)
                    by_name.update(sub_n)
            for vs_ref in pv.value_set_refs:
                vs = self.pb_value_sets_by_path.get(_norm_path(vs_ref)) or vs_by_name.get(_ar_leaf(vs_ref))
                if vs is not None:
                    for cpath, cval in vs.values.items():
                        by_path[cpath] = cval
                        cleaf = _ar_leaf(cpath)
                        if cleaf:
                            by_name[cleaf] = cval
            for cpath, cval in pv.inline_criteria.items():
                by_path[cpath] = cval
                cleaf = _ar_leaf(cpath)
                if cleaf:
                    by_name[cleaf] = cval
            visiting.discard(pv.ar_path)
            return by_path, by_name

        for pv in self.predefined_variants_by_path.values():
            rp, rn = _resolve_pv_criteria(pv, set())
            pv.resolved_criteria = rp
            pv.resolved_criteria_by_name = rn

        # Populate assembly connector leaf names & resolve interface kinds/mode group names on SWC ports
        for ac in self.assembly_connectors:
            ac.provider_comp_name = _ar_leaf(ac.provider_comp_ref)
            ac.provider_port_name = _ar_leaf(ac.provider_port_ref)
            ac.requester_comp_name = _ar_leaf(ac.requester_comp_ref)
            ac.requester_port_name = _ar_leaf(ac.requester_port_ref)

        for iface in self.interfaces_by_path.values():
            if iface.kind == "MODE" and iface.mode_group_ref:
                mg = self.mode_groups_by_path.get(_norm_path(iface.mode_group_ref))
                if mg is not None:
                    iface.mode_group_name = mg.short_name

        for swc in self.swc_types_by_path.values():
            for port in swc.ports.values():
                iface = self.interfaces_by_path.get(_norm_path(port.interface_ref))
                if iface is not None:
                    port.interface_kind = iface.kind
                    port.is_service = iface.is_service
                    if any(de.is_queued for de in iface.data_elements.values()):
                        port.is_queued = True
            run_map = swc.runnables_by_path
            for ev in swc.events:
                r = run_map.get(_norm_path(ev.runnable_ref))
                if r is not None:
                    ev.runnable_symbol = r.symbol or r.short_name
                elif ev.runnable_ref:
                    ev.runnable_symbol = _ar_leaf(ev.runnable_ref)

    def ipdu_frame(self, pdu_ref: str) -> Optional[ExtractFrameData]:
        """Return resolved frame metadata for an I-SIGNAL-I-PDU path, if any."""
        pdu_path = _norm_path(pdu_ref)
        direct = self.frame_by_path.get(pdu_path)
        if direct is not None:
            return direct
        for f in self.frame_by_path.values():
            if f.pdu_short_name and f.pdu_short_name == _ar_leaf(pdu_path):
                return f
        if pdu_path in self.ipdu_by_path:
            return ExtractFrameData(
                pdu_short_name=self.ipdu_by_path[pdu_path],
                ar_path=pdu_path,
            )
        return None

    def _build_ipdu_frames(self, include_diag_tp: bool = False) -> List[ExtractFrameData]:
        """List normalized Extract frames (PDU + signals, without signal group attachment)."""
        by_pdu: Dict[str, ExtractFrameData] = {}
        for f in self.frame_by_path.values():
            if f.is_diag_tp and not include_diag_tp:
                continue
            key = f.pdu_short_name or _ar_leaf(f.ar_path)
            if not key:
                continue
            prev = by_pdu.get(key)
            if prev is None:
                by_pdu[key] = f
            elif f.can_id is not None or f.dlc or f.ecu_directions:
                # Preserve DLC / FD info / ECU directions across CAN-IPDU and triggering records.
                eff_dlc = f.dlc if f.dlc else prev.dlc
                eff_can_id = f.can_id if f.can_id is not None else prev.can_id
                merged_dirs: Dict[str, List[str]] = {k: list(v) for k, v in prev.ecu_directions.items()}
                for ecu_sn, dirs in f.ecu_directions.items():
                    d_list = merged_dirs.setdefault(ecu_sn, [])
                    for d in dirs:
                        if d not in d_list:
                            d_list.append(d)
                    d_list.sort()
                by_pdu[key] = ExtractFrameData(
                    pdu_short_name=f.pdu_short_name,
                    ar_path=f.ar_path,
                    can_id=eff_can_id,
                    is_extended=bool(f.is_extended or prev.is_extended),
                    is_fd=bool(f.is_fd or prev.is_fd or eff_dlc > 8),
                    dlc=eff_dlc,
                    direction=f.direction or prev.direction,
                    ecu_directions=merged_dirs,
                    is_diag_tp=bool(f.is_diag_tp or prev.is_diag_tp),
                )
        for pdu_path, pdu_name in self.ipdu_by_path.items():
            if pdu_path in self.non_com_pdu_paths and not include_diag_tp:
                continue
            if pdu_name and pdu_name not in by_pdu:
                dlc = self.ipdu_length_by_path.get(pdu_path, 0)
                by_pdu[pdu_name] = ExtractFrameData(
                    pdu_short_name=pdu_name,
                    ar_path=pdu_path,
                    is_fd=(dlc > 8),
                    dlc=dlc,
                    ecu_directions={k: list(v) for k, v in self._ipdu_ecu_dirs.get(pdu_path, {}).items()},
                )
        out = []
        for f in by_pdu.values():
            signals: List[ExtractSignalData] = []
            for mp, isig in self.isig_mapping_to_isig.items():
                if not self._mapping_under_pdu(mp, f):
                    continue
                sig = self.signal_by_isig_mapping.get(mp) or ExtractSignalData(
                    short_name=_ar_leaf(mp),
                    ar_path=mp,
                )
                if sig.bit_size is None and isig in self.isignal_bit_length:
                    sig.bit_size = self.isignal_bit_length[isig]
                sig.system_signal_ref = self.isig_mapping_to_sys_sig.get(mp, "")
                sig.system_signal_name = _ar_leaf(sig.system_signal_ref)
                signals.append(sig)
            f.signals = sorted(signals, key=lambda s: (s.bit_position is None, s.bit_position or 0, s.short_name))
            out.append(f)
        return out

    def _resolve_signal_groups(self, frames: List[ExtractFrameData]) -> List[ExtractSignalGroupData]:
        groups: List[ExtractSignalGroupData] = []
        seen_ssg: set = set()
        for grp in self.isig_group_by_path.values():
            groups.append(
                ExtractSignalGroupData(
                    short_name=grp.short_name,
                    ar_path=grp.ar_path,
                    system_signal_group_ref=grp.system_signal_group_ref,
                    system_signal_group_name=grp.system_signal_group_name,
                    member_isignal_refs=list(grp.member_isignal_refs),
                    member_system_signal_refs=list(grp.member_system_signal_refs),
                    member_system_signal_names=list(grp.member_system_signal_names),
                )
            )
            if grp.system_signal_group_ref:
                seen_ssg.add(grp.system_signal_group_ref)

        for ssg_path, s_refs in self.sys_sig_group_members.items():
            if ssg_path in seen_ssg:
                continue
            groups.append(
                ExtractSignalGroupData(
                    short_name=_ar_leaf(ssg_path),
                    ar_path=ssg_path,
                    system_signal_group_ref=ssg_path,
                    system_signal_group_name=_ar_leaf(ssg_path),
                    member_system_signal_refs=list(s_refs),
                    member_system_signal_names=[_ar_leaf(r) for r in s_refs if _ar_leaf(r)],
                )
            )

        for grp in groups:
            pdu_name = ""
            for mpath, grp_ref in self.isig_group_mapping_paths.items():
                if grp_ref != grp.ar_path and (not grp.system_signal_group_ref or grp_ref != grp.system_signal_group_ref):
                    continue
                for f in frames:
                    if self._mapping_under_pdu(mpath, f):
                        pdu_name = f.pdu_short_name
                        break
                if pdu_name:
                    break
            if not pdu_name and grp.member_system_signal_names:
                member_set = set(grp.member_system_signal_names)
                for f in frames:
                    if any((s.system_signal_name in member_set or s.short_name in member_set) for s in f.signals):
                        pdu_name = f.pdu_short_name
                        break
            grp.pdu_short_name = pdu_name
        return groups

    def ipdu_frames(self, include_diag_tp: bool = False) -> List[ExtractFrameData]:
        """List normalized Extract frames (PDU + optional CAN metadata & signal groups)."""
        out = self._build_ipdu_frames(include_diag_tp=include_diag_tp)
        all_groups = self._resolve_signal_groups(out)
        groups_by_pdu: Dict[str, List[ExtractSignalGroupData]] = {}
        for g in all_groups:
            if g.pdu_short_name:
                groups_by_pdu.setdefault(g.pdu_short_name, []).append(g)
        for f in out:
            f.signal_groups = groups_by_pdu.get(f.pdu_short_name, [])
        return out

    def signal_groups(self) -> List[ExtractSignalGroupData]:
        """List resolved I-SIGNAL-GROUP / SYSTEM-SIGNAL-GROUP entries across the Extract."""
        return self._resolve_signal_groups(self._build_ipdu_frames())

    def _mapping_under_pdu(self, mapping_path: str, frame: ExtractFrameData) -> bool:
        """Best-effort: is ``mapping_path`` a child of ``frame``'s PDU path?"""
        for ipdu_path, ipdu_name in self.ipdu_by_path.items():
            if ipdu_name == frame.pdu_short_name and ipdu_path and mapping_path.startswith(ipdu_path + "/"):
                return True
        pdu_path = frame.ar_path
        if pdu_path and mapping_path.startswith(pdu_path + "/"):
            return True
        leaf = _ar_leaf(mapping_path)
        if not (frame.pdu_short_name and leaf):
            return False
        segments = mapping_path.strip("/").split("/")
        return frame.pdu_short_name in segments

    def resolve_impl_type(self, type_ref: Optional[str]) -> Optional[SwcDataType]:
        ref = _norm_path(type_ref)
        if not ref:
            return None
        if ref in self.app_to_impl_type:
            ref = self.app_to_impl_type[ref]
        dt = self.types_by_path.get(ref)
        if dt is None:
            dt = self.types_by_name.get(_ar_leaf(ref))
        return dt

    def resolve_c_type_name(self, type_ref: Optional[str], fallback: str = "uint8") -> str:
        if not type_ref:
            return fallback
        dt = self.resolve_impl_type(type_ref)
        if dt is not None:
            if dt.category == "TYPE_REFERENCE" and dt.impl_type_ref:
                leaf_impl = _ar_leaf(dt.impl_type_ref)
                # Preserve named typedef unless pointing directly to a SwcDataType we generate
                return dt.short_name or leaf_impl or fallback
            if dt.category == "VALUE" and dt.native_decl:
                return dt.short_name or dt.native_decl
            return dt.short_name or fallback
        leaf = _ar_leaf(type_ref)
        return leaf or fallback

    def resolve_swc_type_for_instance(self, instance_ref: Optional[str], fallback_name: str = "") -> Optional[SwcTypeData]:
        return self.resolve_swc_type_with_method(instance_ref, fallback_name)[0]

    def resolve_swc_type_with_method(
        self, instance_ref: Optional[str], fallback_name: str = ""
    ) -> Tuple[Optional[SwcTypeData], str]:
        """Resolve the SWC type and report how: ``reference``, ``name_fallback`` or ``none``."""
        norm = _norm_path(instance_ref)
        method = "reference"
        proto = self.prototypes_by_path.get(norm)
        if proto is None and norm:
            proto = self.prototypes_by_name.get(_ar_leaf(norm))
        if proto is None and fallback_name:
            proto = self.prototypes_by_name.get(fallback_name)
            if proto is not None:
                method = "name_fallback"
        if proto is not None and proto.type_ref:
            swc = self.swc_types_by_path.get(_norm_path(proto.type_ref))
            if swc is not None:
                return swc, method
            swc = self.swc_types_by_name.get(_ar_leaf(proto.type_ref))
            if swc is not None:
                return swc, method
        for cand in (_ar_leaf(norm), fallback_name):
            if cand and cand in self.swc_types_by_name:
                return self.swc_types_by_name[cand], "name_fallback"
            base = cand[:-4] if cand.endswith("_swc") else cand
            if base and base in self.swc_types_by_name:
                return self.swc_types_by_name[base], "name_fallback"
        return None, "none"

    def resolve_system_signal_for_com_ref(self, com_sys_ref: Optional[str]) -> str:
        """Resolve ComSystemTemplateSystemSignalRef (`/PDU/...` or `/Signal/...`) to normalized `/Signal/...`."""
        norm = _norm_path(com_sys_ref)
        if not norm:
            return ""
        if norm in self.isig_mapping_to_sys_sig:
            return self.isig_mapping_to_sys_sig[norm]
        if norm in self.isignal_to_sys_sig:
            return self.isignal_to_sys_sig[norm]
        if norm in self.isig_group_by_path and self.isig_group_by_path[norm].system_signal_group_ref:
            return self.isig_group_by_path[norm].system_signal_group_ref
        return norm

    # ------------------------------------------------------------------
    # XML Parsers
    # ------------------------------------------------------------------

    def _parse_base_type(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        decl = _child_text(elem, "NATIVE-DECLARATION") or _child_text(elem, "SHORT-NAME")
        if p and decl:
            self.base_types_by_path[p] = decl

    def _parse_impl_data_type(self, elem: etree._Element, source_file: str) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        cat = (_child_text(elem, "CATEGORY") or "VALUE").upper()
        base_ref = _norm_path(_descendant_text(elem, "BASE-TYPE-REF"))
        impl_ref = _norm_path(_descendant_text(elem, "IMPLEMENTATION-DATA-TYPE-REF"))
        if cat == "DATA_REFERENCE":
            target_base = self.base_types_by_path.get(base_ref, "")
            if not target_base:
                leaf_base = _ar_leaf(base_ref)
                target_base = leaf_base if leaf_base and not leaf_base.startswith("dtRef") else "void"
            impl_policy = (_descendant_text(elem, "SW-IMPL-POLICY") or "").strip().upper()
            base_clean = target_base.rstrip("*").strip() or "void"
            native = f"const {base_clean} *" if impl_policy == "CONST" else f"{base_clean} *"
        else:
            native = self.base_types_by_path.get(base_ref, _ar_leaf(base_ref)) if base_ref else ""

        array_size: Optional[int] = None
        elem_type_ref = ""
        fields: List[StructFieldDef] = []
        sub_el = next((ch for ch in elem if _local(ch.tag) == "SUB-ELEMENTS"), None)
        if sub_el is not None:
            for item in sub_el:
                if _local(item.tag) != "IMPLEMENTATION-DATA-TYPE-ELEMENT":
                    continue
                fname = _child_text(item, "SHORT-NAME") or ""
                fref = _norm_path(_descendant_text(item, "IMPLEMENTATION-DATA-TYPE-REF") or _descendant_text(item, "BASE-TYPE-REF"))
                asize_raw = _descendant_text(item, "ARRAY-SIZE")
                asize: Optional[int] = None
                if asize_raw and asize_raw.isdigit():
                    asize = int(asize_raw)
                if cat == "ARRAY":
                    array_size = asize
                    elem_type_ref = fref
                elif fname:
                    fields.append(StructFieldDef(name=fname, type_ref=fref, array_size=asize))

        sw_props_el = next((ch for ch in elem if _local(ch.tag) == "SW-DATA-DEF-PROPS"), None)
        compu_ref = _norm_path(_descendant_text(sw_props_el, "COMPU-METHOD-REF")) if sw_props_el is not None else ""
        constr_ref = _norm_path(_descendant_text(sw_props_el, "DATA-CONSTR-REF")) if sw_props_el is not None else ""
        type_emitter = (_child_text(elem, "TYPE-EMITTER") or "").strip()

        dt = SwcDataType(
            ar_path=p,
            short_name=sn,
            category=cat,
            base_type_ref=base_ref,
            native_decl=native,
            impl_type_ref=impl_ref,
            array_size=array_size,
            element_type_ref=elem_type_ref,
            fields=fields,
            compu_method_ref=compu_ref,
            data_constr_ref=constr_ref,
            type_emitter=type_emitter,
            source_file=source_file,
        )
        self.types_by_path[p] = dt
        self.types_by_name.setdefault(sn, dt)

    def _parse_app_data_type(self, elem: etree._Element, source_file: str) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        sw_props_el = next((ch for ch in elem if _local(ch.tag) == "SW-DATA-DEF-PROPS"), None)
        compu_ref = _norm_path(_descendant_text(sw_props_el, "COMPU-METHOD-REF")) if sw_props_el is not None else ""
        constr_ref = _norm_path(_descendant_text(sw_props_el, "DATA-CONSTR-REF")) if sw_props_el is not None else ""
        dt = SwcDataType(
            ar_path=p,
            short_name=sn,
            category="APPLICATION",
            compu_method_ref=compu_ref,
            data_constr_ref=constr_ref,
            source_file=source_file,
        )
        self.types_by_path[p] = dt
        self.types_by_name.setdefault(sn, dt)

    def _parse_constant_spec(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        if not p:
            return
        val = _descendant_text(elem, "VALUE")
        if val is not None:
            self.constants_by_path[p] = val

    def _parse_data_constr(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        if not p:
            return
        for ch in elem.iter():
            if _local(ch.tag) == "INTERNAL-CONSTRS":
                lo = _child_text(ch, "LOWER-LIMIT")
                hi = _child_text(ch, "UPPER-LIMIT")
                if lo is not None or hi is not None:
                    self.data_constrs_by_path[p] = (lo, hi)
                    return

    def _parse_data_type_mapping_set(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        if not p:
            return
        mode_maps = self.mapping_set_mode_maps.setdefault(p, [])
        data_maps = self.mapping_set_data_maps.setdefault(p, [])
        for ch in elem.iter():
            tag = _local(ch.tag)
            if tag == "MODE-REQUEST-TYPE-MAP":
                mg_ref = _norm_path(
                    _descendant_text(ch, "MODE-GROUP-REF")
                    or _descendant_text(ch, "MODE-DECLARATION-GROUP-REF")
                )
                imp_ref = _norm_path(_descendant_text(ch, "IMPLEMENTATION-DATA-TYPE-REF"))
                if imp_ref and mg_ref and (imp_ref, mg_ref) not in mode_maps:
                    mode_maps.append((imp_ref, mg_ref))
            elif tag == "DATA-TYPE-MAP":
                app_ref = _norm_path(_descendant_text(ch, "APPLICATION-DATA-TYPE-REF"))
                imp_ref = _norm_path(_descendant_text(ch, "IMPLEMENTATION-DATA-TYPE-REF"))
                if app_ref and imp_ref and (app_ref, imp_ref) not in data_maps:
                    data_maps.append((app_ref, imp_ref))

    def _parse_compu_method(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        if not p:
            return
        literals: List[Tuple[str, int]] = []
        for cs in elem.iter():
            if _local(cs.tag) == "COMPU-SCALE":
                sym = _child_text(cs, "SYMBOL") or _descendant_text(cs, "SHORT-LABEL")
                lim = _descendant_text(cs, "LOWER-LIMIT")
                if sym and lim is not None:
                    parsed_val: Optional[int] = None
                    try:
                        parsed_val = int(lim, 0)
                    except ValueError:
                        try:
                            fval = float(lim)
                            if fval.is_integer():
                                parsed_val = int(fval)
                            else:
                                logger.debug(
                                    "Skipping non-integer COMPU-SCALE LOWER-LIMIT %r for %s in %s",
                                    lim,
                                    sym,
                                    p,
                                )
                        except ValueError as exc:
                            logger.debug(
                                "Skipping unparseable COMPU-SCALE LOWER-LIMIT %r for %s in %s: %s",
                                lim,
                                sym,
                                p,
                                exc,
                            )
                    if parsed_val is not None:
                        literals.append((sym, parsed_val))
                        mask = _child_text(cs, "MASK")
                        if mask:
                            label = _child_text(cs, "SHORT-LABEL") or sym
                            try:
                                bits = int(mask, 0)
                            except ValueError:
                                logger.warning("Invalid COMPU-SCALE mask %r for %s", mask, p)
                            else:
                                self.compu_masks.setdefault(p, []).append((sym, label, bits))
        if literals:
            self.compu_methods[p] = literals
        # Parse LINEAR rational coefficients (phys = (num0 + num1 * raw) / denom)
        cat = (_child_text(elem, "CATEGORY") or "").upper()
        if cat in ("LINEAR", "SCALE_LINEAR", "RAT_FUNC", ""):
            for cs in elem.iter():
                if _local(cs.tag) != "COMPU-SCALE":
                    continue
                coeffs = next((ch for ch in cs.iter() if _local(ch.tag) == "COMPU-RATIONAL-COEFFS"), None)
                if coeffs is None:
                    continue
                num_el = next((ch for ch in coeffs if _local(ch.tag) == "COMPU-NUMERATOR"), None)
                den_el = next((ch for ch in coeffs if _local(ch.tag) == "COMPU-DENOMINATOR"), None)
                nums = [
                    float(v.text.strip())
                    for v in (num_el if num_el is not None else [])
                    if _local(v.tag) == "V" and v.text and v.text.strip()
                ]
                dens = [
                    float(v.text.strip())
                    for v in (den_el if den_el is not None else [])
                    if _local(v.tag) == "V" and v.text and v.text.strip()
                ]
                if len(nums) >= 2 and nums[1] != 0.0:
                    denom = dens[0] if dens else 1.0
                    self.compu_linear[p] = (nums[0], nums[1], denom)
                    break

    def _parse_mode_group(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        modes: List[str] = []
        mode_values: List[Tuple[str, int]] = []
        for idx, md in enumerate(ch for ch in elem.iter() if _local(ch.tag) == "MODE-DECLARATION"):
            msn = _child_text(md, "SHORT-NAME")
            if msn and msn not in modes:
                modes.append(msn)
                raw_val = _child_int(md, "VALUE")
                mval = raw_val if raw_val is not None else len(mode_values)
                mode_values.append((msn, mval))
        init_ref = _child_text(elem, "INITIAL-MODE-REF")
        trans_val = _child_int(elem, "ON-TRANSITION-VALUE")
        self.mode_groups_by_path[p] = ModeGroupData(
            ar_path=p,
            short_name=sn,
            modes=modes,
            initial_mode=_ar_leaf(init_ref),
            mode_values=mode_values,
            on_transition_value=trans_val,
        )

    def _parse_sr_interface(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        is_srv = (_child_text(elem, "IS-SERVICE") or "false").lower() == "true"
        elems: Dict[str, DataElementDef] = {}
        de_parent = next((ch for ch in elem if _local(ch.tag) == "DATA-ELEMENTS"), None)
        if de_parent is not None:
            for de in de_parent:
                if _local(de.tag) != "VARIABLE-DATA-PROTOTYPE":
                    continue
                dsn = _child_text(de, "SHORT-NAME")
                dp = _norm_path(_ar_path(de))
                tref = _norm_path(_child_text(de, "TYPE-TREF"))
                impl_policy = (_descendant_text(de, "SW-IMPL-POLICY") or "").strip().upper()
                if dsn and dp:
                    elems[dsn] = DataElementDef(
                        name=dsn,
                        ar_path=dp,
                        type_ref=tref,
                        is_queued=(impl_policy == "QUEUED"),
                    )
        self.interfaces_by_path[p] = PortInterfaceData(
            ar_path=p, short_name=sn, kind="SR", is_service=is_srv, data_elements=elems
        )

    def _parse_cs_interface(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        is_srv = (_child_text(elem, "IS-SERVICE") or "false").lower() == "true"
        ops: Dict[str, CsOperationDef] = {}
        ops_el = next((ch for ch in elem if _local(ch.tag) == "OPERATIONS"), None)
        if ops_el is not None:
            for op in ops_el:
                if _local(op.tag) != "CLIENT-SERVER-OPERATION":
                    continue
                osn = _child_text(op, "SHORT-NAME")
                op_path = _norm_path(_ar_path(op))
                if not osn or not op_path:
                    continue
                args: List[CsArgumentDef] = []
                args_el = next((ch for ch in op if _local(ch.tag) == "ARGUMENTS"), None)
                if args_el is not None:
                    for arg in args_el:
                        if _local(arg.tag) != "ARGUMENT-DATA-PROTOTYPE":
                            continue
                        asn = _child_text(arg, "SHORT-NAME")
                        tref = _norm_path(_child_text(arg, "TYPE-TREF"))
                        d = (_child_text(arg, "DIRECTION") or "IN").upper()
                        if asn:
                            args.append(CsArgumentDef(name=asn, type_ref=tref, direction=d))
                has_err = next((ch for ch in op if _local(ch.tag) == "POSSIBLE-ERROR-REFS" and len(ch) > 0), None) is not None
                error_names = [
                    ref.text.strip().rsplit("/", 1)[-1] for ref in op.iter()
                    if _local(ref.tag) == "POSSIBLE-ERROR-REF" and ref.text
                ]
                ops[osn] = CsOperationDef(name=osn, ar_path=op_path, arguments=args,
                                          has_errors=has_err, error_names=error_names)
        app_errors: List[Tuple[str, int]] = []
        seen_errs: Set[str] = set()
        pe_el = next((ch for ch in elem if _local(ch.tag) == "POSSIBLE-ERRORS"), None)
        if pe_el is not None:
            for err_el in pe_el:
                if _local(err_el.tag) != "APPLICATION-ERROR":
                    continue
                esn = _child_text(err_el, "SHORT-NAME")
                ecode = _child_int(err_el, "ERROR-CODE")
                if esn and ecode is not None and esn not in seen_errs:
                    seen_errs.add(esn)
                    app_errors.append((esn, ecode))
        self.interfaces_by_path[p] = PortInterfaceData(
            ar_path=p, short_name=sn, kind="CS", is_service=is_srv, operations=ops, application_errors=app_errors
        )

    def _parse_mode_interface(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        is_srv = (_child_text(elem, "IS-SERVICE") or "false").lower() == "true"
        mg_el = next((ch for ch in elem if _local(ch.tag) == "MODE-GROUP"), None)
        proto_sn = _child_text(mg_el, "SHORT-NAME") or "" if mg_el is not None else ""
        mg_ref = _norm_path(
            (_child_text(mg_el, "TYPE-TREF") if mg_el is not None else None)
            or _descendant_text(elem, "MODE-GROUP-REF")
            or _descendant_text(elem, "TYPE-TREF")
        )
        self.interfaces_by_path[p] = PortInterfaceData(
            ar_path=p,
            short_name=sn,
            kind="MODE",
            is_service=is_srv,
            mode_group_ref=mg_ref,
            mode_group_prototype_name=proto_sn,
        )

    def _extract_init_value_from_elem(self, init_el: etree._Element) -> Optional[str]:
        cref = _descendant_text_skip_vp(init_el, "CONSTANT-REF")
        if cref and _norm_path(cref) in self.constants_by_path:
            return self.constants_by_path[_norm_path(cref)]
        return _descendant_text_skip_vp(init_el, "VALUE")

    def _init_elem_pb_conditions(self, init_el: etree._Element) -> List[Tuple[str, int]]:
        conds = _extract_pb_conditions(init_el)
        if conds:
            return conds
        for ch in init_el:
            sub_conds = _extract_pb_conditions(ch)
            if sub_conds:
                return sub_conds
        return []

    def _initial_spec(self, com_spec: etree._Element) -> Optional[etree._Element]:
        init_els = [ch for ch in com_spec if _local(ch.tag) == "INIT-VALUE"]
        if not init_els:
            return None
        for init_el in init_els:
            if not self._init_elem_pb_conditions(init_el):
                return init_el
        return init_els[0]

    def _extract_init_value(self, com_spec: etree._Element) -> Optional[str]:
        spec = self._initial_spec(com_spec)
        return self._extract_init_value_from_elem(spec) if spec is not None else None

    def _extract_variant_init_values(self, com_spec: etree._Element) -> List[Tuple[List[Tuple[str, int]], str]]:
        out: List[Tuple[List[Tuple[str, int]], str]] = []
        for ch in com_spec:
            if _local(ch.tag) != "INIT-VALUE":
                continue
            conds = self._init_elem_pb_conditions(ch)
            if not conds:
                continue
            val = self._extract_init_value_from_elem(ch)
            if val is not None:
                out.append((conds, val))
        return out

    def _parse_swc_type(self, elem: etree._Element, category_tag: str, source_file: str) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return

        ports: Dict[str, SwcPortData] = {}
        ports_el = next((ch for ch in elem if _local(ch.tag) == "PORTS"), None)
        if ports_el is not None:
            for port_el in ports_el:
                ptag = _local(port_el.tag)
                if ptag not in ("P-PORT-PROTOTYPE", "R-PORT-PROTOTYPE", "PR-PORT-PROTOTYPE"):
                    continue
                psn = _child_text(port_el, "SHORT-NAME")
                pp = _norm_path(_ar_path(port_el))
                if not psn or not pp:
                    continue
                if ptag == "P-PORT-PROTOTYPE":
                    direction = "P"
                elif ptag == "R-PORT-PROTOTYPE":
                    direction = "R"
                else:
                    direction = "PR"
                iref = _norm_path(
                    _child_text(port_el, "PROVIDED-INTERFACE-TREF")
                    or _child_text(port_el, "REQUIRED-INTERFACE-TREF")
                    or _child_text(port_el, "PROVIDED-REQUIRED-INTERFACE-TREF")
                )
                init_vals: Dict[str, str] = {}
                records: Dict[str, List[Tuple[str, str]]] = {}
                is_queued_port = False
                queue_len_by_de: Dict[str, int] = {}
                for cs_tag in ("NONQUEUED-SENDER-COM-SPEC", "NONQUEUED-RECEIVER-COM-SPEC"):
                    for cs in port_el.iter():
                        if _local(cs.tag) == cs_tag:
                            de_ref = _child_text(cs, "DATA-ELEMENT-REF")
                            spec = self._initial_spec(cs)
                            if not de_ref or spec is None:
                                continue
                            key = _ar_leaf(de_ref)
                            iv = self._extract_init_value_from_elem(spec)
                            if iv is not None:
                                init_vals[key] = iv
                            fields = spec.find("{*}RECORD-VALUE-SPECIFICATION/{*}FIELDS")
                            if fields is not None:
                                records[key] = [
                                    (_child_text(field, "SHORT-LABEL") or "",
                                     self._extract_init_value_from_elem(field) or "")
                                    for field in fields if isinstance(field.tag, str)
                                ]
                for cs_tag in ("QUEUED-SENDER-COM-SPEC", "QUEUED-RECEIVER-COM-SPEC"):
                    for cs in port_el.iter():
                        if _local(cs.tag) == cs_tag:
                            is_queued_port = True
                            de_ref = _child_text(cs, "DATA-ELEMENT-REF")
                            de_leaf = _ar_leaf(de_ref) if de_ref else "*"
                            qlen_txt = _child_text(cs, "QUEUE-LENGTH")
                            if qlen_txt is not None:
                                try:
                                    queue_len_by_de[de_leaf] = int(qlen_txt, 0)
                                except ValueError:
                                    queue_len_by_de[de_leaf] = 0
                            else:
                                queue_len_by_de.setdefault(de_leaf, 1)
                ports[psn] = SwcPortData(
                    mode_switch_ack=any(_local(ch.tag) == "MODE-SWITCHED-ACK" for ch in port_el.iter()),
                    short_name=psn,
                    ar_path=pp,
                    direction=direction,
                    interface_ref=iref,
                    is_queued=is_queued_port,
                    queue_length_by_de=queue_len_by_de,
                    init_values=init_vals,
                    record_values=records,
                )

        runnables: List[SwcRunnableData] = []
        events: List[SwcEventData] = []
        eas: Dict[str, str] = {}
        pims: List[SwcPimData] = []
        irvs: List[SwcIrvData] = []
        cal_params: List[SwcCalParamData] = []
        supports_multi = False
        included_data_type_refs: List[str] = []
        data_type_mapping_refs: List[str] = []
        included_mode_group_refs: List[str] = []

        ib = next(
            (ch for ch in elem.iter() if _local(ch.tag) == "SWC-INTERNAL-BEHAVIOR"),
            None,
        )
        if ib is not None:
            supports_multi = (_child_text(ib, "SUPPORTS-MULTIPLE-INSTANTIATION") or "").strip().lower() == "true"

            inc_dt_el = next((ch for ch in ib if _local(ch.tag) == "INCLUDED-DATA-TYPE-SETS"), None)
            if inc_dt_el is not None:
                for ref_el in inc_dt_el.iter():
                    if _local(ref_el.tag) == "DATA-TYPE-REF" and ref_el.text and ref_el.text.strip():
                        r = _norm_path(ref_el.text)
                        if r and r not in included_data_type_refs:
                            included_data_type_refs.append(r)

            dtm_el = next((ch for ch in ib if _local(ch.tag) == "DATA-TYPE-MAPPING-REFS"), None)
            if dtm_el is not None:
                for ref_el in dtm_el:
                    if _local(ref_el.tag) == "DATA-TYPE-MAPPING-REF" and ref_el.text and ref_el.text.strip():
                        r = _norm_path(ref_el.text)
                        if r and r not in data_type_mapping_refs:
                            data_type_mapping_refs.append(r)

            inc_mg_el = next((ch for ch in ib if _local(ch.tag) == "INCLUDED-MODE-DECLARATION-GROUP-SETS"), None)
            if inc_mg_el is not None:
                for ref_el in inc_mg_el.iter():
                    if _local(ref_el.tag) == "MODE-DECLARATION-GROUP-REF" and ref_el.text and ref_el.text.strip():
                        r = _norm_path(ref_el.text)
                        if r and r not in included_mode_group_refs:
                            included_mode_group_refs.append(r)

            for ea in ib.iter():
                if _local(ea.tag) == "EXCLUSIVE-AREA":
                    ep = _norm_path(_ar_path(ea))
                    esn = _child_text(ea, "SHORT-NAME")
                    if ep and esn:
                        eas[ep] = esn

            ar_pims_el = next((ch for ch in ib if _local(ch.tag) == "AR-TYPED-PER-INSTANCE-MEMORYS"), None)
            if ar_pims_el is not None:
                for vdp in ar_pims_el:
                    if _local(vdp.tag) != "VARIABLE-DATA-PROTOTYPE":
                        continue
                    psn_pim = _child_text(vdp, "SHORT-NAME")
                    pp_pim = _norm_path(_ar_path(vdp))
                    if psn_pim and pp_pim:
                        pims.append(
                            SwcPimData(
                                short_name=psn_pim,
                                ar_path=pp_pim,
                                type_ref=_norm_path(_child_text(vdp, "TYPE-TREF")),
                                init_value=self._extract_init_value(vdp),
                                is_ar_typed=True,
                            )
                        )

            legacy_pims_el = next((ch for ch in ib if _local(ch.tag) == "PER-INSTANCE-MEMORYS"), None)
            if legacy_pims_el is not None:
                for pm in legacy_pims_el:
                    if _local(pm.tag) != "PER-INSTANCE-MEMORY":
                        continue
                    psn_pim = _child_text(pm, "SHORT-NAME")
                    pp_pim = _norm_path(_ar_path(pm))
                    if psn_pim and pp_pim:
                        tdecl = (_child_text(pm, "TYPE-DEFINITION") or _child_text(pm, "TYPE") or "").strip()
                        pims.append(
                            SwcPimData(
                                short_name=psn_pim,
                                ar_path=pp_pim,
                                type_decl=tdecl or "uint8",
                                init_value=self._extract_init_value(pm),
                                is_ar_typed=False,
                            )
                        )

            for irv_tag, is_impl_irv in (
                ("EXPLICIT-INTER-RUNNABLE-VARIABLES", False),
                ("IMPLICIT-INTER-RUNNABLE-VARIABLES", True),
            ):
                irvs_el = next((ch for ch in ib if _local(ch.tag) == irv_tag), None)
                if irvs_el is not None:
                    for vdp in irvs_el:
                        if _local(vdp.tag) != "VARIABLE-DATA-PROTOTYPE":
                            continue
                        isn = _child_text(vdp, "SHORT-NAME")
                        ip = _norm_path(_ar_path(vdp))
                        if isn and ip:
                            irvs.append(
                                SwcIrvData(
                                    short_name=isn,
                                    ar_path=ip,
                                    type_ref=_norm_path(_child_text(vdp, "TYPE-TREF")),
                                    init_value=self._extract_init_value(vdp),
                                    is_implicit=is_impl_irv,
                                )
                            )

            for cp_tag, is_shared_cp in (
                ("PER-INSTANCE-PARAMETERS", False),
                ("SHARED-PARAMETERS", True),
            ):
                cps_el = next((ch for ch in ib if _local(ch.tag) == cp_tag), None)
                if cps_el is not None:
                    for pdp in cps_el:
                        if _local(pdp.tag) != "PARAMETER-DATA-PROTOTYPE":
                            continue
                        cpsn = _child_text(pdp, "SHORT-NAME")
                        cpp = _norm_path(_ar_path(pdp))
                        if cpsn and cpp:
                            cal_params.append(
                                SwcCalParamData(
                                    short_name=cpsn,
                                    ar_path=cpp,
                                    type_ref=_norm_path(_child_text(pdp, "TYPE-TREF")),
                                    init_value=self._extract_init_value(pdp),
                                    is_shared=is_shared_cp,
                                    pb_conditions=_extract_pb_conditions(pdp),
                                    variant_init_values=self._extract_variant_init_values(pdp),
                                )
                            )

            # Port-defined argument values (used heavily by ServiceComponents such as ComM, NvM, Det)
            for pao in ib.iter():
                if _local(pao.tag) != "PORT-API-OPTION":
                    continue
                pref_leaf = _ar_leaf(_child_text(pao, "PORT-REF"))
                if pref_leaf and pref_leaf in ports:
                    for pav in pao.iter():
                        if _local(pav.tag) == "PORT-DEFINED-ARGUMENT-VALUE":
                            vt_ref = _norm_path(_child_text(pav, "VALUE-TYPE-TREF"))
                            v_text = _descendant_text(pav, "VALUE")
                            if v_text is not None:
                                ports[pref_leaf].port_arg_values.append((vt_ref, v_text))

            runs_el = next((ch for ch in ib if _local(ch.tag) == "RUNNABLES"), None)
            if runs_el is not None:
                for rel in runs_el:
                    if _local(rel.tag) != "RUNNABLE-ENTITY":
                        continue
                    rsn = _child_text(rel, "SHORT-NAME")
                    rp = _norm_path(_ar_path(rel))
                    if not rsn or not rp:
                        continue
                    sym = _child_text(rel, "SYMBOL") or rsn
                    conc = (_child_text(rel, "CAN-BE-INVOKED-CONCURRENTLY") or "false").lower() == "true"

                    def _collect_var_access(container_tags: Tuple[str, ...], kind_lbl: str) -> List[SwcAccessRef]:
                        out: List[SwcAccessRef] = []
                        for ctag in container_tags:
                            c_el = next((ch for ch in rel if _local(ch.tag) == ctag), None)
                            if c_el is None:
                                continue
                            for va in c_el:
                                pr = _norm_path(_descendant_text(va, "PORT-PROTOTYPE-REF"))
                                dr = _norm_path(_descendant_text(va, "TARGET-DATA-PROTOTYPE-REF"))
                                if pr and dr:
                                    out.append(SwcAccessRef(port_ref=pr, target_ref=dr, access_kind=kind_lbl))
                        return out

                    reads = (
                        _collect_var_access(("DATA-RECEIVE-POINT-BY-ARGUMENTS", "DATA-RECEIVE-POINT-BY-VALUES"), "READ_EXPLICIT")
                        + _collect_var_access(("DATA-READ-ACCESSS",), "READ_IMPLICIT")
                    )
                    writes = (
                        _collect_var_access(("DATA-SEND-POINTS",), "WRITE_EXPLICIT")
                        + _collect_var_access(("DATA-WRITE-ACCESSS",), "WRITE_IMPLICIT")
                    )

                    def _collect_local_vars(ctag: str) -> List[str]:
                        out: List[str] = []
                        c_el = next((ch for ch in rel if _local(ch.tag) == ctag), None)
                        if c_el is None:
                            return out
                        for va in c_el:
                            lref = _norm_path(_descendant_text(va, "LOCAL-VARIABLE-REF"))
                            leaf = _ar_leaf(lref)
                            if leaf and leaf not in out:
                                out.append(leaf)
                        return out

                    irv_reads = _collect_local_vars("READ-LOCAL-VARIABLES")
                    irv_writes = _collect_local_vars("WRITTEN-LOCAL-VARIABLES")

                    calls: List[SwcAccessRef] = []
                    scp_el = next((ch for ch in rel if _local(ch.tag) == "SERVER-CALL-POINTS"), None)
                    if scp_el is not None:
                        for cp in scp_el:
                            ct = _local(cp.tag)
                            if ct not in ("SYNCHRONOUS-SERVER-CALL-POINT", "ASYNCHRONOUS-SERVER-CALL-POINT"):
                                continue
                            pr = _norm_path(_descendant_text(cp, "CONTEXT-R-PORT-REF"))
                            opr = _norm_path(_descendant_text(cp, "TARGET-REQUIRED-OPERATION-REF"))
                            if pr and opr:
                                ck = "CALL_SYNC" if "SYNCHRONOUS" in ct and not ct.startswith("A") else "CALL_ASYNC"
                                calls.append(SwcAccessRef(port_ref=pr, target_ref=opr, access_kind=ck))

                    mswitches: List[SwcAccessRef] = []
                    ms_el = next((ch for ch in rel if _local(ch.tag) == "MODE-SWITCH-POINTS"), None)
                    if ms_el is not None:
                        for mp in ms_el:
                            pr = _norm_path(_descendant_text(mp, "CONTEXT-P-PORT-REF"))
                            mr = _norm_path(
                                _descendant_text(mp, "MODE-GROUP-DECLARATION-REF")
                                or _descendant_text(mp, "TARGET-MODE-GROUP-REF")
                            )
                            if pr:
                                mswitches.append(SwcAccessRef(port_ref=pr, target_ref=mr, access_kind="MODE_SWITCH"))

                    maccesses: List[SwcAccessRef] = []
                    ma_el = next((ch for ch in rel if _local(ch.tag) == "MODE-ACCESS-POINTS"), None)
                    if ma_el is not None:
                        for mp in ma_el:
                            pr = _norm_path(_descendant_text(mp, "CONTEXT-R-PORT-REF") or _descendant_text(mp, "CONTEXT-P-PORT-REF"))
                            mr = _norm_path(
                                _descendant_text(mp, "MODE-GROUP-DECLARATION-REF")
                                or _descendant_text(mp, "TARGET-MODE-GROUP-REF")
                            )
                            if pr:
                                maccesses.append(SwcAccessRef(port_ref=pr, target_ref=mr, access_kind="MODE_ACCESS"))

                    ea_refs: List[str] = []
                    ce_el = next((ch for ch in rel if _local(ch.tag) == "CAN-ENTER-EXCLUSIVE-AREA-REFS"), None)
                    if ce_el is not None:
                        for r in ce_el:
                            if r.text and r.text.strip():
                                ea_refs.append(_norm_path(r.text))

                    runnables.append(
                        SwcRunnableData(
                            short_name=rsn,
                            ar_path=rp,
                            symbol=sym,
                            can_be_concurrent=conc,
                            reads=reads,
                            writes=writes,
                            calls=calls,
                            mode_switches=mswitches,
                            mode_accesses=maccesses,
                            exclusive_area_refs=ea_refs,
                            irv_reads=irv_reads,
                            irv_writes=irv_writes,
                        )
                    )

            ev_el = next((ch for ch in ib if _local(ch.tag) == "EVENTS"), None)
            if ev_el is not None:
                for ev in ev_el:
                    ev_sn = _child_text(ev, "SHORT-NAME")
                    ev_p = _norm_path(_ar_path(ev))
                    if not ev_sn or not ev_p:
                        continue
                    rref = _norm_path(_child_text(ev, "START-ON-EVENT-REF"))
                    p_raw = _child_text(ev, "PERIOD")
                    period: Optional[float] = None
                    if p_raw is not None:
                        try:
                            period = float(p_raw)
                        except ValueError:
                            period = None
                    port_ref = _norm_path(
                        _descendant_text(ev, "CONTEXT-P-PORT-REF")
                        or _descendant_text(ev, "CONTEXT-R-PORT-REF")
                        or _descendant_text(ev, "CONTEXT-PORT-REF")
                    )
                    op_ref = _norm_path(_descendant_text(ev, "TARGET-PROVIDED-OPERATION-REF"))
                    data_ref = _norm_path(_descendant_text(ev, "TARGET-DATA-ELEMENT-REF"))
                    mg_ref = _norm_path(_descendant_text(ev, "CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF"))
                    md_ref = _norm_path(_descendant_text(ev, "TARGET-MODE-DECLARATION-REF"))
                    ev_obj = SwcEventData(
                        short_name=ev_sn,
                        ar_path=ev_p,
                        event_kind=_local(ev.tag),
                        runnable_ref=rref,
                        period_sec=period,
                        port_ref=port_ref,
                        operation_ref=op_ref,
                        data_elem_ref=data_ref,
                        mode_group_ref=mg_ref,
                        mode_decl_ref=md_ref,
                        pb_conditions=_extract_pb_conditions(ev),
                    )
                    events.append(ev_obj)
                    self.event_by_path[ev_p] = ev_obj

        swc = SwcTypeData(
            ar_path=p,
            short_name=sn,
            category_tag=category_tag,
            is_service=(category_tag == "SERVICE-SW-COMPONENT-TYPE"),
            ports=ports,
            runnables=runnables,
            events=events,
            exclusive_areas=eas,
            pims=pims,
            irvs=irvs,
            cal_params=cal_params,
            supports_multiple_instantiation=supports_multi,
            included_data_type_refs=included_data_type_refs,
            data_type_mapping_refs=data_type_mapping_refs,
            included_mode_group_refs=included_mode_group_refs,
            source_file=source_file,
        )
        self.swc_types_by_path[p] = swc
        self.swc_types_by_name.setdefault(sn, swc)
        for ev in events:
            self.event_owner_by_path[ev.ar_path] = swc

    def _parse_composition(self, elem: etree._Element) -> None:
        comp_path = _norm_path(_ar_path(elem)) or ""
        comps_el = next((ch for ch in elem if _local(ch.tag) == "COMPONENTS"), None)
        if comps_el is not None:
            for ch in comps_el:
                if _local(ch.tag) != "SW-COMPONENT-PROTOTYPE":
                    continue
                psn = _child_text(ch, "SHORT-NAME")
                pp = _norm_path(_ar_path(ch))
                tref = _norm_path(_child_text(ch, "TYPE-TREF"))
                if psn and pp:
                    proto = SwcPrototypeData(
                        short_name=psn,
                        ar_path=pp,
                        type_ref=tref,
                        composition_path=comp_path,
                        pb_conditions=_extract_pb_conditions(ch),
                    )
                    self.prototypes_by_path[pp] = proto
                    self.prototypes_by_name.setdefault(psn, proto)

        conns_el = next((ch for ch in elem if _local(ch.tag) == "CONNECTORS"), None)
        if conns_el is None:
            return
        for ch in conns_el:
            ctag = _local(ch.tag)
            csn = _child_text(ch, "SHORT-NAME") or ""
            if ctag == "ASSEMBLY-SW-CONNECTOR":
                prov_el = next((x for x in ch if _local(x.tag) == "PROVIDER-IREF"), None)
                req_el = next((x for x in ch if _local(x.tag) == "REQUESTER-IREF"), None)
                p_comp = _norm_path(_descendant_text(prov_el, "CONTEXT-COMPONENT-REF"))
                p_port = _norm_path(_descendant_text(prov_el, "TARGET-P-PORT-REF"))
                r_comp = _norm_path(_descendant_text(req_el, "CONTEXT-COMPONENT-REF"))
                r_port = _norm_path(_descendant_text(req_el, "TARGET-R-PORT-REF"))
                if p_port and r_port:
                    self.assembly_connectors.append(
                        AssemblyConnectorData(
                            short_name=csn,
                            provider_comp_ref=p_comp,
                            provider_port_ref=p_port,
                            requester_comp_ref=r_comp,
                            requester_port_ref=r_port,
                            pb_conditions=_extract_pb_conditions(ch),
                        )
                    )
            elif ctag == "DELEGATION-SW-CONNECTOR":
                in_el = next((x for x in ch if _local(x.tag) == "INNER-PORT-IREF"), None)
                in_comp = _norm_path(_descendant_text(in_el, "CONTEXT-COMPONENT-REF"))
                in_p = _norm_path(_descendant_text(in_el, "TARGET-P-PORT-REF"))
                in_r = _norm_path(_descendant_text(in_el, "TARGET-R-PORT-REF"))
                out_p = _norm_path(_child_text(ch, "OUTER-PORT-REF"))
                direction = "P" if in_p else "R"
                in_port = in_p or in_r
                if in_comp and in_port and out_p:
                    self.delegation_connectors.append(
                        DelegationConnectorData(
                            short_name=csn,
                            direction=direction,
                            inner_comp_ref=in_comp,
                            inner_port_ref=in_port,
                            outer_port_ref=out_p,
                        )
                    )

    @staticmethod
    def _extract_xfrm_refs_and_props(
        elem: etree._Element,
    ) -> Tuple[List[str], List[TransformationISignalPropsData]]:
        """Extract DATA-TRANSFORMATION-REFs and per-signal transformation properties."""
        x_refs: List[str] = []
        x_props: List[TransformationISignalPropsData] = []
        for sub in elem.iter():
            stag = _local(sub.tag)
            if stag == "DATA-TRANSFORMATION-REF" and sub.text:
                xr = _norm_path(sub.text)
                if xr and xr not in x_refs:
                    x_refs.append(xr)
            elif stag in (
                "END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS",
                "USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS",
                "SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS",
                "COM-BASED-TRANSFORMATION-I-SIGNAL-PROPS",
            ):
                t_ref = _norm_path(_descendant_text(sub, "TRANSFORMER-REF"))
                d_len = _descendant_int(sub, "DATA-LENGTH")
                d_ids: List[int] = []
                for id_el in sub.iter():
                    if _local(id_el.tag) == "DATA-ID" and id_el.text:
                        try:
                            d_ids.append(int(id_el.text.strip(), 0))
                        except ValueError:
                            pass
                if t_ref or d_ids or d_len is not None:
                    x_props.append(
                        TransformationISignalPropsData(
                            transformer_ref=t_ref,
                            data_ids=d_ids,
                            data_length_bits=d_len,
                        )
                    )
        return x_refs, x_props

    def _parse_transformation_technology(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME") or _ar_leaf(p)
        if not p or not sn:
            return
        protocol = (_child_text(elem, "PROTOCOL") or "").strip()
        xclass = (_child_text(elem, "TRANSFORMER-CLASS") or "").strip().upper()
        version = (_child_text(elem, "VERSION") or "").strip()
        hdr_bits = _descendant_int(elem, "HEADER-LENGTH") or 0
        in_place_raw = (_descendant_text(elem, "IN-PLACE") or "true").strip().lower()
        in_place = in_place_raw not in ("false", "0")
        e2e_profile = (_descendant_text(elem, "PROFILE-NAME") or "").strip()
        min_len = _descendant_int(elem, "MIN-DATA-LENGTH")
        max_len = _descendant_int(elem, "MAX-DATA-LENGTH")
        off_bits = _descendant_int(elem, "OFFSET")
        self.xfrm_tech_by_path[p] = TransformationTechnologyData(
            short_name=sn,
            ar_path=p,
            protocol=protocol,
            transformer_class=xclass,
            version=version,
            header_length_bits=hdr_bits,
            in_place=in_place,
            e2e_profile=e2e_profile,
            min_data_length=min_len,
            max_data_length=max_len,
            offset_bits=off_bits,
        )

    def _parse_data_transformation(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME") or _ar_leaf(p)
        if not p or not sn:
            return
        exec_unavail_raw = (_descendant_text(elem, "EXECUTE-DESPITE-DATA-UNAVAILABILITY") or "false").strip().lower()
        exec_unavail = exec_unavail_raw in ("true", "1")
        chain_refs: List[str] = []
        for sub in elem.iter():
            if _local(sub.tag) == "TRANSFORMER-CHAIN-REF" and sub.text:
                tr = _norm_path(sub.text)
                if tr:
                    chain_refs.append(tr)
        self.data_xfrm_by_path[p] = DataTransformationData(
            short_name=sn,
            ar_path=p,
            execute_despite_data_unavailability=exec_unavail,
            transformer_chain_refs=chain_refs,
        )

    def _parse_sr_mapping(self, elem: etree._Element) -> None:
        is_sg = _local(elem.tag) == "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING"
        comp_ref = _norm_path(_descendant_text(elem, "CONTEXT-COMPONENT-REF"))
        port_ref = _norm_path(_descendant_text(elem, "CONTEXT-PORT-REF"))
        data_ref = _norm_path(_descendant_text(elem, "TARGET-DATA-PROTOTYPE-REF"))
        sys_ref = _norm_path(
            _child_text(elem, "SYSTEM-SIGNAL-REF")
            or _child_text(elem, "SIGNAL-GROUP-REF")
            or _child_text(elem, "SYSTEM-SIGNAL-GROUP-REF")
        )
        xfrm_ref = _norm_path(_descendant_text(elem, "DATA-TRANSFORMATION-REF"))
        elem_sig_map: Dict[str, str] = {}
        for sub in elem.iter():
            stag = _local(sub.tag)
            if stag == "SENDER-REC-RECORD-ELEMENT-MAPPING":
                rec_ref = _norm_path(
                    _descendant_text(sub, "IMPLEMENTATION-RECORD-ELEMENT-REF")
                    or _descendant_text(sub, "APPLICATION-RECORD-ELEMENT-REF")
                )
                mem_sig = _norm_path(_descendant_text(sub, "SYSTEM-SIGNAL-REF"))
                fld = _ar_leaf(rec_ref)
                if fld and mem_sig:
                    elem_sig_map[fld] = mem_sig
            elif stag == "SENDER-REC-ARRAY-ELEMENT-MAPPING":
                idx_txt = _descendant_text(sub, "INDEX")
                if not idx_txt:
                    idx_ref = _norm_path(
                        _descendant_text(sub, "IMPLEMENTATION-ARRAY-ELEMENT-REF")
                        or _descendant_text(sub, "APPLICATION-ARRAY-ELEMENT-REF")
                    )
                    idx_txt = _ar_leaf(idx_ref)
                mem_sig = _norm_path(_descendant_text(sub, "SYSTEM-SIGNAL-REF"))
                if idx_txt is not None and str(idx_txt).strip() and mem_sig:
                    elem_sig_map[str(idx_txt).strip()] = mem_sig

        if port_ref and sys_ref:
            self.sr_mappings.append(
                SrSignalMappingData(
                    context_comp_ref=comp_ref,
                    context_port_ref=port_ref,
                    target_data_ref=data_ref,
                    system_signal_ref=sys_ref,
                    is_signal_group=is_sg,
                    element_signal_map=elem_sig_map,
                    data_transformation_ref=xfrm_ref,
                    pb_conditions=_extract_pb_conditions(elem),
                )
            )

    def _parse_can_frame_triggering(self, elem: etree._Element) -> None:
        """Record CAN-FRAME-TRIGGERING metadata for resolution in finalize().

        AUTOSAR 4.x flat extracts emit CAN-FRAME-TRIGGERING before CAN-FRAME,
        PDU-TRIGGERING, and ECU-INSTANCE comm ports, so reference resolution is
        deferred to ``finalize()``.
        """
        frame_path = _norm_path(_ar_path(elem))
        if not frame_path:
            return
        frame_id = _descendant_int(elem, "IDENTIFIER")
        if frame_id is None:
            frame_id = _descendant_int(elem, "CAN-FRAME-IDENTIFIER")
        if frame_id is None:
            frame_id = _descendant_int(elem, "FRAME-IDENTIFIER")
        if frame_id is None:
            frame_id = _descendant_int(elem, "FRAME-ID")
        if frame_id is None:
            frame_id = _descendant_int(elem, "CAN-ID")
        direct_pdu_ref = _norm_path(
            _descendant_text(elem, "CAN-IPDU-REF")
            or _descendant_text(elem, "I-PDU-REF")
        )
        frame_ref = _norm_path(_descendant_text(elem, "FRAME-REF"))
        pdu_trig_refs = [
            _norm_path(ch.text)
            for ch in elem.iter()
            if _local(ch.tag) == "PDU-TRIGGERING-REF" and ch.text and ch.text.strip()
        ]
        frame_port_refs = [
            _norm_path(ch.text)
            for ch in elem.iter()
            if _local(ch.tag) == "FRAME-PORT-REF" and ch.text and ch.text.strip()
        ]
        self._raw_frame_triggerings.append(
            {
                "frame_path": frame_path,
                "can_id": frame_id,
                "addressing_mode": (_descendant_text(elem, "CAN-ADDRESSING-MODE") or "").upper(),
                "fd_support": (_descendant_text(elem, "CAN-FD-FRAME-SUPPORT") or "").strip().lower() in ("true", "1"),
                "frame_type": (_descendant_text(elem, "FRAME-TYPE") or "").upper(),
                "direct_dlc": _descendant_int(elem, "FRAME-LENGTH") or 0,
                "direct_pdu_ref": direct_pdu_ref,
                "frame_ref": frame_ref,
                "pdu_trig_refs": pdu_trig_refs,
                "frame_port_refs": frame_port_refs,
            }
        )

    def _parse_pb_criterion(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if p and sn:
            self.pb_criteria_by_path[p] = PostBuildCriterionData(
                short_name=sn,
                ar_path=p,
                compu_method_ref=_norm_path(_descendant_text(elem, "COMPU-METHOD-REF")),
            )

    def _parse_pb_value_set(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        values: Dict[str, int] = {}
        for sub in elem.iter():
            if _local(sub.tag) != "POST-BUILD-VARIANT-CRITERION-VALUE":
                continue
            cref = _norm_path(_child_text(sub, "VARIANT-CRITERION-REF") or _child_text(sub, "CRITERION-REF"))
            vtxt = _child_text(sub, "VALUE")
            if cref and vtxt is not None:
                try:
                    values[cref] = int(vtxt, 0)
                except ValueError:
                    continue
        self.pb_value_sets_by_path[p] = PostBuildCriterionValueSetData(
            short_name=sn,
            ar_path=p,
            values=values,
        )

    def _parse_predefined_variant(self, elem: etree._Element) -> None:
        p = _norm_path(_ar_path(elem))
        sn = _child_text(elem, "SHORT-NAME")
        if not p or not sn:
            return
        vs_refs: List[str] = []
        inc_refs: List[str] = []
        inline_criteria: Dict[str, int] = {}
        for sub in elem.iter():
            stag = _local(sub.tag)
            if stag == "POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF" and sub.text:
                vr = _norm_path(sub.text)
                if vr and vr not in vs_refs:
                    vs_refs.append(vr)
            elif stag == "INCLUDED-VARIANT-REF" and sub.text:
                ir = _norm_path(sub.text)
                if ir and ir not in inc_refs:
                    inc_refs.append(ir)
            elif stag == "POST-BUILD-VARIANT-CRITERION-VALUE":
                cref = _norm_path(_child_text(sub, "VARIANT-CRITERION-REF") or _child_text(sub, "CRITERION-REF"))
                vtxt = _child_text(sub, "VALUE")
                if cref and vtxt is not None:
                    try:
                        inline_criteria[cref] = int(vtxt, 0)
                    except ValueError:
                        pass
        pv = PredefinedVariantData(
            short_name=sn,
            ar_path=p,
            value_set_refs=vs_refs,
            included_variant_refs=inc_refs,
            inline_criteria=inline_criteria,
        )
        self.predefined_variants_by_path[p] = pv
        self.predefined_variants_by_name.setdefault(sn, pv)
