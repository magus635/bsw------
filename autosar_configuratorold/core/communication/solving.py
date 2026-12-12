"""Deep cross-module validation checks and previewable one-click Solving engine."""

from typing import TYPE_CHECKING, Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .can_mailbox import (
    _find_existing_hoh_for_handle,
    _hoh_hw_filters,
    _sanitize_id,
    apply_can_mailbox_sync,
    plan_can_mailbox_sync,
)
from .cannm_gw import (
    _ar_leaf,
    _find_cannm_global,
    _is_multiple,
    _param_bool,
    _sec_to_ms,
    resolve_com_signal_gateway_enable_value,
)
from .models import (
    CommDiagnostic,
    CommSolvingAction,
    CommSolvingPlan,
    CommSolvingResult,
)

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService


# ======================================================================
# 1. Com Period / Timeout Divisibility Check
# ======================================================================


def _resolve_com_time_bases(
    com_cfg: Any,
) -> Tuple[Dict[str, float], Optional[float], Dict[str, float], Optional[float]]:
    """Resolve TX and RX main-function time bases (sec) across MICROSAR & AUTOSAR schemas."""
    from .service import _iter_containers_by_def, _param_float

    tx_bases: Dict[str, float] = {}
    rx_bases: Dict[str, float] = {}
    for c in _iter_containers_by_def(com_cfg, "ComMainFunctionTx"):
        tb = _param_float(c, "ComMainTxTimeBase")
        if tb is None:
            tb = _param_float(c, "ComMainFunctionPeriod")
        if tb is not None and tb > 0:
            tx_bases[c.short_name] = tb
    for c in _iter_containers_by_def(com_cfg, "ComMainFunctionRx"):
        tb = _param_float(c, "ComMainRxTimeBase")
        if tb is None:
            tb = _param_float(c, "ComMainFunctionPeriod")
        if tb is not None and tb > 0:
            rx_bases[c.short_name] = tb

    fallback_tx: Optional[float] = next(iter(tx_bases.values()), None) if len(tx_bases) == 1 else None
    fallback_rx: Optional[float] = next(iter(rx_bases.values()), None) if len(rx_bases) == 1 else None

    if fallback_tx is None or fallback_rx is None:
        for tb_c in _iter_containers_by_def(com_cfg, "ComTimeBase"):
            if fallback_tx is None:
                tb = _param_float(tb_c, "ComTxTimeBase")
                if tb is not None and tb > 0:
                    fallback_tx = tb
            if fallback_rx is None:
                tb = _param_float(tb_c, "ComRxTimeBase")
                if tb is not None and tb > 0:
                    fallback_rx = tb

    return tx_bases, fallback_tx, rx_bases, fallback_rx


def _find_com_tx_period_param_host(ipdu: EcucContainerValue) -> Tuple[Optional[EcucContainerValue], Optional[float]]:
    """Locate the ``ComTxMode`` sub-container holding ``ComTxModeTimePeriod``."""
    from .service import _param_float

    for sub in getattr(ipdu, "sub_containers", []) or []:
        leaf = _ar_leaf(getattr(sub, "definition_ref", None))
        if leaf in ("ComTxIPdu", "ComTxModeTrue", "ComTxModeFalse", "ComTxMode"):
            val = _param_float(sub, "ComTxModeTimePeriod")
            if val is not None:
                return sub, val
            for g in getattr(sub, "sub_containers", []) or []:
                g_leaf = _ar_leaf(getattr(g, "definition_ref", None))
                if g_leaf in ("ComTxModeTrue", "ComTxModeFalse", "ComTxMode"):
                    val = _param_float(g, "ComTxModeTimePeriod")
                    if val is not None:
                        return g, val
                    for gg in getattr(g, "sub_containers", []) or []:
                        val = _param_float(gg, "ComTxModeTimePeriod")
                        if val is not None:
                            return gg, val
    return None, None


def collect_period_divisibility_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Check TX ``ComTxModeTimePeriod`` and RX signal ``ComTimeout`` against main-function time bases."""
    from .service import (
        _container_path,
        _iter_containers_by_def,
        _param_float,
        _param_str,
        _ref_leaf,
    )

    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return []

    tx_bases, fallback_tx, rx_bases, fallback_rx = _resolve_com_time_bases(com_cfg)
    if not tx_bases and fallback_tx is None and not rx_bases and fallback_rx is None:
        return []

    diags: List[CommDiagnostic] = []
    ipdu_rx_base: Dict[str, float] = {}

    for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
        direction = _param_str(ipdu, "ComIPduDirection", "").upper()
        mf_leaf = _ref_leaf(ipdu, "ComIPduMainFunctionRef")
        if direction == "SEND":
            tx_base = tx_bases.get(mf_leaf) if mf_leaf else None
            if tx_base is None:
                tx_base = fallback_tx
            if tx_base and tx_base > 0:
                tx_mode, _ = svc._extract_com_tx_timing(ipdu)
                if tx_mode.upper() in ("PERIODIC", "MIXED"):
                    host, period_sec = _find_com_tx_period_param_host(ipdu)
                    if host is not None and period_sec is not None and period_sec > 0:
                        if not _is_multiple(period_sec, tx_base):
                            diags.append(
                                CommDiagnostic(
                                    severity="warning",
                                    code="COM_PERIOD_NOT_MULTIPLE",
                                    message=(
                                        f"TX ComIPdu '{ipdu.short_name}' 周期 {_sec_to_ms(period_sec)} ms "
                                        f"不是 ComMainFunctionTx ({_sec_to_ms(tx_base)} ms) 的整数倍"
                                    ),
                                    module_name="Com",
                                    container_path=_container_path("Com", ipdu),
                                    parameter_name="ComTxModeTimePeriod",
                                    workbench_tab=1,
                                    suggested_fix=f"对齐到 {_sec_to_ms(tx_base)} ms 的整数倍或使用一键修复",
                                    auto_fixable=True,
                                )
                            )
        elif direction == "RECEIVE":
            rx_base = rx_bases.get(mf_leaf) if mf_leaf else None
            if rx_base is None:
                rx_base = fallback_rx
            if rx_base and rx_base > 0:
                ipdu_rx_base[ipdu.short_name] = rx_base

    _, _, sig_to_ipdu, ipdu_dir = svc._collect_ipdu_signals()
    for sig in _iter_containers_by_def(com_cfg, "ComSignal"):
        ipdu_name = sig_to_ipdu.get(sig.short_name, "")
        if ipdu_dir.get(ipdu_name, "") != "RX":
            continue
        rx_base = ipdu_rx_base.get(ipdu_name, fallback_rx)
        if not rx_base or rx_base <= 0:
            continue
        timeout_sec = _param_float(sig, "ComTimeout")
        if timeout_sec is not None and timeout_sec > 0 and not _is_multiple(timeout_sec, rx_base):
            diags.append(
                CommDiagnostic(
                    severity="warning",
                    code="COM_PERIOD_NOT_MULTIPLE",
                    message=(
                        f"RX 信号 '{sig.short_name}'（所属 {ipdu_name}）超时 {_sec_to_ms(timeout_sec)} ms "
                        f"不是 ComMainFunctionRx ({_sec_to_ms(rx_base)} ms) 的整数倍"
                    ),
                    module_name="Com",
                    container_path=_container_path("Com", sig),
                    parameter_name="ComTimeout",
                    workbench_tab=2,
                    suggested_fix=f"对齐到 {_sec_to_ms(rx_base)} ms 的整数倍或使用一键修复",
                    auto_fixable=True,
                )
            )
    return diags


# ======================================================================
# 2. CanHwFilter Acceptance Coverage Check
# ======================================================================


def compute_minimal_covering_filter(rx_entries: Sequence[Tuple[int, bool]]) -> Tuple[int, int, str]:
    """Compute minimal ``(filter_code, filter_mask, desired_can_id_type)`` accepting all ``rx_entries``.

    Follows AUTOSAR ``CanHwFilterMask`` convention where bit ``0`` = don't care and
    bit ``1`` = compare against ``CanHwFilterCode``:
    ``(rx_id & mask) == (code & mask)``.
    """
    if not rx_entries:
        return 0, 0x7FF, "STANDARD"
    any_ext = any(ext or cid > 0x7FF for cid, ext in rx_entries)
    any_std = any((not ext) and cid <= 0x7FF for cid, ext in rx_entries)
    width_mask = 0x1FFFFFFF if any_ext else 0x7FF

    id0 = int(rx_entries[0][0]) & width_mask
    diff = 0
    for cid, _ext in rx_entries[1:]:
        diff |= (int(cid) & width_mask) ^ id0

    mask = width_mask & (~diff)
    code = id0 & mask
    id_type = "MIXED" if (any_ext and any_std) else ("EXTENDED" if any_ext else "STANDARD")
    return code, mask, id_type


def _rx_pdus_for_hrh(
    canif_cfg: Any,
    hrh: EcucContainerValue,
    hoh: EcucContainerValue,
) -> List[EcucContainerValue]:
    """Return every ``CanIfRxPduCfg`` bound to ``hrh`` (or directly to ``hoh``)."""
    from .service import _iter_containers_by_def, _param_int, _ref_leaf

    sym_leaf = _ref_leaf(hrh, "CanIfHrhIdSymRef")
    hoh_derived = f"{_sanitize_id(hrh.short_name)}_Hoh"
    targets = {n for n in (hrh.short_name, hoh.short_name, sym_leaf, hoh_derived) if n}
    matched: List[EcucContainerValue] = []
    for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
        leaf = _ref_leaf(rx, "CanIfRxPduHrhIdRef")
        if leaf and leaf in targets:
            matched.append(rx)
    if not matched:
        hrh_cid = _param_int(hrh, "CanIfHrhCanId")
        if hrh_cid is not None:
            for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
                if _param_int(rx, "CanIfRxPduCanId") == hrh_cid:
                    matched.append(rx)
    return matched


def _id_type_compatible(hoh_id_type: str, is_ext: bool) -> bool:
    norm = (hoh_id_type or "STANDARD").strip().upper()
    if "MIXED" in norm:
        return True
    if is_ext:
        return "EXTENDED" in norm
    return "STANDARD" in norm


def collect_can_filter_coverage_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Verify every existing ``CanHwFilter`` covers all bound ``CanIfRxPduCfg`` CAN IDs & types."""
    from .service import _container_path, _iter_containers_by_def, _param_int, _param_str

    can_cfg = svc._cfg("Can")
    canif_cfg = svc._cfg("CanIf")
    if can_cfg is None or canif_cfg is None:
        return []

    diags: List[CommDiagnostic] = []
    seen_hohs: Set[str] = set()
    for hrh in _iter_containers_by_def(canif_cfg, "CanIfHrhCfg"):
        hoh = _find_existing_hoh_for_handle(can_cfg, hrh, "receive")
        if hoh is None or hoh.short_name in seen_hohs:
            continue
        filters = _hoh_hw_filters(hoh)
        if not filters:
            continue  # Missing filters are already flagged by CAN_FILTER_MISSING
        seen_hohs.add(hoh.short_name)

        bound_pdus = _rx_pdus_for_hrh(canif_cfg, hrh, hoh)
        if not bound_pdus:
            continue

        flt_pairs: List[Tuple[Optional[int], Optional[int]]] = [
            (_param_int(flt, "CanHwFilterCode"), _param_int(flt, "CanHwFilterMask"))
            for flt in filters
        ]
        hoh_id_type = _param_str(hoh, "CanIdType", "STANDARD").upper()

        uncovered: List[str] = []
        rx_entries: List[Tuple[int, bool]] = []
        for rx in bound_pdus:
            cid = _param_int(rx, "CanIfRxPduCanId")
            if cid is None:
                continue
            ctype = _param_str(rx, "CanIfRxPduCanIdType", "STANDARD_CAN").upper()
            is_ext = ("EXTENDED" in ctype) or (cid > 0x7FF)
            rx_entries.append((cid, is_ext))

            passes_filter = any(
                code is not None and mask is not None and (cid & mask) == (code & mask)
                for code, mask in flt_pairs
            )
            passes_type = _id_type_compatible(hoh_id_type, is_ext)
            if not passes_filter or not passes_type:
                id_hex = f"0x{cid:08X}" if is_ext else f"0x{cid:03X}"
                uncovered.append(f"{rx.short_name}({id_hex})")

        if uncovered and rx_entries:
            rec_code, rec_mask, rec_id_type = compute_minimal_covering_filter(rx_entries)
            cur_code, cur_mask = flt_pairs[0]
            cur_desc = (
                f"code=0x{cur_code:X}, mask=0x{cur_mask:X}"
                if cur_code is not None and cur_mask is not None
                else "未设置 Code/Mask"
            )
            diags.append(
                CommDiagnostic(
                    severity="warning",
                    code="CAN_FILTER_NOT_COVERED",
                    message=(
                        f"CanHardwareObject '{hoh.short_name}' 滤波器 ({cur_desc}, {hoh_id_type}) "
                        f"未覆盖绑定的 RX 报文：{', '.join(uncovered[:4])}"
                    ),
                    module_name="Can",
                    container_path=_container_path("Can", hoh),
                    parameter_name="CanHwFilterMask",
                    workbench_tab=6,
                    suggested_fix=(
                        f"一键更新滤波器为 code=0x{rec_code:X}, mask=0x{rec_mask:X} ({rec_id_type})"
                    ),
                    auto_fixable=True,
                )
            )
    return diags


# ======================================================================
# 3. Previewable One-Click Solving Engine
# ======================================================================


def _as_service(project_or_svc: Any) -> "CommunicationWorkbenchService":
    from .service import CommunicationWorkbenchService

    if isinstance(project_or_svc, CommunicationWorkbenchService):
        return project_or_svc
    return CommunicationWorkbenchService(project_or_svc)


def _snap_to_base(val: Optional[float], base: float, min_mult: int = 1) -> float:
    if val is None or val <= 0:
        return round(min_mult * base, 6)
    mult = max(min_mult, int(round(val / base)))
    return round(mult * base, 6)


def _compute_cannm_fixed_timers(
    ch: EcucContainerValue,
    base: float,
    passive_mode: bool,
) -> Dict[str, float]:
    from .service import _param_float, _param_int

    t_timeout = _param_float(ch, "CanNmTimeoutTime")
    t_cycle = _param_float(ch, "CanNmMsgCycleTime")
    t_msg_to = _param_float(ch, "CanNmMsgTimeoutTime")
    t_repeat = _param_float(ch, "CanNmRepeatMessageTime")
    t_wait = _param_float(ch, "CanNmWaitBusSleepTime")
    t_offset = _param_float(ch, "CanNmMsgCycleOffset")
    imm_cnt = _param_int(ch, "CanNmImmediateNmTransmissions") or 0
    t_imm = _param_float(ch, "CanNmImmediateNmCycleTime")

    updates: Dict[str, float] = {}
    if not passive_mode:
        new_msg_to = _snap_to_base(t_msg_to if (t_msg_to is not None and t_msg_to > 0) else 0.06, base, 1)
        new_cycle = _snap_to_base(t_cycle if (t_cycle is not None and t_cycle > 0) else 0.1, base, 2)
        if new_cycle <= new_msg_to + 1e-9:
            new_cycle = round(new_msg_to + base, 6)
        new_timeout = _snap_to_base(t_timeout if (t_timeout is not None and t_timeout > 0) else 1.0, base, 3)
        if new_timeout <= new_cycle + 1e-9:
            new_timeout = round(new_cycle + base, 6)
        updates["CanNmMsgTimeoutTime"] = new_msg_to
        updates["CanNmMsgCycleTime"] = new_cycle
        updates["CanNmTimeoutTime"] = new_timeout
        if t_offset is not None:
            updates["CanNmMsgCycleOffset"] = 0.0 if t_offset <= 0 else _snap_to_base(t_offset, base, 1)
        if imm_cnt > 0 and t_imm is not None:
            updates["CanNmImmediateNmCycleTime"] = _snap_to_base(t_imm, base, 1)
    else:
        updates["CanNmTimeoutTime"] = _snap_to_base(t_timeout if (t_timeout is not None and t_timeout > 0) else 1.0, base, 1)
        if t_msg_to is not None and t_msg_to < 0:
            updates["CanNmMsgTimeoutTime"] = 0.0
        if t_cycle is not None and t_cycle < 0:
            updates["CanNmMsgCycleTime"] = 0.0

    updates["CanNmWaitBusSleepTime"] = _snap_to_base(t_wait if (t_wait is not None and t_wait > 0) else 0.75, base, 1)
    if t_repeat is not None:
        if t_repeat < 0:
            updates["CanNmRepeatMessageTime"] = 0.0
        elif t_repeat > 0:
            updates["CanNmRepeatMessageTime"] = _snap_to_base(t_repeat, base, 1)
    return updates


def _find_container_by_path(svc: "CommunicationWorkbenchService", module_name: str, path: str) -> Optional[EcucContainerValue]:
    from .service import _container_path

    cfg = svc._cfg(module_name)
    if cfg is None:
        return None
    norm = (path or "").strip().rstrip("/")
    found: Optional[EcucContainerValue] = None

    def _walk(c: EcucContainerValue) -> None:
        nonlocal found
        if found is not None:
            return
        if _container_path(module_name, c).rstrip("/") == norm:
            found = c
            return
        for sub in getattr(c, "sub_containers", []) or []:
            _walk(sub)

    for top in getattr(cfg, "containers", []) or []:
        _walk(top)
    return found


def plan_comm_solving(project_or_svc: Any) -> CommSolvingPlan:
    """Analyze diagnostics and generate deterministic, previewable ``CommSolvingAction`` entries."""
    from .service import _iter_containers_by_def, _param_float, _param_str, _ref_leaf

    svc = _as_service(project_or_svc)
    diags = svc.collect_diagnostics()
    plan = CommSolvingPlan()
    if not diags:
        return plan

    actions: List[CommSolvingAction] = []
    unfixable = 0

    # Pre-index messages & Can time-bases only when relevant diagnostics exist
    codes = {d.code for d in diags}
    messages = svc.list_message_rows() if "PDU_LENGTH_MISMATCH" in codes else []
    com_cfg = svc._cfg("Com")
    tx_bases, fallback_tx, rx_bases, fallback_rx = (
        _resolve_com_time_bases(com_cfg) if (com_cfg is not None and "COM_PERIOD_NOT_MULTIPLE" in codes) else ({}, None, {}, None)
    )

    seen_length_keys: Set[Tuple[str, str]] = set()
    added_handle_action = False
    added_mailbox_action = False
    seen_filter_hohs: Set[str] = set()
    seen_period_targets: Set[str] = set()
    seen_group_containers: Set[str] = set()
    seen_cannm_nid_ch: Set[str] = set()
    seen_cannm_timer_targets: Set[str] = set()
    seen_comm_variants: Set[str] = set()
    added_gw_enable = False

    next_seq = 1

    def _next_id(prefix: str) -> str:
        nonlocal next_seq
        aid = f"{prefix}_{next_seq}"
        next_seq += 1
        return aid

    for d in diags:
        if d.code == "PDU_LENGTH_MISMATCH":
            msg = next(
                (m for m in messages if m.has_length_mismatch and (m.canif_pdu_path == d.container_path or m.com_ipdu_path == d.container_path)),
                None,
            )
            if msg is None or msg.canif_dlc is None:
                unfixable += 1
                continue
            key = (msg.canif_pdu_name, msg.com_ipdu_name)
            if key in seen_length_keys:
                continue
            seen_length_keys.add(key)
            target_len = int(msg.canif_dlc)
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("len"),
                    code=d.code,
                    severity=d.severity,
                    module_name="EcuC",
                    container_path=d.container_path,
                    workbench_tab=1,
                    title=f"对齐报文 '{msg.name}' 上下层 EcuC PDU 长度",
                    description=f"下层={msg.ecuc_lower_length}, 上层={msg.ecuc_upper_length} → 全部设为 CanIf DLC={target_len}",
                    payload={
                        "kind": "PDU_LENGTH_MISMATCH",
                        "canif_pdu_name": msg.canif_pdu_name,
                        "com_ipdu_name": msg.com_ipdu_name,
                        "target_dlc": target_len,
                    },
                )
            )

        elif d.code == "HANDLE_ID_DUPLICATE":
            if added_handle_action:
                continue
            added_handle_action = True
            dup_mods = sorted({x.module_name for x in diags if x.code == "HANDLE_ID_DUPLICATE" and x.module_name})
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("hid"),
                    code="HANDLE_ID_DUPLICATE",
                    severity="error",
                    module_name=",".join(dup_mods) or "CanIf",
                    container_path=d.container_path,
                    workbench_tab=1,
                    title="重排通信模块重复 HandleId",
                    description=f"按命名空间重排 {', '.join(dup_mods)} 为连续 0..N-1",
                    payload={"kind": "HANDLE_ID_DUPLICATE", "modules": dup_mods},
                )
            )

        elif d.code in ("CAN_HARDWARE_OBJECT_MISSING", "CAN_FILTER_MISSING", "CAN_POLLING_PERIOD_MISSING"):
            if added_mailbox_action:
                continue
            added_mailbox_action = True
            mbox_plan = plan_can_mailbox_sync(svc.project)
            creates = [i for i in mbox_plan.items if i.action == "create"]
            if not creates:
                unfixable += 1
                continue
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("mbox"),
                    code=d.code,
                    severity=d.severity,
                    module_name="Can",
                    container_path="/Can",
                    workbench_tab=6,
                    title="派生缺失 Can 硬件邮箱 / 滤波器 / 轮询周期",
                    description=f"从 CanIf 自动生成 {len(creates)} 项缺失硬件对象配置",
                    payload={"kind": "MAILBOX_SYNC"},
                )
            )

        elif d.code == "CAN_FILTER_NOT_COVERED":
            if d.container_path in seen_filter_hohs:
                continue
            hoh = _find_container_by_path(svc, "Can", d.container_path)
            if hoh is None:
                unfixable += 1
                continue
            canif_cfg = svc._cfg("CanIf")
            hrh = next(
                (h for h in _iter_containers_by_def(canif_cfg, "CanIfHrhCfg") if _find_existing_hoh_for_handle(svc._cfg("Can"), h, "receive") is hoh),
                None,
            )
            if hrh is None:
                unfixable += 1
                continue
            bound = _rx_pdus_for_hrh(canif_cfg, hrh, hoh)
            rx_entries: List[Tuple[int, bool]] = []
            for rx in bound:
                cid = _param_int_safe(rx, "CanIfRxPduCanId")
                if cid is None:
                    continue
                ctype = _param_str(rx, "CanIfRxPduCanIdType", "STANDARD_CAN").upper()
                rx_entries.append((cid, ("EXTENDED" in ctype) or cid > 0x7FF))
            if not rx_entries:
                unfixable += 1
                continue
            seen_filter_hohs.add(d.container_path)
            new_code, new_mask, rec_id_type = compute_minimal_covering_filter(rx_entries)
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("flt"),
                    code=d.code,
                    severity=d.severity,
                    module_name="Can",
                    container_path=d.container_path,
                    workbench_tab=6,
                    title=f"扩展 CanHwFilter 覆盖 '{hoh.short_name}' 所有 RX 报文",
                    description=f"更新滤波为 Code=0x{new_code:X}, Mask=0x{new_mask:X}, CanIdType={rec_id_type}",
                    payload={
                        "kind": "CAN_FILTER_NOT_COVERED",
                        "hoh_path": d.container_path,
                        "code": new_code,
                        "mask": new_mask,
                        "id_type": rec_id_type,
                    },
                )
            )

        elif d.code == "COM_PERIOD_NOT_MULTIPLE":
            if d.container_path in seen_period_targets:
                continue
            target_c = _find_container_by_path(svc, "Com", d.container_path)
            if target_c is None:
                unfixable += 1
                continue
            seen_period_targets.add(d.container_path)
            if d.parameter_name == "ComTxModeTimePeriod":
                mf_leaf = _ref_leaf(target_c, "ComIPduMainFunctionRef")
                base = tx_bases.get(mf_leaf) or fallback_tx
                host, cur_sec = _find_com_tx_period_param_host(target_c)
                if not base or host is None or cur_sec is None:
                    unfixable += 1
                    continue
                new_sec = _snap_to_base(cur_sec, base, 1)
                actions.append(
                    CommSolvingAction(
                        action_id=_next_id("com_per"),
                        code=d.code,
                        severity=d.severity,
                        module_name="Com",
                        container_path=d.container_path,
                        workbench_tab=1,
                        title=f"对齐 TX IPdu '{target_c.short_name}' 周期",
                        description=f"{_sec_to_ms(cur_sec)} ms → {_sec_to_ms(new_sec)} ms（基准 {_sec_to_ms(base)} ms）",
                        payload={
                            "kind": "COM_TX_PERIOD",
                            "ipdu_path": d.container_path,
                            "new_sec": new_sec,
                        },
                    )
                )
            else:
                _, _, sig_to_ipdu, _ = svc._collect_ipdu_signals()
                parent_ipdu_name = sig_to_ipdu.get(target_c.short_name, "")
                parent_ipdu = next((i for i in _iter_containers_by_def(com_cfg, "ComIPdu") if i.short_name == parent_ipdu_name), None)
                mf_leaf = _ref_leaf(parent_ipdu, "ComIPduMainFunctionRef") if parent_ipdu is not None else ""
                base = rx_bases.get(mf_leaf) or fallback_rx
                cur_sec = _param_float(target_c, "ComTimeout")
                if not base or cur_sec is None:
                    unfixable += 1
                    continue
                new_sec = _snap_to_base(cur_sec, base, 1)
                actions.append(
                    CommSolvingAction(
                        action_id=_next_id("com_tout"),
                        code=d.code,
                        severity=d.severity,
                        module_name="Com",
                        container_path=d.container_path,
                        workbench_tab=2,
                        title=f"对齐 RX 信号 '{target_c.short_name}' 超时",
                        description=f"{_sec_to_ms(cur_sec)} ms → {_sec_to_ms(new_sec)} ms（基准 {_sec_to_ms(base)} ms）",
                        payload={
                            "kind": "COM_RX_TIMEOUT",
                            "signal_path": d.container_path,
                            "new_sec": new_sec,
                        },
                    )
                )

        elif d.code in ("COM_SIGNAL_GROUP_BROKEN", "COM_IPDU_GROUP_BROKEN"):
            key = f"{d.container_path}:{d.parameter_name}"
            if key in seen_group_containers:
                continue
            seen_group_containers.add(key)
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("grp"),
                    code=d.code,
                    severity=d.severity,
                    module_name="Com",
                    container_path=d.container_path,
                    workbench_tab=5,
                    title=f"清理悬空引用 ({_ar_leaf(d.container_path)})",
                    description=f"移除 {d.parameter_name} 中指向已删除成员的悬空引用",
                    payload={
                        "kind": "PRUNE_GROUP_REFS",
                        "container_path": d.container_path,
                        "ref_name": d.parameter_name,
                    },
                )
            )

        elif d.code == "CANNM_NID_CBV_CONFLICT":
            if d.container_path in seen_cannm_nid_ch:
                continue
            ch = _find_container_by_path(svc, "CanNm", d.container_path)
            if ch is None:
                unfixable += 1
                continue
            seen_cannm_nid_ch.add(d.container_path)
            nid_pos = _param_str(ch, "CanNmPduNidPosition", "CANNM_PDU_OFF").upper()
            cbv_pos = _param_str(ch, "CanNmPduCbvPosition", "CANNM_PDU_OFF").upper()
            if nid_pos == "CANNM_PDU_OFF" and cbv_pos == "CANNM_PDU_BYTE_1":
                new_nid, new_cbv = "CANNM_PDU_OFF", "CANNM_PDU_BYTE_0"
            elif cbv_pos == "CANNM_PDU_OFF" and nid_pos == "CANNM_PDU_BYTE_1":
                new_nid, new_cbv = "CANNM_PDU_BYTE_0", "CANNM_PDU_OFF"
            else:
                new_nid, new_cbv = "CANNM_PDU_BYTE_0", "CANNM_PDU_BYTE_1"
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("nm_pos"),
                    code=d.code,
                    severity=d.severity,
                    module_name="CanNm",
                    container_path=d.container_path,
                    workbench_tab=7,
                    title=f"修正 CanNm '{ch.short_name}' NID/CBV 字节位置",
                    description=f"({nid_pos}, {cbv_pos}) → NID={new_nid}, CBV={new_cbv}",
                    payload={
                        "kind": "CANNM_NID_CBV",
                        "channel_path": d.container_path,
                        "nid_pos": new_nid,
                        "cbv_pos": new_cbv,
                    },
                )
            )

        elif d.code in ("CANNM_TIMING_INVALID", "CANNM_PERIOD_NOT_MULTIPLE"):
            if d.container_path in seen_cannm_timer_targets:
                continue
            seen_cannm_timer_targets.add(d.container_path)
            global_c = _find_cannm_global(svc)
            if global_c is not None and d.parameter_name == "CanNmMainFunctionPeriod":
                actions.append(
                    CommSolvingAction(
                        action_id=_next_id("nm_mf"),
                        code=d.code,
                        severity=d.severity,
                        module_name="CanNm",
                        container_path=d.container_path,
                        workbench_tab=7,
                        title="修正 CanNmMainFunctionPeriod",
                        description="设为默认 10 ms (0.01 s)",
                        payload={"kind": "CANNM_GLOBAL_PERIOD", "new_sec": 0.01},
                    )
                )
                continue
            ch = _find_container_by_path(svc, "CanNm", d.container_path)
            if ch is None:
                unfixable += 1
                continue
            passive_mode = _param_bool(global_c, "CanNmPassiveModeEnabled", False)
            raw_mf = _param_float(global_c, "CanNmMainFunctionPeriod") if global_c is not None else None
            base = raw_mf if (raw_mf is not None and raw_mf > 0) else 0.01
            fixed = _compute_cannm_fixed_timers(ch, base, passive_mode)
            summary_parts = [f"{k}={_sec_to_ms(v)}ms" for k, v in list(fixed.items())[:3]]
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("nm_tmr"),
                    code=d.code,
                    severity=d.severity,
                    module_name="CanNm",
                    container_path=d.container_path,
                    workbench_tab=7,
                    title=f"规范 CanNm '{ch.short_name}' 时序与主周期对齐",
                    description=f"按 {_sec_to_ms(base)} ms 步进调整：{', '.join(summary_parts)}",
                    payload={
                        "kind": "CANNM_TIMERS",
                        "channel_path": d.container_path,
                        "updates": fixed,
                    },
                )
            )

        elif d.code == "CANNM_COMM_VARIANT_MISMATCH":
            ch = _find_container_by_path(svc, "CanNm", d.container_path)
            if ch is None:
                unfixable += 1
                continue
            comm_leaf = _ref_leaf(ch, "CanNmComMNetworkHandleRef")
            if not comm_leaf or comm_leaf in seen_comm_variants:
                continue
            seen_comm_variants.add(comm_leaf)
            global_c = _find_cannm_global(svc)
            passive_mode = _param_bool(global_c, "CanNmPassiveModeEnabled", False)
            expected_var = "PASSIVE" if passive_mode else "FULL"
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("nm_var"),
                    code=d.code,
                    severity=d.severity,
                    module_name="ComM",
                    container_path=d.container_path,
                    workbench_tab=7,
                    title=f"同步 ComMChannel '{comm_leaf}' NmVariant",
                    description=f"将 ComMNmVariant 设为 {expected_var}",
                    payload={
                        "kind": "CANNM_COMM_VARIANT",
                        "comm_channel": comm_leaf,
                        "variant": expected_var,
                    },
                )
            )

        elif d.code == "COM_GW_DISABLED":
            if added_gw_enable:
                continue
            added_gw_enable = True
            val, dest_type = resolve_com_signal_gateway_enable_value(svc)
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("com_gw"),
                    code=d.code,
                    severity=d.severity,
                    module_name="Com",
                    container_path=d.container_path,
                    workbench_tab=3,
                    title="启用 ComGeneral/ComSignalGateway",
                    description=f"设置 ComSignalGateway = {val}",
                    payload={"kind": "COM_GW_ENABLE", "value": val, "dest_type": dest_type},
                )
            )

        elif d.code == "IPDUM_STATIC_FLAG_MISMATCH":
            if any(a.payload.get("kind") == "IPDUM_STATIC_FLAG" for a in actions):
                continue
            expected_static = any(r.static_part is not None for r in svc.list_ipdum_pathway_rows())
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("ipdum_st"),
                    code=d.code,
                    severity=d.severity,
                    module_name="IpduM",
                    container_path=d.container_path,
                    workbench_tab=8,
                    title=f"{'启用' if expected_static else '关闭'} IpduMGeneral/IpduMStaticPartExists",
                    description=f"设置 IpduMStaticPartExists = {'true' if expected_static else 'false'}",
                    payload={"kind": "IPDUM_STATIC_FLAG", "static_part_exists": expected_static},
                )
            )

        elif d.code == "SECOC_FRESHNESS_TRUNC_INVALID":
            proc = _find_container_by_path(svc, "SecOC", d.container_path)
            if proc is None:
                unfixable += 1
                continue
            if any(a.payload.get("kind") == "SECOC_FRESHNESS_TRUNC" and a.container_path == d.container_path for a in actions):
                continue
            fv_len = _param_int_safe(proc, "SecOCFreshnessValueLength")
            fv_tx = _param_int_safe(proc, "SecOCFreshnessValueTxLength")
            mac_len = _param_int_safe(proc, "SecOCAuthInfoTxLength")
            eff_fv_len = fv_len if (fv_len is not None and fv_len >= 0) else 64
            new_fv_tx = max(0, min(fv_tx if fv_tx is not None else 0, eff_fv_len))
            new_mac = mac_len if (mac_len is not None and mac_len > 0) else 24
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("secoc_fv"),
                    code=d.code,
                    severity=d.severity,
                    module_name="SecOC",
                    container_path=d.container_path,
                    workbench_tab=8,
                    title=f"修正 SecOC '{proc.short_name}' Freshness/MAC 截断长度",
                    description=f"FvTx={new_fv_tx}b (<= {eff_fv_len}b), MAC={new_mac}b",
                    payload={
                        "kind": "SECOC_FRESHNESS_TRUNC",
                        "proc_path": d.container_path,
                        "fv_tx": new_fv_tx,
                        "mac_len": new_mac,
                    },
                )
            )

        elif d.code == "SECOC_PDU_LENGTH_INSUFFICIENT":
            import math
            from .ipdum_secoc import (
                _ecuc_pdu_len,
                _ecuc_pdu_map,
                _extract_secoc_auth_layer,
                _extract_secoc_secured_layer,
            )

            proc = _find_container_by_path(svc, "SecOC", d.container_path)
            if proc is None:
                unfixable += 1
                continue
            if any(a.payload.get("kind") == "SECOC_PDU_LENGTH" and a.container_path == d.container_path for a in actions):
                continue
            is_tx = _ar_leaf(proc.definition_ref) == "SecOCTxPduProcessing"
            auth_ref, _, _ = _extract_secoc_auth_layer(proc, is_tx)
            sec_ref, _, hdr_len, _is_split, _, _ = _extract_secoc_secured_layer(proc, is_tx)
            ecuc_pdus = _ecuc_pdu_map(svc)
            auth_len = _ecuc_pdu_len(ecuc_pdus, _ar_leaf(auth_ref))
            sec_leaf = _ar_leaf(sec_ref)
            if auth_len is None or not sec_leaf:
                unfixable += 1
                continue
            fv_tx = max(0, _param_int_safe(proc, "SecOCFreshnessValueTxLength") or 0)
            mac_len = max(0, _param_int_safe(proc, "SecOCAuthInfoTxLength") or 0)
            req_bytes = math.ceil((auth_len * 8 + fv_tx + mac_len) / 8) + max(0, hdr_len)
            if req_bytes > 64:
                unfixable += 1
                continue
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("secoc_len"),
                    code=d.code,
                    severity=d.severity,
                    module_name="EcuC",
                    container_path=d.container_path,
                    workbench_tab=8,
                    title=f"扩展 SecOC '{proc.short_name}' 安全 PDU 长度",
                    description=f"'{sec_leaf}' PduLength/CanIf DLC → {req_bytes} B",
                    payload={
                        "kind": "SECOC_PDU_LENGTH",
                        "sec_pdu_leaf": sec_leaf,
                        "req_bytes": req_bytes,
                        "is_tx": is_tx,
                    },
                )
            )

        elif d.code == "CANNM_PNC_OFFSET_OVERLAP":
            if any(a.payload.get("kind") == "CANNM_PNC_OFFSET" for a in actions):
                continue
            cannm_cfg = svc._cfg("CanNm")
            occupied: Set[int] = set()
            max_pdu_bytes = 8
            for ch in _iter_containers_by_def(cannm_cfg, "CanNmChannelConfig") if cannm_cfg else []:
                for pname in ("CanNmPduNidPosition", "CanNmPduCbvPosition"):
                    pos = _param_str(ch, pname, "CANNM_PDU_OFF").upper()
                    if pos == "CANNM_PDU_BYTE_0":
                        occupied.add(0)
                    elif pos == "CANNM_PDU_BYTE_1":
                        occupied.add(1)
                ud = _param_int_safe(ch, "CanNmUserDataLength")
                if ud is not None and ud > 6:
                    max_pdu_bytes = max(max_pdu_bytes, min(64, 2 + ud))
            new_off = (max(occupied) + 1) if occupied else 2
            from .cannm_gw import get_cannm_pnc_info

            pinfo = get_cannm_pnc_info(svc)
            cur_len = pinfo.pn_info_length if (pinfo and pinfo.pn_info_length and pinfo.pn_info_length > 0) else 2
            new_len = max(1, min(cur_len, max_pdu_bytes - new_off))
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("nm_pnc_off"),
                    code=d.code,
                    severity=d.severity,
                    module_name="CanNm",
                    container_path=d.container_path,
                    workbench_tab=7,
                    title="修正 CanNmPnInfo 偏移与长度",
                    description=f"CanNmPnInfoOffset={new_off}, CanNmPnInfoLength={new_len}",
                    payload={"kind": "CANNM_PNC_OFFSET", "offset": new_off, "length": new_len},
                )
            )

        elif d.code == "CANNM_PNC_MASK_MISMATCH" and d.auto_fixable:
            if any(a.payload.get("kind") == "CANNM_PNC_MASK" for a in actions):
                continue
            actions.append(
                CommSolvingAction(
                    action_id=_next_id("nm_pnc_mask"),
                    code=d.code,
                    severity=d.severity,
                    module_name="CanNm",
                    container_path=d.container_path,
                    workbench_tab=7,
                    title="按 ComMPnc 同步 CanNmPnFilterMaskByte",
                    description="根据当前 ComMPnc ID 重算 PNC 过滤掩码字节并启用 ComMPncSupport",
                    payload={"kind": "CANNM_PNC_MASK"},
                )
            )

        else:
            unfixable += 1

    plan.actions = actions
    plan.unfixable_count = unfixable
    return plan


def _param_int_safe(container: EcucContainerValue, name: str) -> Optional[int]:
    from .service import _param_int

    return _param_int(container, name)


def apply_comm_solving(
    project_or_svc: Any,
    plan: Optional[CommSolvingPlan] = None,
    *,
    selected_action_ids: Optional[Iterable[str]] = None,
) -> CommSolvingResult:
    """Apply selected (or all) ``CommSolvingAction`` items atomically through workbench mutations."""
    from .service import _iter_containers_by_def, _ref_leaf

    svc = _as_service(project_or_svc)
    eff_plan = plan if plan is not None else plan_comm_solving(svc)
    sel_set = set(selected_action_ids) if selected_action_ids is not None else None

    result = CommSolvingResult()
    did_mutate = False

    for act in eff_plan.actions:
        if sel_set is not None and act.action_id not in sel_set:
            continue
        payload = act.payload
        kind = payload.get("kind", "")
        try:
            if kind == "PDU_LENGTH_MISMATCH":
                target_dlc = int(payload["target_dlc"])
                canif_pdu = payload.get("canif_pdu_name") or None
                com_ipdu = payload.get("com_ipdu_name") or None
                if canif_pdu or com_ipdu:
                    svc.update_message_properties(canif_pdu, com_ipdu, dlc=target_dlc)
                # Also synchronize any extra RX fan-out PduR destination EcuC PDUs matching this message
                ecuc_pdus = {c.short_name: c for c in _iter_containers_by_def(svc._cfg("EcuC"), "Pdu")}
                if canif_pdu:
                    msg_row = next((m for m in svc.list_message_rows() if m.canif_pdu_name == canif_pdu), None)
                    if msg_row and msg_row.ecuc_lower_pdu_name:
                        for rr in svc.list_pdur_routing_rows():
                            if rr.src_pdu_name == msg_row.ecuc_lower_pdu_name and rr.dest_pdu_name in ecuc_pdus:
                                pdu_c = ecuc_pdus[rr.dest_pdu_name]
                                if _param_int_safe(pdu_c, "PduLength") != target_dlc:
                                    svc._set_param("EcuC", pdu_c, "PduLength", target_dlc, "ECUC-INTEGER-PARAM-DEF")
                did_mutate = True

            elif kind == "HANDLE_ID_DUPLICATE":
                target_mods = tuple(payload.get("modules") or ("CanIf", "PduR", "Com", "CanNm", "IpduM", "SecOC"))
                svc.recompute_handle_ids(target_mods)
                did_mutate = True

            elif kind == "MAILBOX_SYNC":
                mbox_plan = plan_can_mailbox_sync(svc.project)
                mbox_res = apply_can_mailbox_sync(svc.project, mbox_plan)
                result.skipped_locked.extend(mbox_res.skipped_locked)
                if mbox_res.skipped_locked and not (
                    mbox_res.created_hardware_objects
                    or mbox_res.created_hw_filters
                    or mbox_res.created_main_function_periods
                    or mbox_res.set_polling_period_refs
                ):
                    continue
                did_mutate = True

            elif kind == "CAN_FILTER_NOT_COVERED":
                hoh = _find_container_by_path(svc, "Can", payload["hoh_path"])
                if hoh is None:
                    result.failed.append(f"{act.action_id}: 未找到 CanHardwareObject {payload['hoh_path']}")
                    continue
                filters = _hoh_hw_filters(hoh)
                if not filters:
                    result.failed.append(f"{act.action_id}: {hoh.short_name} 下未找到 CanHwFilter")
                    continue
                desired_type = payload["id_type"]
                cur_type = ""
                pv_type = hoh.parameter_values.get("CanIdType")
                if pv_type is not None and pv_type.value is not None:
                    cur_type = str(pv_type.value).strip().upper()
                if not _id_type_compatible(cur_type, desired_type == "EXTENDED") or (
                    desired_type == "MIXED" and "MIXED" not in cur_type
                ):
                    svc._set_param("Can", hoh, "CanIdType", desired_type, "ECUC-ENUMERATION-PARAM-DEF")
                flt = filters[0]
                svc._set_param("Can", flt, "CanHwFilterCode", int(payload["code"]), "ECUC-INTEGER-PARAM-DEF")
                svc._set_param("Can", flt, "CanHwFilterMask", int(payload["mask"]), "ECUC-INTEGER-PARAM-DEF")
                did_mutate = True

            elif kind == "COM_TX_PERIOD":
                ipdu = _find_container_by_path(svc, "Com", payload["ipdu_path"])
                if ipdu is None:
                    result.failed.append(f"{act.action_id}: 未找到 ComIPdu {payload['ipdu_path']}")
                    continue
                host, _ = _find_com_tx_period_param_host(ipdu)
                if host is None:
                    result.failed.append(f"{act.action_id}: 未找到 ComTxModeTimePeriod 容器")
                    continue
                svc._set_param("Com", host, "ComTxModeTimePeriod", float(payload["new_sec"]), "ECUC-FLOAT-PARAM-DEF")
                did_mutate = True

            elif kind == "COM_RX_TIMEOUT":
                sig = _find_container_by_path(svc, "Com", payload["signal_path"])
                if sig is None:
                    result.failed.append(f"{act.action_id}: 未找到 ComSignal {payload['signal_path']}")
                    continue
                svc._set_param("Com", sig, "ComTimeout", float(payload["new_sec"]), "ECUC-FLOAT-PARAM-DEF")
                did_mutate = True

            elif kind == "PRUNE_GROUP_REFS":
                c = _find_container_by_path(svc, "Com", payload["container_path"])
                ref_name = payload.get("ref_name") or ""
                if c is None or not ref_name:
                    continue
                com_cfg = svc._cfg("Com")
                if ref_name == "ComSignalRefs":
                    valid_set = {x.short_name for x in _iter_containers_by_def(com_cfg, "ComSignal")}
                elif ref_name == "ComIPduRef":
                    valid_set = {x.short_name for x in _iter_containers_by_def(com_cfg, "ComIPdu")}
                elif ref_name == "ComIPduGroupRef":
                    valid_set = {x.short_name for x in _iter_containers_by_def(com_cfg, "ComIPduGroup")}
                else:
                    valid_set = set()
                svc._check_editable("Com", c, ref_name)
                if ref_name in c.reference_values:
                    rv = c.reference_values[ref_name]
                    if _ar_leaf(rv.value_ref) not in valid_set:
                        del c.reference_values[ref_name]
                        svc._mark_modified("Com")
                if ref_name in c.multi_reference_values:
                    kept = [r for r in c.multi_reference_values[ref_name] if _ar_leaf(r.value_ref) in valid_set]
                    for idx, r in enumerate(kept):
                        r.index = idx
                    c.multi_reference_values[ref_name] = kept
                    svc._mark_modified("Com")
                did_mutate = True

            elif kind == "CANNM_NID_CBV":
                ch = _find_container_by_path(svc, "CanNm", payload["channel_path"])
                if ch is None:
                    result.failed.append(f"{act.action_id}: 未找到 CanNm 通道 {payload['channel_path']}")
                    continue
                svc._set_param("CanNm", ch, "CanNmPduNidPosition", payload["nid_pos"], "ECUC-ENUMERATION-PARAM-DEF")
                svc._set_param("CanNm", ch, "CanNmPduCbvPosition", payload["cbv_pos"], "ECUC-ENUMERATION-PARAM-DEF")
                did_mutate = True

            elif kind == "CANNM_GLOBAL_PERIOD":
                global_c = _find_cannm_global(svc)
                if global_c is not None:
                    svc._set_param(
                        "CanNm",
                        global_c,
                        "CanNmMainFunctionPeriod",
                        float(payload["new_sec"]),
                        "ECUC-FLOAT-PARAM-DEF",
                    )
                    did_mutate = True

            elif kind == "CANNM_TIMERS":
                ch = _find_container_by_path(svc, "CanNm", payload["channel_path"])
                if ch is None:
                    result.failed.append(f"{act.action_id}: 未找到 CanNm 通道 {payload['channel_path']}")
                    continue
                for pname, sec_val in (payload.get("updates") or {}).items():
                    svc._set_param("CanNm", ch, pname, float(sec_val), "ECUC-FLOAT-PARAM-DEF")
                did_mutate = True

            elif kind == "CANNM_COMM_VARIANT":
                comm_cfg = svc._cfg("ComM")
                comm_ch = next(
                    (c for c in _iter_containers_by_def(comm_cfg, "ComMChannel") if c.short_name == payload["comm_channel"]),
                    None,
                )
                if comm_ch is None:
                    result.failed.append(f"{act.action_id}: 未找到 ComMChannel {payload['comm_channel']}")
                    continue
                nm_sub = next(
                    (s for s in getattr(comm_ch, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "ComMNetworkManagement"),
                    None,
                )
                if nm_sub is None:
                    svc._check_editable("ComM", comm_ch, None)
                    nm_def = f"{comm_ch.definition_ref or svc._module_base_def('ComM') + '/ComMConfigSet/ComMChannel'}/ComMNetworkManagement"
                    nm_sub = EcucContainerValue(
                        short_name="ComMNetworkManagement",
                        definition_ref=nm_def,
                        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                    )
                    comm_ch.add_sub_container(nm_sub)
                svc._set_param("ComM", nm_sub, "ComMNmVariant", payload["variant"], "ECUC-ENUMERATION-PARAM-DEF")
                did_mutate = True

            elif kind == "COM_GW_ENABLE":
                com_cfg = svc._cfg("Com")
                if com_cfg is None:
                    continue
                gen = next(iter(_iter_containers_by_def(com_cfg, "ComGeneral")), None)
                if gen is None:
                    svc._check_editable("Com", com_cfg, None)
                    gen = EcucContainerValue(
                        short_name="ComGeneral",
                        definition_ref=f"{svc._module_base_def('Com')}/ComGeneral",
                        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                    )
                    com_cfg.add_container(gen)
                svc._set_param("Com", gen, "ComSignalGateway", payload["value"], payload["dest_type"])
                did_mutate = True

            elif kind == "IPDUM_STATIC_FLAG":
                svc.update_ipdum_global_config(static_part_exists=bool(payload.get("static_part_exists", False)))
                did_mutate = True

            elif kind == "SECOC_FRESHNESS_TRUNC":
                proc = _find_container_by_path(svc, "SecOC", payload["proc_path"])
                if proc is None:
                    result.failed.append(f"{act.action_id}: 未找到 SecOC {payload['proc_path']}")
                    continue
                svc._set_param("SecOC", proc, "SecOCFreshnessValueTxLength", int(payload["fv_tx"]), "ECUC-INTEGER-PARAM-DEF")
                svc._set_param("SecOC", proc, "SecOCAuthInfoTxLength", int(payload["mac_len"]), "ECUC-INTEGER-PARAM-DEF")
                did_mutate = True

            elif kind == "SECOC_PDU_LENGTH":
                from .service import _param_str

                req_bytes = int(payload["req_bytes"])
                sec_leaf = payload["sec_pdu_leaf"]
                is_tx = bool(payload.get("is_tx", True))
                ecuc_cfg = svc._cfg("EcuC")
                ecuc_pdus = {c.short_name: c for c in _iter_containers_by_def(ecuc_cfg, "Pdu")} if ecuc_cfg else {}
                pdu_leaves = {sec_leaf}
                for rr in svc.list_pdur_routing_rows():
                    if rr.has_broken_ref:
                        continue
                    if is_tx and rr.src_pdu_name == sec_leaf and rr.dest_pdu_name:
                        pdu_leaves.add(rr.dest_pdu_name)
                    elif (not is_tx) and rr.dest_pdu_name == sec_leaf and rr.src_pdu_name:
                        pdu_leaves.add(rr.src_pdu_name)
                for leaf in pdu_leaves:
                    pc = ecuc_pdus.get(leaf)
                    if pc is not None and (_param_int_safe(pc, "PduLength") or 0) < req_bytes:
                        svc._set_param("EcuC", pc, "PduLength", req_bytes, "ECUC-INTEGER-PARAM-DEF")
                canif_cfg = svc._cfg("CanIf")
                if canif_cfg is not None:
                    c_leaf = "CanIfTxPduCfg" if is_tx else "CanIfRxPduCfg"
                    r_p = "CanIfTxPduRef" if is_tx else "CanIfRxPduRef"
                    d_p = "CanIfTxPduDlc" if is_tx else "CanIfRxPduDlc"
                    t_p = "CanIfTxPduCanIdType" if is_tx else "CanIfRxPduCanIdType"
                    for c_pdu in _iter_containers_by_def(canif_cfg, c_leaf):
                        if _ref_leaf(c_pdu, r_p) in pdu_leaves:
                            if (_param_int_safe(c_pdu, d_p) or 0) < req_bytes:
                                svc._set_param("CanIf", c_pdu, d_p, req_bytes, "ECUC-INTEGER-PARAM-DEF")
                            if req_bytes > 8:
                                cur_t = _param_str(c_pdu, t_p, "STANDARD_CAN").upper()
                                if "FD" not in cur_t:
                                    fd_t = "EXTENDED_FD_CAN" if "EXTENDED" in cur_t else "STANDARD_FD_CAN"
                                    svc._set_param("CanIf", c_pdu, t_p, fd_t, "ECUC-ENUMERATION-PARAM-DEF")
                did_mutate = True

            elif kind == "CANNM_PNC_OFFSET":
                svc.update_cannm_pnc_info(
                    pn_info_offset=int(payload["offset"]),
                    pn_info_length=int(payload["length"]),
                )
                did_mutate = True

            elif kind == "CANNM_PNC_MASK":
                svc.sync_pnc_filter_mask()
                did_mutate = True

            result.applied_count += 1
            result.applied_actions.append(act.action_id)
        except PreLockedError as exc:
            result.skipped_locked.append(f"{act.title}: {exc}")
        except Exception as exc:
            result.failed.append(f"{act.title}: {exc}")

    if did_mutate:
        svc._refresh_project_references()
    return result
