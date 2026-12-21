"""
Optional build-file importer for Memory Map scanning.

Extracts source directories, ordered MemMap header include directories,
``-D`` preprocessor defines, and optional linker/map paths from a
``Makefile`` (including ``include``d ``.mk`` fragments) or a
``compile_commands.json`` database.
"""
import json
import re
import shlex
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from .usage import is_memmap_header

# Declarative fallback table of compiler-predefined macros keyed by Vector BRS_COMP_*
# flags.  Used when the real target compiler is unavailable during offline analysis.
COMPILER_PREDEFINES: Dict[str, Dict[str, str]] = {
    "BRS_COMP_LLVMHIGHTEC": {"__clang__": "1", "__HIGHTEC__": "1"},
    "BRS_COMP_GHS": {"__ghs__": "1"},
    "BRS_COMP_ARM": {"__ARMCC_VERSION": "5060000"},
    "BRS_COMP_ARM6": {"__ARMCC_VERSION": "6000000", "__clang__": "1"},
    "BRS_COMP_GNU": {"__GNUC__": "1"},
    "BRS_COMP_TASKING": {"__TASKING__": "1"},
    "BRS_COMP_IAR": {"__ICCARM__": "1"},
    "BRS_COMP_DIAB": {"__DCC__": "1"},
    "BRS_COMP_METROWERKS": {"__MWERKS__": "1"},
}
_PREDEFINE_LINE = re.compile(r"^\s*#\s*define\s+([A-Za-z_][A-Za-z0-9_]*)(?:\s+(.*))?$")

_ASSIGN = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\?=|:=|\+=|=)\s*(.*)$")
_INCLUDE = re.compile(r"^\s*-?include\s+(.+)$")
_VAR_REF = re.compile(r"\$\(([A-Za-z_][A-Za-z0-9_]*)\)|\$\{([A-Za-z_][A-Za-z0-9_]*)\}")
_DEFINE_FLAG = re.compile(r"-D([A-Za-z_][A-Za-z0-9_]*)(?:=([^\s]+))?")
_INC_FLAG = re.compile(r"-I([^\s]+)")


@dataclass
class BuildImportResult:
    """Extracted Memory Map scan settings from a build file."""
    build_file: Path
    source_dirs: List[Path] = field(default_factory=list)
    header_dirs: List[Path] = field(default_factory=list)
    defines: Dict[str, str] = field(default_factory=dict)
    linker_file: Optional[Path] = None
    map_file: Optional[Path] = None
    notes: List[str] = field(default_factory=list)


def _join_continuations(text: str) -> List[str]:
    lines: List[str] = []
    buf = ""
    for raw in text.splitlines():
        stripped = raw.rstrip()
        if stripped.endswith("\\"):
            buf += stripped[:-1] + " "
        else:
            lines.append(buf + stripped)
            buf = ""
    if buf:
        lines.append(buf)
    return lines


def _expand(value: str, variables: Dict[str, str], depth: int = 0) -> str:
    if depth > 6 or "$(" not in value and "${" not in value:
        return value

    def _sub(match: re.Match) -> str:
        name = match.group(1) or match.group(2)
        if name in variables:
            return _expand(variables[name], variables, depth + 1)
        return match.group(0)

    return _VAR_REF.sub(_sub, value)


def _parse_make_variables(path: Path, variables: Dict[str, str], visited: Set[Path], notes: List[str]) -> None:
    resolved = path.resolve()
    if resolved in visited:
        return
    visited.add(resolved)
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        notes.append(f"无法读取构建文件：{path}（{exc}）")
        return

    base = path.parent
    for line in _join_continuations(text):
        clean = line.split("#", 1)[0].strip()
        if not clean:
            continue
        inc = _INCLUDE.match(clean)
        if inc:
            for token in inc.group(1).split():
                expanded = _expand(token, variables)
                if "$(" in expanded or "${" in expanded:
                    continue
                inc_path = (base / expanded) if not Path(expanded).is_absolute() else Path(expanded)
                if inc_path.is_file():
                    _parse_make_variables(inc_path, variables, visited, notes)
            continue
        assign = _ASSIGN.match(clean)
        if not assign:
            continue
        key, op, raw_val = assign.group(1), assign.group(2), assign.group(3).strip()
        if op == "?=":
            if key not in variables:
                variables[key] = raw_val
        elif op == "+=":
            prev = variables.get(key, "")
            variables[key] = f"{prev} {raw_val}".strip() if prev else raw_val
        else:
            variables[key] = raw_val


def _has_memmap_header(directory: Path) -> bool:
    try:
        for item in directory.iterdir():
            if item.is_file() and is_memmap_header(item.name):
                return True
    except OSError:
        return False
    return False


def _collapse_source_dirs(files: List[Path]) -> List[Path]:
    seen: Set[Path] = set()
    dirs: List[Path] = []
    for f in files:
        parent = f.parent
        key = parent.resolve()
        if key not in seen and parent.is_dir():
            seen.add(key)
            dirs.append(parent)
    dirs.sort(key=lambda p: str(p).lower())
    return dirs


def _parse_defines_from_text(text: str, out: Dict[str, str]) -> None:
    for m in _DEFINE_FLAG.finditer(text):
        out[m.group(1)] = m.group(2) if m.group(2) is not None else "1"


def _query_compiler_predefines(cc: str) -> Dict[str, str]:
    """Query predefined macros from a target compiler executable via ``-dM -E -``."""
    exe = shutil.which(cc) or (cc if Path(cc).is_file() else None)
    if not exe:
        return {}
    try:
        proc = subprocess.run(
            [exe, "-dM", "-E", "-"],
            input="",
            text=True,
            capture_output=True,
            timeout=3,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return {}
    if proc.returncode != 0:
        return {}
    found: Dict[str, str] = {}
    for line in proc.stdout.splitlines():
        m = _PREDEFINE_LINE.match(line)
        if m:
            found[m.group(1)] = (m.group(2) or "1").strip()
    return found


def _apply_compiler_predefines(defines: Dict[str, str], cc: Optional[str] = None,
                               *, query_compiler: bool = False) -> None:
    """Populate compiler-predefined macros from ``cc`` (when requested) and the
    declarative ``COMPILER_PREDEFINES`` table without overriding explicit ``-D`` values."""
    if query_compiler and cc:
        for name, val in _query_compiler_predefines(cc).items():
            defines.setdefault(name, val)
    for comp_flag, builtins in COMPILER_PREDEFINES.items():
        if comp_flag in defines:
            for name, val in builtins.items():
                defines.setdefault(name, val)


def import_makefile(path: Path) -> BuildImportResult:
    """Parse a Makefile (and included ``.mk`` files) into a ``BuildImportResult``."""
    base = path.parent.resolve()
    variables: Dict[str, str] = {}
    notes: List[str] = []
    _parse_make_variables(path, variables, set(), notes)

    # Extract -D defines from common flag variables
    defines: Dict[str, str] = {}
    for flag_var in ("PLATFORM_DEFINES", "CFLAGS", "CPPFLAGS", "ASFLAGS", "DEFINES"):
        if flag_var in variables:
            _parse_defines_from_text(_expand(variables[flag_var], variables), defines)
    cc_raw = _expand(variables.get("CC", ""), variables).strip()
    # Only auto-query CC when it specifies a non-generic target compiler binary
    # (avoid probing host cc/gcc for cross-compiled embedded projects).
    is_target_cc = bool(cc_raw) and Path(cc_raw).name not in ("cc", "gcc", "clang") and "$(" not in cc_raw
    _apply_compiler_predefines(defines, cc_raw or None, query_compiler=is_target_cc)

    # Extract ordered include dirs (from INCLUDE_DIRS or -I flags)
    raw_inc_dirs: List[str] = []
    if "INCLUDE_DIRS" in variables:
        raw_inc_dirs.extend(_expand(variables["INCLUDE_DIRS"], variables).split())
    for flag_var in ("INC_FLAGS", "CFLAGS", "CPPFLAGS", "INCLUDES"):
        if flag_var in variables:
            raw_inc_dirs.extend(_INC_FLAG.findall(_expand(variables[flag_var], variables)))

    header_dirs: List[Path] = []
    seen_hdr: Set[Path] = set()
    for token in raw_inc_dirs:
        if "$(" in token or "${" in token:
            continue
        candidate = Path(token) if Path(token).is_absolute() else (base / token)
        resolved = candidate.resolve()
        if resolved in seen_hdr or not candidate.is_dir():
            continue
        if _has_memmap_header(candidate):
            seen_hdr.add(resolved)
            header_dirs.append(resolved)

    # Extract source files from *_SRCS variables (excluding helper ALL_* summaries that duplicate)
    src_files: List[Path] = []
    for key, raw_val in variables.items():
        if not key.endswith("_SRCS"):
            continue
        expanded = _expand(raw_val, variables)
        for token in expanded.split():
            if "$(" in token or "${" in token:
                continue
            if not token.lower().endswith((".c", ".h")):
                continue
            candidate = Path(token) if Path(token).is_absolute() else (base / token)
            if candidate.is_file():
                src_files.append(candidate.resolve())
    _apply_compiler_predefines(defines)
    source_dirs = _collapse_source_dirs(src_files)

    # Optional linker script & map file
    linker_file: Optional[Path] = None
    if "LDSCRIPT" in variables:
        ld_tok = _expand(variables["LDSCRIPT"], variables).strip()
        if ld_tok and "$(" not in ld_tok:
            cand = Path(ld_tok) if Path(ld_tok).is_absolute() else (base / ld_tok)
            if cand.is_file():
                linker_file = cand.resolve()

    map_file: Optional[Path] = None
    if "MAP_FILE" in variables:
        map_tok = _expand(variables["MAP_FILE"], variables).strip()
        if map_tok and "$(" not in map_tok:
            cand = Path(map_tok) if Path(map_tok).is_absolute() else (base / map_tok)
            if cand.is_file():
                map_file = cand.resolve()

    notes.append(
        f"从 {path.name} 导入：源码目录 {len(source_dirs)} 个，"
        f"MemMap 头目录 {len(header_dirs)} 个，宏 {len(defines)} 个"
    )
    return BuildImportResult(
        build_file=path.resolve(),
        source_dirs=source_dirs,
        header_dirs=header_dirs,
        defines=defines,
        linker_file=linker_file,
        map_file=map_file,
        notes=notes,
    )


def import_compile_commands(path: Path) -> BuildImportResult:
    """Parse a JSON compilation database (``compile_commands.json``)."""
    data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    if not isinstance(data, list):
        raise ValueError("compile_commands.json 顶层必须是数组")
    src_files: List[Path] = []
    header_dirs: List[Path] = []
    seen_hdr: Set[Path] = set()
    defines: Dict[str, str] = {}
    notes: List[str] = []

    for entry in data:
        if not isinstance(entry, dict):
            continue
        cwd = Path(entry.get("directory") or path.parent)
        raw_file = entry.get("file")
        if raw_file:
            f = Path(raw_file) if Path(raw_file).is_absolute() else (cwd / raw_file)
            if f.is_file():
                src_files.append(f.resolve())
        args: List[str] = []
        if isinstance(entry.get("arguments"), list):
            args = [str(a) for a in entry["arguments"]]
        elif isinstance(entry.get("command"), str):
            try:
                args = shlex.split(entry["command"])
            except ValueError:
                args = entry["command"].split()
        i = 0
        while i < len(args):
            tok = args[i]
            if tok == "-I" and i + 1 < len(args):
                inc = args[i + 1]
                i += 1
            elif tok.startswith("-I") and len(tok) > 2:
                inc = tok[2:]
            else:
                inc = ""
            if inc:
                cand = Path(inc) if Path(inc).is_absolute() else (cwd / inc)
                res = cand.resolve()
                if res not in seen_hdr and cand.is_dir() and _has_memmap_header(cand):
                    seen_hdr.add(res)
                    header_dirs.append(res)
            if tok == "-D" and i + 1 < len(args):
                _parse_defines_from_text("-D" + args[i + 1], defines)
                i += 1
            elif tok.startswith("-D") and len(tok) > 2:
                _parse_defines_from_text(tok, defines)
            i += 1

    _apply_compiler_predefines(defines)
    source_dirs = _collapse_source_dirs(src_files)
    notes.append(
        f"从 {path.name} 导入：源码目录 {len(source_dirs)} 个，"
        f"MemMap 头目录 {len(header_dirs)} 个，宏 {len(defines)} 个"
    )
    return BuildImportResult(
        build_file=path.resolve(),
        source_dirs=source_dirs,
        header_dirs=header_dirs,
        defines=defines,
        notes=notes,
    )


def import_build_file(path: Path) -> BuildImportResult:
    """Import scan settings from a ``Makefile`` / ``*.mk`` or ``compile_commands.json``."""
    if path.suffix.lower() == ".json":
        return import_compile_commands(path)
    return import_makefile(path)
