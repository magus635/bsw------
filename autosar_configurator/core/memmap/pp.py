"""
Lightweight C preprocessor condition evaluator for MemMap scanning.

Evaluates ``#ifdef``, ``#ifndef``, ``#if``, ``#elif`` expressions against an
optional user-supplied ``defines`` mapping (e.g. ``-D`` flags).  Expressions
that cannot be decided safely return ``None`` (unknown -> treated as possibly
active so nothing is silently dropped).
"""
import ast
import re
from typing import Dict, Optional

_DEFINED_CALL = re.compile(r"\bdefined\s*\(\s*(\w+)\s*\)")
_DEFINED_BARE = re.compile(r"\bdefined\s+(\w+)\b")
_IDENT = re.compile(r"\b([A-Za-z_]\w*)\b")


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


def eval_condition(kind: str, expr: str, defines: Optional[Dict[str, str]]) -> Optional[bool]:
    """Evaluate a preprocessor directive condition against ``defines``.

    Returns ``True`` (active), ``False`` (inactive), or ``None`` (undecided).
    """
    if defines is None:
        return None
    expr = expr.strip()
    if kind == "ifdef":
        name = expr.split()[0] if expr else ""
        return name in defines if name else None
    if kind == "ifndef":
        name = expr.split()[0] if expr else ""
        return (name not in defines) if name else None
    if kind not in ("if", "elif"):
        return None

    # Replace defined(X) / defined X with 1/0
    def _rep_def(match: re.Match) -> str:
        return "1" if match.group(1) in defines else "0"

    py_expr = _DEFINED_CALL.sub(_rep_def, expr)
    py_expr = _DEFINED_BARE.sub(_rep_def, py_expr)

    # Convert C logical operators to Python equivalents
    py_expr = py_expr.replace("&&", " and ").replace("||", " or ")
    py_expr = re.sub(r"!(?!=)", " not ", py_expr)

    # Substitute known macro values (unknown identifiers stay undefined -> None)
    keywords = {"and", "or", "not"}
    unknown = False

    def _rep_ident(match: re.Match) -> str:
        nonlocal unknown
        tok = match.group(1)
        if tok in keywords:
            return tok
        if tok in defines:
            raw = str(defines[tok]).strip()
            return raw if raw else "1"
        unknown = True
        return tok

    py_expr = _IDENT.sub(_rep_ident, py_expr)
    if unknown:
        return None
    # Strip integer suffixes like 1U, 0x10UL
    py_expr = re.sub(r"\b(0[xX][0-9A-Fa-f]+|\d+)[uUlL]+\b", r"\1", py_expr)
    val = _safe_eval_int(py_expr)
    return bool(val) if val is not None else None
