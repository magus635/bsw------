"""Deterministic ANSI/C99 renderers for Phase 2 SWC headers and Phase 3 multi-core Rte.c."""

import re
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from .model import (
    CounterTickMacroModel,
    OsTaskScheduleModel,
    RteProjectModel,
    RteTypeDefEntry,
    SwcCalParamModel,
    SwcClientCallModel,
    SwcComponentModel,
    SwcDataEndpointModel,
    SwcIrvModel,
    SwcModePointModel,
    SwcPimModel,
    TaskCallEntry,
)
from .renderers import _exclusive_area_expr, _header_banner


def _guard_ident(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", (name or "").upper())
    return cleaned or "UNNAMED"


def _c_ident(name: Optional[str]) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", name or "Unnamed")


def _core_id_from_suffix(suffix: str, fallback: int) -> int:
    match = re.search(r"(\d+)$", suffix or "")
    return int(match.group(1)) if match else fallback


def _alarm_offset_ticks(offset_ms: float) -> int:
    # AUTOSAR OS SetRelAlarm requires increment > 0 ticks.
    if offset_ms and offset_ms > 0:
        return max(1, int(round(offset_ms)))
    return 1


# Error priority constants (lower value = higher priority)
RTE_ERROR_PRIORITY = {
    "RTE_E_HARD_TRANSFORMER_ERROR": 1,  # Highest priority
    "RTE_E_COM_BUSY": 2,
    "RTE_E_SOFT_TRANSFORMER_ERROR": 3,
    "RTE_E_LIMIT": 4,
    "RTE_E_NO_DATA": 5,
    "RTE_E_LOST_DATA": 6,
    "E_NOT_OK": 7,
    "RTE_E_COM_STOPPED": 8,
    "RTE_E_UNCONNECTED": 9,
    "E_OK": 10,  # Lowest priority (success)
}


def _get_error_priority(err_code: str) -> int:
    """Get priority for error code. Lower = higher priority."""
    return RTE_ERROR_PRIORITY.get(err_code, 50)  # Default: medium priority


def _worse_or_equal_error(current: str, new: str) -> bool:
    """Return True if new error is worse or equal to current error.

    Error priority (worst to best):
    1. RTE_E_HARD_TRANSFORMER_ERROR (hard error, must abort)
    2. COM_BUSY (driver busy)
    3. RTE_E_SOFT_TRANSFORMER_ERROR (transformer warning, continue)
    4. RTE_E_LIMIT (limit exceeded)
    5. RTE_E_NO_DATA (no data available)
    6. RTE_E_LOST_DATA (data lost)
    7. E_NOT_OK / RTE_E_COM_STOPPED (general error)
    8. RTE_E_UNCONNECTED (unconnected)
    9. E_OK (success)
    """
    return _get_error_priority(new) <= _get_error_priority(current)


def _validate_binding_combination(ep: SwcDataEndpointModel) -> List[str]:
    """Validate binding_kind + is_queued + is_composite + is_array combination.

    Returns list of error messages (empty if valid).
    """
    errors = []
    bk = ep.binding_kind
    is_queued = ep.is_queued
    is_composite = ep.is_composite
    is_array = ep.is_array

    # INVALID COMBINATIONS

    # 1. UNCONNECTED with queue (queue makes no sense if not connected)
    if bk == "UNCONNECTED" and is_queued:
        errors.append(
            f"UNCONNECTED binding with is_queued=True is invalid: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 2. IOC with COM/LDCOM transformer chain (IOC doesn't use Com driver)
    if bk == "IOC" and getattr(ep, "transformer_chain", None):
        errors.append(
            f"IOC binding with transformer_chain is invalid: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 3. LDCOM with COM_SIGNAL_GROUP features (mutually exclusive)
    if bk == "LDCOM":
        if getattr(ep, "com_sg_array_access", False):
            errors.append(
                f"LDCOM binding with com_sg_array_access=True is invalid: "
                f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
            )
        if getattr(ep, "com_group_signals", None):
            errors.append(
                f"LDCOM binding with com_group_signals is invalid: "
                f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
            )

    # 4. COM with LDCOM-specific fields set
    if bk == "COM" and getattr(ep, "ldcom_api_type", ""):
        errors.append(
            f"COM binding with ldcom_api_type={ep.ldcom_api_type} is invalid: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 5. INTER_SWC with transformer chain (transformers are for COM/LDCOM only)
    if bk == "INTER_SWC" and getattr(ep, "transformer_chain", None):
        errors.append(
            f"INTER_SWC binding with transformer_chain is invalid: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 6. Simple type with is_array=True (conflicting flags)
    if is_array and not is_composite and not is_queued:
        # is_array without is_composite typically means it's a simple array
        # but we should check if binding supports it
        if bk == "UNCONNECTED":
            errors.append(
                f"UNCONNECTED binding with is_array=True has no effect: "
                f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
            )

    # 7. Trigger targets on non-triggerable bindings
    triggers = getattr(ep, "trigger_targets", None)
    if triggers and bk not in ("IOC", "INTER_SWC"):
        errors.append(
            f"trigger_targets on {bk} binding (should be IOC or INTER_SWC): "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 8. COM_SIGNAL_GROUP with is_queued (signal groups are typically unqueued)
    if bk == "COM_SIGNAL_GROUP" and is_queued:
        errors.append(
            f"COM_SIGNAL_GROUP with is_queued=True is unusual: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    # 9. LDCOM_TP with transformer chain (TP uses its own buffering)
    if bk == "LDCOM" and getattr(ep, "ldcom_api_type", "") == "LDCOM_TP" and getattr(ep, "transformer_chain", None):
        errors.append(
            f"LDCOM_TP with transformer_chain is not supported: "
            f"{ep.component_name}.{ep.port_name}.{ep.data_element_name}"
        )

    return errors


def _is_fn_backed_sr(ep: SwcDataEndpointModel, swc: Optional[SwcComponentModel] = None) -> bool:
    if not getattr(ep, "is_accessed", True):
        return False
    if getattr(ep, "is_pb_variant", False):
        return True
    if swc is not None and getattr(swc, "is_multi_instantiated", False):
        return True
    if ep.binding_kind == "IOC" or bool(getattr(ep, "ioc_targets", None)):
        return True
    if ep.is_queued and ep.binding_kind != "UNCONNECTED":
        return True
    if ep.binding_kind in ("COM", "COM_SIGNAL_GROUP", "LDCOM"):
        return True
    if ep.binding_kind == "INTER_SWC" and bool(ep.shared_var_name) and (
        ep.is_array or ep.is_composite or (ep.direction == "TX" and bool(getattr(ep, "trigger_targets", None)))
    ):
        return True
    if swc is not None and swc.is_service and ep.direction == "RX" and ep.binding_kind == "UNCONNECTED":
        return True
    return False


def _ldcom_ident(pdu_name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", pdu_name or "Unnamed")


def _emit_ldcom_externs(channels: Sequence[object]) -> List[str]:
    out: List[str] = []
    if not channels:
        return out
    out.extend([
        "#define RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED",
        '#include "Rte_MemMap.h"',
        "",
    ])
    for ch in channels:
        ident = _ldcom_ident(ch.pdu_name)
        bsz = max(1, int(getattr(ch, "buffer_size", 8) or 8))
        if ch.direction == "RX":
            if ch.is_queued:
                qlen = max(1, int(getattr(ch, "queue_length", 1) or 1))
                out.extend([
                    f"extern VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComRxQBuf_{ident}[{qlen}][{bsz}];",
                    f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComRxQLen_{ident}[{qlen}];",
                    f"extern VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQHead_{ident};",
                    f"extern VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQTail_{ident};",
                    f"extern VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQCount_{ident};",
                    f"extern VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComRxQLost_{ident};",
                ])
            else:
                out.extend([
                    f"extern VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComRxBuf_{ident}[{bsz}];",
                    f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComRxLen_{ident};",
                    f"extern VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComRxAvail_{ident};",
                ])
            if ch.api_type == "LDCOM_TP":
                out.extend([
                    f"extern VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComTpRxWork_{ident}[{bsz}];",
                    f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpRxExpected_{ident};",
                    f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpRxOffset_{ident};",
                    f"extern VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComTpRxActive_{ident};",
                ])
        elif ch.api_type == "LDCOM_TP" or ch.tx_confirmation_cbk or ch.trigger_transmit_cbk:
            out.extend([
                f"extern VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComTxBuf_{ident}[{bsz}];",
                f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTxLen_{ident};",
            ])
            if ch.api_type == "LDCOM_TP":
                out.extend([
                    f"extern VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpTxOffset_{ident};",
                    f"extern VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComTpTxBusy_{ident};",
                ])
    out.extend([
        "",
        "#define RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED",
        '#include "Rte_MemMap.h"',
        "",
    ])
    return out


def _is_fn_backed_mode_point(mp: SwcModePointModel) -> bool:
    if getattr(mp, "is_pb_variant", False):
        return True
    if mp.kind == "SWITCH":
        return True
    if mp.kind == "ACCESS" and getattr(mp, "has_state_machine", False) and bool(getattr(mp, "state_var_name", "")):
        return True
    return False


def _mode_c_type(mp: SwcModePointModel) -> str:
    mc = getattr(mp, "mode_c_type", "") or ""
    if mc:
        return mc
    decl = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
    return f"Rte_ModeType_{decl}"


def _mode_init_macro(mp: SwcModePointModel) -> str:
    if not mp.initial_mode:
        return "0U"
    decl = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
    swc_name = getattr(mp, "swc_type_name", "") or ""
    if swc_name and decl:
        return f"RTE_MODE_{swc_name}_{decl}_{mp.initial_mode}"
    mc = _mode_c_type(mp)
    if mc and not mc.startswith("Rte_ModeType_"):
        return f"RTE_MODE_{mc}_{mp.initial_mode}"
    return f"RTE_MODE_{decl}_{mp.initial_mode}"


def _sec_app_code(app_name: Optional[str]) -> Tuple[str, str]:
    if app_name:
        up = _guard_ident(app_name)
        return f"RTE_START_SEC_{up}_CODE", f"RTE_STOP_SEC_{up}_CODE"
    return "RTE_START_SEC_CODE", "RTE_STOP_SEC_CODE"


def _sec_var_init(app_name: Optional[str]) -> Tuple[str, str]:
    if app_name:
        return f"RTE_START_SEC_VAR_{app_name}_INIT_UNSPECIFIED", f"RTE_STOP_SEC_VAR_{app_name}_INIT_UNSPECIFIED"
    return "RTE_START_SEC_VAR_INIT_UNSPECIFIED", "RTE_STOP_SEC_VAR_INIT_UNSPECIFIED"


def _sec_var_zero_init(app_name: Optional[str]) -> Tuple[str, str]:
    if app_name:
        return (
            f"RTE_START_SEC_VAR_{app_name}_ZERO_INIT_UNSPECIFIED",
            f"RTE_STOP_SEC_VAR_{app_name}_ZERO_INIT_UNSPECIFIED",
        )
    return "RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED", "RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED"


def _sec_var_nocache_8bit(app_name: Optional[str]) -> Tuple[str, str]:
    if app_name:
        return (
            f"RTE_START_SEC_VAR_{app_name}_NOCACHE_ZERO_INIT_8BIT",
            f"RTE_STOP_SEC_VAR_{app_name}_NOCACHE_ZERO_INIT_8BIT",
        )
    return "RTE_START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT", "RTE_STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT"


def _sec_task_code(task_name: str) -> Tuple[str, str]:
    up = _guard_ident(task_name)
    return f"RTE_START_SEC_{up}_CODE", f"RTE_STOP_SEC_{up}_CODE"


def _rte_init_state_var(cid: int) -> str:
    return "Rte_InitState" if cid == 0 else f"Rte_InitState_{cid}"


def _collect_core_ids(model: RteProjectModel) -> List[int]:
    core_entries: List[Tuple[int, str]] = [
        (_core_id_from_suffix(suffix, idx), suffix)
        for idx, suffix in enumerate(model.os_cores)
    ]
    core_ids: List[int] = sorted(
        {c.core_id for c in model.swc_components}
        | {t.core_id for t in model.task_schedules}
        | {a.core_id for a in model.os_activations}
        | {0}
    )
    if model.meta.enable_multi_core and len(core_entries) > 1:
        core_ids = sorted(set(core_ids) | {cid for cid, _ in core_entries})
    return core_ids


def _core_app_map(model: RteProjectModel) -> Dict[int, str]:
    mapping: Dict[int, str] = {}
    for idx, app_name in enumerate(model.os_applications):
        cid = _core_id_from_suffix(app_name, idx)
        mapping.setdefault(cid, app_name)
    for t in model.task_schedules:
        if t.os_application:
            mapping.setdefault(t.core_id, t.os_application)
    for swc in model.swc_components:
        if swc.os_application:
            mapping.setdefault(swc.core_id, swc.os_application)
    if 0 not in mapping and model.os_applications:
        mapping[0] = model.os_applications[0]
    return mapping


def _apps_for_core(model: RteProjectModel, cid: int) -> List[str]:
    app_map: Dict[str, int] = {}
    for t in model.task_schedules:
        if t.os_application:
            app_map.setdefault(t.os_application, t.core_id)
    for swc in model.swc_components:
        if swc.os_application:
            app_map.setdefault(swc.os_application, swc.core_id)
    apps: List[str] = []
    for idx, app_name in enumerate(model.os_applications):
        inferred = app_map.get(app_name, _core_id_from_suffix(app_name, idx))
        if inferred == cid and app_name not in apps:
            apps.append(app_name)
    for app_name, ac in app_map.items():
        if ac == cid and app_name not in apps:
            apps.append(app_name)
    return apps


def _render_interrupt_lock_macros() -> List[str]:
    return [
        "#if defined(osDisableGlobalKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)",
        "# define Rte_DisableAllInterrupts() osDisableGlobalKM()",
        "#else",
        "# define Rte_DisableAllInterrupts() DisableAllInterrupts()",
        "#endif",
        "",
        "#if defined(osEnableGlobalKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)",
        "# define Rte_EnableAllInterrupts() osEnableGlobalKM()",
        "#else",
        "# define Rte_EnableAllInterrupts() EnableAllInterrupts()",
        "#endif",
        "",
        "#if defined(osDisableLevelKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)",
        "# define Rte_DisableOSInterrupts() osDisableLevelKM()",
        "#else",
        "# define Rte_DisableOSInterrupts() SuspendOSInterrupts()",
        "#endif",
        "",
        "#if defined(osEnableLevelKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)",
        "# define Rte_EnableOSInterrupts() osEnableLevelKM()",
        "#else",
        "# define Rte_EnableOSInterrupts() ResumeOSInterrupts()",
        "#endif",
        "",
    ]


def _render_timer_handling(model: RteProjectModel) -> List[str]:
    macros: List[CounterTickMacroModel] = list(getattr(model, "counter_tick_macros", []) or [])
    if not macros:
        return []
    lines: List[str] = [
        "/**********************************************************************************************************************",
        " * Timer handling",
        " *********************************************************************************************************************/",
        "",
    ]
    for cm in macros:
        cn = cm.counter_name
        lines.extend([
            f"#if defined OS_US2TICKS_{cn}",
            f"# define RTE_USEC_{cn} OS_US2TICKS_{cn}",
            "#else",
            f"# define RTE_USEC_{cn}(val) ((TickType)RTE_CONST_USEC_{cn}_##val)",
            "#endif",
            "",
            f"#if defined OS_MS2TICKS_{cn}",
            f"# define RTE_MSEC_{cn} OS_MS2TICKS_{cn}",
            "#else",
            f"# define RTE_MSEC_{cn}(val) ((TickType)RTE_CONST_MSEC_{cn}_##val)",
            "#endif",
            "",
            f"#if defined OS_SEC2TICKS_{cn}",
            f"# define RTE_SEC_{cn} OS_SEC2TICKS_{cn}",
            "#else",
            f"# define RTE_SEC_{cn}(val) ((TickType)RTE_CONST_SEC_{cn}_##val)",
            "#endif",
            "",
        ])
        for v in cm.usec_values:
            lines.append(f"#define RTE_CONST_USEC_{cn}_{v}U ({v}UL)")
        if cm.usec_values:
            lines.append("")
        for v in cm.msec_values:
            lines.append(f"#define RTE_CONST_MSEC_{cn}_{v}U ({v}UL)")
        if cm.msec_values:
            lines.append("")
        for v in cm.sec_values:
            lines.append(f"#define RTE_CONST_SEC_{cn}_{v}U ({v * 1000}UL)")
        if cm.sec_values:
            lines.append("")
    return lines


def _format_alarm_timing_args(a: object) -> Tuple[str, str]:
    cname = getattr(a, "counter_name", "") or ""
    off_ms = float(getattr(a, "offset_ms", 0.0) or 0.0)
    per_ms = float(getattr(a, "period_ms", 10.0) or 10.0)
    if cname:
        if per_ms >= 1000.0 and abs(per_ms % 1000.0) < 1e-6 and abs(off_ms % 1000.0) < 1e-6:
            off_u = int(round(off_ms / 1000.0))
            per_u = max(1, int(round(per_ms / 1000.0)))
            return f"RTE_SEC_{cname}({off_u}U) + (TickType)1U", f"RTE_SEC_{cname}({per_u}U)"
        if per_ms < 1.0 or abs(per_ms - round(per_ms)) > 1e-6 or (off_ms > 0.0 and abs(off_ms - round(off_ms)) > 1e-6):
            off_u = int(round(off_ms * 1000.0))
            per_u = max(1, int(round(per_ms * 1000.0)))
            return f"RTE_USEC_{cname}({off_u}U) + (TickType)1U", f"RTE_USEC_{cname}({per_u}U)"
        off_u = int(round(off_ms))
        per_u = max(1, int(round(per_ms)))
        return f"RTE_MSEC_{cname}({off_u}U) + (TickType)1U", f"RTE_MSEC_{cname}({per_u}U)"
    off_ticks = _alarm_offset_ticks(off_ms)
    per_ticks = max(1, int(round(per_ms)))
    return f"(TickType){off_ticks}U", f"(TickType){per_ticks}U"


def _merge_swc_models(instances: Sequence[SwcComponentModel]) -> SwcComponentModel:
    """Merge multiple prototype instances of the same SwcType for a unified ``Rte_<Swc>.h``."""
    first = instances[0]
    if len(instances) == 1:
        return first
    seen_reads: Dict[Tuple[str, str], SwcDataEndpointModel] = {}
    seen_writes: Dict[Tuple[str, str], SwcDataEndpointModel] = {}
    seen_calls: Dict[Tuple[str, str], SwcClientCallModel] = {}
    seen_modes: Dict[Tuple[str, str, str], SwcModePointModel] = {}
    seen_runs = {}
    seen_eas = {}
    seen_pims: Dict[str, SwcPimModel] = {}
    seen_irvs: Dict[str, SwcIrvModel] = {}
    seen_cal_params: Dict[str, SwcCalParamModel] = {}
    merged_lits: List[Tuple[str, int]] = []
    seen_lit_syms: Set[str] = set()
    merged_extra_mgs: Dict[str, SwcModePointModel] = {}
    merged_err_map: Dict[str, int] = {}
    merged_lim_map: Dict[str, str] = {}
    inst_names: List[str] = []
    het_eas: Set[str] = set()
    for inst in instances:
        if inst.instance_name and inst.instance_name not in inst_names:
            inst_names.append(inst.instance_name)
        for en in getattr(inst, "heterogeneous_eas", []) or []:
            het_eas.add(en)
        for r in inst.reads:
            k = (r.port_name, r.data_element_name)
            cur = seen_reads.get(k)
            if cur is None:
                seen_reads[k] = r
            elif (
                (getattr(r, "is_pb_variant", False) and not getattr(cur, "is_pb_variant", False))
                or (getattr(r, "is_accessed", True) and not getattr(cur, "is_accessed", True))
                or (r.is_queued and not cur.is_queued)
            ):
                seen_reads[k] = r
        for w in inst.writes:
            k = (w.port_name, w.data_element_name)
            cur = seen_writes.get(k)
            if cur is None:
                seen_writes[k] = w
            elif (
                (getattr(w, "is_pb_variant", False) and not getattr(cur, "is_pb_variant", False))
                or (getattr(w, "is_accessed", True) and not getattr(cur, "is_accessed", True))
                or (w.is_queued and not cur.is_queued)
            ):
                seen_writes[k] = w
        for c in inst.calls:
            k = (c.port_name, c.operation_name)
            cur = seen_calls.get(k)
            if (
                cur is None
                or (getattr(c, "is_pb_variant", False) and not getattr(cur, "is_pb_variant", False))
                or (c.connected and not cur.connected)
            ):
                seen_calls[k] = c
        for m in inst.mode_points:
            k = (m.port_name, m.mode_group_name, m.kind)
            cur = seen_modes.get(k)
            if (
                cur is None
                or (getattr(m, "is_pb_variant", False) and not getattr(cur, "is_pb_variant", False))
                or (getattr(m, "has_state_machine", False) and not getattr(cur, "has_state_machine", False))
            ):
                seen_modes[k] = m
        for rn in inst.runnables:
            seen_runs.setdefault(rn.entry_name, rn)
        for ea in inst.exclusive_areas:
            seen_eas.setdefault(ea.short_name, ea)
        for pm in getattr(inst, "pims", []) or []:
            seen_pims.setdefault(pm.short_name, pm)
        for irv in getattr(inst, "irvs", []) or []:
            seen_irvs.setdefault(irv.short_name, irv)
        for cp in getattr(inst, "cal_params", []) or []:
            cur_cp = seen_cal_params.get(cp.short_name)
            if cur_cp is None or (getattr(cp, "is_pb_variant", False) and not getattr(cur_cp, "is_pb_variant", False)):
                seen_cal_params[cp.short_name] = cp
        for sym, val in getattr(inst, "compu_literals", []) or []:
            if sym not in seen_lit_syms:
                seen_lit_syms.add(sym)
                merged_lits.append((sym, val))
        for emg in getattr(inst, "extra_mode_type_groups", []) or []:
            merged_extra_mgs.setdefault(emg.mode_decl_group_name or emg.mode_group_name, emg)
        for err_m, err_c in getattr(inst, "app_errors", []) or []:
            merged_err_map.setdefault(err_m, err_c)
        for lim_m, lim_v in getattr(inst, "type_limits", []) or []:
            merged_lim_map.setdefault(lim_m, lim_v)
    merged_limits = [
        (k, merged_lim_map[k])
        for k in sorted(
            merged_lim_map,
            key=lambda s: (s.rsplit("_", 1)[0], 0 if s.endswith("_LowerLimit") else 1, s),
        )
    ]
    all_inst_names = sorted({*(getattr(first, "instance_names", []) or []), *inst_names})
    return SwcComponentModel(
        instance_name=first.instance_name,
        swc_type_name=first.swc_type_name,
        is_service=first.is_service,
        os_application=first.os_application,
        core_id=first.core_id,
        memmap_header=first.memmap_header,
        reads=list(seen_reads.values()),
        writes=list(seen_writes.values()),
        calls=list(seen_calls.values()),
        mode_points=list(seen_modes.values()),
        runnables=list(seen_runs.values()),
        exclusive_areas=list(seen_eas.values()),
        pims=list(seen_pims.values()),
        irvs=list(seen_irvs.values()),
        compu_literals=merged_lits,
        extra_mode_type_groups=list(merged_extra_mgs.values()),
        app_errors=sorted(merged_err_map.items()),
        type_limits=merged_limits,
        generate_memmap_file=any(getattr(inst, "generate_memmap_file", True) for inst in instances),
        implementation_ref=first.implementation_ref,
        calibration_support_enabled=any(getattr(inst, "calibration_support_enabled", False) for inst in instances),
        supports_multiple_instantiation=any(getattr(inst, "supports_multiple_instantiation", False) for inst in instances),
        is_multi_instantiated=any(getattr(inst, "is_multi_instantiated", False) for inst in instances),
        instance_names=all_inst_names,
        cal_params=list(seen_cal_params.values()),
        heterogeneous_eas=sorted(het_eas),
    )


def render_rte_type_h_full(model: RteProjectModel) -> str:
    """Render full ``Rte_Type.h`` with topologically sorted AUTOSAR typedefs and core externs."""
    lines = _header_banner("Rte_Type.h", "Header file containing user defined AUTOSAR types and RTE structures")
    lines.extend([
        "",
        "#ifndef RTE_TYPE_H",
        "# define RTE_TYPE_H",
        "",
        '# include "Rte.h"',
        '# include "Rte_Cfg.h"',
        "",
        "# ifdef RTE_CORE",
        "typedef uint8 Rte_EventMaskType;",
        "# endif",
        "",
    ])

    for entry in model.rte_type_defs:
        guard = f"Rte_TypeDef_{entry.name}"
        lines.append(f"# ifndef {guard}")
        lines.append(f"#  define {guard}")
        if entry.category == "ARRAY":
            sz = entry.array_size or 1
            lines.append(f"typedef {entry.c_type} {entry.name}[{sz}];")
        elif entry.category in ("STRUCTURE", "UNION") and entry.fields:
            kw = "union" if entry.category == "UNION" else "struct"
            lines.append(f"typedef {kw}")
            lines.append("{")
            for fname, fc_type, fsize in entry.fields:
                if fsize is not None and fsize > 0:
                    lines.append(f"  {fc_type} {fname}[{fsize}];")
                else:
                    lines.append(f"  {fc_type} {fname};")
            lines.append(f"}} {entry.name};")
        else:
            lines.append(f"typedef {entry.c_type} {entry.name};")
        lines.append("# endif")
        lines.append("")

    # Composite struct default constant extern declarations
    const_inits = getattr(model, "const_initializers", []) or []
    if const_inits:
        lines.extend([
            "# define RTE_START_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])
        for ci in const_inits:
            lines.append(f"extern CONST({ci.c_type}, RTE_CONST) {ci.name};")
        lines.extend([
            "",
            "# define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])

    lines.extend([
        '# include "Rte_DataHandleType.h"',
        "",
    ])
    if getattr(model, "has_transformers", False):
        lines.extend([
            "# ifndef Rte_TypeDef_Rte_TransformerClass",
            "#  define Rte_TypeDef_Rte_TransformerClass",
            "typedef uint8 Rte_TransformerClass;",
            "#  define RTE_TRANSFORMER_UNSPECIFIED (0x00U)",
            "#  define RTE_TRANSFORMER_SERIALIZER  (0x01U)",
            "#  define RTE_TRANSFORMER_SAFETY      (0x02U)",
            "#  define RTE_TRANSFORMER_SECURITY    (0x03U)",
            "#  define RTE_TRANSFORMER_CUSTOM      (0xFFU)",
            "# endif",
            "",
            "# ifndef Rte_TypeDef_Rte_TransformerError",
            "#  define Rte_TypeDef_Rte_TransformerError",
            "typedef struct",
            "{",
            "  uint8 errorCode;",
            "  Rte_TransformerClass transformerClass;",
            "} Rte_TransformerError;",
            "# endif",
            "",
        ])
    lines.extend([
        "typedef unsigned int Rte_BitType;",
        "",
        "# define RTE_STATE_UNINIT     (0U)",
        "# define RTE_STATE_SCHM_START (1U)",
        "# define RTE_STATE_SCHM_INIT  (2U)",
        "# define RTE_STATE_INIT       (3U)",
        "",
    ])

    core_ids = _collect_core_ids(model)
    core_apps = _core_app_map(model)
    for cid in core_ids:
        start_s, stop_s = _sec_var_nocache_8bit(core_apps.get(cid))
        st_var = _rte_init_state_var(cid)
        lines.extend([
            f"# define {start_s}",
            '# include "Rte_MemMap.h"',
            f"extern volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) {st_var};",
        ])
        if cid == 0:
            lines.append("extern volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) Rte_StartTiming_InitState;")
        lines.extend([
            f"# define {stop_s}",
            '# include "Rte_MemMap.h"',
            "",
        ])

    # Internal RTE_CORE declarations: fallback mode types, queued ring buffers, shared buffers, mode machines
    queue_buffers = getattr(model, "queue_buffers", []) or []
    shared_buffers = getattr(model, "shared_buffers", []) or []
    mode_machines: List[Tuple[str, SwcModePointModel]] = []
    seen_mm: Set[str] = set()
    unmapped_mode_types: List[str] = []
    seen_umt: Set[str] = set()
    for swc in model.swc_components:
        for base_mp in swc.mode_points:
            mp_cands = [base_mp] + [vmp for _, vmp in (getattr(base_mp, "pb_variant_modes", []) or [])]
            for mp in mp_cands:
                mc = _mode_c_type(mp)
                decl = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
                if mc == f"Rte_ModeType_{decl}" and decl not in seen_umt:
                    seen_umt.add(decl)
                    unmapped_mode_types.append(decl)
                if mp.kind == "SWITCH" and getattr(mp, "has_state_machine", False) and mp.state_var_name:
                    if mp.state_var_name not in seen_mm:
                        seen_mm.add(mp.state_var_name)
                        mode_machines.append((swc.os_application, mp))

    if queue_buffers or shared_buffers or mode_machines or unmapped_mode_types:
        lines.append("# ifdef RTE_CORE")
        for decl in unmapped_mode_types:
            lines.extend([
                f"#  ifndef RTE_MODETYPE_{decl}",
                f"#   define RTE_MODETYPE_{decl}",
                f"typedef uint8 Rte_ModeType_{decl};",
                "#  endif",
            ])
        if unmapped_mode_types:
            lines.append("")

        if queue_buffers:
            lines.append("/* Queued S/R ring-buffer definitions */")
            for qb in queue_buffers:
                lines.extend([
                    "typedef struct",
                    "{",
                    f"  {qb.c_type} buf[{qb.queue_length}];",
                    "  uint16 head;",
                    "  uint16 tail;",
                    "  uint16 count;",
                    "  boolean overflow;",
                    f"}} {qb.type_name};",
                    f"extern VAR({qb.type_name}, RTE_VAR_ZERO_INIT) {qb.var_name};",
                    "",
                ])

        if shared_buffers:
            bufs_by_app: Dict[str, List[Any]] = {}
            for buf in shared_buffers:
                bufs_by_app.setdefault(buf.owner_os_application, []).append(buf)
            lines.append("/* Buffers for unqueued S/R */")
            for app_n in sorted(bufs_by_app):
                s_init, e_init = _sec_var_init(app_n)
                lines.extend([f"#  define {s_init}", '#  include "Rte_MemMap.h"'])
                for buf in bufs_by_app[app_n]:
                    lines.append(f"extern VAR({buf.c_type}, RTE_VAR_INIT) {buf.var_name};")
                lines.extend([f"#  define {e_init}", '#  include "Rte_MemMap.h"', ""])

        if mode_machines:
            mms_by_app: Dict[str, List[SwcModePointModel]] = {}
            for app_n, mp in mode_machines:
                mms_by_app.setdefault(app_n, []).append(mp)
            lines.append("/* Data structures for mode management */")
            for app_n in sorted(mms_by_app):
                s_init, e_init = _sec_var_init(app_n)
                lines.extend([f"#  define {s_init}", '#  include "Rte_MemMap.h"'])
                for mp in mms_by_app[app_n]:
                    lines.append(f"extern VAR({_mode_c_type(mp)}, RTE_VAR_INIT) {mp.state_var_name};")
                lines.extend([f"#  define {e_init}", '#  include "Rte_MemMap.h"', ""])

        lines.extend(["# endif /* RTE_CORE */", ""])

    lines.extend(["#endif /* RTE_TYPE_H */", ""])
    return "\n".join(lines)


def render_rte_data_handle_type_h(model: RteProjectModel) -> str:
    """Render ``Rte_DataHandleType.h`` for Phase 2 component contracts."""
    lines = _header_banner("Rte_DataHandleType.h", "Header file containing Data Handle type declarations")
    lines.extend([
        "",
        "#ifndef RTE_DATA_HANDLE_TYPE_H",
        "# define RTE_DATA_HANDLE_TYPE_H",
        "",
        '# include "Rte_Type.h"',
        "",
        "typedef struct",
        "{",
        "  uint8 _dummy;",
        "} Rte_DE_DummyType;",
        "",
        "#endif /* RTE_DATA_HANDLE_TYPE_H */",
        "",
    ])
    return "\n".join(lines)


def render_swc_type_h(swc: SwcComponentModel) -> str:
    """Render ``Components/Rte_<SwcType>_Type.h`` with component-scoped enums & mode constants."""
    fn = f"Rte_{swc.swc_type_name}_Type.h"
    guard = f"RTE_{_guard_ident(swc.swc_type_name)}_TYPE_H"
    lines = _header_banner(fn, f"Application types header file for SW-C '{swc.swc_type_name}'")
    lines.extend([
        "",
        f"#ifndef {guard}",
        f"# define {guard}",
        "",
        '# ifdef __cplusplus',
        'extern "C" {',
        "# endif",
        "",
        '# include "Rte_Type.h"',
        "",
    ])

    type_limits = list(getattr(swc, "type_limits", []) or [])
    compu_lits = list(getattr(swc, "compu_literals", []) or [])
    if type_limits or compu_lits:
        lines.append("# ifndef RTE_CORE")
        for sym, lit_val in type_limits:
            lines.append(f"#  ifndef {sym}")
            lines.append(f"#   define {sym} ({lit_val})")
            lines.append("#  endif")
        for sym, lit_val in compu_lits:
            lines.append(f"#  ifndef {sym}")
            lines.append(f"#   define {sym} ({lit_val}U)")
            lines.append("#  endif")
        lines.extend(["# endif /* RTE_CORE */", ""])

    seen_decl_groups: Set[str] = set()
    qual_owner = swc.swc_type_name or ""
    for mp in list(swc.mode_points) + list(getattr(swc, "extra_mode_type_groups", []) or []):
        decl_mg = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
        if not decl_mg or decl_mg in seen_decl_groups:
            continue
        seen_decl_groups.add(decl_mg)
        mc = _mode_c_type(mp)
        base_t = mc if (mc and not mc.startswith("Rte_ModeType_")) else "uint8"
        qual_pfx = f"{qual_owner}_{decl_mg}" if qual_owner else ""
        lines.extend([
            f"# ifndef RTE_MODETYPE_{decl_mg}",
            f"#  define RTE_MODETYPE_{decl_mg}",
            f"typedef {base_t} Rte_ModeType_{decl_mg};",
            "# endif",
        ])
        mvals = list(getattr(mp, "mode_values", []) or [])
        if not mvals:
            mvals = [(m, idx) for idx, m in enumerate(mp.modes)]
        for mname, mval in mvals:
            if qual_pfx:
                lines.append(f"# define RTE_MODE_{qual_pfx}_{mname} ({mval}U)")
            lines.append(f"# ifndef RTE_MODE_{decl_mg}_{mname}")
            lines.append(f"#  define RTE_MODE_{decl_mg}_{mname} ({mval}U)")
            lines.append("# endif")
        trans_val = (
            mp.on_transition_value
            if getattr(mp, "on_transition_value", None) is not None
            else len(mvals)
        )
        if qual_pfx:
            lines.append(f"# define RTE_TRANSITION_{qual_pfx} ({trans_val}U)")
        lines.append(f"# ifndef RTE_TRANSITION_{decl_mg}")
        lines.append(f"#  define RTE_TRANSITION_{decl_mg} ({trans_val}U)")
        lines.append("# endif")
        lines.append("")

    lines.extend([
        "# ifdef __cplusplus",
        "} /* extern \"C\" */",
        "# endif",
        "",
        f"#endif /* {guard} */",
        "",
    ])
    return "\n".join(lines)


def _cs_param_list_str(call: SwcClientCallModel, appl_var_macro: str) -> str:
    if not call.arguments:
        return "void"
    parts: List[str] = []
    for arg in call.arguments:
        d = (arg.direction or "IN").upper()
        if d == "OUT":
            parts.append(f"P2VAR({arg.c_type}, AUTOMATIC, {appl_var_macro}) {arg.name}")
        elif d == "INOUT":
            parts.append(f"P2VAR({arg.c_type}, AUTOMATIC, {appl_var_macro}) {arg.name}")
        else:
            parts.append(f"{arg.c_type} {arg.name}")
    return ", ".join(parts)


def _build_cds_layout(merged_swc: SwcComponentModel) -> List[Dict[str, Any]]:
    """Build deterministic canonical Component Data Structure slots shared by .h and .c."""
    swc_upper = _guard_ident(merged_swc.swc_type_name)
    appl_var = f"RTE_{swc_upper}_APPL_VAR"
    appl_data = f"RTE_{swc_upper}_APPL_DATA"
    slots: List[Dict[str, Any]] = []

    for pm in sorted(getattr(merged_swc, "pims", []) or [], key=lambda p: p.short_name):
        field = f"Pim_{pm.short_name}"
        slots.append({
            "kind": "PIM",
            "field": field,
            "decl": f"P2VAR({pm.c_type}, TYPEDEF, RTE_VAR_DEFAULT_RTE_PIM_GROUP) {field};",
            "key": pm.short_name,
        })

    for irv in sorted(getattr(merged_swc, "irvs", []) or [], key=lambda i: i.short_name):
        field = f"Irv_{irv.short_name}"
        slots.append({
            "kind": "IRV",
            "field": field,
            "decl": f"P2VAR({irv.c_type}, TYPEDEF, RTE_VAR_INIT) {field};",
            "key": irv.short_name,
        })

    for cp in sorted(getattr(merged_swc, "cal_params", []) or [], key=lambda c: c.short_name):
        if cp.is_shared:
            continue
        if getattr(cp, "is_pb_variant", False):
            ret_decl = (
                f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST)"
                if (cp.is_composite or cp.is_array)
                else cp.c_type
            )
            field = f"CDataFn_{cp.short_name}"
            slots.append({
                "kind": "CDATA_FN",
                "field": field,
                "decl": f"P2FUNC({ret_decl}, RTE_CODE, {field})(void);",
                "key": cp.short_name,
            })
        else:
            field = f"CData_{cp.short_name}"
            slots.append({
                "kind": "CDATA",
                "field": field,
                "decl": f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST) {field};",
                "key": cp.short_name,
            })

    acc_reads: Dict[Tuple[str, str], SwcDataEndpointModel] = {}
    for ep in merged_swc.reads:
        if getattr(ep, "is_accessed", True):
            acc_reads.setdefault((ep.port_name, ep.data_element_name), ep)
    for k in sorted(acc_reads):
        ep = acc_reads[k]
        prefix = "Receive" if ep.is_queued else "Read"
        field = f"{prefix}_{ep.port_name}_{ep.data_element_name}"
        param_decl = (
            f"{ep.c_type} data"
            if ep.is_array
            else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
        )
        slots.append({
            "kind": "SR_READ",
            "field": field,
            "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {field})({param_decl});",
            "key": k,
            "prefix": prefix,
        })

    acc_writes: Dict[Tuple[str, str], SwcDataEndpointModel] = {}
    for ep in merged_swc.writes:
        if getattr(ep, "is_accessed", True):
            acc_writes.setdefault((ep.port_name, ep.data_element_name), ep)
    for k in sorted(acc_writes):
        ep = acc_writes[k]
        prefix = "Send" if ep.is_queued else "Write"
        field = f"{prefix}_{ep.port_name}_{ep.data_element_name}"
        param_decl = (
            f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
            if (ep.is_composite and not ep.is_array)
            else f"{ep.c_type} data"
        )
        slots.append({
            "kind": "SR_WRITE",
            "field": field,
            "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {field})({param_decl});",
            "key": k,
            "prefix": prefix,
        })

    unique_calls: Dict[Tuple[str, str], SwcClientCallModel] = {}
    for c in merged_swc.calls:
        unique_calls.setdefault((c.port_name, c.operation_name), c)
    for k in sorted(unique_calls):
        call = unique_calls[k]
        field = f"Call_{call.port_name}_{call.operation_name}"
        params_s = _cs_param_list_str(call, appl_var)
        slots.append({
            "kind": "CS_CALL",
            "field": field,
            "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {field})({params_s});",
            "key": k,
        })

    unique_modes: Dict[Tuple[str, str, str], SwcModePointModel] = {}
    for mp in merged_swc.mode_points:
        unique_modes.setdefault((mp.port_name, mp.mode_group_name, mp.kind), mp)
    for k in sorted(unique_modes):
        mp = unique_modes[k]
        mc = _mode_c_type(mp)
        if mp.kind == "SWITCH":
            field = f"Switch_{mp.port_name}_{mp.mode_group_name}"
            decl = f"P2FUNC(Std_ReturnType, RTE_CODE, {field})({mc} nextMode);"
        else:
            field = f"Mode_{mp.port_name}_{mp.mode_group_name}"
            decl = f"P2FUNC({mc}, RTE_CODE, {field})(void);"
        slots.append({
            "kind": "MODE",
            "field": field,
            "decl": decl,
            "key": k,
            "mode_kind": mp.kind,
        })

    for ea_name in sorted(getattr(merged_swc, "heterogeneous_eas", []) or []):
        f_ent = f"Enter_{ea_name}"
        f_ext = f"Exit_{ea_name}"
        slots.append({
            "kind": "EA_ENTER",
            "field": f_ent,
            "decl": f"P2FUNC(void, RTE_CODE, {f_ent})(void);",
            "key": ea_name,
        })
        slots.append({
            "kind": "EA_EXIT",
            "field": f_ext,
            "decl": f"P2FUNC(void, RTE_CODE, {f_ext})(void);",
            "key": ea_name,
        })

    if not slots:
        slots.append({
            "kind": "DUMMY",
            "field": "_dummy",
            "decl": "uint8 _dummy;",
            "key": "_dummy",
        })
    return slots


def render_swc_h(
    swc: SwcComponentModel,
    shared_buffers_for_swc: Optional[Sequence[SwcDataEndpointModel]] = None,
    model: Optional[RteProjectModel] = None,
) -> str:
    """Render Phase 2 contract header ``Components/Rte_<SwcType>.h``."""
    fn = f"Rte_{swc.swc_type_name}.h"
    swc_upper = _guard_ident(swc.swc_type_name)
    guard = f"RTE_{swc_upper}_H"
    appl_var = f"RTE_{swc_upper}_APPL_VAR"
    appl_data = f"RTE_{swc_upper}_APPL_DATA"
    code_sec = f"{swc.swc_type_name}_START_SEC_CODE"
    stop_sec = f"{swc.swc_type_name}_STOP_SEC_CODE"
    memmap_hdr = swc.memmap_header or f"{swc.swc_type_name}_MemMap.h"
    is_multi = bool(getattr(swc, "is_multi_instantiated", False))

    lines = _header_banner(fn, f"Application header file for SW-C '{swc.swc_type_name}'")
    lines.extend([
        "",
        f"#ifndef {guard}",
        f"# define {guard}",
        "",
        "# ifndef RTE_CORE",
        "#  ifdef RTE_APPLICATION_HEADER_FILE",
        "#   error Multiple application header files included.",
        "#  endif",
        "#  define RTE_APPLICATION_HEADER_FILE",
        "#  ifndef RTE_PTR2ARRAYBASETYPE_PASSING",
        "#   define RTE_PTR2ARRAYBASETYPE_PASSING",
        "#  endif",
        "# endif",
        "",
        "# ifdef __cplusplus",
        'extern "C" {',
        "# endif",
        "",
        f'# include "Rte_{swc.swc_type_name}_Type.h"',
        '# include "Rte_DataHandleType.h"',
        '# include "Rte_Hook.h"',
        "",
    ])

    acc_reads = [ep for ep in swc.reads if getattr(ep, "is_accessed", True)]
    acc_writes = [ep for ep in swc.writes if getattr(ep, "is_accessed", True)]
    pims = getattr(swc, "pims", []) or []
    irvs = getattr(swc, "irvs", []) or []
    cal_params = getattr(swc, "cal_params", []) or []
    het_eas = set(getattr(swc, "heterogeneous_eas", []) or [])

    if is_multi:
        cds_slots = _build_cds_layout(swc)
        inst_names = list(getattr(swc, "instance_names", []) or []) or [swc.instance_name]
        lines.extend([
            "# ifndef RTE_INSTANCECONSTP2CONST",
            "#  define RTE_INSTANCECONSTP2CONST CONSTP2CONST",
            "# endif",
            "# ifndef P2FUNC",
            "#  define P2FUNC(rettype, ptrclass, fctname) rettype (* fctname)",
            "# endif",
            "",
            f"struct Rte_CDS_{swc.swc_type_name}",
            "{",
            *[f"  {slot['decl']}" for slot in cds_slots],
            "};",
            f"typedef struct Rte_CDS_{swc.swc_type_name} Rte_CDS_{swc.swc_type_name};",
            f"typedef RTE_INSTANCECONSTP2CONST(struct Rte_CDS_{swc.swc_type_name}, TYPEDEF, RTE_CONST) Rte_Instance_{swc.swc_type_name};",
            "# ifndef RTE_CORE",
            f"typedef Rte_Instance_{swc.swc_type_name} Rte_Instance;",
            "# endif",
            "",
            "# define RTE_START_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
            *[
                f"extern CONSTP2CONST(struct Rte_CDS_{swc.swc_type_name}, RTE_CONST, RTE_CONST) Rte_Inst_{_c_ident(iname)};"
                for iname in inst_names
            ],
            "",
            "# define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])

    extern_cals = [
        cp
        for cp in cal_params
        if ((not is_multi) or cp.is_shared) and not getattr(cp, "is_pb_variant", False)
    ]
    if extern_cals:
        lines.extend([
            "# define RTE_START_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])
        for cp in extern_cals:
            lines.append(f"extern CONST({cp.c_type}, RTE_CONST) {cp.var_name};")
        lines.extend([
            "",
            "# define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])

    if not is_multi:
        buf_owner_by_var: Dict[str, str] = {}
        if model is not None:
            for sb in getattr(model, "shared_buffers", []) or []:
                buf_owner_by_var[sb.var_name] = sb.owner_os_application

        # Shared inter-SWC variables visible when !RTE_CORE for inline macro implementation
        shared_vars: Dict[str, SwcDataEndpointModel] = {}
        for ep in list(acc_reads) + list(acc_writes) + list(shared_buffers_for_swc or []):
            if (
                ep.binding_kind == "INTER_SWC"
                and ep.shared_var_name
                and not ep.is_array
                and not (ep.direction == "TX" and _is_fn_backed_sr(ep, swc))
                and not (ep.direction == "RX" and _is_fn_backed_sr(ep, swc))
            ):
                shared_vars.setdefault(ep.shared_var_name, ep)

        if shared_vars:
            vars_by_app: Dict[str, List[Tuple[str, SwcDataEndpointModel]]] = {}
            for vname in sorted(shared_vars):
                ep = shared_vars[vname]
                owner_app = buf_owner_by_var.get(vname, swc.os_application if ep.direction == "TX" else "")
                vars_by_app.setdefault(owner_app, []).append((vname, ep))
            lines.append("# ifndef RTE_CORE")
            for app_n in sorted(vars_by_app):
                s_var, e_var = _sec_var_init(app_n)
                lines.extend([
                    f"#  define {s_var}",
                    '#  include "Rte_MemMap.h"',
                    "",
                ])
                for vname, ep in vars_by_app[app_n]:
                    lines.append(f"extern VAR({ep.c_type}, RTE_VAR_INIT) {vname};")
                lines.extend([
                    "",
                    f"#  define {e_var}",
                    '#  include "Rte_MemMap.h"',
                ])
            lines.extend(["# endif /* !defined(RTE_CORE) */", ""])

        # Inter-Runnable Variable (IRV) extern declarations
        if irvs:
            s_irv, e_irv = _sec_var_init(swc.os_application)
            lines.extend([
                f"# define {s_irv}",
                '# include "Rte_MemMap.h"',
                "",
            ])
            for irv in irvs:
                lines.append(f"extern VAR({irv.c_type}, RTE_VAR_INIT) {irv.var_name};")
            lines.extend([
                "",
                f"# define {e_irv}",
                '# include "Rte_MemMap.h"',
                "",
            ])

        # Per-Instance Memory (PIM) extern declarations
        if pims:
            lines.extend([
                "# ifndef RTE_MICROSAR_PIM_EXPORT",
                "#  define RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED",
                '#  include "Rte_MemMap.h"',
                "",
            ])
            for pm in pims:
                lines.append(f"extern VAR({pm.c_type}, RTE_VAR_DEFAULT_RTE_PIM_GROUP) {pm.var_name};")
            lines.extend([
                "",
                "#  define RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED",
                '#  include "Rte_MemMap.h"',
                "# endif",
                "",
            ])

    # Init value macros (scalar types with explicit ComSpec INIT-VALUE, including unaccessed ports)
    scalar_init_eps = [
        ep
        for ep in list(swc.writes) + list(swc.reads)
        if getattr(ep, "has_init_value", True)
        and not ep.is_array
        and not ep.is_composite
        and not (ep.init_value or "").startswith("{")
    ]
    if scalar_init_eps:
        lines.append("# ifndef RTE_CORE")
        for ep in sorted(scalar_init_eps, key=lambda e: (e.port_name, e.data_element_name)):
            lines.append(f"#  define Rte_InitValue_{ep.port_name}_{ep.data_element_name} ({ep.init_value})")
        lines.extend(["# endif", ""])

    fn_irvs = [irv for irv in irvs if irv.is_composite or irv.is_array]
    pb_cals = [cp for cp in cal_params if getattr(cp, "is_pb_variant", False)]
    if is_multi:
        if fn_irvs or pb_cals:
            s_code, e_code = _sec_app_code(swc.os_application)
            inst_param = f"Rte_Instance_{swc.swc_type_name} self"
            inst_names = list(getattr(swc, "instance_names", []) or []) or [swc.instance_name]
            lines.extend([
                f"# define {s_code}",
                '# include "Rte_MemMap.h"',
                "",
            ])
            for irv in fn_irvs:
                for r_name in irv.reader_runnables:
                    full_fn = f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}"
                    if irv.is_array:
                        lines.append(f"FUNC(void, RTE_CODE) {full_fn}({inst_param}, {irv.c_type} data);")
                    else:
                        lines.append(f"FUNC({irv.c_type}, RTE_CODE) {full_fn}({inst_param});")
                for w_name in irv.writer_runnables:
                    full_fn = f"Rte_IrvWrite_{swc.swc_type_name}_{w_name}_{irv.short_name}"
                    if irv.is_array:
                        lines.append(f"FUNC(void, RTE_CODE) {full_fn}({inst_param}, {irv.c_type} data);")
                    else:
                        lines.append(
                            f"FUNC(void, RTE_CODE) {full_fn}({inst_param}, P2CONST({irv.c_type}, AUTOMATIC, {appl_data}) data);"
                        )
            for cp in pb_cals:
                ret_decl = (
                    f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST)"
                    if (cp.is_composite or cp.is_array)
                    else cp.c_type
                )
                if cp.is_shared:
                    lines.append(f"FUNC({ret_decl}, RTE_CODE) Rte_CData_{swc.swc_type_name}_{cp.short_name}(void);")
                else:
                    for iname in inst_names:
                        lines.append(f"FUNC({ret_decl}, RTE_CODE) Rte_CData_{_c_ident(iname)}_{cp.short_name}(void);")
            lines.extend([
                "",
                f"# define {e_code}",
                '# include "Rte_MemMap.h"',
                "",
            ])

        lines.append("# ifndef RTE_CORE")
        nonqueued_reads = [ep for ep in acc_reads if not ep.is_queued]
        queued_reads = [ep for ep in acc_reads if ep.is_queued]
        nonqueued_writes = [ep for ep in acc_writes if not ep.is_queued]
        queued_writes = [ep for ep in acc_writes if ep.is_queued]

        if nonqueued_reads:
            lines.append("/* Rte_Read_<p>_<d> */")
            for ep in nonqueued_reads:
                lines.append(
                    f"#  define Rte_Read_{ep.port_name}_{ep.data_element_name}(self, data) "
                    f"((self)->Read_{ep.port_name}_{ep.data_element_name}(data))"
                )
        if queued_reads:
            lines.extend(["", "/* Rte_Receive_<p>_<d> */"])
            for ep in queued_reads:
                lines.append(
                    f"#  define Rte_Receive_{ep.port_name}_{ep.data_element_name}(self, data) "
                    f"((self)->Receive_{ep.port_name}_{ep.data_element_name}(data))"
                )
        if nonqueued_writes:
            lines.extend(["", "/* Rte_Write_<p>_<d> */"])
            for ep in nonqueued_writes:
                lines.append(
                    f"#  define Rte_Write_{ep.port_name}_{ep.data_element_name}(self, data) "
                    f"((self)->Write_{ep.port_name}_{ep.data_element_name}(data))"
                )
        if queued_writes:
            lines.extend(["", "/* Rte_Send_<p>_<d> */"])
            for ep in queued_writes:
                lines.append(
                    f"#  define Rte_Send_{ep.port_name}_{ep.data_element_name}(self, data) "
                    f"((self)->Send_{ep.port_name}_{ep.data_element_name}(data))"
                )
        if swc.calls:
            lines.extend(["", "/* Rte_Call_<p>_<o> */"])
            for call in swc.calls:
                if call.arguments:
                    arg_names = ", ".join(f"arg{i + 1}" for i in range(len(call.arguments)))
                    fwd_args = ", ".join(f"(arg{i + 1})" for i in range(len(call.arguments)))
                    lines.append(
                        f"#  define Rte_Call_{call.port_name}_{call.operation_name}(self, {arg_names}) "
                        f"((self)->Call_{call.port_name}_{call.operation_name}({fwd_args}))"
                    )
                else:
                    lines.append(
                        f"#  define Rte_Call_{call.port_name}_{call.operation_name}(self) "
                        f"((self)->Call_{call.port_name}_{call.operation_name}())"
                    )
        if swc.mode_points:
            lines.extend(["", "/* Rte_Mode / Rte_Switch */"])
            for mp in swc.mode_points:
                if mp.kind == "SWITCH":
                    lines.append(
                        f"#  define Rte_Switch_{mp.port_name}_{mp.mode_group_name}(self, data) "
                        f"((self)->Switch_{mp.port_name}_{mp.mode_group_name}(data))"
                    )
                else:
                    lines.append(
                        f"#  define Rte_Mode_{mp.port_name}_{mp.mode_group_name}(self) "
                        f"((self)->Mode_{mp.port_name}_{mp.mode_group_name}())"
                    )
        if irvs:
            lines.extend(["", "/* Rte_IrvRead / Rte_IrvWrite */"])
            for irv in irvs:
                for r_name in irv.reader_runnables:
                    if irv.is_array:
                        lines.append(
                            f"#  define Rte_IrvRead_{r_name}_{irv.short_name}(self, data) "
                            f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}((self), (data))"
                        )
                    elif irv.is_composite:
                        lines.append(
                            f"#  define Rte_IrvRead_{r_name}_{irv.short_name}(self) "
                            f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}(self)"
                        )
                    else:
                        lines.append(
                            f"#  define Rte_IrvRead_{r_name}_{irv.short_name}(self) (*((self)->Irv_{irv.short_name}))"
                        )
                for w_name in irv.writer_runnables:
                    if irv.is_composite or irv.is_array:
                        lines.append(
                            f"#  define Rte_IrvWrite_{w_name}_{irv.short_name}(self, data) "
                            f"Rte_IrvWrite_{swc.swc_type_name}_{w_name}_{irv.short_name}((self), (data))"
                        )
                    else:
                        lines.append(
                            f"#  define Rte_IrvWrite_{w_name}_{irv.short_name}(self, data) "
                            f"(*((self)->Irv_{irv.short_name}) = (data))"
                        )
        if pims:
            lines.extend(["", "/* Rte_Pim */"])
            for pm in pims:
                lines.append(f"#  define Rte_Pim_{pm.short_name}(self) ((self)->Pim_{pm.short_name})")
        if cal_params:
            lines.extend(["", "/* Rte_CData */"])
            for cp in cal_params:
                if cp.is_shared:
                    if getattr(cp, "is_pb_variant", False):
                        lines.append(
                            f"#  define Rte_CData_{cp.short_name}(self) ((void)(self), Rte_CData_{swc.swc_type_name}_{cp.short_name}())"
                        )
                    else:
                        expr = f"&{cp.var_name}" if (cp.is_composite or cp.is_array) else cp.var_name
                        lines.append(f"#  define Rte_CData_{cp.short_name}(self) ((void)(self), {expr})")
                else:
                    if getattr(cp, "is_pb_variant", False):
                        lines.append(f"#  define Rte_CData_{cp.short_name}(self) ((self)->CDataFn_{cp.short_name}())")
                    elif cp.is_composite or cp.is_array:
                        lines.append(f"#  define Rte_CData_{cp.short_name}(self) ((self)->CData_{cp.short_name})")
                    else:
                        lines.append(f"#  define Rte_CData_{cp.short_name}(self) (*((self)->CData_{cp.short_name}))")
        if swc.exclusive_areas:
            lines.extend(["", "/* Rte_Enter / Rte_Exit */"])
            for ea in swc.exclusive_areas:
                if ea.short_name in het_eas:
                    lines.append(f"#  define Rte_Enter_{ea.short_name}(self) ((self)->Enter_{ea.short_name}())")
                    lines.append(f"#  define Rte_Exit_{ea.short_name}(self) ((self)->Exit_{ea.short_name}())")
                else:
                    enter_expr, exit_expr = _exclusive_area_expr(ea)
                    lines.append(f"#  define Rte_Enter_{ea.short_name}(self) ((void)(self), {enter_expr})")
                    lines.append(f"#  define Rte_Exit_{ea.short_name}(self) ((void)(self), {exit_expr})")

        lines.extend(["# endif /* !defined(RTE_CORE) */", ""])
    else:
        # Function prototypes for COM, queued, triggered/composite INTER_SWC, composite IRV, mode, and connected C/S
        fn_reads = [ep for ep in acc_reads if _is_fn_backed_sr(ep, swc)]
        fn_writes = [ep for ep in acc_writes if _is_fn_backed_sr(ep, swc)]
        connected_calls = [c for c in swc.calls if c.connected or getattr(c, "is_pb_variant", False)]
        unconnected_calls = [c for c in swc.calls if not c.connected and not getattr(c, "is_pb_variant", False)]
        fn_modes = [mp for mp in swc.mode_points if _is_fn_backed_mode_point(mp)]
        if fn_reads or fn_writes or connected_calls or fn_irvs or fn_modes or pb_cals:
            s_code, e_code = _sec_app_code(swc.os_application)
            lines.extend([
                f"# define {s_code}",
                '# include "Rte_MemMap.h"',
                "",
            ])
            for ep in fn_reads:
                prefix = "Rte_Receive" if ep.is_queued else "Rte_Read"
                full_fn = f"{prefix}_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
                if ep.is_array:
                    lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}({ep.c_type} data);")
                else:
                    lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data);")
            for ep in fn_writes:
                prefix = "Rte_Send" if ep.is_queued else "Rte_Write"
                full_fn = f"{prefix}_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
                if ep.is_composite and not ep.is_array:
                    lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}(P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data);")
                else:
                    lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}({ep.c_type} data);")
            for call in connected_calls:
                full_fn = f"Rte_Call_{swc.swc_type_name}_{call.port_name}_{call.operation_name}"
                params_s = _cs_param_list_str(call, appl_var)
                lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}({params_s});")
            for irv in fn_irvs:
                for r_name in irv.reader_runnables:
                    full_fn = f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}"
                    if irv.is_array:
                        lines.append(f"FUNC(void, RTE_CODE) {full_fn}({irv.c_type} data);")
                    else:
                        lines.append(f"FUNC({irv.c_type}, RTE_CODE) {full_fn}(void);")
                for w_name in irv.writer_runnables:
                    full_fn = f"Rte_IrvWrite_{swc.swc_type_name}_{w_name}_{irv.short_name}"
                    if irv.is_array:
                        lines.append(f"FUNC(void, RTE_CODE) {full_fn}({irv.c_type} data);")
                    else:
                        lines.append(f"FUNC(void, RTE_CODE) {full_fn}(P2CONST({irv.c_type}, AUTOMATIC, {appl_data}) data);")
            for mp in fn_modes:
                mc = _mode_c_type(mp)
                if mp.kind == "SWITCH":
                    full_fn = f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                    lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}({mc} nextMode);")
                else:
                    full_fn = f"Rte_Mode_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                    lines.append(f"FUNC({mc}, RTE_CODE) {full_fn}(void);")
            for cp in pb_cals:
                ret_decl = (
                    f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST)"
                    if (cp.is_composite or cp.is_array)
                    else cp.c_type
                )
                lines.append(f"FUNC({ret_decl}, RTE_CODE) Rte_CData_{swc.swc_type_name}_{cp.short_name}(void);")
            lines.extend([
                "",
                f"# define {e_code}",
                '# include "Rte_MemMap.h"',
                "",
            ])

        # Shorthand macros & inline shared/unconnected macros under !RTE_CORE
        lines.append("# ifndef RTE_CORE")
        nonqueued_reads = [ep for ep in acc_reads if not ep.is_queued]
        queued_reads = [ep for ep in acc_reads if ep.is_queued]
        nonqueued_writes = [ep for ep in acc_writes if not ep.is_queued]
        queued_writes = [ep for ep in acc_writes if ep.is_queued]

        lines.append("/* Rte_Read_<p>_<d> */")
        for ep in nonqueued_reads:
            short_m = f"Rte_Read_{ep.port_name}_{ep.data_element_name}"
            full_m = f"Rte_Read_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
            lines.append(f"#  define {short_m} {full_m}")
            if _is_fn_backed_sr(ep, swc):
                continue
            if ep.binding_kind == "INTER_SWC" and ep.shared_var_name:
                if not ep.is_array:
                    lines.append(f"#  define {full_m}(data) (*(data) = {ep.shared_var_name}, ((Std_ReturnType)RTE_E_OK))")
            elif ep.binding_kind == "UNCONNECTED":
                if ep.is_array or (ep.init_value or "").startswith("{"):
                    lines.append(f"#  define {full_m}(data) ((void)(data), (Std_ReturnType)RTE_E_UNCONNECTED)")
                else:
                    lines.append(f"#  define {full_m}(data) (*(data) = ({ep.init_value}), ((Std_ReturnType)RTE_E_UNCONNECTED))")

        if queued_reads:
            lines.append("")
            lines.append("/* Rte_Receive_<p>_<d> */")
            for ep in queued_reads:
                short_m = f"Rte_Receive_{ep.port_name}_{ep.data_element_name}"
                full_m = f"Rte_Receive_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
                lines.append(f"#  define {short_m} {full_m}")
                if _is_fn_backed_sr(ep, swc):
                    continue
                if ep.binding_kind == "UNCONNECTED":
                    if ep.is_array or (ep.init_value or "").startswith("{"):
                        lines.append(f"#  define {full_m}(data) ((void)(data), (Std_ReturnType)RTE_E_UNCONNECTED)")
                    else:
                        lines.append(f"#  define {full_m}(data) (*(data) = ({ep.init_value}), ((Std_ReturnType)RTE_E_UNCONNECTED))")

        lines.append("")
        lines.append("/* Rte_Write_<p>_<d> */")
        for ep in nonqueued_writes:
            short_m = f"Rte_Write_{ep.port_name}_{ep.data_element_name}"
            full_m = f"Rte_Write_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
            lines.append(f"#  define {short_m} {full_m}")
            if _is_fn_backed_sr(ep, swc):
                continue
            if ep.binding_kind == "INTER_SWC" and ep.shared_var_name:
                lines.append(f"#  define {full_m}(data) ({ep.shared_var_name} = (data), ((Std_ReturnType)RTE_E_OK))")
            elif ep.binding_kind == "UNCONNECTED":
                lines.append(f"#  define {full_m}(data) ((void)(data), (Std_ReturnType)RTE_E_OK)")

        if queued_writes:
            lines.append("")
            lines.append("/* Rte_Send_<p>_<d> */")
            for ep in queued_writes:
                short_m = f"Rte_Send_{ep.port_name}_{ep.data_element_name}"
                full_m = f"Rte_Send_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
                lines.append(f"#  define {short_m} {full_m}")
                if _is_fn_backed_sr(ep, swc):
                    continue
                if ep.binding_kind == "UNCONNECTED":
                    lines.append(f"#  define {full_m}(data) ((void)(data), (Std_ReturnType)RTE_E_OK)")

        if connected_calls or unconnected_calls:
            lines.append("")
            lines.append("/* Rte_Call_<p>_<o> */")
            for call in connected_calls:
                short_m = f"Rte_Call_{call.port_name}_{call.operation_name}"
                full_m = f"Rte_Call_{swc.swc_type_name}_{call.port_name}_{call.operation_name}"
                lines.append(f"#  define {short_m} {full_m}")
            for call in unconnected_calls:
                arg_sig = ", ".join(f"arg{i + 1}" for i in range(len(call.arguments)))
                lines.append(f"#  define Rte_Call_{call.port_name}_{call.operation_name}({arg_sig}) (RTE_E_UNCONNECTED)")

        if swc.mode_points:
            lines.append("")
            lines.append("/* Rte_Mode / Rte_Switch */")
            for mp in swc.mode_points:
                if mp.kind == "SWITCH":
                    lines.append(
                        f"#  define Rte_Switch_{mp.port_name}_{mp.mode_group_name} "
                        f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                    )
                elif _is_fn_backed_mode_point(mp):
                    lines.append(
                        f"#  define Rte_Mode_{mp.port_name}_{mp.mode_group_name} "
                        f"Rte_Mode_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                    )
                else:
                    lines.append(f"#  define Rte_Mode_{mp.port_name}_{mp.mode_group_name}() ({_mode_init_macro(mp)})")

        if irvs:
            lines.append("")
            lines.append("/* Rte_IrvRead / Rte_IrvWrite */")
            for irv in irvs:
                for r_name in irv.reader_runnables:
                    if irv.is_composite or irv.is_array:
                        lines.append(
                            f"#  define Rte_IrvRead_{r_name}_{irv.short_name} "
                            f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}"
                        )
                    else:
                        lines.append(f"#  define Rte_IrvRead_{r_name}_{irv.short_name}() {irv.var_name}")
                for w_name in irv.writer_runnables:
                    if irv.is_composite or irv.is_array:
                        lines.append(
                            f"#  define Rte_IrvWrite_{w_name}_{irv.short_name} "
                            f"Rte_IrvWrite_{swc.swc_type_name}_{w_name}_{irv.short_name}"
                        )
                    else:
                        lines.append(f"#  define Rte_IrvWrite_{w_name}_{irv.short_name}(data) ({irv.var_name} = (data))")

        if pims:
            lines.append("")
            lines.append("/* Rte_Pim */")
            for pm in pims:
                lines.append(f"#  define Rte_Pim_{pm.short_name}() (&{pm.var_name})")

        if cal_params:
            lines.append("")
            lines.append("/* Rte_CData */")
            for cp in cal_params:
                if getattr(cp, "is_pb_variant", False):
                    lines.append(f"#  define Rte_CData_{cp.short_name}() Rte_CData_{swc.swc_type_name}_{cp.short_name}()")
                else:
                    expr = f"(&{cp.var_name})" if (cp.is_composite or cp.is_array) else cp.var_name
                    lines.append(f"#  define Rte_CData_{cp.short_name}() {expr}")

        if swc.exclusive_areas:
            lines.append("")
            lines.append("/* Rte_Enter / Rte_Exit */")
            for ea in swc.exclusive_areas:
                enter_expr, exit_expr = _exclusive_area_expr(ea)
                lines.append(f"#  define Rte_Enter_{ea.short_name}() {enter_expr}")
                lines.append(f"#  define Rte_Exit_{ea.short_name}() {exit_expr}")

        lines.extend(["# endif /* !defined(RTE_CORE) */", ""])

    # Runnable entities
    if swc.runnables:
        lines.extend([
            f"# define {code_sec}",
            f'# include "{memmap_hdr}"',
            "",
            "# ifndef RTE_CORE",
        ])
        for rn in swc.runnables:
            lines.append(f"#  define RTE_RUNNABLE_{rn.short_name} {rn.entry_name}")
        lines.extend(["# endif", ""])
        for rn in swc.runnables:
            params: List[str] = []
            if is_multi:
                params.append(f"Rte_Instance_{swc.swc_type_name} self")
            for idx, pt in enumerate(getattr(rn, "port_arg_types", []) or []):
                params.append(f"{pt} parg{idx}")
            for arg in getattr(rn, "arguments", []) or []:
                d = (arg.direction or "IN").upper()
                if d in ("OUT", "INOUT"):
                    params.append(f"P2VAR({arg.c_type}, AUTOMATIC, {appl_var}) {arg.name}")
                else:
                    params.append(f"{arg.c_type} {arg.name}")
            param_s = ", ".join(params) if params else "void"
            ret_t = getattr(rn, "return_type", "void") or "void"
            lines.append(f"FUNC({ret_t}, {swc.swc_type_name}_CODE) {rn.entry_name}({param_s});")
        lines.extend([
            "",
            f"# define {stop_sec}",
            f'# include "{memmap_hdr}"',
            "",
        ])

    app_errors = list(getattr(swc, "app_errors", []) or [])
    if app_errors:
        lines.extend([
            "# ifndef RTE_CORE",
            "/* Application errors */",
        ])
        for err_macro, err_code in app_errors:
            lines.append(f"#  ifndef {err_macro}")
            lines.append(f"#   define {err_macro} ({err_code}U)")
            lines.append("#  endif")
        lines.extend(["# endif /* !defined(RTE_CORE) */", ""])

    lines.extend([
        "# ifdef __cplusplus",
        "} /* extern \"C\" */",
        "# endif",
        "",
        f"#endif /* {guard} */",
        "",
    ])
    return "\n".join(lines)


def _build_pb_config_layout(model: RteProjectModel) -> List[Dict[str, Any]]:
    """Build canonical deterministic ``Rte_ConfigType`` layout shared by ``Rte_PBcfg.h`` & ``Rte_PBcfg.c``."""
    slots: List[Dict[str, Any]] = [
        {"kind": "VARIANT_INDEX", "field": "VariantIndex", "decl": "uint8 VariantIndex;"},
        {"kind": "CONFIG_MAGIC", "field": "ConfigMagic", "decl": "uint32 ConfigMagic;"},
    ]
    seen_fields: Set[str] = {"VariantIndex", "ConfigMagic"}

    def _add_slot(slot: Dict[str, Any]) -> None:
        fld = slot["field"]
        if fld in seen_fields:
            return
        seen_fields.add(fld)
        slots.append(slot)

    # 1. Varying CData slots
    for swc in model.swc_components:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        for cp in getattr(swc, "cal_params", []) or []:
            if not getattr(cp, "is_pb_variant", False) or not getattr(cp, "pb_slot_name", ""):
                continue
            owner_ident = (
                _c_ident(swc.swc_type_name)
                if (cp.is_shared or not is_multi)
                else _c_ident(swc.instance_name)
            )
            _add_slot({
                "kind": "CDATA",
                "field": cp.pb_slot_name,
                "decl": f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST) {cp.pb_slot_name};",
                "c_type": cp.c_type,
                "owner_ident": owner_ident,
                "param_name": cp.short_name,
                "val_by_vc": dict(getattr(cp, "pb_variant_values", []) or []),
                "default_init": cp.init_value,
            })

    # 2. Varying S/R read/receive slots
    for swc in model.swc_components:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        fn_owner = _c_ident(swc.instance_name) if is_multi else swc.swc_type_name
        appl_var = f"RTE_{_guard_ident(swc.swc_type_name)}_APPL_VAR"
        for ep in swc.reads:
            if not getattr(ep, "is_pb_variant", False) or not getattr(ep, "pb_slot_name", ""):
                continue
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Receive" if ep.is_queued else "Rte_Read"
            fn_base = f"{prefix}_{fn_owner}_{ep.port_name}_{ep.data_element_name}"
            param_decl = (
                f"{ep.c_type} data"
                if ep.is_array
                else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
            )
            _add_slot({
                "kind": "FN_PTR",
                "field": ep.pb_slot_name,
                "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {ep.pb_slot_name})({param_decl});",
                "fn_base": fn_base,
                "ret_type": "Std_ReturnType",
                "param_decl": param_decl,
                "unmapped_mode_decl": None,
            })

    # 3. Varying S/R write/send slots
    for swc in model.swc_components:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        fn_owner = _c_ident(swc.instance_name) if is_multi else swc.swc_type_name
        appl_data = f"RTE_{_guard_ident(swc.swc_type_name)}_APPL_DATA"
        for ep in swc.writes:
            if not getattr(ep, "is_pb_variant", False) or not getattr(ep, "pb_slot_name", ""):
                continue
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Send" if ep.is_queued else "Rte_Write"
            fn_base = f"{prefix}_{fn_owner}_{ep.port_name}_{ep.data_element_name}"
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            _add_slot({
                "kind": "FN_PTR",
                "field": ep.pb_slot_name,
                "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {ep.pb_slot_name})({param_decl});",
                "fn_base": fn_base,
                "ret_type": "Std_ReturnType",
                "param_decl": param_decl,
                "unmapped_mode_decl": None,
            })

    # 4. Varying C/S call slots
    for swc in model.swc_components:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        fn_owner = _c_ident(swc.instance_name) if is_multi else swc.swc_type_name
        appl_var = f"RTE_{_guard_ident(swc.swc_type_name)}_APPL_VAR"
        for call in swc.calls:
            if not getattr(call, "is_pb_variant", False) or not getattr(call, "pb_slot_name", ""):
                continue
            fn_base = f"Rte_Call_{fn_owner}_{call.port_name}_{call.operation_name}"
            params_s = _cs_param_list_str(call, appl_var)
            _add_slot({
                "kind": "FN_PTR",
                "field": call.pb_slot_name,
                "decl": f"P2FUNC(Std_ReturnType, RTE_CODE, {call.pb_slot_name})({params_s});",
                "fn_base": fn_base,
                "ret_type": "Std_ReturnType",
                "param_decl": params_s,
                "unmapped_mode_decl": None,
            })

    # 5. Varying ModeSwitch / ModeAccess slots
    for swc in model.swc_components:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        fn_owner = _c_ident(swc.instance_name) if is_multi else swc.swc_type_name
        for mp in swc.mode_points:
            if not getattr(mp, "is_pb_variant", False) or not getattr(mp, "pb_slot_name", ""):
                continue
            mc = _mode_c_type(mp)
            decl_mg = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
            unmapped_decl = decl_mg if mc == f"Rte_ModeType_{decl_mg}" else None
            if mp.kind == "SWITCH":
                ret_type = "Std_ReturnType"
                param_decl = f"{mc} nextMode"
                fn_base = f"Rte_Switch_{fn_owner}_{mp.port_name}_{mp.mode_group_name}"
            else:
                ret_type = mc
                param_decl = "void"
                fn_base = f"Rte_Mode_{fn_owner}_{mp.port_name}_{mp.mode_group_name}"
            _add_slot({
                "kind": "FN_PTR",
                "field": mp.pb_slot_name,
                "decl": f"P2FUNC({ret_type}, RTE_CODE, {mp.pb_slot_name})({param_decl});",
                "fn_base": fn_base,
                "ret_type": ret_type,
                "param_decl": param_decl,
                "unmapped_mode_decl": unmapped_decl,
            })

    # 6. Conditional Task calls
    for task in model.task_schedules:
        for call in task.calls:
            fld = getattr(call, "pb_enable_field", "")
            if not fld:
                continue
            _add_slot({
                "kind": "ENABLE_FLAG",
                "field": fld,
                "decl": f"uint8 {fld};",
                "active_variants": set(getattr(call, "pb_active_variants", []) or []),
            })

    # 7. Conditional COM Rx callback triggers
    for cbk in getattr(model, "com_rx_callbacks", []) or []:
        for tgt in cbk.targets:
            fld = getattr(tgt, "pb_enable_field", "")
            if not fld:
                continue
            _add_slot({
                "kind": "ENABLE_FLAG",
                "field": fld,
                "decl": f"uint8 {fld};",
                "active_variants": set(getattr(tgt, "pb_active_variants", []) or []),
            })

    return slots


def render_rte_pbcfg_h(model: RteProjectModel) -> str:
    """Render ``Rte_PBcfg.h`` defining ``Rte_ConfigType``, ``Rte_ConfigPtr``, and variant tables."""
    variants = list(getattr(model, "pb_variants", []) or [])
    slots = _build_pb_config_layout(model)
    magic = int(getattr(model, "pb_config_magic", 0x52544550) or 0x52544550)

    lines = _header_banner("Rte_PBcfg.h", "Post-Build Selectable RTE Configuration Header")
    lines.extend([
        "",
        "#ifndef RTE_PBCFG_H",
        "# define RTE_PBCFG_H",
        "",
        '# include "Rte.h"',
        '# include "Rte_Type.h"',
        '# include "Rte_Compiler_Cfg.h"',
        "",
        "# ifndef P2FUNC",
        "#  define P2FUNC(rettype, ptrclass, fctname) rettype (* fctname)",
        "# endif",
        "# ifndef RTE_PBCFG",
        "#  define RTE_PBCFG",
        "# endif",
        "# ifndef RTE_CONST_PBCFG",
        "#  define RTE_CONST_PBCFG",
        "# endif",
        "",
        "# ifndef RTE_POSTBUILD_VARIANT_SUPPORT",
        "#  define RTE_POSTBUILD_VARIANT_SUPPORT (STD_ON)",
        "# endif",
        "# ifndef RTE_NUM_POSTBUILD_VARIANTS",
        f"#  define RTE_NUM_POSTBUILD_VARIANTS ({len(variants)}U)",
        "# endif",
        f"# define RTE_PB_CONFIG_MAGIC (0x{magic:08X}UL)",
        "",
    ])

    for v in variants:
        lines.append(f"# define RTE_PB_VARIANT_IDX_{v.c_name} ({v.index}U)")
    if variants:
        lines.append("")

    unmapped_decls: List[str] = []
    seen_um: Set[str] = set()
    for sl in slots:
        ud = sl.get("unmapped_mode_decl")
        if ud and ud not in seen_um:
            seen_um.add(ud)
            unmapped_decls.append(ud)
    for decl in unmapped_decls:
        lines.extend([
            f"# ifndef RTE_MODETYPE_{decl}",
            f"#  define RTE_MODETYPE_{decl}",
            f"typedef uint8 Rte_ModeType_{decl};",
            "# endif",
        ])
    if unmapped_decls:
        lines.append("")

    lines.extend([
        "typedef struct Rte_ConfigType_Tag",
        "{",
        *[f"  {sl['decl']}" for sl in slots],
        "} Rte_ConfigType;",
        "typedef Rte_ConfigType SchM_ConfigType;",
        "",
    ])

    if variants:
        lines.extend([
            "# define RTE_START_SEC_PBCFG_ROOT",
            '# include "Rte_MemMap.h"',
            "",
            *[f"extern CONST(Rte_ConfigType, RTE_PBCFG) Rte_Config_{v.c_name};" for v in variants],
            "",
            "# define RTE_STOP_SEC_PBCFG_ROOT",
            '# include "Rte_MemMap.h"',
            "",
        ])

    lines.extend([
        "# define RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED",
        '# include "Rte_MemMap.h"',
        "",
        "extern P2CONST(Rte_ConfigType, RTE_VAR_ZERO_INIT, RTE_PBCFG) Rte_ConfigPtr;",
        "",
        "# define RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED",
        '# include "Rte_MemMap.h"',
        "",
    ])

    fn_slots = [sl for sl in slots if sl["kind"] == "FN_PTR"]
    if fn_slots and variants:
        lines.extend([
            "# ifdef RTE_CORE",
            "#  define RTE_START_SEC_CODE",
            '#  include "Rte_MemMap.h"',
            "",
        ])
        for v in variants:
            for sl in fn_slots:
                lines.append(
                    f"extern FUNC({sl['ret_type']}, RTE_CODE) {sl['fn_base']}_{v.c_name}({sl['param_decl']});"
                )
        lines.extend([
            "",
            "#  define RTE_STOP_SEC_CODE",
            '#  include "Rte_MemMap.h"',
            "# endif /* RTE_CORE */",
            "",
        ])

    lines.extend([
        "#endif /* RTE_PBCFG_H */",
        "",
    ])
    return "\n".join(lines)


def render_rte_pbcfg_c(model: RteProjectModel) -> str:
    """Render ``Rte_PBcfg.c`` containing per-variant constant calibration items and ``Rte_Config_<Variant>`` tables."""
    variants = list(getattr(model, "pb_variants", []) or [])
    slots = _build_pb_config_layout(model)
    magic = int(getattr(model, "pb_config_magic", 0x52544550) or 0x52544550)

    lines = _header_banner("Rte_PBcfg.c", "Post-Build Selectable RTE Configuration Tables")
    lines.extend([
        "",
        "#define RTE_CORE",
        "",
        '#include "Rte.h"',
        '#include "Rte_Type.h"',
        '#include "Rte_PBcfg.h"',
        "",
    ])

    cdata_slots = [sl for sl in slots if sl["kind"] == "CDATA"]
    if cdata_slots and variants:
        lines.extend([
            "#define RTE_START_SEC_CONST_PBCFG",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for v in variants:
            for sl in cdata_slots:
                val = sl["val_by_vc"].get(v.c_name, sl["default_init"])
                cname = f"Rte_Calprm_{v.c_name}_{sl['owner_ident']}_{sl['param_name']}"
                lines.append(f"STATIC CONST({sl['c_type']}, RTE_CONST_PBCFG) {cname} = {val};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_CONST_PBCFG",
            '#include "Rte_MemMap.h"',
            "",
        ])

    if variants:
        lines.extend([
            "#define RTE_START_SEC_PBCFG_ROOT",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for v in variants:
            lines.append(f"CONST(Rte_ConfigType, RTE_PBCFG) Rte_Config_{v.c_name} = {{")
            init_exprs: List[str] = []
            for sl in slots:
                sk = sl["kind"]
                if sk == "VARIANT_INDEX":
                    init_exprs.append(f"{v.index}U")
                elif sk == "CONFIG_MAGIC":
                    init_exprs.append(f"0x{magic:08X}UL")
                elif sk == "CDATA":
                    cname = f"Rte_Calprm_{v.c_name}_{sl['owner_ident']}_{sl['param_name']}"
                    init_exprs.append(f"&{cname}")
                elif sk == "FN_PTR":
                    init_exprs.append(f"{sl['fn_base']}_{v.c_name}")
                elif sk == "ENABLE_FLAG":
                    init_exprs.append("1U" if v.index in sl["active_variants"] else "0U")
            for idx_e, expr in enumerate(init_exprs):
                comma = "," if idx_e < len(init_exprs) - 1 else ""
                lines.append(f"  {expr}{comma}")
            lines.extend(["};", ""])
        lines.extend([
            "#define RTE_STOP_SEC_PBCFG_ROOT",
            '#include "Rte_MemMap.h"',
            "",
        ])

    return "\n".join(lines)


def _render_task_function(task: OsTaskScheduleModel) -> List[str]:
    def _call_expr(call: TaskCallEntry) -> str:
        ih = getattr(call, "instance_handle", "")
        return f"{call.symbol}({ih});" if ih else f"{call.symbol}();"

    def _emit_task_call(call: TaskCallEntry, indent: str) -> List[str]:
        expr = _call_expr(call)
        pb_fld = getattr(call, "pb_enable_field", "")
        if pb_fld:
            return [
                f"{indent}if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{pb_fld} != 0U))",
                f"{indent}{{",
                f"{indent}  {expr}",
                f"{indent}}}",
            ]
        return [f"{indent}{expr}"]

    s_tsec, e_tsec = _sec_task_code(task.task_name)
    lines = [
        f"#define {s_tsec}",
        '#include "Rte_MemMap.h"',
        "",
        "/**********************************************************************************************************************",
        f" * Task:     {task.task_name}",
        f" * Priority: {task.priority}",
        f" * Type:     {task.task_type}",
        " *********************************************************************************************************************/",
        f"TASK({task.task_name})",
        "{",
    ]
    if task.task_type == "EXTENDED" and task.os_events:
        mask_expr = " | ".join(task.os_events)
        lines.extend([
            "  EventMaskType ev = 0U;",
            "  for (;;)",
            "  {",
            f"    (void)WaitEvent({mask_expr});",
            f"    (void)GetEvent({task.task_name}, &ev);",
            "    (void)ClearEvent(ev);",
        ])
        for call in task.calls:
            if call.os_event:
                lines.extend([
                    f"    if ((ev & {call.os_event}) != 0U)",
                    "    {",
                    *_emit_task_call(call, "      "),
                    "    }",
                ])
            else:
                lines.extend(_emit_task_call(call, "    "))
        lines.extend([
            "  }",
            "}",
            f"#define {e_tsec}",
            '#include "Rte_MemMap.h"',
            "",
        ])
    else:
        has_srv = any(getattr(c, "is_service", False) for c in task.calls)
        has_app = any(not getattr(c, "is_service", False) for c in task.calls)
        is_mixed = (not task.is_init_task) and has_srv and has_app
        if not is_mixed:
            for call in task.calls:
                lines.extend(_emit_task_call(call, "  "))
        else:
            in_gate = False
            for call in task.calls:
                is_app_call = not getattr(call, "is_service", False)
                if is_app_call and not in_gate:
                    lines.extend(["  if (Rte_InitState == RTE_STATE_INIT)", "  {"])
                    in_gate = True
                elif not is_app_call and in_gate:
                    lines.append("  }")
                    in_gate = False
                indent = "    " if in_gate else "  "
                lines.extend(_emit_task_call(call, indent))
            if in_gate:
                lines.append("  }")
        lines.extend([
            "  (void)TerminateTask();",
            "}",
            f"#define {e_tsec}",
            '#include "Rte_MemMap.h"',
            "",
        ])
    return lines


def render_rte_c(model: RteProjectModel, report: Optional[Any] = None) -> str:
    """Render Phase 3 ``Rte.c`` containing lifecycle APIs and core startup logic.

    Args:
        model: The RTE project model
        report: Optional report object for warnings (supports .warnings list)
    """
    lines = _header_banner("Rte.c", "RTE core lifecycle, SchM timing control, and shared SchM functions")
    lines.extend([
        "",
        "#define RTE_CORE",
        "",
        '#include "Os.h"',
    ])
    core_ids = _collect_core_ids(model)
    for cid in core_ids:
        lines.extend([
            f"#if !defined(OS_CORE_ID_{cid})",
            f"# define OS_CORE_ID_{cid} ((uint32){cid}U)",
            "#endif",
        ])
    is_pb = bool(getattr(model, "is_postbuild_selectable", False))
    use_det = bool(getattr(model.meta, "dev_error_detect", False))
    lines.extend([
        '#include "Rte.h"',
        '#include "Rte_Main.h"',
        '#include "Rte_Cfg.h"',
        '#include "Rte_Cbk.h"',
        '#include "Rte_Type.h"',
    ])
    if is_pb and use_det:
        lines.append('#include "Det.h"')
    if getattr(model, "ioc_channels", None):
        lines.append('#include "Ioc.h"')
    ldcom_channels = getattr(model, "ldcom_channels", []) or []
    if ldcom_channels:
        lines.append('#include "LdCom.h"')
    for bsw in model.bsw_modules:
        lines.append(f'#include "SchM_{bsw.api_name}.h"')

    seen_swc_hdrs: Set[str] = set()
    for swc in model.swc_components:
        if swc.swc_type_name not in seen_swc_hdrs:
            seen_swc_hdrs.add(swc.swc_type_name)
            lines.append(f'#include "Rte_{swc.swc_type_name}.h"')
    lines.append("")

    lines.extend(_render_interrupt_lock_macros())

    # Lifecycle state variables per core
    core_apps = _core_app_map(model)
    for cid in core_ids:
        s_nc, e_nc = _sec_var_nocache_8bit(core_apps.get(cid))
        st_var = _rte_init_state_var(cid)
        lines.extend([
            f"#define {s_nc}",
            '#include "Rte_MemMap.h"',
            f"volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) {st_var} = RTE_STATE_UNINIT;",
        ])
        if cid == 0:
            lines.append("volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) Rte_StartTiming_InitState = RTE_STATE_UNINIT;")
        lines.extend([
            f"#define {e_nc}",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # LdCom global RX/TX buffers and TP state variables
    if ldcom_channels:
        lines.extend([
            "#define RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for ch in ldcom_channels:
            ident = _ldcom_ident(ch.pdu_name)
            bsz = max(1, int(getattr(ch, "buffer_size", 8) or 8))
            if ch.direction == "RX":
                if ch.is_queued:
                    qlen = max(1, int(getattr(ch, "queue_length", 1) or 1))
                    lines.extend([
                        f"VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComRxQBuf_{ident}[{qlen}][{bsz}] = {{ {{0}} }};",
                        f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComRxQLen_{ident}[{qlen}] = {{0}};",
                        f"VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQHead_{ident} = 0U;",
                        f"VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQTail_{ident} = 0U;",
                        f"VAR(uint16, RTE_VAR_ZERO_INIT) Rte_LdComRxQCount_{ident} = 0U;",
                        f"VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComRxQLost_{ident} = FALSE;",
                    ])
                else:
                    lines.extend([
                        f"VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComRxBuf_{ident}[{bsz}] = {{0}};",
                        f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComRxLen_{ident} = 0U;",
                        f"VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComRxAvail_{ident} = FALSE;",
                    ])
                if ch.api_type == "LDCOM_TP":
                    lines.extend([
                        f"VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComTpRxWork_{ident}[{bsz}] = {{0}};",
                        f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpRxExpected_{ident} = 0U;",
                        f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpRxOffset_{ident} = 0U;",
                        f"VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComTpRxActive_{ident} = FALSE;",
                    ])
            elif ch.api_type == "LDCOM_TP" or ch.tx_confirmation_cbk or ch.trigger_transmit_cbk:
                lines.extend([
                    f"VAR(uint8, RTE_VAR_ZERO_INIT) Rte_LdComTxBuf_{ident}[{bsz}] = {{0}};",
                    f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTxLen_{ident} = 0U;",
                ])
                if ch.api_type == "LDCOM_TP":
                    lines.extend([
                        f"VAR(uint32, RTE_VAR_ZERO_INIT) Rte_LdComTpTxOffset_{ident} = 0U;",
                        f"VAR(boolean, RTE_VAR_ZERO_INIT) Rte_LdComTpTxBusy_{ident} = FALSE;",
                    ])
        lines.extend([
            "",
            "#define RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # Composite struct CONST default initializers
    const_inits = getattr(model, "const_initializers", []) or []
    if const_inits:
        lines.extend([
            "#define RTE_START_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for ci in const_inits:
            fields_txt = ", ".join(ci.field_inits) if ci.field_inits else "0U"
            lines.extend([
                f"CONST({ci.c_type}, RTE_CONST) {ci.name} = {{",
                f"  {fields_txt}",
                "};",
            ])
        lines.extend([
            "",
            "#define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    if is_pb:
        lines.extend([
            "#define RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
            "P2CONST(Rte_ConfigType, RTE_VAR_ZERO_INIT, RTE_PBCFG) Rte_ConfigPtr = NULL_PTR;",
            "",
            "#define RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # Helper mode index lookup functions for active mode machines
    mode_index_fns: Dict[str, List[Tuple[str, int]]] = {}
    for swc in model.swc_components:
        for base_mp in swc.mode_points:
            for mp in [base_mp] + [vmp for _, vmp in (getattr(base_mp, "pb_variant_modes", []) or [])]:
                if mp.kind == "SWITCH" and getattr(mp, "has_state_machine", False):
                    mc = _mode_c_type(mp)
                    if mc not in mode_index_fns:
                        mvals = list(getattr(mp, "mode_values", []) or [])
                        if not mvals:
                            mvals = [(m, idx) for idx, m in enumerate(mp.modes)]
                        mode_index_fns[mc] = mvals

    if mode_index_fns:
        lines.extend([
            "#define RTE_START_SEC_CODE",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for mc in sorted(mode_index_fns):
            lines.append(f"FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_{mc}({mc} mode);")
        for mc in sorted(mode_index_fns):
            mvals = mode_index_fns[mc]
            lines.extend([
                "",
                f"FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_{mc}({mc} mode)",
                "{",
                "  uint8 ret;",
            ])
            unique_modes: List[Tuple[str, int]] = []
            seen_val_set = set()
            for mname, mval in mvals:
                if mval not in seen_val_set:
                    seen_val_set.add(mval)
                    unique_modes.append((mname, mval))
            if unique_modes:
                # DaVinci assigns internal mode indices in alphabetical order of mode declaration names
                alpha_sorted = sorted(unique_modes, key=lambda item: item[0])
                alpha_idx_by_val = {mval: idx for idx, (_mname, mval) in enumerate(alpha_sorted)}
                for idx, (_mname, mval) in enumerate(sorted(unique_modes, key=lambda item: item[1])):
                    kw = "if" if idx == 0 else "else if"
                    lines.extend([
                        f"  {kw} (mode == {mval}U)",
                        "  {",
                        f"    ret = {alpha_idx_by_val[mval]}U;",
                        "  }",
                    ])
                lines.extend([
                    "  else",
                    "  {",
                    f"    ret = {len(unique_modes)}U;",
                    "  }",
                ])
            else:
                lines.append("  (void)mode;")
                lines.append("  ret = 0U;")
            lines.extend(["  return ret;", "}"])
        lines.extend([
            "",
            "#define RTE_STOP_SEC_CODE",
            '#include "Rte_MemMap.h"',
            "",
        ])

    lines.extend(_render_timer_handling(model))

    core_entries: List[Tuple[int, str]] = [
        (_core_id_from_suffix(suffix, idx), suffix)
        for idx, suffix in enumerate(model.os_cores)
    ]

    def _emit_core_guard(cid: int, body_lines: List[str]) -> None:
        if len(core_ids) > 1:
            lines.append(f"  if (id == OS_CORE_ID_{cid})")
            lines.append("  {")
            lines.extend([f"  {b}" for b in body_lines])
            lines.append("  }")
        else:
            lines.extend(body_lines)

    lines.extend([
        "#define RTE_START_SEC_CODE",
        '#include "Rte_MemMap.h"',
        "",
    ])

    lines.extend(["FUNC(void, RTE_CODE) SchM_Start(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        _emit_core_guard(cid, [f"  {_rte_init_state_var(cid)} = RTE_STATE_SCHM_START;"])
    lines.extend(["}", ""])

    if is_pb:
        lines.extend([
            "FUNC(void, RTE_CODE) SchM_Init(P2CONST(SchM_ConfigType, AUTOMATIC, RTE_PBCFG) ConfigPtr)",
            "{",
            *(["  uint32 id;"] if len(core_ids) > 1 else []),
            "  if ((ConfigPtr == NULL_PTR) || (ConfigPtr->ConfigMagic != RTE_PB_CONFIG_MAGIC) || (ConfigPtr->VariantIndex >= RTE_NUM_POSTBUILD_VARIANTS))",
            "  {",
            *(["    (void)Det_ReportError(RTE_MODULE_ID, 0U, SCHM_INIT_SERVICE_ID, RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);"] if use_det else []),
            "    return;",
            "  }",
            "  Rte_ConfigPtr = ConfigPtr;",
        ])
        if len(core_ids) > 1:
            lines.append("  id = (uint32)GetCoreID();")
        for cid in core_ids:
            _emit_core_guard(cid, [f"  {_rte_init_state_var(cid)} = RTE_STATE_SCHM_INIT;"])
        lines.extend(["}", ""])
    else:
        lines.extend(["FUNC(void, RTE_CODE) SchM_Init(void)", "{"])
        if len(core_ids) > 1:
            lines.append("  uint32 id = (uint32)GetCoreID();")
        for cid in core_ids:
            _emit_core_guard(cid, [f"  {_rte_init_state_var(cid)} = RTE_STATE_SCHM_INIT;"])
        lines.extend(["}", ""])

    # Per-core SchM_StartTiming helpers
    if model.meta.enable_multi_core and len(core_entries) > 1:
        for cid, suffix in core_entries:
            lines.extend([f"FUNC(void, RTE_CODE) SchM_StartTiming{suffix}(void)", "{"])
            acts = [a for a in model.os_activations if a.core_id == cid and a.is_bsw]
            seen_alarms: Set[str] = set()
            schtbls: Set[str] = set()
            for a in acts:
                if a.alarm_name and a.alarm_name not in seen_alarms:
                    seen_alarms.add(a.alarm_name)
                    off_expr, per_expr = _format_alarm_timing_args(a)
                    lines.append(f"  (void)SetRelAlarm({a.alarm_name}, {off_expr}, {per_expr});")
                elif a.schedule_table_name and a.schedule_table_name not in schtbls:
                    schtbls.add(a.schedule_table_name)
                    off_ticks = _alarm_offset_ticks(a.offset_ms)
                    lines.append(f"  (void)StartScheduleTableRel({a.schedule_table_name}, (TickType){off_ticks}U);")
            lines.extend(["}", ""])

        lines.extend(["FUNC(void, RTE_CODE) SchM_StartTiming(void)", "{", "  uint32 id = (uint32)GetCoreID();"])
        for cid, suffix in core_entries:
            lines.extend([
                f"  if (id == OS_CORE_ID_{cid})",
                "  {",
                f"    SchM_StartTiming{suffix}();",
                "  }",
            ])
        lines.extend(["}", ""])
    else:
        lines.extend(["FUNC(void, RTE_CODE) SchM_StartTiming(void)", "{"])
        seen_alarms = set()
        schtbls = set()
        for a in model.os_activations:
            if not a.is_bsw:
                continue
            if a.alarm_name and a.alarm_name not in seen_alarms:
                seen_alarms.add(a.alarm_name)
                off_expr, per_expr = _format_alarm_timing_args(a)
                lines.append(f"  (void)SetRelAlarm({a.alarm_name}, {off_expr}, {per_expr});")
            elif a.schedule_table_name and a.schedule_table_name not in schtbls:
                schtbls.add(a.schedule_table_name)
                off_ticks = _alarm_offset_ticks(a.offset_ms)
                lines.append(f"  (void)StartScheduleTableRel({a.schedule_table_name}, (TickType){off_ticks}U);")
        lines.extend(["}", ""])

    if is_pb:
        lines.extend([
            "FUNC(Std_ReturnType, RTE_CODE) Rte_Init(P2CONST(Rte_ConfigType, AUTOMATIC, RTE_PBCFG) ConfigPtr)",
            "{",
            "  if ((ConfigPtr == NULL_PTR) || (ConfigPtr->ConfigMagic != RTE_PB_CONFIG_MAGIC) || (ConfigPtr->VariantIndex >= RTE_NUM_POSTBUILD_VARIANTS))",
            "  {",
            *(["    (void)Det_ReportError(RTE_MODULE_ID, 0U, RTE_INIT_SERVICE_ID, RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);"] if use_det else []),
            "    return RTE_E_INVALID;",
            "  }",
            "  Rte_ConfigPtr = ConfigPtr;",
            "  return RTE_E_OK;",
            "}",
            "",
        ])

    # Rte_Start
    lines.extend(["FUNC(Std_ReturnType, RTE_CODE) Rte_Start(void)", "{"])
    if is_pb:
        lines.extend([
            "  if ((Rte_ConfigPtr == NULL_PTR) || (Rte_ConfigPtr->ConfigMagic != RTE_PB_CONFIG_MAGIC) || (Rte_ConfigPtr->VariantIndex >= RTE_NUM_POSTBUILD_VARIANTS))",
            "  {",
            *(["    (void)Det_ReportError(RTE_MODULE_ID, 0U, RTE_START_SERVICE_ID, RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);"] if use_det else []),
            "    return RTE_E_INVALID;",
            "  }",
        ])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        body: List[str] = []
        for t in model.task_schedules:
            if t.core_id == cid and t.is_init_task:
                body.append(f"  (void)ActivateTask({t.task_name});")
        started_alarms: Set[str] = set()
        started_schtbls: Set[str] = set()
        for a in model.os_activations:
            if a.core_id == cid and not a.is_bsw:
                if a.alarm_name and a.alarm_name not in started_alarms:
                    started_alarms.add(a.alarm_name)
                    off_expr, per_expr = _format_alarm_timing_args(a)
                    body.append(f"  (void)SetRelAlarm({a.alarm_name}, {off_expr}, {per_expr});")
                elif a.schedule_table_name and a.schedule_table_name not in started_schtbls:
                    started_schtbls.add(a.schedule_table_name)
                    off_ticks = _alarm_offset_ticks(a.offset_ms)
                    body.append(f"  (void)StartScheduleTableRel({a.schedule_table_name}, (TickType){off_ticks}U);")
        if cid == 0:
            body.append("  Rte_StartTiming_InitState = RTE_STATE_INIT;")
        body.append(f"  {_rte_init_state_var(cid)} = RTE_STATE_INIT;")
        _emit_core_guard(cid, body)
    lines.extend(["  return RTE_E_OK;", "}", ""])

    # Rte_Stop
    lines.extend(["FUNC(Std_ReturnType, RTE_CODE) Rte_Stop(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        body = []
        if cid == 0:
            body.append("  Rte_StartTiming_InitState = RTE_STATE_UNINIT;")
        canceled_alarms: Set[str] = set()
        stopped_schtbls: Set[str] = set()
        for a in model.os_activations:
            if a.core_id == cid and not a.is_bsw:
                if a.alarm_name and a.alarm_name not in canceled_alarms:
                    canceled_alarms.add(a.alarm_name)
                    body.append(f"  (void)CancelAlarm({a.alarm_name});")
                elif a.schedule_table_name and a.schedule_table_name not in stopped_schtbls:
                    stopped_schtbls.add(a.schedule_table_name)
                    body.append(f"  (void)StopScheduleTable({a.schedule_table_name});")
        body.append(f"  {_rte_init_state_var(cid)} = RTE_STATE_SCHM_INIT;")
        _emit_core_guard(cid, body)
    lines.extend(["  return RTE_E_OK;", "}", ""])

    # SchM_Deinit
    lines.extend(["FUNC(void, RTE_CODE) SchM_Deinit(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        body = []
        canceled_alarms = set()
        stopped_schtbls = set()
        for a in model.os_activations:
            if a.core_id == cid and a.is_bsw:
                if a.alarm_name and a.alarm_name not in canceled_alarms:
                    canceled_alarms.add(a.alarm_name)
                    body.append(f"  (void)CancelAlarm({a.alarm_name});")
                elif a.schedule_table_name and a.schedule_table_name not in stopped_schtbls:
                    stopped_schtbls.add(a.schedule_table_name)
                    body.append(f"  (void)StopScheduleTable({a.schedule_table_name});")
        body.append(f"  {_rte_init_state_var(cid)} = RTE_STATE_UNINIT;")
        _emit_core_guard(cid, body)
    lines.extend(["}", ""])

    # Rte_InitMemory dispatcher (per-OsApp implementations live in Rte_<OsApp>.c)
    if not model.meta.disable_rte_init_memory:
        lines.extend(["FUNC(void, RTE_CODE) Rte_InitMemory(void)", "{"])
        if len(core_ids) > 1:
            lines.extend(["  uint32 id;", "  id = (uint32)GetCoreID();"])
        for cid in core_ids:
            body = [f"  {_rte_init_state_var(cid)} = RTE_STATE_UNINIT;"]
            if cid == 0:
                body.append("  Rte_StartTiming_InitState = RTE_STATE_UNINIT;")
                if is_pb:
                    body.append("  Rte_ConfigPtr = NULL_PTR;")
            for app_name in _apps_for_core(model, cid):
                body.append(f"  Rte_InitMemory_{app_name}();")
            _emit_core_guard(cid, body)
        lines.extend(["}", ""])

    # COM Rx Indication Callbacks for mapped DATA-RECEIVED-EVENTs
    for cbk in getattr(model, "com_rx_callbacks", []) or []:
        cbk_sym = getattr(cbk, "callback_name", "") or f"Rte_COMCbk_{cbk.signal_name}"
        lines.extend([
            f"FUNC(void, RTE_CODE) {cbk_sym}(void)",
            "{",
        ])
        for tgt in cbk.targets:
            act_line = (
                f"SetEvent({tgt.task_name}, {tgt.os_event});"
                if tgt.os_event
                else f"ActivateTask({tgt.task_name});"
            )
            pb_fld = getattr(tgt, "pb_enable_field", "")
            if pb_fld:
                lines.extend([
                    f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{pb_fld} != 0U))",
                    "  {",
                    f"    (void){act_line}",
                    "  }",
                ])
            else:
                lines.append(f"  (void){act_line}")
        lines.extend(["}", ""])

    # LdCom IF & TP Callbacks
    def _emit_ldcom_dre_lines(targets: Sequence[object], indent: str = "  ") -> List[str]:
        dre_out: List[str] = []
        for tgt in targets:
            ev_n = getattr(tgt, "os_event", None)
            t_n = getattr(tgt, "task_name", "")
            if not t_n:
                continue
            if ev_n:
                dre_out.append(f"{indent}(void)SetEvent({t_n}, {ev_n});")
            else:
                dre_out.append(f"{indent}(void)ActivateTask({t_n});")
        return dre_out

    for ch in ldcom_channels:
        ident = _ldcom_ident(ch.pdu_name)
        bsz = max(1, int(getattr(ch, "buffer_size", 8) or 8))
        if ch.rx_indication_cbk:
            lines.extend([
                f"FUNC(void, RTE_CODE) {ch.rx_indication_cbk}(P2CONST(PduInfoType, AUTOMATIC, RTE_APPL_DATA) PduInfoPtr)",
                "{",
                "  if ((PduInfoPtr != NULL_PTR) && (PduInfoPtr->SduDataPtr != NULL_PTR))",
                "  {",
                f"    uint32 copy_len = (uint32)PduInfoPtr->SduLength;",
                "    uint32 idx;",
                f"    if (copy_len > {bsz}U)",
                "    {",
                f"      copy_len = {bsz}U;",
                "    }",
                "    SuspendAllInterrupts();",
            ])
            if ch.is_queued:
                qlen = max(1, int(getattr(ch, "queue_length", 1) or 1))
                lines.extend([
                    f"    if (Rte_LdComRxQCount_{ident} >= (uint16){qlen}U)",
                    "    {",
                    f"      Rte_LdComRxQLost_{ident} = TRUE;",
                    "    }",
                    "    else",
                    "    {",
                    "      for (idx = 0U; idx < copy_len; idx++)",
                    "      {",
                    f"        Rte_LdComRxQBuf_{ident}[Rte_LdComRxQTail_{ident}][idx] = PduInfoPtr->SduDataPtr[idx];",
                    "      }",
                    f"      Rte_LdComRxQLen_{ident}[Rte_LdComRxQTail_{ident}] = copy_len;",
                    f"      Rte_LdComRxQTail_{ident} = (uint16)((Rte_LdComRxQTail_{ident} + 1U) % (uint16){qlen}U);",
                    f"      Rte_LdComRxQCount_{ident}++;",
                    "    }",
                ])
            else:
                lines.extend([
                    "    for (idx = 0U; idx < copy_len; idx++)",
                    "    {",
                    f"      Rte_LdComRxBuf_{ident}[idx] = PduInfoPtr->SduDataPtr[idx];",
                    "    }",
                    f"    Rte_LdComRxLen_{ident} = copy_len;",
                    f"    Rte_LdComRxAvail_{ident} = TRUE;",
                ])
            lines.append("    ResumeAllInterrupts();")
            lines.extend(_emit_ldcom_dre_lines(ch.targets, indent="    "))
            lines.extend(["  }", "}", ""])

        if ch.tx_confirmation_cbk:
            lines.extend([
                f"FUNC(void, RTE_CODE) {ch.tx_confirmation_cbk}(void)",
                "{",
                "}",
                "",
            ])

        if ch.trigger_transmit_cbk:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {ch.trigger_transmit_cbk}(P2VAR(PduInfoType, AUTOMATIC, RTE_APPL_VAR) PduInfoPtr)",
                "{",
                "  uint32 copy_len;",
                "  uint32 idx;",
                "  if ((PduInfoPtr == NULL_PTR) || (PduInfoPtr->SduDataPtr == NULL_PTR))",
                "  {",
                "    return E_NOT_OK;",
                "  }",
                "  SuspendAllInterrupts();",
                f"  copy_len = Rte_LdComTxLen_{ident};",
                "  if ((uint32)PduInfoPtr->SduLength < copy_len)",
                "  {",
                "    copy_len = (uint32)PduInfoPtr->SduLength;",
                "  }",
                "  for (idx = 0U; idx < copy_len; idx++)",
                "  {",
                f"    PduInfoPtr->SduDataPtr[idx] = Rte_LdComTxBuf_{ident}[idx];",
                "  }",
                "  PduInfoPtr->SduLength = (PduLengthType)copy_len;",
                "  ResumeAllInterrupts();",
                "  return E_OK;",
                "}",
                "",
            ])

        if ch.tp_start_of_reception_cbk:
            lines.extend([
                f"FUNC(BufReq_ReturnType, RTE_CODE) {ch.tp_start_of_reception_cbk}"
                "(P2CONST(PduInfoType, AUTOMATIC, RTE_APPL_DATA) info, PduLengthType TpSduLength, "
                "P2VAR(PduLengthType, AUTOMATIC, RTE_APPL_VAR) bufferSizePtr)",
                "{",
                "  (void)info;",
                "  if (bufferSizePtr == NULL_PTR)",
                "  {",
                "    return BUFREQ_E_NOT_OK;",
                "  }",
                f"  if ((uint32)TpSduLength > {bsz}U)",
                "  {",
                "    *(bufferSizePtr) = 0U;",
                "    return BUFREQ_E_OVFL;",
                "  }",
                "  SuspendAllInterrupts();",
                f"  Rte_LdComTpRxExpected_{ident} = (uint32)TpSduLength;",
                f"  Rte_LdComTpRxOffset_{ident} = 0U;",
                f"  Rte_LdComTpRxActive_{ident} = TRUE;",
                f"  *(bufferSizePtr) = (PduLengthType){bsz}U;",
                "  ResumeAllInterrupts();",
                "  return BUFREQ_OK;",
                "}",
                "",
            ])

        if ch.tp_copy_rx_data_cbk:
            lines.extend([
                f"FUNC(BufReq_ReturnType, RTE_CODE) {ch.tp_copy_rx_data_cbk}"
                "(P2CONST(PduInfoType, AUTOMATIC, RTE_APPL_DATA) info, "
                "P2VAR(PduLengthType, AUTOMATIC, RTE_APPL_VAR) bufferSizePtr)",
                "{",
                "  uint32 idx;",
                f"  if ((info == NULL_PTR) || (bufferSizePtr == NULL_PTR) || (Rte_LdComTpRxActive_{ident} == FALSE))",
                "  {",
                "    return BUFREQ_E_NOT_OK;",
                "  }",
                f"  if ((Rte_LdComTpRxOffset_{ident} + (uint32)info->SduLength) > {bsz}U)",
                "  {",
                "    return BUFREQ_E_NOT_OK;",
                "  }",
                "  if (info->SduLength > 0U)",
                "  {",
                "    if (info->SduDataPtr == NULL_PTR)",
                "    {",
                "      return BUFREQ_E_NOT_OK;",
                "    }",
                "    for (idx = 0U; idx < (uint32)info->SduLength; idx++)",
                "    {",
                f"      Rte_LdComTpRxWork_{ident}[Rte_LdComTpRxOffset_{ident} + idx] = info->SduDataPtr[idx];",
                "    }",
                f"    Rte_LdComTpRxOffset_{ident} += (uint32)info->SduLength;",
                "  }",
                f"  *(bufferSizePtr) = (PduLengthType)({bsz}U - Rte_LdComTpRxOffset_{ident});",
                "  return BUFREQ_OK;",
                "}",
                "",
            ])

        if ch.tp_rx_indication_cbk:
            lines.extend([
                f"FUNC(void, RTE_CODE) {ch.tp_rx_indication_cbk}(Std_ReturnType result)",
                "{",
                f"  if ((result == E_OK) && (Rte_LdComTpRxActive_{ident} != FALSE))",
                "  {",
                "    uint32 idx;",
                f"    uint32 copy_len = (Rte_LdComTpRxExpected_{ident} > 0U && Rte_LdComTpRxExpected_{ident} <= Rte_LdComTpRxOffset_{ident}) ? Rte_LdComTpRxExpected_{ident} : Rte_LdComTpRxOffset_{ident};",
                "    SuspendAllInterrupts();",
            ])
            if ch.is_queued:
                qlen = max(1, int(getattr(ch, "queue_length", 1) or 1))
                lines.extend([
                    f"    if (Rte_LdComRxQCount_{ident} >= (uint16){qlen}U)",
                    "    {",
                    f"      Rte_LdComRxQLost_{ident} = TRUE;",
                    "    }",
                    "    else",
                    "    {",
                    "      for (idx = 0U; idx < copy_len; idx++)",
                    "      {",
                    f"        Rte_LdComRxQBuf_{ident}[Rte_LdComRxQTail_{ident}][idx] = Rte_LdComTpRxWork_{ident}[idx];",
                    "      }",
                    f"      Rte_LdComRxQLen_{ident}[Rte_LdComRxQTail_{ident}] = copy_len;",
                    f"      Rte_LdComRxQTail_{ident} = (uint16)((Rte_LdComRxQTail_{ident} + 1U) % (uint16){qlen}U);",
                    f"      Rte_LdComRxQCount_{ident}++;",
                    "    }",
                ])
            else:
                lines.extend([
                    "    for (idx = 0U; idx < copy_len; idx++)",
                    "    {",
                    f"      Rte_LdComRxBuf_{ident}[idx] = Rte_LdComTpRxWork_{ident}[idx];",
                    "    }",
                    f"    Rte_LdComRxLen_{ident} = copy_len;",
                    f"    Rte_LdComRxAvail_{ident} = TRUE;",
                ])
            lines.extend([
                f"    Rte_LdComTpRxActive_{ident} = FALSE;",
                "    ResumeAllInterrupts();",
                *_emit_ldcom_dre_lines(ch.targets, indent="    "),
                "  }",
                "  else",
                "  {",
                "    SuspendAllInterrupts();",
                f"    Rte_LdComTpRxActive_{ident} = FALSE;",
                "    ResumeAllInterrupts();",
                "  }",
                "}",
                "",
            ])

        if ch.tp_copy_tx_data_cbk:
            lines.extend([
                f"FUNC(BufReq_ReturnType, RTE_CODE) {ch.tp_copy_tx_data_cbk}"
                "(P2CONST(PduInfoType, AUTOMATIC, RTE_APPL_DATA) info, "
                "P2CONST(RetryInfoType, AUTOMATIC, RTE_APPL_DATA) retry, "
                "P2VAR(PduLengthType, AUTOMATIC, RTE_APPL_VAR) availableDataPtr)",
                "{",
                "  uint32 idx;",
                "  (void)retry;",
                f"  if ((info == NULL_PTR) || (availableDataPtr == NULL_PTR) || (Rte_LdComTpTxBusy_{ident} == FALSE))",
                "  {",
                "    return BUFREQ_E_NOT_OK;",
                "  }",
                f"  if ((Rte_LdComTpTxOffset_{ident} + (uint32)info->SduLength) > Rte_LdComTxLen_{ident})",
                "  {",
                "    return BUFREQ_E_NOT_OK;",
                "  }",
                "  if (info->SduLength > 0U)",
                "  {",
                "    if (info->SduDataPtr == NULL_PTR)",
                "    {",
                "      return BUFREQ_E_NOT_OK;",
                "    }",
                "    for (idx = 0U; idx < (uint32)info->SduLength; idx++)",
                "    {",
                f"      info->SduDataPtr[idx] = Rte_LdComTxBuf_{ident}[Rte_LdComTpTxOffset_{ident} + idx];",
                "    }",
                f"    Rte_LdComTpTxOffset_{ident} += (uint32)info->SduLength;",
                "  }",
                f"  *(availableDataPtr) = (PduLengthType)(Rte_LdComTxLen_{ident} - Rte_LdComTpTxOffset_{ident});",
                "  return BUFREQ_OK;",
                "}",
                "",
            ])

        if ch.tp_tx_confirmation_cbk:
            lines.extend([
                f"FUNC(void, RTE_CODE) {ch.tp_tx_confirmation_cbk}(Std_ReturnType result)",
                "{",
                "  (void)result;",
                "  SuspendAllInterrupts();",
                f"  Rte_LdComTpTxBusy_{ident} = FALSE;",
                f"  Rte_LdComTpTxOffset_{ident} = 0U;",
                "  ResumeAllInterrupts();",
                "}",
                "",
            ])

    # Function-mode ExclusiveAreas
    for bsw in model.bsw_modules:
        for ea in bsw.exclusive_areas:
            if not ea.generate_function:
                continue
            enter_expr, exit_expr = _exclusive_area_expr(ea)
            lines.extend([
                f"FUNC(void, RTE_CODE) SchM_Enter_{bsw.api_name}_{ea.short_name}(void)",
                "{",
                f"  {enter_expr};",
                "}",
                "",
                f"FUNC(void, RTE_CODE) SchM_Exit_{bsw.api_name}_{ea.short_name}(void)",
                "{",
                f"  {exit_expr};",
                "}",
                "",
            ])

    lines.extend([
        "#define RTE_STOP_SEC_CODE",
        '#include "Rte_MemMap.h"',
        "",
    ])

    return "\n".join(lines)


def render_rte_osapp_c(model: RteProjectModel, os_app: str, report: Optional[Any] = None) -> str:
    """Render ``Rte_<OsApplication>.c`` containing SWC API implementations and OS TASK bodies.

    Args:
        model: The RTE project model
        os_app: The OS application name
        report: Optional report object for warnings/errors (supports .warnings list)
    """
    fn = f"Rte_{os_app}.c"
    lines = _header_banner(fn, f"RTE OS-Application partition implementation for '{os_app}'")
    lines.extend([
        "",
        "#define RTE_CORE",
        "",
        '#include "Rte.h"',
        '#include "Rte_Main.h"',
        '#include "Rte_Cfg.h"',
        '#include "Rte_Type.h"',
        '#include "Os.h"',
    ])

    app_swcs = [s for s in model.swc_components if s.os_application == os_app]
    app_tasks = [t for t in model.task_schedules if t.os_application == os_app]
    app_bufs = [b for b in model.shared_buffers if b.owner_os_application == os_app]
    app_queues = [q for q in (getattr(model, "queue_buffers", []) or []) if q.owner_os_application == os_app]

    first_app_for_type: Dict[str, str] = {}
    type_groups: Dict[str, List[SwcComponentModel]] = {}
    for swc in model.swc_components:
        first_app_for_type.setdefault(swc.swc_type_name, swc.os_application)
        type_groups.setdefault(swc.swc_type_name, []).append(swc)
    merged_by_type: Dict[str, SwcComponentModel] = {
        t: _merge_swc_models(grp) for t, grp in type_groups.items()
    }
    owned_pims: List[SwcPimModel] = []
    seen_pim_vars: Set[str] = set()
    owned_irvs: List[SwcIrvModel] = []
    seen_irv_vars: Set[str] = set()
    owned_cal_params: List[SwcCalParamModel] = []
    seen_cal_vars: Set[str] = set()
    for swc in app_swcs:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        is_first_app = first_app_for_type.get(swc.swc_type_name) == os_app
        for cp in getattr(swc, "cal_params", []) or []:
            if getattr(cp, "is_pb_variant", False):
                continue
            if (cp.is_shared and is_first_app) or ((not cp.is_shared) and (is_multi or is_first_app)):
                if cp.var_name not in seen_cal_vars:
                    seen_cal_vars.add(cp.var_name)
                    owned_cal_params.append(cp)
        if not is_multi and not is_first_app:
            continue
        for pm in getattr(swc, "pims", []) or []:
            if pm.var_name not in seen_pim_vars:
                seen_pim_vars.add(pm.var_name)
                owned_pims.append(pm)
        for irv in getattr(swc, "irvs", []) or []:
            if irv.var_name not in seen_irv_vars:
                seen_irv_vars.add(irv.var_name)
                owned_irvs.append(irv)

    def _all_sr_variants(sr_eps: Sequence[SwcDataEndpointModel]) -> List[SwcDataEndpointModel]:
        out_eps: List[SwcDataEndpointModel] = []
        for ep in sr_eps:
            out_eps.append(ep)
            for _vn, vep in getattr(ep, "pb_variant_endpoints", []) or []:
                out_eps.append(vep)
        return out_eps

    uses_com = any(
        ep.binding_kind in ("COM", "COM_SIGNAL_GROUP")
        for swc in app_swcs
        for ep in _all_sr_variants(list(swc.reads) + list(swc.writes))
    )
    if uses_com and model.has_com:
        lines.append('#include "Com.h"')

    all_ldcom_channels = getattr(model, "ldcom_channels", []) or []
    used_ldcom_pdus: Set[str] = {
        ep.ldcom_pdu_name
        for swc in app_swcs
        for ep in _all_sr_variants(list(swc.reads) + list(swc.writes))
        if ep.binding_kind == "LDCOM" and getattr(ep, "ldcom_pdu_name", "")
    }
    app_ldcom_channels = [
        ch
        for ch in all_ldcom_channels
        if ch.pdu_name in used_ldcom_pdus or ch.owner_os_application == os_app
    ]
    if used_ldcom_pdus:
        lines.append('#include "LdCom.h"')

    xfrm_headers: Set[str] = set()
    for swc in app_swcs:
        for ep in _all_sr_variants(list(swc.reads) + list(swc.writes)):
            for st in getattr(ep, "transformer_chain", []) or []:
                if getattr(st, "header_name", ""):
                    xfrm_headers.add(st.header_name)
    for xhdr in sorted(xfrm_headers):
        lines.append(f'#include "{xhdr}"')

    app_ioc_channels = getattr(model, "ioc_channels", []) or []
    uses_ioc = any(
        ep.binding_kind == "IOC" or bool(getattr(ep, "ioc_targets", None))
        for swc in app_swcs
        for ep in _all_sr_variants(list(swc.reads) + list(swc.writes))
    ) or any(ch.is_queued and ch.receiver_os_app == os_app for ch in app_ioc_channels)
    if uses_ioc:
        lines.append('#include "Ioc.h"')
        lines.extend([
            "",
            "/* Error severity ordering for multi-target IOC fan-out (higher = more severe) */",
            "#define RTE_ERR_SEVERITY(err) ( \\",
            "  ((err) == RTE_E_OK) ? 0U : \\",
            "  ((err) == RTE_E_COM_BUSY) ? 2U : \\",
            "  ((err) == RTE_E_SOFT_TRANSFORMER_ERROR) ? 3U : \\",
            "  ((err) == RTE_E_LIMIT) ? 4U : \\",
            "  ((err) == RTE_E_NO_DATA) ? 5U : \\",
            "  ((err) == RTE_E_LOST_DATA) ? 6U : \\",
            "  ((err) == RTE_E_UNCONNECTED) ? 8U : 7U )",
        ])

    for bsw in model.bsw_modules:
        lines.append(f'#include "SchM_{bsw.api_name}.h"')

    seen_swc_types: Set[str] = set()
    for swc in model.swc_components:
        if swc.swc_type_name not in seen_swc_types:
            seen_swc_types.add(swc.swc_type_name)
            lines.append(f'#include "Rte_{swc.swc_type_name}.h"')
    lines.append("")

    lines.extend(_render_interrupt_lock_macros())

    # Mode index helper prototypes needed across partitions
    mode_index_types: Set[str] = set()
    for swc in model.swc_components:
        for base_mp in swc.mode_points:
            for mp in [base_mp] + [vmp for _, vmp in (getattr(base_mp, "pb_variant_modes", []) or [])]:
                if mp.kind == "SWITCH" and getattr(mp, "has_state_machine", False):
                    mode_index_types.add(_mode_c_type(mp))
    if mode_index_types:
        lines.extend([
            "#define RTE_START_SEC_CODE",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for mc in sorted(mode_index_types):
            lines.append(f"FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_{mc}({mc} mode);")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_CODE",
            '#include "Rte_MemMap.h"',
            "",
        ])

    lines.extend(_render_timer_handling(model))

    const_init_by_ctype: Dict[str, str] = {
        ci.c_type: ci.name for ci in (getattr(model, "const_initializers", []) or [])
    }

    # Shared buffer definitions owned by this OsApplication
    if app_bufs:
        s_init, e_init = _sec_var_init(os_app)
        lines.extend([
            f"#define {s_init}",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for buf in app_bufs:
            init_expr = "{0}" if (buf.is_composite or "[" in buf.c_type) else buf.init_value
            if buf.is_composite and "[" not in buf.c_type and (buf.init_value or "").startswith("{"):
                init_expr = buf.init_value
            lines.append(f"VAR({buf.c_type}, RTE_VAR_INIT) {buf.var_name} = {init_expr};")
        lines.extend([
            "",
            f"#define {e_init}",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # Mode management state machines owned by this OsApplication
    if app_ldcom_channels:
        lines.extend(_emit_ldcom_externs(app_ldcom_channels))

    owned_mode_machines: List[SwcModePointModel] = []
    seen_mm_vars: Set[str] = set()
    for swc in app_swcs:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        if not is_multi and first_app_for_type.get(swc.swc_type_name) != os_app:
            continue
        for base_mp in swc.mode_points:
            for mp in [base_mp] + [vmp for _, vmp in (getattr(base_mp, "pb_variant_modes", []) or [])]:
                if mp.kind == "SWITCH" and getattr(mp, "has_state_machine", False) and mp.state_var_name:
                    if mp.state_var_name not in seen_mm_vars:
                        seen_mm_vars.add(mp.state_var_name)
                        owned_mode_machines.append(mp)

    if owned_mode_machines:
        s_mm, e_mm = _sec_var_init(os_app)
        lines.extend([
            f"#define {s_mm}",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for mp in owned_mode_machines:
            lines.append(f"VAR({_mode_c_type(mp)}, RTE_VAR_INIT) {mp.state_var_name} = {_mode_init_macro(mp)};")
        lines.extend([
            "",
            f"#define {e_mm}",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # IRV variable definitions owned by this OsApplication
    if owned_irvs:
        s_irv, e_irv = _sec_var_init(os_app)
        lines.extend([
            f"#define {s_irv}",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for irv in owned_irvs:
            init_expr = "{0}" if (irv.is_composite or irv.is_array or "[" in irv.c_type) else irv.init_value
            lines.append(f"VAR({irv.c_type}, RTE_VAR_INIT) {irv.var_name} = {init_expr};")
        lines.extend([
            "",
            f"#define {e_irv}",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # PIM variable definitions owned by this OsApplication
    if owned_pims:
        lines.extend([
            "#define RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for pm in owned_pims:
            if pm.init_value is not None:
                init_expr = "{0}" if (pm.is_composite or pm.is_array or "[" in pm.c_type) else pm.init_value
                lines.append(f"VAR({pm.c_type}, RTE_VAR_DEFAULT_RTE_PIM_GROUP) {pm.var_name} = {init_expr};")
            else:
                lines.append(f"VAR({pm.c_type}, RTE_VAR_DEFAULT_RTE_PIM_GROUP) {pm.var_name};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # Calibration parameter constants owned by this OsApplication
    if owned_cal_params:
        lines.extend([
            "#define RTE_START_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for cp in owned_cal_params:
            lines.append(f"CONST({cp.c_type}, RTE_CONST) {cp.var_name} = {cp.init_value};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # Queued S/R ring buffers owned by this OsApplication
    if app_queues:
        s_z, e_z = _sec_var_zero_init(os_app)
        lines.extend([
            f"#define {s_z}",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for qb in app_queues:
            lines.append(f"VAR({qb.type_name}, RTE_VAR_ZERO_INIT) {qb.var_name};")
        lines.extend([
            "",
            f"#define {e_z}",
            '#include "Rte_MemMap.h"',
            "",
        ])

    def _emit_trigger_lines(targets: Sequence[object], indent: str = "  ") -> List[str]:
        out: List[str] = []
        for tgt in targets:
            ev_name = getattr(tgt, "os_event", None)
            t_name = getattr(tgt, "task_name", "")
            if not t_name:
                continue
            if ev_name:
                out.append(f"{indent}(void)SetEvent({t_name}, {ev_name});")
            else:
                out.append(f"{indent}(void)ActivateTask({t_name});")
        return out

    def _emit_write_triggers(ep: SwcDataEndpointModel, gate_on_ret: bool) -> List[str]:
        """Emit trigger lines for an S/R write endpoint, optionally gated on ``ret == RTE_E_OK``.

        Applies to IOC writes and queued S/R sends where ``ret`` may be ``RTE_E_LIMIT``
        or an error so a failing/overflowing write never activates DATA-RECEIVED-EVENT consumers.
        """
        targets = list(getattr(ep, "trigger_targets", []) or [])
        if not targets:
            return []
        if gate_on_ret:
            return [
                "  if (ret == RTE_E_OK)",
                "  {",
                *_emit_trigger_lines(targets, indent="    "),
                "  }",
            ]
        return _emit_trigger_lines(targets)

    s_app_code, e_app_code = _sec_app_code(os_app)
    lines.extend([
        f"#define {s_app_code}",
        '#include "Rte_MemMap.h"',
        "",
    ])

    if not model.meta.disable_rte_init_memory:
        lines.extend([f"FUNC(void, RTE_CODE) Rte_InitMemory_{os_app}(void)", "{"])
        for buf in app_bufs:
            if buf.is_composite and "[" not in buf.c_type and buf.c_type in const_init_by_ctype:
                lines.append(f"  {buf.var_name} = {const_init_by_ctype[buf.c_type]};")
            elif not (buf.is_composite or "[" in buf.c_type or (buf.init_value or "").startswith("{")):
                lines.append(f"  {buf.var_name} = {buf.init_value};")
        for qb in app_queues:
            lines.extend([
                f"  {qb.var_name}.head = 0U;",
                f"  {qb.var_name}.tail = 0U;",
                f"  {qb.var_name}.count = 0U;",
                f"  {qb.var_name}.overflow = FALSE;",
            ])
        for ch in app_ioc_channels:
            if ch.is_queued and ch.receiver_os_app == os_app:
                lines.append(f"  (void)IocEmptyQueue_{ch.channel_name}();")
        for ch in all_ldcom_channels:
            if ch.owner_os_application != os_app:
                continue
            ident = _ldcom_ident(ch.pdu_name)
            if ch.direction == "RX":
                if ch.is_queued:
                    lines.extend([
                        f"  Rte_LdComRxQHead_{ident} = 0U;",
                        f"  Rte_LdComRxQTail_{ident} = 0U;",
                        f"  Rte_LdComRxQCount_{ident} = 0U;",
                        f"  Rte_LdComRxQLost_{ident} = FALSE;",
                    ])
                else:
                    lines.extend([
                        f"  Rte_LdComRxLen_{ident} = 0U;",
                        f"  Rte_LdComRxAvail_{ident} = FALSE;",
                    ])
                if ch.api_type == "LDCOM_TP":
                    lines.extend([
                        f"  Rte_LdComTpRxExpected_{ident} = 0U;",
                        f"  Rte_LdComTpRxOffset_{ident} = 0U;",
                        f"  Rte_LdComTpRxActive_{ident} = FALSE;",
                    ])
            elif ch.api_type == "LDCOM_TP" or ch.tx_confirmation_cbk or ch.trigger_transmit_cbk:
                lines.append(f"  Rte_LdComTxLen_{ident} = 0U;")
                if ch.api_type == "LDCOM_TP":
                    lines.extend([
                        f"  Rte_LdComTpTxOffset_{ident} = 0U;",
                        f"  Rte_LdComTpTxBusy_{ident} = FALSE;",
                    ])
        for irv in owned_irvs:
            if not irv.is_composite and not irv.is_array and not (irv.init_value or "").startswith("{"):
                lines.append(f"  {irv.var_name} = {irv.init_value};")
        for mp in owned_mode_machines:
            lines.append(f"  {mp.state_var_name} = {_mode_init_macro(mp)};")
        lines.extend(["}", ""])

    ioc_ret_mode = str(getattr(model.meta, "ioc_return_value", "RTE_IOC") or "RTE_IOC").strip().upper()
    ioc_err_fallback = "RTE_E_COM_STOPPED" if ioc_ret_mode == "RTE_COM" else "E_NOT_OK"

    def _ioc_tx_fn_name(ch_name: str, sid: Optional[int], is_queued: bool) -> str:
        pfx = "IocSend" if is_queued else "IocWrite"
        return f"{pfx}_{ch_name}_{sid}" if sid is not None else f"{pfx}_{ch_name}"

    def _emit_ioc_tx_calls(
        targets: Sequence[Tuple[str, Optional[int]]],
        is_queued: bool,
        *,
        ret_var: str = "ret",
        init_ret: bool = True,
    ) -> List[str]:
        out: List[str] = []
        if init_ret:
            out.append(f"  Std_ReturnType {ret_var} = RTE_E_OK;")
        if len(targets) == 1 and init_ret:
            ch_n, sid = targets[0]
            ioc_fn = _ioc_tx_fn_name(ch_n, sid, is_queued)
            out.extend([
                f"  Std_ReturnType ioc_ret = {ioc_fn}(data);",
                "  if (ioc_ret == IOC_E_OK)",
                "  {",
                f"    {ret_var} = RTE_E_OK;",
                "  }",
            ])
            if is_queued:
                out.extend([
                    "  else if (ioc_ret == IOC_E_LIMIT)",
                    "  {",
                    f"    {ret_var} = RTE_E_LIMIT;",
                    "  }",
                ])
            out.extend([
                "  else",
                "  {",
                f"    {ret_var} = {ioc_err_fallback};",
                "  }",
            ])
        else:
            for ch_n, sid in targets:
                ioc_fn = _ioc_tx_fn_name(ch_n, sid, is_queued)
                out.extend([
                    "  {",
                    f"    Std_ReturnType ioc_ret = {ioc_fn}(data);",
                    "    Std_ReturnType mapped_ret;",
                    "    if (ioc_ret == IOC_E_OK)",
                    "    {",
                    "      mapped_ret = RTE_E_OK;",
                    "    }",
                ])
                if is_queued:
                    out.extend([
                        "    else if (ioc_ret == IOC_E_LIMIT)",
                        "    {",
                        "      mapped_ret = RTE_E_LIMIT;",
                        "    }",
                    ])
                out.extend([
                    "    else",
                    "    {",
                    f"      mapped_ret = {ioc_err_fallback};",
                    "    }",
                    "    /* Worst-error-wins precedence across fan-out targets */",
                    "    if (mapped_ret != RTE_E_OK)",
                    "    {",
                    f"      if (({ret_var} == RTE_E_OK) || (RTE_ERR_SEVERITY(mapped_ret) > RTE_ERR_SEVERITY({ret_var})))",
                    "      {",
                    f"        {ret_var} = mapped_ret;",
                    "      }",
                    "    }",
                    "  }",
                ])
        return out

    ldcom_ch_by_name: Dict[str, object] = {ch.pdu_name: ch for ch in all_ldcom_channels}

    def _emit_xfrm_tx_chain(ep: SwcDataEndpointModel) -> Tuple[List[str], str, int]:
        chain = list(getattr(ep, "transformer_chain", []) or [])
        buf_sz = max(int(getattr(ep, "transformer_buffer_size", 0) or 0), 8)
        cur_buf = "xfrm_buf_a"
        uses_b = False
        plan: List[Tuple[int, object, Optional[str], str]] = []
        for idx, st in enumerate(chain):
            if idx == 0 and st.is_serializer:
                in_buf: Optional[str] = None
                out_buf = "xfrm_buf_a"
            else:
                in_buf = cur_buf
                out_buf = cur_buf if st.in_place else ("xfrm_buf_b" if cur_buf == "xfrm_buf_a" else "xfrm_buf_a")
                if out_buf == "xfrm_buf_b":
                    uses_b = True
            plan.append((idx, st, in_buf, out_buf))
            cur_buf = out_buf

        out: List[str] = [
            f"  uint8 xfrm_buf_a[{buf_sz}U];",
        ]
        if uses_b:
            out.append(f"  uint8 xfrm_buf_b[{buf_sz}U];")
        out.extend([
            "  uint32 xfrm_len = 0U;",
            "  Std_ReturnType xfrm_ret;",
        ])
        if not (chain and chain[0].is_serializer):
            src_ptr = "data" if (ep.is_composite or ep.is_array) else "&data"
            out.extend([
                "  {",
                "    uint32 xfrm_idx;",
                f"    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) xfrm_src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))({src_ptr});",
                f"    xfrm_len = (uint32)sizeof({ep.c_type});",
                f"    if (xfrm_len > {buf_sz}U)",
                "    {",
                f"      xfrm_len = {buf_sz}U;",
                "    }",
                "    for (xfrm_idx = 0U; xfrm_idx < xfrm_len; xfrm_idx++)",
                "    {",
                "      xfrm_buf_a[xfrm_idx] = xfrm_src[xfrm_idx];",
                "    }",
                "  }",
            ])
        for idx, st, in_buf, out_buf in plan:
            if idx == 0 and st.is_serializer:
                d_arg = "data" if (ep.is_composite or ep.is_array) else "&data"
                out.append(f"  xfrm_ret = {st.tx_function}({out_buf}, &xfrm_len, {d_arg});")
            elif st.is_serializer:
                out.append(f"  xfrm_ret = {st.tx_function}({out_buf}, &xfrm_len, {in_buf});")
            else:
                out.append(f"  xfrm_ret = {st.tx_function}({out_buf}, &xfrm_len, {in_buf}, xfrm_len);")
            out.extend([
                "  if (xfrm_ret >= 0x80U)",
                "  {",
                "    return RTE_E_HARD_TRANSFORMER_ERROR;",
                "  }",
                "  else if (xfrm_ret != E_OK)",
                "  {",
                "    ret = RTE_E_SOFT_TRANSFORMER_ERROR;",
                "  }",
            ])
        return out, cur_buf, buf_sz

    def _emit_xfrm_rx_chain(ep: SwcDataEndpointModel, pre_decls: List[str], rx_body: List[str]) -> Tuple[List[str], int]:
        chain = list(reversed(list(getattr(ep, "transformer_chain", []) or [])))
        buf_sz = max(int(getattr(ep, "transformer_buffer_size", 0) or 0), 8)
        cur_buf = "xfrm_buf_a"
        uses_b = False
        has_deserializer = False
        plan: List[Tuple[object, str, Optional[str]]] = []
        for st in chain:
            if st.is_serializer:
                has_deserializer = True
                plan.append((st, cur_buf, None))
            else:
                out_buf = cur_buf if st.in_place else ("xfrm_buf_b" if cur_buf == "xfrm_buf_a" else "xfrm_buf_a")
                if out_buf == "xfrm_buf_b":
                    uses_b = True
                plan.append((st, cur_buf, out_buf))
                cur_buf = out_buf

        local_init = "{0}" if (ep.is_composite or ep.is_array) else ep.init_value
        local_ptr = "local_val" if ep.is_array else "&local_val"
        out: List[str] = [
            "  Std_ReturnType ret = RTE_E_OK;",
            f"  uint8 xfrm_buf_a[{buf_sz}U];",
        ]
        if uses_b:
            out.append(f"  uint8 xfrm_buf_b[{buf_sz}U];")
        out.extend([
            "  uint32 xfrm_len = 0U;",
            "  boolean data_available = FALSE;",
            "  Std_ReturnType xfrm_ret;",
            f"  {ep.c_type} local_val = {local_init};",
            *pre_decls,
            *rx_body,
        ])
        exec_unavail = bool(getattr(ep, "execute_despite_data_unavailability", False))
        for st, in_buf, out_buf in plan:
            if st.is_serializer:
                out.extend([
                    "  if ((data_available != FALSE) && (xfrm_len > 0U))",
                    "  {",
                    f"    xfrm_ret = {st.rx_function}({in_buf}, xfrm_len, {local_ptr});",
                    "    if (xfrm_ret >= 0x80U)",
                    "    {",
                    "      return RTE_E_HARD_TRANSFORMER_ERROR;",
                    "    }",
                    "    else if (xfrm_ret != E_OK)",
                    "    {",
                    "      ret = RTE_E_SOFT_TRANSFORMER_ERROR;",
                    "    }",
                    "  }",
                ])
            elif exec_unavail:
                out.extend([
                    "  {",
                    f"    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) xfrm_in = (data_available != FALSE) ? (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA)){in_buf} : NULL_PTR;",
                    "    uint32 xfrm_in_len = (data_available != FALSE) ? xfrm_len : 0U;",
                    f"    xfrm_ret = {st.rx_function}({out_buf}, &xfrm_len, xfrm_in, xfrm_in_len);",
                    "    if (xfrm_ret >= 0x80U)",
                    "    {",
                    "      return RTE_E_HARD_TRANSFORMER_ERROR;",
                    "    }",
                    "    else if (xfrm_ret != E_OK)",
                    "    {",
                    "      ret = RTE_E_SOFT_TRANSFORMER_ERROR;",
                    "    }",
                    "  }",
                ])
            else:
                out.extend([
                    "  if (data_available != FALSE)",
                    "  {",
                    f"    xfrm_ret = {st.rx_function}({out_buf}, &xfrm_len, {in_buf}, xfrm_len);",
                    "    if (xfrm_ret >= 0x80U)",
                    "    {",
                    "      return RTE_E_HARD_TRANSFORMER_ERROR;",
                    "    }",
                    "    else if (xfrm_ret != E_OK)",
                    "    {",
                    "      ret = RTE_E_SOFT_TRANSFORMER_ERROR;",
                    "    }",
                    "  }",
                ])

        if not has_deserializer:
            out.extend([
                "  if ((data_available != FALSE) && (xfrm_len > 0U))",
                "  {",
                "    uint32 xfrm_idx;",
                f"    uint32 xfrm_cp = (xfrm_len < (uint32)sizeof({ep.c_type})) ? xfrm_len : (uint32)sizeof({ep.c_type});",
                f"    P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) xfrm_dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR))({local_ptr});",
                "    for (xfrm_idx = 0U; xfrm_idx < xfrm_cp; xfrm_idx++)",
                "    {",
                f"      xfrm_dst[xfrm_idx] = {cur_buf}[xfrm_idx];",
                "    }",
                "  }",
            ])

        if ep.is_array:
            out.extend([
                "  {",
                "    uint32 dst_idx;",
                "    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) copy_src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(local_val);",
                "    P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) copy_dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR))(data);",
                f"    for (dst_idx = 0U; dst_idx < (uint32)sizeof({ep.c_type}); dst_idx++)",
                "    {",
                "      copy_dst[dst_idx] = copy_src[dst_idx];",
                "    }",
                "  }",
            ])
        else:
            out.append("  *(data) = local_val;")
        return out, buf_sz

    def _emit_sr_write_fn(
        fname: str,
        swc: SwcComponentModel,
        ep: SwcDataEndpointModel,
        appl_data: str,
    ) -> None:
        if fname in emitted_fns:
            return
        validation_errors = _validate_binding_combination(ep)
        if validation_errors:
            for err in validation_errors:
                if hasattr(report, "warnings"):
                    report.warnings.append(f"VALIDATION: {err}")
        emitted_fns.add(fname)
        ep_ioc_targets = list(getattr(ep, "ioc_targets", []) or [])
        if not ep_ioc_targets and ep.binding_kind == "IOC" and getattr(ep, "ioc_channel_name", ""):
            ep_ioc_targets = [(ep.ioc_channel_name, getattr(ep, "ioc_sender_id", None))]

        ep_xfrm = list(getattr(ep, "transformer_chain", []) or [])
        if ep.binding_kind in ("COM", "COM_SIGNAL_GROUP"):
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            if ep.binding_kind == "COM" and not ep_xfrm:
                arg_ref = "(const void *)(data)" if (ep.is_array or ep.is_composite) else "(const void *)(&data)"
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    f"  Std_ReturnType ret = Com_SendSignal({ep.com_signal_macro}, {arg_ref});",
                    "  return ret;",
                    "}",
                    "",
                ])
            elif ep.binding_kind == "COM_SIGNAL_GROUP" and not ep.com_sg_array_access and not ep_xfrm:
                gsigs = list(getattr(ep, "com_group_signals", []) or [])
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    "  Std_ReturnType ret;",
                ])
                if not gsigs:
                    lines.append("  (void)data;")
                lines.append("  SuspendAllInterrupts();")
                for gs in gsigs:
                    if gs.array_index is not None:
                        lines.append(f"  (void)Com_SendSignal({gs.group_signal_macro}, (const void *)(&data[{gs.array_index}]));")
                    elif gs.is_array_field:
                        lines.append(f"  (void)Com_SendSignal({gs.group_signal_macro}, (const void *)(data->{gs.field_name}));")
                    else:
                        lines.append(f"  (void)Com_SendSignal({gs.group_signal_macro}, (const void *)(&(data->{gs.field_name})));")
                lines.extend([
                    f"  ret = Com_SendSignalGroup({ep.com_signal_macro});",
                    "  ResumeAllInterrupts();",
                    "  return ret;",
                    "}",
                    "",
                ])
            elif ep.binding_kind == "COM_SIGNAL_GROUP" and not ep_xfrm:
                arg_ptr = (
                    f"(P2CONST(uint8, AUTOMATIC, COM_APPL_DATA))({'data' if (ep.is_array or ep.is_composite) else '&data'})"
                )
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    f"  Std_ReturnType drv_ret = Com_SendSignalGroupArray({ep.com_signal_macro}, {arg_ptr});",
                    "# if defined(COM_BUSY)",
                    "  if (drv_ret == COM_BUSY)",
                    "  {",
                    "    return RTE_E_COM_BUSY;",
                    "  }",
                    "# endif",
                    "  return drv_ret;",
                    "}",
                    "",
                ])
            else:
                xfrm_lines, final_buf, _buf_sz = _emit_xfrm_tx_chain(ep)
                send_call = (
                    f"Com_SendSignalGroupArray({ep.com_signal_macro}, (P2CONST(uint8, AUTOMATIC, COM_APPL_DATA)){final_buf})"
                    if ep.binding_kind == "COM_SIGNAL_GROUP"
                    else f"Com_SendSignal({ep.com_signal_macro}, (const void *){final_buf})"
                )
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    "  Std_ReturnType ret = RTE_E_OK;",
                    "  Std_ReturnType drv_ret;",
                    *xfrm_lines,
                    f"  drv_ret = {send_call};",
                    "  if (drv_ret == E_OK)",
                    "  {",
                    "    return ret;",
                    "  }",
                    "# if defined(COM_BUSY)",
                    "  if (drv_ret == COM_BUSY)",
                    "  {",
                    "    return RTE_E_COM_BUSY;",
                    "  }",
                    "# endif",
                    "  return drv_ret;",
                    "}",
                    "",
                ])
        elif ep.binding_kind == "LDCOM":
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            ld_ch = ldcom_ch_by_name.get(ep.ldcom_pdu_name)
            buf_sz = max(
                int(getattr(ld_ch, "buffer_size", 0) or 0),
                int(getattr(ep, "transformer_buffer_size", 0) or 0),
                8,
            )
            ident = _ldcom_ident(ep.ldcom_pdu_name)
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                "  Std_ReturnType drv_ret;",
                "  PduInfoType pdu_info;",
            ])
            if ep_xfrm:
                xfrm_lines, final_buf, _ = _emit_xfrm_tx_chain(ep)
                lines.extend(xfrm_lines)
                tx_ptr = final_buf
                tx_len_expr = "xfrm_len"
            else:
                src_ptr = "data" if (ep.is_composite or ep.is_array) else "&data"
                lines.extend([
                    f"  uint8 ldcom_buf[{buf_sz}U];",
                    f"  uint32 ldcom_len = (uint32)sizeof({ep.c_type});",
                    "  {",
                    "    uint32 ld_idx;",
                    f"    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) ld_src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))({src_ptr});",
                    f"    if (ldcom_len > {buf_sz}U)",
                    "    {",
                    f"      ldcom_len = {buf_sz}U;",
                    "    }",
                    "    for (ld_idx = 0U; ld_idx < ldcom_len; ld_idx++)",
                    "    {",
                    "      ldcom_buf[ld_idx] = ld_src[ld_idx];",
                    "    }",
                    "  }",
                ])
                tx_ptr = "ldcom_buf"
                tx_len_expr = "ldcom_len"

            use_shared_tx_buf = bool(
                ld_ch is not None and (ld_ch.api_type == "LDCOM_TP" or ld_ch.tx_confirmation_cbk or ld_ch.trigger_transmit_cbk)
            )
            if ep.ldcom_api_type == "LDCOM_TP":
                lines.extend([
                    "  SuspendAllInterrupts();",
                    f"  if (Rte_LdComTpTxBusy_{ident} != FALSE)",
                    "  {",
                    "    ResumeAllInterrupts();",
                    "    return RTE_E_LIMIT;",
                    "  }",
                    "  {",
                    "    uint32 tx_idx;",
                    f"    uint32 tx_cp = ({tx_len_expr} < {buf_sz}U) ? {tx_len_expr} : {buf_sz}U;",
                    "    for (tx_idx = 0U; tx_idx < tx_cp; tx_idx++)",
                    "    {",
                    f"      Rte_LdComTxBuf_{ident}[tx_idx] = {tx_ptr}[tx_idx];",
                    "    }",
                    f"    Rte_LdComTxLen_{ident} = tx_cp;",
                    f"    Rte_LdComTpTxOffset_{ident} = 0U;",
                    f"    Rte_LdComTpTxBusy_{ident} = TRUE;",
                    "  }",
                    "  ResumeAllInterrupts();",
                    f"  pdu_info.SduDataPtr = Rte_LdComTxBuf_{ident};",
                    f"  pdu_info.SduLength = (PduLengthType)Rte_LdComTxLen_{ident};",
                    f"  drv_ret = LdCom_Transmit({ep.ldcom_pdu_macro}, &pdu_info);",
                    "  if (drv_ret != E_OK)",
                    "  {",
                    "    SuspendAllInterrupts();",
                    f"    Rte_LdComTpTxBusy_{ident} = FALSE;",
                    "    ResumeAllInterrupts();",
                    "    return RTE_E_COM_STOPPED;",
                    "  }",
                    "  return ret;",
                    "}",
                    "",
                ])
            else:
                if use_shared_tx_buf:
                    lines.extend([
                        "  SuspendAllInterrupts();",
                        "  {",
                        "    uint32 tx_idx;",
                        f"    uint32 tx_cp = ({tx_len_expr} < {buf_sz}U) ? {tx_len_expr} : {buf_sz}U;",
                        "    for (tx_idx = 0U; tx_idx < tx_cp; tx_idx++)",
                        "    {",
                        f"      Rte_LdComTxBuf_{ident}[tx_idx] = {tx_ptr}[tx_idx];",
                        "    }",
                        f"    Rte_LdComTxLen_{ident} = tx_cp;",
                        "  }",
                        "  ResumeAllInterrupts();",
                    ])
                lines.extend([
                    f"  pdu_info.SduDataPtr = {tx_ptr};",
                    f"  pdu_info.SduLength = (PduLengthType){tx_len_expr};",
                    f"  drv_ret = LdCom_Transmit({ep.ldcom_pdu_macro}, &pdu_info);",
                    "  if (drv_ret != E_OK)",
                    "  {",
                    "    return RTE_E_COM_STOPPED;",
                    "  }",
                    "  return ret;",
                    "}",
                    "",
                ])
        elif ep.binding_kind == "IOC":
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                *_emit_ioc_tx_calls(ep_ioc_targets, ep.is_queued, ret_var="ret", init_ret=True),
            ])
            lines.extend(_emit_write_triggers(ep, bool(ep_ioc_targets)))
            lines.extend(["  return ret;", "}", ""])
        elif ep.binding_kind == "UNCONNECTED" or (not ep.shared_var_name and not ep.queue_var_name):
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                "  (void)data;",
                "  return RTE_E_OK;",
                "}",
                "",
            ])
        elif ep.is_queued and ep.queue_var_name:
            qvar = ep.queue_var_name
            qlen = ep.queue_length
            param_decl = (
                f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                if (ep.is_composite and not ep.is_array)
                else f"{ep.c_type} data"
            )
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                "  SuspendAllInterrupts();",
                f"  if ({qvar}.count >= (uint16){qlen}U)",
                "  {",
                f"    {qvar}.overflow = TRUE;",
                "    ret = RTE_E_LIMIT;",
                "  }",
                "  else",
                "  {",
            ])
            if ep.is_array:
                lines.extend([
                    "    uint32 idx;",
                    "    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                    f"    P2VAR(uint8, AUTOMATIC, RTE_VAR_ZERO_INIT) dst = (P2VAR(uint8, AUTOMATIC, RTE_VAR_ZERO_INIT))({qvar}.buf[{qvar}.tail]);",
                    f"    for (idx = 0U; idx < (uint32)sizeof({qvar}.buf[0]); idx++)",
                    "    {",
                    "      dst[idx] = src[idx];",
                    "    }",
                ])
            elif ep.is_composite:
                lines.append(f"    {qvar}.buf[{qvar}.tail] = *(data);")
            else:
                lines.append(f"    {qvar}.buf[{qvar}.tail] = data;")
            lines.extend([
                f"    {qvar}.tail = (uint16)(({qvar}.tail + 1U) % (uint16){qlen}U);",
                f"    {qvar}.count++;",
                "  }",
                "  ResumeAllInterrupts();",
            ])
            if ep_ioc_targets:
                lines.extend(_emit_ioc_tx_calls(ep_ioc_targets, True, ret_var="ret", init_ret=False))
            lines.extend(_emit_write_triggers(ep, True))
            lines.extend(["  return ret;", "}", ""])
        elif ep.is_array:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                "  uint32 idx;",
                "  P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                f"  P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT) dst = (P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT))({ep.shared_var_name});",
                f"  for (idx = 0U; idx < (uint32)sizeof({ep.shared_var_name}); idx++)",
                "  {",
                "    dst[idx] = src[idx];",
                "  }",
            ])
            if ep_ioc_targets:
                lines.extend(_emit_ioc_tx_calls(ep_ioc_targets, False, ret_var="ret", init_ret=False))
            lines.extend(_emit_write_triggers(ep, bool(ep_ioc_targets)))
            lines.extend(["  return ret;", "}", ""])
        elif ep.is_composite:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data)",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                "  Rte_DisableOSInterrupts();",
                f"  {ep.shared_var_name} = *(data);",
                "  Rte_EnableOSInterrupts();",
            ])
            if ep_ioc_targets:
                lines.extend(_emit_ioc_tx_calls(ep_ioc_targets, False, ret_var="ret", init_ret=False))
            lines.extend(_emit_write_triggers(ep, bool(ep_ioc_targets)))
            lines.extend(["  return ret;", "}", ""])
        else:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                f"  {ep.shared_var_name} = data;",
            ])
            if ep_ioc_targets:
                lines.extend(_emit_ioc_tx_calls(ep_ioc_targets, False, ret_var="ret", init_ret=False))
            lines.extend(_emit_write_triggers(ep, bool(ep_ioc_targets)))
            lines.extend(["  return ret;", "}", ""])

    def _emit_sr_read_fn(
        fname: str,
        swc: SwcComponentModel,
        ep: SwcDataEndpointModel,
        appl_var: str,
    ) -> None:
        if fname in emitted_fns:
            return
        read_validation_errors = _validate_binding_combination(ep)
        if read_validation_errors and hasattr(report, "warnings"):
            for err in read_validation_errors:
                report.warnings.append(f"VALIDATION: {err}")
        emitted_fns.add(fname)
        ep_xfrm = list(getattr(ep, "transformer_chain", []) or [])
        if ep.binding_kind in ("COM", "COM_SIGNAL_GROUP"):
            param_decl = (
                f"{ep.c_type} data"
                if ep.is_array
                else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
            )
            if ep.binding_kind == "COM" and not ep_xfrm:
                if ep.is_array or ep.is_composite:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  return Com_ReceiveSignal({ep.com_signal_macro}, (void *)(data));",
                        "}",
                        "",
                    ])
                else:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  {ep.c_type} local_val = {ep.init_value};",
                        f"  Std_ReturnType ret = Com_ReceiveSignal({ep.com_signal_macro}, (void *)(&local_val));",
                        "  *(data) = local_val;",
                        "  return ret;",
                        "}",
                        "",
                    ])
            elif ep.binding_kind == "COM_SIGNAL_GROUP" and not ep.com_sg_array_access and not ep_xfrm:
                gsigs = list(getattr(ep, "com_group_signals", []) or [])
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    "  Std_ReturnType ret;",
                ])
                if not gsigs:
                    lines.append("  (void)data;")
                lines.extend([
                    "  SuspendAllInterrupts();",
                    f"  ret = Com_ReceiveSignalGroup({ep.com_signal_macro});",
                ])
                for gs in gsigs:
                    if gs.array_index is not None:
                        lines.append(f"  (void)Com_ReceiveSignal({gs.group_signal_macro}, (void *)(&data[{gs.array_index}]));")
                    elif gs.is_array_field:
                        lines.append(f"  (void)Com_ReceiveSignal({gs.group_signal_macro}, (void *)(data->{gs.field_name}));")
                    else:
                        lines.append(f"  (void)Com_ReceiveSignal({gs.group_signal_macro}, (void *)(&(data->{gs.field_name})));")
                lines.extend([
                    "  ResumeAllInterrupts();",
                    "  return ret;",
                    "}",
                    "",
                ])
            elif ep.binding_kind == "COM_SIGNAL_GROUP" and not ep_xfrm:
                if ep.is_array or ep.is_composite:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  return Com_ReceiveSignalGroupArray({ep.com_signal_macro}, (P2VAR(uint8, AUTOMATIC, COM_APPL_VAR))(data));",
                        "}",
                        "",
                    ])
                else:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  {ep.c_type} local_val = {ep.init_value};",
                        f"  Std_ReturnType ret = Com_ReceiveSignalGroupArray({ep.com_signal_macro}, (P2VAR(uint8, AUTOMATIC, COM_APPL_VAR))(&local_val));",
                        "  *(data) = local_val;",
                        "  return ret;",
                        "}",
                        "",
                    ])
            else:
                buf_sz = max(int(getattr(ep, "transformer_buffer_size", 0) or 0), 8)
                recv_call = (
                    f"Com_ReceiveSignalGroupArray({ep.com_signal_macro}, (P2VAR(uint8, AUTOMATIC, COM_APPL_VAR))xfrm_buf_a)"
                    if ep.binding_kind == "COM_SIGNAL_GROUP"
                    else f"Com_ReceiveSignal({ep.com_signal_macro}, (void *)xfrm_buf_a)"
                )
                rx_body = [
                    f"  drv_ret = {recv_call};",
                    "  if (drv_ret == E_OK)",
                    "  {",
                    "    data_available = TRUE;",
                    f"    xfrm_len = {buf_sz}U;",
                    "  }",
                    "# if defined(COM_BUSY)",
                    "  else if (drv_ret == COM_BUSY)",
                    "  {",
                    "    return RTE_E_COM_BUSY;",
                    "  }",
                    "# endif",
                ]
                rx_lines, _ = _emit_xfrm_rx_chain(ep, ["  Std_ReturnType drv_ret;"], rx_body)
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    *rx_lines,
                    "  if (ret != RTE_E_OK)",
                    "  {",
                    "    return ret;",
                    "  }",
                    "  return drv_ret;",
                    "}",
                    "",
                ])
        elif ep.binding_kind == "LDCOM":
            param_decl = (
                f"{ep.c_type} data"
                if ep.is_array
                else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
            )
            ld_ch = ldcom_ch_by_name.get(ep.ldcom_pdu_name)
            buf_sz = max(
                int(getattr(ld_ch, "buffer_size", 0) or 0),
                int(getattr(ep, "transformer_buffer_size", 0) or 0),
                8,
            )
            ident = _ldcom_ident(ep.ldcom_pdu_name)
            if ep_xfrm:
                pre_decls = ["  boolean lost_data = FALSE;"]
                rx_body = ["  SuspendAllInterrupts();"]
                if ep.is_queued:
                    qlen = max(1, int(ep.queue_length or 1))
                    rx_body.extend([
                        f"  if (Rte_LdComRxQLost_{ident} != FALSE)",
                        "  {",
                        "    lost_data = TRUE;",
                        f"    Rte_LdComRxQLost_{ident} = FALSE;",
                        "  }",
                        f"  if (Rte_LdComRxQCount_{ident} > 0U)",
                        "  {",
                        "    uint32 rx_idx;",
                        f"    xfrm_len = Rte_LdComRxQLen_{ident}[Rte_LdComRxQHead_{ident}];",
                        f"    if (xfrm_len > {buf_sz}U) {{ xfrm_len = {buf_sz}U; }}",
                        "    for (rx_idx = 0U; rx_idx < xfrm_len; rx_idx++)",
                        "    {",
                        f"      xfrm_buf_a[rx_idx] = Rte_LdComRxQBuf_{ident}[Rte_LdComRxQHead_{ident}][rx_idx];",
                        "    }",
                        f"    Rte_LdComRxQHead_{ident} = (uint16)((Rte_LdComRxQHead_{ident} + 1U) % (uint16){qlen}U);",
                        f"    Rte_LdComRxQCount_{ident}--;",
                        "    data_available = TRUE;",
                        "  }",
                    ])
                else:
                    rx_body.extend([
                        f"  if (Rte_LdComRxAvail_{ident} != FALSE)",
                        "  {",
                        "    uint32 rx_idx;",
                        f"    xfrm_len = Rte_LdComRxLen_{ident};",
                        f"    if (xfrm_len > {buf_sz}U) {{ xfrm_len = {buf_sz}U; }}",
                        "    for (rx_idx = 0U; rx_idx < xfrm_len; rx_idx++)",
                        "    {",
                        f"      xfrm_buf_a[rx_idx] = Rte_LdComRxBuf_{ident}[rx_idx];",
                        "    }",
                        "    data_available = TRUE;",
                        *(
                            [f"    Rte_LdComRxAvail_{ident} = FALSE;"]
                            if getattr(ep, "execute_despite_data_unavailability", False)
                            else []
                        ),
                        "  }",
                    ])
                rx_body.append("  ResumeAllInterrupts();")
                rx_lines, _ = _emit_xfrm_rx_chain(ep, pre_decls, rx_body)
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    *rx_lines,
                    "  if (ret != RTE_E_OK)",
                    "  {",
                    "    return ret;",
                    "  }",
                    "  if (lost_data != FALSE)",
                    "  {",
                    "    return RTE_E_LOST_DATA;",
                    "  }",
                    "  if (data_available == FALSE)",
                    "  {",
                    "    return RTE_E_NO_DATA;",
                    "  }",
                    "  return RTE_E_OK;",
                    "}",
                    "",
                ])
            else:
                local_init = "{0}" if (ep.is_composite or ep.is_array) else ep.init_value
                local_ptr = "local_val" if ep.is_array else "&local_val"
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    f"  uint8 ldcom_buf[{buf_sz}U];",
                    "  uint32 rx_len = 0U;",
                    "  boolean data_available = FALSE;",
                    "  boolean lost_data = FALSE;",
                    f"  {ep.c_type} local_val = {local_init};",
                    "  SuspendAllInterrupts();",
                ])
                if ep.is_queued:
                    qlen = max(1, int(ep.queue_length or 1))
                    lines.extend([
                        f"  if (Rte_LdComRxQLost_{ident} != FALSE)",
                        "  {",
                        "    lost_data = TRUE;",
                        f"    Rte_LdComRxQLost_{ident} = FALSE;",
                        "  }",
                        f"  if (Rte_LdComRxQCount_{ident} > 0U)",
                        "  {",
                        "    uint32 rx_idx;",
                        f"    rx_len = Rte_LdComRxQLen_{ident}[Rte_LdComRxQHead_{ident}];",
                        f"    if (rx_len > {buf_sz}U) {{ rx_len = {buf_sz}U; }}",
                        "    for (rx_idx = 0U; rx_idx < rx_len; rx_idx++)",
                        "    {",
                        f"      ldcom_buf[rx_idx] = Rte_LdComRxQBuf_{ident}[Rte_LdComRxQHead_{ident}][rx_idx];",
                        "    }",
                        f"    Rte_LdComRxQHead_{ident} = (uint16)((Rte_LdComRxQHead_{ident} + 1U) % (uint16){qlen}U);",
                        f"    Rte_LdComRxQCount_{ident}--;",
                        "    data_available = TRUE;",
                        "  }",
                    ])
                else:
                    lines.extend([
                        f"  if (Rte_LdComRxAvail_{ident} != FALSE)",
                        "  {",
                        "    uint32 rx_idx;",
                        f"    rx_len = Rte_LdComRxLen_{ident};",
                        f"    if (rx_len > {buf_sz}U) {{ rx_len = {buf_sz}U; }}",
                        "    for (rx_idx = 0U; rx_idx < rx_len; rx_idx++)",
                        "    {",
                        f"      ldcom_buf[rx_idx] = Rte_LdComRxBuf_{ident}[rx_idx];",
                        "    }",
                        "    data_available = TRUE;",
                        "  }",
                    ])
                lines.extend([
                    "  ResumeAllInterrupts();",
                    "  if ((data_available != FALSE) && (rx_len > 0U))",
                    "  {",
                    "    uint32 cp_idx;",
                    f"    uint32 cp_len = (rx_len < (uint32)sizeof({ep.c_type})) ? rx_len : (uint32)sizeof({ep.c_type});",
                    f"    P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) cp_dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR))({local_ptr});",
                    "    for (cp_idx = 0U; cp_idx < cp_len; cp_idx++)",
                    "    {",
                    "      cp_dst[cp_idx] = ldcom_buf[cp_idx];",
                    "    }",
                    "  }",
                ])
                if ep.is_array:
                    lines.extend([
                        "  {",
                        "    uint32 out_idx;",
                        "    P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) out_src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(local_val);",
                        "    P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) out_dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR))(data);",
                        f"    for (out_idx = 0U; out_idx < (uint32)sizeof({ep.c_type}); out_idx++)",
                        "    {",
                        "      out_dst[out_idx] = out_src[out_idx];",
                        "    }",
                        "  }",
                    ])
                else:
                    lines.append("  *(data) = local_val;")
                lines.extend([
                    "  if (lost_data != FALSE)",
                    "  {",
                    "    return RTE_E_LOST_DATA;",
                    "  }",
                    "  if (data_available == FALSE)",
                    "  {",
                    "    return RTE_E_NO_DATA;",
                    "  }",
                    "  return RTE_E_OK;",
                    "}",
                    "",
                ])
        elif ep.binding_kind == "IOC":
            ioc_fn = f"IocReceive_{ep.ioc_channel_name}" if ep.is_queued else f"IocRead_{ep.ioc_channel_name}"
            param_decl = (
                f"{ep.c_type} data"
                if ep.is_array
                else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
            )
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                f"  Std_ReturnType ioc_ret = {ioc_fn}(data);",
                "  if (ioc_ret == IOC_E_OK)",
                "  {",
                "    ret = RTE_E_OK;",
                "  }",
            ])
            if ep.is_queued:
                lines.extend([
                    "  else if (ioc_ret == IOC_E_NO_DATA)",
                    "  {",
                    "    ret = RTE_E_NO_DATA;",
                    "  }",
                    "  else if (ioc_ret == IOC_E_LOST_DATA)",
                    "  {",
                    "    ret = RTE_E_LOST_DATA;",
                    "  }",
                ])
            lines.extend([
                "  else",
                "  {",
                f"    ret = {ioc_err_fallback};",
                "  }",
                "  return ret;",
                "}",
                "",
            ])
        elif ep.is_queued and ep.queue_var_name:
            qvar = ep.queue_var_name
            qlen = ep.queue_length
            param_decl = (
                f"{ep.c_type} data"
                if ep.is_array
                else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
            )
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                "{",
                "  Std_ReturnType ret = RTE_E_OK;",
                "  SuspendAllInterrupts();",
                f"  if ({qvar}.count == 0U)",
                "  {",
                "    ret = RTE_E_NO_DATA;",
                "  }",
                "  else",
                "  {",
            ])
            if ep.is_array:
                lines.extend([
                    "    uint32 idx;",
                    f"    P2CONST(uint8, AUTOMATIC, RTE_VAR_ZERO_INIT) src = (P2CONST(uint8, AUTOMATIC, RTE_VAR_ZERO_INIT))({qvar}.buf[{qvar}.head]);",
                    "    P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA) dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                    f"    for (idx = 0U; idx < (uint32)sizeof({qvar}.buf[0]); idx++)",
                    "    {",
                    "      dst[idx] = src[idx];",
                    "    }",
                ])
            else:
                lines.append(f"    *(data) = {qvar}.buf[{qvar}.head];")
            lines.extend([
                f"    {qvar}.head = (uint16)(({qvar}.head + 1U) % (uint16){qlen}U);",
                f"    {qvar}.count--;",
                f"    if ({qvar}.overflow != FALSE)",
                "    {",
                f"      {qvar}.overflow = FALSE;",
                "      ret = RTE_E_LOST_DATA;",
                "    }",
                "  }",
                "  ResumeAllInterrupts();",
                "  return ret;",
                "}",
                "",
            ])
        elif ep.binding_kind == "UNCONNECTED" or (not ep.shared_var_name and not ep.queue_var_name):
            if ep.is_array:
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                    "{",
                    "  uint32 idx;",
                    "  P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR))(data);",
                    f"  for (idx = 0U; idx < (uint32)sizeof({ep.c_type}); idx++)",
                    "  {",
                    "    dst[idx] = 0U;",
                    "  }",
                    "  return RTE_E_UNCONNECTED;",
                    "}",
                    "",
                ])
            elif ep.is_composite:
                init = ep.init_value if (ep.init_value or "").startswith("{") else "{0}"
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                    "{",
                    f"  *(data) = ({ep.c_type}){init};",
                    "  return RTE_E_UNCONNECTED;",
                    "}",
                    "",
                ])
            else:
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                    "{",
                    f"  *(data) = {ep.init_value};",
                    "  return RTE_E_UNCONNECTED;",
                    "}",
                    "",
                ])
        elif ep.is_composite and not ep.is_array:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                "{",
                "  Rte_DisableOSInterrupts();",
                f"  *(data) = {ep.shared_var_name};",
                "  Rte_EnableOSInterrupts();",
                "  return RTE_E_OK;",
                "}",
                "",
            ])
        elif ep.is_array:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                "{",
                "  uint32 idx;",
                f"  P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT) src = (P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT))({ep.shared_var_name});",
                "  P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA) dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                f"  for (idx = 0U; idx < (uint32)sizeof({ep.shared_var_name}); idx++)",
                "  {",
                "    dst[idx] = src[idx];",
                "  }",
                "  return RTE_E_OK;",
                "}",
                "",
            ])
        else:
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                "{",
                f"  *(data) = {ep.shared_var_name};",
                "  return RTE_E_OK;",
                "}",
                "",
            ])

    def _emit_mode_point_fn(fname: str, mp: SwcModePointModel) -> None:
        if fname in emitted_fns:
            return
        emitted_fns.add(fname)
        mc = _mode_c_type(mp)
        if mp.kind == "SWITCH":
            if getattr(mp, "has_state_machine", False) and mp.state_var_name:
                mvals = list(getattr(mp, "mode_values", []) or [])
                num_modes = len({v for _, v in mvals}) if mvals else len(mp.modes)
                num_modes = max(1, num_modes)
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({mc} nextMode)",
                    "{",
                    "  Std_ReturnType ret = RTE_E_OK;",
                    f"  uint8 internalIndexNextMode = Rte_GetInternalModeIndex_{mc}(nextMode);",
                    "  uint8 internalIndexCurrentMode;",
                    f"  {mc} currentMode;",
                    "  SuspendOSInterrupts();",
                    f"  currentMode = {mp.state_var_name};",
                    f"  internalIndexCurrentMode = Rte_GetInternalModeIndex_{mc}(currentMode);",
                    f"  if (internalIndexNextMode >= {num_modes}U)",
                    "  {",
                    "    ResumeOSInterrupts();",
                    "    ret = RTE_E_LIMIT;",
                    "  }",
                    f"  else if (internalIndexCurrentMode >= {num_modes}U)",
                    "  {",
                    "    ResumeOSInterrupts();",
                    "    ret = RTE_E_LIMIT;",
                    "  }",
                    "  else",
                    "  {",
                    f"    {mp.state_var_name} = nextMode;",
                    "    ResumeOSInterrupts();",
                    *_emit_trigger_lines(mp.trigger_targets, indent="    "),
                    "  }",
                    "  return ret;",
                    "}",
                    "",
                ])
            else:
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({mc} nextMode)",
                    "{",
                    "  Std_ReturnType ret = RTE_E_OK;",
                    "  (void)nextMode;",
                    *_emit_trigger_lines(mp.trigger_targets),
                    "  return ret;",
                    "}",
                    "",
                ])
        else:
            if getattr(mp, "has_state_machine", False) and mp.state_var_name:
                lines.extend([
                    f"FUNC({mc}, RTE_CODE) {fname}(void)",
                    "{",
                    f"  {mc} curMode;",
                    f"  curMode = {mp.state_var_name};",
                    "  return curMode;",
                    "}",
                    "",
                ])
            else:
                lines.extend([
                    f"FUNC({mc}, RTE_CODE) {fname}(void)",
                    "{",
                    f"  return {_mode_init_macro(mp)};",
                    "}",
                    "",
                ])

    def _emit_cs_call_fn(fname: str, call: SwcClientCallModel, appl_var: str) -> None:
        if fname in emitted_fns:
            return
        emitted_fns.add(fname)
        params_s = _cs_param_list_str(call, appl_var)
        lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {fname}({params_s})")
        lines.append("{")
        if call.connected and call.server_symbol:
            srv_handle = getattr(call, "server_instance_handle", "")
            call_args = (
                ([srv_handle] if srv_handle else [])
                + list(call.port_defined_args)
                + [a.name for a in call.arguments]
            )
            arg_str = ", ".join(call_args)
            if call.has_errors:
                lines.append(f"  return {call.server_symbol}({arg_str});")
            else:
                lines.append(f"  {call.server_symbol}({arg_str});")
                lines.append("  return RTE_E_OK;")
        else:
            for a in call.arguments:
                lines.append(f"  (void){a.name};")
            lines.append("  return RTE_E_UNCONNECTED;")
        lines.extend(["}", ""])

    # Deduplicate function definitions by C symbol (in case multiple instances share SwcType)
    emitted_fns: Set[str] = set()
    for swc in app_swcs:
        is_multi = getattr(swc, "is_multi_instantiated", False)
        is_first_app = first_app_for_type.get(swc.swc_type_name) == os_app
        fn_owner = _c_ident(swc.instance_name) if is_multi else swc.swc_type_name
        swc_upper = _guard_ident(swc.swc_type_name)
        appl_var = f"RTE_{swc_upper}_APPL_VAR"
        appl_data = f"RTE_{swc_upper}_APPL_DATA"

        for cp in getattr(swc, "cal_params", []) or []:
            if not getattr(cp, "is_pb_variant", False) or not getattr(cp, "pb_slot_name", ""):
                continue
            if (cp.is_shared or not is_multi) and not is_first_app:
                continue
            cp_owner = (
                _c_ident(swc.swc_type_name)
                if (cp.is_shared or not is_multi)
                else _c_ident(swc.instance_name)
            )
            cp_fn = f"Rte_CData_{cp_owner}_{cp.short_name}"
            if cp_fn in emitted_fns:
                continue
            emitted_fns.add(cp_fn)
            if cp.is_composite or cp.is_array:
                ret_decl = f"P2CONST({cp.c_type}, TYPEDEF, RTE_CONST)"
                lines.extend([
                    f"FUNC({ret_decl}, RTE_CODE) {cp_fn}(void)",
                    "{",
                    f"  static CONST({cp.c_type}, RTE_CONST) fallback_val = {cp.init_value};",
                    f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{cp.pb_slot_name} != NULL_PTR))",
                    "  {",
                    f"    return Rte_ConfigPtr->{cp.pb_slot_name};",
                    "  }",
                    "  return &fallback_val;",
                    "}",
                    "",
                ])
            else:
                lines.extend([
                    f"FUNC({cp.c_type}, RTE_CODE) {cp_fn}(void)",
                    "{",
                    f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{cp.pb_slot_name} != NULL_PTR))",
                    "  {",
                    f"    return *(Rte_ConfigPtr->{cp.pb_slot_name});",
                    "  }",
                    f"  return {cp.init_value};",
                    "}",
                    "",
                ])

        for ep in swc.writes:
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Send" if ep.is_queued else "Rte_Write"
            fname = f"{prefix}_{fn_owner}_{ep.port_name}_{ep.data_element_name}"
            if getattr(ep, "is_pb_variant", False) and getattr(ep, "pb_variant_endpoints", None):
                for v_cname, v_ep in ep.pb_variant_endpoints:
                    _emit_sr_write_fn(f"{fname}_{v_cname}", swc, v_ep, appl_data)
                if fname not in emitted_fns:
                    emitted_fns.add(fname)
                    param_decl = (
                        f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                        if (ep.is_composite and not ep.is_array)
                        else f"{ep.c_type} data"
                    )
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{ep.pb_slot_name} != NULL_PTR))",
                        "  {",
                        f"    return Rte_ConfigPtr->{ep.pb_slot_name}(data);",
                        "  }",
                        "  (void)data;",
                        "  return RTE_E_UNCONNECTED;",
                        "}",
                        "",
                    ])
            else:
                _emit_sr_write_fn(fname, swc, ep, appl_data)

        for ep in swc.reads:
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Receive" if ep.is_queued else "Rte_Read"
            fname = f"{prefix}_{fn_owner}_{ep.port_name}_{ep.data_element_name}"
            if getattr(ep, "is_pb_variant", False) and getattr(ep, "pb_variant_endpoints", None):
                for v_cname, v_ep in ep.pb_variant_endpoints:
                    _emit_sr_read_fn(f"{fname}_{v_cname}", swc, v_ep, appl_var)
                if fname not in emitted_fns:
                    emitted_fns.add(fname)
                    param_decl = (
                        f"{ep.c_type} data"
                        if ep.is_array
                        else f"P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data"
                    )
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                        "{",
                        f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{ep.pb_slot_name} != NULL_PTR))",
                        "  {",
                        f"    return Rte_ConfigPtr->{ep.pb_slot_name}(data);",
                        "  }",
                        "  (void)data;",
                        "  return RTE_E_UNCONNECTED;",
                        "}",
                        "",
                    ])
            else:
                _emit_sr_read_fn(fname, swc, ep, appl_var)

        emit_shared_irv_fns = (not is_multi) or (first_app_for_type.get(swc.swc_type_name) == os_app)
        for irv in (getattr(swc, "irvs", []) or []) if emit_shared_irv_fns else []:
            if not (irv.is_composite or irv.is_array):
                continue
            irv_lval = f"(*(self->Irv_{irv.short_name}))" if is_multi else irv.var_name
            inst_param = f"Rte_Instance_{swc.swc_type_name} self"
            for r_name in irv.reader_runnables:
                fname = f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}"
                if fname in emitted_fns:
                    continue
                emitted_fns.add(fname)
                if irv.is_array:
                    sig = f"{inst_param}, {irv.c_type} data" if is_multi else f"{irv.c_type} data"
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}({sig})",
                        "{",
                        "  uint32 idx;",
                        f"  P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT) src = (P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT))({irv_lval});",
                        "  P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA) dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                        "  SuspendAllInterrupts();",
                        f"  for (idx = 0U; idx < (uint32)sizeof({irv_lval}); idx++)",
                        "  {",
                        "    dst[idx] = src[idx];",
                        "  }",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])
                else:
                    sig = inst_param if is_multi else "void"
                    lines.extend([
                        f"FUNC({irv.c_type}, RTE_CODE) {fname}({sig})",
                        "{",
                        f"  {irv.c_type} local_val;",
                        "  SuspendAllInterrupts();",
                        f"  local_val = {irv_lval};",
                        "  ResumeAllInterrupts();",
                        "  return local_val;",
                        "}",
                        "",
                    ])
            for w_name in irv.writer_runnables:
                fname = f"Rte_IrvWrite_{swc.swc_type_name}_{w_name}_{irv.short_name}"
                if fname in emitted_fns:
                    continue
                emitted_fns.add(fname)
                if irv.is_array:
                    sig = f"{inst_param}, {irv.c_type} data" if is_multi else f"{irv.c_type} data"
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}({sig})",
                        "{",
                        "  uint32 idx;",
                        "  P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                        f"  P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT) dst = (P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT))({irv_lval});",
                        "  SuspendAllInterrupts();",
                        f"  for (idx = 0U; idx < (uint32)sizeof({irv_lval}); idx++)",
                        "  {",
                        "    dst[idx] = src[idx];",
                        "  }",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])
                else:
                    sig = (
                        f"{inst_param}, P2CONST({irv.c_type}, AUTOMATIC, {appl_data}) data"
                        if is_multi
                        else f"P2CONST({irv.c_type}, AUTOMATIC, {appl_data}) data"
                    )
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}({sig})",
                        "{",
                        "  SuspendAllInterrupts();",
                        f"  {irv_lval} = *(data);",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])

        for mp in swc.mode_points:
            if not is_multi and not _is_fn_backed_mode_point(mp):
                continue
            mc = _mode_c_type(mp)
            fname = (
                f"Rte_Switch_{fn_owner}_{mp.port_name}_{mp.mode_group_name}"
                if mp.kind == "SWITCH"
                else f"Rte_Mode_{fn_owner}_{mp.port_name}_{mp.mode_group_name}"
            )
            if getattr(mp, "is_pb_variant", False) and getattr(mp, "pb_variant_modes", None):
                for v_cname, v_mp in mp.pb_variant_modes:
                    _emit_mode_point_fn(f"{fname}_{v_cname}", v_mp)
                if fname not in emitted_fns:
                    emitted_fns.add(fname)
                    if mp.kind == "SWITCH":
                        lines.extend([
                            f"FUNC(Std_ReturnType, RTE_CODE) {fname}({mc} nextMode)",
                            "{",
                            f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{mp.pb_slot_name} != NULL_PTR))",
                            "  {",
                            f"    return Rte_ConfigPtr->{mp.pb_slot_name}(nextMode);",
                            "  }",
                            "  (void)nextMode;",
                            "  return RTE_E_UNCONNECTED;",
                            "}",
                            "",
                        ])
                    else:
                        lines.extend([
                            f"FUNC({mc}, RTE_CODE) {fname}(void)",
                            "{",
                            f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{mp.pb_slot_name} != NULL_PTR))",
                            "  {",
                            f"    return Rte_ConfigPtr->{mp.pb_slot_name}();",
                            "  }",
                            f"  return {_mode_init_macro(mp)};",
                            "}",
                            "",
                        ])
            else:
                _emit_mode_point_fn(fname, mp)

        for call in swc.calls:
            if not call.connected and not is_multi and not getattr(call, "is_pb_variant", False):
                continue
            fname = f"Rte_Call_{fn_owner}_{call.port_name}_{call.operation_name}"
            if getattr(call, "is_pb_variant", False) and getattr(call, "pb_variant_calls", None):
                for v_cname, v_call in call.pb_variant_calls:
                    _emit_cs_call_fn(f"{fname}_{v_cname}", v_call, appl_var)
                if fname not in emitted_fns:
                    emitted_fns.add(fname)
                    params_s = _cs_param_list_str(call, appl_var)
                    args_fwd = ", ".join(a.name for a in call.arguments)
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({params_s})",
                        "{",
                        f"  if ((Rte_ConfigPtr != NULL_PTR) && (Rte_ConfigPtr->{call.pb_slot_name} != NULL_PTR))",
                        "  {",
                        f"    return Rte_ConfigPtr->{call.pb_slot_name}({args_fwd});",
                        "  }",
                        *[f"  (void){a.name};" for a in call.arguments],
                        "  return RTE_E_UNCONNECTED;",
                        "}",
                        "",
                    ])
            else:
                _emit_cs_call_fn(fname, call, appl_var)

        if is_multi:
            het_set = set(getattr(swc, "heterogeneous_eas", []) or [])
            for ea in swc.exclusive_areas:
                if ea.short_name not in het_set:
                    continue
                ent_fn = f"Rte_Enter_{fn_owner}_{ea.short_name}"
                ext_fn = f"Rte_Exit_{fn_owner}_{ea.short_name}"
                enter_expr, exit_expr = _exclusive_area_expr(ea)
                if ent_fn not in emitted_fns:
                    emitted_fns.add(ent_fn)
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {ent_fn}(void)",
                        "{",
                        f"  {enter_expr};",
                        "}",
                        "",
                    ])
                if ext_fn not in emitted_fns:
                    emitted_fns.add(ext_fn)
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {ext_fn}(void)",
                        "{",
                        f"  {exit_expr};",
                        "}",
                        "",
                    ])

    lines.extend([
        f"#define {e_app_code}",
        '#include "Rte_MemMap.h"',
        "",
    ])

    multi_swcs_in_app = [s for s in app_swcs if getattr(s, "is_multi_instantiated", False)]
    if multi_swcs_in_app:
        lines.extend([
            "#define RTE_START_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for swc in multi_swcs_in_app:
            fn_owner = _c_ident(swc.instance_name)
            merged_swc = merged_by_type.get(swc.swc_type_name, swc)
            slots = _build_cds_layout(merged_swc)
            pim_by_name = {p.short_name: p.var_name for p in getattr(swc, "pims", []) or []}
            irv_by_name = {i.short_name: i.var_name for i in getattr(swc, "irvs", []) or []}
            cal_by_name = {c.short_name: c.var_name for c in getattr(swc, "cal_params", []) or [] if not c.is_shared}
            init_vals: List[str] = []
            for slot in slots:
                skind = slot["kind"]
                skey = slot["key"]
                if skind == "PIM":
                    init_vals.append(f"&{pim_by_name[skey]}")
                elif skind == "IRV":
                    init_vals.append(f"&{irv_by_name[skey]}")
                elif skind == "CDATA":
                    init_vals.append(f"&{cal_by_name[skey]}")
                elif skind == "CDATA_FN":
                    init_vals.append(f"Rte_CData_{fn_owner}_{skey}")
                elif skind == "SR_READ":
                    p_n, de_n = skey
                    init_vals.append(f"Rte_{slot['prefix']}_{fn_owner}_{p_n}_{de_n}")
                elif skind == "SR_WRITE":
                    p_n, de_n = skey
                    init_vals.append(f"Rte_{slot['prefix']}_{fn_owner}_{p_n}_{de_n}")
                elif skind == "CS_CALL":
                    p_n, op_n = skey
                    init_vals.append(f"Rte_Call_{fn_owner}_{p_n}_{op_n}")
                elif skind == "MODE":
                    p_n, mg_n, _mk = skey
                    mp_pfx = "Switch" if slot["mode_kind"] == "SWITCH" else "Mode"
                    init_vals.append(f"Rte_{mp_pfx}_{fn_owner}_{p_n}_{mg_n}")
                elif skind == "EA_ENTER":
                    init_vals.append(f"Rte_Enter_{fn_owner}_{skey}")
                elif skind == "EA_EXIT":
                    init_vals.append(f"Rte_Exit_{fn_owner}_{skey}")
                else:
                    init_vals.append("0U")
            lines.append(f"STATIC CONST(struct Rte_CDS_{swc.swc_type_name}, RTE_CONST) Rte_CDSObj_{fn_owner} = {{")
            for idx_s, val_s in enumerate(init_vals):
                comma = "," if idx_s < len(init_vals) - 1 else ""
                lines.append(f"  {val_s}{comma}")
            lines.extend([
                "};",
                f"CONSTP2CONST(struct Rte_CDS_{swc.swc_type_name}, RTE_CONST, RTE_CONST) Rte_Inst_{fn_owner} = &Rte_CDSObj_{fn_owner};",
                "",
            ])
        lines.extend([
            "#define RTE_STOP_SEC_CONST_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    for task in app_tasks:
        lines.extend(_render_task_function(task))

    return "\n".join(lines)


def render_rte_compiler_cfg_h(model: RteProjectModel) -> str:
    """Render ``Rte_Compiler_Cfg.h`` with standard RTE and per-SWC memory class macros."""
    lines: List[str] = [
        "#ifndef RTE_COMPILER_CFG_H",
        "# define RTE_COMPILER_CFG_H",
        "",
        "/* Global RTE memory classes */",
        "# define RTE_CODE",
        "# define RTE_VAR_NOINIT",
        "# define RTE_VAR_ZERO_INIT",
        "# define RTE_VAR_INIT",
        "# define RTE_VAR_DEFAULT_RTE_PIM_GROUP",
        "# define RTE_CONST",
        *(
            ["# define RTE_PBCFG", "# define RTE_CONST_PBCFG"]
            if getattr(model, "is_postbuild_selectable", False)
            else []
        ),
        "# define RTE_APPL_DATA",
        "# define RTE_APPL_VAR",
        "# define RTE_APPL_CODE",
        "# define RTE_INSTANCECONSTP2CONST CONSTP2CONST",
        "# define RTE_VAR_NOINIT_NOCACHE",
        "# define RTE_VAR_ZERO_INIT_NOCACHE",
        "# define RTE_VAR_INIT_NOCACHE",
        "",
    ]
    seen_types: List[str] = []
    for swc in model.swc_components:
        if swc.swc_type_name not in seen_types:
            seen_types.append(swc.swc_type_name)
    for swc_name in sorted(seen_types):
        upper = _guard_ident(swc_name).upper()
        lines.extend([
            f"/* Memory classes for {swc_name} */",
            f"# define RTE_{upper}_APPL_VAR",
            f"# define RTE_{upper}_APPL_DATA",
            f"# define RTE_{upper}_APPL_CODE",
            f"# define RTE_{upper}_APPL_CONST",
            f"# define {swc_name}_CODE",
            f"# define {swc_name}_CONST",
            f"# define {swc_name}_VAR_NOINIT",
            f"# define {swc_name}_VAR_INIT",
            f"# define {swc_name}_VAR_ZERO_INIT",
            "",
        ])
    lines.extend(["#endif /* RTE_COMPILER_CFG_H */", ""])
    return "\n".join(lines)


def render_rte_hook_h(model: RteProjectModel) -> str:
    """Render ``Rte_Hook.h`` VFB tracing hook header."""
    _ = model
    lines = [
        "#ifndef RTE_HOOK_H",
        "# define RTE_HOOK_H",
        "",
        '# include "Os.h"',
        '# include "Rte_Type.h"',
        '# include "Rte_Cfg.h"',
        "",
        "# ifndef RTE_VFB_TRACE",
        "#  define RTE_VFB_TRACE (0)",
        "# endif",
        "",
        "#endif /* RTE_HOOK_H */",
        "",
    ]
    return "\n".join(lines)


def render_swc_memmap_h(swc: SwcComponentModel) -> str:
    """Render ``Components/<Swc>_MemMap.h`` forwarding SWC sections to ``MemMap.h``."""
    prefix = swc.swc_type_name
    app = (swc.os_application or "").strip()
    var_noinit = f"OS_START_SEC_{app}_VAR_NOINIT_UNSPECIFIED" if app else "START_SEC_VAR_NOINIT_UNSPECIFIED"
    var_noinit_stop = f"OS_STOP_SEC_{app}_VAR_NOINIT_UNSPECIFIED" if app else "STOP_SEC_VAR_NOINIT_UNSPECIFIED"
    var_init = f"OS_START_SEC_{app}_VAR_UNSPECIFIED" if app else "START_SEC_VAR_INIT_UNSPECIFIED"
    var_init_stop = f"OS_STOP_SEC_{app}_VAR_UNSPECIFIED" if app else "STOP_SEC_VAR_INIT_UNSPECIFIED"
    var_zero = f"OS_START_SEC_{app}_VAR_ZERO_INIT_UNSPECIFIED" if app else "START_SEC_VAR_ZERO_INIT_UNSPECIFIED"
    var_zero_stop = f"OS_STOP_SEC_{app}_VAR_ZERO_INIT_UNSPECIFIED" if app else "STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED"

    sections = [
        (f"{prefix}_START_SEC_CODE", "START_SEC_CODE"),
        (f"{prefix}_STOP_SEC_CODE", "STOP_SEC_CODE"),
        (f"{prefix}_START_SEC_CONST_UNSPECIFIED", "START_SEC_CONST_UNSPECIFIED"),
        (f"{prefix}_STOP_SEC_CONST_UNSPECIFIED", "STOP_SEC_CONST_UNSPECIFIED"),
        (f"{prefix}_START_SEC_VAR_NOINIT_UNSPECIFIED", var_noinit),
        (f"{prefix}_STOP_SEC_VAR_NOINIT_UNSPECIFIED", var_noinit_stop),
        (f"{prefix}_START_SEC_VAR_INIT_UNSPECIFIED", var_init),
        (f"{prefix}_STOP_SEC_VAR_INIT_UNSPECIFIED", var_init_stop),
        (f"{prefix}_START_SEC_VAR_ZERO_INIT_UNSPECIFIED", var_zero),
        (f"{prefix}_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED", var_zero_stop),
    ]
    lines: List[str] = [
        f"/* Memory Mapping header file for SW-C <{prefix}> */",
        "",
    ]
    for swc_macro, target_macro in sections:
        lines.extend([
            f"#ifdef {swc_macro}",
            f"# undef {swc_macro}",
            f"# define {target_macro}",
            '# include "MemMap.h"',
            "#endif",
            "",
        ])
    return "\n".join(lines)
