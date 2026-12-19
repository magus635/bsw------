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
    address: Optional[int] = None       # resolved base, None when unknown
    follows: Optional[str] = None       # region whose limit or base it is placed at
    size: Optional[int] = None          # parsed execution-region size, when numeric
    follows_limit: bool = False         # follows an ImageLimit expression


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


def _selectors(body: str, first_line: int) -> List[Selector]:
    found = []
    for m in _SELECTOR.finditer(body):
        names, attributes = [], []
        for item in re.split(r"[,\s]+", m.group(2)):
            if item.startswith("+"):
                if item.upper() not in ("+FIRST", "+LAST"):
                    attributes.append(item.upper())
            elif item.startswith(".") or "*" in item or "?" in item:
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


def _expression_value(scatter: ScatterFile, expr: str) -> Optional[int]:
    """Evaluate the address subset that can be known before linking.

    Unknown region-relative terms make the complete expression unknown.  Using
    a partial base would make a physical-memory check appear more precise than
    the scatter file actually permits.
    """
    expr = expr.strip()
    align_args = _function_arguments(expr, "AlignExpr")
    if align_args and len(align_args) >= 2:
        value = _expression_value(scatter, align_args[0])
        alignment = _expression_value(scatter, align_args[1])
        if value is None or alignment is None or alignment <= 0:
            return None
        return (value + alignment - 1) // alignment * alignment

    for function in ("ImageLimit", "ImageBase", "ImageLength", "LoadLimit", "LoadBase"):
        arguments = _function_arguments(expr, function)
        if arguments is None or not arguments:
            continue
        target = scatter.region(arguments[0])
        if function.startswith("Load") or target is None:
            return None
        if function == "ImageBase":
            return target.address
        if function == "ImageLength":
            return target.size
        if function == "ImageLimit":
            if target.address is None or target.size is None:
                return None
            return target.address + target.size

    terms = _plus_terms(expr)
    if len(terms) > 1 or terms[0] != expr:
        values = [_expression_value(scatter, term) for term in terms]
        return sum(values) if all(value is not None for value in values) else None
    return _term_value(scatter, expr)


def _resolve_addresses(scatter: ScatterFile):
    previous: Optional[ExecRegion] = None
    for region in scatter.regions:
        expr = region.base.strip()
        follows = _FOLLOWS.search(expr)
        terms = _base_terms(expr)
        if follows:
            region.follows = follows.group(1)
            region.follows_limit = "ImageLimit" in follows.group(0)
            region.address = _expression_value(scatter, expr)
        elif terms and terms[0] == "":
            # "+offset" (also "AlignExpr(+0, 8)"): after the previous region of the same load region
            if previous is not None and previous.load_region == region.load_region:
                region.follows = previous.name
        elif terms:
            region.address = _expression_value(scatter, expr)
        previous = region

    def address_of(region: ExecRegion, seen=()) -> Optional[int]:
        if (region.address is not None or region.follows is None
                or region.follows_limit or region.name in seen):
            return region.address
        target = scatter.region(region.follows)
        return address_of(target, seen + (region.name,)) if target is not None else None

    for region in scatter.regions:
        region.address = address_of(region)


# --- placement -----------------------------------------------------------------

@dataclass(frozen=True)
class Placement:
    region: ExecRegion
    selector: Selector
    explicit: bool              # selected by name, not only by attribute or .ANY


def _name_matches(pattern: str, name: str) -> bool:
    return fnmatch.fnmatchcase(name.lower(), pattern.lower())


def placements(scatter: ScatterFile, output: str, kind: str) -> List[Placement]:
    """Where output section ``output`` of ``kind`` goes: the regions selecting it by
    name, else those taking it by attribute (``*(+BSS)``), else ``.ANY``."""
    explicit, by_attribute, by_any = [], [], []
    accepted = KIND_ATTRIBUTES.get(kind, ())
    for region in scatter.regions:
        for selector in region.selectors:
            # A file-qualified selector such as ``foo.o(.text)`` cannot establish
            # a placement for this output section without an object-file argument.
            # Keep it out of the global inference path instead of treating it as
            # a selector for every object containing ``.text``.
            if selector.all_files and any(_name_matches(p, output) for p in selector.names):
                explicit.append(Placement(region, selector, True))
            elif not selector.names and selector.all_files:
                takes = (not selector.attributes if selector.is_any else False) or any(
                    a in accepted for a in selector.attributes)
                if takes:
                    (by_any if selector.is_any else by_attribute).append(
                        Placement(region, selector, False))
    return explicit or by_attribute or by_any
