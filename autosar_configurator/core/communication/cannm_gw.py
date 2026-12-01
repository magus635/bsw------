"""Domain logic, CRUD, and validation for CanNm and ComGwMapping signal gateways.

All mutations flow through :class:`CommunicationWorkbenchService` helpers
(``_set_param``, ``_set_ref``, ``_check_editable``, ``_mark_modified``,
``_refresh_project_references``) so ``PreLockedError`` checks, Cancel snapshot
rollback, and ``ReplaceMultipleModulesCommand`` undo work uniformly.
"""

from typing import TYPE_CHECKING, Any, Dict, List, Optional, Sequence, Set, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .models import (
    CanNmChannelRow,
    CanNmGlobalConfigInfo,
    ComGwMappingRow,
    CommDiagnostic,
)

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService

CANNM_PDU_POSITIONS: Tuple[str, ...] = (
    "CANNM_PDU_BYTE_0",
    "CANNM_PDU_BYTE_1",
    "CANNM_PDU_OFF",
)

_PERIOD_REL_TOL = 1e-4


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _param_raw(container: Optional[EcucContainerValue], name: str) -> Any:
    if container is None:
        return None
    pv = container.parameter_values.get(name)
    return pv.value if pv is not None else None


def _param_bool(container: Optional[EcucContainerValue], name: str, default: bool = False) -> bool:
    raw = _param_raw(container, name)
    if raw is None:
        return default
    if isinstance(raw, bool):
        return raw
    text = str(raw).strip().lower()
    if text in ("true", "1", "yes"):
        return True
    if text in ("false", "0", "no"):
        return False
    return default


def _is_multiple(value: float, base: float) -> bool:
    if base <= 0:
        return True
    if value < base - 1e-9:
        return False
    ratio = value / base
    return abs(ratio - round(ratio)) <= _PERIOD_REL_TOL


def _sec_to_ms(sec: Optional[float]) -> Optional[float]:
    if sec is None:
        return None
    return round(float(sec) * 1000.0, 3)


def _ms_to_sec(ms: Any, field_label: str) -> float:
    if isinstance(ms, bool):
        raise ValueError(f"无效的 {field_label}: {ms!r}")
    try:
        val = float(ms)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"无效的 {field_label}: {ms!r}") from exc
    if val < 0:
        raise ValueError(f"{field_label} 不能为负数: {val}")
    return round(val / 1000.0, 6)


# ======================================================================
# CanNm Network Management
# ======================================================================


def _find_cannm_global(svc: "CommunicationWorkbenchService") -> Optional[EcucContainerValue]:
    from .service import _iter_containers_by_def

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        return None
    return next(iter(_iter_containers_by_def(cannm_cfg, "CanNmGlobalConfig")), None)


def _ensure_cannm_global(svc: "CommunicationWorkbenchService") -> EcucContainerValue:
    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        raise ValueError("当前工程未加载 CanNm 模块")
    existing = _find_cannm_global(svc)
    if existing is not None:
        return existing
    svc._check_editable("CanNm", cannm_cfg, None)
    base = svc._module_base_def("CanNm")
    global_c = EcucContainerValue(
        short_name="CanNmGlobalConfig",
        definition_ref=f"{base}/CanNmGlobalConfig",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    cannm_cfg.add_container(global_c)
    svc._mark_modified("CanNm")
    return global_c


def _comm_channel_variant_map(svc: "CommunicationWorkbenchService") -> Dict[str, str]:
    """Return mapping ``ComMChannel.short_name -> ComMNmVariant``."""
    from .service import _iter_containers_by_def, _param_str

    comm_cfg = svc._cfg("ComM")
    if comm_cfg is None:
        return {}
    variants: Dict[str, str] = {}
    for ch in _iter_containers_by_def(comm_cfg, "ComMChannel"):
        variant = ""
        for sub in getattr(ch, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) == "ComMNetworkManagement":
                variant = _param_str(sub, "ComMNmVariant", "").upper()
                if variant:
                    break
        variants[ch.short_name] = variant
    return variants


def get_cannm_global_config(svc: "CommunicationWorkbenchService") -> Optional[CanNmGlobalConfigInfo]:
    """Return global parameters from ``CanNm/CanNmGlobalConfig`` or ``None`` if CanNm is absent."""
    from .service import _container_path, _param_float

    if svc._cfg("CanNm") is None:
        return None
    global_c = _find_cannm_global(svc)
    if global_c is None:
        return CanNmGlobalConfigInfo(container_path="/CanNm")
    return CanNmGlobalConfigInfo(
        main_function_period_sec=_param_float(global_c, "CanNmMainFunctionPeriod"),
        passive_mode_enabled=_param_bool(global_c, "CanNmPassiveModeEnabled", False),
        bus_load_reduction_enabled=_param_bool(global_c, "CanNmBusLoadReductionEnabled", False),
        bus_synchronization_enabled=_param_bool(global_c, "CanNmBusSynchronizationEnabled", False),
        com_user_data_support=_param_bool(global_c, "CanNmComUserDataSupport", False),
        pn_eira_calc_enabled=_param_bool(global_c, "CanNmPnEiraCalcEnabled", False),
        container_path=_container_path("CanNm", global_c),
    )


def update_cannm_global_config(
    svc: "CommunicationWorkbenchService",
    *,
    main_function_period_ms: Optional[float] = None,
    passive_mode_enabled: Optional[bool] = None,
    bus_load_reduction_enabled: Optional[bool] = None,
    bus_synchronization_enabled: Optional[bool] = None,
    com_user_data_support: Optional[bool] = None,
    pn_eira_calc_enabled: Optional[bool] = None,
) -> EcucContainerValue:
    """Update parameters on ``CanNm/CanNmGlobalConfig``."""
    global_c = _ensure_cannm_global(svc)
    period_sec: Optional[float] = None
    if main_function_period_ms is not None:
        period_sec = _ms_to_sec(main_function_period_ms, "CanNmMainFunctionPeriod")
        if period_sec <= 0:
            raise ValueError("CanNmMainFunctionPeriod 必须大于 0 ms")

    if period_sec is not None:
        svc._set_param("CanNm", global_c, "CanNmMainFunctionPeriod", period_sec, "ECUC-FLOAT-PARAM-DEF")
    for pname, val in (
        ("CanNmPassiveModeEnabled", passive_mode_enabled),
        ("CanNmBusLoadReductionEnabled", bus_load_reduction_enabled),
        ("CanNmBusSynchronizationEnabled", bus_synchronization_enabled),
        ("CanNmComUserDataSupport", com_user_data_support),
        ("CanNmPnEiraCalcEnabled", pn_eira_calc_enabled),
    ):
        if val is not None:
            svc._set_param("CanNm", global_c, pname, bool(val), "ECUC-BOOLEAN-PARAM-DEF")
    return global_c


def _next_cannm_pdu_id(svc: "CommunicationWorkbenchService", container_def_leaf: str, param_name: str) -> int:
    from .service import _iter_containers_by_def, _param_int

    cannm_cfg = svc._cfg("CanNm")
    used = [
        val
        for val in (_param_int(c, param_name) for c in _iter_containers_by_def(cannm_cfg, container_def_leaf))
        if val is not None
    ]
    return (max(used) + 1) if used else 0


def _collect_cannm_diag_paths(svc: "CommunicationWorkbenchService") -> Set[str]:
    return {d.container_path for d in collect_cannm_diagnostics(svc) if d.container_path}


def list_cannm_channel_rows(svc: "CommunicationWorkbenchService") -> List[CanNmChannelRow]:
    """List all ``CanNmChannelConfig`` entries with ms timings, refs, and PDUs."""
    from .service import (
        _container_path,
        _iter_containers_by_def,
        _param_float,
        _param_int,
        _param_str,
        _ref_leaf,
        _ref_raw,
    )

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        return []

    variants = _comm_channel_variant_map(svc)
    issue_paths = _collect_cannm_diag_paths(svc)

    # Also detect duplicate Rx/Tx PDU IDs across channels so row indicator highlights them.
    rx_id_counts: Dict[int, int] = {}
    tx_id_counts: Dict[int, int] = {}
    for c in _iter_containers_by_def(cannm_cfg, "CanNmRxPdu"):
        val = _param_int(c, "CanNmRxPduId")
        if val is not None:
            rx_id_counts[val] = rx_id_counts.get(val, 0) + 1
    for c in _iter_containers_by_def(cannm_cfg, "CanNmTxPdu"):
        val = _param_int(c, "CanNmTxConfirmationPduId")
        if val is not None:
            tx_id_counts[val] = tx_id_counts.get(val, 0) + 1

    rows: List[CanNmChannelRow] = []
    for ch in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig"):
        ch_path = _container_path("CanNm", ch)
        comm_ref = _ref_raw(ch, "CanNmComMNetworkHandleRef")
        comm_name = _ar_leaf(comm_ref)
        comm_var = variants.get(comm_name, "")

        rx_names: List[str] = []
        rx_refs: List[str] = []
        rx_ids: List[Optional[int]] = []
        tx_name = ""
        tx_ref = ""
        tx_id: Optional[int] = None
        ud_name = ""
        dup_id = False

        for sub in getattr(ch, "sub_containers", []) or []:
            leaf = _ar_leaf(getattr(sub, "definition_ref", None))
            if leaf == "CanNmRxPdu":
                rref = _ref_raw(sub, "CanNmRxPduRef")
                rname = _ar_leaf(rref)
                rid = _param_int(sub, "CanNmRxPduId")
                rx_refs.append(rref)
                rx_names.append(rname or sub.short_name)
                rx_ids.append(rid)
                if rid is not None and rx_id_counts.get(rid, 0) > 1:
                    dup_id = True
            elif leaf == "CanNmTxPdu":
                tx_ref = _ref_raw(sub, "CanNmTxPduRef")
                tx_name = _ar_leaf(tx_ref) or sub.short_name
                tx_id = _param_int(sub, "CanNmTxConfirmationPduId")
                if tx_id is not None and tx_id_counts.get(tx_id, 0) > 1:
                    dup_id = True
            elif leaf == "CanNmUserDataTxPdu":
                ud_name = _ref_leaf(sub, "CanNmTxUserDataPduRef") or sub.short_name

        has_issue = (ch_path in issue_paths) or dup_id or any(
            d_path.startswith(f"{ch_path}/") for d_path in issue_paths
        )

        rows.append(
            CanNmChannelRow(
                channel_name=ch.short_name,
                comm_channel_name=comm_name,
                comm_channel_ref=comm_ref,
                comm_nm_variant=comm_var,
                node_id=_param_int(ch, "CanNmNodeId"),
                nid_position=_param_str(ch, "CanNmPduNidPosition", "CANNM_PDU_OFF"),
                cbv_position=_param_str(ch, "CanNmPduCbvPosition", "CANNM_PDU_OFF"),
                timeout_time_ms=_sec_to_ms(_param_float(ch, "CanNmTimeoutTime")),
                msg_cycle_time_ms=_sec_to_ms(_param_float(ch, "CanNmMsgCycleTime")),
                msg_cycle_offset_ms=_sec_to_ms(_param_float(ch, "CanNmMsgCycleOffset")),
                msg_timeout_time_ms=_sec_to_ms(_param_float(ch, "CanNmMsgTimeoutTime")),
                repeat_message_time_ms=_sec_to_ms(_param_float(ch, "CanNmRepeatMessageTime")),
                wait_bus_sleep_time_ms=_sec_to_ms(_param_float(ch, "CanNmWaitBusSleepTime")),
                immediate_nm_transmissions=_param_int(ch, "CanNmImmediateNmTransmissions"),
                immediate_nm_cycle_time_ms=_sec_to_ms(_param_float(ch, "CanNmImmediateNmCycleTime")),
                user_data_length=_param_int(ch, "CanNmUserDataLength"),
                active_wakeup_bit_enabled=_param_bool(ch, "CanNmActiveWakeupBitEnabled", False),
                pn_enabled=_param_bool(ch, "CanNmPnEnabled", False),
                rx_pdu_names=rx_names,
                rx_pdu_refs=rx_refs,
                rx_pdu_ids=rx_ids,
                tx_pdu_name=tx_name,
                tx_pdu_ref=tx_ref,
                tx_pdu_id=tx_id,
                user_data_tx_pdu_name=ud_name,
                has_issue=has_issue,
                container_path=ch_path,
            )
        )
    return rows


def _resolve_pdu_ref(svc: "CommunicationWorkbenchService", raw_ref: str) -> str:
    text = (raw_ref or "").strip()
    if not text:
        return ""
    if "/" in text:
        return text
    return svc._ref_prefix("EcuC", f"EcucPduCollection/{text}")


def _resolve_comm_channel_ref(svc: "CommunicationWorkbenchService", raw_ref: str) -> str:
    text = (raw_ref or "").strip()
    if not text:
        return ""
    if "/" in text:
        return text
    return svc._ref_prefix("ComM", f"ComMConfigSet/{text}")


def add_cannm_channel(
    svc: "CommunicationWorkbenchService",
    *,
    channel_name: str,
    comm_channel_ref: str = "",
    node_id: int = 0,
    nid_position: str = "CANNM_PDU_BYTE_0",
    cbv_position: str = "CANNM_PDU_BYTE_1",
    timeout_time_ms: float = 1000.0,
    msg_cycle_time_ms: float = 100.0,
    msg_cycle_offset_ms: float = 0.0,
    msg_timeout_time_ms: float = 60.0,
    repeat_message_time_ms: float = 400.0,
    wait_bus_sleep_time_ms: float = 750.0,
    immediate_nm_transmissions: int = 0,
    immediate_nm_cycle_time_ms: Optional[float] = None,
    user_data_length: int = 6,
    active_wakeup_bit_enabled: bool = False,
    pn_enabled: bool = False,
    rx_pdu_ref: str = "",
    tx_pdu_ref: str = "",
) -> EcucContainerValue:
    """Create a ``CanNmChannelConfig`` under ``CanNmGlobalConfig``."""
    from .service import _iter_containers_by_def

    channel_name = (channel_name or "").strip()
    if not channel_name:
        raise ValueError("CanNm 通道名不能为空")
    if nid_position not in CANNM_PDU_POSITIONS:
        raise ValueError(f"不支持的 CanNmPduNidPosition: {nid_position!r}")
    if cbv_position not in CANNM_PDU_POSITIONS:
        raise ValueError(f"不支持的 CanNmPduCbvPosition: {cbv_position!r}")
    if isinstance(node_id, bool) or not (0 <= int(node_id) <= 255):
        raise ValueError(f"CanNmNodeId 超出范围 (0..255): {node_id!r}")
    if isinstance(user_data_length, bool) or not (0 <= int(user_data_length) <= 64):
        raise ValueError(f"CanNmUserDataLength 超出范围 (0..64): {user_data_length!r}")

    timeout_sec = _ms_to_sec(timeout_time_ms, "CanNmTimeoutTime")
    msg_cycle_sec = _ms_to_sec(msg_cycle_time_ms, "CanNmMsgCycleTime")
    msg_offset_sec = _ms_to_sec(msg_cycle_offset_ms, "CanNmMsgCycleOffset")
    msg_timeout_sec = _ms_to_sec(msg_timeout_time_ms, "CanNmMsgTimeoutTime")
    repeat_sec = _ms_to_sec(repeat_message_time_ms, "CanNmRepeatMessageTime")
    wait_sleep_sec = _ms_to_sec(wait_bus_sleep_time_ms, "CanNmWaitBusSleepTime")
    imm_cycle_sec = (
        _ms_to_sec(immediate_nm_cycle_time_ms, "CanNmImmediateNmCycleTime")
        if immediate_nm_cycle_time_ms is not None
        else None
    )

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        raise ValueError("当前工程未加载 CanNm 模块")
    if any(c.short_name == channel_name for c in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig")):
        raise ValueError(f"CanNmChannelConfig '{channel_name}' 已存在")

    global_c = _ensure_cannm_global(svc)
    svc._check_editable("CanNm", global_c, None)

    base = svc._module_base_def("CanNm")
    ch_def = f"{base}/CanNmGlobalConfig/CanNmChannelConfig"
    ch_c = EcucContainerValue(
        short_name=channel_name,
        definition_ref=ch_def,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    global_c.add_sub_container(ch_c)

    try:
        svc._set_param("CanNm", ch_c, "CanNmNodeId", int(node_id), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmPduNidPosition", nid_position, "ECUC-ENUMERATION-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmPduCbvPosition", cbv_position, "ECUC-ENUMERATION-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmTimeoutTime", timeout_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmMsgCycleTime", msg_cycle_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmMsgCycleOffset", msg_offset_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmMsgTimeoutTime", msg_timeout_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmRepeatMessageTime", repeat_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmWaitBusSleepTime", wait_sleep_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param(
            "CanNm", ch_c, "CanNmImmediateNmTransmissions", int(immediate_nm_transmissions), "ECUC-INTEGER-PARAM-DEF"
        )
        if imm_cycle_sec is not None:
            svc._set_param("CanNm", ch_c, "CanNmImmediateNmCycleTime", imm_cycle_sec, "ECUC-FLOAT-PARAM-DEF")
        svc._set_param("CanNm", ch_c, "CanNmUserDataLength", int(user_data_length), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param(
            "CanNm", ch_c, "CanNmActiveWakeupBitEnabled", bool(active_wakeup_bit_enabled), "ECUC-BOOLEAN-PARAM-DEF"
        )
        svc._set_param("CanNm", ch_c, "CanNmPnEnabled", bool(pn_enabled), "ECUC-BOOLEAN-PARAM-DEF")

        eff_comm_ref = _resolve_comm_channel_ref(svc, comm_channel_ref)
        if eff_comm_ref:
            svc._set_ref(
                "CanNm",
                ch_c,
                "CanNmComMNetworkHandleRef",
                eff_comm_ref,
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )

        eff_rx_ref = _resolve_pdu_ref(svc, rx_pdu_ref)
        if eff_rx_ref:
            rx_c = EcucContainerValue(
                short_name="CanNmRxPdu",
                definition_ref=f"{ch_def}/CanNmRxPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            ch_c.add_sub_container(rx_c)
            svc._set_param(
                "CanNm",
                rx_c,
                "CanNmRxPduId",
                _next_cannm_pdu_id(svc, "CanNmRxPdu", "CanNmRxPduId"),
                "ECUC-INTEGER-PARAM-DEF",
            )
            svc._set_ref("CanNm", rx_c, "CanNmRxPduRef", eff_rx_ref)

        eff_tx_ref = _resolve_pdu_ref(svc, tx_pdu_ref)
        if eff_tx_ref:
            tx_c = EcucContainerValue(
                short_name="CanNmTxPdu",
                definition_ref=f"{ch_def}/CanNmTxPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            ch_c.add_sub_container(tx_c)
            svc._set_param(
                "CanNm",
                tx_c,
                "CanNmTxConfirmationPduId",
                _next_cannm_pdu_id(svc, "CanNmTxPdu", "CanNmTxConfirmationPduId"),
                "ECUC-INTEGER-PARAM-DEF",
            )
            svc._set_ref("CanNm", tx_c, "CanNmTxPduRef", eff_tx_ref)
    except PreLockedError:
        global_c.remove_sub_container(ch_c)
        raise

    svc._refresh_project_references()
    return ch_c


def update_cannm_channel(
    svc: "CommunicationWorkbenchService",
    channel_name: str,
    *,
    comm_channel_ref: Optional[str] = None,
    node_id: Optional[int] = None,
    nid_position: Optional[str] = None,
    cbv_position: Optional[str] = None,
    timeout_time_ms: Optional[float] = None,
    msg_cycle_time_ms: Optional[float] = None,
    msg_cycle_offset_ms: Optional[float] = None,
    msg_timeout_time_ms: Optional[float] = None,
    repeat_message_time_ms: Optional[float] = None,
    wait_bus_sleep_time_ms: Optional[float] = None,
    immediate_nm_transmissions: Optional[int] = None,
    immediate_nm_cycle_time_ms: Optional[float] = None,
    user_data_length: Optional[int] = None,
    active_wakeup_bit_enabled: Optional[bool] = None,
    pn_enabled: Optional[bool] = None,
    rx_pdu_ref: Optional[str] = None,
    tx_pdu_ref: Optional[str] = None,
) -> EcucContainerValue:
    """Update parameters/references on an existing ``CanNmChannelConfig``."""
    from .service import _iter_containers_by_def

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        raise ValueError("当前工程未加载 CanNm 模块")
    ch_c = next(
        (c for c in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig") if c.short_name == channel_name),
        None,
    )
    if ch_c is None:
        raise ValueError(f"未找到 CanNmChannelConfig '{channel_name}'")

    # Atomic input validation before mutation.
    if nid_position is not None and nid_position not in CANNM_PDU_POSITIONS:
        raise ValueError(f"不支持的 CanNmPduNidPosition: {nid_position!r}")
    if cbv_position is not None and cbv_position not in CANNM_PDU_POSITIONS:
        raise ValueError(f"不支持的 CanNmPduCbvPosition: {cbv_position!r}")
    if node_id is not None and (isinstance(node_id, bool) or not (0 <= int(node_id) <= 255)):
        raise ValueError(f"CanNmNodeId 超出范围 (0..255): {node_id!r}")
    if user_data_length is not None and (
        isinstance(user_data_length, bool) or not (0 <= int(user_data_length) <= 64)
    ):
        raise ValueError(f"CanNmUserDataLength 超出范围 (0..64): {user_data_length!r}")

    timing_updates: List[Tuple[str, float]] = []
    for pname, ms_val in (
        ("CanNmTimeoutTime", timeout_time_ms),
        ("CanNmMsgCycleTime", msg_cycle_time_ms),
        ("CanNmMsgCycleOffset", msg_cycle_offset_ms),
        ("CanNmMsgTimeoutTime", msg_timeout_time_ms),
        ("CanNmRepeatMessageTime", repeat_message_time_ms),
        ("CanNmWaitBusSleepTime", wait_bus_sleep_time_ms),
        ("CanNmImmediateNmCycleTime", immediate_nm_cycle_time_ms),
    ):
        if ms_val is not None:
            timing_updates.append((pname, _ms_to_sec(ms_val, pname)))

    if node_id is not None:
        svc._set_param("CanNm", ch_c, "CanNmNodeId", int(node_id), "ECUC-INTEGER-PARAM-DEF")
    if nid_position is not None:
        svc._set_param("CanNm", ch_c, "CanNmPduNidPosition", nid_position, "ECUC-ENUMERATION-PARAM-DEF")
    if cbv_position is not None:
        svc._set_param("CanNm", ch_c, "CanNmPduCbvPosition", cbv_position, "ECUC-ENUMERATION-PARAM-DEF")
    for pname, sec_val in timing_updates:
        svc._set_param("CanNm", ch_c, pname, sec_val, "ECUC-FLOAT-PARAM-DEF")
    if immediate_nm_transmissions is not None:
        svc._set_param(
            "CanNm", ch_c, "CanNmImmediateNmTransmissions", int(immediate_nm_transmissions), "ECUC-INTEGER-PARAM-DEF"
        )
    if user_data_length is not None:
        svc._set_param("CanNm", ch_c, "CanNmUserDataLength", int(user_data_length), "ECUC-INTEGER-PARAM-DEF")
    if active_wakeup_bit_enabled is not None:
        svc._set_param(
            "CanNm", ch_c, "CanNmActiveWakeupBitEnabled", bool(active_wakeup_bit_enabled), "ECUC-BOOLEAN-PARAM-DEF"
        )
    if pn_enabled is not None:
        svc._set_param("CanNm", ch_c, "CanNmPnEnabled", bool(pn_enabled), "ECUC-BOOLEAN-PARAM-DEF")

    if comm_channel_ref is not None:
        eff_comm = _resolve_comm_channel_ref(svc, comm_channel_ref)
        if eff_comm:
            svc._set_ref(
                "CanNm",
                ch_c,
                "CanNmComMNetworkHandleRef",
                eff_comm,
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        else:
            svc._check_editable("CanNm", ch_c, "CanNmComMNetworkHandleRef")
            ch_c.reference_values.pop("CanNmComMNetworkHandleRef", None)
            svc._mark_modified("CanNm")

    ch_def = ch_c.definition_ref or f"{svc._module_base_def('CanNm')}/CanNmGlobalConfig/CanNmChannelConfig"

    if rx_pdu_ref is not None:
        eff_rx = _resolve_pdu_ref(svc, rx_pdu_ref)
        rx_sub = next(
            (s for s in getattr(ch_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "CanNmRxPdu"),
            None,
        )
        if eff_rx:
            if rx_sub is None:
                svc._check_editable("CanNm", ch_c, None)
                rx_sub = EcucContainerValue(
                    short_name="CanNmRxPdu",
                    definition_ref=f"{ch_def}/CanNmRxPdu",
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                ch_c.add_sub_container(rx_sub)
                svc._set_param(
                    "CanNm",
                    rx_sub,
                    "CanNmRxPduId",
                    _next_cannm_pdu_id(svc, "CanNmRxPdu", "CanNmRxPduId"),
                    "ECUC-INTEGER-PARAM-DEF",
                )
            svc._set_ref("CanNm", rx_sub, "CanNmRxPduRef", eff_rx)
        elif rx_sub is not None:
            svc._check_editable("CanNm", ch_c, None)
            ch_c.remove_sub_container(rx_sub)
            svc._mark_modified("CanNm")

    if tx_pdu_ref is not None:
        eff_tx = _resolve_pdu_ref(svc, tx_pdu_ref)
        tx_sub = next(
            (s for s in getattr(ch_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "CanNmTxPdu"),
            None,
        )
        if eff_tx:
            if tx_sub is None:
                svc._check_editable("CanNm", ch_c, None)
                tx_sub = EcucContainerValue(
                    short_name="CanNmTxPdu",
                    definition_ref=f"{ch_def}/CanNmTxPdu",
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                ch_c.add_sub_container(tx_sub)
                svc._set_param(
                    "CanNm",
                    tx_sub,
                    "CanNmTxConfirmationPduId",
                    _next_cannm_pdu_id(svc, "CanNmTxPdu", "CanNmTxConfirmationPduId"),
                    "ECUC-INTEGER-PARAM-DEF",
                )
            svc._set_ref("CanNm", tx_sub, "CanNmTxPduRef", eff_tx)
        elif tx_sub is not None:
            svc._check_editable("CanNm", ch_c, None)
            ch_c.remove_sub_container(tx_sub)
            if hasattr(svc.project, "unregister_container_references"):
                svc.project.unregister_container_references(tx_sub)
            svc._mark_modified("CanNm")

    svc._refresh_project_references()
    return ch_c


def delete_cannm_channel(svc: "CommunicationWorkbenchService", channel_name: str) -> bool:
    """Remove a ``CanNmChannelConfig`` from ``CanNmGlobalConfig``."""
    from .service import _iter_containers_by_def

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        return False
    ch_c = next(
        (c for c in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig") if c.short_name == channel_name),
        None,
    )
    if ch_c is None or getattr(ch_c, "parent", None) is None:
        return False
    svc._check_editable("CanNm", ch_c, None)
    ch_c.parent.remove_sub_container(ch_c)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(ch_c)
    svc._mark_modified("CanNm")
    svc._refresh_project_references()
    return True


def collect_cannm_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate CanNm global config and per-channel timing / NID-CBV / ref constraints."""
    from .service import (
        _container_path,
        _iter_containers_by_def,
        _param_float,
        _param_int,
        _param_str,
    )

    cannm_cfg = svc._cfg("CanNm")
    if cannm_cfg is None:
        return []

    diags: List[CommDiagnostic] = []
    global_c = _find_cannm_global(svc)
    passive_mode = _param_bool(global_c, "CanNmPassiveModeEnabled", False)
    main_period = _param_float(global_c, "CanNmMainFunctionPeriod")

    if global_c is not None and main_period is not None and main_period <= 0:
        diags.append(
            CommDiagnostic(
                severity="error",
                code="CANNM_TIMING_INVALID",
                message=f"CanNmMainFunctionPeriod 必须大于 0（当前为 {main_period} s）",
                module_name="CanNm",
                container_path=_container_path("CanNm", global_c),
                parameter_name="CanNmMainFunctionPeriod",
                workbench_tab=7,
                suggested_fix="在页签 8 设置合理的主函数调度周期（如 10 ms）",
                auto_fixable=True,
            )
        )

    ecuc_pdus = {c.short_name for c in _iter_containers_by_def(svc._cfg("EcuC"), "Pdu")} if svc._cfg("EcuC") else set()
    comm_variants = _comm_channel_variant_map(svc)

    for ch in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig"):
        ch_path = _container_path("CanNm", ch)
        nid_pos = _param_str(ch, "CanNmPduNidPosition", "CANNM_PDU_OFF").upper()
        cbv_pos = _param_str(ch, "CanNmPduCbvPosition", "CANNM_PDU_OFF").upper()

        # 1. NID vs CBV conflict
        nid_cbv_bad = False
        if nid_pos != "CANNM_PDU_OFF" and cbv_pos != "CANNM_PDU_OFF" and nid_pos == cbv_pos:
            nid_cbv_bad = True
        elif nid_pos == "CANNM_PDU_OFF" and cbv_pos == "CANNM_PDU_BYTE_1":
            nid_cbv_bad = True
        elif cbv_pos == "CANNM_PDU_OFF" and nid_pos == "CANNM_PDU_BYTE_1":
            nid_cbv_bad = True
        if nid_cbv_bad:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="CANNM_NID_CBV_CONFLICT",
                    message=(
                        f"CanNm 通道 '{ch.short_name}' 的 NID({nid_pos}) 与 CBV({cbv_pos}) 字节位置冲突"
                    ),
                    module_name="CanNm",
                    container_path=ch_path,
                    parameter_name="CanNmPduCbvPosition",
                    workbench_tab=7,
                    suggested_fix="将 NID 与 CBV 分别设为 Byte0 / Byte1，或一键修复",
                    auto_fixable=True,
                )
            )

        # 2. Timing inequality & sign checks
        t_timeout = _param_float(ch, "CanNmTimeoutTime")
        t_cycle = _param_float(ch, "CanNmMsgCycleTime")
        t_msg_to = _param_float(ch, "CanNmMsgTimeoutTime")
        t_repeat = _param_float(ch, "CanNmRepeatMessageTime")
        t_wait = _param_float(ch, "CanNmWaitBusSleepTime")
        t_offset = _param_float(ch, "CanNmMsgCycleOffset")
        imm_cnt = _param_int(ch, "CanNmImmediateNmTransmissions") or 0
        t_imm = _param_float(ch, "CanNmImmediateNmCycleTime")

        timing_reasons: List[str] = []
        for pname, val in (
            ("CanNmTimeoutTime", t_timeout),
            ("CanNmMsgCycleTime", t_cycle),
            ("CanNmMsgTimeoutTime", t_msg_to),
            ("CanNmRepeatMessageTime", t_repeat),
            ("CanNmWaitBusSleepTime", t_wait),
            ("CanNmMsgCycleOffset", t_offset),
        ):
            if val is not None and val < 0:
                timing_reasons.append(f"{pname}<0")
        if t_timeout is not None and t_timeout <= 0:
            timing_reasons.append("CanNmTimeoutTime<=0")
        if t_wait is not None and t_wait <= 0:
            timing_reasons.append("CanNmWaitBusSleepTime<=0")

        if not passive_mode:
            if t_cycle is not None and t_cycle <= 0:
                timing_reasons.append("CanNmMsgCycleTime<=0")
            if t_timeout is not None and t_cycle is not None and t_timeout <= t_cycle:
                timing_reasons.append("CanNmTimeoutTime<=CanNmMsgCycleTime")
            if t_msg_to is not None and t_msg_to <= 0:
                timing_reasons.append("CanNmMsgTimeoutTime<=0")
            if t_msg_to is not None and t_cycle is not None and t_msg_to >= t_cycle:
                timing_reasons.append("CanNmMsgTimeoutTime>=CanNmMsgCycleTime")

        if timing_reasons:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="CANNM_TIMING_INVALID",
                    message=(
                        f"CanNm 通道 '{ch.short_name}' 时序参数非法：{', '.join(timing_reasons)}"
                    ),
                    module_name="CanNm",
                    container_path=ch_path,
                    parameter_name="CanNmTimeoutTime",
                    workbench_tab=7,
                    suggested_fix="主动模式须满足 CanNmMsgTimeoutTime < CanNmMsgCycleTime < CanNmTimeoutTime",
                    auto_fixable=True,
                )
            )

        # 3. MainFunctionPeriod divisibility
        if main_period is not None and main_period > 0:
            non_mult: List[str] = []
            check_fields: List[Tuple[str, Optional[float]]] = [
                ("CanNmTimeoutTime", t_timeout),
                ("CanNmRepeatMessageTime", t_repeat),
                ("CanNmWaitBusSleepTime", t_wait),
            ]
            if not passive_mode:
                check_fields.extend(
                    [
                        ("CanNmMsgCycleTime", t_cycle),
                        ("CanNmMsgCycleOffset", t_offset),
                        ("CanNmMsgTimeoutTime", t_msg_to),
                    ]
                )
                if imm_cnt > 0:
                    check_fields.append(("CanNmImmediateNmCycleTime", t_imm))
            for pname, val in check_fields:
                if val is not None and val > 0 and not _is_multiple(val, main_period):
                    non_mult.append(f"{pname}={_sec_to_ms(val)}ms")
            if non_mult:
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="CANNM_PERIOD_NOT_MULTIPLE",
                        message=(
                            f"CanNm 通道 '{ch.short_name}' 以下定时未对齐主周期 {_sec_to_ms(main_period)} ms："
                            f"{', '.join(non_mult)}"
                        ),
                        module_name="CanNm",
                        container_path=ch_path,
                        parameter_name="CanNmMsgCycleTime",
                        workbench_tab=7,
                        suggested_fix="将定时器对齐到 CanNmMainFunctionPeriod 整数倍或使用一键修复",
                        auto_fixable=True,
                    )
                )

        # 4. Reference integrity & ComMNmVariant alignment
        comm_rv = ch.reference_values.get("CanNmComMNetworkHandleRef")
        if comm_rv is None or not (comm_rv.value_ref or "").strip() or not svc._resolve_target_exists(comm_rv, "ComM"):
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="CANNM_BROKEN_REF",
                    message=f"CanNm 通道 '{ch.short_name}' 缺少或失效 ComM 通道引用 CanNmComMNetworkHandleRef",
                    module_name="CanNm",
                    container_path=ch_path,
                    parameter_name="CanNmComMNetworkHandleRef",
                    workbench_tab=7,
                    suggested_fix="在页签 8 绑定有效的 ComMChannel",
                )
            )
        else:
            comm_leaf = _ar_leaf(comm_rv.value_ref)
            variant = comm_variants.get(comm_leaf, "")
            expected_var = "PASSIVE" if passive_mode else "FULL"
            if comm_variants and variant and (
                variant == "NONE" or (variant in ("FULL", "PASSIVE") and variant != expected_var)
            ):
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="CANNM_COMM_VARIANT_MISMATCH",
                        message=(
                            f"CanNm 通道 '{ch.short_name}' 引用的 ComMChannel '{comm_leaf}' "
                            f"ComMNmVariant={variant} 与 CanNm 模式({expected_var}) 不一致"
                        ),
                        module_name="ComM",
                        container_path=ch_path,
                        parameter_name="ComMNmVariant",
                        workbench_tab=7,
                        suggested_fix=f"将 {comm_leaf}/ComMNetworkManagement/ComMNmVariant 设为 {expected_var}",
                        auto_fixable=True,
                    )
                )

        rx_subs = [
            s for s in getattr(ch, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "CanNmRxPdu"
        ]
        tx_subs = [
            s for s in getattr(ch, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "CanNmTxPdu"
        ]
        ud_subs = [
            s for s in getattr(ch, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "CanNmUserDataTxPdu"
        ]

        if not rx_subs:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="CANNM_BROKEN_REF",
                    message=f"CanNm 通道 '{ch.short_name}' 未配置任何 CanNmRxPdu",
                    module_name="CanNm",
                    container_path=ch_path,
                    parameter_name="CanNmRxPduRef",
                    workbench_tab=7,
                    suggested_fix="在页签 8 为该通道绑定 CanNmRxPduRef",
                )
            )

        for pdu_sub, ref_name, label in (
            *[(s, "CanNmRxPduRef", "CanNmRxPdu") for s in rx_subs],
            *[(s, "CanNmTxPduRef", "CanNmTxPdu") for s in tx_subs],
            *[(s, "CanNmTxUserDataPduRef", "CanNmUserDataTxPdu") for s in ud_subs],
        ):
            rv = pdu_sub.reference_values.get(ref_name)
            leaf = _ar_leaf(rv.value_ref) if rv is not None else ""
            bad = (
                rv is None
                or not (rv.value_ref or "").strip()
                or (ecuc_pdus and leaf not in ecuc_pdus)
                or not svc._resolve_target_exists(rv, "EcuC")
            )
            if bad:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="CANNM_BROKEN_REF",
                        message=f"CanNm 通道 '{ch.short_name}' 的 {label}/{ref_name} 引用无效或悬空",
                        module_name="CanNm",
                        container_path=_container_path("CanNm", pdu_sub),
                        parameter_name=ref_name,
                        workbench_tab=7,
                        suggested_fix=f"检查并选择有效的 EcuC Pdu 作为 {ref_name}",
                    )
                )

    return diags


# ======================================================================
# ComGwMapping Signal-Level Gateway
# ======================================================================


def _build_com_signal_index(
    svc: "CommunicationWorkbenchService",
) -> Dict[str, Tuple[EcucContainerValue, str, str, Optional[int], str]]:
    """Map every ComSignal / ComGroupSignal short_name to metadata.

    Returns ``short_name -> (container, ipdu_name, direction, bit_size, ref_path)``.
    """
    from .service import _get_all_refs, _iter_containers_by_def, _param_int, _param_str

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return {}

    _, _, sig_to_ipdu, ipdu_dir = svc._collect_ipdu_signals()

    # Include MICROSAR ComIPduSignalGroupRef -> ComSignalGroup -> ComGroupSignal association
    grp_to_ipdu: Dict[str, str] = {}
    for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
        for r in _get_all_refs(ipdu, "ComIPduSignalGroupRef"):
            if r.value_ref:
                grp_to_ipdu[_ar_leaf(r.value_ref)] = ipdu.short_name
    for grp in _iter_containers_by_def(com_cfg, "ComSignalGroup"):
        ipdu_leaf = ""
        for r in _get_all_refs(grp, "ComIPduRef"):
            if r.value_ref:
                ipdu_leaf = _ar_leaf(r.value_ref)
                break
        if ipdu_leaf and grp.short_name not in grp_to_ipdu:
            grp_to_ipdu[grp.short_name] = ipdu_leaf

    out: Dict[str, Tuple[EcucContainerValue, str, str, Optional[int], str]] = {}
    for sig in _iter_containers_by_def(com_cfg, "ComSignal"):
        ipdu_name = sig_to_ipdu.get(sig.short_name, "")
        raw_dir = ipdu_dir.get(ipdu_name, "")
        direction = "TX" if raw_dir in ("TX", "SEND") else ("RX" if raw_dir in ("RX", "RECEIVE") else "")
        bsize = _param_int(sig, "ComBitSize")
        if bsize is None:
            sig_type = _param_str(sig, "ComSignalType", "").upper()
            bsize = {
                "BOOLEAN": 1,
                "UINT8": 8,
                "SINT8": 8,
                "UINT16": 16,
                "SINT16": 16,
                "UINT32": 32,
                "SINT32": 32,
                "FLOAT32": 32,
                "UINT64": 64,
                "SINT64": 64,
                "FLOAT64": 64,
            }.get(sig_type)
        out[sig.short_name] = (sig, ipdu_name, direction, bsize, svc._container_ref_path("Com", sig))

    for grp in _iter_containers_by_def(com_cfg, "ComSignalGroup"):
        grp_ipdu = grp_to_ipdu.get(grp.short_name, "")
        raw_dir = ipdu_dir.get(grp_ipdu, "")
        direction = "TX" if raw_dir in ("TX", "SEND") else ("RX" if raw_dir in ("RX", "RECEIVE") else "")
        for sub in getattr(grp, "sub_containers", []) or []:
            if _ar_leaf(sub.definition_ref) == "ComGroupSignal":
                bsize = _param_int(sub, "ComBitSize")
                out[sub.short_name] = (sub, grp_ipdu, direction, bsize, svc._container_ref_path("Com", sub))
    return out


def _extract_gw_endpoint(
    sub: EcucContainerValue,
) -> Optional[Tuple[EcucContainerValue, EcucContainerValue, str, str, str, Optional[int]]]:
    """Decode either flat choice container or wrapper+child choice container.

    Returns ``(outer_container, ref_container, kind, signal_ref, ipdu_ref, bit_size)``
    or ``None`` if ``sub`` is unrelated.
    """
    from .service import _param_int, _ref_raw

    dref = (getattr(sub, "definition_ref", None) or "").strip().rstrip("/")
    parts = [p for p in dref.split("/") if p]
    leaf = parts[-1] if parts else ""
    parent_def = parts[-2] if len(parts) >= 2 else ""

    # 1) Canonical flat choice container: .../ComGwSource/ComGwSignal (or Description)
    if parent_def in ("ComGwSource", "ComGwDestination"):
        if leaf == "ComGwSignal":
            return (sub, sub, "SIGNAL", _ref_raw(sub, "ComGwSignalRef"), "", None)
        if leaf in ("ComGwSourceDescription", "ComGwDestinationDescription"):
            return (sub, sub, "DESCRIPTION", "", _ref_raw(sub, "ComGwIPduRef"), _param_int(sub, "ComBitSize"))

    # 2) Nested wrapper container: ComGwSource -> [ComGwSignal | ComGwSourceDescription]
    if leaf in ("ComGwSource", "ComGwDestination"):
        children = getattr(sub, "sub_containers", []) or []
        for child in children:
            cleaf = _ar_leaf(child.definition_ref)
            if cleaf == "ComGwSignal":
                return (sub, child, "SIGNAL", _ref_raw(child, "ComGwSignalRef"), "", None)
            if cleaf in ("ComGwSourceDescription", "ComGwDestinationDescription"):
                return (sub, child, "DESCRIPTION", "", _ref_raw(child, "ComGwIPduRef"), _param_int(child, "ComBitSize"))
        # Fallback when wrapper itself carries ComGwSignalRef (synthetic fixtures)
        sig_ref = _ref_raw(sub, "ComGwSignalRef")
        if sig_ref:
            return (sub, sub, "SIGNAL", sig_ref, "", None)
        ipdu_ref = _ref_raw(sub, "ComGwIPduRef")
        if ipdu_ref:
            return (sub, sub, "DESCRIPTION", "", ipdu_ref, _param_int(sub, "ComBitSize"))
        return (sub, sub, "MISSING", "", "", None)

    return None


def _is_gw_source(sub: EcucContainerValue) -> bool:
    dref = (getattr(sub, "definition_ref", None) or "").strip().rstrip("/")
    parts = [p for p in dref.split("/") if p]
    return "ComGwSource" in parts[-2:]


def _is_gw_dest(sub: EcucContainerValue) -> bool:
    dref = (getattr(sub, "definition_ref", None) or "").strip().rstrip("/")
    parts = [p for p in dref.split("/") if p]
    return "ComGwDestination" in parts[-2:]


def get_com_signal_gateway_status(svc: "CommunicationWorkbenchService") -> Tuple[bool, str]:
    """Return ``(is_enabled, raw_display_value)`` for ``ComGeneral/ComSignalGateway``."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return True, "-"
    gen = next(iter(_iter_containers_by_def(com_cfg, "ComGeneral")), None)
    if gen is None:
        return False, "NONE"
    raw = _param_raw(gen, "ComSignalGateway")
    if raw is None:
        return False, "NONE"
    if isinstance(raw, bool):
        return raw, ("true" if raw else "false")
    text = str(raw).strip()
    if not text or text.upper() == "NONE" or text.lower() == "false":
        return False, text or "NONE"
    return True, text


def resolve_com_signal_gateway_enable_value(svc: "CommunicationWorkbenchService") -> Tuple[Any, str]:
    """Inspect loaded Com BSWMD to select the valid non-NONE ``ComSignalGateway`` value and dest_type."""
    mgr = svc._mgr("Com")
    mdef = getattr(mgr, "module_def", None) if mgr is not None else None
    if mdef is not None:
        com_gen_def = getattr(mdef, "containers", {}).get("ComGeneral") if hasattr(mdef, "containers") else None
        if com_gen_def is not None and hasattr(com_gen_def, "parameters"):
            pdef = com_gen_def.parameters.get("ComSignalGateway")
            if pdef is not None:
                lits = getattr(pdef, "literals", None)
                if lits:
                    for lit in lits:
                        name = str(lit.short_name if hasattr(lit, "short_name") else lit).strip()
                        if name and name.upper() != "NONE":
                            return name, "ECUC-ENUMERATION-PARAM-DEF"
                ptype = str(getattr(pdef, "param_type", "") or "").upper()
                if "BOOL" in ptype:
                    return True, "ECUC-BOOLEAN-PARAM-DEF"
    return "MINIMALSIGNALPROCESSING", "ECUC-ENUMERATION-PARAM-DEF"


def list_com_gw_rows(svc: "CommunicationWorkbenchService") -> List[ComGwMappingRow]:
    """List flattened 1-to-N destination rows for every ``Com/ComConfig/ComGwMapping``."""
    from .service import _container_path, _iter_containers_by_def, _param_str

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return []

    sig_idx = _build_com_signal_index(svc)
    ipdu_dirs: Dict[str, str] = {}
    for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
        raw_d = _param_str(ipdu, "ComIPduDirection", "").upper()
        ipdu_dirs[ipdu.short_name] = "TX" if raw_d == "SEND" else ("RX" if raw_d == "RECEIVE" else "")

    mappings = list(_iter_containers_by_def(com_cfg, "ComGwMapping"))
    parsed_mappings: List[Tuple[EcucContainerValue, Any, List[Any]]] = []
    dest_target_counts: Dict[str, int] = {}

    for m_c in mappings:
        src_ep = None
        dest_eps: List[Any] = []
        for sub in getattr(m_c, "sub_containers", []) or []:
            ep = _extract_gw_endpoint(sub)
            if ep is None:
                continue
            if _is_gw_source(sub) and src_ep is None:
                src_ep = ep
            elif _is_gw_dest(sub):
                dest_eps.append(ep)
                if ep[2] == "SIGNAL":
                    d_leaf = _ar_leaf(ep[3])
                    if d_leaf:
                        dest_target_counts[d_leaf] = dest_target_counts.get(d_leaf, 0) + 1
        parsed_mappings.append((m_c, src_ep, dest_eps))

    rows: List[ComGwMappingRow] = []
    for m_c, src_ep, dest_eps in parsed_mappings:
        m_path = _container_path("Com", m_c)

        # Decode source endpoint
        src_kind = src_ep[2] if src_ep else "MISSING"
        src_ref = (src_ep[3] if src_kind == "SIGNAL" else src_ep[4]) if src_ep else ""
        src_name = _ar_leaf(src_ref) if src_ref else ""
        src_ipdu = ""
        src_dir = ""
        src_bsize: Optional[int] = src_ep[5] if src_ep else None
        broken_src = False

        if src_ep is None or src_kind == "MISSING" or not src_ref:
            broken_src = True
        elif src_kind == "SIGNAL":
            info = sig_idx.get(src_name)
            if info is None:
                broken_src = True
            else:
                src_ipdu, src_dir, src_bsize = info[1], info[2], info[3]
        else:  # DESCRIPTION
            if src_name not in ipdu_dirs:
                broken_src = True
            else:
                src_ipdu = src_name
                src_dir = ipdu_dirs[src_name]

        src_dir_bad = (not broken_src) and bool(src_dir) and src_dir != "RX"

        if not dest_eps:
            rows.append(
                ComGwMappingRow(
                    mapping_name=m_c.short_name,
                    source_kind=src_kind,
                    source_signal_name=src_name,
                    source_signal_ref=src_ref,
                    source_ipdu_name=src_ipdu,
                    source_direction=src_dir,
                    source_bit_size=src_bsize,
                    dest_container_name="",
                    dest_index=1,
                    dest_count=0,
                    dest_kind="MISSING",
                    has_broken_src=broken_src,
                    has_broken_dest=True,
                    has_direction_error=src_dir_bad,
                    container_path=m_path,
                )
            )
            continue

        dest_total = len(dest_eps)
        for d_idx, d_ep in enumerate(dest_eps, start=1):
            outer_c, _ref_c, dest_kind, d_sig_ref, d_ipdu_ref, d_bsize = d_ep
            dest_ref = d_sig_ref if dest_kind == "SIGNAL" else d_ipdu_ref
            dest_name = _ar_leaf(dest_ref) if dest_ref else ""
            dest_ipdu = ""
            dest_dir = ""
            broken_dest = False

            if dest_kind == "MISSING" or not dest_ref:
                broken_dest = True
            elif dest_kind == "SIGNAL":
                info = sig_idx.get(dest_name)
                if info is None:
                    broken_dest = True
                else:
                    dest_ipdu, dest_dir, d_bsize = info[1], info[2], info[3]
            else:
                if dest_name not in ipdu_dirs:
                    broken_dest = True
                else:
                    dest_ipdu = dest_name
                    dest_dir = ipdu_dirs[dest_name]

            dest_dir_bad = (not broken_dest) and bool(dest_dir) and dest_dir != "TX"
            size_mismatch = (
                (not broken_src)
                and (not broken_dest)
                and src_bsize is not None
                and d_bsize is not None
                and src_bsize != d_bsize
            )
            dest_conflict = dest_kind == "SIGNAL" and bool(dest_name) and dest_target_counts.get(dest_name, 0) > 1

            rows.append(
                ComGwMappingRow(
                    mapping_name=m_c.short_name,
                    source_kind=src_kind,
                    source_signal_name=src_name,
                    source_signal_ref=src_ref,
                    source_ipdu_name=src_ipdu,
                    source_direction=src_dir,
                    source_bit_size=src_bsize,
                    dest_container_name=outer_c.short_name,
                    dest_index=d_idx,
                    dest_count=dest_total,
                    dest_kind=dest_kind,
                    dest_signal_name=dest_name,
                    dest_signal_ref=dest_ref,
                    dest_ipdu_name=dest_ipdu,
                    dest_direction=dest_dir,
                    dest_bit_size=d_bsize,
                    has_broken_src=broken_src,
                    has_broken_dest=broken_dest,
                    has_direction_error=(src_dir_bad or dest_dir_bad),
                    has_size_mismatch=size_mismatch,
                    has_dest_conflict=dest_conflict,
                    container_path=m_path,
                    dest_container_path=_container_path("Com", outer_c),
                )
            )
    return rows


def _resolve_com_signal_ref(svc: "CommunicationWorkbenchService", raw_ref: str) -> str:
    text = (raw_ref or "").strip()
    if not text:
        return ""
    if "/" in text:
        return text
    sig_idx = _build_com_signal_index(svc)
    if text in sig_idx:
        return sig_idx[text][4]
    return svc._ref_prefix("Com", f"ComConfig/{text}")


def _attach_gw_dest(
    svc: "CommunicationWorkbenchService",
    mapping_c: EcucContainerValue,
    dest_short_name: str,
    dest_signal_ref: str,
) -> EcucContainerValue:
    base = svc._module_base_def("Com")
    dest_c = EcucContainerValue(
        short_name=dest_short_name,
        definition_ref=f"{base}/ComConfig/ComGwMapping/ComGwDestination/ComGwSignal",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    mapping_c.add_sub_container(dest_c)
    try:
        svc._set_ref(
            "Com",
            dest_c,
            "ComGwSignalRef",
            _resolve_com_signal_ref(svc, dest_signal_ref),
            dest_type="ECUC-CHOICE-REFERENCE-DEF",
            def_path=f"{base}/ComConfig/ComGwMapping/ComGwDestination/ComGwSignal/ComGwSignalRef",
        )
    except PreLockedError:
        mapping_c.remove_sub_container(dest_c)
        raise
    return dest_c


def _unique_gw_dest_name(mapping_c: EcucContainerValue, dest_sig_ref: str) -> str:
    existing = {s.short_name for s in getattr(mapping_c, "sub_containers", []) or []}
    leaf = _ar_leaf(dest_sig_ref) or "Dest"
    candidate = f"ComGwDestination_{leaf}"
    if candidate not in existing:
        return candidate
    idx = 2
    while f"{candidate}_{idx}" in existing:
        idx += 1
    return f"{candidate}_{idx}"


def add_com_gw_mapping(
    svc: "CommunicationWorkbenchService",
    *,
    mapping_name: str,
    source_signal_ref: str,
    dest_signal_refs: Sequence[str],
    enable_gateway: bool = True,
) -> EcucContainerValue:
    """Create a ``Com/ComConfig/ComGwMapping`` with canonical flat choice containers."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        raise ValueError("当前工程未加载 Com 模块")

    mapping_name = (mapping_name or "").strip()
    source_signal_ref = (source_signal_ref or "").strip()
    clean_dests = [str(r or "").strip() for r in dest_signal_refs if str(r or "").strip()]
    if not mapping_name or not source_signal_ref or not clean_dests:
        raise ValueError("映射名、源信号与至少一个目的信号均不能为空")

    if any(c.short_name == mapping_name for c in _iter_containers_by_def(com_cfg, "ComGwMapping")):
        raise ValueError(f"ComGwMapping '{mapping_name}' 已存在")

    com_config = next(iter(_iter_containers_by_def(com_cfg, "ComConfig")), None)
    if com_config is None:
        base = svc._module_base_def("Com")
        svc._check_editable("Com", com_cfg, None)
        com_config = EcucContainerValue(
            short_name="ComConfig",
            definition_ref=f"{base}/ComConfig",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        com_cfg.add_container(com_config)

    svc._check_editable("Com", com_config, None)
    base = svc._module_base_def("Com")
    mapping_c = EcucContainerValue(
        short_name=mapping_name,
        definition_ref=f"{base}/ComConfig/ComGwMapping",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    com_config.add_sub_container(mapping_c)
    try:
        src_c = EcucContainerValue(
            short_name=f"ComGwSource_{_ar_leaf(source_signal_ref) or 'Src'}",
            definition_ref=f"{base}/ComConfig/ComGwMapping/ComGwSource/ComGwSignal",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        mapping_c.add_sub_container(src_c)
        svc._set_ref(
            "Com",
            src_c,
            "ComGwSignalRef",
            _resolve_com_signal_ref(svc, source_signal_ref),
            dest_type="ECUC-CHOICE-REFERENCE-DEF",
            def_path=f"{base}/ComConfig/ComGwMapping/ComGwSource/ComGwSignal/ComGwSignalRef",
        )
        for d_ref in clean_dests:
            _attach_gw_dest(svc, mapping_c, _unique_gw_dest_name(mapping_c, d_ref), d_ref)
    except PreLockedError:
        com_config.remove_sub_container(mapping_c)
        raise

    if enable_gateway:
        enabled, _ = get_com_signal_gateway_status(svc)
        if not enabled:
            gen = next(iter(_iter_containers_by_def(com_cfg, "ComGeneral")), None)
            created_gen = False
            try:
                if gen is None:
                    svc._check_editable("Com", com_cfg, None)
                    gen = EcucContainerValue(
                        short_name="ComGeneral",
                        definition_ref=f"{svc._module_base_def('Com')}/ComGeneral",
                        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                    )
                    com_cfg.add_container(gen)
                    created_gen = True
                val, dest_type = resolve_com_signal_gateway_enable_value(svc)
                svc._set_param("Com", gen, "ComSignalGateway", val, dest_type)
            except PreLockedError:
                if created_gen and gen is not None:
                    com_cfg.remove_container(gen)

    svc._refresh_project_references()
    return mapping_c


def add_com_gw_destination(
    svc: "CommunicationWorkbenchService",
    mapping_name: str,
    dest_signal_ref: str,
) -> EcucContainerValue:
    """Append an additional ``ComGwDestination`` branch (1-to-N fan-out) to a mapping."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        raise ValueError("当前工程未加载 Com 模块")
    mapping_c = next(
        (c for c in _iter_containers_by_def(com_cfg, "ComGwMapping") if c.short_name == mapping_name),
        None,
    )
    if mapping_c is None:
        raise ValueError(f"未找到 ComGwMapping '{mapping_name}'")
    dest_signal_ref = (dest_signal_ref or "").strip()
    if not dest_signal_ref:
        raise ValueError("目的信号不能为空")

    svc._check_editable("Com", mapping_c, None)
    dest_c = _attach_gw_dest(svc, mapping_c, _unique_gw_dest_name(mapping_c, dest_signal_ref), dest_signal_ref)
    svc._mark_modified("Com")
    svc._refresh_project_references()
    return dest_c


def update_com_gw_mapping(
    svc: "CommunicationWorkbenchService",
    mapping_name: str,
    *,
    source_signal_ref: Optional[str] = None,
    dest_container_name: Optional[str] = None,
    dest_signal_ref: Optional[str] = None,
) -> EcucContainerValue:
    """Update source and/or a target destination branch of a ``ComGwMapping``."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        raise ValueError("当前工程未加载 Com 模块")
    mapping_c = next(
        (c for c in _iter_containers_by_def(com_cfg, "ComGwMapping") if c.short_name == mapping_name),
        None,
    )
    if mapping_c is None:
        raise ValueError(f"未找到 ComGwMapping '{mapping_name}'")

    base = svc._module_base_def("Com")

    if source_signal_ref is not None:
        src_ref = source_signal_ref.strip()
        if not src_ref:
            raise ValueError("源信号不能为空")
        src_sub = next(
            (s for s in getattr(mapping_c, "sub_containers", []) or [] if _is_gw_source(s)),
            None,
        )
        if src_sub is None:
            svc._check_editable("Com", mapping_c, None)
            src_sub = EcucContainerValue(
                short_name=f"ComGwSource_{_ar_leaf(src_ref) or 'Src'}",
                definition_ref=f"{base}/ComConfig/ComGwMapping/ComGwSource/ComGwSignal",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            mapping_c.add_sub_container(src_sub)
            ref_target = src_sub
        else:
            ep = _extract_gw_endpoint(src_sub)
            ref_target = ep[1] if ep else src_sub
        svc._set_ref(
            "Com",
            ref_target,
            "ComGwSignalRef",
            _resolve_com_signal_ref(svc, src_ref),
            dest_type="ECUC-CHOICE-REFERENCE-DEF",
            def_path=f"{base}/ComConfig/ComGwMapping/ComGwSource/ComGwSignal/ComGwSignalRef",
        )

    if dest_signal_ref is not None:
        d_ref = dest_signal_ref.strip()
        if not d_ref:
            raise ValueError("目的信号不能为空")
        dest_subs = [s for s in getattr(mapping_c, "sub_containers", []) or [] if _is_gw_dest(s)]
        target_outer: Optional[EcucContainerValue] = None
        if dest_container_name:
            target_outer = next((d for d in dest_subs if d.short_name == dest_container_name), None)
            if target_outer is None:
                raise ValueError(f"映射 '{mapping_name}' 下未找到目的分支 '{dest_container_name}'")
        elif dest_subs:
            target_outer = dest_subs[0]

        if target_outer is None:
            svc._check_editable("Com", mapping_c, None)
            _attach_gw_dest(svc, mapping_c, _unique_gw_dest_name(mapping_c, d_ref), d_ref)
        else:
            ep = _extract_gw_endpoint(target_outer)
            ref_target = ep[1] if ep else target_outer
            svc._set_ref(
                "Com",
                ref_target,
                "ComGwSignalRef",
                _resolve_com_signal_ref(svc, d_ref),
                dest_type="ECUC-CHOICE-REFERENCE-DEF",
                def_path=f"{base}/ComConfig/ComGwMapping/ComGwDestination/ComGwSignal/ComGwSignalRef",
            )

    svc._refresh_project_references()
    return mapping_c


def remove_com_gw_destination(
    svc: "CommunicationWorkbenchService",
    mapping_name: str,
    dest_container_name: str,
) -> bool:
    """Remove a destination branch from a 1-to-N ``ComGwMapping``."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return False
    mapping_c = next(
        (c for c in _iter_containers_by_def(com_cfg, "ComGwMapping") if c.short_name == mapping_name),
        None,
    )
    if mapping_c is None:
        return False
    dest_subs = [s for s in getattr(mapping_c, "sub_containers", []) or [] if _is_gw_dest(s)]
    target = next((d for d in dest_subs if d.short_name == dest_container_name), None)
    if target is None:
        return False
    if len(dest_subs) <= 1:
        raise ValueError(f"映射 '{mapping_name}' 仅剩最后一个目的分支，请使用「删除选中映射」删除整条映射")
    svc._check_editable("Com", target, None)
    mapping_c.remove_sub_container(target)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(target)
    svc._mark_modified("Com")
    svc._refresh_project_references()
    return True


def delete_com_gw_mapping(svc: "CommunicationWorkbenchService", mapping_name: str) -> bool:
    """Delete a ``Com/ComConfig/ComGwMapping`` container."""
    from .service import _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return False
    mapping_c = next(
        (c for c in _iter_containers_by_def(com_cfg, "ComGwMapping") if c.short_name == mapping_name),
        None,
    )
    if mapping_c is None or getattr(mapping_c, "parent", None) is None:
        return False
    svc._check_editable("Com", mapping_c, None)
    mapping_c.parent.remove_sub_container(mapping_c)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(mapping_c)
    svc._mark_modified("Com")
    svc._refresh_project_references()
    return True


def collect_com_gw_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate ``ComGwMapping`` signal-level gateways when mappings are configured."""
    from .service import _container_path, _iter_containers_by_def

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return []
    mappings = list(_iter_containers_by_def(com_cfg, "ComGwMapping"))
    if not mappings:
        return []

    diags: List[CommDiagnostic] = []
    enabled, raw_status = get_com_signal_gateway_status(svc)
    if not enabled:
        gen = next(iter(_iter_containers_by_def(com_cfg, "ComGeneral")), None)
        gen_path = _container_path("Com", gen) if gen is not None else "/Com"
        diags.append(
            CommDiagnostic(
                severity="warning",
                code="COM_GW_DISABLED",
                message=f"已配置 {len(mappings)} 条 ComGwMapping 信号路由，但 ComGeneral/ComSignalGateway={raw_status}",
                module_name="Com",
                container_path=gen_path,
                parameter_name="ComSignalGateway",
                workbench_tab=3,
                suggested_fix="在 ComGeneral 启用 ComSignalGateway（如 MINIMALSIGNALPROCESSING）或一键修复",
                auto_fixable=True,
            )
        )

    rows = list_com_gw_rows(svc)
    reported_broken_src: Set[str] = set()
    reported_conflicts: Set[str] = set()

    for r in rows:
        if r.has_broken_src and r.mapping_name not in reported_broken_src:
            reported_broken_src.add(r.mapping_name)
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="COM_GW_BROKEN_REF",
                    message=f"ComGwMapping '{r.mapping_name}' 的源信号/描述引用缺失或不存在（{r.source_signal_name or '未设置'}）",
                    module_name="Com",
                    container_path=r.container_path,
                    parameter_name="ComGwSignalRef",
                    workbench_tab=3,
                    suggested_fix="在页签 4「Com 信号网关」检查源信号引用",
                )
            )
        if r.has_broken_dest:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="COM_GW_BROKEN_REF",
                    message=(
                        f"ComGwMapping '{r.mapping_name}' 的目的分支 '{r.dest_container_name or '-'}' "
                        f"信号/描述引用缺失或不存在（{r.dest_signal_name or '未设置'}）"
                    ),
                    module_name="Com",
                    container_path=r.dest_container_path or r.container_path,
                    parameter_name="ComGwSignalRef",
                    workbench_tab=3,
                    suggested_fix="在页签 4「Com 信号网关」检查目的信号引用",
                )
            )
        if r.has_direction_error:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="COM_GW_DIRECTION_INVALID",
                    message=(
                        f"ComGwMapping '{r.mapping_name}' 方向非法：源须为 RX ({r.source_direction or '?'}), "
                        f"目的须为 TX ({r.dest_direction or '?'})"
                    ),
                    module_name="Com",
                    container_path=r.dest_container_path or r.container_path,
                    workbench_tab=3,
                    suggested_fix="确保源信号所属 IPdu 为 RECEIVE，目的信号所属 IPdu 为 SEND",
                )
            )
        if r.has_size_mismatch:
            diags.append(
                CommDiagnostic(
                    severity="warning",
                    code="COM_GW_SIZE_MISMATCH",
                    message=(
                        f"ComGwMapping '{r.mapping_name}' 信号位宽不一致："
                        f"{r.source_signal_name}({r.source_bit_size} bit) → "
                        f"{r.dest_signal_name}({r.dest_bit_size} bit)"
                    ),
                    module_name="Com",
                    container_path=r.dest_container_path or r.container_path,
                    workbench_tab=3,
                    suggested_fix="检查源与目的信号位宽以防止数据截断或高位补零",
                )
            )
        if r.has_dest_conflict and r.dest_signal_name and r.dest_signal_name not in reported_conflicts:
            reported_conflicts.add(r.dest_signal_name)
            diags.append(
                CommDiagnostic(
                    severity="warning",
                    code="COM_GW_DEST_CONFLICT",
                    message=f"目的 TX 信号 '{r.dest_signal_name}' 被多条 ComGwMapping 同时写入",
                    module_name="Com",
                    container_path=r.dest_container_path or r.container_path,
                    parameter_name="ComGwSignalRef",
                    workbench_tab=3,
                    suggested_fix="避免多个网关源同时写同一个 TX ComSignal",
                )
            )
    return diags
