"""Three-way incremental update workflow for DBC and System Extract synchronization."""

import copy
import json
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

logger = logging.getLogger(__name__)

from .. import project_paths
from ..config_manager import PreLockedError
from ..importers.dbc_importer import DbcMessage, DbcParser, DbcSignal
from ..model.configuration_model import EcucContainerValue
from .models import (
    CommFieldDiff,
    CommUpdateItem,
    CommUpdatePlan,
    CommUpdateResult,
    DbcSyncItem,
    DbcSyncPlan,
    ExtractSyncItem,
    ExtractSyncPlan,
)
from .service import (
    CommunicationWorkbenchService,
    _ar_leaf,
    _get_all_refs,
    _iter_containers_by_def,
    _param_float,
    _param_int,
    _param_str,
    _ref_leaf,
)

BASELINE_SENTINEL = "__comm_matrix_baseline__"
BASELINE_DIRTY_SENTINEL = "__comm_matrix_baseline_dirty__"
EXTRACT_SYNC_RAN_SENTINEL = "__comm_extract_sync_ran__"
EXTRACT_SYNC_DIR_SENTINEL = "__comm_extract_sync_dir__"
BASELINE_FILENAME = "comm_matrix_baseline.json"
_UNSET = object()

_MSG_FIELD_LABELS: Dict[str, str] = {
    "can_id": "CAN ID",
    "can_id_type": "帧类型",
    "dlc": "DLC (字节)",
    "tx_mode": "发送模式",
    "cycle_time_ms": "发送周期 (ms)",
    "is_multiplexed": "IpduM 复用",
    "mux_branches": "复用分支",
}

_SIG_FIELD_LABELS: Dict[str, str] = {
    "bit_position": "起始位 (ComBitPosition)",
    "bit_size": "位宽 (ComBitSize)",
    "endianness": "字节序",
    "signal_type": "数据类型",
    "init_value": "初始值",
    "transfer_property": "触发属性",
    "system_signal_ref": "SystemSignal 引用",
}

_GRP_FIELD_LABELS: Dict[str, str] = {
    "ipdu_name": "所属 IPdu",
    "member_signals": "成员信号列表",
}


# ----------------------------------------------------------------------
# Canonical Naming, Field Comparison & Normalization Helpers
# ----------------------------------------------------------------------


def _sanitize_id(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", (name or "").strip())
    return cleaned or "Unnamed"


def _canonical_base_name(name: str) -> str:
    """Normalize DBC/Extract/DaVinci/CanIf/Com PDU names to a comparable root key."""
    s = (name or "").strip()
    if not s:
        return ""
    s = re.sub(r"_o[^_]+(?:_[0-9a-fA-F]{6,12})?(?:_(?:Tx|Rx))?$", "", s)
    for _ in range(3):
        nxt = re.sub(r"_(?:CanIf|Upper|Mux_CanIf|Mux|IpduM|Tx|Rx)$", "", s, flags=re.IGNORECASE)
        if nxt == s:
            break
        s = nxt
    return _sanitize_id(s).lower()


def _can_id_hex(can_id: Optional[int], can_id_type: str = "") -> str:
    if can_id is None:
        return ""
    is_ext = "EXTENDED" in (can_id_type or "").upper()
    return f"0x{can_id:08X}" if is_ext else f"0x{can_id:03X}"


def _is_extended(can_id_type: str) -> bool:
    return "EXTENDED" in (can_id_type or "").upper()


def _field_equal(a: Any, b: Any) -> bool:
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    if isinstance(a, bool) or isinstance(b, bool):
        return bool(a) is bool(b)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return list(a) == list(b)
    if isinstance(a, dict) and isinstance(b, dict):
        return dict(a) == dict(b)
    try:
        fa = float(a)
        fb = float(b)
        return abs(fa - fb) < 1e-4
    except (TypeError, ValueError):
        pass
    return str(a).strip().upper() == str(b).strip().upper()


def _format_val(val: Any) -> str:
    if val is None or val == "":
        return "-"
    if isinstance(val, bool):
        return "是" if val else "否"
    if isinstance(val, float):
        if abs(val - round(val)) < 1e-6:
            return str(int(round(val)))
        return f"{val:g}"
    if isinstance(val, (list, tuple)):
        return ", ".join(str(x) for x in val) if val else "-"
    if isinstance(val, dict):
        return ", ".join(f"{k}:{v}" for k, v in sorted(val.items())) if val else "-"
    return str(val)


def _match_signal_key(sig_name: str, existing_keys: Iterable[str], parent_msg_name: str = "") -> Optional[str]:
    key_map = {k: k for k in existing_keys}
    lower_map = {k.lower(): k for k in existing_keys}
    s = _sanitize_id(sig_name)
    if s in key_map:
        return s
    if s.lower() in lower_map:
        return lower_map[s.lower()]
    if parent_msg_name:
        cand = f"{s}_{parent_msg_name}".lower()
        if cand in lower_map:
            return lower_map[cand]
    prefix_o = f"{s.lower()}_o"
    for lk, orig in lower_map.items():
        if lk.startswith(prefix_o):
            return orig
    return None


# ----------------------------------------------------------------------
# Baseline Persistence & In-Memory Cache
# ----------------------------------------------------------------------


def comm_baseline_path(project: Any) -> Optional[Path]:
    """Return ``<base>/comm_matrix_baseline.json`` for ``project`` or ``None``."""
    if project is None or not getattr(project, "path", None):
        return None
    try:
        return project_paths.resolve(project, "base") / BASELINE_FILENAME
    except Exception:
        return None


def load_comm_matrix_baseline(project: Any) -> Optional[Dict[str, Any]]:
    """Return cached or disk-stored communication matrix baseline dictionary."""
    if project is None:
        return None
    if getattr(project, "_comm_matrix_baseline_loaded", False):
        cached = getattr(project, "comm_matrix_baseline", None)
        return cached if isinstance(cached, dict) else None
    cached_attr = getattr(project, "comm_matrix_baseline", None)
    if isinstance(cached_attr, dict):
        setattr(project, "_comm_matrix_baseline_loaded", True)
        return cached_attr
    path = comm_baseline_path(project)
    if path is not None and path.is_file():
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                setattr(project, "comm_matrix_baseline", raw)
                setattr(project, "_comm_matrix_baseline_loaded", True)
                setattr(project, "comm_matrix_baseline_dirty", False)
                return raw
        except (OSError, ValueError):
            pass
    setattr(project, "comm_matrix_baseline", None)
    setattr(project, "_comm_matrix_baseline_loaded", True)
    return None


def set_project_comm_baseline(project: Any, baseline: Optional[Dict[str, Any]]) -> None:
    """Update the in-memory baseline cache and mark it dirty for next project save."""
    if project is None:
        return
    setattr(project, "comm_matrix_baseline", copy.deepcopy(baseline) if baseline is not None else None)
    setattr(project, "_comm_matrix_baseline_loaded", True)
    setattr(project, "comm_matrix_baseline_dirty", True)


def save_comm_matrix_baseline(project: Any, baseline: Any = _UNSET) -> Optional[Path]:
    """Persist ``comm_matrix_baseline.json`` under project ``base`` directory."""
    if project is None:
        return None
    data = getattr(project, "comm_matrix_baseline", None) if baseline is _UNSET else baseline
    path = comm_baseline_path(project)
    if path is None:
        return None
    if data is None:
        if path.is_file():
            try:
                path.unlink()
            except OSError:
                pass
        setattr(project, "comm_matrix_baseline_dirty", False)
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    setattr(project, "comm_matrix_baseline", copy.deepcopy(data))
    setattr(project, "_comm_matrix_baseline_loaded", True)
    setattr(project, "comm_matrix_baseline_dirty", False)
    return path


def _empty_baseline(
    *,
    source_type: str = "active",
    source_path: str = "",
    ecu_node: str = "",
    channel_name: Optional[str] = None,
) -> Dict[str, Any]:
    return {
        "version": 1,
        "source_type": source_type,
        "source_path": source_path,
        "ecu_node": ecu_node,
        "channel_name": channel_name or "",
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "messages": {},
        "signal_groups": {},
    }


def _make_msg_key(direction: str, name: str, can_id: Optional[int], is_ext: bool) -> str:
    id_part = f"0x{can_id:X}{'_EXT' if is_ext else ''}" if can_id is not None else "NOID"
    return f"{direction}:{_canonical_base_name(name) or _sanitize_id(name).lower()}:{id_part}"


def capture_active_comm_snapshot(
    project_or_svc: Any,
    *,
    source_type: str = "active",
    source_path: str = "",
    ecu_node: str = "",
    channel_name: Optional[str] = None,
) -> Dict[str, Any]:
    """Capture a canonical snapshot dictionary from the current active ECUC communication stack."""
    svc = (
        project_or_svc
        if isinstance(project_or_svc, CommunicationWorkbenchService)
        else CommunicationWorkbenchService(project_or_svc)
    )
    snap = _empty_baseline(
        source_type=source_type,
        source_path=source_path,
        ecu_node=ecu_node,
        channel_name=channel_name,
    )

    msg_rows = svc.list_message_rows()
    all_sigs = svc.list_signal_rows()
    sigs_by_ipdu: Dict[str, List[Any]] = {}
    for s in all_sigs:
        sigs_by_ipdu.setdefault(s.ipdu_name, []).append(s)

    ipdum_by_mux_pdu = {}
    for pw in svc.list_ipdum_pathway_rows():
        if pw.mux_pdu_name:
            ipdum_by_mux_pdu[pw.mux_pdu_name] = pw

    com_ipdus = {c.short_name: c for c in _iter_containers_by_def(svc._cfg("Com"), "ComIPdu")}
    pdur_rows = svc.list_pdur_routing_rows()

    def _build_sig_dict(sig_row: Any) -> Dict[str, Any]:
        return {
            "name": sig_row.signal_name,
            "bit_position": sig_row.bit_position,
            "bit_size": sig_row.bit_size,
            "endianness": (sig_row.endianness or "BIG_ENDIAN").upper(),
            "signal_type": (sig_row.signal_type or "UINT8").upper(),
            "init_value": str(sig_row.init_value if sig_row.init_value is not None else "0").strip(),
            "transfer_property": (sig_row.transfer_property or "PENDING").upper(),
            "timeout_sec": sig_row.timeout_sec,
            "system_signal_ref": (sig_row.system_signal_ref or "").strip(),
        }

    for row in msg_rows:
        if row.category == "DIAG_TP":
            continue
        if not row.canif_pdu_name and not row.com_ipdu_name:
            continue

        # Detect IpduM multiplexed message attached via upper/lower EcuC PDU
        mux_pw = (
            ipdum_by_mux_pdu.get(row.ecuc_upper_pdu_name)
            or ipdum_by_mux_pdu.get(row.ecuc_lower_pdu_name)
        )
        if mux_pw is None and row.ecuc_lower_pdu_name:
            for rr in pdur_rows:
                if rr.has_broken_ref:
                    continue
                if rr.src_pdu_name == row.ecuc_lower_pdu_name and rr.dest_pdu_name in ipdum_by_mux_pdu:
                    mux_pw = ipdum_by_mux_pdu[rr.dest_pdu_name]
                    break
                if rr.dest_pdu_name == row.ecuc_lower_pdu_name and rr.src_pdu_name in ipdum_by_mux_pdu:
                    mux_pw = ipdum_by_mux_pdu[rr.src_pdu_name]
                    break

        is_ext = _is_extended(row.can_id_type)
        key = _make_msg_key(row.direction, row.name, row.can_id, is_ext)
        sig_entries: Dict[str, Dict[str, Any]] = {}
        tx_mode = row.tx_mode or ""
        cycle_ms = row.cycle_time_ms
        mux_branches: Dict[str, Any] = {}
        is_mux = mux_pw is not None

        if mux_pw is not None:
            # Aggregate static + dynamic ComIPdus under IpduM pathway
            part_pdus: List[Tuple[str, str]] = []
            if mux_pw.static_part and mux_pw.static_part.pdu_name:
                part_pdus.append(("static", mux_pw.static_part.pdu_name))
            for idx, dp in enumerate(mux_pw.dynamic_parts):
                btag = str(dp.selector_value) if dp.selector_value is not None else f"b{idx}"
                mux_branches[btag] = f"m{btag}"
                if dp.pdu_name:
                    part_pdus.append((f"m{btag}", dp.pdu_name))
            for _tag, epdu in part_pdus:
                for rr in pdur_rows:
                    if rr.has_broken_ref:
                        continue
                    com_pdu_leaf = ""
                    if rr.src_pdu_name == epdu and rr.dest_module.lower() == "com":
                        com_pdu_leaf = rr.dest_pdu_name
                    elif rr.dest_pdu_name == epdu and rr.src_module.lower() == "com":
                        com_pdu_leaf = rr.src_pdu_name
                    if com_pdu_leaf:
                        for cname, com_c in com_ipdus.items():
                            if _ref_leaf(com_c, "ComPduIdRef") == com_pdu_leaf:
                                if row.direction == "TX" and not tx_mode:
                                    tx_mode, cycle_ms = svc._extract_com_tx_timing(com_c)
                                for sr in sigs_by_ipdu.get(cname, []):
                                    sig_entries[sr.signal_name] = _build_sig_dict(sr)
        elif row.com_ipdu_name:
            for sr in sigs_by_ipdu.get(row.com_ipdu_name, []):
                sig_entries[sr.signal_name] = _build_sig_dict(sr)

        dlc_val = row.canif_dlc if row.canif_dlc is not None else (row.ecuc_pdu_length or row.ecuc_upper_length)
        snap["messages"][key] = {
            "direction": row.direction,
            "name": row.name,
            "canonical_name": _canonical_base_name(row.name),
            "can_id": row.can_id,
            "can_id_type": row.can_id_type or "STANDARD_CAN",
            "dlc": dlc_val,
            "tx_mode": tx_mode if row.direction == "TX" else "",
            "cycle_time_ms": cycle_ms if row.direction == "TX" else None,
            "is_multiplexed": is_mux,
            "mux_branches": mux_branches,
            "signals": sig_entries,
            "_active_targets": {
                "canif_pdu_name": row.canif_pdu_name,
                "com_ipdu_name": row.com_ipdu_name,
                "pdur_path_name": row.pdur_path_name,
                "ecuc_lower_pdu": row.ecuc_lower_pdu_name,
                "ecuc_upper_pdu": row.ecuc_upper_pdu_name,
                "ipdum_pathway": mux_pw.pathway_name if mux_pw is not None else "",
            },
        }

    for grp in svc.list_signal_group_rows():
        snap["signal_groups"][grp.group_name] = {
            "name": grp.group_name,
            "ipdu_name": grp.ipdu_name,
            "member_signals": sorted(set(grp.member_signals)),
        }

    return snap


# ----------------------------------------------------------------------
# Source Parsers -> Normalized Baseline Dicts
# ----------------------------------------------------------------------


def _dbc_can_id_type(msg: DbcMessage) -> str:
    if msg.is_fd:
        return "EXTENDED_FD_CAN" if msg.is_extended else "STANDARD_FD_CAN"
    return "EXTENDED_CAN" if msg.is_extended else "STANDARD_CAN"


def _dbc_tx_mode(msg: DbcMessage) -> Tuple[str, Optional[float]]:
    st = (msg.send_type or "").lower()
    if msg.cycle_time_ms is not None and msg.cycle_time_ms > 0:
        mode = "MIXED" if ("event" in st or "onwrite" in st or "ce" == st) else "PERIODIC"
        return mode, float(msg.cycle_time_ms)
    if "periodic" in st or "cyclic" in st:
        return "PERIODIC", 10.0
    return "DIRECT", None


def _dbc_sig_dict(msg: DbcMessage, sig: DbcSignal, direction: str) -> Dict[str, Any]:
    endian = "BIG_ENDIAN" if sig.byte_order == "big_endian" else "LITTLE_ENDIAN"
    if sig.length == 1:
        sig_type = "BOOLEAN"
    else:
        pref = "SINT" if sig.value_type == "signed" else "UINT"
        sig_type = (
            f"{pref}8"
            if sig.length <= 8
            else (f"{pref}16" if sig.length <= 16 else (f"{pref}32" if sig.length <= 32 else f"{pref}64"))
        )
    if sig.init_value is None:
        init_val = "0"
    elif abs(sig.init_value - round(sig.init_value)) < 1e-9:
        init_val = str(int(round(sig.init_value)))
    else:
        init_val = str(sig.init_value)
    st = (sig.send_type or msg.send_type or "").lower()
    tprop = (
        ("TRIGGERED" if any(k in st for k in ("onwrite", "onchange", "event", "triggered")) else "PENDING")
        if direction == "TX"
        else ""
    )
    return {
        "name": _sanitize_id(sig.name),
        "bit_position": int(sig.start_bit),
        "bit_size": int(sig.length),
        "endianness": endian,
        "signal_type": sig_type,
        "init_value": init_val,
        "transfer_property": tprop,
        "timeout_sec": None,
        "system_signal_ref": "",
        "_raw_sig": sig,
    }


def _parse_dbc_new_snapshot(
    dbc_path: Path,
    ecu_node: str,
    *,
    include_diag: bool,
    derive_ipdum: bool,
    has_ipdum: bool,
    channel_name: Optional[str],
) -> Tuple[Dict[str, Any], List[str]]:
    from .dbc_sync import _split_multiplex_signals

    db = DbcParser().parse_database(Path(dbc_path))
    warnings: List[str] = []
    if not ecu_node:
        warnings.append("未选择 ECU 节点（BU_），无法判断报文收发方向")

    snap = _empty_baseline(
        source_type="dbc",
        source_path=str(dbc_path),
        ecu_node=ecu_node,
        channel_name=channel_name,
    )
    for msg in db.messages:
        if msg.is_diag and not include_diag:
            continue
        is_tx = bool(ecu_node and msg.transmitter == ecu_node)
        is_rx = bool(ecu_node and any(ecu_node in sig.receivers for sig in msg.signals))
        dirs: List[str] = []
        if is_tx:
            dirs.append("TX")
        if is_rx and not is_tx:
            dirs.append("RX")
        if not dirs:
            continue

        selector_sig, _static_sigs, mux_branches = _split_multiplex_signals(msg)
        use_ipdum = bool(selector_sig is not None and derive_ipdum and has_ipdum)
        id_type = _dbc_can_id_type(msg)
        for direction in dirs:
            tx_mode, cycle_ms = _dbc_tx_mode(msg) if direction == "TX" else ("", None)
            sig_entries: Dict[str, Dict[str, Any]] = {}
            for s in msg.signals:
                sd = _dbc_sig_dict(msg, s, direction)
                sig_entries[sd["name"]] = sd
            key = _make_msg_key(direction, msg.name, int(msg.id), bool(msg.is_extended))
            snap["messages"][key] = {
                "direction": direction,
                "name": msg.name,
                "canonical_name": _canonical_base_name(msg.name),
                "can_id": int(msg.id),
                "can_id_type": id_type,
                "dlc": int(msg.dlc),
                "tx_mode": tx_mode,
                "cycle_time_ms": cycle_ms,
                "is_multiplexed": use_ipdum,
                "mux_branches": {str(k): f"m{k}" for k in mux_branches} if use_ipdum else {},
                "signals": sig_entries,
                "_raw_msg": msg,
            }
    return snap, warnings


def _parse_extract_new_snapshot(
    system_dir: Path,
    ecu_short_name: str,
    *,
    channel_name: Optional[str],
) -> Tuple[Dict[str, Any], List[str]]:
    from ...generator.rte.swc_parser import SwcSystemIndex
    from .extract_sync import _can_id_type_for, _collect_frames, _infer_com_signal_type

    snap = _empty_baseline(
        source_type="extract",
        source_path=str(system_dir),
        ecu_node=ecu_short_name,
        channel_name=channel_name,
    )
    index = SwcSystemIndex.load_directory(Path(system_dir))
    if not index:
        return snap, [f"System Extract 目录未找到可解析的 ARXML：{system_dir}"]

    frames, warnings = _collect_frames(index, ecu_short_name)
    for frame in frames:
        is_fd = bool(getattr(frame, "is_fd", False) or (frame.dlc and frame.dlc > 8))
        id_type = _can_id_type_for(frame.is_extended, is_fd=is_fd)
        for direction in [d for d in (frame.direction or "").split(",") if d]:
            sig_entries: Dict[str, Dict[str, Any]] = {}
            for sig in frame.signals:
                sname = _sanitize_id(sig.short_name or sig.system_signal_name)
                sig_entries[sname] = {
                    "name": sname,
                    "bit_position": sig.bit_position,
                    "bit_size": sig.bit_size,
                    "endianness": ("BIG_ENDIAN" if sig.byte_order == "BIG_ENDIAN" else "LITTLE_ENDIAN") if sig.byte_order else None,
                    "signal_type": _infer_com_signal_type(sname),
                    "system_signal_ref": (sig.system_signal_ref or "").strip(),
                    "system_signal_name": (sig.system_signal_name or "").strip(),
                    "_raw_sig": sig,
                }
            key = _make_msg_key(direction, frame.pdu_short_name, frame.can_id, bool(frame.is_extended))
            snap["messages"][key] = {
                "direction": direction,
                "name": frame.pdu_short_name,
                "canonical_name": _canonical_base_name(frame.pdu_short_name),
                "can_id": frame.can_id,
                "can_id_type": id_type,
                "dlc": frame.dlc,
                "is_multiplexed": False,
                "mux_branches": {},
                "signals": sig_entries,
                "_raw_frame": frame,
            }

    for grp in index.signal_groups():
        gname = _sanitize_id(grp.system_signal_group_name or grp.short_name)
        snap["signal_groups"][gname] = {
            "name": gname,
            "ipdu_name": grp.pdu_short_name,
            "canonical_ipdu": _canonical_base_name(grp.pdu_short_name),
            "member_signals": sorted({_sanitize_id(ms) for ms in grp.member_system_signal_names}),
            "_raw_group": grp,
        }
    return snap, warnings


def _strip_internal_fields(snap: Dict[str, Any]) -> Dict[str, Any]:
    """Return a clean JSON-serializable baseline copy stripping ``_*`` transient keys."""
    out = {
        "version": int(snap.get("version", 1)),
        "source_type": snap.get("source_type", "dbc"),
        "source_path": snap.get("source_path", ""),
        "ecu_node": snap.get("ecu_node", ""),
        "channel_name": snap.get("channel_name", ""),
        "updated_at": snap.get("updated_at") or datetime.now().isoformat(timespec="seconds"),
        "messages": {},
        "signal_groups": {},
    }
    for mk, mv in (snap.get("messages") or {}).items():
        clean_sigs = {}
        for sk, sv in (mv.get("signals") or {}).items():
            clean_sigs[sk] = {fk: fv for fk, fv in sv.items() if not fk.startswith("_")}
        clean_msg = {fk: fv for fk, fv in mv.items() if not fk.startswith("_") and fk != "signals"}
        clean_msg["signals"] = clean_sigs
        out["messages"][mk] = clean_msg
    for gk, gv in (snap.get("signal_groups") or {}).items():
        out["signal_groups"][gk] = {fk: fv for fk, fv in gv.items() if not fk.startswith("_")}
    return out


# ----------------------------------------------------------------------
# Seed Baseline Helpers for Standard Sync Paths
# ----------------------------------------------------------------------


def update_baseline_from_dbc_plan(project: Any, plan: DbcSyncPlan) -> None:
    """Record or update in-memory ``comm_matrix_baseline`` after ``apply_dbc_sync``."""
    if project is None or not plan.dbc_path:
        return
    svc = CommunicationWorkbenchService(project)
    has_ipdum = svc._cfg("IpduM") is not None
    existing = copy.deepcopy(load_comm_matrix_baseline(project) or _empty_baseline(
        source_type="dbc",
        source_path=str(plan.dbc_path),
        ecu_node=plan.ecu_node,
        channel_name=plan.channel_name,
    ))
    existing["source_type"] = "dbc"
    existing["source_path"] = str(plan.dbc_path)
    existing["ecu_node"] = plan.ecu_node
    existing["channel_name"] = plan.channel_name or ""
    existing["updated_at"] = datetime.now().isoformat(timespec="seconds")

    from .dbc_sync import _split_multiplex_signals

    for item in plan.items:
        if item.action not in ("create", "update", "unchanged") or item.message_obj is None:
            continue
        msg: DbcMessage = item.message_obj
        selector_sig, _st, mux_branches = _split_multiplex_signals(msg)
        use_ipdum = bool(item.use_ipdum or (selector_sig is not None and plan.derive_ipdum and has_ipdum))
        tx_mode, cycle_ms = _dbc_tx_mode(msg) if item.direction == "TX" else ("", None)
        sig_entries: Dict[str, Any] = {}
        for s in msg.signals:
            sd = _dbc_sig_dict(msg, s, item.direction)
            sd.pop("_raw_sig", None)
            sig_entries[sd["name"]] = sd
        mkey = _make_msg_key(item.direction, msg.name, int(msg.id), bool(msg.is_extended))
        # Remove stale key with same canonical name if ID changed on update
        canon = _canonical_base_name(msg.name)
        for old_k in list(existing["messages"]):
            om = existing["messages"][old_k]
            if old_k != mkey and om.get("direction") == item.direction and om.get("canonical_name") == canon:
                del existing["messages"][old_k]
        existing["messages"][mkey] = {
            "direction": item.direction,
            "name": msg.name,
            "canonical_name": canon,
            "can_id": int(msg.id),
            "can_id_type": _dbc_can_id_type(msg),
            "dlc": int(msg.dlc),
            "tx_mode": tx_mode,
            "cycle_time_ms": cycle_ms,
            "is_multiplexed": use_ipdum,
            "mux_branches": {str(k): f"m{k}" for k in mux_branches} if use_ipdum else {},
            "signals": sig_entries,
        }
    set_project_comm_baseline(project, existing)


def update_baseline_from_extract_plan(project: Any, plan: ExtractSyncPlan) -> None:
    """Record or update in-memory ``comm_matrix_baseline`` after ``apply_extract_sync``."""
    if project is None or not plan.system_dir:
        return
    new_snap, _ = _parse_extract_new_snapshot(
        Path(plan.system_dir),
        plan.ecu_short_name,
        channel_name=None,
    )
    clean_new = _strip_internal_fields(new_snap)
    existing = copy.deepcopy(load_comm_matrix_baseline(project) or _empty_baseline(
        source_type="extract",
        source_path=str(plan.system_dir),
        ecu_node=plan.ecu_short_name,
    ))
    existing["source_type"] = "extract"
    existing["source_path"] = str(plan.system_dir)
    existing["ecu_node"] = plan.ecu_short_name
    existing["updated_at"] = datetime.now().isoformat(timespec="seconds")
    for k, mv in clean_new["messages"].items():
        canon = mv.get("canonical_name", "")
        for old_k in list(existing["messages"]):
            om = existing["messages"][old_k]
            if old_k != k and om.get("direction") == mv.get("direction") and om.get("canonical_name") == canon:
                del existing["messages"][old_k]
        existing["messages"][k] = mv
    for gk, gv in clean_new["signal_groups"].items():
        existing["signal_groups"][gk] = gv
    set_project_comm_baseline(project, existing)


# ----------------------------------------------------------------------
# Downstream Reference Impact Scanner
# ----------------------------------------------------------------------


def _collect_downstream_impacts(
    svc: CommunicationWorkbenchService,
    *,
    com_ipdu_name: str = "",
    canif_pdu_name: str = "",
    ecuc_pdus: Sequence[str] = (),
    signal_names: Sequence[str] = (),
    own_ipdum_pathway: str = "",
) -> List[str]:
    """Return human-readable downstream impact descriptions before deleting a message or signal."""
    impacts: List[str] = []
    pdu_set = {p for p in ecuc_pdus if p}
    sig_set = {s for s in signal_names if s}

    # 1. ComGwMapping
    for gw in svc.list_com_gw_rows():
        hit_src = gw.source_signal_name in sig_set or (com_ipdu_name and gw.source_ipdu_name == com_ipdu_name)
        hit_dst = gw.dest_signal_name in sig_set or (com_ipdu_name and gw.dest_ipdu_name == com_ipdu_name)
        if hit_src or hit_dst:
            impacts.append(f"ComGwMapping:{gw.mapping_name}")

    # 2. ComSignalGroup
    matched_grps: Set[str] = set()
    for grp in svc.list_signal_group_rows():
        if (com_ipdu_name and grp.ipdu_name == com_ipdu_name) or (sig_set & set(grp.member_signals)):
            matched_grps.add(grp.group_name)
            impacts.append(f"ComSignalGroup:{grp.group_name}")

    # 3. ComIPduGroup (only explicit forward ComIPduRef/ComIPduRefs escalates ComIPduGroup itself;
    # ComIPdu's reverse ComIPduGroupRef is still collected below for ComMPnc impact checks)
    matched_ipdu_grps: Set[str] = set()
    pnc_ipdu_grps: Set[str] = set()
    com_cfg = svc._cfg("Com")
    if com_ipdu_name and com_cfg is not None:
        for cgrp in _iter_containers_by_def(com_cfg, "ComIPduGroup"):
            refs = {
                _ar_leaf(r.value_ref)
                for ref_name in ("ComIPduRef", "ComIPduRefs")
                for r in _get_all_refs(cgrp, ref_name)
                if r.value_ref
            }
            if com_ipdu_name in refs:
                matched_ipdu_grps.add(cgrp.short_name)
                pnc_ipdu_grps.add(cgrp.short_name)
                impacts.append(f"ComIPduGroup:{cgrp.short_name}")
        for ipdu_c in _iter_containers_by_def(com_cfg, "ComIPdu"):
            if ipdu_c.short_name == com_ipdu_name:
                for r in _get_all_refs(ipdu_c, "ComIPduGroupRef"):
                    gname = _ar_leaf(r.value_ref)
                    if gname:
                        pnc_ipdu_grps.add(gname)
                break

    # 4. SecOC
    for sec in svc.list_secoc_pdu_rows():
        if pdu_set & {sec.authentic_pdu_name, sec.secured_pdu_name, sec.crypto_pdu_name}:
            impacts.append(f"SecOC:{sec.name}")

    # 5. IpduM (excluding own pathway)
    for pw in svc.list_ipdum_pathway_rows():
        if own_ipdum_pathway and pw.pathway_name == own_ipdum_pathway:
            continue
        used = {pw.mux_pdu_name}
        if pw.static_part and pw.static_part.pdu_name:
            used.add(pw.static_part.pdu_name)
        for dp in pw.dynamic_parts:
            if dp.pdu_name:
                used.add(dp.pdu_name)
        if pdu_set & used:
            impacts.append(f"IpduM:{pw.pathway_name}")

    # 6. CanNm
    nm_info = svc.get_cannm_pnc_info()
    if nm_info and nm_info.pn_eira_rx_pdu_name and nm_info.pn_eira_rx_pdu_name in pdu_set:
        impacts.append(f"CanNmPnEira:{nm_info.pn_eira_rx_pdu_name}")
    for nm_ch in svc.list_cannm_channel_rows():
        used_nm = set(nm_ch.rx_pdu_names) | ({nm_ch.tx_pdu_name} if nm_ch.tx_pdu_name else set())
        if pdu_set & used_nm:
            impacts.append(f"CanNm:{nm_ch.channel_name}")

    # 7. ComMPnc
    for pnc in svc.list_comm_pnc_rows():
        if (sig_set & set(pnc.com_signal_names)) or (pnc_ipdu_grps & set(pnc.ipdu_group_names)):
            impacts.append(f"ComMPnc:{pnc.pnc_name}")

    # 8. SWC / RTE data mappings
    if sig_set:
        for sr in svc.list_signal_rows():
            if sr.signal_name in sig_set and sr.swc_port:
                impacts.append(f"SWC:{sr.swc_port}")

    return sorted(set(impacts))


# ----------------------------------------------------------------------
# Three-Way Matching & Planning
# ----------------------------------------------------------------------


def _match_entries(
    source_msgs: Dict[str, Dict[str, Any]],
    target_msgs: Dict[str, Dict[str, Any]],
) -> Dict[str, str]:
    """Map ``source_key -> target_key`` first by ``(dir, can_id, ext)`` then by ``(dir, canonical_name)``."""
    used_targets: Set[str] = set()
    mapping: Dict[str, str] = {}

    target_by_id: Dict[Tuple[str, int, bool], List[str]] = {}
    target_by_canon: Dict[Tuple[str, str], List[str]] = {}
    for tk, tv in target_msgs.items():
        cid = tv.get("can_id")
        direction = tv.get("direction", "")
        is_ext = _is_extended(tv.get("can_id_type", ""))
        if cid is not None:
            target_by_id.setdefault((direction, int(cid), is_ext), []).append(tk)
        canon = tv.get("canonical_name") or _canonical_base_name(tv.get("name", ""))
        if canon:
            target_by_canon.setdefault((direction, canon), []).append(tk)

    # Pass 0: exact key match
    for sk in source_msgs:
        if sk in target_msgs and sk not in used_targets:
            mapping[sk] = sk
            used_targets.add(sk)

    # Pass 1: (direction, can_id, is_extended)
    for sk, sv in source_msgs.items():
        if sk in mapping:
            continue
        cid = sv.get("can_id")
        if cid is None:
            continue
        tlist = target_by_id.get((sv.get("direction", ""), int(cid), _is_extended(sv.get("can_id_type", ""))), [])
        for tk in tlist:
            if tk not in used_targets:
                mapping[sk] = tk
                used_targets.add(tk)
                break

    # Pass 2: (direction, canonical_name)
    for sk, sv in source_msgs.items():
        if sk in mapping:
            continue
        canon = sv.get("canonical_name") or _canonical_base_name(sv.get("name", ""))
        if not canon:
            continue
        for tk in target_by_canon.get((sv.get("direction", ""), canon), []):
            if tk not in used_targets:
                mapping[sk] = tk
                used_targets.add(tk)
                break

    return mapping


def _three_way_field_diff(
    field_name: str,
    field_label: str,
    base_val: Any,
    active_val: Any,
    new_val: Any,
) -> CommFieldDiff:
    b_eq_n = _field_equal(base_val, new_val)
    a_eq_b = _field_equal(active_val, base_val)
    a_eq_n = _field_equal(active_val, new_val)
    if b_eq_n and a_eq_b:
        kind = "unchanged"
    elif b_eq_n and not a_eq_b:
        kind = "local_preserved"
    elif (not b_eq_n) and a_eq_b:
        kind = "fast_forward"
    elif a_eq_n:
        # Both upstream and local already match the new value
        kind = "unchanged"
    else:
        kind = "conflict"
    return CommFieldDiff(
        field_name=field_name,
        field_label=field_label,
        base_value=base_val,
        active_value=active_val,
        new_value=new_val,
        kind=kind,
    )


def _evaluate_field_diffs(
    fields: Sequence[str],
    labels: Dict[str, str],
    base_d: Optional[Dict[str, Any]],
    active_d: Optional[Dict[str, Any]],
    new_d: Optional[Dict[str, Any]],
    *,
    has_baseline: bool,
) -> Tuple[str, str, List[CommFieldDiff]]:
    """Return ``(change_kind, default_resolution, field_diffs)``."""
    diffs: List[CommFieldDiff] = []
    for f in fields:
        nv = new_d.get(f) if new_d else None
        av = active_d.get(f) if active_d else None
        if f == "can_id" and nv is None:
            # Missing CAN ID in partial Extract skips ID diffing cleanly
            continue
        if has_baseline and base_d is not None:
            bv = base_d.get(f)
            fd = _three_way_field_diff(f, labels.get(f, f), bv, av, nv)
        else:
            # Bootstrap 2-way comparison against active
            if _field_equal(av, nv):
                fd = CommFieldDiff(f, labels.get(f, f), None, av, nv, "unchanged")
            else:
                fd = CommFieldDiff(f, labels.get(f, f), av, av, nv, "fast_forward")
        if fd.kind != "unchanged":
            diffs.append(fd)

    kinds = {d.kind for d in diffs}
    if "conflict" in kinds:
        return "conflict", "keep_local", diffs
    if "fast_forward" in kinds:
        return "update", "accept_new", diffs
    if "local_preserved" in kinds:
        return "local_preserved", "keep_local", diffs
    return "unchanged", "skip", diffs


def _resolve_active_signal_key(
    sig_name: str,
    new_sig_d: Optional[Dict[str, Any]],
    active_sigs: Dict[str, Dict[str, Any]],
    used_active: Set[str],
    parent_active_name: str,
) -> Optional[str]:
    avail = [k for k in active_sigs if k not in used_active]
    direct = _match_signal_key(sig_name, avail, parent_msg_name=parent_active_name)
    if direct is not None:
        return direct
    if new_sig_d:
        ref_leaf = _ar_leaf(new_sig_d.get("system_signal_ref")) or new_sig_d.get("system_signal_name") or ""
        if ref_leaf:
            for k in avail:
                a_leaf = _ar_leaf(active_sigs[k].get("system_signal_ref"))
                if a_leaf and a_leaf.lower() == ref_leaf.lower():
                    return k
    return None


def plan_comm_update(
    project: Any,
    source_path: Any,
    *,
    source_type: str = "auto",
    ecu_node: str = "",
    channel_name: Optional[str] = None,
    include_diag: bool = False,
    derive_ipdum: bool = True,
    baseline: Any = _UNSET,
) -> CommUpdatePlan:
    """Compute a 3-way (``Base`` vs ``Active ECUC`` vs ``New Matrix``) incremental update plan."""
    svc = CommunicationWorkbenchService(project)
    src_p = Path(source_path)
    eff_type = (source_type or "auto").strip().lower()
    if eff_type == "auto":
        eff_type = "extract" if src_p.is_dir() else "dbc"

    has_ipdum = svc._cfg("IpduM") is not None
    if eff_type == "extract":
        new_snap, warnings = _parse_extract_new_snapshot(
            src_p,
            ecu_node,
            channel_name=channel_name,
        )
    else:
        new_snap, warnings = _parse_dbc_new_snapshot(
            src_p,
            ecu_node,
            include_diag=include_diag,
            derive_ipdum=derive_ipdum,
            has_ipdum=has_ipdum,
            channel_name=channel_name,
        )

    base_raw = load_comm_matrix_baseline(project) if baseline is _UNSET else baseline
    has_baseline = isinstance(base_raw, dict)
    base_msgs: Dict[str, Dict[str, Any]] = dict((base_raw or {}).get("messages") or {}) if has_baseline else {}
    base_grps: Dict[str, Dict[str, Any]] = dict((base_raw or {}).get("signal_groups") or {}) if has_baseline else {}

    active_snap = capture_active_comm_snapshot(
        svc,
        source_type=eff_type,
        source_path=str(src_p),
        ecu_node=ecu_node,
        channel_name=channel_name,
    )
    active_msgs = active_snap["messages"]
    active_grps = active_snap["signal_groups"]
    new_msgs = new_snap["messages"]
    new_grps = new_snap["signal_groups"]

    plan = CommUpdatePlan(
        source_type=eff_type,
        source_path=str(src_p),
        ecu_node=ecu_node,
        channel_name=channel_name,
        has_baseline=has_baseline,
        baseline_source=str((base_raw or {}).get("source_path", "")) if has_baseline else "",
        baseline_timestamp=str((base_raw or {}).get("updated_at", "")) if has_baseline else "",
        derive_ipdum=derive_ipdum,
        include_diag=include_diag,
        warnings=list(warnings),
        parsed_new_baseline=_strip_internal_fields(new_snap),
    )

    msg_fields = (
        ("can_id", "can_id_type", "dlc")
        if eff_type == "extract"
        else ("can_id", "can_id_type", "dlc", "tx_mode", "cycle_time_ms", "is_multiplexed", "mux_branches")
    )
    sig_fields = (
        ("bit_position", "bit_size", "endianness", "system_signal_ref")
        if eff_type == "extract"
        else ("bit_position", "bit_size", "endianness", "signal_type", "init_value", "transfer_property")
    )

    # Build pairings across New, Active, Base
    base_to_active = _match_entries(base_msgs, active_msgs) if has_baseline else {}
    active_to_base = {ak: bk for bk, ak in base_to_active.items()}

    new_to_active = _match_entries(new_msgs, active_msgs)
    active_to_new = {ak: nk for nk, ak in new_to_active.items()}

    # If New matches Base (even though deleted locally in Active), recover Base link
    matched_new_to_base = _match_entries(new_msgs, base_msgs) if has_baseline else {}

    item_counter = 0

    def _next_id(prefix: str) -> str:
        nonlocal item_counter
        item_counter += 1
        return f"{prefix}_{item_counter}"

    # 1. Process all messages in New Matrix
    for nk, nm in new_msgs.items():
        ak = new_to_active.get(nk)
        bk = active_to_base.get(ak) if ak else matched_new_to_base.get(nk)
        bm = base_msgs.get(bk) if bk else None
        am = active_msgs.get(ak) if ak else None
        cid_hex = _can_id_hex(nm.get("can_id"), nm.get("can_id_type", ""))
        payload = nm.get("_raw_msg") if eff_type == "dbc" else nm.get("_raw_frame")

        if am is None:
            sig_cnt = len(nm.get("signals") or {})
            plan.items.append(
                CommUpdateItem(
                    item_id=_next_id("msg"),
                    entity_kind="message",
                    entity_key=nk,
                    display_name=nm["name"],
                    direction=nm["direction"],
                    can_id_hex=cid_hex,
                    change_kind="add",
                    resolution="accept_new",
                    summary=f"新增报文 ({nm['direction']} {cid_hex}, {sig_cnt} 信号)",
                    new_snapshot={k: v for k, v in nm.items() if not k.startswith("_")},
                    base_snapshot=copy.deepcopy(bm),
                    source_payload=payload,
                )
            )
            continue

        # Matched existing active message
        active_fields = [f for f in msg_fields if not (nm["direction"] == "RX" and f in ("tx_mode", "cycle_time_ms"))]
        # Ignore legacy fallback TX mode change when Extract lacks TX timing
        chg_kind, def_res, f_diffs = _evaluate_field_diffs(
            active_fields,
            _MSG_FIELD_LABELS,
            bm,
            am,
            nm,
            has_baseline=has_baseline and bm is not None,
        )
        targets = dict(am.get("_active_targets") or {})
        targets["active_key"] = ak or ""
        preserved_cnt = sum(1 for d in f_diffs if d.kind == "local_preserved")
        conflict_cnt = sum(1 for d in f_diffs if d.kind == "conflict")
        ff_cnt = sum(1 for d in f_diffs if d.kind == "fast_forward")
        if chg_kind == "conflict":
            summary = f"3-Way 冲突 ({conflict_cnt} 冲突 / {ff_cnt} 更新 / {preserved_cnt} 本地保留)"
        elif chg_kind == "update":
            summary = f"上游更新 ({ff_cnt} 项更新" + (f", {preserved_cnt} 项本地保留)" if preserved_cnt else ")")
        elif chg_kind == "local_preserved":
            summary = f"本地微调自动保留 ({preserved_cnt} 项)"
        else:
            summary = f"无变化 ({am['name']})"

        plan.items.append(
            CommUpdateItem(
                item_id=_next_id("msg"),
                entity_kind="message",
                entity_key=nk,
                display_name=nm["name"],
                direction=nm["direction"],
                can_id_hex=cid_hex,
                change_kind=chg_kind,
                resolution=def_res,
                field_diffs=f_diffs,
                summary=summary,
                existing_targets=targets,
                new_snapshot={k: v for k, v in nm.items() if not k.startswith("_")},
                base_snapshot=copy.deepcopy(bm),
                source_payload=payload,
            )
        )

        # Evaluate child signals on matched non-multiplexed messages (multiplexed pathways sync branch signals cleanly via IpduM)
        if not nm.get("is_multiplexed"):
            active_sigs = dict(am.get("signals") or {})
            base_sigs = dict((bm or {}).get("signals") or {})
            new_sigs = dict(nm.get("signals") or {})
            used_active_sigs: Set[str] = set()
            parent_com_ipdu = targets.get("com_ipdu_name", "")

            for sname, ns in new_sigs.items():
                ask = _resolve_active_signal_key(sname, ns, active_sigs, used_active_sigs, parent_com_ipdu)
                bsk = _match_signal_key(sname, base_sigs.keys(), parent_msg_name=nm["name"]) if base_sigs else None
                bs = base_sigs.get(bsk) if bsk else None
                if ask is None:
                    plan.items.append(
                        CommUpdateItem(
                            item_id=_next_id("sig"),
                            entity_kind="signal",
                            entity_key=f"{nk}::{sname}",
                            display_name=sname,
                            parent_name=nm["name"],
                            direction=nm["direction"],
                            can_id_hex=cid_hex,
                            change_kind="add",
                            resolution="accept_new",
                            summary=f"新增信号 ({ns.get('bit_position')}+{ns.get('bit_size')}b)",
                            existing_targets=targets,
                            new_snapshot={k: v for k, v in ns.items() if not k.startswith("_")},
                            source_payload=ns.get("_raw_sig"),
                        )
                    )
                    continue

                used_active_sigs.add(ask)
                asig = active_sigs[ask]
                eff_sig_fields = [f for f in sig_fields if not (nm["direction"] == "RX" and f == "transfer_property")]
                s_kind, s_res, s_diffs = _evaluate_field_diffs(
                    eff_sig_fields,
                    _SIG_FIELD_LABELS,
                    bs,
                    asig,
                    ns,
                    has_baseline=has_baseline and bs is not None,
                )
                s_pres = sum(1 for d in s_diffs if d.kind == "local_preserved")
                s_conf = sum(1 for d in s_diffs if d.kind == "conflict")
                s_ff = sum(1 for d in s_diffs if d.kind == "fast_forward")
                if s_kind == "conflict":
                    s_sum = f"信号冲突 ({s_conf} 冲突, {s_pres} 本地保留)"
                elif s_kind == "update":
                    s_sum = f"信号更新 ({s_ff} 项更新" + (f", {s_pres} 本地保留)" if s_pres else ")")
                elif s_kind == "local_preserved":
                    s_sum = f"信号本地微调保留 ({s_pres} 项)"
                else:
                    s_sum = "信号无变化"
                sig_targets = dict(targets)
                sig_targets["signal_name"] = ask
                plan.items.append(
                    CommUpdateItem(
                        item_id=_next_id("sig"),
                        entity_kind="signal",
                        entity_key=f"{nk}::{sname}",
                        display_name=sname,
                        parent_name=nm["name"],
                        direction=nm["direction"],
                        can_id_hex=cid_hex,
                        change_kind=s_kind,
                        resolution=s_res,
                        field_diffs=s_diffs,
                        summary=s_sum,
                        existing_targets=sig_targets,
                        new_snapshot={k: v for k, v in ns.items() if not k.startswith("_")},
                        base_snapshot=copy.deepcopy(bs),
                        source_payload=ns.get("_raw_sig"),
                    )
                )

            # Removed signals (present in Base & Active, absent in New)
            if has_baseline and bm is not None and base_sigs:
                for ask, asig in active_sigs.items():
                    if ask in used_active_sigs:
                        continue
                    bsk = _match_signal_key(ask, base_sigs.keys(), parent_msg_name=parent_com_ipdu)
                    if bsk is None:
                        plan.items.append(
                            CommUpdateItem(
                                item_id=_next_id("sig"),
                                entity_kind="signal",
                                entity_key=f"{nk}::LOCAL::{ask}",
                                display_name=ask,
                                parent_name=nm["name"],
                                direction=nm["direction"],
                                can_id_hex=cid_hex,
                                change_kind="local_only",
                                resolution="keep_local",
                                summary="仅本地存在（基线无记录，安全保留）",
                                existing_targets={**targets, "signal_name": ask},
                            )
                        )
                        continue
                    bs = base_sigs[bsk]
                    impacts = _collect_downstream_impacts(svc, signal_names=[ask])
                    # Also flag if locally modified compared to Base
                    _, _, local_diffs = _evaluate_field_diffs(
                        sig_fields, _SIG_FIELD_LABELS, bs, asig, bs, has_baseline=True
                    )
                    if asig.get("timeout_sec") is not None and bs.get("timeout_sec") != asig.get("timeout_sec"):
                        impacts.append(f"本地ComTimeout={asig['timeout_sec']}s")
                    is_conflict = bool(impacts or local_diffs)
                    sig_targets = dict(targets)
                    sig_targets["signal_name"] = ask
                    plan.items.append(
                        CommUpdateItem(
                            item_id=_next_id("sig"),
                            entity_kind="signal",
                            entity_key=f"{nk}::{bsk}",
                            display_name=ask,
                            parent_name=nm["name"],
                            direction=nm["direction"],
                            can_id_hex=cid_hex,
                            change_kind="delete_conflict" if is_conflict else "delete",
                            resolution="keep_local" if is_conflict else "delete",
                            impact_refs=impacts,
                            summary=(
                                f"移除信号存在影响 ({', '.join(impacts[:2]) or '本地已修改'})"
                                if is_conflict
                                else "新版已移除（无下游引用，可安全删除）"
                            ),
                            existing_targets=sig_targets,
                            base_snapshot=copy.deepcopy(bs),
                        )
                    )

    # 2. Removed / local-only messages (in Active but unmatched in New)
    for ak, am in active_msgs.items():
        if ak in active_to_new:
            continue
        targets = dict(am.get("_active_targets") or {})
        targets["active_key"] = ak
        cid_hex = _can_id_hex(am.get("can_id"), am.get("can_id_type", ""))
        bk = active_to_base.get(ak)
        if not has_baseline or bk is None:
            plan.items.append(
                CommUpdateItem(
                    item_id=_next_id("msg"),
                    entity_kind="message",
                    entity_key=ak,
                    display_name=am["name"],
                    direction=am["direction"],
                    can_id_hex=cid_hex,
                    change_kind="local_only",
                    resolution="keep_local",
                    summary="仅本地存在（保留手工/已有报文）",
                    existing_targets=targets,
                )
            )
            continue

        bm = base_msgs[bk]
        impacts = _collect_downstream_impacts(
            svc,
            com_ipdu_name=targets.get("com_ipdu_name", ""),
            canif_pdu_name=targets.get("canif_pdu_name", ""),
            ecuc_pdus=[targets.get("ecuc_lower_pdu", ""), targets.get("ecuc_upper_pdu", "")],
            signal_names=list((am.get("signals") or {}).keys()),
            own_ipdum_pathway=targets.get("ipdum_pathway", ""),
        )
        # Check local modifications on message or its signals
        eff_fields = [f for f in msg_fields if not (am["direction"] == "RX" and f in ("tx_mode", "cycle_time_ms"))]
        _, _, m_local_diffs = _evaluate_field_diffs(eff_fields, _MSG_FIELD_LABELS, bm, am, bm, has_baseline=True)
        has_local_mod = bool(m_local_diffs)
        if not has_local_mod:
            base_sigs = bm.get("signals") or {}
            act_sigs = am.get("signals") or {}
            if len(base_sigs) != len(act_sigs):
                has_local_mod = True
            else:
                for aname, asig in act_sigs.items():
                    bsk = _match_signal_key(aname, base_sigs.keys(), parent_msg_name=am["name"])
                    if bsk is None or asig.get("timeout_sec") is not None:
                        has_local_mod = True
                        break
                    _, _, sd = _evaluate_field_diffs(
                        sig_fields, _SIG_FIELD_LABELS, base_sigs[bsk], asig, base_sigs[bsk], has_baseline=True
                    )
                    if sd:
                        has_local_mod = True
                        break

        is_conflict = bool(impacts or has_local_mod)
        reason = ", ".join(impacts[:2]) if impacts else ("本地已修改" if has_local_mod else "")
        plan.items.append(
            CommUpdateItem(
                item_id=_next_id("msg"),
                entity_kind="message",
                entity_key=ak,
                display_name=am["name"],
                direction=am["direction"],
                can_id_hex=cid_hex,
                change_kind="delete_conflict" if is_conflict else "delete",
                resolution="keep_local" if is_conflict else "delete",
                impact_refs=impacts,
                summary=(
                    f"新版已移除但受影响 ({reason})" if is_conflict else "新版已移除（无下游引用，可安全级联删除）"
                ),
                existing_targets=targets,
                base_snapshot=copy.deepcopy(bm),
            )
        )

    # 3. Extract ComSignalGroups
    if eff_type == "extract":
        for gname, ng in new_grps.items():
            ag = active_grps.get(gname)
            bg = base_grps.get(gname)
            norm_ng = {"ipdu_name": _canonical_base_name(ng.get("ipdu_name", "")), "member_signals": ng["member_signals"]}
            norm_ag = {"ipdu_name": _canonical_base_name(ag.get("ipdu_name", "")), "member_signals": ag["member_signals"]} if ag else None
            norm_bg = {"ipdu_name": _canonical_base_name(bg.get("ipdu_name", "")), "member_signals": bg["member_signals"]} if bg else None
            if ag is None:
                plan.items.append(
                    CommUpdateItem(
                        item_id=_next_id("grp"),
                        entity_kind="signal_group",
                        entity_key=gname,
                        display_name=gname,
                        change_kind="add",
                        resolution="accept_new",
                        summary=f"新增信号组 ({len(ng['member_signals'])} 成员)",
                        new_snapshot={k: v for k, v in ng.items() if not k.startswith("_")},
                        source_payload=ng.get("_raw_group"),
                    )
                )
            else:
                g_kind, g_res, g_diffs = _evaluate_field_diffs(
                    ("member_signals",),
                    _GRP_FIELD_LABELS,
                    norm_bg,
                    norm_ag,
                    norm_ng,
                    has_baseline=has_baseline and norm_bg is not None,
                )
                plan.items.append(
                    CommUpdateItem(
                        item_id=_next_id("grp"),
                        entity_kind="signal_group",
                        entity_key=gname,
                        display_name=gname,
                        change_kind=g_kind,
                        resolution=g_res,
                        field_diffs=g_diffs,
                        summary="信号组成员变更" if g_diffs else "信号组无变化",
                        existing_targets={"group_name": gname},
                        new_snapshot={k: v for k, v in ng.items() if not k.startswith("_")},
                        base_snapshot=copy.deepcopy(bg),
                        source_payload=ng.get("_raw_group"),
                    )
                )

    return plan


# ----------------------------------------------------------------------
# Safe Cascade Deletion & Selective Apply
# ----------------------------------------------------------------------


def _is_ecuc_pdu_referenced(project: Any, pdu_name: str) -> bool:
    """Return True if any non-EcuC container in the project still references ``pdu_name``."""
    managers = getattr(project, "module_managers", {}) or {}
    for mod_name, mgr in managers.items():
        if mod_name == "EcuC":
            continue
        cfg = getattr(mgr, "configuration", None)
        if cfg is None:
            continue
        stack = list(getattr(cfg, "containers", []) or [])
        while stack:
            cur = stack.pop()
            for r in (getattr(cur, "reference_values", {}) or {}).values():
                if _ar_leaf(getattr(r, "value_ref", None)) == pdu_name:
                    return True
            for rlist in (getattr(cur, "multi_reference_values", {}) or {}).values():
                for r in rlist or ():
                    if _ar_leaf(getattr(r, "value_ref", None)) == pdu_name:
                        return True
            stack.extend(getattr(cur, "sub_containers", []) or [])
    return False


def _remove_container_from_parent(cfg_root: Any, target: EcucContainerValue) -> bool:
    top = getattr(cfg_root, "containers", None)
    if isinstance(top, list) and target in top:
        cfg_root.remove_container(target)
        return True
    stack = list(top or [])
    while stack:
        cur = stack.pop()
        subs = getattr(cur, "sub_containers", []) or []
        if target in subs:
            cur.remove_sub_container(target)
            return True
        stack.extend(subs)
    return False


def _delete_signal_safely(svc: CommunicationWorkbenchService, com_ipdu_name: str, sig_name: str) -> None:
    com_cfg = svc._cfg("Com")
    if com_cfg is None:
        return
    ipdus = list(_iter_containers_by_def(com_cfg, "ComIPdu"))
    sig_c = next((c for c in _iter_containers_by_def(com_cfg, "ComSignal") if c.short_name == sig_name), None)
    target_ipdu = next((c for c in ipdus if c.short_name == com_ipdu_name), None)

    if target_ipdu is not None:
        svc._check_editable("Com", target_ipdu, "ComIPduSignalRef")
    still_used_elsewhere = any(
        any(_ar_leaf(r.value_ref) == sig_name for r in _get_all_refs(ip, "ComIPduSignalRef"))
        for ip in ipdus
        if ip is not target_ipdu
    )
    if sig_c is not None and not still_used_elsewhere:
        parent = getattr(sig_c, "parent", None) or com_cfg
        svc._check_editable("Com", parent, None)

    if target_ipdu is not None:
        if "ComIPduSignalRef" in target_ipdu.reference_values:
            if _ar_leaf(target_ipdu.reference_values["ComIPduSignalRef"].value_ref) == sig_name:
                del target_ipdu.reference_values["ComIPduSignalRef"]
        if "ComIPduSignalRef" in target_ipdu.multi_reference_values:
            kept = [r for r in target_ipdu.multi_reference_values["ComIPduSignalRef"] if _ar_leaf(r.value_ref) != sig_name]
            if kept:
                for idx, r in enumerate(kept):
                    r.index = idx
                target_ipdu.multi_reference_values["ComIPduSignalRef"] = kept
            else:
                del target_ipdu.multi_reference_values["ComIPduSignalRef"]
        svc._mark_modified("Com")

    if sig_c is not None and not still_used_elsewhere:
        _remove_container_from_parent(com_cfg, sig_c)
        svc._mark_modified("Com")


def _delete_message_safely(svc: CommunicationWorkbenchService, item: CommUpdateItem) -> None:
    """Safely cascade-delete a message after verifying writability of all target containers."""
    targets = item.existing_targets
    com_ipdu_name = targets.get("com_ipdu_name", "")
    canif_pdu_name = targets.get("canif_pdu_name", "")
    pdur_path_name = targets.get("pdur_path_name", "")
    ipdum_pathway = targets.get("ipdum_pathway", "")
    ecuc_candidates: List[str] = []
    for k in ("ecuc_lower_pdu", "ecuc_upper_pdu"):
        v = targets.get(k, "")
        if v and v not in ecuc_candidates:
            ecuc_candidates.append(v)

    com_cfg = svc._cfg("Com")
    pdur_cfg = svc._cfg("PduR")
    canif_cfg = svc._cfg("CanIf")
    ipdum_cfg = svc._cfg("IpduM")
    ecuc_cfg = svc._cfg("EcuC")

    # Collect containers to remove
    com_ipdus = list(_iter_containers_by_def(com_cfg, "ComIPdu")) if com_cfg else []
    com_c = next((c for c in com_ipdus if c.short_name == com_ipdu_name), None)
    sigs_to_delete: List[EcucContainerValue] = []
    if com_c is not None and com_cfg is not None:
        other_refs: Set[str] = set()
        for other in com_ipdus:
            if other is com_c:
                continue
            other_refs.update(_ar_leaf(r.value_ref) for r in _get_all_refs(other, "ComIPduSignalRef") if r.value_ref)
        sig_by_name = {c.short_name: c for c in _iter_containers_by_def(com_cfg, "ComSignal")}
        for r in _get_all_refs(com_c, "ComIPduSignalRef"):
            sn = _ar_leaf(r.value_ref)
            if sn and sn not in other_refs and sn in sig_by_name:
                sigs_to_delete.append(sig_by_name[sn])
        up_leaf = _ref_leaf(com_c, "ComPduIdRef")
        if up_leaf and up_leaf not in ecuc_candidates:
            ecuc_candidates.append(up_leaf)

    pdur_paths_to_del: List[EcucContainerValue] = []
    if pdur_cfg is not None:
        p_set = set(ecuc_candidates)
        for rp in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath"):
            if pdur_path_name and rp.short_name == pdur_path_name:
                pdur_paths_to_del.append(rp)
                continue
            refs = {
                _ar_leaf(r.value_ref)
                for sub in getattr(rp, "sub_containers", []) or []
                for pname_r in ("PduRSrcPduRef", "PduRDestPduRef")
                for r in _get_all_refs(sub, pname_r)
                if r.value_ref
            }
            if p_set and (refs & p_set):
                pdur_paths_to_del.append(rp)

    canif_c: Optional[EcucContainerValue] = None
    if canif_cfg is not None and canif_pdu_name:
        for def_leaf in ("CanIfTxPduCfg", "CanIfRxPduCfg"):
            canif_c = next((c for c in _iter_containers_by_def(canif_cfg, def_leaf) if c.short_name == canif_pdu_name), None)
            if canif_c is not None:
                break

    ipdum_c: Optional[EcucContainerValue] = None
    if ipdum_cfg is not None and ipdum_pathway:
        for def_leaf in ("IpduMTxPathway", "IpduMRxPathway"):
            ipdum_c = next((c for c in _iter_containers_by_def(ipdum_cfg, def_leaf) if c.short_name == ipdum_pathway), None)
            if ipdum_c is not None:
                break

    # Pre-check writability BEFORE mutating any module so PreLockedError is atomic per message
    if com_c is not None and com_cfg is not None:
        svc._check_editable("Com", getattr(com_c, "parent", None) or com_cfg, None)
        for sc in sigs_to_delete:
            svc._check_editable("Com", getattr(sc, "parent", None) or com_cfg, None)
    for rp in pdur_paths_to_del:
        svc._check_editable("PduR", getattr(rp, "parent", None) or pdur_cfg, None)
    if canif_c is not None:
        svc._check_editable("CanIf", getattr(canif_c, "parent", None) or canif_cfg, None)
    if ipdum_c is not None:
        svc._check_editable("IpduM", getattr(ipdum_c, "parent", None) or ipdum_cfg, None)

    ecuc_pdus = {c.short_name: c for c in _iter_containers_by_def(ecuc_cfg, "Pdu")} if ecuc_cfg else {}
    for pname in ecuc_candidates:
        pc = ecuc_pdus.get(pname)
        if pc is not None:
            svc._check_editable("EcuC", getattr(pc, "parent", None) or ecuc_cfg, None)

    # Apply deletions top-down
    if com_c is not None and com_cfg is not None:
        for sc in sigs_to_delete:
            _remove_container_from_parent(com_cfg, sc)
        _remove_container_from_parent(com_cfg, com_c)
        svc._mark_modified("Com")

    if pdur_cfg is not None:
        for rp in pdur_paths_to_del:
            _remove_container_from_parent(pdur_cfg, rp)
        if pdur_paths_to_del:
            svc._mark_modified("PduR")

    if canif_c is not None and canif_cfg is not None:
        _remove_container_from_parent(canif_cfg, canif_c)
        svc._mark_modified("CanIf")

    if ipdum_c is not None and ipdum_cfg is not None:
        _remove_container_from_parent(ipdum_cfg, ipdum_c)
        svc._mark_modified("IpduM")

    # Delete EcuC PDUs ONLY if zero remaining refs exist anywhere in the project
    if ecuc_cfg is not None:
        removed_ecuc = False
        for pname in ecuc_candidates:
            pc = ecuc_pdus.get(pname)
            if pc is not None and not _is_ecuc_pdu_referenced(svc.project, pname):
                _remove_container_from_parent(ecuc_cfg, pc)
                removed_ecuc = True
        if removed_ecuc:
            svc._mark_modified("EcuC")


def apply_comm_update(
    project: Any,
    plan: CommUpdatePlan,
    *,
    resolutions: Optional[Dict[str, str]] = None,
) -> CommUpdateResult:
    """Apply user-approved 3-way decisions from ``plan`` cleanly across modules and update baseline."""
    from .dbc_sync import apply_dbc_sync
    from .extract_sync import apply_extract_sync

    svc = CommunicationWorkbenchService(project)
    res = CommUpdateResult()
    overrides = resolutions or {}

    def _effective_res(item: CommUpdateItem) -> str:
        return overrides.get(item.item_id, item.resolution)

    base = copy.deepcopy(
        load_comm_matrix_baseline(project)
        or _empty_baseline(
            source_type=plan.source_type,
            source_path=plan.source_path,
            ecu_node=plan.ecu_node,
            channel_name=plan.channel_name,
        )
    )
    base["source_type"] = plan.source_type
    base["source_path"] = plan.source_path
    base["ecu_node"] = plan.ecu_node
    base["channel_name"] = plan.channel_name or ""
    base["updated_at"] = datetime.now().isoformat(timespec="seconds")

    did_mutate = False
    baseline_changed = False
    new_baseline_msgs = (plan.parsed_new_baseline or {}).get("messages") or {}
    new_baseline_grps = (plan.parsed_new_baseline or {}).get("signal_groups") or {}

    # 1. Messages first (adds, updates, conflicts, deletes)
    msg_items = [it for it in plan.items if it.entity_kind == "message"]
    sig_items = [it for it in plan.items if it.entity_kind == "signal"]
    grp_items = [it for it in plan.items if it.entity_kind == "signal_group"]

    sigs_by_parent_key: Dict[str, List[CommUpdateItem]] = {}
    for si in sig_items:
        pkey = si.entity_key.split("::", 1)[0]
        sigs_by_parent_key.setdefault(pkey, []).append(si)

    for it in msg_items:
        choice = _effective_res(it)
        it.resolution = choice
        preserved_in_msg = sum(1 for d in it.field_diffs if d.kind == "local_preserved")

        if it.change_kind == "add":
            if choice == "accept_new" and it.source_payload is not None:
                try:
                    if plan.source_type == "dbc":
                        sync_item = DbcSyncItem(
                            action="create",
                            module_name="+".join(m for m in ("EcuC", "CanIf", "PduR", "Com") if svc._cfg(m) is not None),
                            direction=it.direction,
                            category="COM",
                            message_name=it.display_name,
                            can_id=it.new_snapshot.get("can_id") if it.new_snapshot else None,
                            can_id_hex=it.can_id_hex,
                            is_extended=_is_extended((it.new_snapshot or {}).get("can_id_type", "")),
                            dlc=int((it.new_snapshot or {}).get("dlc") or 8),
                            cycle_time_ms=(it.new_snapshot or {}).get("cycle_time_ms"),
                            signal_count=len((it.new_snapshot or {}).get("signals") or {}),
                            target_summary=it.summary,
                            is_multiplexed=bool((it.new_snapshot or {}).get("is_multiplexed")),
                            use_ipdum=bool((it.new_snapshot or {}).get("is_multiplexed")),
                            message_obj=it.source_payload,
                        )
                        sub_plan = DbcSyncPlan(
                            dbc_path=Path(plan.source_path),
                            db_name=Path(plan.source_path).stem,
                            ecu_node=plan.ecu_node,
                            channel_name=plan.channel_name,
                            include_diag=plan.include_diag,
                            update_existing=True,
                            derive_ipdum=plan.derive_ipdum,
                            items=[sync_item],
                        )
                        sub_res = apply_dbc_sync(project, sub_plan)
                        if sub_res.skipped_locked:
                            res.skipped_locked.extend(sub_res.skipped_locked)
                            continue
                    else:
                        ext_item = ExtractSyncItem(
                            action="create",
                            direction=it.direction,
                            pdu_short_name=it.display_name,
                            can_id=(it.new_snapshot or {}).get("can_id"),
                            can_id_hex=it.can_id_hex,
                            is_extended=_is_extended((it.new_snapshot or {}).get("can_id_type", "")),
                            dlc=int((it.new_snapshot or {}).get("dlc") or 8),
                            signal_count=len((it.new_snapshot or {}).get("signals") or {}),
                            frame_obj=it.source_payload,
                        )
                        sub_plan = ExtractSyncPlan(
                            system_dir=plan.source_path,
                            ecu_short_name=plan.ecu_node,
                            items=[ext_item],
                        )
                        sub_res = apply_extract_sync(project, sub_plan)
                        if sub_res.skipped_locked:
                            res.skipped_locked.extend(sub_res.skipped_locked)
                            continue
                    res.added_messages += 1
                    did_mutate = True
                    res.audit_log.append(f"[ADD] 报文 {it.display_name} ({it.direction} {it.can_id_hex})")
                    if it.entity_key in new_baseline_msgs:
                        base["messages"][it.entity_key] = copy.deepcopy(new_baseline_msgs[it.entity_key])
                        baseline_changed = True
                except PreLockedError as exc:
                    res.skipped_locked.append(f"报文 {it.display_name}: {exc}")
                except Exception as exc:
                    res.failed.append(f"新增报文 {it.display_name} 失败: {exc}")
            continue

        if it.change_kind in ("delete", "delete_conflict"):
            if choice == "delete":
                try:
                    _delete_message_safely(svc, it)
                    res.deleted_messages += 1
                    did_mutate = True
                    res.audit_log.append(f"[DELETE] 级联删除报文 {it.display_name} ({it.direction} {it.can_id_hex})")
                    base["messages"].pop(it.entity_key, None)
                    for k in list(base["messages"]):
                        bm = base["messages"][k]
                        if bm.get("direction") == it.direction and bm.get("canonical_name") == _canonical_base_name(it.display_name):
                            del base["messages"][k]
                    baseline_changed = True
                except PreLockedError as exc:
                    res.skipped_locked.append(f"删除报文 {it.display_name}: {exc}")
                except Exception as exc:
                    res.failed.append(f"删除报文 {it.display_name} 失败: {exc}")
            elif choice == "keep_local":
                res.preserved_local_fields += 1
                res.audit_log.append(f"[KEEP] 保留被移除报文 {it.display_name}")
                if base["messages"].pop(it.entity_key, None) is not None:
                    baseline_changed = True
                for k in list(base["messages"]):
                    bm = base["messages"][k]
                    if bm.get("direction") == it.direction and bm.get("canonical_name") == _canonical_base_name(it.display_name):
                        del base["messages"][k]
                        baseline_changed = True
            continue

        if it.change_kind == "local_only":
            continue

        # Existing matched message (unchanged / local_preserved / update / conflict)
        res.preserved_local_fields += preserved_in_msg
        child_sigs = sigs_by_parent_key.get(it.entity_key, [])
        canif_name = it.existing_targets.get("canif_pdu_name", "")
        com_name = it.existing_targets.get("com_ipdu_name", "")

        if choice == "accept_new" and it.field_diffs:
            try:
                apply_fields = {d.field_name: d.new_value for d in it.field_diffs if d.kind in ("fast_forward", "conflict")}
                if apply_fields:
                    kwargs: Dict[str, Any] = {}
                    if "can_id" in apply_fields:
                        kwargs["can_id"] = apply_fields["can_id"]
                    if "can_id_type" in apply_fields:
                        kwargs["can_id_type"] = apply_fields["can_id_type"]
                    if "dlc" in apply_fields:
                        kwargs["dlc"] = int(apply_fields["dlc"])
                    if "tx_mode" in apply_fields:
                        kwargs["tx_mode"] = apply_fields["tx_mode"]
                    if "cycle_time_ms" in apply_fields:
                        kwargs["cycle_time_ms"] = apply_fields["cycle_time_ms"]
                    if kwargs:
                        svc.update_message_properties(canif_name or None, com_name or None, **kwargs)
                    if it.new_snapshot and it.new_snapshot.get("is_multiplexed") and plan.source_type == "dbc" and it.source_payload is not None and (
                        "is_multiplexed" in apply_fields or "mux_branches" in apply_fields
                    ):
                        sync_item = DbcSyncItem(
                            action="update",
                            module_name="CanIf+IpduM+Com",
                            direction=it.direction,
                            category="COM",
                            message_name=it.display_name,
                            can_id=it.new_snapshot.get("can_id"),
                            can_id_hex=it.can_id_hex,
                            is_extended=_is_extended(it.new_snapshot.get("can_id_type", "")),
                            dlc=int(it.new_snapshot.get("dlc") or 8),
                            cycle_time_ms=(it.new_snapshot or {}).get("cycle_time_ms"),
                            signal_count=len((it.new_snapshot or {}).get("signals") or {}),
                            target_summary=it.summary,
                            existing_canif_pdu=canif_name,
                            existing_pdur_path=it.existing_targets.get("pdur_path_name", ""),
                            existing_ecuc_lower_pdu=it.existing_targets.get("ecuc_lower_pdu", ""),
                            existing_ecuc_upper_pdu=it.existing_targets.get("ecuc_upper_pdu", ""),
                            is_multiplexed=True,
                            use_ipdum=True,
                            message_obj=it.source_payload,
                        )
                        apply_dbc_sync(
                            project,
                            DbcSyncPlan(
                                dbc_path=Path(plan.source_path),
                                db_name=Path(plan.source_path).stem,
                                ecu_node=plan.ecu_node,
                                channel_name=plan.channel_name,
                                include_diag=plan.include_diag,
                                update_existing=True,
                                derive_ipdum=plan.derive_ipdum,
                                items=[sync_item],
                            ),
                        )
                    res.updated_messages += 1
                    did_mutate = True
                    res.audit_log.append(
                        f"[UPDATE] 报文 {it.display_name}: {', '.join(d.field_label for d in it.field_diffs if d.kind in ('fast_forward', 'conflict'))}"
                    )
            except PreLockedError as exc:
                res.skipped_locked.append(f"更新报文 {it.display_name}: {exc}")
                continue
            except Exception as exc:
                res.failed.append(f"更新报文 {it.display_name} 失败: {exc}")
                continue
        elif choice == "keep_local":
            res.preserved_local_fields += sum(1 for d in it.field_diffs if d.kind == "conflict")
            if it.field_diffs:
                res.audit_log.append(f"[KEEP] 报文 {it.display_name} 保留本地值")

        # Update child signals cleanly
        com_cfg = svc._cfg("Com")
        com_c = next((c for c in _iter_containers_by_def(com_cfg, "ComIPdu") if c.short_name == com_name), None) if com_cfg and com_name else None
        for si in child_sigs:
            s_choice = _effective_res(si)
            si.resolution = s_choice
            res.preserved_local_fields += sum(1 for d in si.field_diffs if d.kind == "local_preserved")

            if si.change_kind == "add":
                if s_choice == "accept_new" and com_c is not None and si.new_snapshot is not None:
                    sig_c = None
                    com_root = None
                    try:
                        base_com = svc._module_base_def("Com")
                        com_configs = _iter_containers_by_def(com_cfg, "ComConfig")
                        if not com_configs:
                            raise ValueError("Com 模块缺少 ComConfig 容器")
                        com_root = com_configs[0]
                        existing_names = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComSignal")}
                        sig_name = si.display_name
                        if sig_name in existing_names:
                            candidate_base = f"{sig_name}_{com_name}"
                            sig_name = candidate_base
                            suffix_idx = 2
                            while sig_name in existing_names:
                                sig_name = f"{candidate_base}_{suffix_idx}"
                                suffix_idx += 1
                        svc._check_editable("Com", com_root, None)
                        svc._check_editable("Com", com_c, "ComIPduSignalRef")
                        sig_c = EcucContainerValue(
                            short_name=sig_name,
                            definition_ref=f"{base_com}/ComConfig/ComSignal",
                            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                        )
                        com_root.add_sub_container(sig_c)
                        ns = si.new_snapshot
                        if ns.get("bit_position") is not None:
                            svc._set_param("Com", sig_c, "ComBitPosition", int(ns["bit_position"]), "ECUC-INTEGER-PARAM-DEF")
                        if ns.get("bit_size") is not None:
                            svc._set_param("Com", sig_c, "ComBitSize", int(ns["bit_size"]), "ECUC-INTEGER-PARAM-DEF")
                        if ns.get("endianness"):
                            svc._set_param("Com", sig_c, "ComSignalEndianness", ns["endianness"], "ECUC-ENUMERATION-PARAM-DEF")
                        if ns.get("signal_type"):
                            svc._set_param("Com", sig_c, "ComSignalType", ns["signal_type"], "ECUC-ENUMERATION-PARAM-DEF")
                        if plan.source_type == "dbc":
                            svc._set_param("Com", sig_c, "ComSignalInitValue", str(ns.get("init_value", "0")), "ECUC-STRING-PARAM-DEF")
                            if si.direction == "TX" and ns.get("transfer_property"):
                                svc._set_param("Com", sig_c, "ComTransferProperty", ns["transfer_property"], "ECUC-ENUMERATION-PARAM-DEF")
                        if ns.get("system_signal_ref"):
                            svc._set_ref(
                                "Com",
                                sig_c,
                                "ComSystemTemplateSystemSignalRef",
                                ns["system_signal_ref"],
                                dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                                value_ref_dest="SYSTEM-SIGNAL",
                            )
                        svc._append_ref("Com", com_c, "ComIPduSignalRef", svc._container_ref_path("Com", sig_c))
                        res.added_signals += 1
                        did_mutate = True
                        res.audit_log.append(f"[ADD] 信号 {si.parent_name}.{sig_name}")
                    except PreLockedError as exc:
                        if com_root is not None and sig_c is not None and sig_c in com_root.sub_containers:
                            com_root.sub_containers.remove(sig_c)
                        res.skipped_locked.append(f"新增信号 {si.parent_name}.{si.display_name}: {exc}")
                    except Exception as exc:
                        if com_root is not None and sig_c is not None and sig_c in com_root.sub_containers:
                            com_root.sub_containers.remove(sig_c)
                        res.failed.append(f"新增信号 {si.display_name} 失败: {exc}")
                continue

            if si.change_kind in ("delete", "delete_conflict"):
                if s_choice == "delete":
                    try:
                        _delete_signal_safely(svc, com_name, si.existing_targets.get("signal_name", si.display_name))
                        res.deleted_signals += 1
                        did_mutate = True
                        res.audit_log.append(f"[DELETE] 信号 {si.parent_name}.{si.display_name}")
                    except PreLockedError as exc:
                        res.skipped_locked.append(f"删除信号 {si.parent_name}.{si.display_name}: {exc}")
                    except Exception as exc:
                        res.failed.append(f"删除信号 {si.display_name} 失败: {exc}")
                elif s_choice == "keep_local":
                    res.preserved_local_fields += 1
                continue

            if si.change_kind == "local_only":
                continue

            if s_choice == "accept_new" and si.field_diffs:
                sig_name = si.existing_targets.get("signal_name", si.display_name)
                try:
                    apply_fields = {d.field_name: d.new_value for d in si.field_diffs if d.kind in ("fast_forward", "conflict")}
                    if apply_fields:
                        sig_kwargs: Dict[str, Any] = {}
                        for f in ("bit_position", "bit_size", "endianness", "signal_type", "init_value", "transfer_property"):
                            if f in apply_fields and apply_fields[f] is not None:
                                sig_kwargs[f] = apply_fields[f]
                        if sig_kwargs:
                            svc.update_signal_properties(sig_name, **sig_kwargs)
                        if "system_signal_ref" in apply_fields and com_cfg is not None:
                            sc = next((c for c in _iter_containers_by_def(com_cfg, "ComSignal") if c.short_name == sig_name), None)
                            if sc is not None and apply_fields["system_signal_ref"]:
                                svc._set_ref(
                                    "Com",
                                    sc,
                                    "ComSystemTemplateSystemSignalRef",
                                    str(apply_fields["system_signal_ref"]),
                                    dest_type="ECUC-FOREIGN-REFERENCE-DEF",
                                    value_ref_dest="SYSTEM-SIGNAL",
                                )
                        res.updated_signals += 1
                        did_mutate = True
                        res.audit_log.append(
                            f"[UPDATE] 信号 {si.parent_name}.{sig_name}: {', '.join(d.field_label for d in si.field_diffs if d.kind in ('fast_forward', 'conflict'))}"
                        )
                except PreLockedError as exc:
                    res.skipped_locked.append(f"更新信号 {si.parent_name}.{si.display_name}: {exc}")
                except Exception as exc:
                    res.failed.append(f"更新信号 {si.display_name} 失败: {exc}")
            elif s_choice == "keep_local":
                res.preserved_local_fields += sum(1 for d in si.field_diffs if d.kind == "conflict")

        # Update baseline entry cleanly when message resolution wasn't explicitly skipped
        if choice != "skip" and it.entity_key in new_baseline_msgs:
            # Remove prior baseline entry under old ID/canonical key
            canon = new_baseline_msgs[it.entity_key].get("canonical_name", "")
            for old_k in list(base["messages"]):
                om = base["messages"][old_k]
                if old_k != it.entity_key and om.get("direction") == it.direction and om.get("canonical_name") == canon:
                    del base["messages"][old_k]
            base["messages"][it.entity_key] = copy.deepcopy(new_baseline_msgs[it.entity_key])
            baseline_changed = True

    # 2. Extract signal groups
    for gi in grp_items:
        g_choice = _effective_res(gi)
        gi.resolution = g_choice
        if gi.change_kind in ("add", "update", "conflict") and g_choice == "accept_new":
            try:
                ng = gi.new_snapshot or {}
                grp = svc.create_signal_group(gi.display_name, ipdu_name=ng.get("ipdu_name", ""))
                existing_members = {_ar_leaf(r.value_ref) for r in _get_all_refs(grp, "ComSignalRefs") if r.value_ref}
                for mname in ng.get("member_signals", []):
                    if mname not in existing_members:
                        try:
                            svc.assign_signal_to_group(gi.display_name, mname)
                        except ValueError as exc:
                            logger.debug("Skipping signal group member '%s' for '%s': %s", mname, gi.display_name, exc)
                res.updated_signal_groups += 1
                did_mutate = True
                res.audit_log.append(f"[SIG_GRP] 同步信号组 {gi.display_name}")
            except PreLockedError as exc:
                res.skipped_locked.append(f"信号组 {gi.display_name}: {exc}")
            except Exception as exc:
                res.failed.append(f"信号组 {gi.display_name} 失败: {exc}")
        if g_choice != "skip" and gi.entity_key in new_baseline_grps:
            base["signal_groups"][gi.entity_key] = copy.deepcopy(new_baseline_grps[gi.entity_key])
            baseline_changed = True

    if did_mutate:
        svc.recompute_handle_ids()
        svc._refresh_project_references()

    if did_mutate or baseline_changed:
        set_project_comm_baseline(project, base)
    return res


# ----------------------------------------------------------------------
# Audit Report Formatter
# ----------------------------------------------------------------------


def format_update_audit_report(
    plan: CommUpdatePlan,
    result: Optional[CommUpdateResult] = None,
) -> str:
    """Format a structured Markdown audit report for a 3-way communication update plan/result."""
    lines: List[str] = [
        "# 通信矩阵增量 Update 审计报告",
        "",
        f"- **输入源类型**：`{plan.source_type}`",
        f"- **输入路径**：`{plan.source_path}`",
        f"- **ECU 节点**：`{plan.ecu_node or '-'}`",
        f"- **历史基线状态**：{'已加载（' + (plan.baseline_timestamp or '未记录时间') + '）' if plan.has_baseline else '无历史基线（首次 2-Way 引导模式）'}",
        "",
        "## 变更汇总",
    ]
    counts: Dict[str, int] = {}
    for it in plan.items:
        counts[it.change_kind] = counts.get(it.change_kind, 0) + 1
    lines.extend([
        f"- 新增 (`add`)：{counts.get('add', 0)}",
        f"- 上游快进 (`update`)：{counts.get('update', 0)}",
        f"- 本地保留 (`local_preserved`)：{counts.get('local_preserved', 0)}",
        f"- 三方冲突 (`conflict`)：{counts.get('conflict', 0)}",
        f"- 拟删除 (`delete`)：{counts.get('delete', 0)}",
        f"- 受影响删除冲突 (`delete_conflict`)：{counts.get('delete_conflict', 0)}",
        f"- 仅本地项 (`local_only`)：{counts.get('local_only', 0)}",
        "",
    ])

    if result is not None:
        lines.extend([
            "## 执行结果",
            f"- 报文：+{result.added_messages} 新增 / ~{result.updated_messages} 更新 / -{result.deleted_messages} 删除",
            f"- 信号：+{result.added_signals} 新增 / ~{result.updated_signals} 更新 / -{result.deleted_signals} 删除",
            f"- 信号组同步：{result.updated_signal_groups} | 本地微调字段保留：{result.preserved_local_fields}",
            "",
        ])

    for title, target_kinds in (
        ("三方冲突与人工裁决", ("conflict", "delete_conflict")),
        ("新增与上游快进更新", ("add", "update")),
        ("本地微调自动保留", ("local_preserved",)),
        ("移除与安全删除", ("delete",)),
    ):
        matched = [it for it in plan.items if it.change_kind in target_kinds]
        if not matched:
            continue
        lines.append(f"## {title}")
        for it in matched:
            prefix = f"{it.parent_name}." if it.parent_name else ""
            lines.append(
                f"- **[{it.change_kind} → {it.resolution}]** `{prefix}{it.display_name}` ({it.direction or '-'} {it.can_id_hex}): {it.summary}"
            )
            if it.impact_refs:
                lines.append(f"  - 下游影响：{', '.join(it.impact_refs)}")
            for d in it.field_diffs:
                lines.append(
                    f"  - `{d.field_label}` [{d.kind}]：Base=`{_format_val(d.base_value)}` | Active=`{_format_val(d.active_value)}` | New=`{_format_val(d.new_value)}`"
                )
        lines.append("")

    if result is not None and result.skipped_locked:
        lines.append("## 受 Pre 锁跳过")
        lines.extend(f"- {s}" for s in result.skipped_locked)
        lines.append("")
    if result is not None and result.failed:
        lines.append("## 执行异常")
        lines.extend(f"- {f}" for f in result.failed)
        lines.append("")

    return "\n".join(lines).strip() + "\n"
