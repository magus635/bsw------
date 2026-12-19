"""
MemMap headers

Reads the section mapping of ``<Msn>_MemMap.h`` style headers: a branch
``#if defined <X>_START_SEC_<Y>`` or ``#elif defined <X>_START_SEC_<Y>`` followed by
``MEMMAP_START_TEXT|RODATA|DATA|BSS("<output section>")``.  Both the vendor's static
headers and generated ones (``Os_memmap.h``) use this form; the compiler-specific
pragma behind ``MEMMAP_START_*`` lives in ``Compiler.h`` and does not matter here.
"""
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from .pp import eval_condition
from .usage import Branch, _logical_lines, exclusive

KINDS = ("TEXT", "RODATA", "DATA", "BSS")

_DIRECTIVE = re.compile(r"^\s*#\s*(ifdef|ifndef|if|elif|else|endif)\b(.*)$")
_START_DEFINED = re.compile(r"^defined\s*\(?\s*(\w+_START_SEC_\w+)\s*\)?\s*$")
_MAPPING = re.compile(r'\bMEMMAP_START_(TEXT|RODATA|DATA|BSS)\s*\(\s*"([^"]+)"\s*\)')
_CLANG_PRAGMA = re.compile(r'^\s*#\s*pragma\s+clang\s+section\s+(text|rodata|data|bss)\s*=\s*"([^"]+)"')


@dataclass(frozen=True)
class SectionMapping:
    name: str            # <X>_START_SEC_<Y>
    kind: str            # TEXT, RODATA, DATA or BSS
    output: str          # output section, e.g. .mcal_bss_asil_d_unspecified_core0
    path: str
    line: int


def parse_header(text: str, path: str,
                 defines: Optional[Dict[str, str]] = None) -> Tuple[List[SectionMapping], List[SectionMapping]]:
    """(mappings, repeated mappings) of one header, in file order.

    A section mapped in two branches of one ``#if``/``#elif`` chain (one per chip, say)
    is mapped once for each build, so it is not repeated; the same section mapped twice
    where both can be compiled is.

    When ``defines`` is provided, enclosing ``#if/#ifdef/#ifndef/#elif/#else`` branches
    that evaluate to False are skipped; ``#if defined X_START_SEC_Y`` section guards
    are always inspected.
    """
    mappings: List[SectionMapping] = []
    repeated: List[SectionMapping] = []
    seen: Dict[str, List[Branch]] = {}       # section -> the branches it is mapped in
    current = None          # (START name, line, #if depth of its branch)
    depth = 0
    chains = 0
    stack: List[List[int]] = []              # per open #if: [chain id, branch index]
    # per open #if: [parent_active, branch_active, any_taken, is_section_guard]
    cond_stack: List[List[Optional[bool]]] = []
    for number, line in _logical_lines(text):
        directive = _DIRECTIVE.match(line)
        kind = directive.group(1) if directive else None
        if kind in ("if", "ifdef", "ifndef"):
            depth += 1
            chains += 1
            stack.append([chains, 0])
            parent_ok = all(frame[1] is not False for frame in cond_stack)
            m_sec = _START_DEFINED.match(directive.group(2).strip()) if kind == "if" else None
            if m_sec:
                cond_stack.append([parent_ok, True, True, True])
                if parent_ok:
                    current = (m_sec.group(1), number, depth)
                continue
            ev = eval_condition(kind, directive.group(2), defines) if parent_ok else False
            branch_ok = False if not parent_ok else ev
            cond_stack.append([parent_ok, branch_ok, ev is True, False])
            continue
        elif kind in ("elif", "else") and stack:
            stack[-1][1] += 1
            if current is not None and depth == current[2]:
                current = None
            frame = cond_stack[-1]
            parent_ok = bool(frame[0])
            m_sec = _START_DEFINED.match(directive.group(2).strip()) if kind == "elif" else None
            if m_sec:
                frame[1], frame[2], frame[3] = True, True, True
                if parent_ok:
                    current = (m_sec.group(1), number, depth)
                continue
            if kind == "elif":
                if not parent_ok or frame[2] is True:
                    frame[1] = False
                else:
                    ev = eval_condition("elif", directive.group(2), defines)
                    frame[1] = ev
                    if ev is True:
                        frame[2] = True
            else:  # else
                if not parent_ok or frame[2] is True:
                    frame[1] = False
                else:
                    frame[1] = None if frame[1] is None else True
                    frame[2] = True
            frame[3] = False
            continue
        if kind == "endif":
            if current is not None and depth == current[2]:
                current = None
            depth = max(depth - 1, 0)
            if stack:
                stack.pop()
            if cond_stack:
                cond_stack.pop()
            continue
        if current is None or kind is not None:
            continue
        if any(frame[1] is False for frame in cond_stack):
            continue
        m = _MAPPING.search(line)
        if m:
            sec_kind, sec_out = m.group(1), m.group(2)
        else:
            m2 = _CLANG_PRAGMA.search(line)
            if not m2:
                continue
            sec_kind, sec_out = m2.group(1).upper(), m2.group(2)
        mapping = SectionMapping(current[0], sec_kind, sec_out, path, current[1])
        # The branch that selects the section (``#elif defined X_START_SEC_Y``) does not
        # count: two of those in one chain are alternatives only on paper, the second is
        # never taken.  What makes two mappings exclusive is an enclosing branch, e.g. one per chip.
        branch: Branch = tuple((c, b) for c, b in stack[:current[2] - 1])
        current = None
        earlier = seen.setdefault(mapping.name, [])
        if any(not exclusive(branch, other) for other in earlier):
            repeated.append(mapping)
        else:
            mappings.append(mapping)
        earlier.append(branch)
    return mappings, repeated
