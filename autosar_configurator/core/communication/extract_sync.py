"""Non-destructive preview and multi-module derivation from System Extract ARXML to ECUC.

Mirrors the ``plan_dbc_sync``/``apply_dbc_sync`` pattern but is driven by a Vector
System Extract directory (``system/**/*.arxml``) instead of a ``.dbc`` file. The
SWC/SystemSignal side is parsed by ``SwcSystemIndex`` (``generator/rte/swc_parser.py``);
this module adds the BSW landing layer: ``EcuC`` PDUs, ``CanIf`` TX/RX PDUs, ``PduR``
routing paths, and ``Com`` IPDUs/signals.

Both input sources converge on the same BSW rows: matching is by ``(direction,
can_id, is_extended)`` so a frame derived from DBC and the same frame in an Extract
de-duplicate instead of duplicating.
"""

from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from ...generator.rte.swc_parser import SwcSystemIndex
from .models import ComSignalGroupPlan, ExtractSyncItem, ExtractSyncPlan, ExtractSyncResult
from .service import (
    CommunicationWorkbenchService,
    _ar_leaf,
    _get_all_refs,
    _iter_containers_by_def,
    _param_int,
    _param_str,
    _ref_leaf,
)

__all__ = [
    "ExtractSyncItem",
    "ExtractSyncPlan",
    "ExtractSyncResult",
    "plan_extract_sync",
    "apply_extract_sync",
]


def _sanitize_id(name: str) -> str:
    import re

    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", (name or "").strip())
    return cleaned or "Unnamed"


def _can_id_type_for(is_extended: bool, is_fd: bool = False) -> str:
    if is_fd:
        return "EXTENDED_FD_CAN" if is_extended else "STANDARD_FD_CAN"
    return "EXTENDED_CAN" if is_extended else "STANDARD_CAN"


def _infer_com_signal_type(name: str) -> str:
    """Best-effort ComSignalType from an Extract signal's short-name conventions."""
    upper = (name or "").upper()
    if any(k in upper for k in ("BOOL", "BIT", "FLAG")):
        return "BOOLEAN"
    if any(k in upper for k in ("UINT64", "U64")):
        return "UINT64"
    if any(k in upper for k in ("SINT64", "S64", "INT64")):
        return "SINT64"
    if any(k in upper for k in ("UINT32", "U32")):
        return "UINT32"
    if any(k in upper for k in ("SINT32", "S32", "INT32")):
        return "SINT32"
    if any(k in upper for k in ("UINT16", "U16")):
        return "UINT16"
    if any(k in upper for k in ("SINT16", "S16", "INT16")):
        return "SINT16"
    if any(k in upper for k in ("UINT8", "U8")):
        return "UINT8"
    if any(k in upper for k in ("SINT8", "S8", "INT8")):
        return "SINT8"
    return "UINT8"


def _derived_pdu_name(pdu_short_name: str, direction: str) -> str:
    """Derive clean ``<Pdu>_Tx`` / ``<Pdu>_Rx`` name without doubling an existing suffix."""
    base = _sanitize_id(pdu_short_name)
    suffix = "Tx" if direction == "TX" else "Rx"
    if base.lower().endswith(f"_{suffix.lower()}"):
        return base
    return f"{base}_{suffix}"


def _strip_davinci_pdu_suffix(name: str) -> str:
    import re

    s = re.sub(r"_(?:Tx|Rx)$", "", name or "")
    s = re.sub(r"_o[^_]+(?:_[0-9a-fA-F]{6,12})?$", "", s)
    return s.lower()


def _collect_frames(index: SwcSystemIndex, ecu_short_name: str) -> Tuple[List[Any], List[str]]:
    """Classify Extract frames into TX/RX for the selected ECU and collect unmapped PDUs."""
    frames = list(index.ipdu_frames(include_diag_tp=False))
    warnings: List[str] = []
    if not frames:
        return [], warnings
    if not ecu_short_name:
        warnings.append("未选择 ECU 短名，无法判断报文收发方向")
        return frames, warnings

    target_lower = ecu_short_name.strip().lower()
    out: List[Any] = []
    for f in frames:
        dirs: List[str] = []
        ecu_dirs = getattr(f, "ecu_directions", None) or {}
        if ecu_dirs:
            matched_dirs = ecu_dirs.get(ecu_short_name)
            if matched_dirs is None:
                for ek, ev in ecu_dirs.items():
                    if ek.strip().lower() == target_lower:
                        matched_dirs = ev
                        break
            if not matched_dirs:
                # Frame belongs to other ECU(s) in a multi-ECU extract -> skip.
                continue
            dirs = list(matched_dirs)
        else:
            # Synthetic extract without FRAME-PORT/I-PDU-PORT: fall back to suffix heuristic.
            lower = f.pdu_short_name.lower()
            if lower.endswith("_tx") or lower.endswith("_txpdu"):
                dirs.append("TX")
            elif lower.endswith("_rx") or lower.endswith("_rxpdu"):
                dirs.append("RX")
            else:
                dirs.extend(["TX", "RX"])
        f.direction = ",".join(dirs)
        out.append(f)
    return out, warnings


def plan_extract_sync(
    project: Any,
    system_dir: str,
    ecu_short_name: str = "",
    *,
    update_existing: bool = True,
    include_signal_groups: bool = True,
) -> ExtractSyncPlan:
    """Parse a System Extract directory and preview multi-module ECUC derivation."""
    svc = CommunicationWorkbenchService(project)
    plan = ExtractSyncPlan(
        system_dir=system_dir,
        ecu_short_name=ecu_short_name,
    )

    target_modules = [m for m in ("EcuC", "CanIf", "PduR", "Com") if svc._cfg(m) is not None]
    plan.missing_modules = [m for m in ("EcuC", "CanIf", "PduR", "Com") if m not in target_modules]

    index = SwcSystemIndex.load_directory(Path(system_dir))
    if not index:
        plan.warnings.append(f"System Extract 目录未找到可解析的 ARXML：{system_dir}")
        return plan

    frames, warn = _collect_frames(index, ecu_short_name)
    plan.warnings.extend(warn)

    existing_rows = svc.list_message_rows()
    by_id_key: Dict[Tuple[str, int, bool], Any] = {}
    by_name_key: Dict[Tuple[str, str], Any] = {}
    for row in existing_rows:
        if row.can_id is not None:
            is_ext = "EXTENDED" in (row.can_id_type or "").upper()
            by_id_key.setdefault((row.direction, row.can_id, is_ext), row)
        if row.name:
            by_name_key.setdefault((row.direction, _strip_davinci_pdu_suffix(row.name)), row)

    sig_rows = svc.list_signal_rows()
    signals_by_name = {s.signal_name: s for s in sig_rows}
    warned_missing_id: set = set()

    for frame in frames:
        if frame.can_id is None and frame.pdu_short_name not in warned_missing_id:
            warned_missing_id.add(frame.pdu_short_name)
            plan.warnings.append(
                f"Extract PDU '{frame.pdu_short_name}' 缺少 CAN-FRAME-TRIGGERING CAN ID，已按 PDU 短名匹配"
            )
        is_fd = bool(getattr(frame, "is_fd", False) or (frame.dlc and frame.dlc > 8))
        expected_id_type = _can_id_type_for(frame.is_extended, is_fd=is_fd)

        for direction in [d for d in (frame.direction or "").split(",") if d]:
            can_hex = f"0x{frame.can_id:08X}" if frame.is_extended else (
                f"0x{frame.can_id:03X}" if frame.can_id is not None else ""
            )
            # Primary de-dup key: (direction, can_id, is_extended).
            match = None
            if frame.can_id is not None:
                match = by_id_key.get((direction, frame.can_id, frame.is_extended))
            if match is None:
                match = by_name_key.get((direction, _strip_davinci_pdu_suffix(frame.pdu_short_name)))

            if match is None:
                plan.items.append(
                    ExtractSyncItem(
                        action="create",
                        direction=direction,
                        pdu_short_name=frame.pdu_short_name,
                        can_id=frame.can_id,
                        can_id_hex=can_hex,
                        is_extended=frame.is_extended,
                        dlc=frame.dlc,
                        signal_count=len(frame.signals),
                        frame_obj=frame,
                        target_summary=(
                            f"新建 ({'+'.join(target_modules)}): {len(frame.signals)} 信号"
                        ),
                    )
                )
            else:
                diffs: List[str] = []
                if match.can_id is not None and frame.can_id is not None and match.can_id != frame.can_id:
                    diffs.append(f"CAN ID 0x{match.can_id:X}→0x{frame.can_id:X}")
                if match.can_id_type and frame.can_id is not None and match.can_id_type != expected_id_type:
                    diffs.append(f"帧型 {match.can_id_type}→{expected_id_type}")
                if match.canif_dlc is not None and frame.dlc and match.canif_dlc != frame.dlc:
                    diffs.append(f"DLC {match.canif_dlc}→{frame.dlc}")
                action = "update" if (diffs and update_existing) else "unchanged"
                plan.items.append(
                    ExtractSyncItem(
                        action=action,
                        direction=direction,
                        pdu_short_name=frame.pdu_short_name,
                        can_id=frame.can_id,
                        can_id_hex=can_hex,
                        is_extended=frame.is_extended,
                        dlc=frame.dlc,
                        signal_count=len(frame.signals),
                        frame_obj=frame,
                        target_summary=(
                            f"更新 ({', '.join(diffs)})"
                            if action == "update"
                            else (f"存在差异已保留 ({', '.join(diffs)})" if diffs else f"已匹配 ({match.name})")
                        ),
                        existing_canif_pdu=match.canif_pdu_name,
                        existing_com_ipdu=match.com_ipdu_name,
                        existing_pdur_path=match.pdur_path_name,
                        existing_ecuc_lower_pdu=match.ecuc_lower_pdu_name,
                        existing_ecuc_upper_pdu=match.ecuc_upper_pdu_name,
                    )
                )

    # Preview ComSignalGroup derivation from I-SIGNAL-GROUP / SYSTEM-SIGNAL-GROUP
    if include_signal_groups:
        sys_sig_to_target_com_sig: Dict[str, str] = {}
        for sr in sig_rows:
            if sr.system_signal_name:
                sys_sig_to_target_com_sig.setdefault(sr.system_signal_name, sr.signal_name)
            if sr.system_signal_ref:
                sys_sig_to_target_com_sig.setdefault(_ar_leaf(sr.system_signal_ref), sr.signal_name)
                resolved_sys = index.resolve_system_signal_for_com_ref(sr.system_signal_ref)
                if resolved_sys:
                    sys_sig_to_target_com_sig.setdefault(_ar_leaf(resolved_sys), sr.signal_name)
            if sr.signal_name:
                sys_sig_to_target_com_sig.setdefault(sr.signal_name, sr.signal_name)

        predicted_sig_names: set = set(signals_by_name.keys())
        pdu_to_target_ipdu: Dict[str, str] = {}
        for item in plan.items:
            safe_msg = _derived_pdu_name(item.pdu_short_name, item.direction)
            pdu_to_target_ipdu.setdefault(item.pdu_short_name, item.existing_com_ipdu or safe_msg)
            if item.action not in ("create", "update") or item.frame_obj is None:
                continue
            for sig in item.frame_obj.signals:
                base_sig = _sanitize_id(sig.short_name or sig.system_signal_name)
                existing_match: Optional[str] = None
                if sig.system_signal_name and sig.system_signal_name in sys_sig_to_target_com_sig:
                    cand = sys_sig_to_target_com_sig[sig.system_signal_name]
                    if not item.existing_com_ipdu or (
                        cand in signals_by_name and signals_by_name[cand].ipdu_name == item.existing_com_ipdu
                    ):
                        existing_match = cand
                if existing_match is None:
                    sig_name = base_sig if base_sig not in predicted_sig_names else f"{base_sig}_{safe_msg}"
                    predicted_sig_names.add(sig_name)
                else:
                    sig_name = existing_match
                if sig.system_signal_name:
                    sys_sig_to_target_com_sig.setdefault(sig.system_signal_name, sig_name)
                if sig.short_name:
                    sys_sig_to_target_com_sig.setdefault(sig.short_name, sig_name)

        existing_groups = {
            c.short_name: c for c in _iter_containers_by_def(svc._cfg("Com"), "ComSignalGroup")
        }
        for grp in index.signal_groups():
            group_name = _sanitize_id(grp.system_signal_group_name or grp.short_name)
            existing_grp_c = existing_groups.get(group_name)
            existing_members = (
                {_ar_leaf(r.value_ref) for r in _get_all_refs(existing_grp_c, "ComSignalRefs") if r.value_ref}
                if existing_grp_c is not None
                else set()
            )
            member_sigs: List[str] = []
            actions: List[str] = []
            grp_warnings: List[str] = []
            for ms_name in grp.member_system_signal_names:
                resolved = sys_sig_to_target_com_sig.get(ms_name)
                target_sig = resolved or _sanitize_id(ms_name)
                member_sigs.append(target_sig)
                if target_sig in existing_members:
                    actions.append("skip")
                elif resolved is not None:
                    actions.append("assign")
                else:
                    actions.append("skip")
                    grp_warnings.append(f"信号组 '{group_name}' 成员 '{ms_name}' 未解析到 ComSignal")
            plan.signal_groups.append(
                ComSignalGroupPlan(
                    group_name=group_name,
                    ipdu_name=pdu_to_target_ipdu.get(grp.pdu_short_name, ""),
                    member_signals=member_sigs,
                    actions=actions,
                    existing_group=(existing_grp_c is not None),
                    warnings=grp_warnings,
                )
            )
            plan.warnings.extend(grp_warnings)

    # Unmapped SystemSignals: signal names in the Extract with no ComSignal target.
    known_com_signals: set = set()
    for sr in sig_rows:
        if sr.signal_name:
            known_com_signals.add(sr.signal_name)
        if sr.system_signal_ref:
            known_com_signals.add(_ar_leaf(sr.system_signal_ref))
            resolved_sys = index.resolve_system_signal_for_com_ref(sr.system_signal_ref)
            if resolved_sys:
                known_com_signals.add(_ar_leaf(resolved_sys))
        if sr.system_signal_name:
            known_com_signals.add(sr.system_signal_name)
    for frame in frames:
        for sig in frame.signals:
            if sig.system_signal_name and sig.system_signal_name not in known_com_signals:
                plan.unmapped_signals.append(sig.system_signal_name)
    plan.unmapped_signals = sorted(set(plan.unmapped_signals))

    return plan


def apply_extract_sync(project: Any, plan: ExtractSyncPlan) -> ExtractSyncResult:
    """Apply ``create`` and ``update`` actions from ``plan`` across EcuC/CanIf/PduR/Com."""
    svc = CommunicationWorkbenchService(project)
    result = ExtractSyncResult()

    ecuc_cfg = svc._cfg("EcuC")
    canif_cfg = svc._cfg("CanIf")
    pdur_cfg = svc._cfg("PduR")
    com_cfg = svc._cfg("Com")

    pdu_coll: Optional[EcucContainerValue] = None
    if ecuc_cfg is not None:
        pdu_coll = next(iter(_iter_containers_by_def(ecuc_cfg, "EcucPduCollection")), None)
        if pdu_coll is None:
            svc._check_editable("EcuC", ecuc_cfg, None)
            pdu_coll = EcucContainerValue(
                short_name="EcucPduCollection",
                definition_ref=f"{svc._module_base_def('EcuC')}/EcucPduCollection",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            ecuc_cfg.add_container(pdu_coll)
            svc._mark_modified("EcuC")

    canif_init: Optional[EcucContainerValue] = None
    default_buf: Optional[EcucContainerValue] = None
    default_hrh: Optional[EcucContainerValue] = None
    if canif_cfg is not None:
        canif_init = next(iter(_iter_containers_by_def(canif_cfg, "CanIfInitCfg")), None)
        if canif_init is None:
            svc._check_editable("CanIf", canif_cfg, None)
            canif_init = EcucContainerValue(
                short_name="CanIfInitCfg",
                definition_ref=f"{svc._module_base_def('CanIf')}/CanIfInitCfg",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            canif_cfg.add_container(canif_init)
            svc._mark_modified("CanIf")
        bufs = list(_iter_containers_by_def(canif_cfg, "CanIfBufferCfg"))
        default_buf = bufs[0] if bufs else None
        hrhs = list(_iter_containers_by_def(canif_cfg, "CanIfHrhCfg"))
        default_hrh = hrhs[0] if hrhs else None

    com_config: Optional[EcucContainerValue] = None
    com_mf_tx: Optional[EcucContainerValue] = None
    com_mf_rx: Optional[EcucContainerValue] = None
    com_grp_tx: Optional[EcucContainerValue] = None
    com_grp_rx: Optional[EcucContainerValue] = None
    if com_cfg is not None:
        com_config = next(iter(_iter_containers_by_def(com_cfg, "ComConfig")), None)
        if com_config is None:
            svc._check_editable("Com", com_cfg, None)
            com_config = EcucContainerValue(
                short_name="ComConfig",
                definition_ref=f"{svc._module_base_def('Com')}/ComConfig",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            com_cfg.add_container(com_config)
            svc._mark_modified("Com")
        com_mf_tx = next(iter(_iter_containers_by_def(com_cfg, "ComMainFunctionTx")), None)
        com_mf_rx = next(iter(_iter_containers_by_def(com_cfg, "ComMainFunctionRx")), None)
        for grp in _iter_containers_by_def(com_cfg, "ComIPduGroup"):
            if "tx" in grp.short_name.lower() and com_grp_tx is None:
                com_grp_tx = grp
            elif "rx" in grp.short_name.lower() and com_grp_rx is None:
                com_grp_rx = grp

    ecuc_pdus = {c.short_name: c for c in _iter_containers_by_def(ecuc_cfg, "Pdu")}
    canif_tx_map = {c.short_name: c for c in _iter_containers_by_def(canif_cfg, "CanIfTxPduCfg")}
    canif_rx_map = {c.short_name: c for c in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg")}
    com_ipdu_map = {c.short_name: c for c in _iter_containers_by_def(com_cfg, "ComIPdu")}
    com_sig_map = {c.short_name: c for c in _iter_containers_by_def(com_cfg, "ComSignal")}
    pdur_path_map = {c.short_name: c for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath")}

    def _ensure_ecuc_pdu(pdu_name: str, length: int) -> Optional[EcucContainerValue]:
        existing = ecuc_pdus.get(pdu_name)
        if existing is not None:
            cur_len = _param_int(existing, "PduLength")
            if cur_len != length:
                svc._set_param("EcuC", existing, "PduLength", int(length), "ECUC-INTEGER-PARAM-DEF")
            return existing
        if pdu_coll is None:
            return None
        base_ecuc = svc._module_base_def("EcuC")
        svc._check_editable("EcuC", pdu_coll, None)
        new_pdu = EcucContainerValue(
            short_name=pdu_name,
            definition_ref=f"{base_ecuc}/EcucPduCollection/Pdu",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        pdu_coll.add_sub_container(new_pdu)
        svc._set_param("EcuC", new_pdu, "PduLength", int(length), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("EcuC", new_pdu, "DynamicLength", False, "ECUC-BOOLEAN-PARAM-DEF")
        ecuc_pdus[pdu_name] = new_pdu
        result.created_ecuc_pdus += 1
        return new_pdu

    derived_sig_by_sys_name: Dict[str, str] = {}
    for sig_name, sig_c in com_sig_map.items():
        derived_sig_by_sys_name.setdefault(sig_name, sig_name)
        sref_leaf = _ref_leaf(sig_c, "ComSystemTemplateSystemSignalRef")
        if sref_leaf:
            derived_sig_by_sys_name.setdefault(sref_leaf, sig_name)

    for item in plan.items:
        if item.action not in ("create", "update") or item.frame_obj is None:
            continue
        frame = item.frame_obj
        safe_msg = _derived_pdu_name(frame.pdu_short_name, item.direction)
        is_fd = bool(getattr(frame, "is_fd", False) or (frame.dlc and frame.dlc > 8))
        can_id_type = _can_id_type_for(frame.is_extended, is_fd=is_fd)

        try:
            lower_pdu_name = item.existing_ecuc_lower_pdu or (
                f"{safe_msg}_CanIf" if pdur_cfg is not None else safe_msg
            )
            upper_pdu_name = item.existing_ecuc_upper_pdu or safe_msg
            if pdu_coll is not None:
                _ensure_ecuc_pdu(lower_pdu_name, frame.dlc)
                if pdur_cfg is not None and upper_pdu_name != lower_pdu_name:
                    _ensure_ecuc_pdu(upper_pdu_name, frame.dlc)

            # 2. CanIf TX/RX PDU
            if canif_init is not None:
                base_canif = svc._module_base_def("CanIf")
                if item.direction == "TX":
                    cname = item.existing_canif_pdu or safe_msg
                    canif_c = canif_tx_map.get(cname)
                    created_c = canif_c is None
                    if canif_c is None:
                        svc._check_editable("CanIf", canif_init, None)
                        canif_c = EcucContainerValue(
                            short_name=cname,
                            definition_ref=f"{base_canif}/CanIfInitCfg/CanIfTxPduCfg",
                            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                        )
                        canif_init.add_sub_container(canif_c)
                        canif_tx_map[cname] = canif_c
                    if frame.can_id is not None:
                        svc._set_param("CanIf", canif_c, "CanIfTxPduCanId", int(frame.can_id), "ECUC-INTEGER-PARAM-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfTxPduCanIdType", can_id_type, "ECUC-ENUMERATION-PARAM-DEF")
                    svc._set_param("CanIf", canif_c, "CanIfTxPduDlc", int(frame.dlc), "ECUC-INTEGER-PARAM-DEF")
                    if created_c:
                        svc._set_param("CanIf", canif_c, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfTxPduUserTxConfirmationName", "PduR_CanIfTxConfirmation", "ECUC-FUNCTION-NAME-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfTxPduType", "STATIC", "ECUC-ENUMERATION-PARAM-DEF")
                        svc._set_ref("CanIf", canif_c, "CanIfTxPduRef", svc._ref_prefix("EcuC", f"EcucPduCollection/{lower_pdu_name}"))
                        if default_buf is not None:
                            svc._set_ref("CanIf", canif_c, "CanIfTxPduBufferRef", svc._container_ref_path("CanIf", default_buf))
                        result.created_canif_pdus += 1
                    else:
                        result.updated_canif_pdus += 1
                else:
                    cname = item.existing_canif_pdu or safe_msg
                    canif_c = canif_rx_map.get(cname)
                    created_c = canif_c is None
                    if canif_c is None:
                        svc._check_editable("CanIf", canif_init, None)
                        canif_c = EcucContainerValue(
                            short_name=cname,
                            definition_ref=f"{base_canif}/CanIfInitCfg/CanIfRxPduCfg",
                            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                        )
                        canif_init.add_sub_container(canif_c)
                        canif_rx_map[cname] = canif_c
                    if frame.can_id is not None:
                        svc._set_param("CanIf", canif_c, "CanIfRxPduCanId", int(frame.can_id), "ECUC-INTEGER-PARAM-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfRxPduCanIdType", can_id_type, "ECUC-ENUMERATION-PARAM-DEF")
                    svc._set_param("CanIf", canif_c, "CanIfRxPduDlc", int(frame.dlc), "ECUC-INTEGER-PARAM-DEF")
                    if created_c:
                        svc._set_param("CanIf", canif_c, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfRxPduUserRxIndicationName", "PduR_CanIfRxIndication", "ECUC-FUNCTION-NAME-DEF")
                        svc._set_param("CanIf", canif_c, "CanIfRxPduType", "STATIC", "ECUC-ENUMERATION-PARAM-DEF")
                        svc._set_ref("CanIf", canif_c, "CanIfRxPduRef", svc._ref_prefix("EcuC", f"EcucPduCollection/{lower_pdu_name}"))
                        if default_hrh is not None:
                            svc._set_ref("CanIf", canif_c, "CanIfRxPduHrhIdRef", svc._container_ref_path("CanIf", default_hrh))
                        result.created_canif_pdus += 1
                    else:
                        result.updated_canif_pdus += 1

            # 3. PduR routing path (Com <-> CanIf)
            if pdur_cfg is not None:
                pname = item.existing_pdur_path or safe_msg
                if pname not in pdur_path_map:
                    src_mod, src_pdu, dst_mod, dst_pdu, dir_kw = (
                        ("Com", upper_pdu_name, "CanIf", lower_pdu_name, "TRANSMIT")
                        if item.direction == "TX"
                        else ("CanIf", lower_pdu_name, "Com", upper_pdu_name, "RECEIVE")
                    )
                    new_rp = svc.add_pdur_routing_path(
                        pname, src_mod, src_pdu, dst_mod, dst_pdu, direction=dir_kw
                    )
                    pdur_path_map[pname] = new_rp
                    result.created_pdur_paths += 1

            # 4. ComIPdu & ComSignals
            if com_config is not None:
                base_com = svc._module_base_def("Com")
                com_name = item.existing_com_ipdu or safe_msg
                com_c = com_ipdu_map.get(com_name)
                created_ipdu = com_c is None
                if com_c is None:
                    svc._check_editable("Com", com_config, None)
                    com_c = EcucContainerValue(
                        short_name=com_name,
                        definition_ref=f"{base_com}/ComConfig/ComIPdu",
                        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                    )
                    com_config.add_sub_container(com_c)
                    com_ipdu_map[com_name] = com_c
                    svc._set_param(
                        "Com", com_c, "ComIPduDirection", "SEND" if item.direction == "TX" else "RECEIVE",
                        "ECUC-ENUMERATION-PARAM-DEF",
                    )
                    svc._set_param("Com", com_c, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
                    svc._set_ref("Com", com_c, "ComPduIdRef", svc._ref_prefix("EcuC", f"EcucPduCollection/{upper_pdu_name}"))
                    grp = com_grp_tx if item.direction == "TX" else com_grp_rx
                    if grp is not None:
                        svc._set_ref("Com", com_c, "ComIPduGroupRef", svc._container_ref_path("Com", grp))
                    mf = com_mf_tx if item.direction == "TX" else com_mf_rx
                    if mf is not None:
                        svc._set_ref("Com", com_c, "ComIPduMainFunctionRef", svc._container_ref_path("Com", mf))
                    result.created_com_ipdus += 1
                else:
                    result.updated_com_ipdus += 1

                existing_ipdu_sigs = {
                    _ar_leaf(r.value_ref): com_sig_map[_ar_leaf(r.value_ref)]
                    for r in (
                        list(com_c.reference_values.get("ComIPduSignalRef") and [com_c.reference_values["ComIPduSignalRef"]] or [])
                        + list(com_c.multi_reference_values.get("ComIPduSignalRef", []) or [])
                    )
                    if r.value_ref and _ar_leaf(r.value_ref) in com_sig_map
                }

                for sig in frame.signals:
                    base_sig = _sanitize_id(sig.short_name or sig.system_signal_name)
                    sig_c = (
                        existing_ipdu_sigs.get(base_sig)
                        or existing_ipdu_sigs.get(f"{base_sig}_{safe_msg}")
                    )
                    if sig_c is None:
                        sig_name = base_sig if base_sig not in com_sig_map else f"{base_sig}_{safe_msg}"
                        if sig_name in com_sig_map and sig_name not in existing_ipdu_sigs:
                            counter = 2
                            while f"{sig_name}_{counter}" in com_sig_map:
                                counter += 1
                            sig_name = f"{sig_name}_{counter}"
                        svc._check_editable("Com", com_config, None)
                        sig_c = EcucContainerValue(
                            short_name=sig_name,
                            definition_ref=f"{base_com}/ComConfig/ComSignal",
                            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                        )
                        com_config.add_sub_container(sig_c)
                        com_sig_map[sig_name] = sig_c
                        created_sig = True
                    else:
                        created_sig = False

                    if sig.bit_position is not None:
                        svc._set_param("Com", sig_c, "ComBitPosition", int(sig.bit_position), "ECUC-INTEGER-PARAM-DEF")
                    if sig.bit_size is not None:
                        svc._set_param("Com", sig_c, "ComBitSize", int(sig.bit_size), "ECUC-INTEGER-PARAM-DEF")
                    if sig.byte_order:
                        svc._set_param(
                            "Com", sig_c, "ComSignalEndianness",
                            "BIG_ENDIAN" if sig.byte_order == "BIG_ENDIAN" else "LITTLE_ENDIAN",
                            "ECUC-ENUMERATION-PARAM-DEF",
                        )
                    if not _param_str(sig_c, "ComSignalType", ""):
                        svc._set_param("Com", sig_c, "ComSignalType", _infer_com_signal_type(base_sig), "ECUC-ENUMERATION-PARAM-DEF")
                    if sig.system_signal_ref:
                        cur_sys_ref = sig_c.reference_values.get("ComSystemTemplateSystemSignalRef")
                        if cur_sys_ref is None or (cur_sys_ref.value_ref or "").strip().rstrip("/") != sig.system_signal_ref.strip().rstrip("/"):
                            svc._set_ref(
                                "Com",
                                sig_c,
                                "ComSystemTemplateSystemSignalRef",
                                sig.system_signal_ref,
                                dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                                value_ref_dest="SYSTEM-SIGNAL",
                            )
                    svc._append_ref("Com", com_c, "ComIPduSignalRef", svc._container_ref_path("Com", sig_c))
                    if sig.system_signal_name:
                        derived_sig_by_sys_name[sig.system_signal_name] = sig_c.short_name
                    if sig.short_name:
                        derived_sig_by_sys_name.setdefault(sig.short_name, sig_c.short_name)
                    if created_sig:
                        result.created_com_signals += 1
                    else:
                        result.updated_com_signals += 1

        except PreLockedError as exc:
            result.skipped_locked.append(str(exc))

    # Derive ComSignalGroup containers from I-SIGNAL-GROUP / SYSTEM-SIGNAL-GROUP
    for grp_plan in plan.signal_groups:
        if grp_plan.action == "unchanged":
            continue
        try:
            svc.create_signal_group(grp_plan.group_name, ipdu_name=grp_plan.ipdu_name)
            if not grp_plan.existing_group:
                result.created_signal_groups += 1
            for sig_name, act in zip(grp_plan.member_signals, grp_plan.actions):
                if act != "assign":
                    continue
                actual_sig = sig_name if sig_name in com_sig_map else derived_sig_by_sys_name.get(sig_name, sig_name)
                try:
                    svc.assign_signal_to_group(grp_plan.group_name, actual_sig)
                    result.assigned_group_signals += 1
                except ValueError as exc:
                    result.warnings.append(str(exc))
        except PreLockedError as exc:
            result.skipped_locked.append(str(exc))

    any_changed = (
        result.created_ecuc_pdus
        + result.updated_ecuc_pdus
        + result.created_canif_pdus
        + result.updated_canif_pdus
        + result.created_pdur_paths
        + result.created_com_ipdus
        + result.updated_com_ipdus
        + result.created_com_signals
        + result.updated_com_signals
        + result.created_signal_groups
        + result.assigned_group_signals
    ) > 0
    if any_changed:
        svc.recompute_handle_ids()
        svc._refresh_project_references()
    # Stub-safety marker: EXTRACT_* diagnostics only emit after a sync ran.
    if any_changed or plan.items or plan.signal_groups:
        setattr(project, "communication_extract_sync_ran", True)
        if plan.system_dir:
            setattr(project, "communication_extract_sync_dir", str(plan.system_dir))
        from .update_workflow import update_baseline_from_extract_plan

        update_baseline_from_extract_plan(project, plan)
    return result