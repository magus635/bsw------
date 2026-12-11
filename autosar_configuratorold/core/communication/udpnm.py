"""UdpNm (UDP/Ethernet Network Management) CRUD, validation, and diagnostics.

Mirrors the CanNm pattern from :mod:`cannm_gw` — all mutations flow through
:class:`CommunicationWorkbenchService` helpers so PreLockedError checks,
snapshot rollback, and undo work uniformly across bus-specific NM modules.
"""

from typing import TYPE_CHECKING, Dict, List, Optional, Set, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .models import CommDiagnostic, UdpNmChannelRow, UdpNmGlobalConfigInfo

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService

UDPNM_PDU_POSITIONS: Tuple[str, ...] = (
    "UDPNM_PDU_BYTE_0",
    "UDPNM_PDU_BYTE_1",
    "UDPNM_PDU_OFF",
)

ETHSM_STACK_TYPES: Tuple[str, ...] = ("TcpIp", "Avb")

_PERIOD_REL_TOL = 1e-4


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _param_raw(container: Optional[EcucContainerValue], name: str):
    if container is None:
        return None
    if not hasattr(container, "parameter_values"):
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


def _ms_to_sec(ms, field_label: str) -> float:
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
# UdpNm Global Config
# ======================================================================


def _find_udpnm_global(svc: "CommunicationWorkbenchService") -> Optional[EcucContainerValue]:
    from .service import _iter_containers_by_def

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        return None
    return next(iter(_iter_containers_by_def(udpnm_cfg, "UdpNmGlobalConfig")), None)


def _ensure_udpnm_global(svc: "CommunicationWorkbenchService") -> EcucContainerValue:
    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        raise ValueError("当前工程未加载 UdpNm 模块")
    existing = _find_udpnm_global(svc)
    if existing is not None:
        return existing
    svc._check_editable("UdpNm", udpnm_cfg, None)
    base = svc._module_base_def("UdpNm")
    global_c = EcucContainerValue(
        short_name="UdpNmGlobalConfig",
        definition_ref=f"{base}/UdpNmGlobalConfig",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    udpnm_cfg.add_container(global_c)
    svc._mark_modified("UdpNm")
    return global_c


def _comm_channel_variant_map(svc: "CommunicationWorkbenchService") -> Dict[str, str]:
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


def get_udpnm_global_config(svc: "CommunicationWorkbenchService") -> Optional[UdpNmGlobalConfigInfo]:
    """Return global parameters from ``UdpNm/UdpNmGlobalConfig`` or ``None`` if UdpNm is absent."""
    from .service import _container_path, _param_float

    if svc._cfg("UdpNm") is None:
        return None
    global_c = _find_udpnm_global(svc)
    if global_c is None:
        return UdpNmGlobalConfigInfo(container_path="/UdpNm")
    pn_eira_ref = _param_raw(global_c, "UdpNmPnEiraRxNSduRef")
    return UdpNmGlobalConfigInfo(
        passive_mode_enabled=_param_bool(global_c, "UdpNmPassiveModeEnabled", False),
        pn_reset_time_ms=_sec_to_ms(_param_float(global_c, "UdpNmPnResetTime")),
        pn_eira_rx_pdu_name=_ar_leaf(str(pn_eira_ref or "")),
        container_path=_container_path("UdpNm", global_c),
    )


def update_udpnm_global_config(
    svc: "CommunicationWorkbenchService",
    *,
    passive_mode_enabled: Optional[bool] = None,
    pn_eira_calc_enabled: Optional[bool] = None,
    pn_reset_time_ms: Optional[float] = None,
    pn_eira_rx_pdu_ref: Optional[str] = None,
) -> EcucContainerValue:
    """Update parameters on ``UdpNm/UdpNmGlobalConfig``."""
    global_c = _ensure_udpnm_global(svc)

    if passive_mode_enabled is not None:
        svc._set_param("UdpNm", global_c, "UdpNmPassiveModeEnabled", bool(passive_mode_enabled), "ECUC-BOOLEAN-PARAM-DEF")
    if pn_eira_calc_enabled is not None:
        svc._set_param("UdpNm", global_c, "UdpNmPnEiraCalcEnabled", bool(pn_eira_calc_enabled), "ECUC-BOOLEAN-PARAM-DEF")
    if pn_reset_time_ms is not None:
        sec = _ms_to_sec(pn_reset_time_ms, "UdpNmPnResetTime")
        svc._set_param("UdpNm", global_c, "UdpNmPnResetTime", sec, "ECUC-FLOAT-PARAM-DEF")
    if pn_eira_rx_pdu_ref is not None:
        if pn_eira_rx_pdu_ref.strip():
            svc._set_ref(
                "UdpNm", global_c, "UdpNmPnEiraRxNSduRef", pn_eira_rx_pdu_ref.strip(),
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        elif "UdpNmPnEiraRxNSduRef" in global_c.reference_values:
            svc._check_editable("UdpNm", global_c, "UdpNmPnEiraRxNSduRef")
            del global_c.reference_values["UdpNmPnEiraRxNSduRef"]
            svc._mark_modified("UdpNm")

    return global_c


# ======================================================================
# UdpNm Channel CRUD
# ======================================================================


def _next_udpnm_pdu_id(svc: "CommunicationWorkbenchService", container_def_leaf: str, param_name: str) -> int:
    from .service import _iter_containers_by_def, _param_int

    udpnm_cfg = svc._cfg("UdpNm")
    used = [
        val
        for val in (_param_int(c, param_name) for c in _iter_containers_by_def(udpnm_cfg, container_def_leaf))
        if val is not None
    ]
    return (max(used) + 1) if used else 0


def _collect_udpnm_diag_paths(svc: "CommunicationWorkbenchService") -> Set[str]:
    return {d.container_path for d in collect_udpnm_diagnostics(svc) if d.container_path}


def list_udpnm_channel_rows(svc: "CommunicationWorkbenchService") -> List[UdpNmChannelRow]:
    """List all ``UdpNmChannelConfig`` entries with ms timings, refs, and PDUs."""
    from .service import (
        _container_path,
        _iter_containers_by_def,
        _param_int,
        _param_str,
        _ref_raw,
    )

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        return []

    variants = _comm_channel_variant_map(svc)
    issue_paths = _collect_udpnm_diag_paths(svc)

    rx_id_counts: Dict[int, int] = {}
    tx_id_counts: Dict[int, int] = {}
    for c in _iter_containers_by_def(udpnm_cfg, "UdpNmRxPdu"):
        val = _param_int(c, "UdpNmRxPduId")
        if val is not None:
            rx_id_counts[val] = rx_id_counts.get(val, 0) + 1
    for c in _iter_containers_by_def(udpnm_cfg, "UdpNmTxPdu"):
        val = _param_int(c, "UdpNmTxConfirmationPduId")
        if val is not None:
            tx_id_counts[val] = tx_id_counts.get(val, 0) + 1

    rows: List[UdpNmChannelRow] = []
    for ch in _iter_containers_by_def(udpnm_cfg, "UdpNmChannelConfig"):
        ch_path = _container_path("UdpNm", ch)
        comm_ref = _ref_raw(ch, "UdpNmComMNetworkHandleRef")
        comm_name = _ar_leaf(comm_ref)

        rx_names: List[str] = []
        tx_name = ""
        dup_id = False

        for sub in getattr(ch, "sub_containers", []) or []:
            leaf = _ar_leaf(getattr(sub, "definition_ref", None))
            if leaf == "UdpNmRxPdu":
                rname = _ar_leaf(_ref_raw(sub, "UdpNmRxPduRef")) or sub.short_name
                rx_names.append(rname)
                rid = _param_int(sub, "UdpNmRxPduId")
                if rid is not None and rx_id_counts.get(rid, 0) > 1:
                    dup_id = True
            elif leaf == "UdpNmTxPdu":
                tx_name = _ar_leaf(_ref_raw(sub, "UdpNmTxPduRef")) or sub.short_name
                tid = _param_int(sub, "UdpNmTxConfirmationPduId")
                if tid is not None and tx_id_counts.get(tid, 0) > 1:
                    dup_id = True

        has_issue = (ch_path in issue_paths) or dup_id or any(
            d_path.startswith(f"{ch_path}/") for d_path in issue_paths
        )

        rows.append(
            UdpNmChannelRow(
                channel_name=ch.short_name,
                channel_id=_param_int(ch, "UdpNmChannelId"),
                rx_pdu_names=rx_names,
                tx_pdu_name=tx_name,
                pn_enabled=_param_bool(ch, "UdpNmPnEnabled", False),
                nid_position=_param_str(ch, "UdpNmPduNidPosition", "UDPNM_PDU_OFF"),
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


def add_udpnm_channel(
    svc: "CommunicationWorkbenchService",
    *,
    channel_name: str,
    comm_channel_ref: str = "",
    channel_id: Optional[int] = None,
    rx_pdu_ref: str = "",
    tx_pdu_ref: str = "",
    pn_enabled: bool = False,
) -> EcucContainerValue:
    """Create a ``UdpNmChannelConfig`` under ``UdpNmGlobalConfig``."""
    from .service import _iter_containers_by_def

    channel_name = (channel_name or "").strip()
    if not channel_name:
        raise ValueError("UdpNm 通道名不能为空")

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        raise ValueError("当前工程未加载 UdpNm 模块")
    if any(c.short_name == channel_name for c in _iter_containers_by_def(udpnm_cfg, "UdpNmChannelConfig")):
        raise ValueError(f"UdpNmChannelConfig '{channel_name}' 已存在")

    global_c = _ensure_udpnm_global(svc)
    svc._check_editable("UdpNm", global_c, None)

    base = svc._module_base_def("UdpNm")
    ch_def = f"{base}/UdpNmGlobalConfig/UdpNmChannelConfig"
    ch_c = EcucContainerValue(
        short_name=channel_name,
        definition_ref=ch_def,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    global_c.add_sub_container(ch_c)

    try:
        if channel_id is not None:
            if isinstance(channel_id, bool) or not (0 <= int(channel_id) <= 255):
                raise ValueError(f"UdpNmChannelId 超出范围 (0..255): {channel_id!r}")
            svc._set_param("UdpNm", ch_c, "UdpNmChannelId", int(channel_id), "ECUC-INTEGER-PARAM-DEF")
        if pn_enabled:
            svc._set_param("UdpNm", ch_c, "UdpNmPnEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")

        eff_comm = _resolve_comm_channel_ref(svc, comm_channel_ref)
        if eff_comm:
            svc._set_ref(
                "UdpNm", ch_c, "UdpNmComMNetworkHandleRef", eff_comm,
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )

        if rx_pdu_ref:
            rx_c = EcucContainerValue(
                short_name="UdpNmRxPdu",
                definition_ref=f"{ch_def}/UdpNmRxPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            ch_c.add_sub_container(rx_c)
            svc._set_param(
                "UdpNm", rx_c, "UdpNmRxPduId",
                _next_udpnm_pdu_id(svc, "UdpNmRxPdu", "UdpNmRxPduId"),
                "ECUC-INTEGER-PARAM-DEF",
            )
            svc._set_ref("UdpNm", rx_c, "UdpNmRxPduRef", _resolve_pdu_ref(svc, rx_pdu_ref))

        if tx_pdu_ref:
            tx_c = EcucContainerValue(
                short_name="UdpNmTxPdu",
                definition_ref=f"{ch_def}/UdpNmTxPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            ch_c.add_sub_container(tx_c)
            svc._set_param(
                "UdpNm", tx_c, "UdpNmTxConfirmationPduId",
                _next_udpnm_pdu_id(svc, "UdpNmTxPdu", "UdpNmTxConfirmationPduId"),
                "ECUC-INTEGER-PARAM-DEF",
            )
            svc._set_ref("UdpNm", tx_c, "UdpNmTxPduRef", _resolve_pdu_ref(svc, tx_pdu_ref))
    except PreLockedError:
        global_c.remove_sub_container(ch_c)
        raise

    svc._refresh_project_references()
    return ch_c


def update_udpnm_channel(
    svc: "CommunicationWorkbenchService",
    channel_name: str,
    *,
    comm_channel_ref: Optional[str] = None,
    channel_id: Optional[int] = None,
    pn_enabled: Optional[bool] = None,
    rx_pdu_ref: Optional[str] = None,
    tx_pdu_ref: Optional[str] = None,
) -> EcucContainerValue:
    """Update parameters/references on an existing ``UdpNmChannelConfig``."""
    from .service import _iter_containers_by_def

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        raise ValueError("当前工程未加载 UdpNm 模块")
    ch_c = next(
        (c for c in _iter_containers_by_def(udpnm_cfg, "UdpNmChannelConfig") if c.short_name == channel_name),
        None,
    )
    if ch_c is None:
        raise ValueError(f"未找到 UdpNmChannelConfig '{channel_name}'")

    if channel_id is not None:
        if isinstance(channel_id, bool) or not (0 <= int(channel_id) <= 255):
            raise ValueError(f"UdpNmChannelId 超出范围 (0..255): {channel_id!r}")
        svc._set_param("UdpNm", ch_c, "UdpNmChannelId", int(channel_id), "ECUC-INTEGER-PARAM-DEF")
    if pn_enabled is not None:
        svc._set_param("UdpNm", ch_c, "UdpNmPnEnabled", bool(pn_enabled), "ECUC-BOOLEAN-PARAM-DEF")

    if comm_channel_ref is not None:
        eff_comm = _resolve_comm_channel_ref(svc, comm_channel_ref)
        if eff_comm:
            svc._set_ref(
                "UdpNm", ch_c, "UdpNmComMNetworkHandleRef", eff_comm,
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        else:
            svc._check_editable("UdpNm", ch_c, "UdpNmComMNetworkHandleRef")
            ch_c.reference_values.pop("UdpNmComMNetworkHandleRef", None)
            svc._mark_modified("UdpNm")

    ch_def = ch_c.definition_ref or f"{svc._module_base_def('UdpNm')}/UdpNmGlobalConfig/UdpNmChannelConfig"

    if rx_pdu_ref is not None:
        eff_rx = _resolve_pdu_ref(svc, rx_pdu_ref)
        rx_sub = next(
            (s for s in getattr(ch_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "UdpNmRxPdu"),
            None,
        )
        if eff_rx:
            if rx_sub is None:
                svc._check_editable("UdpNm", ch_c, None)
                rx_sub = EcucContainerValue(
                    short_name="UdpNmRxPdu",
                    definition_ref=f"{ch_def}/UdpNmRxPdu",
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                ch_c.add_sub_container(rx_sub)
                svc._set_param(
                    "UdpNm", rx_sub, "UdpNmRxPduId",
                    _next_udpnm_pdu_id(svc, "UdpNmRxPdu", "UdpNmRxPduId"),
                    "ECUC-INTEGER-PARAM-DEF",
                )
            svc._set_ref("UdpNm", rx_sub, "UdpNmRxPduRef", eff_rx)
        elif rx_sub is not None:
            svc._check_editable("UdpNm", ch_c, None)
            ch_c.remove_sub_container(rx_sub)
            svc._mark_modified("UdpNm")

    if tx_pdu_ref is not None:
        eff_tx = _resolve_pdu_ref(svc, tx_pdu_ref)
        tx_sub = next(
            (s for s in getattr(ch_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "UdpNmTxPdu"),
            None,
        )
        if eff_tx:
            if tx_sub is None:
                svc._check_editable("UdpNm", ch_c, None)
                tx_sub = EcucContainerValue(
                    short_name="UdpNmTxPdu",
                    definition_ref=f"{ch_def}/UdpNmTxPdu",
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                ch_c.add_sub_container(tx_sub)
                svc._set_param(
                    "UdpNm", tx_sub, "UdpNmTxConfirmationPduId",
                    _next_udpnm_pdu_id(svc, "UdpNmTxPdu", "UdpNmTxConfirmationPduId"),
                    "ECUC-INTEGER-PARAM-DEF",
                )
            svc._set_ref("UdpNm", tx_sub, "UdpNmTxPduRef", eff_tx)
        elif tx_sub is not None:
            svc._check_editable("UdpNm", ch_c, None)
            ch_c.remove_sub_container(tx_sub)
            if hasattr(svc.project, "unregister_container_references"):
                svc.project.unregister_container_references(tx_sub)
            svc._mark_modified("UdpNm")

    svc._refresh_project_references()
    return ch_c


def delete_udpnm_channel(svc: "CommunicationWorkbenchService", channel_name: str) -> bool:
    """Remove a ``UdpNmChannelConfig`` from ``UdpNmGlobalConfig``."""
    from .service import _iter_containers_by_def

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        return False
    ch_c = next(
        (c for c in _iter_containers_by_def(udpnm_cfg, "UdpNmChannelConfig") if c.short_name == channel_name),
        None,
    )
    if ch_c is None or getattr(ch_c, "parent", None) is None:
        return False
    svc._check_editable("UdpNm", ch_c, None)
    ch_c.parent.remove_sub_container(ch_c)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(ch_c)
    svc._mark_modified("UdpNm")
    svc._refresh_project_references()
    return True


# ======================================================================
# UdpNm Diagnostics
# ======================================================================


def collect_udpnm_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate UdpNm per-channel refs, NID/CBV positions, and ComMNmVariant alignment."""
    from .service import (
        _container_path,
        _iter_containers_by_def,
        _param_int,
        _param_str,
    )

    udpnm_cfg = svc._cfg("UdpNm")
    if udpnm_cfg is None:
        return []

    diags: List[CommDiagnostic] = []
    ecuc_pdus = {c.short_name for c in _iter_containers_by_def(svc._cfg("EcuC"), "Pdu")} if svc._cfg("EcuC") else set()
    comm_variants = _comm_channel_variant_map(svc)
    global_c = _find_udpnm_global(svc)
    passive_mode = _param_bool(global_c, "UdpNmPassiveModeEnabled", False)

    for ch in _iter_containers_by_def(udpnm_cfg, "UdpNmChannelConfig"):
        ch_path = _container_path("UdpNm", ch)
        nid_pos = _param_str(ch, "UdpNmPduNidPosition", "UDPNM_PDU_OFF").upper()
        cbv_pos = _param_str(ch, "UdpNmPduCbvPosition", "UDPNM_PDU_OFF").upper()

        # 1. NID vs CBV conflict
        nid_cbv_bad = False
        if nid_pos != "UDPNM_PDU_OFF" and cbv_pos != "UDPNM_PDU_OFF" and nid_pos == cbv_pos:
            nid_cbv_bad = True
        elif nid_pos == "UDPNM_PDU_OFF" and cbv_pos == "UDPNM_PDU_BYTE_1":
            nid_cbv_bad = True
        elif cbv_pos == "UDPNM_PDU_OFF" and nid_pos == "UDPNM_PDU_BYTE_1":
            nid_cbv_bad = True
        if nid_cbv_bad:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="UDPNM_NID_CBV_CONFLICT",
                    message=(
                        f"UdpNm 通道 '{ch.short_name}' 的 NID({nid_pos}) 与 CBV({cbv_pos}) 字节位置冲突"
                    ),
                    module_name="UdpNm",
                    container_path=ch_path,
                    parameter_name="UdpNmPduCbvPosition",
                    workbench_tab=7,
                    suggested_fix="将 NID 与 CBV 分别设为 Byte0 / Byte1，或一键修复",
                    auto_fixable=True,
                )
            )

        # 2. Timing sign checks
        t_timeout = _param_int(ch, "UdpNmTimeoutTime")
        t_cycle = _param_int(ch, "UdpNmMsgCycleTime")
        timing_reasons = []
        if t_timeout is not None and t_timeout < 0:
            timing_reasons.append("UdpNmTimeoutTime<0")
        if t_cycle is not None and t_cycle < 0:
            timing_reasons.append("UdpNmMsgCycleTime<0")

        if timing_reasons:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="UDPNM_TIMING_INVALID",
                    message=f"UdpNm 通道 '{ch.short_name}' 时序参数非法：{', '.join(timing_reasons)}",
                    module_name="UdpNm",
                    container_path=ch_path,
                    parameter_name="UdpNmTimeoutTime",
                    workbench_tab=7,
                    suggested_fix="检查 UdpNmTimeoutTime / UdpNmMsgCycleTime 是否为负数",
                    auto_fixable=True,
                )
            )

        # 3. Reference integrity & ComMNmVariant alignment
        comm_rv = ch.reference_values.get("UdpNmComMNetworkHandleRef")
        if comm_rv is None or not (comm_rv.value_ref or "").strip() or not svc._resolve_target_exists(comm_rv, "ComM"):
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="UDPNM_BROKEN_REF",
                    message=f"UdpNm 通道 '{ch.short_name}' 缺少或失效 ComM 通道引用 UdpNmComMNetworkHandleRef",
                    module_name="UdpNm",
                    container_path=ch_path,
                    parameter_name="UdpNmComMNetworkHandleRef",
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
                        code="UDPNM_COMM_VARIANT_MISMATCH",
                        message=(
                            f"UdpNm 通道 '{ch.short_name}' 引用的 ComMChannel '{comm_leaf}' "
                            f"ComMNmVariant={variant} 与 UdpNm 模式({expected_var}) 不一致"
                        ),
                        module_name="ComM",
                        container_path=ch_path,
                        parameter_name="ComMNmVariant",
                        workbench_tab=7,
                        suggested_fix=f"将 {comm_leaf}/ComMNetworkManagement/ComMNmVariant 设为 {expected_var}",
                        auto_fixable=True,
                    )
                )

        # 4. PDU reference integrity
        rx_subs = [
            s for s in getattr(ch, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "UdpNmRxPdu"
        ]
        if not rx_subs:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="UDPNM_BROKEN_REF",
                    message=f"UdpNm 通道 '{ch.short_name}' 未配置任何 UdpNmRxPdu",
                    module_name="UdpNm",
                    container_path=ch_path,
                    parameter_name="UdpNmRxPduRef",
                    workbench_tab=7,
                    suggested_fix="在页签 8 为该通道绑定 UdpNmRxPduRef",
                )
            )
        else:
            for rx_sub in rx_subs:
                rv = rx_sub.reference_values.get("UdpNmRxPduRef")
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
                            code="UDPNM_BROKEN_REF",
                            message=f"UdpNm 通道 '{ch.short_name}' 的 UdpNmRxPdu/UdpNmRxPduRef 引用无效或悬空",
                            module_name="UdpNm",
                            container_path=_container_path("UdpNm", rx_sub),
                            parameter_name="UdpNmRxPduRef",
                            workbench_tab=7,
                            suggested_fix="检查并选择有效的 EcuC Pdu 作为 UdpNmRxPduRef",
                        )
                    )

    return diags
