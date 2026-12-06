"""Deterministic ANSI/C99 renderers for Phase 2 SWC headers and Phase 3 multi-core Rte.c."""

import re
from typing import Dict, List, Optional, Sequence, Set, Tuple

from .model import (
    CounterTickMacroModel,
    OsTaskScheduleModel,
    RteProjectModel,
    RteTypeDefEntry,
    SwcClientCallModel,
    SwcComponentModel,
    SwcDataEndpointModel,
    SwcIrvModel,
    SwcModePointModel,
    SwcPimModel,
)
from .renderers import _exclusive_area_expr, _header_banner


def _guard_ident(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", (name or "").upper())
    return cleaned or "UNNAMED"


def _core_id_from_suffix(suffix: str, fallback: int) -> int:
    match = re.search(r"(\d+)$", suffix or "")
    return int(match.group(1)) if match else fallback


def _alarm_offset_ticks(offset_ms: float) -> int:
    # AUTOSAR OS SetRelAlarm requires increment > 0 ticks.
    if offset_ms and offset_ms > 0:
        return max(1, int(round(offset_ms)))
    return 1


def _is_fn_backed_sr(ep: SwcDataEndpointModel, swc: Optional[SwcComponentModel] = None) -> bool:
    if not getattr(ep, "is_accessed", True):
        return False
    if ep.binding_kind == "IOC" or bool(getattr(ep, "ioc_targets", None)):
        return True
    if ep.is_queued and ep.binding_kind != "UNCONNECTED":
        return True
    if ep.binding_kind == "COM":
        return True
    if ep.binding_kind == "INTER_SWC" and bool(ep.shared_var_name) and (
        ep.is_array or ep.is_composite or (ep.direction == "TX" and bool(getattr(ep, "trigger_targets", None)))
    ):
        return True
    if swc is not None and swc.is_service and ep.direction == "RX" and ep.binding_kind == "UNCONNECTED":
        return True
    return False


def _is_fn_backed_mode_point(mp: SwcModePointModel) -> bool:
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
    mc = _mode_c_type(mp)
    if mc and not mc.startswith("Rte_ModeType_"):
        return f"RTE_MODE_{mc}_{mp.initial_mode}"
    decl = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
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
    seen_modes = {}
    seen_runs = {}
    seen_eas = {}
    seen_pims: Dict[str, SwcPimModel] = {}
    seen_irvs: Dict[str, SwcIrvModel] = {}
    merged_lits: List[Tuple[str, int]] = []
    seen_lit_syms: Set[str] = set()
    merged_extra_mgs: Dict[str, SwcModePointModel] = {}
    for inst in instances:
        for r in inst.reads:
            seen_reads.setdefault((r.port_name, r.data_element_name), r)
        for w in inst.writes:
            seen_writes.setdefault((w.port_name, w.data_element_name), w)
        for c in inst.calls:
            seen_calls.setdefault((c.port_name, c.operation_name), c)
        for m in inst.mode_points:
            seen_modes.setdefault(m.port_name, m)
        for rn in inst.runnables:
            seen_runs.setdefault(rn.entry_name, rn)
        for ea in inst.exclusive_areas:
            seen_eas.setdefault(ea.short_name, ea)
        for pm in getattr(inst, "pims", []) or []:
            seen_pims.setdefault(pm.short_name, pm)
        for irv in getattr(inst, "irvs", []) or []:
            seen_irvs.setdefault(irv.short_name, irv)
        for sym, val in getattr(inst, "compu_literals", []) or []:
            if sym not in seen_lit_syms:
                seen_lit_syms.add(sym)
                merged_lits.append((sym, val))
        for emg in getattr(inst, "extra_mode_type_groups", []) or []:
            merged_extra_mgs.setdefault(emg.mode_decl_group_name or emg.mode_group_name, emg)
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
        generate_memmap_file=any(getattr(inst, "generate_memmap_file", True) for inst in instances),
        implementation_ref=first.implementation_ref,
        calibration_support_enabled=any(getattr(inst, "calibration_support_enabled", False) for inst in instances),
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
        for mp in swc.mode_points:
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

    compu_lits = list(getattr(swc, "compu_literals", []) or [])
    if compu_lits:
        lines.append("# ifndef RTE_CORE")
        for sym, lit_val in compu_lits:
            lines.append(f"#  ifndef {sym}")
            lines.append(f"#   define {sym} ({lit_val}U)")
            lines.append("#  endif")
        lines.extend(["# endif /* RTE_CORE */", ""])

    seen_decl_groups: Set[str] = set()
    for mp in list(swc.mode_points) + list(getattr(swc, "extra_mode_type_groups", []) or []):
        decl_mg = getattr(mp, "mode_decl_group_name", "") or mp.mode_group_name
        if not decl_mg or decl_mg in seen_decl_groups:
            continue
        seen_decl_groups.add(decl_mg)
        mc = _mode_c_type(mp)
        base_t = mc if (mc and not mc.startswith("Rte_ModeType_")) else "uint8"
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
            if mc and not mc.startswith("Rte_ModeType_"):
                lines.append(f"# define RTE_MODE_{mc}_{mname} ({mval}U)")
            lines.append(f"# ifndef RTE_MODE_{decl_mg}_{mname}")
            lines.append(f"#  define RTE_MODE_{decl_mg}_{mname} ({mval}U)")
            lines.append("# endif")
        trans_val = (
            mp.on_transition_value
            if getattr(mp, "on_transition_value", None) is not None
            else len(mvals)
        )
        if mc and not mc.startswith("Rte_ModeType_"):
            lines.append(f"# define RTE_TRANSITION_{mc} ({trans_val}U)")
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
    code_sec = f"{swc.swc_type_name}_START_SEC_CODE"
    stop_sec = f"{swc.swc_type_name}_STOP_SEC_CODE"
    memmap_hdr = swc.memmap_header or f"{swc.swc_type_name}_MemMap.h"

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
    pims = getattr(swc, "pims", []) or []
    irvs = getattr(swc, "irvs", []) or []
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

    # Function prototypes for COM, queued, triggered/composite INTER_SWC, composite IRV, mode, and connected C/S
    fn_reads = [ep for ep in acc_reads if _is_fn_backed_sr(ep, swc)]
    fn_writes = [ep for ep in acc_writes if _is_fn_backed_sr(ep, swc)]
    connected_calls = [c for c in swc.calls if c.connected]
    unconnected_calls = [c for c in swc.calls if not c.connected]
    fn_irvs = [irv for irv in irvs if irv.is_composite or irv.is_array]
    fn_modes = [mp for mp in swc.mode_points if _is_fn_backed_mode_point(mp)]
    appl_data = f"RTE_{swc_upper}_APPL_DATA"
    if fn_reads or fn_writes or connected_calls or fn_irvs or fn_modes:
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

    lines.extend([
        "# ifdef __cplusplus",
        "} /* extern \"C\" */",
        "# endif",
        "",
        f"#endif /* {guard} */",
        "",
    ])
    return "\n".join(lines)


def _render_task_function(task: OsTaskScheduleModel) -> List[str]:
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
                    f"      {call.symbol}();",
                    "    }",
                ])
            else:
                lines.append(f"    {call.symbol}();")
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
                lines.append(f"  {call.symbol}();")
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
                lines.append(f"{indent}{call.symbol}();")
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


def render_rte_c(model: RteProjectModel) -> str:
    """Render Phase 3 ``Rte.c`` containing lifecycle APIs and core startup logic."""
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
    lines.extend([
        '#include "Rte.h"',
        '#include "Rte_Main.h"',
        '#include "Rte_Cfg.h"',
        '#include "Rte_Cbk.h"',
        '#include "Rte_Type.h"',
    ])
    if getattr(model, "ioc_channels", None):
        lines.append('#include "Ioc.h"')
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

    # Helper mode index lookup functions for active mode machines
    mode_index_fns: Dict[str, List[Tuple[str, int]]] = {}
    for swc in model.swc_components:
        for mp in swc.mode_points:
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

    # Rte_Start
    lines.extend(["FUNC(Std_ReturnType, RTE_CODE) Rte_Start(void)", "{"])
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
            for app_name in _apps_for_core(model, cid):
                body.append(f"  Rte_InitMemory_{app_name}();")
            _emit_core_guard(cid, body)
        lines.extend(["}", ""])

    # COM Rx Indication Callbacks for mapped DATA-RECEIVED-EVENTs
    for cbk in getattr(model, "com_rx_callbacks", []) or []:
        lines.extend([
            f"FUNC(void, RTE_CODE) Rte_COMCbk_{cbk.signal_name}(void)",
            "{",
        ])
        for tgt in cbk.targets:
            if tgt.os_event:
                lines.append(f"  (void)SetEvent({tgt.task_name}, {tgt.os_event});")
            else:
                lines.append(f"  (void)ActivateTask({tgt.task_name});")
        lines.extend(["}", ""])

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


def render_rte_osapp_c(model: RteProjectModel, os_app: str) -> str:
    """Render ``Rte_<OsApplication>.c`` containing SWC API implementations and OS TASK bodies."""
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
    for swc in model.swc_components:
        first_app_for_type.setdefault(swc.swc_type_name, swc.os_application)
    owned_pims: List[SwcPimModel] = []
    seen_pim_vars: Set[str] = set()
    owned_irvs: List[SwcIrvModel] = []
    seen_irv_vars: Set[str] = set()
    for swc in app_swcs:
        if first_app_for_type.get(swc.swc_type_name) != os_app:
            continue
        for pm in getattr(swc, "pims", []) or []:
            if pm.var_name not in seen_pim_vars:
                seen_pim_vars.add(pm.var_name)
                owned_pims.append(pm)
        for irv in getattr(swc, "irvs", []) or []:
            if irv.var_name not in seen_irv_vars:
                seen_irv_vars.add(irv.var_name)
                owned_irvs.append(irv)

    uses_com = any(
        ep.binding_kind == "COM"
        for swc in app_swcs
        for ep in (list(swc.reads) + list(swc.writes))
    )
    if uses_com and model.has_com:
        lines.append('#include "Com.h"')

    app_ioc_channels = getattr(model, "ioc_channels", []) or []
    uses_ioc = any(
        ep.binding_kind == "IOC" or bool(getattr(ep, "ioc_targets", None))
        for swc in app_swcs
        for ep in (list(swc.reads) + list(swc.writes))
    ) or any(ch.is_queued and ch.receiver_os_app == os_app for ch in app_ioc_channels)
    if uses_ioc:
        lines.append('#include "Ioc.h"')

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
        for mp in swc.mode_points:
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
    owned_mode_machines: List[SwcModePointModel] = []
    seen_mm_vars: Set[str] = set()
    for swc in app_swcs:
        if first_app_for_type.get(swc.swc_type_name) != os_app:
            continue
        for mp in swc.mode_points:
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
                    f"    if ({ret_var} == RTE_E_OK)",
                    "    {",
                    f"      {ret_var} = mapped_ret;",
                    "    }",
                    "  }",
                ])
        return out

    # Deduplicate function definitions by C symbol (in case multiple instances share SwcType)
    emitted_fns: Set[str] = set()
    for swc in app_swcs:
        swc_upper = _guard_ident(swc.swc_type_name)
        appl_var = f"RTE_{swc_upper}_APPL_VAR"
        appl_data = f"RTE_{swc_upper}_APPL_DATA"

        for ep in swc.writes:
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Send" if ep.is_queued else "Rte_Write"
            fname = f"{prefix}_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            ep_ioc_targets = list(getattr(ep, "ioc_targets", []) or [])
            if not ep_ioc_targets and ep.binding_kind == "IOC" and getattr(ep, "ioc_channel_name", ""):
                ep_ioc_targets = [(ep.ioc_channel_name, getattr(ep, "ioc_sender_id", None))]

            if ep.binding_kind == "COM":
                if ep.is_array or (ep.is_composite):
                    arg_ref = "(const void *)(data)"
                else:
                    arg_ref = "(const void *)(&data)"
                param_decl = (
                    f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                    if (ep.is_composite and not ep.is_array)
                    else f"{ep.c_type} data"
                )
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({param_decl})",
                    "{",
                    f"  Std_ReturnType ret = Com_SendSignal({ep.com_signal_macro}, {arg_ref});",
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
                if ep.trigger_targets:
                    lines.extend([
                        "  if (ret == RTE_E_OK)",
                        "  {",
                        *_emit_trigger_lines(ep.trigger_targets, indent="    "),
                        "  }",
                    ])
                lines.extend(["  return ret;", "}", ""])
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
                if ep.trigger_targets:
                    lines.extend([
                        "  if (ret == RTE_E_OK)",
                        "  {",
                        *_emit_trigger_lines(ep.trigger_targets, indent="    "),
                        "  }",
                    ])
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
                if ep.trigger_targets:
                    if ep_ioc_targets:
                        lines.extend([
                            "  if (ret == RTE_E_OK)",
                            "  {",
                            *_emit_trigger_lines(ep.trigger_targets, indent="    "),
                            "  }",
                        ])
                    else:
                        lines.extend(_emit_trigger_lines(ep.trigger_targets))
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
                if ep.trigger_targets:
                    if ep_ioc_targets:
                        lines.extend([
                            "  if (ret == RTE_E_OK)",
                            "  {",
                            *_emit_trigger_lines(ep.trigger_targets, indent="    "),
                            "  }",
                        ])
                    else:
                        lines.extend(_emit_trigger_lines(ep.trigger_targets))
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
                if ep.trigger_targets:
                    if ep_ioc_targets:
                        lines.extend([
                            "  if (ret == RTE_E_OK)",
                            "  {",
                            *_emit_trigger_lines(ep.trigger_targets, indent="    "),
                            "  }",
                        ])
                    else:
                        lines.extend(_emit_trigger_lines(ep.trigger_targets))
                lines.extend(["  return ret;", "}", ""])

        for ep in swc.reads:
            if not _is_fn_backed_sr(ep, swc):
                continue
            prefix = "Rte_Receive" if ep.is_queued else "Rte_Read"
            fname = f"{prefix}_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            if ep.binding_kind == "COM":
                if ep.is_array:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                        "{",
                        f"  return Com_ReceiveSignal({ep.com_signal_macro}, (void *)(data));",
                        "}",
                        "",
                    ])
                elif ep.is_composite:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                        "{",
                        f"  return Com_ReceiveSignal({ep.com_signal_macro}, (void *)(data));",
                        "}",
                        "",
                    ])
                else:
                    lines.extend([
                        f"FUNC(Std_ReturnType, RTE_CODE) {fname}(P2VAR({ep.c_type}, AUTOMATIC, {appl_var}) data)",
                        "{",
                        f"  {ep.c_type} local_val = {ep.init_value};",
                        f"  Std_ReturnType ret = Com_ReceiveSignal({ep.com_signal_macro}, (void *)(&local_val));",
                        "  *(data) = local_val;",
                        "  return ret;",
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
            elif ep.binding_kind == "UNCONNECTED":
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
            else:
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

        for irv in getattr(swc, "irvs", []) or []:
            if not (irv.is_composite or irv.is_array):
                continue
            for r_name in irv.reader_runnables:
                fname = f"Rte_IrvRead_{swc.swc_type_name}_{r_name}_{irv.short_name}"
                if fname in emitted_fns:
                    continue
                emitted_fns.add(fname)
                if irv.is_array:
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}({irv.c_type} data)",
                        "{",
                        "  uint32 idx;",
                        f"  P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT) src = (P2CONST(uint8, AUTOMATIC, RTE_VAR_INIT))({irv.var_name});",
                        "  P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA) dst = (P2VAR(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                        "  SuspendAllInterrupts();",
                        f"  for (idx = 0U; idx < (uint32)sizeof({irv.var_name}); idx++)",
                        "  {",
                        "    dst[idx] = src[idx];",
                        "  }",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])
                else:
                    lines.extend([
                        f"FUNC({irv.c_type}, RTE_CODE) {fname}(void)",
                        "{",
                        f"  {irv.c_type} local_val;",
                        "  SuspendAllInterrupts();",
                        f"  local_val = {irv.var_name};",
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
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}({irv.c_type} data)",
                        "{",
                        "  uint32 idx;",
                        "  P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                        f"  P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT) dst = (P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT))({irv.var_name});",
                        "  SuspendAllInterrupts();",
                        f"  for (idx = 0U; idx < (uint32)sizeof({irv.var_name}); idx++)",
                        "  {",
                        "    dst[idx] = src[idx];",
                        "  }",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])
                else:
                    lines.extend([
                        f"FUNC(void, RTE_CODE) {fname}(P2CONST({irv.c_type}, AUTOMATIC, {appl_data}) data)",
                        "{",
                        "  SuspendAllInterrupts();",
                        f"  {irv.var_name} = *(data);",
                        "  ResumeAllInterrupts();",
                        "}",
                        "",
                    ])

        for mp in swc.mode_points:
            if not _is_fn_backed_mode_point(mp):
                continue
            mc = _mode_c_type(mp)
            if mp.kind == "SWITCH":
                fname = f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                if fname in emitted_fns:
                    continue
                emitted_fns.add(fname)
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
                fname = f"Rte_Mode_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                if fname in emitted_fns:
                    continue
                emitted_fns.add(fname)
                lines.extend([
                    f"FUNC({mc}, RTE_CODE) {fname}(void)",
                    "{",
                    f"  {mc} curMode;",
                    f"  curMode = {mp.state_var_name};",
                    "  return curMode;",
                    "}",
                    "",
                ])

        for call in swc.calls:
            if not call.connected:
                continue
            fname = f"Rte_Call_{swc.swc_type_name}_{call.port_name}_{call.operation_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            params_s = _cs_param_list_str(call, appl_var)
            lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {fname}({params_s})")
            lines.append("{")
            if call.server_symbol:
                call_args = list(call.port_defined_args) + [a.name for a in call.arguments]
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

    lines.extend([
        f"#define {e_app_code}",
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
