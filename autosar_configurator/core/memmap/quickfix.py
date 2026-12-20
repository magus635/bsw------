"""
Safe, preview-first quick-fix builders for Memory Map diagnostic findings.

Every fix returns a ``QuickFix`` containing the exact unified diff, proposed
file text, and original content SHA-256.  Nothing is written to disk until
``apply_quickfix()`` is called after explicit user confirmation and the target
file hash still matches.  Non-UTF-8 files and generated directories are always
refused.
"""
import difflib
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple

from ..hardware.chip_dependency_scan import resolve_scan_dir
from .check import DUPLICATE, UNMAPPED, USAGE, Finding

_INCLUDE_RE = re.compile(r'^\s*#\s*include\s*"([^"]*MemMap[^"]*\.h)"', re.I)
_DEFINE_SEC_RE = re.compile(r"^(\s*)#\s*define\s+([A-Za-z0-9_]+)_(START|STOP)_SEC_([A-Za-z0-9_]+)\b")
_MISSING_INCLUDE_RE = re.compile(r"([A-Za-z0-9_]+_(?:START|STOP)_SEC_[A-Za-z0-9_]+)\s+之后没有\s+#include\s+MemMap")
_UNMAPPED_RE = re.compile(r"^([A-Za-z0-9_]+_START_SEC_[A-Za-z0-9_]+)\s+在\s+(\S+)\s+中没有映射$")
_DUPLICATE_MACRO_RE = re.compile(r"^([A-Za-z0-9_]+_START_SEC_[A-Za-z0-9_]+)\b")
_DIRECTIVE_RE = re.compile(r"^\s*#\s*(ifdef|ifndef|if|elif|else|endif)\b")
_SENSITIVE_SECTION_RE = re.compile(r"(?:NO_?CACHE|NON_?CACHE|UNCACHE|CORE\d|STACK|RAMCODE|FAST|SLOW)", re.I)
_GENERATED_PARTS = {"gen", "generatecode", "gendata", "generated", "build"}


@dataclass(frozen=True)
class QuickFix:
    """A single confirmed-before-write file edit."""
    title: str
    path: Path
    description: str
    preview_diff: str
    new_text: str
    warning: str = ""
    expected_sha256: str = ""


def _is_generated_path(path: Path) -> bool:
    parts = {p.lower() for p in str(path).replace("\\", "/").split("/") if p}
    return bool(parts & _GENERATED_PARTS)


def _read_utf8_strict(path: Path) -> Optional[Tuple[str, str]]:
    """Read ``path`` as strict UTF-8 and return ``(text, sha256)``, or ``None``."""
    try:
        raw = path.read_bytes()
    except OSError:
        return None
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None
    return text, hashlib.sha256(raw).hexdigest()


def _make_diff(path: Path, old_text: str, new_text: str) -> str:
    return "".join(difflib.unified_diff(
        old_text.splitlines(keepends=True),
        new_text.splitlines(keepends=True),
        fromfile=f"a/{path.name}",
        tofile=f"b/{path.name}",
    ))


def _derive_header_candidates(macro_prefix: str, old_text: str) -> Tuple[str, ...]:
    """Return candidate MemMap header filenames matching ``macro_prefix``.

    Only reuses an existing ``#include`` from ``old_text`` when its filename
    matches ``macro_prefix`` (never blindly reusing an unrelated module's header).
    """
    prefix_norm = macro_prefix.lower()
    expected_base = f"{prefix_norm}_memmap.h"
    candidates = []
    for line in old_text.splitlines():
        m = _INCLUDE_RE.match(line)
        if not m:
            continue
        inc = m.group(1)
        base_name = inc.replace("\\", "/").rsplit("/", 1)[-1].lower()
        if base_name == expected_base and inc not in candidates:
            candidates.append(inc)
    parts = [p if any(ch.isdigit() for ch in p) else p.capitalize() for p in macro_prefix.split("_") if p]
    derived = "_".join(parts) + "_MemMap.h" if parts else ""
    if derived and derived not in candidates:
        candidates.append(derived)
    return tuple(candidates)


def _header_exists(header: str, src_path: Path, base: Optional[Path]) -> bool:
    rel = Path(header)
    if (src_path.parent / rel).is_file():
        return True
    if base is None:
        return False
    for root in (
        base / "gen" / "MemMap" / "include",
        base / "gen" / "Os" / "include",
        base / "integration" / "include",
        base / "integration",
    ):
        if (root / rel).is_file():
            return True
    bsw = base / "integration" / "bsw"
    if bsw.is_dir() and any(bsw.glob(f"*/{rel.name}")):
        return True
    return False


def _detect_dialect(text: str) -> Optional[str]:
    """Detect whether a MemMap header uses ``clang`` pragma or ``MEMMAP_START_*``."""
    has_clang = bool(re.search(r"^\s*#\s*pragma\s+clang\s+section\s+", text, re.M))
    has_macro = bool(re.search(r"\bMEMMAP_START_(?:TEXT|RODATA|DATA|BSS)\s*\(", text))
    if has_clang and not has_macro:
        return "clang"
    if has_macro and not has_clang:
        return "macro"
    return None


def _infer_section(macro_name: str) -> Optional[Tuple[str, str]]:
    """Infer default section only for plain, non-sensitive macros."""
    suffix = macro_name.split("_START_SEC_", 1)[-1].upper()
    if _SENSITIVE_SECTION_RE.search(suffix):
        return None
    if "CODE" in suffix:
        return "text", ".text"
    if "CONST" in suffix or "CONFIG_DATA" in suffix or "CALIB" in suffix:
        return "rodata", ".rodata"
    if "NOINIT" in suffix or "NO_INIT" in suffix or "CLEARED" in suffix or "ZERO_INIT" in suffix:
        return "bss", ".bss"
    return "data", ".data"


def _fix_missing_include(finding: Finding, path: Path, base: Optional[Path]) -> Optional[QuickFix]:
    if _is_generated_path(path) or not path.is_file() or finding.line <= 0:
        return None
    loaded = _read_utf8_strict(path)
    if loaded is None:
        return None
    old_text, digest = loaded
    lines = old_text.splitlines(keepends=True)
    idx = finding.line - 1
    if idx < 0 or idx >= len(lines):
        return None
    m = _DEFINE_SEC_RE.match(lines[idx])
    if not m:
        return None
    indent, prefix, which, rest = m.group(1), m.group(2), m.group(3), m.group(4)
    header = next(
        (h for h in _derive_header_candidates(prefix, old_text) if _header_exists(h, path, base)),
        None,
    )
    if header is None:
        return None
    eol = "\r\n" if lines[idx].endswith("\r\n") else "\n"
    insert_line = f'{indent}#include "{header}"{eol}'
    if idx + 1 < len(lines) and header.lower() in lines[idx + 1].lower():
        return None
    new_lines = lines[:idx + 1] + [insert_line] + lines[idx + 1:]
    new_text = "".join(new_lines)
    return QuickFix(
        title=f'补齐 #include "{header}"',
        path=path,
        description=f'在 {path.name} 第 {finding.line} 行（{prefix}_{which}_SEC_{rest}）后插入 #include "{header}"',
        preview_diff=_make_diff(path, old_text, new_text),
        new_text=new_text,
        expected_sha256=digest,
    )


def _fix_duplicate_branch(finding: Finding, path: Path) -> Optional[QuickFix]:
    if _is_generated_path(path) or not path.is_file() or finding.line <= 0:
        return None
    mm = _DUPLICATE_MACRO_RE.match(finding.text.strip())
    if not mm:
        return None
    target_macro = mm.group(1)
    loaded = _read_utf8_strict(path)
    if loaded is None:
        return None
    old_text, digest = loaded
    lines = old_text.splitlines(keepends=True)
    start = finding.line - 1
    if start < 0 or start >= len(lines):
        return None
    dm = _DIRECTIVE_RE.match(lines[start])
    # Only delete #elif branches; deleting #if/#ifdef would orphan the rest of the chain.
    if not dm or dm.group(1) != "elif":
        return None
    # Verify the target directive actually names the macro reported in finding.text.
    if not re.search(rf"\b{re.escape(target_macro)}\b", lines[start]):
        return None
    depth = 0
    end = start + 1
    found_end = False
    while end < len(lines):
        m = _DIRECTIVE_RE.match(lines[end])
        if m:
            kind = m.group(1)
            if kind in ("if", "ifdef", "ifndef"):
                depth += 1
            elif kind == "endif":
                if depth == 0:
                    found_end = True
                    break
                depth -= 1
            elif kind in ("elif", "else") and depth == 0:
                found_end = True
                break
        end += 1
    if not found_end:
        return None
    new_text = "".join(lines[:start] + lines[end:])
    if new_text == old_text:
        return None
    return QuickFix(
        title="删除重复条件分支",
        path=path,
        description=f"删除 {path.name} 第 {finding.line}–{end} 行的重复 #elif 分支（{target_macro}）",
        preview_diff=_make_diff(path, old_text, new_text),
        new_text=new_text,
        expected_sha256=digest,
    )


def _fix_unmapped_handwritten_header(finding: Finding, base: Optional[Path]) -> Optional[QuickFix]:
    m = _UNMAPPED_RE.match(finding.text.strip())
    if not m:
        return None
    start_sym, header_name = m.group(1), m.group(2)
    macro_prefix = start_sym.split("_START_SEC_", 1)[0]
    stop_sym = start_sym.replace("_START_SEC_", "_STOP_SEC_", 1)
    section_info = _infer_section(start_sym)
    if section_info is None:
        return None

    src_path = resolve_scan_dir(finding.path, base)
    candidates = [
        src_path.parent / header_name,
        src_path.parent.parent / "include" / header_name,
    ]
    if base is not None:
        candidates.extend([
            base / "integration" / "include" / header_name,
            base / "integration" / header_name,
        ])
        bsw_dir = base / "integration" / "bsw"
        if bsw_dir.is_dir():
            candidates.extend(sorted(bsw_dir.glob(f"*/{header_name}")))
    hdr_path = next((c for c in candidates if c.is_file() and not _is_generated_path(c)), None)
    if hdr_path is None:
        return None
    loaded = _read_utf8_strict(hdr_path)
    if loaded is None:
        return None
    old_text, digest = loaded
    if start_sym in old_text:
        return None
    # Never patch pure wrapper headers that forward to an ``*Int.h`` / generated file.
    if re.search(r'^\s*#\s*include\s*"[^"]*MemMap[^"]*Int\.h"', old_text, re.M):
        return None
    dialect = _detect_dialect(old_text)
    if dialect is None:
        return None

    lines = old_text.splitlines(keepends=True)
    # Require a UNIQUE #if/#elif chain belonging to the same macro prefix and without #else.
    prefix_re = re.compile(rf"\b{re.escape(macro_prefix)}_START_SEC_\w+")
    matching_ends = []
    stack = []  # [opening_line, has_else, matches_prefix]
    for i, ln in enumerate(lines):
        dm = _DIRECTIVE_RE.match(ln)
        if not dm:
            continue
        k = dm.group(1)
        if k in ("if", "ifdef", "ifndef"):
            stack.append([i, False, bool(prefix_re.search(ln))])
        elif k == "elif" and stack:
            if prefix_re.search(ln):
                stack[-1][2] = True
        elif k == "else" and stack:
            stack[-1][1] = True
        elif k == "endif" and stack:
            _, has_else, matches_prefix = stack.pop()
            if matches_prefix and not has_else:
                matching_ends.append(i)
    if len(matching_ends) != 1:
        return None
    insert_at = matching_ends[0]
    kind, sec = section_info
    eol = "\r\n" if lines and lines[insert_at].endswith("\r\n") else "\n"
    if dialect == "clang":
        open_stmt = f'# pragma clang section {kind} = "{sec}"{eol}'
        close_stmt = f'# pragma clang section {kind} = ""{eol}'
    else:
        macro_kind = kind.upper()
        open_stmt = f'  MEMMAP_START_{macro_kind}("{sec}"){eol}'
        close_stmt = f"  MEMMAP_STOP_{macro_kind}(){eol}"
    block = (
        f"#elif defined({start_sym}){eol}"
        f"{open_stmt}"
        f"# undef {start_sym}{eol}"
        f"# undef MEMMAP_ERROR{eol}"
        f"#elif defined({stop_sym}){eol}"
        f"{close_stmt}"
        f"# undef {stop_sym}{eol}"
        f"# undef MEMMAP_ERROR{eol}"
    )
    new_text = "".join(lines[:insert_at] + [block] + lines[insert_at:])
    return QuickFix(
        title=f"补充 {start_sym} 映射",
        path=hdr_path,
        description=f"在 {hdr_path.name} 中 {macro_prefix}_START_SEC_* 分支链末尾补充 {start_sym} / {stop_sym}（默认 {sec}）",
        preview_diff=_make_diff(hdr_path, old_text, new_text),
        new_text=new_text,
        warning="插入的是默认段名（请按目标架构需要核对目标段）。",
        expected_sha256=digest,
    )


def build_quickfix(finding: Finding, base: Optional[Path] = None) -> Optional[QuickFix]:
    """Compute a safe ``QuickFix`` preview for ``finding``, or ``None`` if unsupported."""
    if not finding.path:
        return None
    path = resolve_scan_dir(finding.path, base)
    if finding.category == USAGE and _MISSING_INCLUDE_RE.search(finding.text):
        return _fix_missing_include(finding, path, base)
    if finding.category == DUPLICATE:
        return _fix_duplicate_branch(finding, path)
    if finding.category == UNMAPPED and "找不到 " not in finding.text:
        return _fix_unmapped_handwritten_header(finding, base)
    return None


def quickfix_unavailable_reason(finding: Finding, base: Optional[Path] = None) -> str:
    """Explain why a finding has no automatic quick-fix."""
    path = resolve_scan_dir(finding.path, base) if finding.path else None
    if path is not None and _is_generated_path(path):
        return "文件位于生成/构建目录，已禁止直接自动修改（请改配置或模板后重新生成）"
    if finding.category == UNMAPPED and "找不到 " in finding.text:
        return "缺少对应的 MemMap 头文件，无法自动补分支（请先同步头文件目录或检查 #include）"
    if finding.category == UNMAPPED:
        return "目标头不可安全自动修改（可能位于生成目录、非 UTF-8、无唯一同模块条件链、或段名含核/缓存属性）"
    if finding.category == USAGE and _MISSING_INCLUDE_RE.search(finding.text):
        return "未找到与当前宏前缀匹配的 MemMap 头文件，或文件非 UTF-8，请手工修改"
    if finding.category == DUPLICATE:
        return "重复分支行与预期宏不匹配或结构不完整，已拒绝自动删除"
    return "该类问题需在「配置」页签或链接脚本中调整，暂不支持直接改源码"


def apply_quickfix(fix: QuickFix) -> None:
    """Write the confirmed ``QuickFix`` contents to disk after hash verification."""
    if fix.expected_sha256:
        try:
            current_sha = hashlib.sha256(fix.path.read_bytes()).hexdigest()
        except OSError as exc:
            raise RuntimeError(f"无法读取目标文件：{fix.path}（{exc}）") from exc
        if current_sha != fix.expected_sha256:
            raise RuntimeError(f"文件 {fix.path.name} 在预览后已被修改，已取消写入，请重新扫描后再试")
    fix.path.write_text(fix.new_text, encoding="utf-8")
