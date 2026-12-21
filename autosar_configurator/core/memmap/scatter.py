"""
ADS (armlink) scatter files

Reads what the memory map check needs from a ``.scat`` file: the ``#define``
values, the execution regions with their base address, and the input section
selectors of each region.  Base expressions are resolved only when all terms
needed for the address are known.  Region-relative expressions such as
``ImageLimit(X)`` use the parsed execution-region size.  Preprocessor
conditions (``#if``) are not evaluated.
"""
import fnmatch
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

_DEFINE = re.compile(r"^\s*#\s*define\s+(\w+)\s+(.+?)\s*$")
_NUMBER = re.compile(r"^(0[xX][0-9A-Fa-f]+|\d+)[uUlL]*$")
_SIGNED_NUMBER = re.compile(r"^-?(0[xX][0-9A-Fa-f]+|\d+)[uUlL]*$")
_TERM = re.compile(r"0[xX][0-9A-Fa-f]+|\d+|[A-Za-z_]\w*")
_FOLLOWS = re.compile(r"\bImage(?:Limit|Base)\s*\(\s*(\w+)\s*\)")
_SELECTOR = re.compile(r"([^\s(){}]+)\s*\(([^()]*)\)")
_FUNCTIONS = {"AlignExpr", "ImageLimit", "ImageBase", "ImageLength", "LoadLimit", "LoadBase"}

ALL_FILES = {"*", "*.o", "*.obj", "*.*"}

# input section attributes that take sections of each kind (D5)
KIND_ATTRIBUTES = {
    "TEXT": ("+RO-CODE", "+RO", "+CODE", "+TEXT", "+XO"),
    "RODATA": ("+RO-DATA", "+RO", "+CONST"),
    "DATA": ("+RW-DATA", "+RW", "+DATA"),
    "BSS": ("+BSS", "+ZI"),
}


@dataclass(frozen=True)
class Selector:
    files: str                  # file pattern, or .ANY
    names: Tuple[str, ...]      # section name patterns (.name, may hold * and ?)
    attributes: Tuple[str, ...]  # +RO-CODE, +BSS, ... (upper case)
    line: int

    @property
    def is_any(self) -> bool:
        return self.files.upper() == ".ANY"

    @property
    def all_files(self) -> bool:
        return self.is_any or self.files in ALL_FILES

    def text(self) -> str:
        return f"{self.files}({', '.join(self.names + self.attributes)})"


@dataclass
class ExecRegion:
    name: str
    base: str                   # the base address expression as written
    line: int
    load_region: str
    selectors: List[Selector] = field(default_factory=list)
    address: Optional[int] = None       # resolved base (or max_size estimate), None when unknown
    follows: Optional[str] = None       # region whose limit or base it is placed at
    size: Optional[int] = None          # parsed execution-region max size, when numeric
    follows_limit: bool = False         # follows an ImageLimit expression
    address_is_estimate: bool = False   # True when address used header max_size for ImageLimit/ImageLength

    @property
    def exact_address(self) -> Optional[int]:
        """Exact pre-link base address, or None if unknown or only estimated via max_size."""
        return None if self.address_is_estimate else self.address


@dataclass
class ScatterFile:
    path: str
    defines: Dict[str, str] = field(default_factory=dict)
    regions: List[ExecRegion] = field(default_factory=list)

    def region(self, name: str) -> Optional[ExecRegion]:
        return next((r for r in self.regions if r.name == name), None)


def _strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    lines = []
    for line in text.split("\n"):
        if line.lstrip().startswith("#"):
            lines.append(line)      # #define / #! / #if: kept for the define table
            continue
        line = re.sub(r"//.*$", "", line)
        lines.append(line.split(";", 1)[0])
    return "\n".join(lines)


def _split_header(header: str) -> Tuple[str, str]:
    """(name, base expression) of a region header ``NAME base [attributes] [size]``.

    The expression ends at the first space outside parentheses, unless a ``+`` sits
    next to that space: ``RAM + OFFSET`` and ``RAM +0x10`` are one expression.
    """
    header = header.strip()
    m = re.match(r"(\S+)\s+", header)
    if not m:
        return header, ""
    rest = header[m.end():]
    depth = 0
    for index, char in enumerate(rest):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char.isspace() and depth == 0:
            before = rest[:index].rstrip()
            after = rest[index:].lstrip()
            if before.endswith("+") or after.startswith("+"):
                continue
            return m.group(1), rest[:index]
    return m.group(1), rest


def _header_size(header: str, name: str, base: str) -> Optional[int]:
    """Return the numeric execution-region size from a scatter header when known.

    The scatter grammar has many optional attributes.  This deliberately only
    accepts an unambiguous numeric size and leaves expressions unresolved.
    """
    rest = header.strip()[len(name):].lstrip()
    if base and rest.startswith(base):
        rest = rest[len(base):]
    skip_next = False
    size = None
    for word in rest.split():
        word = word.rstrip(",")
        upper = word.upper()
        if skip_next:
            skip_next = False
            continue
        if upper in {"ALIGN", "ALIGNALL", "FILL", "PADVALUE", "SORTTYPE"}:
            skip_next = True
            continue
        if _SIGNED_NUMBER.fullmatch(word):
            size = abs(int(word.rstrip("uUlL"), 0))
    return size


_BARE_SECTION = re.compile(r"^[A-Za-z_][A-Za-z0-9_.$]*$")


def _selectors(body: str, first_line: int) -> List[Selector]:
    found = []
    for m in _SELECTOR.finditer(body):
        names, attributes = [], []
        for item in re.split(r"[,\s]+", m.group(2)):
            if not item:
                continue
            if item.startswith("+"):
                if item.upper() not in ("+FIRST", "+LAST"):
                    attributes.append(item.upper())
            elif item.startswith(".") or "*" in item or "?" in item or _BARE_SECTION.fullmatch(item):
                names.append(item)
        line = first_line + body.count("\n", 0, m.start())
        found.append(Selector(m.group(1), tuple(names), tuple(attributes), line))
    return found


def parse_scatter(text: str, path: str) -> ScatterFile:
    result = ScatterFile(path)
    for line in text.split("\n"):
        m = _DEFINE.match(line)
        if m:
            result.defines[m.group(1)] = m.group(2)
    body = "\n".join("" if line.lstrip().startswith("#") else line
                     for line in _strip_comments(text).split("\n"))

    depth, mark, load_region = 0, 0, ""
    region: Optional[ExecRegion] = None
    for index, char in enumerate(body):
        if char == "{":
            header = body[mark:index]
            line = body.count("\n", 0, mark + len(header) - len(header.lstrip())) + 1
            name, base = _split_header(header)
            if depth == 0:
                load_region = name
            elif depth == 1:
                region = ExecRegion(name, base, line, load_region,
                                    size=_header_size(header, name, base))
                result.regions.append(region)
            depth += 1
            mark = index + 1
        elif char == "}":
            if depth == 2 and region is not None:
                region.selectors = _selectors(body[mark:index], body.count("\n", 0, mark) + 1)
                region = None
            depth = max(depth - 1, 0)
            mark = index + 1
    _resolve_addresses(result)
    return result


def _define_value(defines: Dict[str, str], name: str, seen=()) -> Optional[int]:
    value = defines.get(name)
    if value is None or name in seen:
        return None
    term = _TERM.search(value)
    if term is None:
        return None
    if _NUMBER.match(term.group(0)):
        return int(term.group(0), 0)
    return _define_value(defines, term.group(0), seen + (name,))


def _term_value(scatter: ScatterFile, term: str) -> Optional[int]:
    return int(term, 0) if _NUMBER.match(term) else _define_value(scatter.defines, term)


def _base_terms(expr: str) -> Optional[List[str]]:
    """The simple terms used to recognize relative ``+offset`` expressions.

    Complete address evaluation is handled by ``_expression_value`` below.
    Region-relative functions terminate this lightweight classification list.
    """
    inner = expr.strip()
    while True:
        m = re.match(r"^AlignExpr\s*\((.*)\)\s*$", inner, re.S)
        if not m:
            break
        args, depth, start = [], 0, 0
        for index, char in enumerate(m.group(1)):
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
            elif char == "," and depth == 0:
                args.append(m.group(1)[start:index])
                start = index + 1
        args.append(m.group(1)[start:])
        inner = args[0].strip()
    terms = []
    for part in re.split(r"\+", inner):
        part = part.strip()
        if not part:
            terms.append("")            # a leading "+" : relative to the previous region
            continue
        if re.match(r"^(ImageLimit|ImageBase|ImageLength|LoadLimit|LoadBase)\b", part):
            break
        terms.append(part)
    return terms


def _function_arguments(expr: str, function: str) -> Optional[Tuple[str, ...]]:
    match = re.match(rf"^{function}\s*\((.*)\)\s*$", expr.strip(), re.S)
    if not match:
        return None
    arguments, depth, start = [], 0, 0
    inner = match.group(1)
    for index, char in enumerate(inner):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "," and depth == 0:
            arguments.append(inner[start:index].strip())
            start = index + 1
    arguments.append(inner[start:].strip())
    return tuple(arguments)


def _plus_terms(expr: str) -> List[str]:
    terms, depth, start = [], 0, 0
    for index, char in enumerate(expr):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "+" and depth == 0:
            terms.append(expr[start:index].strip())
            start = index + 1
    terms.append(expr[start:].strip())
    return terms


def _expression_value(scatter: ScatterFile, expr: str) -> Tuple[Optional[int], bool]:
    """Evaluate the address subset that can be known before linking.

    Returns ``(value, is_estimate)`` where ``is_estimate`` is True when the result
    relied on a scatter header's ``max_size`` for ``ImageLength`` or ``ImageLimit``.
    Unknown region-relative terms make the complete expression ``(None, False)``.
    """
    expr = expr.strip()
    align_args = _function_arguments(expr, "AlignExpr")
    if align_args and len(align_args) >= 2:
        value, est_v = _expression_value(scatter, align_args[0])
        alignment, est_a = _expression_value(scatter, align_args[1])
        if value is None or alignment is None or alignment <= 0:
            return None, False
        return (value + alignment - 1) // alignment * alignment, est_v or est_a

    for function in ("ImageLimit", "ImageBase", "ImageLength", "LoadLimit", "LoadBase"):
        arguments = _function_arguments(expr, function)
        if arguments is None or not arguments:
            continue
        target = scatter.region(arguments[0])
        if function.startswith("Load") or target is None:
            return None, False
        if function == "ImageBase":
            return target.address, target.address_is_estimate
        if function == "ImageLength":
            if target.size is None:
                return None, False
            return target.size, True
        if function == "ImageLimit":
            if target.address is None or target.size is None:
                return None, False
            return target.address + target.size, True

    terms = _plus_terms(expr)
    if len(terms) > 1 or terms[0] != expr:
        results = [_expression_value(scatter, term) for term in terms]
        if all(value is not None for value, _ in results):
            return sum(value for value, _ in results if value is not None), any(est for _, est in results)
        return None, False
    return _term_value(scatter, expr), False


def _resolve_addresses(scatter: ScatterFile):
    previous: Optional[ExecRegion] = None
    for region in scatter.regions:
        expr = region.base.strip()
        follows = _FOLLOWS.search(expr)
        terms = _base_terms(expr)
        if follows:
            region.follows = follows.group(1)
            region.follows_limit = "ImageLimit" in follows.group(0)
            region.address, region.address_is_estimate = _expression_value(scatter, expr)
        elif terms and terms[0] == "":
            # "+offset" (also "AlignExpr(+0, 8)"): after the previous region of the same load region
            if previous is not None and previous.load_region == region.load_region:
                region.follows = previous.name
        elif terms:
            region.address, region.address_is_estimate = _expression_value(scatter, expr)
        previous = region

    # Fixed-point pass for forward ImageBase/ImageLimit references
    for _ in range(len(scatter.regions)):
        changed = False
        for region in scatter.regions:
            if region.address is not None or not region.follows:
                continue
            val, est = _expression_value(scatter, region.base.strip())
            if val is not None:
                region.address, region.address_is_estimate = val, est
                changed = True
        if not changed:
            break

    def address_of(region: ExecRegion, seen=()) -> Tuple[Optional[int], bool]:
        if (region.address is not None or region.follows is None
                or region.follows_limit or region.name in seen):
            return region.address, region.address_is_estimate
        target = scatter.region(region.follows)
        if target is None:
            return None, False
        return address_of(target, seen + (region.name,))

    for region in scatter.regions:
        region.address, region.address_is_estimate = address_of(region)


# --- placement -----------------------------------------------------------------

@dataclass(frozen=True)
class Placement:
    region: ExecRegion
    selector: Selector
    explicit: bool              # selected by name, not only by attribute or .ANY
    match_kind: str = "attribute"  # exact | wildcard | attribute | any


def _name_matches(pattern: str, name: str) -> bool:
    return fnmatch.fnmatchcase(name.lower(), pattern.lower())


def placements(scatter: ScatterFile, output: str, kind: str) -> List[Placement]:
    """Where output section ``output`` of ``kind`` goes: the regions selecting it by
    name, else those taking it by attribute (``*(+BSS)``), else ``.ANY``."""
    exact, wildcard, by_attribute, by_any = [], [], [], []
    accepted = KIND_ATTRIBUTES.get(kind, ())
    for region in scatter.regions:
        for selector in region.selectors:
            # A file-qualified selector such as ``foo.o(.text)`` cannot establish
            # a placement for this output section without an object-file argument.
            # Keep it out of the global inference path instead of treating it as
            # a selector for every object containing ``.text``.
            matched = [p for p in selector.names if _name_matches(p, output)]
            if selector.all_files and matched:
                is_exact = any(not any(ch in p for ch in "*?[") for p in matched)
                bucket = exact if is_exact else wildcard
                bucket.append(Placement(region, selector, True,
                                        "exact" if is_exact else "wildcard"))
            elif not selector.names and selector.all_files:
                takes = (not selector.attributes if selector.is_any else False) or any(
                    a in accepted for a in selector.attributes)
                if takes:
                    (by_any if selector.is_any else by_attribute).append(
                        Placement(region, selector, False,
                                  "any" if selector.is_any else "attribute"))
    return exact or wildcard or by_attribute or by_any
