"""Generate, <USERBLOCK>-safely sync, and drift-check ``EcuM_Callout_Stubs.c`` from ECUC."""
from __future__ import annotations

import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from ..core import project_paths
from .userblock_merge import parse_userblocks as _parse_userblocks

ECUM_CALLOUT_LIST_MAP: Tuple[Tuple[str, str], ...] = (
    ("EcuMDriverInitListZero", "EcuM_AL_DriverInitZero"),
    ("EcuMDriverInitListOne", "EcuM_AL_DriverInitOne"),
    ("EcuMDriverInitListTwo", "EcuM_AL_DriverInitTwo"),
    ("EcuMDriverInitListThree", "EcuM_AL_DriverInitThree"),
    ("EcuMDriverRestartList", "EcuM_AL_DriverRestartList"),
)

_OPTIONAL_EMPTY_CALLOUTS = frozenset({"EcuM_AL_DriverInitTwo", "EcuM_AL_DriverInitThree"})
_ALWAYS_INCLUDED_HEADERS = frozenset({"ecum.h", "ecum_privatecfg.h"})

_C_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.DOTALL)
_INCLUDE_RE = re.compile(r'^\s*#\s*include\s*"([^"]+)"', re.MULTILINE)
_CORE_GUARD_RE = re.compile(
    r"^\s*if\s*\(\s*GetCoreID\s*\(\s*\)\s*==\s*ECUM_CORE_ID_BSW\s*\)\s*\{(.*)\}\s*$",
    re.DOTALL,
)


@dataclass(frozen=True)
class EcuMCalloutSyncResult:
    """Result of syncing ``EcuM_Callout_Stubs.c`` with ECUC configuration."""

    path: Path
    written: bool
    unchanged: bool
    backup: Optional[Path]
    preserved_userblocks: Tuple[str, ...]
    init_counts: Dict[str, int]


@dataclass(frozen=True)
class EcuMCalloutDriftReport:
    """Comparison of an existing ``EcuM_Callout_Stubs.c`` against current ECUC config."""

    path: Optional[Path]
    exists: bool
    in_sync: bool
    missing_headers: Tuple[str, ...] = ()
    function_diffs: Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...]]] = None  # type: ignore[assignment]
    error: str = ""

    def __post_init__(self) -> None:
        if self.function_diffs is None:
            object.__setattr__(self, "function_diffs", {})


def _ar_leaf(ref: Optional[str]) -> str:
    return ref.rsplit("/", 1)[-1] if ref else ""


def _iter_containers_by_def(root: Any, def_leaf: str) -> Iterable[Any]:
    stack = list(reversed(getattr(root, "containers", None) or ()))
    while stack:
        c = stack.pop()
        if _ar_leaf(getattr(c, "definition_ref", None)) == def_leaf or getattr(c, "short_name", None) == def_leaf:
            yield c
        subs = getattr(c, "sub_containers", None) or ()
        for sub in reversed(subs):
            stack.append(sub)


def _first_container_by_def(root: Any, def_leaf: str) -> Optional[Any]:
    return next(iter(_iter_containers_by_def(root, def_leaf)), None)


def _param_raw(cont: Any, name: str) -> Any:
    pv = (getattr(cont, "parameter_values", None) or {}).get(name)
    if pv is None:
        return None
    return getattr(pv, "value", pv)


def _param_str(cont: Any, name: str, default: str = "") -> str:
    val = _param_raw(cont, name)
    if val is None:
        return default
    return str(val).strip()


def _param_bool(cont: Any, name: str) -> Optional[bool]:
    val = _param_raw(cont, name)
    if val is None:
        return None
    if isinstance(val, bool):
        return val
    low = str(val).strip().lower()
    if low in ("true", "1"):
        return True
    if low in ("false", "0"):
        return False
    return None


def _module_cfg(project: Any, name: str) -> Optional[Any]:
    mgr = (getattr(project, "module_managers", None) or {}).get(name)
    return getattr(mgr, "configuration", None)


def _resolve_init_config_ptrs(project: Any) -> Dict[str, str]:
    """Read ``InitFunction/ConfigPtrName`` from ``EcuC`` (with ``vSet`` fallback)."""
    ptrs: Dict[str, str] = {}
    ecuc_cfg = _module_cfg(project, "EcuC")
    if ecuc_cfg is not None:
        for c in _iter_containers_by_def(ecuc_cfg, "InitFunction"):
            name = str(getattr(c, "short_name", "") or "").strip()
            if not name:
                continue
            ptr = _param_str(c, "ConfigPtrName", "")
            if ptr:
                ptrs[name] = ptr

    vset_cfg = _module_cfg(project, "vSet")
    if vset_cfg is not None:
        for c in _iter_containers_by_def(vset_cfg, "vSetInitFunction"):
            name = str(getattr(c, "short_name", "") or "").strip()
            if not name or name in ptrs:
                continue
            ptr = _param_str(c, "vSetConfigPtrName", "")
            if not ptr:
                for sub in getattr(c, "sub_containers", None) or ():
                    ptr = _param_str(sub, "vSetConfigPtrName", "")
                    if ptr:
                        break
            if ptr:
                ptrs[name] = ptr
    return ptrs


def _format_init_item_statements(
    module_id: str,
    service_name: str,
    additional_code: str,
    config_ptrs: Dict[str, str],
) -> List[str]:
    stmts: List[str] = []
    mod_clean = module_id.strip()
    svc_clean = service_name.strip()
    code_clean = additional_code.strip()

    if svc_clean and mod_clean.lower() != "code":
        if "(" in svc_clean:
            call = svc_clean if svc_clean.endswith(";") else f"{svc_clean};"
        else:
            ptr = config_ptrs.get(svc_clean, "")
            call = f"{svc_clean}( {ptr} );" if ptr else f"{svc_clean}();"
        stmts.append(call)

    if code_clean:
        for line in code_clean.splitlines():
            stripped = line.strip()
            if stripped:
                stmts.append(stripped)
    return stmts


def _use_bsw_core_guard(project: Any, ecum_cfg: Any) -> bool:
    gen_c = _first_container_by_def(ecum_cfg, "EcuMGeneral")
    if gen_c is not None:
        explicit = _param_bool(gen_c, "EcuMSlaveCoreHandling")
        if explicit is not None:
            return explicit
    os_cfg = _module_cfg(project, "Os")
    if os_cfg is not None:
        cores = list(_iter_containers_by_def(os_cfg, "OsCore"))
        if len(cores) > 1:
            return True
    return False


def _collect_ecum_callout_model(
    project: Any,
) -> Tuple[Dict[str, List[str]], List[str], List[Tuple[str, str]], bool]:
    """Return ``(fn_to_stmts, include_headers, wakeup_sources, use_core_guard)``."""
    ecum_cfg = _module_cfg(project, "EcuM")
    if ecum_cfg is None:
        raise ValueError("EcuM 模块尚未加载，无法生成或检查 EcuM_Callout_Stubs.c")

    config_ptrs = _resolve_init_config_ptrs(project)
    use_guard = _use_bsw_core_guard(project, ecum_cfg)

    fn_to_stmts: Dict[str, List[str]] = {}
    headers: List[str] = []
    seen_headers = set(_ALWAYS_INCLUDED_HEADERS)

    for list_name, fn_name in ECUM_CALLOUT_LIST_MAP:
        list_c = _first_container_by_def(ecum_cfg, list_name)
        stmts: List[str] = []
        if list_c is not None:
            for item in getattr(list_c, "sub_containers", None) or ():
                if _ar_leaf(getattr(item, "definition_ref", None)) != "EcuMDriverInitItem":
                    continue
                mod_id = _param_str(item, "EcuMModuleID", "")
                svc_name = _param_str(item, "EcuMModuleService", "")
                add_code = _param_str(item, "EcuMAdditionalInitCode", "")
                hdr = _param_str(item, "EcuMModuleHeader", "")
                if hdr and hdr.lower() not in seen_headers:
                    seen_headers.add(hdr.lower())
                    headers.append(hdr)
                stmts.extend(_format_init_item_statements(mod_id, svc_name, add_code, config_ptrs))
        fn_to_stmts[fn_name] = stmts

    wakeups: List[Tuple[str, str]] = []
    for ws in _iter_containers_by_def(ecum_cfg, "EcuMWakeupSource"):
        ws_id = _param_raw(ws, "EcuMWakeupSourceId")
        if ws_id is None:
            continue
        try:
            mask = 1 << int(ws_id)
            wakeups.append((ws.short_name, f"0x{mask:08X}u"))
        except (TypeError, ValueError):
            continue

    return fn_to_stmts, headers, wakeups, use_guard


def _userblock_banner(tag: str) -> str:
    border = "/" + "*" * 118
    end_border = " " + "*" * 117 + "/"
    inner = f" * DO NOT CHANGE THIS COMMENT!           {tag:<48}DO NOT CHANGE THIS COMMENT!"
    return f"{border}\n{inner}\n{end_border}"


def parse_userblocks(text: str) -> Dict[str, str]:
    """Extract verbatim contents inside ``<USERBLOCK Name> ... </USERBLOCK>`` markers.

    Delegates to :func:`autosar_configurator.generator.userblock_merge.parse_userblocks`.
    """
    return _parse_userblocks(text, source_label="EcuM_Callout_Stubs.c")


def _emit_userblock_lines(name: str, preserved: Dict[str, str], default_body: str) -> List[str]:
    body = preserved.get(name, default_body)
    lines = [_userblock_banner(f"<USERBLOCK {name}>")]
    if body:
        # Strip one trailing newline so "\n".join(lines) puts closing banner right after body's newline.
        if body.endswith("\n"):
            lines.append(body[:-1])
        else:
            lines.append(body)
    lines.append(_userblock_banner("</USERBLOCK>"))
    return lines


def _default_callout_body(fn_name: str) -> str:
    return f"/* Add implementation of {fn_name} */\n\n  return;\n"


def _default_error_hook_body() -> str:
    return (
        "#if (ECUM_USE_DUMMY_STATEMENT == STD_ON)\n"
        "  (void)reason;\n"
        "#endif\n"
        "  if (reason == ECUM_E_HOOK_CONFIGURATION_DATA_INCONSISTENT)\n"
        "  {\n"
        "    while (1)\n"
        "    {\n"
        "    }\n"
        "  }\n"
        "#if (ECUM_NUMBER_OF_CORES > 1)\n"
        "  if (reason == ECUM_E_HOOK_INVALID_COREID)\n"
        "  {\n"
        "    while (1)\n"
        "    {\n"
        "    }\n"
        "  }\n"
        "#endif\n"
        "  return;\n"
    )


def _default_shutdown_os_body() -> str:
    return (
        "#if (ECUM_NUMBER_OF_CORES > 1)\n"
        "  ShutdownAllCores(ErrCode);\n"
        "#else\n"
        "  ShutdownOS(ErrCode);\n"
        "#endif\n"
        "  return;\n"
    )


def _default_reset_body() -> str:
    return (
        "#if (ECUM_USE_DUMMY_STATEMENT == STD_ON)\n"
        "  (void)Reset;\n"
        "#endif\n"
        "  return;\n"
    )


def _default_start_os_body() -> str:
    return (
        "  /* Add implementation of EcuM_StartOS() */\n"
        "#if (ECUM_NUMBER_OF_CORES > 1)\n"
        "  uint8 coreId;\n"
        "  StatusType status;\n"
        "  if (GetCoreID() == ECUM_CORE_ID_STARTUP)\n"
        "  {\n"
        "    for (coreId = 0; coreId < ECUM_NUMBER_OF_CORES; coreId++)\n"
        "    {\n"
        "      if (coreId != ECUM_CORE_ID_STARTUP)\n"
        "      {\n"
        "        StartCore(coreId, &status);\n"
        "      }\n"
        "    }\n"
        "  }\n"
        "#endif\n"
        "  StartOS(appMode);\n"
        "  return;\n"
    )


def render_ecum_callout_stubs_c(project: Any, *, existing_text: Optional[str] = None) -> str:
    """Render ``EcuM_Callout_Stubs.c`` from ECUC config while preserving existing ``<USERBLOCK>``s."""
    preserved = parse_userblocks(existing_text) if existing_text is not None else {}
    fn_to_stmts, headers, wakeups, use_guard = _collect_ecum_callout_model(project)

    lines: List[str] = [
        "/**********************************************************************************************************************",
        " *  FILE: EcuM_Callout_Stubs.c",
        " *  DESCRIPTION: EcuM startup/shutdown callout stubs synchronized with EcuM & EcuC driver init lists.",
        " *  Generated by AUTOSAR Configurator. Preserves code inside USERBLOCK sections.",
        " *********************************************************************************************************************/",
        "",
    ]
    lines.extend(_emit_userblock_lines("User Version", preserved, ""))
    lines.extend([
        "",
        "/**********************************************************************************************************************",
        " *  INCLUDES",
        " *********************************************************************************************************************/",
        "#define ECUM_CALLOUT_STUBS_SOURCE",
        '#include "EcuM.h"',
        "",
        "#define ECUM_PRIVATE_CFG_INCLUDE",
        '#include "EcuM_PrivateCfg.h"',
        "#undef ECUM_PRIVATE_CFG_INCLUDE",
        "",
    ])
    if wakeups:
        lines.extend([
            "/* Configured EcuM Wakeup Sources */",
        ])
        for ws_name, mask_hex in wakeups:
            lines.append(f"/*   {ws_name}: (EcuM_WakeupSourceType)({mask_hex}) */")
        lines.append("")

    if headers:
        lines.append("/* Additional configured Module headers */")
        for hdr in headers:
            lines.append(f'#include "{hdr}"')
        lines.append("")

    lines.extend(_emit_userblock_lines("User Includes", preserved, ""))
    lines.extend([
        "",
        "/**********************************************************************************************************************",
        " *  CALLOUT FUNCTIONS",
        " *********************************************************************************************************************/",
        "#define ECUM_START_SEC_CODE",
        '#include "EcuM_MemMap.h"',
        "",
    ])

    for sig, block_name, default_body in (
        ("FUNC(void, ECUM_CODE) EcuM_ErrorHook(Std_ReturnType reason)", "EcuM_ErrorHook", _default_error_hook_body()),
        ("FUNC(void, ECUM_CODE) EcuM_OnGoOffOne(void)", "EcuM_OnGoOffOne", _default_callout_body("EcuM_OnGoOffOne")),
        ("FUNC(void, ECUM_CODE) EcuM_ShutdownOS(Std_ReturnType ErrCode)", "EcuM_ShutdownOS", _default_shutdown_os_body()),
        ("FUNC(void, ECUM_CODE) EcuM_OnGoOffTwo(void)", "EcuM_OnGoOffTwo", _default_callout_body("EcuM_OnGoOffTwo")),
        ("FUNC(void, ECUM_CODE) EcuM_AL_SwitchOff(void)", "EcuM_AL_SwitchOff", _default_callout_body("EcuM_AL_SwitchOff")),
        ("FUNC(void, ECUM_CODE) EcuM_AL_Reset(EcuM_ResetType Reset)", "EcuM_AL_Reset", _default_reset_body()),
    ):
        lines.extend([f"{sig}", "{"])
        lines.extend(_emit_userblock_lines(block_name, preserved, default_body))
        lines.extend(["}", ""])

    for _list_name, fn_name in ECUM_CALLOUT_LIST_MAP:
        stmts = fn_to_stmts.get(fn_name, [])
        if fn_name in _OPTIONAL_EMPTY_CALLOUTS and not stmts and fn_name not in preserved:
            continue
        lines.extend([
            f"FUNC(void, ECUM_CODE) {fn_name}(void)",
            "{",
        ])
        if stmts:
            if use_guard:
                lines.append("  if (GetCoreID() == ECUM_CORE_ID_BSW)")
                lines.append("  {")
                for stmt in stmts:
                    lines.append(f"    {stmt}")
                lines.append("  }")
            else:
                for stmt in stmts:
                    lines.append(f"  {stmt}")
            lines.append("")
        lines.extend(_emit_userblock_lines(fn_name, preserved, _default_callout_body(fn_name)))
        lines.extend(["}", ""])

    for sig, block_name, default_body in (
        ("FUNC(void, ECUM_CODE) EcuM_StartOS(AppModeType appMode)", "EcuM_StartOS", _default_start_os_body()),
        (
            "FUNC(void, ECUM_CODE) EcuM_AL_SetProgrammableInterrupts(void)",
            "EcuM_AL_SetProgrammableInterrupts",
            _default_callout_body("EcuM_AL_SetProgrammableInterrupts"),
        ),
    ):
        lines.extend([f"{sig}", "{"])
        lines.extend(_emit_userblock_lines(block_name, preserved, default_body))
        lines.extend(["}", ""])

    lines.extend([
        "#define ECUM_STOP_SEC_CODE",
        '#include "EcuM_MemMap.h"',
        "",
    ])
    return "\n".join(lines)


def default_ecum_callout_stubs_path(project: Any) -> Path:
    """Return ``<appl_source_dir>/EcuM_Callout_Stubs.c``."""
    if project is None or not getattr(project, "path", None):
        raise ValueError("工程尚未保存，无法确定 EcuM_Callout_Stubs.c 输出路径")
    return project_paths.appl_source_dir(project) / "EcuM_Callout_Stubs.c"


def preview_ecum_callout_stubs(
    project: Any,
    target_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Read-only preview of ``EcuM_Callout_Stubs.c`` sync, including unified diff."""
    import difflib

    path = Path(target_path) if target_path is not None else default_ecum_callout_stubs_path(project)
    existing_text: Optional[str] = None
    preserved: Dict[str, str] = {}
    if path.is_file():
        existing_text = path.read_text(encoding="utf-8", errors="replace")
        preserved = parse_userblocks(existing_text)

    fn_to_stmts, _, _, _ = _collect_ecum_callout_model(project)
    init_counts = {list_name: len(fn_to_stmts.get(fn_name, [])) for list_name, fn_name in ECUM_CALLOUT_LIST_MAP}
    rendered = render_ecum_callout_stubs_c(project, existing_text=existing_text)
    unchanged = existing_text is not None and existing_text.replace("\r\n", "\n") == rendered

    if unchanged:
        diff_text = ""
    elif existing_text is None:
        rendered_lines = rendered.splitlines()
        diff_lines = [f"+++ {path} (新建文件，共 {len(rendered_lines)} 行)"] + [
            f"+{line}" for line in rendered_lines[:100]
        ]
        if len(rendered_lines) > 100:
            diff_lines.append(f"... （省略后续 {len(rendered_lines) - 100} 行）")
        diff_text = "\n".join(diff_lines)
    else:
        old_lines = existing_text.replace("\r\n", "\n").splitlines()
        new_lines = rendered.splitlines()
        diff_lines = list(
            difflib.unified_diff(
                old_lines,
                new_lines,
                fromfile=f"{path.name} (当前)",
                tofile=f"{path.name} (同步后)",
                lineterm="",
                n=2,
            )
        )
        if len(diff_lines) > 120:
            diff_lines = diff_lines[:120] + [f"... （省略后续 {len(diff_lines) - 120} 行差异）"]
        diff_text = "\n".join(diff_lines)

    return {
        "path": path,
        "exists": existing_text is not None,
        "unchanged": unchanged,
        "diff_text": diff_text,
        "init_counts": init_counts,
        "preserved_userblocks": tuple(sorted(preserved)),
    }


def sync_ecum_callout_stubs(
    project: Any,
    target_path: Optional[Path] = None,
) -> EcuMCalloutSyncResult:
    """Write or update ``EcuM_Callout_Stubs.c`` atomically while preserving all ``<USERBLOCK>``s."""
    path = Path(target_path) if target_path is not None else default_ecum_callout_stubs_path(project)
    existing_text: Optional[str] = None
    preserved: Dict[str, str] = {}
    if path.is_file():
        existing_text = path.read_text(encoding="utf-8", errors="replace")
        preserved = parse_userblocks(existing_text)

    fn_to_stmts, _, _, _ = _collect_ecum_callout_model(project)
    init_counts = {list_name: len(fn_to_stmts.get(fn_name, [])) for list_name, fn_name in ECUM_CALLOUT_LIST_MAP}
    rendered = render_ecum_callout_stubs_c(project, existing_text=existing_text)

    if existing_text is not None and existing_text.replace("\r\n", "\n") == rendered:
        return EcuMCalloutSyncResult(
            path=path,
            written=False,
            unchanged=True,
            backup=None,
            preserved_userblocks=tuple(sorted(preserved)),
            init_counts=init_counts,
        )

    path.parent.mkdir(parents=True, exist_ok=True)
    backup: Optional[Path] = None
    tmp_path: Optional[str] = None
    try:
        fd, tmp_path = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
        with os.fdopen(fd, "wb") as handle:
            handle.write(rendered.encode("utf-8"))
        if path.is_file():
            backup = path.with_name(path.name + ".bak")
            shutil.copy2(path, backup)
        os.replace(tmp_path, path)
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

    return EcuMCalloutSyncResult(
        path=path,
        written=True,
        unchanged=False,
        backup=backup,
        preserved_userblocks=tuple(sorted(preserved)),
        init_counts=init_counts,
    )


def _normalize_stmt(line: str) -> str:
    return re.sub(r"\s+", " ", line.strip())


def _extract_callout_pre_userblock(text: str, fn_name: str) -> Optional[str]:
    sig_re = re.compile(
        rf"FUNC\s*\(\s*void\s*,\s*ECUM_CODE\s*\)\s*{re.escape(fn_name)}\s*\(\s*void\s*\)\s*\{{",
        re.MULTILINE,
    )
    match = sig_re.search(text)
    if not match:
        return None
    start = match.end()
    ub_marker = re.search(rf"<USERBLOCK\s+{re.escape(fn_name)}\s*>", text[start:])
    if ub_marker:
        # Stop right before the comment banner opening for <USERBLOCK fn_name>.
        comment_open = text.rfind("/*", start, start + ub_marker.start())
        end = comment_open if comment_open >= start else start + ub_marker.start()
        return text[start:end]

    depth = 1
    idx = start
    while idx < len(text) and depth > 0:
        if text[idx] == "{":
            depth += 1
        elif text[idx] == "}":
            depth -= 1
            if depth == 0:
                return text[start:idx]
        idx += 1
    return text[start:]


def _extract_actual_statements(pre_body: str) -> Tuple[bool, Tuple[str, ...]]:
    cleaned = _C_COMMENT_RE.sub("", pre_body).strip()
    if not cleaned:
        return False, ()
    has_guard = False
    guard_m = _CORE_GUARD_RE.match(cleaned)
    if guard_m:
        has_guard = True
        cleaned = guard_m.group(1)
    stmts = tuple(_normalize_stmt(ln) for ln in cleaned.splitlines() if ln.strip())
    return has_guard, stmts


def check_ecum_callout_drift(
    project: Any,
    target_path: Optional[Path] = None,
) -> EcuMCalloutDriftReport:
    """Compare ``EcuM_Callout_Stubs.c`` pre-USERBLOCK driver init calls against current ECUC config."""
    if target_path is None:
        if project is None or not getattr(project, "path", None):
            return EcuMCalloutDriftReport(path=None, exists=False, in_sync=True)
        path = default_ecum_callout_stubs_path(project)
    else:
        path = Path(target_path)

    if not path.is_file():
        return EcuMCalloutDriftReport(path=path, exists=False, in_sync=False)

    text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    try:
        parse_userblocks(text)
    except ValueError as exc:
        return EcuMCalloutDriftReport(path=path, exists=True, in_sync=False, error=str(exc))

    fn_to_stmts, expected_headers, _wakeups, use_guard = _collect_ecum_callout_model(project)
    actual_includes = {m.group(1).strip() for m in _INCLUDE_RE.finditer(text)}
    missing_headers = tuple(h for h in expected_headers if h not in actual_includes)

    function_diffs: Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...]]] = {}
    for _list_name, fn_name in ECUM_CALLOUT_LIST_MAP:
        raw_exp = "\n".join(fn_to_stmts.get(fn_name, []))
        cleaned_exp = _C_COMMENT_RE.sub("", raw_exp)
        exp_stmts = tuple(_normalize_stmt(s) for s in cleaned_exp.splitlines() if s.strip())
        pre = _extract_callout_pre_userblock(text, fn_name)
        if pre is None:
            if not exp_stmts and fn_name in _OPTIONAL_EMPTY_CALLOUTS:
                continue
            function_diffs[fn_name] = (exp_stmts, ("<missing function>",))
            continue

        actual_guard, actual_stmts = _extract_actual_statements(pre)
        exp_guard = bool(exp_stmts) and use_guard
        if exp_stmts:
            exp_repr = (("if (GetCoreID() == ECUM_CORE_ID_BSW)",) if exp_guard else ()) + exp_stmts
        else:
            exp_repr = ()
        if actual_stmts:
            act_repr = (("if (GetCoreID() == ECUM_CORE_ID_BSW)",) if actual_guard else ()) + actual_stmts
        else:
            act_repr = ()

        if exp_repr != act_repr:
            function_diffs[fn_name] = (exp_repr, act_repr)

    return EcuMCalloutDriftReport(
        path=path,
        exists=True,
        in_sync=(not missing_headers and not function_diffs),
        missing_headers=missing_headers,
        function_diffs=function_diffs,
    )
