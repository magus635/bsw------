"""Reusable ``<USERBLOCK>`` parser, incremental merger, and atomic writer.

Supports Vector-style C comment markers:
    /* ... <USERBLOCK Name> ... */
    ... user code preserved verbatim ...
    /* ... </USERBLOCK> ... */

Strictly rejects malformed, unclosed, nested, duplicate, or inline-comment
markers before writing anything to disk.
"""
from __future__ import annotations

import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

UNRECOGNIZED_USERBLOCKS_PLACEHOLDER = "/* __UNRECOGNIZED_USERBLOCKS__ */"

_USERBLOCK_OPEN_RE = re.compile(r"<USERBLOCK\s+([^>\n]+?)\s*>")
_USERBLOCK_CLOSE_RE = re.compile(r"</USERBLOCK>")
_USERBLOCK_ANY_MARKER_RE = re.compile(r"</?USERBLOCK(?:\s[^>\n]*)?>")
_C_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.DOTALL)
_PLACEHOLDER_LINE_RE = re.compile(
    rf"(?m)^[ \t]*{re.escape(UNRECOGNIZED_USERBLOCKS_PLACEHOLDER)}[ \t]*\n?"
)


class UserBlockMergeError(ValueError):
    """Raised when ``<USERBLOCK>`` markers are malformed or cannot be safely merged."""


@dataclass(frozen=True)
class UserBlockSpan:
    """Byte/character span of a single ``<USERBLOCK Name> ... </USERBLOCK>`` pair in LF text."""

    name: str
    comment_open_start: int
    open_end: int
    body_start: int
    body_end: int
    close_start: int
    close_end: int
    open_banner: str
    close_banner: str


@dataclass(frozen=True)
class UserBlockMergeResult:
    """Outcome of writing a ``<USERBLOCK>``-merged file."""

    path: Path
    created: bool
    written: bool
    unchanged: bool
    backup: Optional[Path]
    preserved_userblocks: Tuple[str, ...]
    unrecognized_userblocks: Tuple[str, ...]


def _normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def detect_eol(raw_text: str) -> str:
    """Return ``'\\r\\n'`` when CRLF dominates ``raw_text``, otherwise ``'\\n'``."""
    crlf = raw_text.count("\r\n")
    lf_only = raw_text.count("\n") - crlf
    return "\r\n" if crlf > 0 and crlf >= lf_only else "\n"


def parse_userblock_spans(text: str, *, source_label: str = "file") -> List[UserBlockSpan]:
    """Parse and validate all ``<USERBLOCK>`` spans in ``text`` (LF-normalized).

    Raises:
        UserBlockMergeError: if markers are unpaired, nested, duplicated,
            placed in a ``//`` comment, share one comment block, or appear
            outside a valid C block comment.
    """
    norm = _normalize_lf(text)
    tokens: List[Tuple[str, str, int, int]] = []
    for m in _C_COMMENT_RE.finditer(norm):
        comment = m.group(0)
        open_m = _USERBLOCK_OPEN_RE.search(comment)
        close_m = _USERBLOCK_CLOSE_RE.search(comment)
        if open_m and close_m:
            raise UserBlockMergeError(
                f"{source_label} 中的 USERBLOCK 起止标记位于同一注释块，已中止同步"
            )
        if open_m:
            if not comment.startswith("/*"):
                raise UserBlockMergeError(
                    f"{source_label}: USERBLOCK '{open_m.group(1).strip()}' 注释格式不完整，已中止同步"
                )
            tokens.append(("open", open_m.group(1).strip(), m.start(), m.end()))
        elif close_m:
            if not comment.startswith("/*"):
                raise UserBlockMergeError(
                    f"{source_label}: USERBLOCK 结束标记注释格式不完整，已中止同步"
                )
            tokens.append(("close", "", m.start(), m.end()))

    raw_marker_count = len(_USERBLOCK_ANY_MARKER_RE.findall(norm))
    if raw_marker_count != len(tokens):
        raise UserBlockMergeError(
            f"{source_label} 中的 USERBLOCK 标记未正确闭合，已中止同步以保护用户代码"
        )

    spans: List[UserBlockSpan] = []
    seen_names = set()
    active: Optional[Tuple[str, int, int, int]] = None

    for kind, name, start, end in tokens:
        if kind == "open":
            if active is not None:
                raise UserBlockMergeError(
                    f"{source_label}: USERBLOCK '{active[0]}' 缺少结束标记 </USERBLOCK>，已中止同步"
                )
            if name in seen_names:
                raise UserBlockMergeError(
                    f"{source_label}: USERBLOCK '{name}' 存在重复定义，已中止同步"
                )
            seen_names.add(name)
            body_start = end + 1 if end < len(norm) and norm[end] == "\n" else end
            active = (name, start, end, body_start)
        else:
            if active is None:
                raise UserBlockMergeError(
                    f"{source_label}: 存在孤立的 </USERBLOCK> 结束标记，已中止同步以保护用户代码"
                )
            open_name, open_start, open_end, body_start = active
            spans.append(
                UserBlockSpan(
                    name=open_name,
                    comment_open_start=open_start,
                    open_end=open_end,
                    body_start=body_start,
                    body_end=start,
                    close_start=start,
                    close_end=end,
                    open_banner=norm[open_start:open_end],
                    close_banner=norm[start:end],
                )
            )
            active = None

    if active is not None:
        raise UserBlockMergeError(
            f"{source_label}: USERBLOCK '{active[0]}' 未闭合，已中止同步以保护用户代码"
        )

    return spans


def parse_userblocks(text: str, *, source_label: str = "file") -> Dict[str, str]:
    """Extract verbatim contents inside ``<USERBLOCK Name> ... </USERBLOCK>`` markers."""
    norm = _normalize_lf(text)
    return {
        span.name: norm[span.body_start : span.body_end]
        for span in parse_userblock_spans(norm, source_label=source_label)
    }


def _strip_placeholder(text: str) -> str:
    return _PLACEHOLDER_LINE_RE.sub("", text)


def _format_unrecognized_section(spans: List[UserBlockSpan], existing_norm: str) -> str:
    parts: List[str] = [
        "#if 0 /* Unrecognized USERBLOCKs preserved from previous file */"
    ]
    for span in spans:
        body = existing_norm[span.body_start : span.body_end]
        parts.append(span.open_banner)
        if body:
            parts.append(body[:-1] if body.endswith("\n") else body)
        parts.append(span.close_banner)
    parts.append("#endif\n")
    return "\n".join(parts)


def merge_userblocks(
    rendered_text: str,
    existing_text: Optional[str],
    *,
    source_label: str = "file",
) -> Tuple[str, Tuple[str, ...], Tuple[str, ...]]:
    """Merge ``existing_text``'s ``<USERBLOCK>`` bodies into ``rendered_text`` (LF output).

    Returns:
        ``(merged_lf_text, preserved_userblock_names, unrecognized_userblock_names)``
    """
    rendered_norm = _normalize_lf(rendered_text)
    rendered_spans = parse_userblock_spans(
        rendered_norm, source_label=f"template:{source_label}"
    )

    if existing_text is None:
        return _strip_placeholder(rendered_norm), (), ()

    existing_norm = _normalize_lf(existing_text)
    existing_spans = parse_userblock_spans(existing_norm, source_label=source_label)
    existing_by_name = {span.name: span for span in existing_spans}
    rendered_names = {span.name for span in rendered_spans}

    chunks: List[str] = []
    cursor = 0
    preserved_names: List[str] = []
    for span in rendered_spans:
        chunks.append(rendered_norm[cursor : span.body_start])
        old_span = existing_by_name.get(span.name)
        if old_span is not None:
            chunks.append(existing_norm[old_span.body_start : old_span.body_end])
            preserved_names.append(span.name)
        else:
            chunks.append(rendered_norm[span.body_start : span.body_end])
        cursor = span.body_end
    chunks.append(rendered_norm[cursor:])
    merged = "".join(chunks)

    unrecognized_spans = [
        span
        for span in existing_spans
        if span.name not in rendered_names
        and existing_norm[span.body_start : span.body_end].strip()
    ]
    unrecognized_names = tuple(span.name for span in unrecognized_spans)

    if unrecognized_spans:
        section = _format_unrecognized_section(unrecognized_spans, existing_norm)
        if _PLACEHOLDER_LINE_RE.search(merged):
            merged = _PLACEHOLDER_LINE_RE.sub(lambda _m: section, merged, count=1)
        else:
            sep = "" if (not merged or merged.endswith("\n")) else "\n"
            merged = f"{merged}{sep}\n{section}"
    else:
        merged = _strip_placeholder(merged)

    return merged, tuple(sorted(preserved_names)), unrecognized_names


def _read_existing_file(path: Path) -> Tuple[str, str]:
    raw_bytes = path.read_bytes()
    try:
        raw_text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raw_text = raw_bytes.decode("utf-8", errors="replace")
    return raw_text, detect_eol(raw_text)


def write_merged_userblock_file(
    path: Path,
    rendered_text: str,
    *,
    create_backup: bool = True,
    default_eol: str = "\n",
) -> UserBlockMergeResult:
    """Create or incrementally merge ``path`` atomically while preserving ``<USERBLOCK>``s."""
    target = Path(path)
    existed = target.is_file()
    existing_raw: Optional[str] = None
    target_eol = default_eol

    if existed:
        existing_raw, target_eol = _read_existing_file(target)

    merged_lf, preserved, unrecognized = merge_userblocks(
        rendered_text, existing_raw, source_label=target.name
    )
    final_text = merged_lf.replace("\n", target_eol) if target_eol != "\n" else merged_lf

    if existed and existing_raw == final_text:
        return UserBlockMergeResult(
            path=target,
            created=False,
            written=False,
            unchanged=True,
            backup=None,
            preserved_userblocks=preserved,
            unrecognized_userblocks=unrecognized,
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    backup: Optional[Path] = None
    tmp_path: Optional[str] = None
    try:
        fd, tmp_path = tempfile.mkstemp(
            dir=target.parent, prefix=target.name + ".", suffix=".tmp"
        )
        with os.fdopen(fd, "wb") as handle:
            handle.write(final_text.encode("utf-8"))
        if existed and create_backup:
            backup = target.with_name(target.name + ".bak")
            shutil.copy2(target, backup)
        os.replace(tmp_path, target)
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

    return UserBlockMergeResult(
        path=target,
        created=not existed,
        written=True,
        unchanged=False,
        backup=backup,
        preserved_userblocks=preserved,
        unrecognized_userblocks=unrecognized,
    )
