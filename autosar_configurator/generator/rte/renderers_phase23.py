"""Deterministic ANSI/C99 renderers for Phase 2 SWC headers and Phase 3 multi-core Rte.c."""

import re
from typing import Dict, List, Optional, Sequence, Set, Tuple

from .model import (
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


def _is_fn_backed_sr(ep: SwcDataEndpointModel) -> bool:
    if ep.is_queued and ep.binding_kind != "UNCONNECTED":
        return True
    if ep.binding_kind == "COM":
        return True
    if ep.binding_kind == "INTER_SWC" and ep.is_array and bool(ep.shared_var_name):
        return True
    if ep.binding_kind == "INTER_SWC" and ep.direction == "TX" and bool(getattr(ep, "trigger_targets", None)):
        return True
    return False


def _is_fn_backed_mode_switch(mp: SwcModePointModel) -> bool:
    return mp.kind == "SWITCH" and bool(getattr(mp, "trigger_targets", None))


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
    )


def render_rte_type_h_full(model: RteProjectModel) -> str:
    """Render full ``Rte_Type.h`` with topologically sorted AUTOSAR typedefs."""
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
        for sym, lit_val in entry.enum_literals:
            lines.append(f"# ifndef {sym}")
            lines.append(f"#  define {sym} ({lit_val}U)")
            lines.append("# endif")
        lines.append("")

    # Also emit any mode typedef helpers referenced by SWC ModeSwitch points
    seen_mg: Set[str] = set()
    for swc in model.swc_components:
        for mp in swc.mode_points:
            mg = mp.mode_group_name
            if not mg or mg in seen_mg:
                continue
            seen_mg.add(mg)
            guard = f"Rte_TypeDef_Rte_ModeType_{mg}"
            lines.append(f"# ifndef {guard}")
            lines.append(f"#  define {guard}")
            lines.append(f"typedef uint8 Rte_ModeType_{mg};")
            lines.append("# endif")
            for idx, mname in enumerate(mp.modes):
                macro = f"RTE_MODE_{mg}_{mname}"
                lines.append(f"# ifndef {macro}")
                lines.append(f"#  define {macro} ({idx}U)")
                lines.append("# endif")
            lines.append("")

    # Internal queue buffer types and externs for RTE_CORE sources
    queue_buffers = getattr(model, "queue_buffers", []) or []
    if queue_buffers:
        lines.extend([
            "# ifdef RTE_CORE",
            "/* Queued S/R ring-buffer definitions */",
        ])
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
    """Render ``Components/Rte_<SwcType>_Type.h`` with mode & enum constants."""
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
    for mp in swc.mode_points:
        mg = mp.mode_group_name
        for idx, mname in enumerate(mp.modes):
            macro = f"RTE_MODE_{mg}_{mname}"
            lines.append(f"# ifndef {macro}")
            lines.append(f"#  define {macro} ({idx}U)")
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


def render_swc_h(swc: SwcComponentModel, shared_buffers_for_swc: Optional[Sequence[SwcDataEndpointModel]] = None) -> str:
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

    # Shared inter-SWC variables visible when !RTE_CORE or RTE_CORE
    shared_vars: Dict[str, SwcDataEndpointModel] = {}
    for ep in list(swc.reads) + list(swc.writes) + list(shared_buffers_for_swc or []):
        if ep.binding_kind == "INTER_SWC" and ep.shared_var_name:
            shared_vars.setdefault(ep.shared_var_name, ep)

    if shared_vars:
        lines.extend([
            "# define RTE_START_SEC_VAR_INIT_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])
        for vname in sorted(shared_vars):
            ep = shared_vars[vname]
            lines.append(f"extern VAR({ep.c_type}, RTE_VAR_INIT) {vname};")
        lines.extend([
            "",
            "# define RTE_STOP_SEC_VAR_INIT_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])

    # Inter-Runnable Variable (IRV) extern declarations
    pims = getattr(swc, "pims", []) or []
    irvs = getattr(swc, "irvs", []) or []
    if irvs:
        lines.extend([
            "# define RTE_START_SEC_VAR_INIT_UNSPECIFIED",
            '# include "Rte_MemMap.h"',
            "",
        ])
        for irv in irvs:
            lines.append(f"extern VAR({irv.c_type}, RTE_VAR_INIT) {irv.var_name};")
        lines.extend([
            "",
            "# define RTE_STOP_SEC_VAR_INIT_UNSPECIFIED",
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

    # Init value macros (scalar types only; brace initializers are not valid macro expressions)
    lines.append("# ifndef RTE_CORE")
    for ep in list(swc.writes) + list(swc.reads):
        if not ep.is_array and not (ep.init_value or "").startswith("{"):
            lines.append(f"#  define Rte_InitValue_{ep.port_name}_{ep.data_element_name} ({ep.init_value})")
    lines.append("# endif")
    lines.append("")

    # Function prototypes for COM, queued, triggered/array INTER_SWC, composite IRV, mode-switch, and C/S endpoints
    fn_reads = [ep for ep in swc.reads if _is_fn_backed_sr(ep)]
    fn_writes = [ep for ep in swc.writes if _is_fn_backed_sr(ep)]
    fn_irvs = [irv for irv in irvs if irv.is_composite or irv.is_array]
    fn_modes = [mp for mp in swc.mode_points if _is_fn_backed_mode_switch(mp)]
    appl_data = f"RTE_{swc_upper}_APPL_DATA"
    if fn_reads or fn_writes or swc.calls or fn_irvs or fn_modes:
        lines.extend([
            "# define RTE_START_SEC_CODE",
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
            if ep.is_queued and ep.is_composite and not ep.is_array:
                lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}(P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data);")
            else:
                lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}({ep.c_type} data);")
        for call in swc.calls:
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
            full_fn = f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
            lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {full_fn}(Rte_ModeType_{mp.mode_group_name} nextMode);")
        lines.extend([
            "",
            "# define RTE_STOP_SEC_CODE",
            '# include "Rte_MemMap.h"',
            "",
        ])

    # Shorthand macros & inline shared/unconnected macros under !RTE_CORE
    lines.append("# ifndef RTE_CORE")
    nonqueued_reads = [ep for ep in swc.reads if not ep.is_queued]
    queued_reads = [ep for ep in swc.reads if ep.is_queued]
    nonqueued_writes = [ep for ep in swc.writes if not ep.is_queued]
    queued_writes = [ep for ep in swc.writes if ep.is_queued]

    lines.append("/* Rte_Read_<p>_<d> */")
    for ep in nonqueued_reads:
        short_m = f"Rte_Read_{ep.port_name}_{ep.data_element_name}"
        full_m = f"Rte_Read_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
        lines.append(f"#  define {short_m} {full_m}")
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
        if ep.binding_kind == "INTER_SWC" and ep.shared_var_name:
            if not ep.is_array and not _is_fn_backed_sr(ep):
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

    if swc.calls:
        lines.append("")
        lines.append("/* Rte_Call_<p>_<o> */")
        for call in swc.calls:
            short_m = f"Rte_Call_{call.port_name}_{call.operation_name}"
            full_m = f"Rte_Call_{swc.swc_type_name}_{call.port_name}_{call.operation_name}"
            lines.append(f"#  define {short_m} {full_m}")

    if swc.mode_points:
        lines.append("")
        lines.append("/* Rte_Mode / Rte_Switch */")
        for mp in swc.mode_points:
            init_m = f"RTE_MODE_{mp.mode_group_name}_{mp.initial_mode}" if mp.initial_mode else "0U"
            if mp.kind == "SWITCH":
                if _is_fn_backed_mode_switch(mp):
                    lines.append(
                        f"#  define Rte_Switch_{mp.port_name}_{mp.mode_group_name} "
                        f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
                    )
                else:
                    lines.append(f"#  define Rte_Switch_{mp.port_name}_{mp.mode_group_name}(mode) ((void)(mode), (Std_ReturnType)RTE_E_OK)")
            else:
                lines.append(f"#  define Rte_Mode_{mp.port_name}_{mp.mode_group_name}() ({init_m})")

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
    lines = [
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
            "",
        ])
    else:
        for call in task.calls:
            lines.append(f"  {call.symbol}();")
        lines.extend([
            "  (void)TerminateTask();",
            "}",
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
        '#include "Rte.h"',
        '#include "Rte_Main.h"',
        '#include "Rte_Cfg.h"',
        '#include "Rte_Cbk.h"',
        '#include "Rte_Type.h"',
        '#include "Os.h"',
    ])
    for bsw in model.bsw_modules:
        lines.append(f'#include "SchM_{bsw.api_name}.h"')

    seen_swc_hdrs: Set[str] = set()
    for swc in model.swc_components:
        if swc.swc_type_name not in seen_swc_hdrs:
            seen_swc_hdrs.add(swc.swc_type_name)
            lines.append(f'#include "Components/Rte_{swc.swc_type_name}.h"')
    lines.append("")

    # Lifecycle state flags
    lines.extend([
        "#define RTE_STATE_UNINIT      (0U)",
        "#define RTE_STATE_SCHM_START  (1U)",
        "#define RTE_STATE_SCHM_INIT   (2U)",
        "#define RTE_STATE_INIT        (3U)",
        "",
        "VAR(uint8, RTE_VAR_INIT) Rte_StartTiming_InitState = RTE_STATE_UNINIT;",
    ])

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

    for cid in core_ids:
        lines.append(f"VAR(uint8, RTE_VAR_INIT) Rte_InitState_Core{cid} = RTE_STATE_UNINIT;")
    lines.append("")

    # SchM_Start / SchM_Init / SchM_StartTiming / SchM_StartTimingCoreX / Rte_Start / Rte_Stop / SchM_Deinit
    def _emit_core_guard(cid: int, body_lines: List[str]) -> None:
        if len(core_ids) > 1:
            lines.append(f"  if (id == (uint32){cid}U)")
            lines.append("  {")
            lines.extend([f"  {b}" for b in body_lines])
            lines.append("  }")
        else:
            lines.extend(body_lines)

    lines.extend(["FUNC(void, RTE_CODE) SchM_Start(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        _emit_core_guard(cid, [f"  Rte_InitState_Core{cid} = RTE_STATE_SCHM_START;"])
    lines.extend(["}", ""])

    lines.extend(["FUNC(void, RTE_CODE) SchM_Init(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        _emit_core_guard(cid, [f"  Rte_InitState_Core{cid} = RTE_STATE_SCHM_INIT;"])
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
                    off_ticks = _alarm_offset_ticks(a.offset_ms)
                    lines.append(
                        f"  (void)SetRelAlarm({a.alarm_name}, (TickType){off_ticks}U, (TickType){max(1, int(round(a.period_ms)))}U);"
                    )
                elif a.schedule_table_name and a.schedule_table_name not in schtbls:
                    schtbls.add(a.schedule_table_name)
                    off_ticks = _alarm_offset_ticks(a.offset_ms)
                    lines.append(f"  (void)StartScheduleTableRel({a.schedule_table_name}, (TickType){off_ticks}U);")
            lines.extend(["}", ""])

        lines.extend(["FUNC(void, RTE_CODE) SchM_StartTiming(void)", "{", "  uint32 id = (uint32)GetCoreID();"])
        for cid, suffix in core_entries:
            lines.extend([
                f"  if (id == (uint32){cid}U)",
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
                off_ticks = _alarm_offset_ticks(a.offset_ms)
                lines.append(
                    f"  (void)SetRelAlarm({a.alarm_name}, (TickType){off_ticks}U, (TickType){max(1, int(round(a.period_ms)))}U);"
                )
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
        for a in model.os_activations:
            if a.core_id == cid and not a.is_bsw and a.alarm_name and a.alarm_name not in started_alarms:
                started_alarms.add(a.alarm_name)
                off_ticks = _alarm_offset_ticks(a.offset_ms)
                body.append(
                    f"  (void)SetRelAlarm({a.alarm_name}, (TickType){off_ticks}U, (TickType){max(1, int(round(a.period_ms)))}U);"
                )
        if cid == 0:
            body.append("  Rte_StartTiming_InitState = RTE_STATE_INIT;")
        body.append(f"  Rte_InitState_Core{cid} = RTE_STATE_INIT;")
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
        for a in model.os_activations:
            if a.core_id == cid and not a.is_bsw and a.alarm_name and a.alarm_name not in canceled_alarms:
                canceled_alarms.add(a.alarm_name)
                body.append(f"  (void)CancelAlarm({a.alarm_name});")
        body.append(f"  Rte_InitState_Core{cid} = RTE_STATE_SCHM_INIT;")
        _emit_core_guard(cid, body)
    lines.extend(["  return RTE_E_OK;", "}", ""])

    # SchM_Deinit
    lines.extend(["FUNC(void, RTE_CODE) SchM_Deinit(void)", "{"])
    if len(core_ids) > 1:
        lines.append("  uint32 id = (uint32)GetCoreID();")
    for cid in core_ids:
        _emit_core_guard(cid, [f"  Rte_InitState_Core{cid} = RTE_STATE_UNINIT;"])
    lines.extend(["}", ""])

    # Rte_InitMemory & Rte_InitMemory_<OsApplication>
    if not model.meta.disable_rte_init_memory:
        first_app_for_type: Dict[str, str] = {}
        for swc in model.swc_components:
            first_app_for_type.setdefault(swc.swc_type_name, swc.os_application)
        for app_name in model.os_applications:
            lines.extend([f"FUNC(void, RTE_CODE) Rte_InitMemory_{app_name}(void)", "{"])
            for buf in model.shared_buffers:
                if buf.owner_os_application != app_name:
                    continue
                is_comp = buf.is_composite or ("[" in buf.c_type) or (buf.init_value or "").startswith("{")
                if not is_comp:
                    lines.append(f"  {buf.var_name} = {buf.init_value};")
            for qb in getattr(model, "queue_buffers", []) or []:
                if qb.owner_os_application != app_name:
                    continue
                lines.extend([
                    f"  {qb.var_name}.head = 0U;",
                    f"  {qb.var_name}.tail = 0U;",
                    f"  {qb.var_name}.count = 0U;",
                    f"  {qb.var_name}.overflow = FALSE;",
                ])
            seen_irv_init: Set[str] = set()
            for swc in model.swc_components:
                if first_app_for_type.get(swc.swc_type_name) != app_name:
                    continue
                for irv in getattr(swc, "irvs", []) or []:
                    if irv.var_name in seen_irv_init:
                        continue
                    seen_irv_init.add(irv.var_name)
                    if not irv.is_composite and not irv.is_array and not (irv.init_value or "").startswith("{"):
                        lines.append(f"  {irv.var_name} = {irv.init_value};")
            lines.extend(["}", ""])
        lines.extend(["FUNC(void, RTE_CODE) Rte_InitMemory(void)", "{"])
        for app_name in model.os_applications:
            lines.append(f"  Rte_InitMemory_{app_name}();")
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

    for bsw in model.bsw_modules:
        lines.append(f'#include "SchM_{bsw.api_name}.h"')

    seen_swc_types: Set[str] = set()
    for swc in model.swc_components:
        if swc.swc_type_name not in seen_swc_types:
            seen_swc_types.add(swc.swc_type_name)
            lines.append(f'#include "Components/Rte_{swc.swc_type_name}.h"')
    lines.append("")

    # Shared buffer definitions owned by this OsApplication
    if app_bufs:
        lines.extend([
            "#define RTE_START_SEC_VAR_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for buf in app_bufs:
            init_expr = "{0}" if (buf.is_composite or "[" in buf.c_type) else buf.init_value
            lines.append(f"VAR({buf.c_type}, RTE_VAR_INIT) {buf.var_name} = {init_expr};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_VAR_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])

    # IRV variable definitions owned by this OsApplication
    if owned_irvs:
        lines.extend([
            "#define RTE_START_SEC_VAR_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for irv in owned_irvs:
            init_expr = "{0}" if (irv.is_composite or irv.is_array or "[" in irv.c_type) else irv.init_value
            lines.append(f"VAR({irv.c_type}, RTE_VAR_INIT) {irv.var_name} = {init_expr};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_VAR_INIT_UNSPECIFIED",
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
        lines.extend([
            "#define RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED",
            '#include "Rte_MemMap.h"',
            "",
        ])
        for qb in app_queues:
            lines.append(f"VAR({qb.type_name}, RTE_VAR_ZERO_INIT) {qb.var_name};")
        lines.extend([
            "",
            "#define RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED",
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

    # Deduplicate function definitions by C symbol (in case multiple instances share SwcType)
    emitted_fns: Set[str] = set()
    for swc in app_swcs:
        swc_upper = _guard_ident(swc.swc_type_name)
        appl_var = f"RTE_{swc_upper}_APPL_VAR"
        appl_data = f"RTE_{swc_upper}_APPL_DATA"

        for ep in swc.writes:
            if not _is_fn_backed_sr(ep):
                continue
            prefix = "Rte_Send" if ep.is_queued else "Rte_Write"
            fname = f"{prefix}_{swc.swc_type_name}_{ep.port_name}_{ep.data_element_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            if ep.binding_kind == "COM":
                if ep.is_array or (ep.is_queued and ep.is_composite):
                    arg_ref = "(const void *)(data)"
                else:
                    arg_ref = "(const void *)(&data)"
                param_decl = (
                    f"P2CONST({ep.c_type}, AUTOMATIC, {appl_data}) data"
                    if (ep.is_queued and ep.is_composite and not ep.is_array)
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
                    "  uint32 idx;",
                    "  P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) src = (P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA))(data);",
                    f"  P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT) dst = (P2VAR(uint8, AUTOMATIC, RTE_VAR_INIT))({ep.shared_var_name});",
                    f"  for (idx = 0U; idx < (uint32)sizeof({ep.shared_var_name}); idx++)",
                    "  {",
                    "    dst[idx] = src[idx];",
                    "  }",
                    *_emit_trigger_lines(ep.trigger_targets),
                    "  return RTE_E_OK;",
                    "}",
                    "",
                ])
            else:
                lines.extend([
                    f"FUNC(Std_ReturnType, RTE_CODE) {fname}({ep.c_type} data)",
                    "{",
                    f"  {ep.shared_var_name} = data;",
                    *_emit_trigger_lines(ep.trigger_targets),
                    "  return RTE_E_OK;",
                    "}",
                    "",
                ])

        for ep in swc.reads:
            if not _is_fn_backed_sr(ep):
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
            if not _is_fn_backed_mode_switch(mp):
                continue
            fname = f"Rte_Switch_{swc.swc_type_name}_{mp.port_name}_{mp.mode_group_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            lines.extend([
                f"FUNC(Std_ReturnType, RTE_CODE) {fname}(Rte_ModeType_{mp.mode_group_name} nextMode)",
                "{",
                "  (void)nextMode;",
                *_emit_trigger_lines(mp.trigger_targets),
                "  return RTE_E_OK;",
                "}",
                "",
            ])

        for call in swc.calls:
            fname = f"Rte_Call_{swc.swc_type_name}_{call.port_name}_{call.operation_name}"
            if fname in emitted_fns:
                continue
            emitted_fns.add(fname)
            params_s = _cs_param_list_str(call, appl_var)
            lines.append(f"FUNC(Std_ReturnType, RTE_CODE) {fname}({params_s})")
            lines.append("{")
            if call.connected and call.server_symbol:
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
