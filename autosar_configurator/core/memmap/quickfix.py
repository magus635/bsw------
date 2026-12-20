"""
Safe, preview-first quick-fix builders for Memory Map diagnostic findings.

Every fix returns a ``QuickFix`` containing the exact unified diff and the
proposed file text.  Nothing is written to disk until ``apply_quickfix()`` is
called after explicit user confirmation.
"""
import difflib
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
_DIRECTIVE_RE = re.compile(r"^\s*#\s*(ifdef|ifndef|if|elif|else|endif)\b")


@dataclass(frozen=True)
class QuickFix:
    """A single confirmed-before-write file edit."""
    title: str
    path: Path
    description: str
    preview_diff: str
    new_text: str
    warning: str = ""


def _is_generated_path(path: Path) -> bool:
    norm = str(path).replace("\\", "/").lower()
    return "/gen/" in norm or "/generatecode/" in norm


def _make_diff(path: Path, old_text: str, new_text: str) -> str:
    return "".join(difflib.unified_diff(
        old_text.splitlines(keepends=True),
        new_text.splitlines(keepends=True),
        fromfile=f"a/{path.name}",
        tofile=f"b/{path.name}",
    ))


def _infer_header_name(text: str, macro_prefix: str) -> str:
    """Prefer an existing MemMap ``#include`` in the same file, else derive from prefix."""
    for line in text.splitlines():
        m = _INCLUDE_RE.match(line)
        if m:
            return m.group(1)
    parts = [p if any(ch.isdigit() for ch in p) else p.capitalize() for p in macro_prefix.split("_") if p]
    return "_".join(parts) + "_MemMap.h" if parts else "MemMap.h"


def _infer_section(macro_name: str) -> Tuple[str, str]:
    suffix = macro_name.split("_START_SEC_", 1)[-1].upper()
    if "CODE" in suffix:
        return "text", ".text"
    if "CONST" in suffix or "CONFIG_DATA" in suffix or "CALIB" in suffix:
        return "rodata", ".rodata"
    if "NOINIT" in suffix or "NO_INIT" in suffix or "CLEARED" in suffix or "ZERO_INIT" in suffix:
        return "bss", ".bss"
    return "data", ".data"


def _fix_missing_include(finding: Finding, path: Path) -> Optional[QuickFix]:
    if _is_generated_path(path):
        return None
    if not path.is_file() or finding.line <= 0:
        return None
    old_text = path.read_text(encoding="utf-8", errors="replace")
    lines = old_text.splitlines(keepends=True)
    idx = finding.line - 1
    if idx < 0 or idx >= len(lines):
        return None
    m = _DEFINE_SEC_RE.match(lines[idx])
    if not m:
        return None
    indent, prefix, which, rest = m.group(1), m.group(2), m.group(3), m.group(4)
    eol = "\r\n" if lines[idx].endswith("\r\n") else "\n"
    header = _infer_header_name(old_text, prefix)
    insert_line = f'{indent}#include "{header}"{eol}'
    # Avoid duplicating if already present on the next line
    if idx + 1 < len(lines) and header.lower() in lines[idx + 1].lower():
        return None
    new_lines = lines[:idx + 1] + [insert_line] + lines[idx + 1:]
    new_text = "".join(new_lines)
    return QuickFix(
        title=f"补齐 #include \"{header}\"",
        path=path,
        description=f"在 {path.name} 第 {finding.line} 行（{prefix}_{which}_SEC_{rest}）后插入 #include \"{header}\"",
        preview_diff=_make_diff(path, old_text, new_text),
        new_text=new_text,
    )


def _fix_duplicate_branch(finding: Finding, path: Path) -> Optional[QuickFix]:
    if _is_generated_path(path) or not path.is_file() or finding.line <= 0:
        return None
    old_text = path.read_text(encoding="utf-8", errors="replace")
    lines = old_text.splitlines(keepends=True)
    start = finding.line - 1
    if start < 0 or start >= len(lines):
        return None
    dm = _DIRECTIVE_RE.match(lines[start])
    if not dm or dm.group(1) not in ("elif", "if", "ifdef"):
        return None
    depth = 0
    end = start + 1
    while end < len(lines):
        m = _DIRECTIVE_RE.match(lines[end])
        if m:
            kind = m.group(1)
            if kind in ("if", "ifdef", "ifndef"):
                depth += 1
            elif kind == "endif":
                if depth == 0:
                    break
                depth -= 1
            elif kind in ("elif", "else") and depth == 0:
                break
        end += 1
    if dm.group(1) == "if":
        return None
    new_text = "".join(lines[:start] + lines[end:])
    if new_text == old_text:
        return None
    return QuickFix(
        title="删除重复条件分支",
        path=path,
        description=f"删除 {path.name} 第 {finding.line}–{end} 行的重复 #elif 分支",
        preview_diff=_make_diff(path, old_text, new_text),
        new_text=new_text,
    )


def _fix_unmapped_handwritten_header(finding: Finding, base: Optional[Path]) -> Optional[QuickFix]:
    m = _UNMAPPED_RE.match(finding.text.strip())
    if not m:
        return None
    start_sym, header_name = m.group(1), m.group(2)
    stop_sym = start_sym.replace("_START_SEC_", "_STOP_SEC_", 1)
    # Locate the header next to the source file or under common integration dirs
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
    old_text = hdr_path.read_text(encoding="utf-8", errors="replace")
    if start_sym in old_text:
        return None
    lines = old_text.splitlines(keepends=True)
    # Insert right before the last #endif in the file
    last_endif = max((i for i, ln in enumerate(lines) if re.match(r"^\s*#\s*endif\b", ln)), default=-1)
    if last_endif < 0:
        return None
    kind, sec = _infer_section(start_sym)
    eol = "\r\n" if lines and lines[last_endif].endswith("\r\n") else "\n"
    block = (
        f"#elif defined({start_sym}){eol}"
        f'# pragma clang section {kind} = "{sec}"{eol}'
        f"# undef {start_sym}{eol}"
        f"# undef MEMMAP_ERROR{eol}"
        f"#elif defined({stop_sym}){eol}"
        f'# pragma clang section {kind} = ""{eol}'
        f"# undef {stop_sym}{eol}"
        f"# undef MEMMAP_ERROR{eol}"
    )
    new_text = "".join(lines[:last_endif] + [block] + lines[last_endif:])
    return QuickFix(
        title=f"补充 {start_sym} 映射",
        path=hdr_path,
        description=f"在 {hdr_path.name} 末尾 #endif 前补充 {start_sym} / {stop_sym} 分支（默认 {sec}）",
        preview_diff=_make_diff(hdr_path, old_text, new_text),
        new_text=new_text,
        warning="插入的是默认段名（请按目标架构需要核对 #pragma clang section 目标段）。",
    )


def build_quickfix(finding: Finding, base: Optional[Path] = None) -> Optional[QuickFix]:
    """Compute a safe ``QuickFix`` preview for ``finding``, or ``None`` if unsupported."""
    if not finding.path:
        return None
    path = resolve_scan_dir(finding.path, base)
    if finding.category == USAGE and _MISSING_INCLUDE_RE.search(finding.text):
        return _fix_missing_include(finding, path)
    if finding.category == DUPLICATE:
        return _fix_duplicate_branch(finding, path)
    if finding.category == UNMAPPED and "找不到 " not in finding.text:
        return _fix_unmapped_handwritten_header(finding, base)
    return None


def quickfix_unavailable_reason(finding: Finding, base: Optional[Path] = None) -> str:
    """Explain why a finding has no automatic quick-fix."""
    path = resolve_scan_dir(finding.path, base) if finding.path else None
    if path is not None and _is_generated_path(path):
        return "文件位于 gen/ 生成目录，已禁止直接自动修改（请改配置或模板后重新生成）"
    if finding.category == UNMAPPED and "找不到 " in finding.text:
        return "缺少对应的 MemMap 头文件，无法自动补分支（请先同步头文件目录或检查 #include）"
    if finding.category == UNMAPPED:
        return "目标 MemMap 头文件不在可写手写目录中（如位于 gen/），请改模板或手工修改"
    if finding.category in (USAGE, DUPLICATE):
        return "当前写法暂不支持安全自动修改，请双击打开文件按提示修改"
    return "该类问题需在「配置」页签或链接脚本中调整，暂不支持直接改源码"


def apply_quickfix(fix: QuickFix) -> None:
    """Write the confirmed ``QuickFix`` contents to disk."""
    fix.path.write_text(fix.new_text, encoding="utf-8")
