"""
XPath Engine for EB Template Engine

Implements XPath 2.0 subset for AUTOSAR configuration navigation:
- Axes: child:: (default), parent:: (..), descendant:: (//), absolute (/),
        ancestor::, ancestor-or-self::, following::, following-sibling::,
        preceding::, preceding-sibling::, self::, attribute:: (@)
- Predicates: [index], [condition], [@attr='value'], [nested[predicate]]
- Path navigation against ConfigurationNode tree
- Union operator: path1 | path2 | path3
- XPath 2.0 expressions: for, if-then-else, some/every quantifiers
"""
from functools import lru_cache
import re
import tempfile
import os
from typing import Any, List, Optional, Tuple, Union, TYPE_CHECKING

from . import values as ebv

_RE_RANGE = re.compile(r'^(\d+)\s+to\s+(\d+)$')
_RE_FOR = re.compile(r'^for\s+\$(\w+)\s+in\s+(.+?)\s+return\s+(.+)$', re.IGNORECASE)
_RE_IF_THEN_ELSE = re.compile(r'^if\s*\((.+?)\)\s+then\s+(.+?)\s+else\s+(.+)$', re.IGNORECASE)
_RE_SOME = re.compile(r'^some\s+\$(\w+)\s+in\s+(.+?)\s+satisfies\s+(.+)$', re.IGNORECASE)
_RE_EVERY = re.compile(r'^every\s+\$(\w+)\s+in\s+(.+?)\s+satisfies\s+(.+)$', re.IGNORECASE)
_RE_FUNC_CALL = re.compile(r'^[\w:]+\s*\(')
_RE_BOOL_FUNC = re.compile(r'^(node:exists?|variant:check|var:defined)\s*\(.+\)$', re.IGNORECASE)
_RE_AS_MODCONF = re.compile(r"as:modconf\s*\(\s*['\"](\w+)['\"]\s*\)(.*)", re.IGNORECASE)
_RE_FUNC_NAME = re.compile(r'^([\w:]+)\s*\(')
_RE_ARITH_CHARS = re.compile(r'[\+\-\*]')
_RE_IDENT_START = re.compile(r'^([a-zA-Z_][a-zA-Z0-9_]*)')
_RE_PURE_VAR = re.compile(r'^\$\w+$')
_RE_ATTR_EQ = re.compile(r"@(\w+)\s*=\s*['\"]([^'\"]+)['\"]")
_RE_VAR_PATH = re.compile(r'^\$(\w+)(.*)')
_RE_POS_CMP = re.compile(r"position\s*\(\s*\)\s*([-+/*]\s*\d+)?\s*([=<>!]+)\s*(\d+)")

_AXIS_PATTERNS = (
    ('descendant-or-self::', 'descendant-or-self'),
    ('ancestor-or-self::', 'ancestor-or-self'),
    ('following-sibling::', 'following-sibling'),
    ('preceding-sibling::', 'preceding-sibling'),
    ('descendant::', 'descendant'),
    ('ancestor::', 'ancestor'),
    ('following::', 'following'),
    ('preceding::', 'preceding'),
    ('attribute::', 'attribute'),
    ('parent::', 'parent'),
    ('child::', 'child'),
    ('self::', 'self'),
)
_COMP_OPS = ('!=', '<=', '>=', '=', '<', '>')
_PRED_ADD_OPS = (('+', '+'), ('-', '-'))
_PRED_MUL_OPS = (('*', '*'), (' div ', '/'), (' mod ', '%'))



if TYPE_CHECKING:
    from .symbol_table import ConfigurationNode, SymbolTable
    from .context import ContextStack


@lru_cache(maxsize=32768)
def _find_operator_outside_context_cached(expr: str, operator: str) -> int:
    if operator not in expr:
        return -1
    depth = 0
    bracket_depth = 0
    in_quote = None
    first_ch = operator[0]
    for i, c in enumerate(expr):
        if in_quote is not None:
            if c == in_quote and (i == 0 or expr[i - 1] != '\\'):
                in_quote = None
            continue
        if c in ('"', "'") and (i == 0 or expr[i - 1] != '\\'):
            in_quote = c
        elif c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif c == '[':
            bracket_depth += 1
        elif c == ']':
            bracket_depth -= 1
        elif depth == 0 and bracket_depth == 0 and c == first_ch:
            if expr.startswith(operator, i):
                return i
    return -1


@lru_cache(maxsize=32768)
def _find_word_outside_context_cached(expr: str, word: str) -> int:
    word_low = word.lower()
    expr_low = expr.lower()
    if word_low not in expr_low:
        return -1
    depth = 0
    in_quote = None
    expr_len = len(expr)
    word_len = len(word)
    first_ch = word_low[0]

    for i, c in enumerate(expr):
        if in_quote is not None:
            if c == in_quote and (i == 0 or expr[i - 1] != '\\'):
                in_quote = None
            continue
        if c in ('"', "'") and (i == 0 or expr[i - 1] != '\\'):
            in_quote = c
        elif c == '(' or c == '[':
            depth += 1
        elif c == ')' or c == ']':
            depth -= 1
        elif depth == 0 and expr_low[i] == first_ch and expr_low.startswith(word_low, i):
            prev_ok = (i == 0) or (expr[i - 1].isspace() or expr[i - 1] in '()[]')
            next_idx = i + word_len
            next_ok = (next_idx == expr_len) or (expr[next_idx].isspace() or expr[next_idx] in '()[]')
            if prev_ok and next_ok:
                return i
    return -1


@lru_cache(maxsize=32768)
def _is_condition_cached(expr: str) -> bool:
    if _find_word_outside_context_cached(expr, 'or') != -1:
        return True
    if _find_word_outside_context_cached(expr, 'and') != -1:
        return True
    for op in ('=', '!=', '<', '>', '<=', '>='):
        if _find_operator_outside_context_cached(expr, op) != -1:
            return True

    stripped = expr.strip()
    if stripped.startswith('(') and stripped.endswith(')'):
        depth = 0
        wrapped = True
        for i in range(len(stripped) - 1):
            c = stripped[i]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
            if depth == 0 and i > 0:
                wrapped = False
                break
        if wrapped and _is_condition_cached(stripped[1:-1].strip()):
            return True

    if _RE_BOOL_FUNC.match(stripped):
        return True
    return False


@lru_cache(maxsize=32768)
def _find_pred_arith_op_cached(s: str, mode: int) -> Tuple[int, int, Optional[str]]:
    if mode == 0:
        if '+' not in s and '-' not in s:
            return -1, 0, None
        ops = _PRED_ADD_OPS
    else:
        if '*' not in s and ' div ' not in s and ' mod ' not in s:
            return -1, 0, None
        ops = _PRED_MUL_OPS

    depth = 0
    bracket_depth = 0
    in_quote = None
    slen = len(s)
    for i in range(slen - 1, -1, -1):
        c = s[i]
        if c in ('"', "'") and (i == 0 or s[i - 1] != '\\'):
            if in_quote == c:
                in_quote = None
            elif in_quote is None:
                in_quote = c
        elif in_quote is None:
            if c == ')':
                depth += 1
            elif c == '(':
                depth -= 1
            elif c == ']':
                bracket_depth += 1
            elif c == '[':
                bracket_depth -= 1
            elif depth == 0 and bracket_depth == 0:
                for op, py_op in ops:
                    if op == ' div ':
                        if i >= 4 and s.startswith(' div ', i - 4):
                            return i - 4, 5, py_op
                    elif op == ' mod ':
                        if i >= 4 and s.startswith(' mod ', i - 4):
                            return i - 4, 5, py_op
                    elif c == op:
                        if op in ('+', '-'):
                            if ebv.is_scientific_exponent_sign(s, i):
                                continue
                            if ebv.is_unary_sign_after_operator(s, i):
                                continue
                        if op == '-':
                            before = s[i - 1] if i > 0 else ' '
                            after = s[i + 1] if i + 1 < slen else ' '
                            if (before.isalpha() or before == '_') and (after.isalpha() or after == '_'):
                                continue
                        return i, 1, py_op
    return -1, 0, None


@lru_cache(maxsize=32768)
def _find_comparison_op_cached(cond: str) -> Tuple[int, Optional[str]]:
    if '=' not in cond and '<' not in cond and '>' not in cond:
        return -1, None
    paren_depth = 0
    bracket_depth = 0
    in_quote = None
    for i, c in enumerate(cond):
        if c in ('"', "'") and (i == 0 or cond[i - 1] != '\\'):
            if in_quote == c:
                in_quote = None
            elif in_quote is None:
                in_quote = c
        elif in_quote is None:
            if c == '(':
                paren_depth += 1
            elif c == ')':
                paren_depth -= 1
            elif c == '[':
                bracket_depth += 1
            elif c == ']':
                bracket_depth -= 1
            elif paren_depth == 0 and bracket_depth == 0 and c in ('!', '<', '>', '='):
                for op in _COMP_OPS:
                    if cond.startswith(op, i):
                        if op == '=' and i > 0 and cond[i - 1] in ('!', '<', '>'):
                            continue
                        return i, op
    return -1, None


def _extract_static_segment(segment: str) -> Tuple[str, Tuple[str, ...]]:
    first_bracket = segment.find('[')
    if first_bracket == -1:
        return segment.strip(), ()
    name = segment[:first_bracket].strip()
    predicate_str = segment[first_bracket:]
    predicates: List[str] = []
    i = 0
    plen = len(predicate_str)
    while i < plen:
        if predicate_str[i] == '[':
            depth = 1
            start = i + 1
            j = i + 1
            while j < plen and depth > 0:
                ch = predicate_str[j]
                if ch == '[':
                    depth += 1
                elif ch == ']':
                    depth -= 1
                j += 1
            if depth == 0:
                predicates.append(predicate_str[start:j - 1])
                i = j
            else:
                break
        else:
            i += 1
    return name, tuple(predicates)


@lru_cache(maxsize=32768)
def _parse_path_static_cached(xpath: str) -> Tuple[dict, ...]:
    if xpath.startswith('//'):
        xpath = xpath[2:]
        first_segment_axis = 'descendant'
    else:
        first_segment_axis = 'child'

    if '[' not in xpath:
        parts = [p for p in xpath.split('/') if p]
    else:
        parts = []
        start = 0
        bracket_depth = 0
        for idx, char in enumerate(xpath):
            if char == '[':
                bracket_depth += 1
            elif char == ']':
                bracket_depth -= 1
            elif char == '/' and bracket_depth == 0:
                if idx > start:
                    parts.append(xpath[start:idx])
                start = idx + 1
        if start < len(xpath):
            parts.append(xpath[start:])

    segments: List[dict] = []
    for i, part in enumerate(parts):
        axis = first_segment_axis if i == 0 else 'child'
        if part == '..':
            segments.append({'name': '..', 'predicates': (), 'axis': 'parent'})
            continue
        if part == '.':
            segments.append({'name': '.', 'predicates': (), 'axis': 'self'})
            continue
        if part.startswith('@'):
            name, predicates = _extract_static_segment(part[1:])
            segments.append({'name': name, 'predicates': predicates, 'axis': 'attribute'})
            continue
        if '::' in part:
            part_lower = part.lower()
            for axis_prefix, axis_name in _AXIS_PATTERNS:
                if part_lower.startswith(axis_prefix):
                    axis = axis_name
                    part = part[len(axis_prefix):]
                    break
        name, predicates = _extract_static_segment(part)
        segments.append({'name': name, 'predicates': predicates, 'axis': axis})
    return tuple(segments)


class XPathEngine:
    """XPath-like query engine for ConfigurationNode tree"""
    
    def __init__(self, symbol_table: 'SymbolTable', context_stack: 'ContextStack', function_handler=None):
        self.symbol_table = symbol_table
        self.context_stack = context_stack
        self.function_handler = function_handler
        self._return_node = False  # Flag to return node instead of value for parameters



    def _unwrap_result(self, result: Any) -> Any:
        """Helper to unwrap node values if return_node is False.
        
        Handles:
        - Single ConfigurationNode -> value (with BOOLEAN conversion)
        - Single ReferenceNode -> path string
        - Empty list -> None
        - List with single element -> unwrapped element
        """
        if self._return_node:
            return result
            
        if result is None:
            return None
            
        # Handle list results
        if isinstance(result, list):
            if not result:
                return None
            if len(result) == 1:
                return self._unwrap_result(result[0])
            return result
            
        # Handle ConfigurationNode results
        if hasattr(result, 'node_type'):
            if result.node_type == 'parameter':
                val = result.get_value()
                param_type = getattr(result, 'param_type', '')
                if param_type and 'BOOLEAN' in param_type.upper():
                    return 'true' if str(val).lower() in ('1', 'true', 'yes', 'on') else 'false'
                return val
            elif result.node_type == 'reference':
                val = result.value
                return str(val) if val is not None else ''
        
        return result

    def evaluate(self, xpath: str, return_node: bool = False) -> Any:
        """Evaluate an XPath expression.

        Args:
            xpath: XPath expression string
            return_node: If True, return the node object even for parameters
                        (instead of implicitly extracting value). Used by node:exists.

        Returns:
            Single node, list of nodes, or None
        """
        xpath = xpath.strip()
        # Save and restore _return_node to prevent recursive evaluate() calls
        # (e.g. from _apply_predicates) from corrupting the outer caller's flag.
        saved_return_node = self._return_node
        self._return_node = return_node
        saved_skip_unwrap = getattr(self, '_skip_unwrap', False)
        self._skip_unwrap = False
        try:
            res = self._evaluate_impl(xpath)
            if self._skip_unwrap:
                return res
            return self._unwrap_result(res)
        finally:
            self._return_node = saved_return_node
            self._skip_unwrap = saved_skip_unwrap

    def _evaluate_impl(self, xpath: str) -> Any:
        """Internal implementation of evaluate(). Separated to allow
        save/restore of _return_node across recursive calls."""
        return_node = self._return_node
        xpath = xpath.strip()

        # Handle parenthesized expression: (expr)
        # This handles cases like ($var) used as a top-level expression
        if xpath.startswith('(') and xpath.endswith(')'):
            # Check if these are matching outer parentheses
            depth = 0
            is_balanced = True
            for i, char in enumerate(xpath):
                if char == '(': depth += 1
                elif char == ')': depth -= 1
                if depth == 0 and i < len(xpath) - 1:
                    is_balanced = False
                    break
            if is_balanced and depth == 0:
                # Strip outer parentheses and evaluate inner expression
                return self.evaluate(xpath[1:-1].strip())

        # Check for parenthesized condition (e.g. "(A) or (B)")
        if xpath.startswith('(') and self._is_condition(xpath):
             return self._evaluate_condition(xpath)
        
        # =============================================
        # XPath 2.0/3.0 Advanced Features (fast guard: all require whitespace)
        # =============================================
        if ' ' in xpath:
            # Handle range expression: "1 to 10"
            range_match = _RE_RANGE.match(xpath)
            if range_match:
                start = int(range_match.group(1))
                end = int(range_match.group(2))
                self._skip_unwrap = True
                return list(range(start, end + 1))

            # Handle for expression: "for $x in //Item return $x/Name"
            for_match = _RE_FOR.match(xpath)
            if for_match:
                var_name = for_match.group(1)
                in_expr = for_match.group(2).strip()
                return_expr = for_match.group(3).strip()

                # Evaluate the "in" expression to get the sequence
                items = self.evaluate(in_expr)
                if items is None:
                    return []
                if not isinstance(items, list):
                    items = [items]

                results = []
                for item in items:
                    # Set the loop variable
                    self.context_stack.push(item if hasattr(item, 'node_type') else self.context_stack.current_node())
                    self.context_stack.set_variable(var_name, item)
                    try:
                        result = self.evaluate(return_expr)
                        if result is not None:
                            if isinstance(result, list):
                                results.extend(result)
                            else:
                                results.append(result)
                    finally:
                        self.context_stack.pop()
                self._skip_unwrap = True
                return results

            # Handle if-then-else expression: "if ($a > 0) then 'yes' else 'no'"
            if_match = _RE_IF_THEN_ELSE.match(xpath)
            if if_match:
                condition_expr = if_match.group(1).strip()
                then_expr = if_match.group(2).strip()
                else_expr = if_match.group(3).strip()

                # Evaluate condition
                condition_result = self._evaluate_condition(condition_expr)

                if condition_result:
                    return self._evaluate_simple_value(then_expr)
                else:
                    return self._evaluate_simple_value(else_expr)

            # Handle some quantifier: "some $x in //Item satisfies $x/Value > 10"
            some_match = _RE_SOME.match(xpath)
            if some_match:
                var_name = some_match.group(1)
                in_expr = some_match.group(2).strip()
                test_expr = some_match.group(3).strip()

                items = self.evaluate(in_expr)
                if items is None:
                    return False
                if not isinstance(items, list):
                    items = [items]

                for item in items:
                    self.context_stack.push(item if hasattr(item, 'node_type') else self.context_stack.current_node())
                    self.context_stack.set_variable(var_name, item)
                    try:
                        if self._evaluate_condition(test_expr):
                            return True
                    finally:
                        self.context_stack.pop()
                return False

            # Handle every quantifier: "every $x in //Item satisfies $x/Valid = 'true'"
            every_match = _RE_EVERY.match(xpath)
            if every_match:
                var_name = every_match.group(1)
                in_expr = every_match.group(2).strip()
                test_expr = every_match.group(3).strip()

                items = self.evaluate(in_expr)
                if items is None:
                    return True  # Empty sequence satisfies "every"
                if not isinstance(items, list):
                    items = [items]

                if len(items) == 0:
                    return True  # Empty sequence satisfies "every"

                for item in items:
                    self.context_stack.push(item if hasattr(item, 'node_type') else self.context_stack.current_node())
                    self.context_stack.set_variable(var_name, item)
                    try:
                        if not self._evaluate_condition(test_expr):
                            return False
                    finally:
                        self.context_stack.pop()
                return True
        
        # Handle union operator: "//A | //B"
        # Find | operator not inside parentheses or quotes
        union_pos = self._find_operator_outside_context(xpath, '|')
        if union_pos != -1:
            left_expr = xpath[:union_pos].strip()
            right_expr = xpath[union_pos + 1:].strip()
            
            left_result = self.evaluate(left_expr)
            right_result = self.evaluate(right_expr)
            
            # Combine results into a single list
            combined = []
            if left_result is not None:
                if isinstance(left_result, list):
                    combined.extend(left_result)
                else:
                    combined.append(left_result)
            if right_result is not None:
                if isinstance(right_result, list):
                    combined.extend(right_result)
                else:
                    combined.append(right_result)
            
            # Remove duplicates while preserving order (for nodes)
            seen = set()
            unique = []
            for item in combined:
                item_id = id(item) if hasattr(item, 'node_type') else item
                if item_id not in seen:
                    seen.add(item_id)
                    unique.append(item)
            self._skip_unwrap = True
            return unique
        
        # =============================================
        # Reordered XPath Evaluation Logic
        # =============================================

        # 0. Handle literal strings (single or double quoted), not "'a' = 'b'"
        if ebv.is_quoted_literal(xpath):
            # Just return the unquoted string
            return xpath[1:-1]

        # 1. Handle function calls like node:value(), as:modconf()
        if '(' in xpath and ')' in xpath:
            # Check if it is a predicate like [contains(., 'x')] - heuristic
            # If it starts with a function call pattern
            if _RE_FUNC_CALL.match(xpath):
                return self._evaluate_function(xpath)

        # 2. If the expression looks like a top-level condition, delegate to _evaluate_condition
        if self._is_condition(xpath):
            return self._evaluate_condition(xpath)

        # 3. Handle absolute path
        if xpath.startswith('/'):
            val = self._evaluate_absolute(xpath)
            if return_node:
                return val
            return val
        
        # 4. Handle current node
        if xpath == '.' or xpath == 'node:current()':
            return self.context_stack.current_node()
        
        # 5. Handle variable-based path $Var/child
        if xpath.startswith('$'):
            # Variable reference start
            parts = xpath.split('/', 1)
            var_name = parts[0][1:] # Strip $
            if self.context_stack.has_variable(var_name):
                var_value = self.context_stack.get_variable(var_name)
                # If variable holds a Node (like from node:ref), use it as context
                if hasattr(var_value, 'node_type'):
                    if len(parts) > 1:
                        # Continue navigation relative to this node
                        return self._evaluate_relative(parts[1], var_value)
                    else:
                        return var_value
                else:
                    # Variable holds a primitive value (string, number, bool, list)
                    return var_value
            else:
                # Variable not defined - return None/empty (common when Resource module not loaded)
                return None

        # 6. Handle numeric and boolean literals before falling to path navigation.
        # Numeric literals are XPath numbers (Java Double): "5" is 5.0
        if ebv.NUMBER_LITERAL_RE.match(xpath):
            return float(xpath)
        if xpath.lower() == 'true':
            return True
        if xpath.lower() == 'false':
            return False

        # 7. Handle relative path from current context (default)
        res = self._evaluate_relative(xpath)
        if res is not None:
            return res
        if self.context_stack.has_variable(xpath):
            return self.context_stack.get_variable(xpath)
        return None
    
    def _find_operator_outside_context(self, expr: str, operator: str) -> int:
        return _find_operator_outside_context_cached(expr, operator)
    
    def _evaluate_simple_value(self, expr: str) -> Any:
        """Evaluate a simple expression that could be a literal, variable, or path.
        
        Handles:
        - Numeric literals: 5, 3.14, -10
        - Quoted strings: 'hello', "world"
        - Variable references: $varname
        - Paths and function calls (delegated to evaluate)
        """
        expr = expr.strip()
        
        # Handle quoted strings
        if ebv.is_quoted_literal(expr):
            return expr[1:-1]

        # Handle numeric literals (XPath numbers are Doubles)
        if ebv.NUMBER_LITERAL_RE.match(expr):
            return float(expr)
        
        # Handle function calls
        if ':' in expr and '(' in expr and expr.endswith(')'):
             return self._evaluate_function(expr)
        
        # Handle variable references
        if expr.startswith('$'):
            var_name = expr[1:]
            if '/' in var_name:
                # Variable with path - delegate to evaluate
                return self.evaluate(expr)
            if self.context_stack.has_variable(var_name):
                return self.context_stack.get_variable(var_name)
            return None
        
        # Handle boolean literals
        if expr.lower() == 'true':
            return True
        if expr.lower() == 'false':
            return False
        
        # Delegate to full evaluate for paths and functions
        return self.evaluate(expr)
    
    def _evaluate_condition(self, condition: str) -> bool:
        """Evaluate a condition expression and return boolean result.
        
        Handles:
        1. Parentheses grouping: (A) or (B)
        2. Logical operators: or, and
        3. Comparison operators: =, !=, <, >, <=, >=
        4. Boolean literals: true, false
        5. Existence checks (default)
        """
        # 1. Handle Parentheses Grouping (Recursive)
        # Find outermost parentheses that wrap logic components
        # We need to find balanced parentheses that might contain logical operators
        # Check if the entire expression is wrapped in parens? No, we want to split by logical ops first
        # But logical ops might be inside parens.
        # Strategy:
        # a. Find ' or ' / ' and ' outside of parentheses.
        # b. If found, split and recurse.
        # c. If not found, check if wrapped in parentheses. If so, unwrap and recurse.
        
        # Priority: OR (lowest binding) -> AND -> Parentheses -> Comparisons
        
        # Split by ' or '
        or_pos = self._find_word_outside_context(condition, 'or')
        if or_pos != -1:
            left = condition[:or_pos]
            right = condition[or_pos+len('or'):]
            result = self._evaluate_condition(left) or self._evaluate_condition(right)
            return result
            
        # Split by ' and '
        and_pos = self._find_word_outside_context(condition, 'and')
        if and_pos != -1:
            left = condition[:and_pos]
            right = condition[and_pos+len('and'):]
            result = self._evaluate_condition(left) and self._evaluate_condition(right)
            return result
            
        # Unwrap parentheses
        if condition.startswith('(') and condition.endswith(')'):
            # Verify they are matching outer parentheses
            if self._is_wrapped_in_parens(condition):
                result = self._evaluate_condition(condition[1:-1])
                return result
        
        # Handle comparison operators (Base case from previous implementation)
        for op in ['!=', '<=', '>=', '=', '<', '>']:
            pos = self._find_operator_outside_context(condition, op)
            if pos != -1:
                # Make sure = is not part of !=, <=, >=
                if op == '=' and pos > 0 and condition[pos-1] in ('!', '<', '>'):
                    continue
                    
                left_expr = condition[:pos].strip()
                right_expr = condition[pos + len(op):].strip()
                
                # XPath 1.0 comparison; a location path is a node-set
                left_val = self._comparison_operand(left_expr)
                right_val = self._comparison_operand(right_expr)
                return ebv.compare(op, left_val, right_val)
        
        # Evaluate as expression and check truthiness
        result = self.evaluate(condition)
        if isinstance(result, bool):
            return result
        if isinstance(result, (int, float)):
            res_bool = result != 0
            return res_bool
        if isinstance(result, str):
            # Check for boolean string literals first
            if condition.lower() == 'true': 
                return True
            if condition.lower() == 'false': 
                return False
            res_bool = result.lower() not in ('false', '', '0')
            return res_bool
        if isinstance(result, list):
            res_bool = len(result) > 0
            return res_bool
        res_bool = bool(result)
        return res_bool

    def _comparison_operand(self, expr: str, context_node: Any = None) -> Any:
        """Value of a comparison operand. A location path gives its nodes (a node-set,
        compared by the text of each node, None when empty); other expressions their value.
        With a context node (predicates) the operand is evaluated relative to it."""
        expr = expr.strip()
        if expr in ('true', 'false'):
            return None         # a location path (no such child), not a boolean, as in EB
        if ebv.is_path_like(expr):
            if context_node is not None:
                self.context_stack.push(context_node)
            try:
                res = self.evaluate(expr, return_node=True)
            finally:
                if context_node is not None:
                    self.context_stack.pop()
            if res is not None and res != []:
                return res
        if context_node is not None:
            return self._evaluate_predicate_expression(expr, context_node)
        return self._evaluate_simple_value(expr)

    def _to_bool_str(self, v):
        """Normalize value to 'true'/'false' or original string."""
        if v is None: return "false"
        if isinstance(v, bool): return "true" if v else "false"
        s = str(v).lower()
        if s in ('true', '1', 'yes', 'on', 'std_on'): return "true"
        if s in ('false', '0', 'no', 'off', 'std_off'): return "false"
        return s

    def _is_wrapped_in_parens(self, expr: str) -> bool:
        """Check if expression is wrapped in matching parentheses: (A)"""
        depth = 0
        for i, c in enumerate(expr):
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0 and i < len(expr) - 1:
                    return False # Closed before end
        return depth == 0

    def _is_condition(self, expr: str) -> bool:
        """Heuristic check if expression is a condition rather than path/function.
        Checks for top-level logical/comparison operators.
        """
        return _is_condition_cached(expr)
        
    def _find_word_outside_context(self, expr: str, word: str) -> int:
        """Find a whole word (like 'or', 'and') outside of parens/brackets/quotes.

        A word inside a predicate (X[a or b]) belongs to the predicate."""
        return _find_word_outside_context_cached(expr, word)
    
    @staticmethod
    def _find_matching_bracket(text: str, start: int = 0) -> int:
        """Find matching ']' index respecting nested brackets and quoted literals."""
        depth = 0
        in_quote = None
        for i in range(start, len(text)):
            ch = text[i]
            if ch in ('"', "'") and (i == 0 or text[i - 1] != '\\'):
                if in_quote == ch:
                    in_quote = None
                elif in_quote is None:
                    in_quote = ch
            elif in_quote is None:
                if ch == '[':
                    depth += 1
                elif ch == ']':
                    depth -= 1
                    if depth == 0:
                        return i
        return -1

    def _lookup_modconf_nodes(self, module_name: str) -> List['ConfigurationNode']:
        """Return all root ConfigurationNodes for module definition ``module_name`` (current module first)."""
        if self.function_handler and hasattr(self.function_handler, 'as_modconf_all'):
            return list(self.function_handler.as_modconf_all(module_name))
        if hasattr(self.symbol_table, 'get_modules_by_def'):
            return list(self.symbol_table.get_modules_by_def(module_name))
        if self.function_handler and hasattr(self.function_handler, 'as_modconf'):
            single = self.function_handler.as_modconf(module_name)
        else:
            single = self.symbol_table.get_module(module_name)
        return [single] if single is not None else []

    def _evaluate_function(self, expr: str) -> Any:
        """Evaluate function calls in XPath expression"""
        # as:modconf('ModuleName') possibly followed by predicates and/or path
        match = _RE_AS_MODCONF.match(expr)
        if match:
            module_name = match.group(1)
            rest_path = match.group(2)

            modules = self._lookup_modconf_nodes(module_name)
            if not modules:
                return None

            while rest_path.startswith('['):
                close_idx = self._find_matching_bracket(rest_path, 0)
                if close_idx == -1:
                    break
                pred_str = rest_path[1:close_idx]
                modules = self._apply_predicates(modules, [pred_str])
                if not modules:
                    return None
                rest_path = rest_path[close_idx + 1:]

            result = modules[0] if len(modules) == 1 else modules
            if rest_path:
                rest_path = rest_path.lstrip('/')
                if rest_path:
                    segments = self._parse_path(rest_path)
                    return self._navigate_segments(result, segments)
            return result
            
        # count(path)
        if expr.startswith('count(') and expr.endswith(')'):
            inner = expr[6:-1].strip()
            res = self.evaluate(inner, return_node=True)
            # count() is an XPath number (Double)
            if res is None:
                return 0.0
            if isinstance(res, list):
                return float(len(res))
            return 1.0 # Single node
            
        if self.function_handler:
            # Parse function name and arguments (handle nested parens and trailing predicates)
            match = _RE_FUNC_NAME.match(expr)
            if match:
                func_name = match.group(1)
                start_args = match.end()
                
                # Find matching close paren
                depth = 1
                args_end = -1
                for i in range(start_args, len(expr)):
                    if expr[i] == '(': depth += 1
                    elif expr[i] == ')': depth -= 1
                    
                    if depth == 0:
                        args_end = i
                        break
            
            if args_end != -1:
                args_str = expr[start_args:args_end].strip()
                rest_path = expr[args_end + 1:].strip()
                
                # Parse arguments properly (comma separated, respecting parens and quotes)
                args = []
                if args_str:
                    # Handle XML entity escapes first (e.g., &apos; -> ')
                    # This is needed for EB Tresos template compatibility
                    args_str_unescaped = args_str.replace('&apos;', "'").replace('&quot;', '"').replace('&amp;', '&')

                    arg_depth = 0
                    arg_in_quote = None
                    current_arg = []
                    for char in args_str_unescaped:
                        if char in ('"', "'"):
                            if arg_in_quote == char: arg_in_quote = None
                            elif arg_in_quote is None: arg_in_quote = char

                        if arg_in_quote is None:
                            if char == '(': arg_depth += 1
                            elif char == ')': arg_depth -= 1
                            elif char == ',' and arg_depth == 0:
                                args.append(''.join(current_arg).strip())
                                current_arg = []
                                continue
                        current_arg.append(char)
                    if current_arg:
                        args.append(''.join(current_arg).strip())
                
                # Evaluate arguments
                # For node:* and ecuC:* functions, we want to evaluate arguments as nodes (return_node=True)
                is_node_func = func_name.startswith('node:') or func_name.startswith('ecuC:')
                evaluated_args = []
                for i_arg, arg in enumerate(args):
                    arg = arg.strip()
                    if (arg.startswith('"') and arg.endswith('"')) or \
                       (arg.startswith("'") and arg.endswith("'")):
                        evaluated_args.append(arg[1:-1])
                    elif func_name == 'node:order' and i_arg == 1:
                        # node:order's 2nd arg is a per-node sort expression —
                        # pass as raw string so node_order() evaluates it per node
                        evaluated_args.append(arg)
                    else:
                        val = self.evaluate(arg, return_node=is_node_func)
                        if is_node_func and isinstance(val, list) and len(val) == 1:
                            val = val[0]
                        # If evaluate returns None and arg contains arithmetic operators,
                        # fallback to _evaluate_predicate_expression which handles arithmetic
                        if val is None and _RE_ARITH_CHARS.search(arg) and not arg.startswith('/') and not arg.startswith('.'):
                            try:
                                val = self._evaluate_predicate_expression(arg, self.context_stack.current_node())
                            except Exception:
                                pass
                        evaluated_args.append(val)
                
                # Execute function
                result = None
                if func_name == 'as:modconf':
                    # Special handling for standard as:modconf (strictly by definition name)
                    mod_name = evaluated_args[0] if evaluated_args else ""
                    modules = self._lookup_modconf_nodes(mod_name)
                    result = modules[0] if len(modules) == 1 else (modules or None)
                elif self.function_handler and hasattr(self.function_handler, 'call'):
                    result = self.function_handler.call(func_name, *evaluated_args)
                elif callable(self.function_handler):
                    result = self.function_handler(func_name, *evaluated_args)
                
                # Apply trailing predicates/path if present
                if result is not None and rest_path:
                    # Strip leading / from rest_path if it's there
                    if rest_path.startswith('/'):
                        rest_path = rest_path[1:]

                    if rest_path:
                        # Handle predicates [n] / [name(.)='...'] (including chained predicates)
                        while rest_path.startswith('['):
                            i = self._find_matching_bracket(rest_path, 0)
                            if i == -1:
                                break
                            pred_str = rest_path[1:i]

                            # Improved list handling for non-node items (e.g. from text:split)
                            if isinstance(result, list) and result and (not hasattr(result[0], "node_type") if result else True):
                                # Check if it's a simple index
                                if pred_str.isdigit():
                                    idx = int(pred_str) - 1
                                    result = result[idx] if 0 <= idx < len(result) else None
                                else:
                                    # Evaluate as a condition for each element
                                    filtered = []
                                    for pos, item in enumerate(result, 1):
                                        # Set temporary context for the predicate evaluation
                                        self.context_stack.push(item)
                                        self.context_stack.set_variable("position", pos)
                                        self.context_stack.set_variable("last", len(result))
                                        try:
                                            # Evaluate condition
                                            if self._evaluate_predicate_condition(item, pred_str):
                                                filtered.append(item)
                                        finally:
                                            self.context_stack.pop()

                                    # EB Tresos behavior: if it was a search for a single item (position filter)
                                    # it often returns a single item. If it's used in VAR, we want the item or None.
                                    if filtered:
                                        # If the predicate contains a position check, it is likely meant to find one item
                                        if "position(" in pred_str or (pred_str.isdigit()):
                                            result = filtered[0]
                                        else:
                                            result = filtered
                                    else:
                                        result = None
                            else:
                                # Standard node list handling
                                res_list = result if isinstance(result, list) else [result]
                                result = self._apply_predicates(res_list, [pred_str])
                                # Unwrap if single item
                                if isinstance(result, list) and len(result) == 1:
                                    result = result[0]
                                elif isinstance(result, list) and not result:
                                    result = None

                            rest_path = rest_path[i+1:]
                            if result is None:
                                break
                        
                        if rest_path:
                             if rest_path.startswith('/'): rest_path = rest_path[1:]
                             if rest_path:
                                 # Only navigate if result is a node (has node_type) or list of nodes
                                 # Don't try to navigate on primitive types like bool, int, str
                                 if hasattr(result, 'node_type') or (isinstance(result, list) and result and hasattr(result[0], 'node_type')):
                                     segments = self._parse_path(rest_path)
                                     return self._navigate_segments(result, segments)
                                 elif isinstance(result, str):
                                     # String result - interpret as a path/node name and resolve
                                     # This handles cases like: text:split($Path, '/')[1]/ChildNode
                                     # where text:split returns a string that represents a path segment
                                     
                                     # Try to resolve the string as a path from current context
                                     string_path = result.strip()
                                     resolved_node = None
                                     
                                     # If it looks like an absolute path, evaluate directly
                                     if string_path.startswith('/'):
                                         resolved_node = self._evaluate_absolute(string_path)
                                     else:
                                         # Try as a relative path from current context
                                         current = self.context_stack.current_node()
                                         if current:
                                             # First try as direct child name
                                             resolved_node = current.get_child(string_path)
                                             if not resolved_node:
                                                 # Try as a descendant search
                                                 resolved_node = self._evaluate_relative(string_path, current)
                                         
                                         # Also try as module name
                                         if not resolved_node:
                                             resolved_node = self.symbol_table.get_module(string_path)
                                     
                                     if resolved_node:
                                         # Continue navigation from the resolved node
                                         segments = self._parse_path(rest_path)
                                         return self._navigate_segments(resolved_node, segments)
                                     else:
                                         # Could not resolve string to node
                                         return None
                                 else:
                                     # Cannot navigate on primitive result (int, bool, etc.)
                                     return None
                                 
                return result
        
        return None
    
    # ARXML structural element names that should be skipped during path resolution
    _ARXML_STRUCTURAL = frozenset({
        'autosar', 'top-level-packages', 'elements',
        'ar-packages', 'ar-package',
    })

    def _evaluate_absolute(self, xpath: str) -> Any:
        """Evaluate absolute path like /Mcu/McuConfig or //DescendantName

        Also handles ARXML-style absolute paths such as:
        /AUTOSAR/TOP-LEVEL-PACKAGES/Msc/ELEMENTS/Msc/MscConfigSet/...
        by stripping structural wrappers and resolving from the module root.
        """

        # Handle descendant-or-self axis from document root: //Name
        if xpath.startswith('//'):
            name = xpath[2:]
            # Parse any predicates from the name
            if '[' in name:
                base_name, predicates = self._parse_segment(name.split('/')[0])
                rest_path = '/'.join(name.split('/')[1:]) if '/' in name else ''
            else:
                if '/' in name:
                    parts = name.split('/', 1)
                    base_name = parts[0]
                    rest_path = parts[1]
                else:
                    base_name = name
                    rest_path = ''
                predicates = []

            # Search all modules for matching descendants
            all_results = []
            for module_name in self.symbol_table.get_all_modules():
                module = self.symbol_table.get_module(module_name)
                if module:
                    # Check if module itself matches
                    if base_name == '*' or self._node_matches_name(module, base_name):
                        all_results.append(module)
                    # Find descendants
                    descendants = self._find_descendants(module, base_name)
                    if descendants:
                        all_results.extend(descendants)


            # Apply predicates
            if predicates:
                all_results = self._apply_predicates(all_results, predicates)

            # Continue navigation if there's more path
            if rest_path and all_results:
                segments = self._parse_path(rest_path)
                final_results = []
                for node in all_results:
                    result = self._navigate_segments(node, segments)
                    if result:
                        if isinstance(result, list):
                            final_results.extend(result)
                        else:
                            final_results.append(result)
                all_results = final_results

            if len(all_results) == 0:
                return None
            elif len(all_results) == 1:
                return all_results[0]
            return all_results

        # Try direct path lookup
        node = self.symbol_table.get_by_path(xpath)
        if node:
            return node

        # Try parsing as module/path
        parts = [p for p in xpath.split('/') if p]
        if not parts:
            return None

        # Handle XDM wildcard pattern: /AUTOSAR/TOP-LEVEL-PACKAGES/*/ELEMENTS/*
        # This is used by EB Tresos templates to enumerate all module definitions.
        # We detect paths where all non-wildcard segments are structural ARXML names
        # and the path ends with a wildcard, meaning "all modules in all packages".
        if '*' in parts:
            non_wildcard_parts = [p for p in parts if p != '*']
            all_structural = all(p.lower() in self._ARXML_STRUCTURAL for p in non_wildcard_parts)
            if all_structural:
                # Return virtual XDM element nodes for all registered modules.
                # Each node uses the module name as short_name (for correct sorting),
                # and carries _xdm_choice_value='MODULE-DEF' so that node:name()
                # returns 'MODULE-DEF' (matching EB Tresos XDM choice container behavior).
                # path includes module name as last segment for text:split extraction.
                from .symbol_table import ConfigurationNode
                result_nodes = []
                for mod_name in sorted(self.symbol_table.get_template_modules()):
                    mod_root = self.symbol_table.get_module(mod_name)
                    if mod_root:
                        actual_name = mod_root.short_name
                        virtual_node = ConfigurationNode(
                            short_name=actual_name,
                            node_type='xdm_element',
                            path=f'/AUTOSAR/{actual_name}',
                            children=[],
                        )
                        # Mark as XDM choice node: node:name() returns this value
                        virtual_node._xdm_choice_value = 'MODULE-DEF'
                        # Store reference to actual module root for downstream navigation
                        virtual_node._module_root = mod_root
                        result_nodes.append(virtual_node)
                return result_nodes if result_nodes else None

        # First part might be module name
        module = self.symbol_table.get_module(parts[0])
        if module:
            if len(parts) > 1:
                rest_xpath = '/'.join(parts[1:])
                segments = self._parse_path(rest_xpath)
                return self._navigate_segments(module, segments)
            return module

        # Handle ARXML-style absolute paths:
        #   /AUTOSAR/TOP-LEVEL-PACKAGES/{Package}/ELEMENTS/{Module}/rest/of/path
        # Strategy: scan path parts for a registered module name (skipping structural
        # ARXML wrapper elements), then navigate the remaining configuration path.
        for i, part in enumerate(parts):
            if part.lower() in self._ARXML_STRUCTURAL:
                continue
            module = self.symbol_table.get_module(part)
            if module:
                # Collect remaining path parts after the module name,
                # filtering out structural elements and the duplicated module
                # name that typically follows ELEMENTS in ARXML paths.
                rest_parts = parts[i + 1:]
                filtered = []
                skip_next_module_name = False
                
                # SPECIAL CASE: If the next part is EQUAL to the module name, 
                # always skip it once to handle /Spi/Spi/... paths
                if rest_parts and rest_parts[0].lower() == part.lower():
                    rest_parts = rest_parts[1:]

                for rp in rest_parts:
                    rp_lower = rp.lower()
                    if rp_lower in self._ARXML_STRUCTURAL:
                        if rp_lower == 'elements':
                            skip_next_module_name = True
                        continue
                    if skip_next_module_name and rp_lower == part.lower():
                        skip_next_module_name = False
                        continue
                    skip_next_module_name = False
                    filtered.append(rp)

                if not filtered:
                    return module

                rest_xpath = '/'.join(filtered)
                segments = self._parse_path(rest_xpath)
                return self._navigate_segments(module, segments)

        return None
    
    def _evaluate_relative(self, xpath: str, context_node: Optional['ConfigurationNode'] = None) -> Any:
        """Evaluate relative path from current context"""
        current = context_node or self.context_stack.current_node()
        if not current:
            return None

        # Strip leading ./
        if xpath.startswith('./'):
            xpath = xpath[2:]

        # Handle EB Tresos 'node:' prefix for child element navigation
        # Example: node:SentChannelConfigSet/*[1] → child::SentChannelConfigSet/*[1]
        if xpath.startswith('node:'):
            # Extract element name after 'node:'
            # Stop at '/' or '[' to handle predicates and following paths
            remaining = xpath[5:]  # Remove 'node:' prefix
            match = _RE_IDENT_START.match(remaining)
            if match:
                element_name = match.group(1)
                # Get the rest of the path after the element name
                rest_path = remaining[len(element_name):]
                # Reconstruct as standard child navigation
                if rest_path:
                    xpath = element_name + rest_path
                else:
                    xpath = element_name

        # Parse path segments with predicates
        segments = self._parse_path(xpath)
        return self._navigate_segments(current, segments)
    
    def _parse_path(self, xpath: str) -> List[dict]:
        """Parse path into segments with optional predicates.
        
        Returns list/tuple of {'name': str, 'predicates': list/tuple, 'axis': str}
        
        Supported axes:
        - child:: (default)
        - parent:: or ..
        - self:: or .
        - descendant:: or //
        - descendant-or-self::
        - ancestor::
        - ancestor-or-self::
        - following::
        - following-sibling::
        - preceding::
        - preceding-sibling::
        - attribute:: or @
        """
        if '$' not in xpath:
            return _parse_path_static_cached(xpath)

        segments = []
        
        # Handle descendant axis //
        if xpath.startswith('//'):
            xpath = xpath[2:]
            # First segment uses descendant axis
            first_segment_axis = 'descendant'
        else:
            first_segment_axis = 'child'
        
        # Split by / but preserve predicates
        parts = []
        current = ""
        bracket_depth = 0
        
        for char in xpath:
            if char == '[':
                bracket_depth += 1
                current += char
            elif char == ']':
                bracket_depth -= 1
                current += char
            elif char == '/' and bracket_depth == 0:
                if current:
                    parts.append(current)
                current = ""
            else:
                current += char
        if current:
            parts.append(current)
        
        
        # Axis patterns (order matters - longer patterns first)
        axis_patterns = [
            ('descendant-or-self::', 'descendant-or-self'),
            ('ancestor-or-self::', 'ancestor-or-self'),
            ('following-sibling::', 'following-sibling'),
            ('preceding-sibling::', 'preceding-sibling'),
            ('descendant::', 'descendant'),
            ('ancestor::', 'ancestor'),
            ('following::', 'following'),
            ('preceding::', 'preceding'),
            ('attribute::', 'attribute'),
            ('parent::', 'parent'),
            ('child::', 'child'),
            ('self::', 'self'),
        ]
        
        for i, part in enumerate(parts):
            axis = first_segment_axis if i == 0 else 'child'
            
            # Check for parent axis shorthand
            if part == '..':
                segments.append({'name': '..', 'predicates': [], 'axis': 'parent'})
                continue
            
            # Check for self axis shorthand
            if part == '.':
                segments.append({'name': '.', 'predicates': [], 'axis': 'self'})
                continue
            
            # Check for attribute shorthand @
            if part.startswith('@'):
                attr_name = part[1:]
                name, predicates = self._parse_segment(attr_name)
                segments.append({'name': name, 'predicates': predicates, 'axis': 'attribute'})
                continue
            
            # Check for explicit axis syntax
            part_lower = part.lower()
            for axis_prefix, axis_name in axis_patterns:
                if part_lower.startswith(axis_prefix):
                    axis = axis_name
                    part = part[len(axis_prefix):]
                    break
            
            # Parse name and predicates
            name, predicates = self._parse_segment(part)
            segments.append({'name': name, 'predicates': predicates, 'axis': axis})
        
        return segments
    
    def _parse_segment(self, segment: str) -> tuple:
        """Parse a single segment like 'Container[1]' or 'Param[@name="x"]'
        
        Handles:
        - Simple predicates: Container[1]
        - Multiple predicates: Item[@type='A'][@status='active']
        - Nested predicates: Container[Item[Value > 10]]
        - Variable references in name: {$nodeName}
        
        Returns (name, list_of_predicates)
        """
        predicates = []
        
        # Find the first '[' to separate name from predicates
        first_bracket = -1
        for i, c in enumerate(segment):
            if c == '[':
                first_bracket = i
                break
        
        if first_bracket == -1:
            # No predicates, check for variable substitution in name
            name = self._resolve_dynamic_name(segment)
            return name, []
        
        name = self._resolve_dynamic_name(segment[:first_bracket])
        predicate_str = segment[first_bracket:]
        
        # Extract all predicates with proper bracket matching
        i = 0
        while i < len(predicate_str):
            if predicate_str[i] == '[':
                # Find matching closing bracket
                depth = 1
                start = i + 1
                j = i + 1
                while j < len(predicate_str) and depth > 0:
                    if predicate_str[j] == '[':
                        depth += 1
                    elif predicate_str[j] == ']':
                        depth -= 1
                    j += 1
                
                if depth == 0:
                    # Extract predicate content (without brackets)
                    pred_content = predicate_str[start:j-1]
                    predicates.append(pred_content)
                    i = j
                else:
                    # Unbalanced brackets, skip
                    break
            else:
                i += 1
        
        return name, predicates
    
    def _resolve_dynamic_name(self, name: str) -> str:
        """Resolve dynamic path names like {$nodeName} or $varName.
        
        Supports:
        - {$varName} - Braced variable reference
        - Direct variable if name starts with $
        """
        name = name.strip()
        
        # Handle braced variable reference: {$varName}
        if name.startswith('{$') and name.endswith('}'):
            var_name = name[2:-1]
            if self.context_stack.has_variable(var_name):
                resolved = self.context_stack.get_variable(var_name)
                if isinstance(resolved, str):
                    return resolved
                elif hasattr(resolved, 'short_name'):
                    return resolved.short_name
            return name  # Return as-is if variable not found
        
        # Handle direct variable reference as name: $varName
        if name.startswith('$') and not '/' in name:
            var_name = name[1:]
            if self.context_stack.has_variable(var_name):
                resolved = self.context_stack.get_variable(var_name)
                if isinstance(resolved, str):
                    return resolved
                elif hasattr(resolved, 'short_name'):
                    return resolved.short_name
        
        return name
    
    def _navigate_segments(self, node: 'ConfigurationNode', segments: List[dict]) -> Any:
        """Navigate through path segments from a starting node"""
        # Safety check: ensure node is a valid ConfigurationNode, not a primitive type
        if node is None:
            current = []
        elif hasattr(node, 'node_type') or hasattr(node, 'short_name') or hasattr(node, 'containers') or hasattr(node, 'parameter_values'):
            current = [node]
        elif isinstance(node, list):
            # Filter out any non-node items from the list
            current = [n for n in node if hasattr(n, 'node_type') or hasattr(n, 'short_name') or hasattr(n, 'containers') or hasattr(n, 'parameter_values')]
        else:
            # Primitive type (bool, int, str) - cannot navigate
            return None

        prev_axis = None  # axis of the previously-processed segment (for parent-axis gating)
        for segment in segments:
            if not current:
                return None

            next_nodes = []
            axis = segment['axis']
            name = segment['name']
            predicates = segment['predicates']


            for n in current:

                if axis == 'parent':
                    curr = n.parent
                    # EB Tresos XDM behavior: '..' visits actual parent nodes
                    # INCLUDING collection wrappers. Templates count wrappers
                    # as real hops, e.g., ./../../../.. from OsTaskResourceLock_0
                    # counts 4 hops through wrappers to reach the OsTask instance.
                    if curr:
                        next_nodes.append(curr)
                    else:
                        # At the module root, '..' stays at root
                        next_nodes.append(n)
                        
                elif axis == 'self':
                    if name == '*' or name == '.' or self._node_matches_name(n, name):
                        next_nodes.append(n)
                        
                elif axis == 'descendant':
                    next_nodes.extend(self._find_descendants(n, name))
                    
                elif axis == 'descendant-or-self':
                    # Include self if matches
                    if name == '*' or self._node_matches_name(n, name):
                        next_nodes.append(n)
                    # Then find descendants
                    next_nodes.extend(self._find_descendants(n, name))
                    
                elif axis == 'ancestor':
                    next_nodes.extend(self._find_ancestors(n, name))
                    
                elif axis == 'ancestor-or-self':
                    # Include self if matches
                    if name == '*' or self._node_matches_name(n, name):
                        next_nodes.append(n)
                    # Then find ancestors
                    next_nodes.extend(self._find_ancestors(n, name))
                    
                elif axis == 'following-sibling':
                    next_nodes.extend(self._find_following_siblings(n, name))
                    
                elif axis == 'preceding-sibling':
                    next_nodes.extend(self._find_preceding_siblings(n, name))
                    
                elif axis == 'following':
                    next_nodes.extend(self._find_following(n, name))
                    
                elif axis == 'preceding':
                    next_nodes.extend(self._find_preceding(n, name))
                    
                elif axis == 'attribute':
                    # In AUTOSAR context, attributes are treated as properties
                    # @name typically refers to short_name
                    if name == 'name':
                        next_nodes.append(n.short_name if hasattr(n, 'short_name') else str(n))
                    elif name == 'index':
                        # EB Tresos compatibility: @index returns the loop iteration
                        # index from the context stack if the node matches an enclosing
                        # loop's context node. This handles patterns like ../../@index
                        # where the intent is to get the outer loop's index.
                        loop_index = self._find_context_loop_index(n)
                        if loop_index is not None:
                            next_nodes.append(loop_index)
                        else:
                            next_nodes.append(getattr(n, 'index', 0))
                    elif hasattr(n, name):
                        next_nodes.append(getattr(n, name))
                        
                else:  # child axis (default)
                    n_children = []
                    if hasattr(n, 'children'):
                        n_children = n.children
                    else:
                        if hasattr(n, 'containers'):
                            n_children = n_children + list(n.containers)
                        if hasattr(n, 'sub_containers'):
                            n_children = n_children + list(n.sub_containers)
                        if hasattr(n, 'parameter_values') and isinstance(n.parameter_values, dict):
                            n_children = n_children + list(n.parameter_values.values())

                    if name == '*':
                        children = n.get_children_list() if hasattr(n, 'get_children_list') else n_children
                        if children:
                            for c in children:
                                if getattr(c, 'is_wrapper', False):
                                    # EB Tresos compatibility: Expand wrapper nodes
                                    # to their instance children. Our config tree uses
                                    # wrappers to group multi-instance containers (e.g.
                                    # OsTask, OsCounter) but EB templates expect to
                                    # iterate over instances directly with ./* wildcards.
                                    next_nodes.extend(c.get_children_list())
                                else:
                                    next_nodes.append(c)
                        elif hasattr(n, 'node_type') and n.node_type == 'parameter' and not getattr(n, 'is_wrapper', False) \
                                and getattr(n, 'value', None) is not None:
                            # EB Tresos compatibility: param/*[1] on a simple parameter
                            # (leaf node with no children) returns the parameter itself.
                            # This allows patterns like GptNotification/*[1] to retrieve
                            # the parameter value.
                            # But NOT for empty wrapper nodes (multi-valued with 0 entries),
                            # nor for a parameter without a configured value: that is an
                            # empty v:lst (MAX=1) in EB, so count(OcuHardwareTriggeredAdc/*)
                            # is 0 there.
                            next_nodes.append(n)
                    elif name == '.':
                        next_nodes.append(n)
                    elif name in ('SHORT-NAME', 'NAME', '@name'):
                        if hasattr(n, 'short_name'):
                            next_nodes.append(n.short_name)
                    elif name == 'DEFINITION-NAME':
                        if hasattr(n, 'definition_ref') and n.definition_ref:
                            next_nodes.append(n.definition_ref.split('/')[-1])
                    elif name == 'DEFINITION-REF':
                        if hasattr(n, 'definition_ref') and n.definition_ref:
                            next_nodes.append(n.definition_ref)
                    else:  # child axis (default)
                        found_current_node = False

                        # A. EPC / Multi-instance Surrogate Fallback
                        if name != '*':
                            active_instances = []
                            for c_node in n_children:
                                c_short = getattr(c_node, 'short_name', '')
                                c_def = getattr(c_node, 'definition_ref', None)
                                c_def_last = c_def.split('/')[-1] if c_def else ''
                                
                                is_multi = False
                                if c_short and c_short.startswith(name + "_"):
                                    is_multi = True
                                elif c_def_last == name and c_short != name:
                                    is_multi = True
                                    
                                if is_multi:
                                    active_instances.append(c_node)
                                    
                            if active_instances:
                                from .symbol_table import ConfigurationNode
                                surrogate = ConfigurationNode(
                                    short_name=name,
                                    node_type="container",
                                    path=f"{getattr(n, 'path', '')}/{name}",
                                    parent=n,
                                    is_wrapper=True
                                )
                                surrogate.children = active_instances
                                for inst in active_instances:
                                    inst.parent = surrogate
                                surrogate._children_by_name = {c.short_name: c for c in active_instances}
                                
                                next_nodes.append(surrogate)
                                found_current_node = True

                        # B. Mock node parameter/reference dictionary fallback
                        if not found_current_node and name != '*':
                            if hasattr(n, 'parameter_values') and isinstance(n.parameter_values, dict) and name in n.parameter_values:
                                next_nodes.append(n.parameter_values[name])
                                found_current_node = True
                            elif hasattr(n, 'reference_values') and isinstance(n.reference_values, dict) and name in n.reference_values:
                                next_nodes.append(n.reference_values[name])
                                found_current_node = True
                        
                        # 1. Direct children
                        if not found_current_node:
                            for c_node in n_children:
                                def_name = c_node.definition_ref.split('/')[-1] if getattr(c_node, 'definition_ref', None) else ""
                                if name == '*' or getattr(c_node, 'short_name', '') == name or def_name == name:
                                    next_nodes.append(c_node)
                                    found_current_node = True
                        
                        # 2. Case-insensitive fallback (if nothing found yet)
                        if not found_current_node:
                            for c_node in n_children:
                                def_name = c_node.definition_ref.split('/')[-1] if getattr(c_node, 'definition_ref', None) else ""
                                if getattr(c_node, 'short_name', '').lower() == name.lower() or def_name.lower() == name.lower():
                                    next_nodes.append(c_node)
                                    found_current_node = True
                        
                        # 3. EB Tresos implicit instance traversal (if still nothing found).
                        # Skipped right after a parent-axis ('..') step: a relative child step
                        # like ../../Foo that climbed to an intermediate container must resolve
                        # EMPTY when Foo is absent there, not dive into a sub-container's
                        # instances (this is the Dma ../../DmaTransferId / ../../DmaChShadowId
                        # case). Forward navigation (prev_axis != 'parent') still dives normally,
                        # preserving the implicit-instance behavior Lin/Port/etc. rely on.
                        if not found_current_node and prev_axis != 'parent':
                            for c_node in n_children:
                                if getattr(c_node, 'node_type', '') == 'container':
                                    sub = c_node.get_child(name) if hasattr(c_node, 'get_child') else None
                                    if sub:
                                        next_nodes.append(sub)
                                        found_current_node = True
                                        break
                                    if getattr(c_node, 'short_name', '') == getattr(n, 'short_name', ''):
                                        c_node_children = c_node.children if hasattr(c_node, 'children') else []
                                        for cc_node in c_node_children:
                                            if getattr(cc_node, 'node_type', '') == 'container':
                                                actual_cc = cc_node
                                                while True:
                                                    inner = actual_cc.get_child(actual_cc.short_name) if hasattr(actual_cc, 'get_child') else None
                                                    if inner and inner is not actual_cc and getattr(inner, 'node_type', '') == 'container':
                                                        actual_cc = inner
                                                    else:
                                                        break
                                                sub = actual_cc.get_child(name) if hasattr(actual_cc, 'get_child') else None
                                                if sub:
                                                    next_nodes.append(sub)
                                                    found_current_node = True
                                                    break
                                        if found_current_node:
                                            break

                        # 3b. Context-aware deep search in TYPE wrappers (if still nothing found).
                        # Also skipped right after a parent-axis step, for the same reason as
                        # section 3 above (do not dive into wrapper instances for a name that is
                        # absent on a parent-axis-reached intermediate container).
                        if not found_current_node and prev_axis != 'parent':
                            for c_node in n_children:
                                c_node_children = c_node.children if hasattr(c_node, 'children') else []
                                if (getattr(c_node, 'node_type', '') == 'container' and
                                        getattr(c_node, 'is_wrapper', False) and
                                        c_node_children):
                                    preferred = self._find_context_instance_for_child(c_node)
                                    if preferred is not None:
                                        deep_sub = preferred.get_child(name) if hasattr(preferred, 'get_child') else None
                                        if deep_sub:
                                            next_nodes.append(deep_sub)
                                            found_current_node = True
                                            break
                                    else:
                                        for inst in c_node_children:
                                            if hasattr(inst, 'get_child'):
                                                deep_sub = inst.get_child(name)
                                                if deep_sub:
                                                    next_nodes.append(deep_sub)
                                                    found_current_node = True
                                                    break

                        # 5. Self-match Fallback for redundant wildcards
                        # Handle cases like Container/*/Child where * matched Child itself
                        if not found_current_node:
                             def_name = n.definition_ref.split('/')[-1] if hasattr(n, 'definition_ref') and n.definition_ref else ""
                             # Also check against "short_name_path" style if needed, but simple short_name is usually enough
                             if n.short_name == name or def_name == name:
                                 next_nodes.append(n)
                                 found_current_node = True

                        # 6. Module-root fallback for cross-container navigation
                        # EB Tresos templates use patterns like ../../OsTask/* from
                        # inside OsAppTaskRef loops. Without wrapper-skipping in '..',
                        # ../../ from OsAppTaskRef_0 lands on OsApplication_1, not Os
                        # module root. OsTask is a sibling container at module root level.
                        # Search module root's children as a last resort.
                        if not found_current_node and name != '*':
                            module_root = n
                            while module_root.parent is not None:
                                module_root = module_root.parent
                            if module_root is not n:  # Not already at module root
                                module_root_children = module_root.children if hasattr(module_root, 'children') else []
                                for c_node in module_root_children:
                                    c_def = c_node.definition_ref.split('/')[-1] if getattr(c_node, 'definition_ref', None) else ""
                                    if c_node.short_name == name or c_def == name:
                                        next_nodes.append(c_node)
                                        found_current_node = True
                                        break

            # Apply predicates
            current = self._apply_predicates(next_nodes, predicates)
            prev_axis = axis

        # Return single node or list
        if len(current) == 0:
            return None
        elif len(current) == 1:
            node = current[0]
            # EB Tresos: if the result is a container instance matched by definition-ref
            # and it has a parameter child with the same name as the last path segment,
            # prefer the parameter. This handles the pattern where container and parameter
            # share the same name (e.g., IomClkConfiguration/IomClkConfiguration).
            if hasattr(node, 'node_type') and node.node_type == 'container' and segments:
                last_name = segments[-1]['name']
                if last_name and last_name != '*':
                    param_child = node.get_child(last_name)
                    if param_child and hasattr(param_child, 'node_type') and param_child.node_type == 'parameter':
                        return self._unwrap_result(param_child)
            
            return node
        else:
            return current
    
    def _navigate_path(self, node: 'ConfigurationNode', parts: List[str]) -> Any:
        """Simple path navigation (legacy support)"""
        current = node
        for part in parts:
            if not current:
                return None
            if part == '..':
                current = current.parent
            else:
                current = current.get_child(part)
        return current
    
    def _find_descendants(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find all descendants matching name (// axis)"""
        results = []
        
        for child in node.children:
            if name == '*' or self._node_matches_name(child, name):
                results.append(child)
            results.extend(self._find_descendants(child, name))
        
        return results
    
    def _node_matches_name(self, node: 'ConfigurationNode', name: str) -> bool:
        """Check if a node matches the given name (including definition name)."""
        if name == '*':
            return True
        if node.short_name == name:
            return True
        if node.definition_ref:
            def_name = node.definition_ref.split('/')[-1]
            if def_name == name:
                return True
        # Case-insensitive fallback
        if node.short_name.lower() == name.lower():
            return True
        return False
    
    def _find_context_loop_index(self, node) -> 'Optional[int]':
        """Find the loop index from context stack for a node reached via parent navigation.

        In EB Tresos, when evaluating ../../@index inside a nested loop,
        the @index should return the enclosing loop's iteration index for the
        container that matches the navigation target.

        We search the context stack in two passes (skipping current scope):
        1. First pass: DIRECT matches only (ctx_node IS node)
        2. Second pass: parent-chain matches (ctx_node's parent wrapper chain reaches node)

        Two-pass ordering ensures that a direct match at an outer scope wins over
        a parent-chain match at an inner scope. For example, when evaluating
        ../../@index from OsAppCounterRef inside OsAppIsrRef loop, the navigated
        node is OsApplication_X. Direct match finds OsApplication loop (scope 1)
        instead of OsAppIsrRef loop (scope 2, matched via parent-chain).
        """
        if not hasattr(self, 'context_stack') or not self.context_stack:
            return None

        stack = self.context_stack._stack

        # Pass 1: Direct matches only (most reliable)
        for i in range(len(stack) - 2, -1, -1):
            scope = stack[i]
            if scope.loop_index < 0:
                continue  # Not a loop scope
            ctx_node = scope.context_node
            if ctx_node is not None and ctx_node is node:
                return scope.loop_index

        # Pass 2: Parent-chain matches (fallback for wrapper navigation)
        for i in range(len(stack) - 2, -1, -1):
            scope = stack[i]
            if scope.loop_index < 0:
                continue
            ctx_node = scope.context_node
            if ctx_node is None:
                continue
            # Check if ctx_node is a child of a wrapper that is a child of `node`
            # (e.g., node=Os, ctx_node=OsApplication_0, wrapper OsApplication is child of Os)
            if hasattr(ctx_node, 'parent') and ctx_node.parent:
                ctx_parent = ctx_node.parent
                # If ctx_node's real parent (skipping wrappers) matches `node`
                while ctx_parent and getattr(ctx_parent, 'is_wrapper', False):
                    ctx_parent = ctx_parent.parent
                if ctx_parent is node:
                    return scope.loop_index
        
        return None

    def _find_context_instance_for_child(self, wrapper_node: 'ConfigurationNode') -> 'Optional[ConfigurationNode]':
        """Find the active instance of wrapper_node using the context stack.

        Used by Section 3b of _navigate_segments when navigating from module root
        into a TYPE wrapper (e.g., OsApplication wrapper containing OsApplication_0..3).
        Scans the context stack to find which instance is currently being processed
        in an outer loop, so we return that instance's child instead of defaulting
        to the first instance.

        Example: while inside [!LOOP "OsAppTaskRef/*"!] (outer: [!LOOP "OsApplication/*"!]),
        navigating '../../OsApplicationCoreRef' reaches Os root, then enters OsApplication
        wrapper. The context stack shows OsApplication_3 is the outer loop's context, so
        we return OsApplication_3 instead of OsApplication_0.
        """
        if not hasattr(self, 'context_stack') or not self.context_stack:
            return None
        try:
            stack = self.context_stack._stack
            instance_ids = {id(c) for c in wrapper_node.children if hasattr(c, 'node_type')}
            if not instance_ids:
                return None
            # Search context stack from innermost to outermost scope
            for i in range(len(stack) - 1, -1, -1):
                scope = stack[i]
                ctx_node = scope.context_node
                if ctx_node is None:
                    continue
                # Direct match: ctx_node is one of the wrapper's instance children
                if id(ctx_node) in instance_ids:
                    return ctx_node
                # Ancestor match: walk up ctx_node's parent chain to find an instance child
                p = ctx_node.parent
                while p is not None:
                    if id(p) in instance_ids:
                        return p
                    p = p.parent
        except Exception:
            pass
        return None

    def _find_ancestors(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find all ancestors matching name (ancestor:: axis)."""
        results = []
        current = node.parent
        while current:
            if name == '*' or self._node_matches_name(current, name):
                results.append(current)
            current = current.parent
        return results
    
    def _find_following_siblings(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find following siblings matching name (following-sibling:: axis)."""
        results = []
        if not node.parent:
            return results
        
        # Get all siblings (children of parent)
        siblings = list(node.parent.children)
        
        # Find current node's position
        try:
            current_idx = siblings.index(node)
        except ValueError:
            return results
        
        # Get all siblings after current
        for sibling in siblings[current_idx + 1:]:
            if name == '*' or self._node_matches_name(sibling, name):
                results.append(sibling)
        
        return results
    
    def _find_preceding_siblings(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find preceding siblings matching name (preceding-sibling:: axis)."""
        results = []
        if not node.parent:
            return results
        
        # Get all siblings (children of parent)
        siblings = list(node.parent.children)
        
        # Find current node's position
        try:
            current_idx = siblings.index(node)
        except ValueError:
            return results
        
        # Get all siblings before current (in reverse order for XPath semantics)
        for sibling in reversed(siblings[:current_idx]):
            if name == '*' or self._node_matches_name(sibling, name):
                results.append(sibling)
        
        return results
    
    def _find_following(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find all following nodes (following:: axis).
        
        Following nodes are nodes that appear after the current node in document order,
        excluding the current node's descendants.
        """
        results = []
        
        def collect_following(n, started=False):
            """Recursively collect following nodes."""
            if not n.parent:
                return
            
            siblings = list(n.parent.children)
            try:
                current_idx = siblings.index(n)
            except ValueError:
                return
            
            # Collect all nodes after current sibling
            for sibling in siblings[current_idx + 1:]:
                if name == '*' or self._node_matches_name(sibling, name):
                    results.append(sibling)
                # Also collect all descendants of following siblings
                results.extend(self._find_descendants(sibling, name))
            
            # Recurse to parent
            collect_following(n.parent)
        
        collect_following(node)
        return results
    
    def _find_preceding(self, node: 'ConfigurationNode', name: str) -> List['ConfigurationNode']:
        """Find all preceding nodes (preceding:: axis).
        
        Preceding nodes are nodes that appear before the current node in document order,
        excluding the current node's ancestors.
        """
        results = []
        
        def collect_preceding(n):
            """Recursively collect preceding nodes."""
            if not n.parent:
                return
            
            siblings = list(n.parent.children)
            try:
                current_idx = siblings.index(n)
            except ValueError:
                return
            
            # Collect all nodes before current sibling (in reverse document order)
            for sibling in reversed(siblings[:current_idx]):
                # First collect all descendants (they come after the sibling itself)
                for desc in reversed(self._find_descendants(sibling, name)):
                    results.append(desc)
                # Then the sibling itself
                if name == '*' or self._node_matches_name(sibling, name):
                    results.append(sibling)
            
            # Recurse to parent (but don't include parent - it's an ancestor)
            collect_preceding(n.parent)
        
        collect_preceding(node)
        return results
    
    def _apply_predicates(self, nodes: List['ConfigurationNode'], predicates: List[str]) -> List['ConfigurationNode']:
        """Apply predicate filters to node list.

        Also handles simple lists (e.g., from text:split) when the predicate is a numeric index.
        """
        result = nodes

        for pred in predicates:
            pred = pred.strip()

            # Numeric index [1], [2], etc.
            if pred.isdigit():
                idx = int(pred) - 1  # XPath is 1-indexed
                if 0 <= idx < len(result):
                    result = [result[idx]]
                else:
                    result = []
                continue

            # last() function
            if pred == 'last()' or pred == 'last':
                result = [result[-1]] if result else []
                continue

            # Try to evaluate the predicate as an expression that returns a number.
            # This handles: [num:i($ModuleIndex)], [($LPUIndex) + num:i(1)],
            # [$ModeIndex+1], [0+1], etc.
            # Fix 17: Removed the overly restrictive '(' in pred gate so that
            # simple arithmetic predicates like $var+1 are also evaluated.
            if not self._is_condition(pred):
                try:
                    # Evaluate the predicate expression
                    eval_result = self.evaluate(pred)

                    # If XPath evaluate failed, try predicate expression evaluator
                    # which handles arithmetic like ($var) + num:i(1)
                    if eval_result is None:
                        eval_result = self._evaluate_predicate_expression(pred)
                        # Convert numeric strings from expression evaluator
                        if isinstance(eval_result, str):
                            try:
                                eval_result = float(eval_result)
                                if eval_result == int(eval_result):
                                    eval_result = int(eval_result)
                            except (ValueError, TypeError):
                                pass

                    # Fix: Ensure boolean results are NOT treated as numeric indices
                    if isinstance(eval_result, bool):
                         # If it evaluates to boolean (e.g. dynamic == 'value'),
                         # fall through to normal filtering below
                         pass
                    elif isinstance(eval_result, (int, float)):
                        idx = int(eval_result) - 1  # XPath is 1-indexed
                        if 0 <= idx < len(result):
                            result = [result[idx]]
                        else:
                            result = []
                        continue
                    elif isinstance(eval_result, str) and _RE_PURE_VAR.match(pred):
                        # A variable holds a string (EB): the predicate is a boolean,
                        # true for every node when the string is not empty
                        if not eval_result:
                            result = []
                        continue
                except:
                    pass  # Fall through to other predicate handling

            # Attribute filter [@name='value']
            attr_match = _RE_ATTR_EQ.match(pred) if '@' in pred else None
            if attr_match:
                attr_name = attr_match.group(1)
                attr_value = attr_match.group(2)
                result = [n for n in result if self._check_attribute(n, attr_name, attr_value)]
                continue

            # General condition - evaluate as boolean per-node
            # Must set position/last context variables so position() works in predicates
            new_result = []
            for idx, n in enumerate(result, 1):
                self.context_stack.push(n)
                self.context_stack.set_variable('position', idx)
                self.context_stack.set_variable('last', len(result))
                try:
                    if self._evaluate_predicate_condition(n, pred):
                        new_result.append(n)
                finally:
                    self.context_stack.pop()
            result = new_result

        return result
    
    def _check_attribute(self, node: 'ConfigurationNode', attr: str, value: str) -> bool:
        """Check if node has attribute matching value"""
        if attr == 'name':
            return node.short_name == value
        if attr == 'path':
            return node.path == value
        if attr == 'type':
            return node.node_type == value
        
        # Check in children (for parameter-like access)
        child = node.get_child(attr)
        if child:
            return str(child.get_value()) == value
        
        return False
    
    def _evaluate_predicate_expression(self, expr: str, context_node: 'ConfigurationNode' = None) -> Any:
        """Evaluate an expression within a predicate context.
        
        This method handles complex expressions like:
        - $Base + 1
        - num:i($Value) * 2
        - string-length(Name)
        - node:value(./Child)
        """
        expr = expr.strip()
        
        # Handle quoted strings
        if ebv.is_quoted_literal(expr):
            return expr[1:-1]

        # Handle arithmetic expressions: $a + $b, num:i($x) * 2, etc.
        # Check for + and - first (lowest precedence)
        pos, length, py_op = _find_pred_arith_op_cached(expr, 0)
        if pos > 0:  # pos > 0 to avoid matching unary minus
            left = expr[:pos].strip()
            right = expr[pos + length:].strip()
            if left and right:
                left_val = self._evaluate_predicate_expression(left, context_node)
                right_val = self._evaluate_predicate_expression(right, context_node)
                try:
                    left_num = float(left_val) if left_val is not None else 0
                    right_num = float(right_val) if right_val is not None else 0
                    if py_op == '+':
                        return left_num + right_num
                    elif py_op == '-':
                        return left_num - right_num
                except (ValueError, TypeError) as e:
                    pass
        
        # Check for *, div, mod (higher precedence)
        pos, length, py_op = _find_pred_arith_op_cached(expr, 1)
        if pos >= 0:
            left = expr[:pos].strip()
            right = expr[pos + length:].strip()
            if left and right:
                left_val = self._evaluate_predicate_expression(left, context_node)
                right_val = self._evaluate_predicate_expression(right, context_node)
                try:
                    left_num = float(left_val) if left_val is not None else 0
                    right_num = float(right_val) if right_val is not None else 0
                    if py_op == '*':
                        return left_num * right_num
                    elif py_op == '/':
                        return left_num / right_num if right_num != 0 else 0
                    elif py_op == '%':
                        return left_num % right_num if right_num != 0 else 0
                except (ValueError, TypeError) as e:
                    pass

        # Handle pure numbers (XPath numbers are Doubles)
        if ebv.NUMBER_LITERAL_RE.match(expr):
            return float(expr)

        # Handle @attribute expressions (XPath node attributes like @index)
        if expr.startswith('@'):
            attr_name = expr[1:]
            if context_node is not None and hasattr(context_node, attr_name):
                return getattr(context_node, attr_name)
            return None

        # Handle parenthesized expression: (expr)
        if expr.startswith('(') and expr.endswith(')'):
            depth = 0
            balanced = True
            for i, c in enumerate(expr):
                if c == '(': depth += 1
                elif c == ')': depth -= 1
                if depth == 0 and i < len(expr) - 1:
                    balanced = False
                    break
            if balanced:
                return self._evaluate_predicate_expression(expr[1:-1].strip(), context_node)

        # Handle variable references (only pure $var or $var/path, not $var - 1)
        if expr.startswith('$'):
            var_match = _RE_VAR_PATH.match(expr)
            if var_match:
                var_name = var_match.group(1)
                remainder = var_match.group(2).strip()
                if not remainder:
                    if self.context_stack.has_variable(var_name):
                        return self.context_stack.get_variable(var_name)
                    return None
                elif remainder.startswith('/'):
                    var_val = self.context_stack.get_variable(var_name)
                    if hasattr(var_val, 'node_type'):
                        return self._evaluate_relative(remainder[1:], var_val)
                    return None

        # Handle relative contexts
        if expr == '.':
            return context_node
        elif expr == '..':
            return context_node.parent if hasattr(context_node, 'parent') else None
        elif expr.startswith('./'):
            result = self._evaluate_relative(expr[2:], context_node)
            if hasattr(result, 'get_value'):
                return result.get_value()
            return result

        # Context push/pop for evaluate
        if context_node:
            self.context_stack.push(context_node)
        try:
            return self.evaluate(expr)
        finally:
            if context_node:
                self.context_stack.pop()
    
    def _evaluate_predicate_condition(self, node: 'ConfigurationNode', condition: str) -> bool:
        """Evaluate a predicate condition in context of a node.

        Supports:
        - Simple existence check: [ParamName]
        - Equality: [ParamName = 'Value'], [ParamName = 0], [ParamName = num:i($var)]
        - Inequality: [ParamName != 'Value']
        - Numeric comparisons: [ParamName > 5], [ParamName > $Base + 1]
        - Function-based comparisons: [string-length(Name) > 5], [string:length(node:name(.)) > 5]
        """
        import re

        # Handle primitive values (like strings from text:split)
        is_node = hasattr(node, 'get_child')

        # Logical operators of the predicate itself ('or' binds loosest), then a
        # parenthesized condition; the comparisons below see one operand pair only
        stripped = condition.strip()
        for word in ('or', 'and'):
            pos = self._find_word_outside_context(stripped, word)
            if pos != -1:
                left = self._evaluate_predicate_condition(node, stripped[:pos])
                if word == 'or' and left:
                    return True
                if word == 'and' and not left:
                    return False
                return self._evaluate_predicate_condition(node, stripped[pos + len(word):])
        if stripped.startswith('(') and stripped.endswith(')') and self._is_wrapped_in_parens(stripped):
            return self._evaluate_predicate_condition(node, stripped[1:-1])

        # position() call
        if stripped == 'position()':
             return self.context_stack.get_variable('position') if self.context_stack.has_variable('position') else 1

        # position() comparison like [position() = 1] or [position()-1 = 0]
        pos_match = _RE_POS_CMP.match(condition) if 'position' in condition else None
        if pos_match:
            offset_str = pos_match.group(1) or "+0"
            op = pos_match.group(2)
            val = int(pos_match.group(3))
            
            curr_pos = self.context_stack.get_variable('position') if self.context_stack.has_variable('position') else 1
            expr = f"{curr_pos}{offset_str}"
            try:
                actual = eval(expr)
                if op == '=' or op == '==': return actual == val
                if op == '!=': return actual != val
                if op == '>': return actual > val
                if op == '<': return actual < val
                if op == '>=': return actual >= val
                if op == '<=': return actual <= val
            except:
                pass

        op_pos, op = _find_comparison_op_cached(condition)
        
        if op_pos != -1 and op:
            left_expr = condition[:op_pos].strip()
            right_expr = condition[op_pos + len(op):].strip()
            
            # XPath 1.0 comparison; a location path is a node-set relative to the node
            left_val = self._comparison_operand(left_expr, node)
            right_val = self._comparison_operand(right_expr, node)
            return ebv.compare(op, left_val, right_val)
        
        # Check for function calls and evaluate as boolean
        condition_stripped = stripped
        if '(' in condition_stripped and ')' in condition_stripped:
            # Check if it looks like a function call: identifier(args)
            if _RE_FUNC_CALL.match(condition_stripped):
                result = self._evaluate_predicate_expression(condition_stripped, node)
                if isinstance(result, bool):
                    return result
                if result is None:
                    return False
                if isinstance(result, (int, float)):
                    return result != 0
                if isinstance(result, str):
                    return result.lower() not in ('false', '', '0')
                return bool(result)
        
        # Nested XPath predicate: Item[Value > 10] or child[grandchild = 'x']
        # Check if condition contains a path with predicates
        if '[' in condition_stripped and ']' in condition_stripped and is_node:
            # Push the current node as context and evaluate the nested path
            try:
                self.context_stack.push(node)
                result = self.evaluate(condition_stripped)
                self.context_stack.pop()
                
                # If result is non-empty list or non-None, the predicate is true
                if isinstance(result, list):
                    return len(result) > 0
                return result is not None
            except:
                self.context_stack.pop()
                return False
        
        # Simple existence check: [ParamName]
        if is_node:
            # First check as direct child access
            child = node.get_child(condition_stripped)
            if child:
                val = child.get_value()
                if val is None:
                    return False
                if isinstance(val, bool):
                    return val
            # Try evaluating as a relative XPath from this node
            if '/' in condition_stripped or condition_stripped.startswith('.'):
                try:
                    self.context_stack.push(node)
                    result = self.evaluate(condition_stripped)
                    self.context_stack.pop()
                    
                    if isinstance(result, list):
                        return len(result) > 0
                    return result is not None
                except:
                    self.context_stack.pop()
                    return False
        
        return False

