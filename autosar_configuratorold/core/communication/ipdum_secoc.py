"""Domain logic, CRUD, PduR wiring, and diagnostics for IpduM and SecOC."""

import math
from typing import TYPE_CHECKING, Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .bit_layout import compute_signal_bits
from .models import (
    CommDiagnostic,
    IpduMGlobalConfigInfo,
    IpduMPartInfo,
    IpduMPathwayRow,
    SecOCGlobalConfigInfo,
    SecOCPduRow,
)

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService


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


def _resolve_pdu_ref(svc: "CommunicationWorkbenchService", raw_ref: str) -> str:
    txt = (raw_ref or "").strip()
    if not txt:
        return ""
    if txt.startswith("/"):
        return txt
    return svc._ref_prefix("EcuC", f"EcucPduCollection/{txt}")


def _ecuc_pdu_map(svc: "CommunicationWorkbenchService") -> Dict[str, EcucContainerValue]:
    from .service import _iter_containers_by_def

    ecuc_cfg = svc._cfg("EcuC")
    if ecuc_cfg is None:
        return {}
    return {c.short_name: c for c in _iter_containers_by_def(ecuc_cfg, "Pdu")}


def _ecuc_pdu_len(ecuc_pdus: Dict[str, EcucContainerValue], pdu_leaf: str) -> Optional[int]:
    from .service import _param_int

    c = ecuc_pdus.get(pdu_leaf)
    return _param_int(c, "PduLength") if c is not None else None


# ======================================================================
# IpduM Multiplexed PDU Management
# ======================================================================


def _find_ipdum_general(svc: "CommunicationWorkbenchService") -> Optional[EcucContainerValue]:
    from .service import _iter_containers_by_def

    cfg = svc._cfg("IpduM")
    if cfg is None:
        return None
    return next(iter(_iter_containers_by_def(cfg, "IpduMGeneral")), None)


def _ensure_ipdum_container(
    svc: "CommunicationWorkbenchService", leaf_name: str
) -> EcucContainerValue:
    from .service import _iter_containers_by_def

    cfg = svc._cfg("IpduM")
    if cfg is None:
        raise ValueError("当前工程未加载 IpduM 模块")
    existing = next(iter(_iter_containers_by_def(cfg, leaf_name)), None)
    if existing is not None:
        return existing
    svc._check_editable("IpduM", cfg, None)
    base = svc._module_base_def("IpduM")
    c = EcucContainerValue(
        short_name=leaf_name,
        definition_ref=f"{base}/{leaf_name}",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    cfg.add_container(c)
    svc._mark_modified("IpduM")
    return c


def get_ipdum_global_config(svc: "CommunicationWorkbenchService") -> Optional[IpduMGlobalConfigInfo]:
    """Return global parameters from ``IpduM/IpduMGeneral`` or ``None`` if IpduM is absent."""
    from .service import _container_path, _param_float, _param_str

    if svc._cfg("IpduM") is None:
        return None
    gen = _find_ipdum_general(svc)
    if gen is None:
        return IpduMGlobalConfigInfo(container_path="/IpduM")
    return IpduMGlobalConfigInfo(
        static_part_exists=_param_bool(gen, "IpduMStaticPartExists", False),
        header_byte_order=_param_str(gen, "IpduMHeaderByteOrder", ""),
        rx_time_base_sec=_param_float(gen, "IpduMRxTimeBase"),
        tx_time_base_sec=_param_float(gen, "IpduMTxTimeBase"),
        container_path=_container_path("IpduM", gen),
    )


def update_ipdum_global_config(
    svc: "CommunicationWorkbenchService",
    *,
    static_part_exists: Optional[bool] = None,
    header_byte_order: Optional[str] = None,
    rx_time_base_ms: Optional[float] = None,
    tx_time_base_ms: Optional[float] = None,
) -> EcucContainerValue:
    """Update ``IpduMGeneral`` parameters cleanly."""
    gen = _ensure_ipdum_container(svc, "IpduMGeneral")
    if static_part_exists is not None:
        svc._set_param("IpduM", gen, "IpduMStaticPartExists", bool(static_part_exists), "ECUC-BOOLEAN-PARAM-DEF")
    if header_byte_order is not None and header_byte_order.strip():
        svc._set_param("IpduM", gen, "IpduMHeaderByteOrder", header_byte_order.strip(), "ECUC-ENUMERATION-PARAM-DEF")
    if rx_time_base_ms is not None:
        svc._set_param(
            "IpduM", gen, "IpduMRxTimeBase", _ms_to_sec(rx_time_base_ms, "IpduMRxTimeBase"), "ECUC-FLOAT-PARAM-DEF"
        )
    if tx_time_base_ms is not None:
        svc._set_param(
            "IpduM", gen, "IpduMTxTimeBase", _ms_to_sec(tx_time_base_ms, "IpduMTxTimeBase"), "ECUC-FLOAT-PARAM-DEF"
        )
    return gen


def _read_ipdum_segments(part_c: EcucContainerValue) -> List[Tuple[int, int]]:
    from .service import _param_int

    segs: List[Tuple[int, int]] = []
    for sub in getattr(part_c, "sub_containers", []) or []:
        if _ar_leaf(sub.definition_ref) == "IpduMSegment":
            pos = _param_int(sub, "IpduMSegmentPosition")
            slen = _param_int(sub, "IpduMSegmentLength")
            segs.append((pos if pos is not None else 0, slen if slen is not None else 0))
    return segs


def _attach_ipdum_segments(
    svc: "CommunicationWorkbenchService",
    part_c: EcucContainerValue,
    segments: Sequence[Tuple[int, int]],
    part_def_path: str,
) -> None:
    part_c.sub_containers = [
        s for s in (getattr(part_c, "sub_containers", []) or [])
        if _ar_leaf(s.definition_ref) != "IpduMSegment"
    ]
    for idx, (pos, slen) in enumerate(segments):
        seg_c = EcucContainerValue(
            short_name=f"IpduMSegment_{idx}",
            definition_ref=f"{part_def_path}/IpduMSegment",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        part_c.add_sub_container(seg_c)
        svc._set_param("IpduM", seg_c, "IpduMSegmentPosition", int(pos), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("IpduM", seg_c, "IpduMSegmentLength", int(slen), "ECUC-INTEGER-PARAM-DEF")


def _pathway_host_container(pathway_c: EcucContainerValue, direction: str) -> Tuple[EcucContainerValue, EcucContainerValue]:
    """Return ``(wrapper_or_request, request_or_indication_container)`` for TX/RX pathway."""
    target_inner = "IpduMTxRequest" if direction == "TX" else "IpduMRxIndication"
    if _ar_leaf(pathway_c.definition_ref) == target_inner:
        parent = getattr(pathway_c, "parent", None) or pathway_c
        return parent, pathway_c
    inner = next(
        (s for s in getattr(pathway_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == target_inner),
        None,
    )
    return pathway_c, (inner if inner is not None else pathway_c)


def _iter_ipdum_pathways(cfg: Any) -> List[Tuple[str, EcucContainerValue, EcucContainerValue]]:
    """Return ``[(direction, outer_container, inner_req_or_ind)]``."""
    from .service import _iter_containers_by_def

    out: List[Tuple[str, EcucContainerValue, EcucContainerValue]] = []
    seen: Set[int] = set()
    for direction, outer_leaf, inner_leaf in (
        ("TX", "IpduMTxPathway", "IpduMTxRequest"),
        ("RX", "IpduMRxPathway", "IpduMRxIndication"),
    ):
        for pw in _iter_containers_by_def(cfg, outer_leaf):
            inner = next(
                (s for s in getattr(pw, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == inner_leaf),
                None,
            )
            if inner is None:
                continue
            seen.add(id(inner))
            out.append((direction, pw, inner))
        for inner in _iter_containers_by_def(cfg, inner_leaf):
            if id(inner) in seen:
                continue
            parent = getattr(inner, "parent", None)
            out.append((direction, parent if parent is not None else inner, inner))
    return out


def list_ipdum_pathway_rows(svc: "CommunicationWorkbenchService") -> List[IpduMPathwayRow]:
    """Return aggregated TX/RX IpduM multiplexing pathways with selector and part details."""
    from .service import _container_path, _param_int, _param_str, _ref_leaf, _ref_raw

    cfg = svc._cfg("IpduM")
    if cfg is None:
        return []

    ecuc_pdus = _ecuc_pdu_map(svc)
    rows: List[IpduMPathwayRow] = []

    for direction, outer_c, inner_c in _iter_ipdum_pathways(cfg):
        is_tx = direction == "TX"
        mux_ref_param = "IpduMOutgoingPduRef" if is_tx else "IpduMRxIndicationPduRef"
        mux_pdu_ref = _ref_raw(inner_c, mux_ref_param)
        mux_pdu_name = _ar_leaf(mux_pdu_ref)
        mux_len = _ecuc_pdu_len(ecuc_pdus, mux_pdu_name)

        sel_sub = next(
            (s for s in getattr(inner_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "IpduMSelectorFieldPosition"),
            None,
        )
        sel_pos = _param_int(sel_sub, "IpduMSelectorFieldPosition") if sel_sub is not None else None
        sel_len = _param_int(sel_sub, "IpduMSelectorFieldLength") if sel_sub is not None else None

        static_part: Optional[IpduMPartInfo] = None
        dynamic_parts: List[IpduMPartInfo] = []
        static_leaf = "IpduMTxStaticPart" if is_tx else "IpduMRxStaticPart"
        dyn_leaf = "IpduMTxDynamicPart" if is_tx else "IpduMRxDynamicPart"

        for sub in getattr(inner_c, "sub_containers", []) or []:
            sleaf = _ar_leaf(sub.definition_ref)
            if sleaf == static_leaf:
                p_ref = _ref_raw(sub, "IpduMTxStaticPduRef" if is_tx else "IpduMOutgoingStaticPduRef")
                static_part = IpduMPartInfo(
                    part_name=sub.short_name,
                    part_kind="STATIC",
                    pdu_name=_ar_leaf(p_ref),
                    pdu_ref=p_ref,
                    handle_id=_param_int(sub, "IpduMTxStaticHandleId") if is_tx else None,
                    segments=_read_ipdum_segments(sub),
                    container_path=_container_path("IpduM", sub),
                )
            elif sleaf == dyn_leaf:
                p_ref = _ref_raw(sub, "IpduMTxDynamicPduRef" if is_tx else "IpduMOutgoingDynamicPduRef")
                dp_leaf = _ar_leaf(p_ref)
                dyn_sel_val = (
                    _param_int(sub, "IpduMRxSelectorValue")
                    if not is_tx
                    else (
                        _tx_selector_value_for_pdu(svc, dp_leaf, sel_pos, sel_len)
                        if (sel_pos is not None and sel_len is not None)
                        else None
                    )
                )
                dynamic_parts.append(
                    IpduMPartInfo(
                        part_name=sub.short_name,
                        part_kind="DYNAMIC",
                        pdu_name=dp_leaf,
                        pdu_ref=p_ref,
                        handle_id=_param_int(sub, "IpduMTxDynamicHandleId") if is_tx else None,
                        selector_value=dyn_sel_val,
                        segments=_read_ipdum_segments(sub),
                        container_path=_container_path("IpduM", sub),
                    )
                )

        pw_name = outer_c.short_name if _ar_leaf(outer_c.definition_ref) in ("IpduMTxPathway", "IpduMRxPathway") else inner_c.short_name
        outer_path = _container_path("IpduM", outer_c)

        rows.append(
            IpduMPathwayRow(
                pathway_name=pw_name,
                direction=direction,
                mux_pdu_name=mux_pdu_name,
                mux_pdu_ref=mux_pdu_ref,
                mux_pdu_length=mux_len,
                byte_order=_param_str(inner_c, "IpduMByteOrder", "BIG_ENDIAN"),
                trigger_mode=_param_str(inner_c, "IpduMTxTriggerMode", "") if is_tx else "",
                selector_position=sel_pos,
                selector_length=sel_len,
                initial_dynamic_part=_ref_leaf(inner_c, "IpduMInitialDynamicPart") if is_tx else "",
                handle_id=_param_int(inner_c, "IpduMTxConfirmationPduId" if is_tx else "IpduMRxHandleId"),
                static_part=static_part,
                dynamic_parts=dynamic_parts,
                has_issue=False,
                container_path=outer_path,
            )
        )
    diag_paths = {d.container_path for d in collect_ipdum_diagnostics(svc)}
    for r in rows:
        inner_cand = f"{r.container_path}/{'IpduMTxRequest' if r.direction == 'TX' else 'IpduMRxIndication'}"
        if (
            r.container_path in diag_paths
            or inner_cand in diag_paths
            or any(dp.container_path in diag_paths for dp in r.dynamic_parts)
            or (r.static_part is not None and r.static_part.container_path in diag_paths)
        ):
            r.has_issue = True
    return rows


def _next_ipdum_hid(svc: "CommunicationWorkbenchService", def_leaf: str, param_name: str) -> int:
    from .service import _iter_containers_by_def, _param_int

    cfg = svc._cfg("IpduM")
    used = [v for v in (_param_int(c, param_name) for c in _iter_containers_by_def(cfg, def_leaf)) if v is not None]
    return (max(used) + 1) if used else 0


def add_ipdum_pathway(
    svc: "CommunicationWorkbenchService",
    *,
    pathway_name: str,
    direction: str,
    mux_pdu_ref: str,
    selector_position: int = 0,
    selector_length: int = 8,
    byte_order: str = "BIG_ENDIAN",
    trigger_mode: str = "DYNAMIC_PART_TRIGGER",
    static_pdu_ref: str = "",
    static_segments: Sequence[Tuple[int, int]] = (),
    dynamic_parts: Sequence[Any] = (),
) -> EcucContainerValue:
    """Create a canonical ``IpduMTxPathway`` or ``IpduMRxPathway`` under ``IpduMConfig``."""
    cfg = svc._cfg("IpduM")
    if cfg is None:
        raise ValueError("当前工程未加载 IpduM 模块")
    pathway_name = (pathway_name or "").strip()
    if not pathway_name:
        raise ValueError("IpduM 通道名不能为空")
    eff_dir = (direction or "TX").strip().upper()
    if eff_dir not in ("TX", "RX"):
        raise ValueError(f"不支持的 IpduM 方向: {direction!r}")
    if any(r.pathway_name == pathway_name for r in list_ipdum_pathway_rows(svc)):
        raise ValueError(f"IpduM 通道 '{pathway_name}' 已存在")

    ipdum_cfg_c = _ensure_ipdum_container(svc, "IpduMConfig")
    svc._check_editable("IpduM", ipdum_cfg_c, None)
    base = svc._module_base_def("IpduM")
    is_tx = eff_dir == "TX"
    pw_leaf = "IpduMTxPathway" if is_tx else "IpduMRxPathway"
    inner_leaf = "IpduMTxRequest" if is_tx else "IpduMRxIndication"
    pw_def = f"{base}/IpduMConfig/{pw_leaf}"
    inner_def = f"{pw_def}/{inner_leaf}"

    pw_c = EcucContainerValue(
        short_name=pathway_name,
        definition_ref=pw_def,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    ipdum_cfg_c.add_sub_container(pw_c)

    try:
        inner_c = EcucContainerValue(
            short_name=inner_leaf,
            definition_ref=inner_def,
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        pw_c.add_sub_container(inner_c)

        svc._set_param("IpduM", inner_c, "IpduMByteOrder", (byte_order or "BIG_ENDIAN").strip(), "ECUC-ENUMERATION-PARAM-DEF")
        hid_param = "IpduMTxConfirmationPduId" if is_tx else "IpduMRxHandleId"
        svc._set_param("IpduM", inner_c, hid_param, _next_ipdum_hid(svc, inner_leaf, hid_param), "ECUC-INTEGER-PARAM-DEF")
        if is_tx:
            svc._set_param("IpduM", inner_c, "IpduMTxTriggerMode", (trigger_mode or "DYNAMIC_PART_TRIGGER").strip(), "ECUC-ENUMERATION-PARAM-DEF")

        eff_mux_ref = _resolve_pdu_ref(svc, mux_pdu_ref)
        if eff_mux_ref:
            svc._set_ref("IpduM", inner_c, "IpduMOutgoingPduRef" if is_tx else "IpduMRxIndicationPduRef", eff_mux_ref)

        sel_c = EcucContainerValue(
            short_name="IpduMSelectorFieldPosition",
            definition_ref=f"{inner_def}/IpduMSelectorFieldPosition",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        inner_c.add_sub_container(sel_c)
        svc._set_param("IpduM", sel_c, "IpduMSelectorFieldPosition", int(selector_position), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("IpduM", sel_c, "IpduMSelectorFieldLength", int(selector_length), "ECUC-INTEGER-PARAM-DEF")

        eff_static_ref = _resolve_pdu_ref(svc, static_pdu_ref)
        if eff_static_ref:
            st_leaf = "IpduMTxStaticPart" if is_tx else "IpduMRxStaticPart"
            st_def = f"{inner_def}/{st_leaf}"
            st_c = EcucContainerValue(
                short_name=f"{pathway_name}_StaticPart",
                definition_ref=st_def,
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            inner_c.add_sub_container(st_c)
            if is_tx:
                svc._set_param("IpduM", st_c, "IpduMTxStaticHandleId", _next_ipdum_hid(svc, st_leaf, "IpduMTxStaticHandleId"), "ECUC-INTEGER-PARAM-DEF")
                svc._set_param("IpduM", st_c, "IpduMJitUpdate", False, "ECUC-BOOLEAN-PARAM-DEF")
                svc._set_param("IpduM", st_c, "IpduMTxStaticConfirmation", False, "ECUC-BOOLEAN-PARAM-DEF")
            svc._set_ref("IpduM", st_c, "IpduMTxStaticPduRef" if is_tx else "IpduMOutgoingStaticPduRef", eff_static_ref)
            if static_segments:
                _attach_ipdum_segments(svc, st_c, static_segments, st_def)

        first_dyn_c: Optional[EcucContainerValue] = None
        for idx, dp in enumerate(dynamic_parts or ()):
            if isinstance(dp, dict):
                p_name = str(dp.get("name") or f"{pathway_name}_Dyn_{idx}")
                p_ref = str(dp.get("pdu_ref") or "")
                sel_val = dp.get("selector_value")
                segs = tuple(dp.get("segments") or ())
            else:
                p_name, p_ref, sel_val, segs = dp[0], dp[1], dp[2], dp[3]
            dyn_c = _attach_ipdum_dynamic_part(
                svc,
                inner_c,
                eff_dir,
                part_name=p_name,
                pdu_ref=p_ref,
                selector_value=sel_val,
                segments=segs,
            )
            if first_dyn_c is None:
                first_dyn_c = dyn_c
        if is_tx and first_dyn_c is not None:
            svc._set_ref("IpduM", inner_c, "IpduMInitialDynamicPart", svc._container_ref_path("IpduM", first_dyn_c))
        if eff_static_ref:
            gen = _find_ipdum_general(svc)
            if gen is None or not _param_bool(gen, "IpduMStaticPartExists", False):
                update_ipdum_global_config(svc, static_part_exists=True)
    except PreLockedError:
        ipdum_cfg_c.remove_sub_container(pw_c)
        raise

    svc._mark_modified("IpduM")
    svc._refresh_project_references()
    return pw_c


def _attach_ipdum_dynamic_part(
    svc: "CommunicationWorkbenchService",
    inner_c: EcucContainerValue,
    direction: str,
    *,
    part_name: str,
    pdu_ref: str,
    selector_value: Optional[int] = None,
    segments: Sequence[Tuple[int, int]] = (),
) -> EcucContainerValue:
    is_tx = direction == "TX"
    dyn_leaf = "IpduMTxDynamicPart" if is_tx else "IpduMRxDynamicPart"
    inner_def = inner_c.definition_ref or f"{svc._module_base_def('IpduM')}/IpduMConfig/{'IpduMTxPathway/IpduMTxRequest' if is_tx else 'IpduMRxPathway/IpduMRxIndication'}"
    dyn_def = f"{inner_def}/{dyn_leaf}"

    part_name = (part_name or "").strip()
    if not part_name:
        raise ValueError("动态分支名称不能为空")
    existing = {s.short_name for s in getattr(inner_c, "sub_containers", []) or []}
    if part_name in existing:
        raise ValueError(f"动态分支 '{part_name}' 已存在")

    svc._check_editable("IpduM", inner_c, None)
    dyn_c = EcucContainerValue(
        short_name=part_name,
        definition_ref=dyn_def,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    inner_c.add_sub_container(dyn_c)
    try:
        if is_tx:
            svc._set_param("IpduM", dyn_c, "IpduMTxDynamicHandleId", _next_ipdum_hid(svc, dyn_leaf, "IpduMTxDynamicHandleId"), "ECUC-INTEGER-PARAM-DEF")
            svc._set_param("IpduM", dyn_c, "IpduMJitUpdate", False, "ECUC-BOOLEAN-PARAM-DEF")
            svc._set_param("IpduM", dyn_c, "IpduMTxDynamicConfirmation", False, "ECUC-BOOLEAN-PARAM-DEF")
        else:
            if selector_value is not None:
                svc._set_param("IpduM", dyn_c, "IpduMRxSelectorValue", int(selector_value), "ECUC-INTEGER-PARAM-DEF")

        eff_ref = _resolve_pdu_ref(svc, pdu_ref)
        if eff_ref:
            svc._set_ref("IpduM", dyn_c, "IpduMTxDynamicPduRef" if is_tx else "IpduMOutgoingDynamicPduRef", eff_ref)
        if segments:
            _attach_ipdum_segments(svc, dyn_c, segments, dyn_def)
    except PreLockedError:
        inner_c.remove_sub_container(dyn_c)
        raise
    return dyn_c


def add_ipdum_dynamic_part(
    svc: "CommunicationWorkbenchService",
    pathway_name: str,
    *,
    part_name: str,
    pdu_ref: str,
    selector_value: Optional[int] = None,
    segments: Sequence[Tuple[int, int]] = (),
) -> EcucContainerValue:
    """Append a dynamic part branch to an existing IpduM pathway."""
    cfg = svc._cfg("IpduM")
    if cfg is None:
        raise ValueError("当前工程未加载 IpduM 模块")
    found = next(
        ((d, outer, inner) for d, outer, inner in _iter_ipdum_pathways(cfg) if outer.short_name == pathway_name or inner.short_name == pathway_name),
        None,
    )
    if found is None:
        raise ValueError(f"未找到 IpduM 通道 '{pathway_name}'")
    direction, _outer, inner_c = found
    dyn_c = _attach_ipdum_dynamic_part(
        svc, inner_c, direction, part_name=part_name, pdu_ref=pdu_ref, selector_value=selector_value, segments=segments
    )
    if direction == "TX" and "IpduMInitialDynamicPart" not in inner_c.reference_values:
        svc._set_ref("IpduM", inner_c, "IpduMInitialDynamicPart", svc._container_ref_path("IpduM", dyn_c))
    svc._mark_modified("IpduM")
    svc._refresh_project_references()
    return dyn_c


def update_ipdum_pathway(
    svc: "CommunicationWorkbenchService",
    pathway_name: str,
    *,
    mux_pdu_ref: Optional[str] = None,
    selector_position: Optional[int] = None,
    selector_length: Optional[int] = None,
    byte_order: Optional[str] = None,
    trigger_mode: Optional[str] = None,
    static_pdu_ref: Optional[str] = None,
    static_segments: Optional[Sequence[Tuple[int, int]]] = None,
) -> EcucContainerValue:
    """Update properties on an existing IpduM pathway."""
    cfg = svc._cfg("IpduM")
    if cfg is None:
        raise ValueError("当前工程未加载 IpduM 模块")
    found = next(
        ((d, outer, inner) for d, outer, inner in _iter_ipdum_pathways(cfg) if outer.short_name == pathway_name or inner.short_name == pathway_name),
        None,
    )
    if found is None:
        raise ValueError(f"未找到 IpduM 通道 '{pathway_name}'")
    direction, outer_c, inner_c = found
    is_tx = direction == "TX"
    inner_def = inner_c.definition_ref or f"{svc._module_base_def('IpduM')}/IpduMConfig/{'IpduMTxPathway/IpduMTxRequest' if is_tx else 'IpduMRxPathway/IpduMRxIndication'}"

    if byte_order is not None and byte_order.strip():
        svc._set_param("IpduM", inner_c, "IpduMByteOrder", byte_order.strip(), "ECUC-ENUMERATION-PARAM-DEF")
    if is_tx and trigger_mode is not None and trigger_mode.strip():
        svc._set_param("IpduM", inner_c, "IpduMTxTriggerMode", trigger_mode.strip(), "ECUC-ENUMERATION-PARAM-DEF")
    if mux_pdu_ref is not None:
        eff_mux = _resolve_pdu_ref(svc, mux_pdu_ref)
        ref_k = "IpduMOutgoingPduRef" if is_tx else "IpduMRxIndicationPduRef"
        if eff_mux:
            svc._set_ref("IpduM", inner_c, ref_k, eff_mux)
        elif ref_k in inner_c.reference_values:
            svc._check_editable("IpduM", inner_c, ref_k)
            del inner_c.reference_values[ref_k]
            svc._mark_modified("IpduM")

    if selector_position is not None or selector_length is not None:
        sel_c = next(
            (s for s in getattr(inner_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "IpduMSelectorFieldPosition"),
            None,
        )
        if sel_c is None:
            svc._check_editable("IpduM", inner_c, None)
            sel_c = EcucContainerValue(
                short_name="IpduMSelectorFieldPosition",
                definition_ref=f"{inner_def}/IpduMSelectorFieldPosition",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            inner_c.add_sub_container(sel_c)
        if selector_position is not None:
            svc._set_param("IpduM", sel_c, "IpduMSelectorFieldPosition", int(selector_position), "ECUC-INTEGER-PARAM-DEF")
        if selector_length is not None:
            svc._set_param("IpduM", sel_c, "IpduMSelectorFieldLength", int(selector_length), "ECUC-INTEGER-PARAM-DEF")

    if static_pdu_ref is not None or static_segments is not None:
        st_leaf = "IpduMTxStaticPart" if is_tx else "IpduMRxStaticPart"
        st_def = f"{inner_def}/{st_leaf}"
        st_c = next((s for s in getattr(inner_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == st_leaf), None)
        if static_pdu_ref == "" and st_c is not None:
            svc._check_editable("IpduM", st_c, None)
            inner_c.remove_sub_container(st_c)
            svc._mark_modified("IpduM")
        elif static_pdu_ref or static_segments is not None:
            if st_c is None and static_pdu_ref:
                svc._check_editable("IpduM", inner_c, None)
                st_c = EcucContainerValue(
                    short_name=f"{pathway_name}_StaticPart",
                    definition_ref=st_def,
                    def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
                )
                inner_c.add_sub_container(st_c)
            if st_c is not None:
                if static_pdu_ref:
                    svc._set_ref("IpduM", st_c, "IpduMTxStaticPduRef" if is_tx else "IpduMOutgoingStaticPduRef", _resolve_pdu_ref(svc, static_pdu_ref))
                if static_segments is not None:
                    _attach_ipdum_segments(svc, st_c, static_segments, st_def)

    svc._refresh_project_references()
    return outer_c


def delete_ipdum_pathway(svc: "CommunicationWorkbenchService", pathway_name: str) -> bool:
    """Remove an ``IpduMTxPathway`` or ``IpduMRxPathway`` container."""
    cfg = svc._cfg("IpduM")
    if cfg is None:
        return False
    found = next(
        ((d, outer, inner) for d, outer, inner in _iter_ipdum_pathways(cfg) if outer.short_name == pathway_name or inner.short_name == pathway_name),
        None,
    )
    if found is None:
        return False
    _d, outer_c, _inner = found
    target = outer_c if getattr(outer_c, "parent", None) is not None else _inner
    parent = getattr(target, "parent", None)
    if parent is None:
        return False
    svc._check_editable("IpduM", target, None)
    parent.remove_sub_container(target)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(target)
    svc._mark_modified("IpduM")
    svc._refresh_project_references()
    return True


def collect_ipdum_pdu_names(svc: "CommunicationWorkbenchService") -> Set[str]:
    """Return every ``EcuC/Pdu`` short name referenced by any IpduM pathway part or mux PDU."""
    names: Set[str] = set()
    for row in list_ipdum_pathway_rows(svc):
        if row.mux_pdu_name:
            names.add(row.mux_pdu_name)
        if row.static_part and row.static_part.pdu_name:
            names.add(row.static_part.pdu_name)
        for dp in row.dynamic_parts:
            if dp.pdu_name:
                names.add(dp.pdu_name)
    return names


def _tx_selector_value_for_pdu(svc: "CommunicationWorkbenchService", pdu_name: str, sel_pos: int, sel_len: int) -> Optional[int]:
    """Best-effort extract TX selector ComSignal initial value for a TX dynamic branch."""
    from .service import _iter_containers_by_def, _param_int, _param_str, _ref_leaf

    com_cfg = svc._cfg("Com")
    if com_cfg is None or not pdu_name:
        return None
    pdu_candidates = {pdu_name}
    for rr in svc.list_pdur_routing_rows():
        if rr.dest_pdu_name == pdu_name and rr.src_pdu_name:
            pdu_candidates.add(rr.src_pdu_name)
    _, ipdu_sigs, _, _ = svc._collect_ipdu_signals()
    for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
        if _ref_leaf(ipdu, "ComPduIdRef") in pdu_candidates:
            for sig in ipdu_sigs.get(ipdu.short_name, []):
                if _param_int(sig, "ComBitPosition") == sel_pos and _param_int(sig, "ComBitSize") == sel_len:
                    raw_init = _param_str(sig, "ComSignalInitValue", "").strip()
                    if raw_init:
                        try:
                            return int(raw_init, 0)
                        except ValueError:
                            pass
    return None


def _collect_ipdum_diag_paths(svc: "CommunicationWorkbenchService") -> Set[str]:
    # Lightweight check used internally only if explicitly needed without recursion
    return set()


def collect_ipdum_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate IpduM pathways: selector bounds, duplicate selectors, segment overlap, refs & static flag."""
    from .service import _container_path

    cfg = svc._cfg("IpduM")
    if cfg is None:
        return []
    pathways = _iter_ipdum_pathways(cfg)
    if not pathways:
        return []

    diags: List[CommDiagnostic] = []
    ecuc_pdus = _ecuc_pdu_map(svc)
    ginfo = get_ipdum_global_config(svc)
    has_static = False

    for direction, outer_c, inner_c in pathways:
        is_tx = direction == "TX"
        inner_path = _container_path("IpduM", inner_c)
        pw_name = outer_c.short_name
        from .service import _param_int, _param_str, _ref_leaf

        mux_pdu_name = _ref_leaf(inner_c, "IpduMOutgoingPduRef" if is_tx else "IpduMRxIndicationPduRef")
        mux_len = _ecuc_pdu_len(ecuc_pdus, mux_pdu_name)
        byte_order = _param_str(inner_c, "IpduMByteOrder", "BIG_ENDIAN")

        if not mux_pdu_name or mux_pdu_name not in ecuc_pdus:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="IPDUM_BROKEN_REF",
                    message=f"IpduM 通道 '{pw_name}' 复用底层 PDU 引用缺失或不存在 ({mux_pdu_name or '未设置'})",
                    module_name="IpduM",
                    container_path=inner_path,
                    parameter_name="IpduMOutgoingPduRef" if is_tx else "IpduMRxIndicationPduRef",
                    workbench_tab=8,
                    suggested_fix="在页签 9「IpduM 多路复用」绑定有效的 EcuC Pdu",
                )
            )

        sel_sub = next(
            (s for s in getattr(inner_c, "sub_containers", []) or [] if _ar_leaf(s.definition_ref) == "IpduMSelectorFieldPosition"),
            None,
        )
        sel_pos = _param_int(sel_sub, "IpduMSelectorFieldPosition") if sel_sub is not None else None
        sel_len = _param_int(sel_sub, "IpduMSelectorFieldLength") if sel_sub is not None else None
        sel_cells: Set[Tuple[int, int]] = set()
        if sel_pos is None or sel_len is None or sel_pos < 0 or sel_len <= 0:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="IPDUM_SELECTOR_INVALID",
                    message=f"IpduM 通道 '{pw_name}' 选择器位置/长度非法 (pos={sel_pos}, len={sel_len})",
                    module_name="IpduM",
                    container_path=inner_path,
                    parameter_name="IpduMSelectorFieldPosition",
                    workbench_tab=8,
                    suggested_fix="设置有效的选择器起始位与位长 (>= 1)",
                )
            )
        else:
            sel_cells = set(compute_signal_bits(sel_pos, sel_len, byte_order))
            if not sel_cells or (mux_len is not None and any(b >= mux_len for b, _ in sel_cells)):
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="IPDUM_SELECTOR_INVALID",
                        message=f"IpduM 通道 '{pw_name}' 选择器位域超出复用 PDU 长度 ({mux_len} B)",
                        module_name="IpduM",
                        container_path=inner_path,
                        parameter_name="IpduMSelectorFieldPosition",
                        workbench_tab=8,
                        suggested_fix="调整选择器位域或增大复用 PDU PduLength",
                    )
                )

        static_leaf = "IpduMTxStaticPart" if is_tx else "IpduMRxStaticPart"
        dyn_leaf = "IpduMTxDynamicPart" if is_tx else "IpduMRxDynamicPart"
        static_cells: Set[Tuple[int, int]] = set()
        dyn_parts_seen: List[EcucContainerValue] = []

        for sub in getattr(inner_c, "sub_containers", []) or []:
            sleaf = _ar_leaf(sub.definition_ref)
            sub_path = _container_path("IpduM", sub)
            if sleaf == static_leaf:
                has_static = True
                p_leaf = _ref_leaf(sub, "IpduMTxStaticPduRef" if is_tx else "IpduMOutgoingStaticPduRef")
                if not p_leaf or p_leaf not in ecuc_pdus:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="IPDUM_BROKEN_REF",
                            message=f"IpduM '{pw_name}' 静态部分 '{sub.short_name}' PDU 引用无效",
                            module_name="IpduM",
                            container_path=sub_path,
                            parameter_name="IpduMTxStaticPduRef" if is_tx else "IpduMOutgoingStaticPduRef",
                            workbench_tab=8,
                        )
                    )
                segs = _read_ipdum_segments(sub)
                seen_s: Set[Tuple[int, int]] = set()
                for pos, slen in segs:
                    bits = set(compute_signal_bits(pos, slen, byte_order))
                    if not bits or (mux_len is not None and any(b >= mux_len for b, _ in bits)) or (bits & sel_cells) or (bits & seen_s):
                        diags.append(
                            CommDiagnostic(
                                severity="error",
                                code="IPDUM_SEGMENT_OVERLAP",
                                message=f"IpduM '{pw_name}' 静态分段 ({pos}+{slen}b) 越界或与选择器重叠",
                                module_name="IpduM",
                                container_path=sub_path,
                                parameter_name="IpduMSegmentPosition",
                                workbench_tab=8,
                            )
                        )
                    seen_s |= bits
                static_cells |= seen_s
            elif sleaf == dyn_leaf:
                dyn_parts_seen.append(sub)
                p_leaf = _ref_leaf(sub, "IpduMTxDynamicPduRef" if is_tx else "IpduMOutgoingDynamicPduRef")
                if not p_leaf or p_leaf not in ecuc_pdus:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="IPDUM_BROKEN_REF",
                            message=f"IpduM '{pw_name}' 动态分支 '{sub.short_name}' PDU 引用无效",
                            module_name="IpduM",
                            container_path=sub_path,
                            parameter_name="IpduMTxDynamicPduRef" if is_tx else "IpduMOutgoingDynamicPduRef",
                            workbench_tab=8,
                        )
                    )

        if is_tx:
            init_ref = _ref_leaf(inner_c, "IpduMInitialDynamicPart")
            if init_ref and init_ref not in {d.short_name for d in dyn_parts_seen}:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="IPDUM_BROKEN_REF",
                        message=f"IpduM '{pw_name}' IpduMInitialDynamicPart '{init_ref}' 不存在",
                        module_name="IpduM",
                        container_path=inner_path,
                        parameter_name="IpduMInitialDynamicPart",
                        workbench_tab=8,
                    )
                )

        # Segment overlap and duplicate selector checks across dynamic parts
        seen_sel_vals: Dict[int, str] = {}
        for dpart in dyn_parts_seen:
            dpath = _container_path("IpduM", dpart)
            segs = _read_ipdum_segments(dpart)
            seen_d: Set[Tuple[int, int]] = set()
            for pos, slen in segs:
                bits = set(compute_signal_bits(pos, slen, byte_order))
                if not bits or (mux_len is not None and any(b >= mux_len for b, _ in bits)) or (bits & sel_cells) or (bits & static_cells) or (bits & seen_d):
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="IPDUM_SEGMENT_OVERLAP",
                            message=f"IpduM '{pw_name}' 动态分支 '{dpart.short_name}' 分段 ({pos}+{slen}b) 越界或与静态/选择器重叠",
                            module_name="IpduM",
                            container_path=dpath,
                            parameter_name="IpduMSegmentPosition",
                            workbench_tab=8,
                        )
                    )
                seen_d |= bits

            if not is_tx:
                sval = _param_int(dpart, "IpduMRxSelectorValue")
                if sval is not None:
                    if sval in seen_sel_vals:
                        diags.append(
                            CommDiagnostic(
                                severity="error",
                                code="IPDUM_SELECTOR_DUPLICATE",
                                message=f"IpduM RX '{pw_name}' 选择器值 {sval} 在 '{seen_sel_vals[sval]}' 与 '{dpart.short_name}' 重复",
                                module_name="IpduM",
                                container_path=dpath,
                                parameter_name="IpduMRxSelectorValue",
                                workbench_tab=8,
                            )
                        )
                    else:
                        seen_sel_vals[sval] = dpart.short_name
            elif sel_pos is not None and sel_len is not None:
                dp_pdu = _ref_leaf(dpart, "IpduMTxDynamicPduRef")
                tx_sel = _tx_selector_value_for_pdu(svc, dp_pdu, sel_pos, sel_len)
                if tx_sel is not None:
                    if tx_sel in seen_sel_vals:
                        diags.append(
                            CommDiagnostic(
                                severity="error",
                                code="IPDUM_SELECTOR_DUPLICATE",
                                message=f"IpduM TX '{pw_name}' 分支选择器初值 {tx_sel} 与 '{seen_sel_vals[tx_sel]}' 重复",
                                module_name="IpduM",
                                container_path=dpath,
                                parameter_name="IpduMTxDynamicPduRef",
                                workbench_tab=8,
                            )
                        )
                    else:
                        seen_sel_vals[tx_sel] = dpart.short_name

    flag_val = bool(ginfo.static_part_exists) if ginfo is not None else False
    if has_static != flag_val:
        gen = _find_ipdum_general(svc)
        diags.append(
            CommDiagnostic(
                severity="warning",
                code="IPDUM_STATIC_FLAG_MISMATCH",
                message=(
                    "已配置 IpduM 静态分段，但 IpduMGeneral/IpduMStaticPartExists 未启用"
                    if has_static
                    else "IpduMGeneral/IpduMStaticPartExists 已启用，但工程中没有任何 Static Part 分段"
                ),
                module_name="IpduM",
                container_path=_container_path("IpduM", gen) if gen is not None else "/IpduM",
                parameter_name="IpduMStaticPartExists",
                workbench_tab=8,
                suggested_fix=f"将 IpduMGeneral/IpduMStaticPartExists 设为 {'true' if has_static else 'false'} 或使用一键修复",
                auto_fixable=True,
            )
        )
    return diags


# ======================================================================
# SecOC Secure Communication
# ======================================================================


def _find_secoc_general(svc: "CommunicationWorkbenchService") -> Optional[EcucContainerValue]:
    from .service import _iter_containers_by_def

    cfg = svc._cfg("SecOC")
    if cfg is None:
        return None
    return next(iter(_iter_containers_by_def(cfg, "SecOCGeneral")), None)


def _ensure_secoc_general(svc: "CommunicationWorkbenchService") -> EcucContainerValue:
    cfg = svc._cfg("SecOC")
    if cfg is None:
        raise ValueError("当前工程未加载 SecOC 模块")
    gen = _find_secoc_general(svc)
    if gen is not None:
        return gen
    svc._check_editable("SecOC", cfg, None)
    gen = EcucContainerValue(
        short_name="SecOCGeneral",
        definition_ref=f"{svc._module_base_def('SecOC')}/SecOCGeneral",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    cfg.add_container(gen)
    svc._mark_modified("SecOC")
    return gen


def get_secoc_global_config(svc: "CommunicationWorkbenchService") -> Optional[SecOCGlobalConfigInfo]:
    """Return ``SecOCGeneral`` settings or ``None`` if SecOC is absent."""
    from .service import _container_path, _param_int, _param_str

    if svc._cfg("SecOC") is None:
        return None
    gen = _find_secoc_general(svc)
    if gen is None:
        return SecOCGlobalConfigInfo(container_path="/SecOC")
    return SecOCGlobalConfigInfo(
        query_freshness_value=_param_str(gen, "SecOCQueryFreshnessValue", "CFUNC"),
        enable_forced_pass_override=_param_bool(gen, "SecOCEnableForcedPassOverride", False),
        ignore_verification_result=_param_bool(gen, "SecOcIgnoreVerificationResult", False),
        use_get_tx_freshness=_param_bool(gen, "SecOCUseGetTxFreshness", False),
        use_get_rx_freshness=_param_bool(gen, "SecOCUseGetRxFreshness", False),
        default_auth_pattern=_param_int(gen, "SecOCDefaultAuthenticationInformationPattern"),
        container_path=_container_path("SecOC", gen),
    )


def update_secoc_global_config(
    svc: "CommunicationWorkbenchService",
    *,
    query_freshness_value: Optional[str] = None,
    enable_forced_pass_override: Optional[bool] = None,
    ignore_verification_result: Optional[bool] = None,
    use_get_tx_freshness: Optional[bool] = None,
    use_get_rx_freshness: Optional[bool] = None,
    default_auth_pattern: Optional[int] = None,
) -> EcucContainerValue:
    """Update ``SecOCGeneral`` parameters."""
    gen = _ensure_secoc_general(svc)
    if query_freshness_value is not None and query_freshness_value.strip():
        svc._set_param("SecOC", gen, "SecOCQueryFreshnessValue", query_freshness_value.strip(), "ECUC-ENUMERATION-PARAM-DEF")
    for pname, val in (
        ("SecOCEnableForcedPassOverride", enable_forced_pass_override),
        ("SecOcIgnoreVerificationResult", ignore_verification_result),
        ("SecOCUseGetTxFreshness", use_get_tx_freshness),
        ("SecOCUseGetRxFreshness", use_get_rx_freshness),
    ):
        if val is not None:
            svc._set_param("SecOC", gen, pname, bool(val), "ECUC-BOOLEAN-PARAM-DEF")
    if default_auth_pattern is not None:
        svc._set_param("SecOC", gen, "SecOCDefaultAuthenticationInformationPattern", int(default_auth_pattern), "ECUC-INTEGER-PARAM-DEF")
    return gen


def _extract_secoc_secured_layer(
    proc_c: EcucContainerValue,
    is_tx: bool,
) -> Tuple[str, Optional[int], int, bool, str, Optional[EcucContainerValue]]:
    """Decode both single ``SecOC*SecuredPdu`` and ``SecOC*SecuredPduCollection`` (flat/nested).

    Returns ``(sec_pdu_ref, sec_hid, header_len, is_collection, crypto_pdu_ref, sec_container)``.
    """
    from .service import _param_int, _ref_raw

    layer_leaf = "SecOCTxSecuredPduLayer" if is_tx else "SecOCRxSecuredPduLayer"
    single_leaf = "SecOCTxSecuredPdu" if is_tx else "SecOCRxSecuredPdu"
    coll_leaf = "SecOCTxSecuredPduCollection" if is_tx else "SecOCRxSecuredPduCollection"
    single_ref = "SecOCTxSecuredLayerPduRef" if is_tx else "SecOCRxSecuredLayerPduRef"
    single_hid = "SecOCTxSecuredLayerPduId" if is_tx else "SecOCRxSecuredLayerPduId"
    auth_sub_leaf = "SecOCTxAuthenticPdu" if is_tx else "SecOCRxAuthenticPdu"
    crypto_sub_leaf = "SecOCTxCryptographicPdu" if is_tx else "SecOCRxCryptographicPdu"
    auth_ref = "SecOCTxAuthenticPduRef" if is_tx else "SecOCRxAuthenticPduRef"
    auth_hid = "SecOCTxAuthenticPduId" if is_tx else "SecOCRxAuthenticPduId"
    crypto_ref = "SecOCTxCryptographicPduRef" if is_tx else "SecOCRxCryptographicPduRef"

    candidates: List[EcucContainerValue] = []
    for sub in getattr(proc_c, "sub_containers", []) or []:
        parts = [p for p in (sub.definition_ref or "").strip().rstrip("/").split("/") if p]
        leaf = parts[-1] if parts else ""
        parent = parts[-2] if len(parts) >= 2 else ""
        if parent == layer_leaf:
            candidates.append(sub)
        elif leaf == layer_leaf:
            candidates.extend(getattr(sub, "sub_containers", []) or [])

    for c in candidates:
        cleaf = _ar_leaf(c.definition_ref)
        if cleaf == single_leaf:
            return (
                _ref_raw(c, single_ref),
                _param_int(c, single_hid),
                _param_int(c, "SecOCAuthPduHeaderLength") or 0,
                False,
                "",
                c,
            )
        if cleaf == coll_leaf:
            a_ref, a_hid, h_len, cr_ref = "", None, 0, ""
            for sc in getattr(c, "sub_containers", []) or []:
                sleaf = _ar_leaf(sc.definition_ref)
                if sleaf == auth_sub_leaf:
                    a_ref = _ref_raw(sc, auth_ref)
                    a_hid = _param_int(sc, auth_hid)
                    h_len = _param_int(sc, "SecOCAuthPduHeaderLength") or 0
                elif sleaf == crypto_sub_leaf:
                    cr_ref = _ref_raw(sc, crypto_ref)
            return (a_ref, a_hid, h_len, True, cr_ref, c)
    return ("", None, 0, False, "", None)


def _extract_secoc_auth_layer(
    proc_c: EcucContainerValue, is_tx: bool
) -> Tuple[str, Optional[int], Optional[EcucContainerValue]]:
    from .service import _param_int, _ref_raw

    leaf = "SecOCTxAuthenticPduLayer" if is_tx else "SecOCRxAuthenticPduLayer"
    ref_k = "SecOCTxAuthenticLayerPduRef" if is_tx else "SecOCRxAuthenticLayerPduRef"
    for sub in getattr(proc_c, "sub_containers", []) or []:
        if _ar_leaf(sub.definition_ref) == leaf:
            return _ref_raw(sub, ref_k), (_param_int(sub, "SecOCTxAuthenticLayerPduId") if is_tx else None), sub
    return ("", None, None)


def _secoc_pdur_chain_complete(
    svc: "CommunicationWorkbenchService",
    direction: str,
    auth_pdu_name: str,
    sec_pdu_name: str,
    crypto_pdu_name: str = "",
) -> bool:
    """Return True when both Com <-> SecOC and SecOC <-> CanIf links exist via PduR or direct match."""
    if not auth_pdu_name or not sec_pdu_name:
        return False
    routes = [r for r in svc.list_pdur_routing_rows() if not r.has_broken_ref]
    src_set = {(r.src_pdu_name, r.dest_pdu_name) for r in routes}
    if direction == "TX":
        # Upper: some TX ComIPdu/Pdu -> auth_pdu_name (or auth_pdu_name directly used by ComIPdu);
        # Lower: sec_pdu_name -> some RX/CanIf Pdu (or sec_pdu_name directly used by CanIfTxPduCfg)
        upper_ok = any(d == auth_pdu_name for _s, d in src_set) or _com_ipdu_uses_pdu(svc, auth_pdu_name)
        lower_ok = any(s == sec_pdu_name for s, _d in src_set) or _canif_uses_pdu(svc, sec_pdu_name, "TX")
        return upper_ok and lower_ok
    else:
        lower_ok = any(d == sec_pdu_name for _s, d in src_set) or _canif_uses_pdu(svc, sec_pdu_name, "RX")
        upper_ok = any(s == auth_pdu_name for s, _d in src_set) or _com_ipdu_uses_pdu(svc, auth_pdu_name)
        return upper_ok and lower_ok


def _com_ipdu_uses_pdu(svc: "CommunicationWorkbenchService", pdu_name: str) -> bool:
    from .service import _iter_containers_by_def, _ref_leaf

    com_cfg = svc._cfg("Com")
    if com_cfg is None or not pdu_name:
        return False
    return any(_ref_leaf(ipdu, "ComPduIdRef") == pdu_name for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"))


def _canif_uses_pdu(svc: "CommunicationWorkbenchService", pdu_name: str, direction: str) -> bool:
    from .service import _iter_containers_by_def, _ref_leaf

    canif_cfg = svc._cfg("CanIf")
    if canif_cfg is None or not pdu_name:
        return False
    if direction == "TX":
        return any(_ref_leaf(c, "CanIfTxPduRef") == pdu_name for c in _iter_containers_by_def(canif_cfg, "CanIfTxPduCfg"))
    return any(_ref_leaf(c, "CanIfRxPduRef") == pdu_name for c in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"))


def list_secoc_pdu_rows(svc: "CommunicationWorkbenchService") -> List[SecOCPduRow]:
    """Return aggregated ``SecOCTxPduProcessing`` and ``SecOCRxPduProcessing`` entries."""
    from .service import _container_path, _iter_containers_by_def, _param_int, _param_str, _ref_raw

    cfg = svc._cfg("SecOC")
    if cfg is None:
        return []

    ecuc_pdus = _ecuc_pdu_map(svc)
    rows: List[SecOCPduRow] = []

    for direction, def_leaf in (("TX", "SecOCTxPduProcessing"), ("RX", "SecOCRxPduProcessing")):
        is_tx = direction == "TX"
        auth_cfg_ref_k = "SecOCTxAuthServiceConfigRef" if is_tx else "SecOCRxAuthServiceConfigRef"
        for proc in _iter_containers_by_def(cfg, def_leaf):
            auth_ref, auth_hid, _ = _extract_secoc_auth_layer(proc, is_tx)
            sec_ref, sec_hid, hdr_len, is_split, crypto_ref, _ = _extract_secoc_secured_layer(proc, is_tx)
            csm_ref = _ref_raw(proc, auth_cfg_ref_k)
            auth_name = _ar_leaf(auth_ref)
            sec_name = _ar_leaf(sec_ref)
            crypto_name = _ar_leaf(crypto_ref)
            chain_ok = _secoc_pdur_chain_complete(svc, direction, auth_name, sec_name, crypto_name)

            rows.append(
                SecOCPduRow(
                    name=proc.short_name,
                    direction=direction,
                    data_id=_param_int(proc, "SecOCDataId"),
                    freshness_value_id=_param_int(proc, "SecOCFreshnessValueId"),
                    freshness_value_length=_param_int(proc, "SecOCFreshnessValueLength"),
                    freshness_value_tx_length=_param_int(proc, "SecOCFreshnessValueTxLength"),
                    auth_info_tx_length=_param_int(proc, "SecOCAuthInfoTxLength"),
                    auth_pdu_header_length=hdr_len,
                    pdu_processing=_param_str(proc, "SecOCPduProcessing", "IMMEDIATE"),
                    verification_propagation=(
                        _param_str(proc, "SecOCVerificationStatusPropagationMode", "BOTH") if not is_tx else ""
                    ),
                    authentic_pdu_name=auth_name,
                    authentic_pdu_ref=auth_ref,
                    authentic_pdu_length=_ecuc_pdu_len(ecuc_pdus, auth_name),
                    secured_pdu_name=sec_name,
                    secured_pdu_ref=sec_ref,
                    secured_pdu_length=_ecuc_pdu_len(ecuc_pdus, sec_name),
                    is_split_collection=is_split,
                    crypto_pdu_name=crypto_name,
                    csm_job_name=_ar_leaf(csm_ref),
                    csm_job_ref=csm_ref,
                    auth_handle_id=auth_hid,
                    secured_handle_id=sec_hid,
                    pdur_chain_complete=chain_ok,
                    has_issue=False,
                    container_path=_container_path("SecOC", proc),
                )
            )
    diag_paths = {d.container_path for d in collect_secoc_diagnostics(svc)}
    for r in rows:
        if r.container_path in diag_paths:
            r.has_issue = True
    return rows


def _next_secoc_hid(svc: "CommunicationWorkbenchService", def_leaf: str, param_name: str) -> int:
    from .service import _iter_containers_by_def, _param_int

    cfg = svc._cfg("SecOC")
    used = [v for v in (_param_int(c, param_name) for c in _iter_containers_by_def(cfg, def_leaf)) if v is not None]
    return (max(used) + 1) if used else 0


def add_secoc_pdu_processing(
    svc: "CommunicationWorkbenchService",
    *,
    name: str,
    direction: str,
    data_id: int,
    freshness_value_id: int = 0,
    freshness_value_length: int = 64,
    freshness_value_tx_length: int = 16,
    auth_info_tx_length: int = 24,
    auth_pdu_header_length: int = 0,
    authentic_pdu_ref: str = "",
    secured_pdu_ref: str = "",
    csm_job_ref: str = "",
    pdu_processing: str = "IMMEDIATE",
    verification_propagation: str = "BOTH",
) -> EcucContainerValue:
    """Create a ``SecOCTxPduProcessing`` or ``SecOCRxPduProcessing`` entry."""
    from .service import _iter_containers_by_def

    cfg = svc._cfg("SecOC")
    if cfg is None:
        raise ValueError("当前工程未加载 SecOC 模块")
    name = (name or "").strip()
    if not name:
        raise ValueError("SecOC PDU 处理名称不能为空")
    eff_dir = (direction or "TX").strip().upper()
    if eff_dir not in ("TX", "RX"):
        raise ValueError(f"不支持的 SecOC 方向: {direction!r}")
    is_tx = eff_dir == "TX"
    def_leaf = "SecOCTxPduProcessing" if is_tx else "SecOCRxPduProcessing"
    if any(c.short_name == name for c in _iter_containers_by_def(cfg, def_leaf)):
        raise ValueError(f"{def_leaf} '{name}' 已存在")

    base = svc._module_base_def("SecOC")
    proc_def = f"{base}/{def_leaf}"
    svc._check_editable("SecOC", cfg, None)
    proc_c = EcucContainerValue(
        short_name=name,
        definition_ref=proc_def,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    cfg.add_container(proc_c)

    try:
        svc._set_param("SecOC", proc_c, "SecOCDataId", int(data_id), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", proc_c, "SecOCFreshnessValueId", int(freshness_value_id), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", proc_c, "SecOCFreshnessValueLength", int(freshness_value_length), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", proc_c, "SecOCFreshnessValueTxLength", int(freshness_value_tx_length), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", proc_c, "SecOCAuthInfoTxLength", int(auth_info_tx_length), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", proc_c, "SecOCPduProcessing", (pdu_processing or "IMMEDIATE").strip(), "ECUC-ENUMERATION-PARAM-DEF")
        if is_tx:
            svc._set_param("SecOC", proc_c, "SecOCAuthenticationBuildAttempts", 1, "ECUC-INTEGER-PARAM-DEF")
        else:
            svc._set_param("SecOC", proc_c, "SecOCAuthenticationVerifyAttempts", 1, "ECUC-INTEGER-PARAM-DEF")
            svc._set_param(
                "SecOC",
                proc_c,
                "SecOCVerificationStatusPropagationMode",
                (verification_propagation or "BOTH").strip(),
                "ECUC-ENUMERATION-PARAM-DEF",
            )

        if (csm_job_ref or "").strip():
            eff_csm = csm_job_ref.strip() if csm_job_ref.strip().startswith("/") else svc._ref_prefix("Csm", f"CsmJobs/{csm_job_ref.strip()}")
            svc._set_ref("SecOC", proc_c, "SecOCTxAuthServiceConfigRef" if is_tx else "SecOCRxAuthServiceConfigRef", eff_csm)

        # Authentic layer
        auth_leaf = "SecOCTxAuthenticPduLayer" if is_tx else "SecOCRxAuthenticPduLayer"
        auth_c = EcucContainerValue(
            short_name=auth_leaf,
            definition_ref=f"{proc_def}/{auth_leaf}",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        proc_c.add_sub_container(auth_c)
        svc._set_param("SecOC", auth_c, "SecOCPduType", "SECOC_IFPDU", "ECUC-ENUMERATION-PARAM-DEF")
        if is_tx:
            svc._set_param("SecOC", auth_c, "SecOCTxAuthenticLayerPduId", _next_secoc_hid(svc, auth_leaf, "SecOCTxAuthenticLayerPduId"), "ECUC-INTEGER-PARAM-DEF")
        eff_auth_ref = _resolve_pdu_ref(svc, authentic_pdu_ref)
        if eff_auth_ref:
            svc._set_ref("SecOC", auth_c, "SecOCTxAuthenticLayerPduRef" if is_tx else "SecOCRxAuthenticLayerPduRef", eff_auth_ref)

        # Secured layer (canonical flat choice container)
        sec_layer = "SecOCTxSecuredPduLayer" if is_tx else "SecOCRxSecuredPduLayer"
        sec_leaf = "SecOCTxSecuredPdu" if is_tx else "SecOCRxSecuredPdu"
        sec_hid_p = "SecOCTxSecuredLayerPduId" if is_tx else "SecOCRxSecuredLayerPduId"
        sec_ref_p = "SecOCTxSecuredLayerPduRef" if is_tx else "SecOCRxSecuredLayerPduRef"
        sec_c = EcucContainerValue(
            short_name=sec_leaf,
            definition_ref=f"{proc_def}/{sec_layer}/{sec_leaf}",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        proc_c.add_sub_container(sec_c)
        svc._set_param("SecOC", sec_c, sec_hid_p, _next_secoc_hid(svc, sec_leaf, sec_hid_p), "ECUC-INTEGER-PARAM-DEF")
        svc._set_param("SecOC", sec_c, "SecOCAuthPduHeaderLength", int(auth_pdu_header_length), "ECUC-INTEGER-PARAM-DEF")
        if not is_tx:
            svc._set_param("SecOC", sec_c, "SecOCSecuredRxPduVerification", True, "ECUC-BOOLEAN-PARAM-DEF")
        eff_sec_ref = _resolve_pdu_ref(svc, secured_pdu_ref)
        if eff_sec_ref:
            svc._set_ref("SecOC", sec_c, sec_ref_p, eff_sec_ref)
    except PreLockedError:
        cfg.remove_container(proc_c)
        raise

    svc._mark_modified("SecOC")
    svc._refresh_project_references()
    return proc_c


def update_secoc_pdu_processing(
    svc: "CommunicationWorkbenchService",
    name: str,
    **fields: Any,
) -> EcucContainerValue:
    """Update fields on an existing ``SecOCTxPduProcessing`` or ``SecOCRxPduProcessing``."""
    from .service import _iter_containers_by_def

    cfg = svc._cfg("SecOC")
    if cfg is None:
        raise ValueError("当前工程未加载 SecOC 模块")
    proc_c: Optional[EcucContainerValue] = None
    is_tx = True
    for direction_flag, def_leaf in ((True, "SecOCTxPduProcessing"), (False, "SecOCRxPduProcessing")):
        cand = next((c for c in _iter_containers_by_def(cfg, def_leaf) if c.short_name == name), None)
        if cand is not None:
            proc_c, is_tx = cand, direction_flag
            break
    if proc_c is None:
        raise ValueError(f"未找到 SecOC PDU 处理 '{name}'")

    int_map = {
        "data_id": "SecOCDataId",
        "freshness_value_id": "SecOCFreshnessValueId",
        "freshness_value_length": "SecOCFreshnessValueLength",
        "freshness_value_tx_length": "SecOCFreshnessValueTxLength",
        "auth_info_tx_length": "SecOCAuthInfoTxLength",
    }
    for kw, pname in int_map.items():
        if kw in fields and fields[kw] is not None:
            svc._set_param("SecOC", proc_c, pname, int(fields[kw]), "ECUC-INTEGER-PARAM-DEF")
    if fields.get("pdu_processing"):
        svc._set_param("SecOC", proc_c, "SecOCPduProcessing", str(fields["pdu_processing"]).strip(), "ECUC-ENUMERATION-PARAM-DEF")
    if not is_tx and fields.get("verification_propagation"):
        svc._set_param("SecOC", proc_c, "SecOCVerificationStatusPropagationMode", str(fields["verification_propagation"]).strip(), "ECUC-ENUMERATION-PARAM-DEF")

    if "csm_job_ref" in fields and fields["csm_job_ref"] is not None:
        raw_csm = str(fields["csm_job_ref"]).strip()
        ref_k = "SecOCTxAuthServiceConfigRef" if is_tx else "SecOCRxAuthServiceConfigRef"
        if raw_csm:
            eff_csm = raw_csm if raw_csm.startswith("/") else svc._ref_prefix("Csm", f"CsmJobs/{raw_csm}")
            svc._set_ref("SecOC", proc_c, ref_k, eff_csm)
        elif ref_k in proc_c.reference_values:
            svc._check_editable("SecOC", proc_c, ref_k)
            del proc_c.reference_values[ref_k]
            svc._mark_modified("SecOC")

    if "authentic_pdu_ref" in fields and fields["authentic_pdu_ref"] is not None:
        _, _, auth_c = _extract_secoc_auth_layer(proc_c, is_tx)
        if auth_c is not None:
            eff_auth = _resolve_pdu_ref(svc, str(fields["authentic_pdu_ref"]))
            ref_k = "SecOCTxAuthenticLayerPduRef" if is_tx else "SecOCRxAuthenticLayerPduRef"
            if eff_auth:
                svc._set_ref("SecOC", auth_c, ref_k, eff_auth)
            elif ref_k in auth_c.reference_values:
                svc._check_editable("SecOC", auth_c, ref_k)
                del auth_c.reference_values[ref_k]
                svc._mark_modified("SecOC")

    if ("secured_pdu_ref" in fields and fields["secured_pdu_ref"] is not None) or (
        "auth_pdu_header_length" in fields and fields["auth_pdu_header_length"] is not None
    ):
        _, _, _, is_split, _, sec_c = _extract_secoc_secured_layer(proc_c, is_tx)
        if sec_c is not None and not is_split:
            if "auth_pdu_header_length" in fields and fields["auth_pdu_header_length"] is not None:
                svc._set_param("SecOC", sec_c, "SecOCAuthPduHeaderLength", int(fields["auth_pdu_header_length"]), "ECUC-INTEGER-PARAM-DEF")
            if "secured_pdu_ref" in fields and fields["secured_pdu_ref"] is not None:
                eff_sec = _resolve_pdu_ref(svc, str(fields["secured_pdu_ref"]))
                ref_k = "SecOCTxSecuredLayerPduRef" if is_tx else "SecOCRxSecuredLayerPduRef"
                if eff_sec:
                    svc._set_ref("SecOC", sec_c, ref_k, eff_sec)
                elif ref_k in sec_c.reference_values:
                    svc._check_editable("SecOC", sec_c, ref_k)
                    del sec_c.reference_values[ref_k]
                    svc._mark_modified("SecOC")

    svc._refresh_project_references()
    return proc_c


def delete_secoc_pdu_processing(svc: "CommunicationWorkbenchService", name: str) -> bool:
    """Delete a ``SecOCTxPduProcessing`` or ``SecOCRxPduProcessing`` container."""
    from .service import _iter_containers_by_def

    cfg = svc._cfg("SecOC")
    if cfg is None:
        return False
    for def_leaf in ("SecOCTxPduProcessing", "SecOCRxPduProcessing"):
        c = next((x for x in _iter_containers_by_def(cfg, def_leaf) if x.short_name == name), None)
        if c is not None:
            svc._check_editable("SecOC", c, None)
            if getattr(c, "parent", None) is not None:
                c.parent.remove_sub_container(c)
            else:
                cfg.remove_container(c)
            if hasattr(svc.project, "unregister_container_references"):
                svc.project.unregister_container_references(c)
            svc._mark_modified("SecOC")
            svc._refresh_project_references()
            return True
    return False


def _ensure_ecuc_pdu(svc: "CommunicationWorkbenchService", pdu_name: str, length: int) -> EcucContainerValue:
    from .service import _iter_containers_by_def, _param_int

    ecuc_cfg = svc._cfg("EcuC")
    if ecuc_cfg is None:
        raise ValueError("当前工程未加载 EcuC 模块")
    coll = next(iter(_iter_containers_by_def(ecuc_cfg, "EcucPduCollection")), None)
    if coll is None:
        svc._check_editable("EcuC", ecuc_cfg, None)
        coll = EcucContainerValue(
            short_name="EcucPduCollection",
            definition_ref=f"{svc._module_base_def('EcuC')}/EcucPduCollection",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        ecuc_cfg.add_container(coll)
    existing = next((c for c in _iter_containers_by_def(ecuc_cfg, "Pdu") if c.short_name == pdu_name), None)
    if existing is not None:
        cur_len = _param_int(existing, "PduLength")
        if cur_len is None or cur_len < length:
            svc._set_param("EcuC", existing, "PduLength", int(length), "ECUC-INTEGER-PARAM-DEF")
        return existing
    svc._check_editable("EcuC", coll, None)
    pdu = EcucContainerValue(
        short_name=pdu_name,
        definition_ref=f"{svc._module_base_def('EcuC')}/EcucPduCollection/Pdu",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    coll.add_sub_container(pdu)
    svc._set_param("EcuC", pdu, "PduLength", int(length), "ECUC-INTEGER-PARAM-DEF")
    svc._set_param("EcuC", pdu, "DynamicLength", False, "ECUC-BOOLEAN-PARAM-DEF")
    svc._mark_modified("EcuC")
    return pdu


def wire_secoc_pdur_chain(
    svc: "CommunicationWorkbenchService",
    processing_name: str,
    *,
    com_ipdu_name: str,
    canif_pdu_name: str,
) -> Dict[str, str]:
    """Wire/update ``Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf`` paths for ``processing_name``."""
    from .service import _iter_containers_by_def, _param_int, _param_str, _ref_leaf

    secoc_cfg = svc._cfg("SecOC")
    com_cfg = svc._cfg("Com")
    canif_cfg = svc._cfg("CanIf")
    pdur_cfg = svc._cfg("PduR")
    if any(x is None for x in (secoc_cfg, com_cfg, canif_cfg, pdur_cfg)):
        raise ValueError("串联 SecOC 链路需要同时加载 SecOC / Com / PduR / CanIf 模块")

    row = next((r for r in list_secoc_pdu_rows(svc) if r.name == processing_name), None)
    if row is None:
        raise ValueError(f"未找到 SecOC PDU 处理 '{processing_name}'")
    is_tx = row.direction == "TX"

    com_ipdu = next((c for c in _iter_containers_by_def(com_cfg, "ComIPdu") if c.short_name == com_ipdu_name), None)
    if com_ipdu is None:
        raise ValueError(f"未找到 ComIPdu '{com_ipdu_name}'")
    com_dir_raw = _param_str(com_ipdu, "ComIPduDirection", "SEND").upper()
    com_is_tx = not ("REC" in com_dir_raw or com_dir_raw == "RX")
    if com_is_tx != is_tx:
        raise ValueError(f"ComIPdu '{com_ipdu_name}' 方向 ({'TX' if com_is_tx else 'RX'}) 与 SecOC ({row.direction}) 不一致")

    canif_leaf = "CanIfTxPduCfg" if is_tx else "CanIfRxPduCfg"
    canif_c = next((c for c in _iter_containers_by_def(canif_cfg, canif_leaf) if c.short_name == canif_pdu_name), None)
    if canif_c is None:
        raise ValueError(f"未找到 {canif_leaf} '{canif_pdu_name}'")

    ecuc_pdus = _ecuc_pdu_map(svc)
    com_pdu_name = _ref_leaf(com_ipdu, "ComPduIdRef") or f"{com_ipdu_name}_ComPdu"
    com_pdu_len = _ecuc_pdu_len(ecuc_pdus, com_pdu_name) or _param_int(canif_c, "CanIfTxPduDlc" if is_tx else "CanIfRxPduDlc") or 8
    _ensure_ecuc_pdu(svc, com_pdu_name, com_pdu_len)
    if not _ref_leaf(com_ipdu, "ComPduIdRef"):
        svc._set_ref("Com", com_ipdu, "ComPduIdRef", svc._ref_prefix("EcuC", f"EcucPduCollection/{com_pdu_name}"))

    canif_ref_p = "CanIfTxPduRef" if is_tx else "CanIfRxPduRef"
    canif_pdu_leaf = _ref_leaf(canif_c, canif_ref_p) or f"{canif_pdu_name}_CanIf"
    fv_tx_bits = row.freshness_value_tx_length if row.freshness_value_tx_length is not None else 0
    mac_bits = row.auth_info_tx_length if row.auth_info_tx_length is not None else 0
    req_sec_bytes = max(com_pdu_len, math.ceil((com_pdu_len * 8 + fv_tx_bits + mac_bits) / 8) + (row.auth_pdu_header_length or 0))
    _ensure_ecuc_pdu(svc, canif_pdu_leaf, req_sec_bytes)
    if not _ref_leaf(canif_c, canif_ref_p):
        svc._set_ref("CanIf", canif_c, canif_ref_p, svc._ref_prefix("EcuC", f"EcucPduCollection/{canif_pdu_leaf}"))

    dlc_p = "CanIfTxPduDlc" if is_tx else "CanIfRxPduDlc"
    id_type_p = "CanIfTxPduCanIdType" if is_tx else "CanIfRxPduCanIdType"
    cur_dlc = _param_int(canif_c, dlc_p) or 0
    if cur_dlc < req_sec_bytes:
        svc._set_param("CanIf", canif_c, dlc_p, int(req_sec_bytes), "ECUC-INTEGER-PARAM-DEF")
    if req_sec_bytes > 8:
        cur_type = _param_str(canif_c, id_type_p, "STANDARD_CAN").upper()
        if "FD" not in cur_type:
            fd_type = "EXTENDED_FD_CAN" if "EXTENDED" in cur_type else "STANDARD_FD_CAN"
            svc._set_param("CanIf", canif_c, id_type_p, fd_type, "ECUC-ENUMERATION-PARAM-DEF")

    auth_pdu_name = row.authentic_pdu_name or f"{processing_name}_AuthPdu"
    sec_pdu_name = row.secured_pdu_name or f"{processing_name}_SecPdu"
    _ensure_ecuc_pdu(svc, auth_pdu_name, com_pdu_len)
    _ensure_ecuc_pdu(svc, sec_pdu_name, req_sec_bytes)
    update_secoc_pdu_processing(svc, processing_name, authentic_pdu_ref=auth_pdu_name, secured_pdu_ref=sec_pdu_name)

    existing_pairs = {(r.src_pdu_name, r.dest_pdu_name): r.path_name for r in svc.list_pdur_routing_rows() if not r.has_broken_ref}
    created_paths: List[str] = []

    def _ensure_pdur(path_name: str, src_mod: str, src_pdu: str, dst_mod: str, dst_pdu: str, dir_kw: str) -> str:
        if (src_pdu, dst_pdu) in existing_pairs:
            return existing_pairs[(src_pdu, dst_pdu)]
        used_names = {c.short_name for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath")}
        cand = path_name
        idx = 2
        while cand in used_names:
            cand = f"{path_name}_{idx}"
            idx += 1
        svc.add_pdur_routing_path(cand, src_mod, src_pdu, dst_mod, dst_pdu, direction=dir_kw)
        existing_pairs[(src_pdu, dst_pdu)] = cand
        created_paths.append(cand)
        return cand

    if is_tx:
        p1 = _ensure_pdur(f"{processing_name}_ComToSecOC", "Com", com_pdu_name, "SecOC", auth_pdu_name, "TRANSMIT")
        p2 = _ensure_pdur(f"{processing_name}_SecOCToCanIf", "SecOC", sec_pdu_name, "CanIf", canif_pdu_leaf, "TRANSMIT")
    else:
        p1 = _ensure_pdur(f"{processing_name}_CanIfToSecOC", "CanIf", canif_pdu_leaf, "SecOC", sec_pdu_name, "RECEIVE")
        p2 = _ensure_pdur(f"{processing_name}_SecOCToCom", "SecOC", auth_pdu_name, "Com", com_pdu_name, "RECEIVE")

    svc._refresh_project_references()
    return {
        "authentic_pdu": auth_pdu_name,
        "secured_pdu": sec_pdu_name,
        "upper_path": p1,
        "lower_path": p2,
        "required_bytes": str(req_sec_bytes),
    }


def collect_secoc_pdu_names(svc: "CommunicationWorkbenchService") -> Set[str]:
    """Return every ``EcuC/Pdu`` leaf name used by SecOC authentic/secured/crypto layers."""
    from .service import _iter_containers_by_def

    cfg = svc._cfg("SecOC")
    if cfg is None:
        return set()
    names: Set[str] = set()
    for is_tx, def_leaf in ((True, "SecOCTxPduProcessing"), (False, "SecOCRxPduProcessing")):
        for proc in _iter_containers_by_def(cfg, def_leaf):
            auth_ref, _, _ = _extract_secoc_auth_layer(proc, is_tx)
            sec_ref, _, _, _, crypto_ref, _ = _extract_secoc_secured_layer(proc, is_tx)
            for r in (auth_ref, sec_ref, crypto_ref):
                leaf = _ar_leaf(r)
                if leaf:
                    names.add(leaf)
    return names


def collect_secoc_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate SecOC DataId uniqueness, Freshness truncation, PDU length, refs, and PduR links."""
    from .service import _container_path, _iter_containers_by_def, _param_int, _ref_leaf

    cfg = svc._cfg("SecOC")
    if cfg is None:
        return []
    ecuc_pdus = _ecuc_pdu_map(svc)
    csm_cfg = svc._cfg("Csm")
    known_csm_jobs = {c.short_name for c in _iter_containers_by_def(csm_cfg, "CsmJob")} if csm_cfg is not None else set()

    diags: List[CommDiagnostic] = []
    for direction, def_leaf in (("TX", "SecOCTxPduProcessing"), ("RX", "SecOCRxPduProcessing")):
        is_tx = direction == "TX"
        csm_ref_k = "SecOCTxAuthServiceConfigRef" if is_tx else "SecOCRxAuthServiceConfigRef"
        data_ids: Dict[int, List[Tuple[EcucContainerValue, str]]] = {}

        for proc in _iter_containers_by_def(cfg, def_leaf):
            ppath = _container_path("SecOC", proc)
            did = _param_int(proc, "SecOCDataId")
            if did is not None:
                data_ids.setdefault(did, []).append((proc, ppath))

            fv_len = _param_int(proc, "SecOCFreshnessValueLength")
            fv_tx = _param_int(proc, "SecOCFreshnessValueTxLength")
            mac_len = _param_int(proc, "SecOCAuthInfoTxLength")

            if (
                (fv_tx is not None and (fv_tx < 0 or (fv_len is not None and fv_tx > fv_len)))
                or (mac_len is not None and mac_len <= 0)
            ):
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SECOC_FRESHNESS_TRUNC_INVALID",
                        message=(
                            f"SecOC '{proc.short_name}' 截断配置非法 "
                            f"(FvTx={fv_tx}, FvLen={fv_len}, MacTx={mac_len})"
                        ),
                        module_name="SecOC",
                        container_path=ppath,
                        parameter_name="SecOCFreshnessValueTxLength",
                        workbench_tab=8,
                        suggested_fix="确保 0 <= FreshnessValueTxLength <= FreshnessValueLength 且 AuthInfoTxLength > 0",
                        auto_fixable=True,
                    )
                )

            auth_ref, _, _ = _extract_secoc_auth_layer(proc, is_tx)
            sec_ref, _, hdr_len, _is_split, _crypto_ref, _ = _extract_secoc_secured_layer(proc, is_tx)
            auth_leaf = _ar_leaf(auth_ref)
            sec_leaf = _ar_leaf(sec_ref)
            csm_leaf = _ref_leaf(proc, csm_ref_k)

            if not auth_leaf or auth_leaf not in ecuc_pdus:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SECOC_BROKEN_REF",
                        message=f"SecOC '{proc.short_name}' 真实 PDU 引用无效 ({auth_leaf or '未设置'})",
                        module_name="SecOC",
                        container_path=ppath,
                        parameter_name="SecOCTxAuthenticLayerPduRef" if is_tx else "SecOCRxAuthenticLayerPduRef",
                        workbench_tab=8,
                    )
                )
            if not sec_leaf or sec_leaf not in ecuc_pdus:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SECOC_BROKEN_REF",
                        message=f"SecOC '{proc.short_name}' 安全 PDU 引用无效 ({sec_leaf or '未设置'})",
                        module_name="SecOC",
                        container_path=ppath,
                        parameter_name="SecOCTxSecuredLayerPduRef" if is_tx else "SecOCRxSecuredLayerPduRef",
                        workbench_tab=8,
                    )
                )
            if csm_leaf and csm_cfg is not None and csm_leaf not in known_csm_jobs:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SECOC_BROKEN_REF",
                        message=f"SecOC '{proc.short_name}' 引用的 CsmJob '{csm_leaf}' 不存在",
                        module_name="SecOC",
                        container_path=ppath,
                        parameter_name=csm_ref_k,
                        workbench_tab=8,
                    )
                )

            auth_len = _ecuc_pdu_len(ecuc_pdus, auth_leaf)
            sec_len = _ecuc_pdu_len(ecuc_pdus, sec_leaf)
            if auth_len is not None and sec_len is not None:
                eff_fv = max(0, fv_tx or 0)
                eff_mac = max(0, mac_len or 0)
                req_bytes = math.ceil((auth_len * 8 + eff_fv + eff_mac) / 8) + max(0, hdr_len)
                if sec_len < req_bytes:
                    diags.append(
                        CommDiagnostic(
                            severity="warning",
                            code="SECOC_PDU_LENGTH_INSUFFICIENT",
                            message=(
                                f"SecOC '{proc.short_name}' 安全 PDU 长度 ({sec_len} B) 不足以容纳 "
                                f"Payload({auth_len}B)+FV({eff_fv}b)+MAC({eff_mac}b)+Hdr({hdr_len}B) >= {req_bytes} B"
                            ),
                            module_name="SecOC",
                            container_path=ppath,
                            parameter_name="SecOCAuthInfoTxLength",
                            workbench_tab=8,
                            suggested_fix=f"将安全 PDU 扩至 >= {req_bytes} 字节（或切换 CAN FD）",
                            auto_fixable=True,
                        )
                    )

            if auth_leaf and sec_leaf and svc._cfg("PduR") is not None:
                if not _secoc_pdur_chain_complete(svc, direction, auth_leaf, sec_leaf, _ar_leaf(_crypto_ref)):
                    diags.append(
                        CommDiagnostic(
                            severity="warning",
                            code="SECOC_PDUR_CHAIN_INCOMPLETE",
                            message=f"SecOC '{proc.short_name}' 未与 PduR ↔ Com/CanIf 完整串联",
                            module_name="SecOC",
                            container_path=ppath,
                            parameter_name="PduRRoutingPath",
                            workbench_tab=8,
                            suggested_fix="在页签 9「SecOC 安全通信」选中条目并点击「一键串联 PduR ↔ SecOC ↔ Com」",
                        )
                    )

        for did, entries in data_ids.items():
            if len(entries) > 1:
                names = ", ".join(p.short_name for p, _ in entries)
                for p, ppath in entries:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="SECOC_DATA_ID_DUPLICATE",
                            message=f"SecOC {direction} DataId={did} 冲突：{names}",
                            module_name="SecOC",
                            container_path=ppath,
                            parameter_name="SecOCDataId",
                            workbench_tab=8,
                        )
                    )
    return diags


def list_csm_job_options(svc: "CommunicationWorkbenchService") -> List[Tuple[str, str]]:
    """Return ``(short_name, ref_path)`` pairs for loaded ``Csm/CsmJobs/CsmJob`` containers."""
    from .service import _iter_containers_by_def

    csm_cfg = svc._cfg("Csm")
    if csm_cfg is None:
        return []
    return [
        (c.short_name, svc._container_ref_path("Csm", c))
        for c in _iter_containers_by_def(csm_cfg, "CsmJob")
    ]
