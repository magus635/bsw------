"""
Lightweight C preprocessor condition evaluator for MemMap scanning.

Evaluates ``#ifdef``, ``#ifndef``, ``#if``, ``#elif`` expressions against an
optional user-supplied ``defines`` mapping (e.g. ``-D`` flags).  Expressions
that cannot be decided safely return ``None`` (unknown -> treated as possibly
active so nothing is silently dropped).
"""
import ast
import re
from typing import Dict, Iterable, Optional

_DEFINED_CALL = re.compile(r"\bdefined\s*\(\s*(\w+)\s*\)")
_DEFINED_BARE = re.compile(r"\bdefined\s+(\w+)\b")
_IDENT = re.compile(r"\b([A-Za-z_]\w*)\b")
_DIR_RE = re.compile(r"^\s*#\s*(ifdef|ifndef|if|elif|else|endif)\b")
_CFG_DEFINE_RE = re.compile(
    r"^\s*#\s*define\s+([A-Za-z_][A-Za-z0-9_]*)\s+"
    r"\(?\s*(STD_ON|STD_OFF|0[xX][0-9A-Fa-f]+|\d+)[uUlL]*\s*\)?"
    r"(?:\s*(?:/\*.*\*/|//.*))?$"
)
_AUTOSAR_STD = {"STD_ON": "1", "STD_OFF": "0"}


def extract_cfg_defines(texts: Iterable[str]) -> Dict[str, str]:
    """Extract unambiguous top-level scalar ``#define`` constants from ``*_Cfg.h`` texts.

    Skips ``#define`` directives inside conditional branches (ignoring each file's
    outermost include guard), skips function-like macros, and drops any macro whose
    value conflicts across files.
    """
    values: Dict[str, str] = {}
    conflicts: set = set()
    for text in texts:
        lines = text.splitlines()
        # Detect outermost #ifndef GUARD / #define GUARD wrapper so top-level config
        # defines inside a standard header guard are still treated as unconditional.
        guard_depth = 0
        first_dir = next((ln.strip() for ln in lines if ln.strip().startswith("#")), "")
        if re.match(r"^#\s*(?:ifndef\s+\w+|if\s+!\s*defined\s*\(?\s*\w+\s*\)?)", first_dir):
            guard_depth = 1
        depth = 0
        for raw in lines:
            dm = _DIR_RE.match(raw)
            if dm:
                k = dm.group(1)
                if k in ("if", "ifdef", "ifndef"):
                    depth += 1
                elif k == "endif":
                    depth = max(depth - 1, 0)
                continue
            if depth > guard_depth:
                continue
            m = _CFG_DEFINE_RE.match(raw)
            if not m:
                continue
            name, raw_val = m.group(1), m.group(2)
            val = _AUTOSAR_STD.get(raw_val, raw_val)
            if name in conflicts:
                continue
            if name in values and values[name] != val:
                conflicts.add(name)
                values.pop(name, None)
            else:
                values[name] = val
    return values


def _safe_eval_int(expr: str) -> Optional[int]:
    """Evaluate a pure integer/boolean arithmetic expression via ``ast``."""
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError:
        return None

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, bool)):
            return int(node.value)
        if isinstance(node, ast.UnaryOp):
            val = _eval(node.operand)
            if isinstance(node.op, ast.Not):
                return int(not val)
            if isinstance(node.op, ast.USub):
                return -val
            if isinstance(node.op, ast.UAdd):
                return +val
            if isinstance(node.op, ast.Invert):
                return ~val
            raise ValueError("unsupported unary op")
        if isinstance(node, ast.BoolOp):
            vals = [_eval(v) for v in node.values]
            if isinstance(node.op, ast.And):
                return int(all(vals))
            if isinstance(node.op, ast.Or):
                return int(any(vals))
            raise ValueError("unsupported bool op")
        if isinstance(node, ast.BinOp):
            left, right = _eval(node.left), _eval(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.BitAnd):
                return left & right
            if isinstance(node.op, ast.BitOr):
                return left | right
            raise ValueError("unsupported bin op")
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and len(node.comparators) == 1:
            left = _eval(node.left)
            right = _eval(node.comparators[0])
            op = node.ops[0]
            if isinstance(op, ast.Eq):
                return int(left == right)
            if isinstance(op, ast.NotEq):
                return int(left != right)
            if isinstance(op, ast.Lt):
                return int(left < right)
            if isinstance(op, ast.LtE):
                return int(left <= right)
            if isinstance(op, ast.Gt):
                return int(left > right)
            if isinstance(op, ast.GtE):
                return int(left >= right)
            raise ValueError("unsupported compare op")
        raise ValueError("unsupported node")

    try:
        return _eval(tree)
    except (ValueError, ZeroDivisionError):
        return None


def eval_condition(
    kind: str,
    expr: str,
    defines: Optional[Dict[str, str]],
    *,
    cfg_defines: Optional[Dict[str, str]] = None,
) -> Optional[bool]:
    """Evaluate a preprocessor directive condition against ``defines`` and optional
    auto-extracted ``cfg_defines``.

    ``ifdef`` / ``ifndef`` / ``defined(X)`` consult only explicit ``defines`` so
    partial ``cfg_defines`` never turn unknown symbols into False.  Returns
    ``True`` (active), ``False`` (inactive), or ``None`` (undecided).
    """
    if defines is None and not cfg_defines:
        return None
    expr = expr.strip()
    if kind == "ifdef":
        if defines is None:
            return None
        name = expr.split()[0] if expr else ""
        return name in defines if name else None
    if kind == "ifndef":
        if defines is None:
            return None
        name = expr.split()[0] if expr else ""
        return (name not in defines) if name else None
    if kind not in ("if", "elif"):
        return None

    # Replace defined(X) / defined X using explicit defines only
    unknown = False

    def _rep_def(match: re.Match) -> str:
        nonlocal unknown
        if defines is None:
            unknown = True
            return match.group(0)
        return "1" if match.group(1) in defines else "0"

    py_expr = _DEFINED_CALL.sub(_rep_def, expr)
    py_expr = _DEFINED_BARE.sub(_rep_def, py_expr)
    if unknown:
        return None

    # Convert C logical operators to Python equivalents
    py_expr = py_expr.replace("&&", " and ").replace("||", " or ")
    py_expr = re.sub(r"!(?!=)", " not ", py_expr)

    # Substitute known macro values (explicit defines win over cfg_defines)
    keywords = {"and", "or", "not"}

    def _rep_ident(match: re.Match) -> str:
        nonlocal unknown
        tok = match.group(1)
        if tok in keywords:
            return tok
        if defines is not None and tok in defines:
            raw = str(defines[tok]).strip()
            return raw if raw else "1"
        if cfg_defines and tok in cfg_defines:
            return str(cfg_defines[tok]).strip()
        if cfg_defines and tok in _AUTOSAR_STD:
            return _AUTOSAR_STD[tok]
        unknown = True
        return tok

    py_expr = _IDENT.sub(_rep_ident, py_expr)
    if unknown:
        return None
    # Strip integer suffixes like 1U, 0x10UL
    py_expr = re.sub(r"\b(0[xX][0-9A-Fa-f]+|\d+)[uUlL]+\b", r"\1", py_expr)
    val = _safe_eval_int(py_expr)
    return bool(val) if val is not None else None
