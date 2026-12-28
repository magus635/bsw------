"""
Generic Resource Mapper
Universal mapping engine that uses rules to map chip resources to AUTOSAR configuration
"""
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Any, Optional, Tuple
import re
import ast
import operator as _op

from ..config_manager import PreLockedError
from ..model import definition_refs as defrefs
from ..model.configuration_model import apply_reference_value_atomic
from .generic_resource import ChipDefinition, GenericResourceDef
from .mapping_rule import (
    MappingRule, ContainerRule, ParameterMapping,
    MappingRuleLoader, get_default_rule_loader
)

# ---------------------------------------------------------------------------
# AST-based safe expression evaluator (replaces eval() in _evaluate_condition)
# Only allows: literals, arithmetic (+−×÷), comparisons, boolean ops (and/or/not).
# Function calls, attribute access, imports, and name lookups are all rejected.
# ---------------------------------------------------------------------------
_SAFE_BINOPS = {
    ast.Add: _op.add, ast.Sub: _op.sub,
    ast.Mult: _op.mul, ast.Div: _op.truediv, ast.FloorDiv: _op.floordiv,
    ast.Mod: _op.mod,
}
_SAFE_CMPOPS = {
    ast.Eq: _op.eq, ast.NotEq: _op.ne,
    ast.Lt: _op.lt, ast.LtE: _op.le,
    ast.Gt: _op.gt, ast.GtE: _op.ge,
}


def _safe_ast_eval(expr: str) -> Any:
    """Evaluate a pure-literal arithmetic/comparison expression via AST (no exec/eval)."""
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return not _eval(node.operand)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -_eval(node.operand)
        if isinstance(node, ast.BoolOp):
            values = [_eval(v) for v in node.values]
            if isinstance(node.op, ast.And):
                result = values[0]
                for v in values[1:]:
                    result = result and v
                return result
            if isinstance(node.op, ast.Or):
                result = values[0]
                for v in values[1:]:
                    result = result or v
                return result
        if isinstance(node, ast.BinOp):
            fn = _SAFE_BINOPS.get(type(node.op))
            if fn is None:
                raise ValueError(f"Unsupported operator: {type(node.op).__name__}")
            return fn(_eval(node.left), _eval(node.right))
        if isinstance(node, ast.Compare):
            left = _eval(node.left)
            for cmp_op, comparator in zip(node.ops, node.comparators):
                fn = _SAFE_CMPOPS.get(type(cmp_op))
                if fn is None:
                    raise ValueError(f"Unsupported comparator: {type(cmp_op).__name__}")
                right = _eval(comparator)
                if not fn(left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.List):
            return [_eval(elt) for elt in node.elts]
        if isinstance(node, ast.Tuple):
            return tuple(_eval(elt) for elt in node.elts)
        if isinstance(node, ast.Call):
            if (isinstance(node.func, ast.Name) and node.func.id == "range"
                    and not node.keywords and 1 <= len(node.args) <= 3):
                args = [_eval(a) for a in node.args]
                if all(isinstance(a, int) and not isinstance(a, bool) for a in args):
                    r = range(*args)
                    if len(r) > 4096:
                        raise ValueError(f"range() too large: {len(r)}")
                    return r
            raise ValueError(f"Unsupported function call: {ast.dump(node.func)}")
        raise ValueError(f"Unsupported AST node: {type(node).__name__}")

    tree = ast.parse(expr, mode='eval')
    return _eval(tree)


class MappingActionType(Enum):
    """Type of mapping action"""
    CREATE_CONTAINER = "create_container"
    SET_PARAMETER = "set_parameter"
    SET_REFERENCE = "set_reference"


@dataclass
class MappingAction:
    """A single hardware mapping action"""
    action_type: MappingActionType
    module: str
    container_path: str
    parameter_name: Optional[str] = None
    value: Any = None
    description: str = ""
    container_def_path: Optional[str] = None
    path_template: Optional[str] = None
    container_def_path_explicit: Optional[bool] = None

    def __str__(self):
        if self.action_type == MappingActionType.CREATE_CONTAINER:
            return f"[CREATE] {self.container_path}"
        elif self.action_type == MappingActionType.SET_PARAMETER:
            return f"  [SET] {self.parameter_name} = {self.value}"
        else:
            return f"  [REF] {self.parameter_name} -> {self.value}"


@dataclass
class _LevelMatch:
    status: str  # "ok" | "not_found" | "no_def" | "conflict" | "ambiguous" | "invalid_def_path"
    container: Any = None
    container_def: Any = None
    reason: str = ""


@dataclass
class _TargetResolution:
    status: str  # "ok" | "not_found" | "no_def" | "conflict" | "ambiguous" | "invalid_def_path"
    container: Any = None
    container_def: Any = None
    parent: Any = None
    reason: str = ""


@dataclass
class MappingResult:
    """Result of applying mapping actions.

    ``errors`` holds structured diagnostics for every failed action so callers
    (UI, generator, tests) can surface *what* went wrong instead of only seeing
    an opaque ``failed`` count. ``skip_reasons`` records structured diagnostics
    for skipped actions (missing parent, blocked dependency, PRE lock, etc.).
    """
    applied: int = 0
    skipped: int = 0
    failed: int = 0
    locked: List[str] = field(default_factory=list)
    """Pre keys a locked value refused (design §6.5). Counted as skipped, and named so
    the wizard can say which values the user would have to unlock."""
    errors: List[Dict[str, str]] = field(default_factory=list)
    skip_reasons: List[Dict[str, str]] = field(default_factory=list)

    def add_error(self, action: Any, error: Exception) -> None:
        """Record a structured diagnostic (including container path) for a failed action."""
        path = getattr(action, "container_path", "") or ""
        err_text = f"{type(error).__name__}: {error}"
        if path and path not in err_text:
            err_text = f"{type(error).__name__} [{path}]: {error}"
        self.failed += 1
        self.errors.append({
            'action': str(action),
            'container_path': path,
            'error': err_text,
        })

    def add_skip(self, action: Any, reason: str) -> None:
        """Record a structured diagnostic for a skipped action."""
        path = getattr(action, "container_path", "") or ""
        self.skipped += 1
        self.skip_reasons.append({
            'action': str(action),
            'container_path': path,
            'reason': reason,
        })

    def __str__(self):
        parts = [f"applied={self.applied}"]
        if self.skipped:
            parts.append(f"skipped={self.skipped} (not implemented)")
        if self.failed:
            parts.append(f"failed={self.failed}")
        return ", ".join(parts)

    @property
    def total(self):
        return self.applied + self.skipped + self.failed


class ExpressionEvaluator:
    """Evaluates expressions in mapping rules"""

    def __init__(self, context: Dict[str, Any]):
        """Initialize with a context dictionary

        Args:
            context: Variables available in expressions (resource, user, chip, index, etc.)
        """
        self.context = context

    def evaluate(self, expression: str) -> Any:
        """Evaluate an expression and return the result"""
        if expression is None:
            return None

        # Handle simple variable references (pure dotted path, no operators/spaces)
        if re.fullmatch(r'(?:resource|user|chip)(?:\.[a-zA-Z_][a-zA-Z0-9_]*)+|index1?', expression):
            return self._resolve_path(expression)

        # Handle template strings with {var} placeholders
        if '{' in expression:
            return self._expand_template(expression)

        # Handle Python-like expressions (simple arithmetic, comparisons)
        try:
            return self._eval_expression(expression)
        except Exception:
            return expression

    def evaluate_condition(self, condition: str) -> bool:
        """Evaluate a condition expression and return boolean"""
        if condition is None:
            return True

        try:
            result = self._eval_expression(condition)
            return bool(result)
        except Exception:
            return False

    def _resolve_path(self, path: str) -> Any:
        """Resolve a dotted path to a value"""
        parts = path.split('.')
        value = self.context

        for part in parts:
            if isinstance(value, dict):
                value = value.get(part)
            elif hasattr(value, part):
                value = getattr(value, part)
            elif hasattr(value, 'get_property'):
                value = value.get_property(part)
            else:
                return None

            if value is None:
                return None

        return value

    def _expand_template(self, template: str) -> str:
        """Expand a template string with variable placeholders"""
        def replace_var(match):
            var_path = match.group(1)
            value = self._resolve_path(var_path)
            return str(value) if value is not None else ''

        # Replace {var.path} with actual values
        result = re.sub(r'\{([^}]+)\}', replace_var, template)
        return result

    def _eval_expression(self, expression: str) -> Any:
        """Evaluate a simple expression"""
        # Build a safe evaluation context
        eval_context = {}

        # Add context values
        for key, value in self.context.items():
            if isinstance(value, GenericResourceDef):
                eval_context[key] = {
                    'resource_id': value.resource_id,
                    'resource_type': value.resource_type,
                    'display_name': value.display_name,
                    'properties': value.properties
                }
            elif isinstance(value, dict):
                eval_context[key] = value
            else:
                eval_context[key] = value

        # Flatten for direct access (e.g., "resource.properties.controller_id")
        def get_nested(obj, path):
            parts = path.split('.')
            for part in parts:
                if isinstance(obj, dict):
                    obj = obj.get(part)
                elif hasattr(obj, part):
                    obj = getattr(obj, part)
                else:
                    return None
                if obj is None:
                    return None
            return obj

        # Replace dotted paths with their values in the expression
        def replace_path(match):
            path = match.group(0)
            value = get_nested(eval_context, path)
            if value is None:
                return 'None'
            elif isinstance(value, str):
                # Use repr() so embedded quotes/backslashes cannot alter parse logic.
                return repr(value)
            elif isinstance(value, bool):
                return 'True' if value else 'False'
            else:
                return str(value)

        # Replace paths like resource.properties.controller_id
        modified_expr = re.sub(r'[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)+', replace_path, expression)

        # Replace simple variable names.  Use repr() for strings so that
        # values containing quotes, backslashes, etc. cannot alter parse logic.
        for key, value in eval_context.items():
            if key in modified_expr and not isinstance(value, (dict, list)):
                if isinstance(value, str):
                    modified_expr = re.sub(rf'\b{key}\b', repr(value), modified_expr)
                elif isinstance(value, bool):
                    modified_expr = re.sub(rf'\b{key}\b', 'True' if value else 'False', modified_expr)
                else:
                    modified_expr = re.sub(rf'\b{key}\b', str(value), modified_expr)

        try:
            return _safe_ast_eval(modified_expr)
        except Exception:
            # Unsupported or invalid expression — treat as falsy rather than
            # returning the raw string (which would be truthy and bypass checks).
            return False


class GenericResourceMapper:
    """Generic resource mapper that uses rules to generate mapping actions"""

    def __init__(self, chip: ChipDefinition, rule_loader: Optional[MappingRuleLoader] = None):
        """Initialize the mapper

        Args:
            chip: Chip definition with resources
            rule_loader: Rule loader instance (uses default if not provided)
        """
        self.chip = chip
        self.rule_loader = rule_loader or get_default_rule_loader()

    def get_available_modules(self) -> List[str]:
        """Get list of modules that can be configured for this chip

        Returns modules that have both:
        - A mapping rule defined
        - Corresponding resources in the chip
        """
        available = []
        for module in self.rule_loader.get_all_modules():
            rule = self.rule_loader.get_rule(module)
            if rule and self.chip.get_resource_count(rule.resource_type) > 0:
                available.append(module)
        return sorted(available)

    def get_module_resource_info(self, module: str) -> Dict[str, Any]:
        """Get resource information for a module

        Returns:
            Dict with resource_type and count
        """
        rule = self.rule_loader.get_rule(module)
        if not rule:
            return {'resource_type': None, 'count': 0, 'resources': []}

        resources = self.chip.get_resources(rule.resource_type)
        return {
            'resource_type': rule.resource_type,
            'count': len(resources),
            'resources': resources
        }

    def generate_mapping(
        self,
        module: str,
        user_config: Dict[str, Any] = None,
        *,
        selected_resources=None,
    ) -> List[MappingAction]:
        """Generate mapping actions for a module

        Args:
            module: Module name (e.g., "Can", "Port")
            user_config: User configuration dict {resource_id: {param: value, ...}}
            selected_resources: Optional explicit iterable of resource IDs to include

        Returns:
            List of MappingAction instances
        """
        rule = self.rule_loader.get_rule(module)
        if not rule:
            return []

        user_config = user_config if isinstance(user_config, dict) else {}
        selected_set = set(selected_resources) if selected_resources is not None else None
        has_explicit_allowlist = any(
            isinstance(v, dict) and v.get('enable') is True
            for v in user_config.values()
        )
        actions = []

        # Get resources for this rule
        resources = self.chip.get_resources(rule.resource_type)

        # Generate actions for each resource
        for index, resource in enumerate(resources):
            if selected_set is not None and resource.resource_id not in selected_set:
                continue

            raw_config = user_config.get(resource.resource_id)
            if isinstance(raw_config, dict):
                if 'enable' in raw_config and not raw_config['enable']:
                    continue
                resource_config = raw_config
            else:
                if has_explicit_allowlist:
                    continue
                resource_config = {}

            # Build evaluation context
            context = {
                'resource': resource,
                'user': resource_config,
                'chip': self.chip,
                'index': index,
                'index1': index + 1,
            }

            # Generate actions from container rules
            for container_rule in rule.containers:
                container_actions = self._generate_container_actions(
                    module, container_rule, context
                )
                actions.extend(container_actions)

        return actions

    def _generate_container_actions(
        self,
        module: str,
        container_rule: ContainerRule,
        context: Dict[str, Any]
    ) -> List[MappingAction]:
        """Generate actions for a container rule"""
        actions = []
        evaluator = ExpressionEvaluator(context)

        # Check condition
        if container_rule.condition and not evaluator.evaluate_condition(container_rule.condition):
            return actions

        # Handle iteration
        if container_rule.iterate:
            iterate_value = evaluator.evaluate(container_rule.iterate)
            if not isinstance(iterate_value, (list, tuple, range)):
                return actions

            for item_index, item in enumerate(iterate_value):
                item_context = context.copy()
                item_context[container_rule.iterate_var] = item
                item_context['item_index'] = item_index

                item_actions = self._generate_single_container_actions(
                    module, container_rule, item_context
                )
                actions.extend(item_actions)
        else:
            actions = self._generate_single_container_actions(module, container_rule, context)

        return actions

    @staticmethod
    def _derive_def_path_from_template(template: str) -> str:
        """Derive container definition path hints from a rule path_template."""
        parts = []
        for seg in template.split('/'):
            if '{' in seg:
                prefix = seg.split('{', 1)[0].rstrip('_')
                parts.append(prefix)
            else:
                parts.append(seg)
        return '/'.join(parts)

    def _generate_single_container_actions(
        self,
        module: str,
        container_rule: ContainerRule,
        context: Dict[str, Any]
    ) -> List[MappingAction]:
        """Generate actions for a single container (no iteration)"""
        actions = []
        evaluator = ExpressionEvaluator(context)

        # Expand container path template
        container_path = evaluator.evaluate(container_rule.path_template)
        if not container_path:
            return actions

        effective_template = container_rule.path_template
        parent_def_path = context.get('_parent_def_path')
        parent_template = context.get('_parent_template')
        if parent_template and '{parent_path}' in effective_template:
            effective_template = effective_template.replace('{parent_path}', parent_template)
        elif parent_def_path and '{parent_path}' in effective_template:
            effective_template = effective_template.replace('{parent_path}', parent_def_path)
        container_def_path = self._derive_def_path_from_template(effective_template)

        # Create container action
        actions.append(MappingAction(
            action_type=MappingActionType.CREATE_CONTAINER,
            module=module,
            container_path=container_path,
            description=f"Create {container_path}",
            container_def_path=container_def_path,
            path_template=effective_template,
            container_def_path_explicit=False,
        ))

        # Generate parameter actions
        for param in container_rule.parameters:
            param_action = self._generate_parameter_action(
                module,
                container_path,
                param,
                evaluator,
                container_def_path=container_def_path,
                path_template=effective_template,
            )
            if param_action:
                actions.append(param_action)

        # Generate sub-container actions
        for sub_rule in container_rule.sub_containers:
            sub_context = context.copy()
            sub_context['parent_path'] = container_path
            sub_context['_parent_def_path'] = container_def_path
            sub_context['_parent_template'] = effective_template

            sub_actions = self._generate_container_actions(module, sub_rule, sub_context)

            # Adjust sub-container paths to be relative to parent
            for action in sub_actions:
                if action.container_path and not (
                    action.container_path == container_path
                    or action.container_path.startswith(f"{container_path}/")
                ):
                    action.container_path = f"{container_path}/{action.container_path}"
                    if action.container_def_path is not None and not (
                        action.container_def_path == container_def_path
                        or (container_def_path and action.container_def_path.startswith(f"{container_def_path}/"))
                    ):
                        action.container_def_path = f"{container_def_path}/{action.container_def_path}"
                    if action.path_template and not (
                        action.path_template == effective_template
                        or action.path_template.startswith(f"{effective_template}/")
                    ):
                        action.path_template = f"{effective_template}/{action.path_template}"

            actions.extend(sub_actions)

        return actions

    def _generate_parameter_action(
        self,
        module: str,
        container_path: str,
        param: ParameterMapping,
        evaluator: ExpressionEvaluator,
        container_def_path: Optional[str] = None,
        path_template: Optional[str] = None,
    ) -> Optional[MappingAction]:
        """Generate action for a single parameter"""
        # Check condition
        if param.condition and not evaluator.evaluate_condition(param.condition):
            return None

        # Determine value
        value = None

        if param.source:
            value = evaluator.evaluate(param.source)

        if param.transform:
            value = evaluator.evaluate(param.transform)

        if value is None and param.default is not None:
            if isinstance(param.default, str) and ('.' in param.default or '{' in param.default):
                value = evaluator.evaluate(param.default)
            else:
                value = param.default

        # Check user override
        user = evaluator.context.get('user', {})
        if param.name in user:
            value = user[param.name]

        if value is None:
            return None

        return MappingAction(
            action_type=MappingActionType.SET_PARAMETER,
            module=module,
            container_path=container_path,
            parameter_name=param.name,
            value=value,
            description=f"Set {param.name} = {value}",
            container_def_path=container_def_path,
            path_template=path_template,
            container_def_path_explicit=False,
        )

    @staticmethod
    def _normalize_def_ref_text(ref: str) -> str:
        text = (ref or "").strip()
        if text.startswith("ASPath:"):
            text = text[len("ASPath:"):].strip()
        return text.rstrip("/")

    @staticmethod
    def _format_full_def_ref(cdef, config_manager) -> str:
        if cdef is None:
            return "<unknown>"
        raw = getattr(cdef, "definition_ref", "") or ""
        module_def = getattr(config_manager, "module_def", None)
        if module_def is not None and raw:
            try:
                return defrefs.absolute_ref(module_def, raw)
            except Exception:
                pass
        return raw or getattr(cdef, "short_name", "<unknown>")

    @classmethod
    def _parse_def_ref_for_module(
        cls,
        ref: str,
        module_def,
        *,
        allow_eb_index: bool = False,
    ):
        """Strictly parse a definition ref against module_def without dropping module identity.

        Returns ``(rel_parts, leaf_cdef, error_message)``.
        """
        if module_def is None:
            return None, None, "module definition is missing"
        text = cls._normalize_def_ref_text(ref)
        if not text:
            return None, None, "empty definition path"

        mod_name = getattr(module_def, "short_name", "") or ""
        mod_ar_path = (getattr(module_def, "ar_path", "") or "").rstrip("/")
        mod_def_ref = (getattr(module_def, "definition_ref", "") or "").rstrip("/")
        std_mod_path = f"/AUTOSAR/EcucDefs/{mod_name}" if mod_name else ""

        if text.startswith("/"):
            rel_text = None
            for prefix in (mod_ar_path, mod_def_ref, std_mod_path):
                if prefix and text.startswith(f"{prefix}/"):
                    rel_text = text[len(prefix) + 1:]
                    break
            if rel_text is None:
                # Permit /<Pkg>/<Module>/... only when the module has no distinct vendor ar_path
                if (not mod_ar_path or mod_ar_path == std_mod_path) and mod_name:
                    parts = [p for p in text.split("/") if p]
                    if len(parts) >= 3 and parts[1] == mod_name:
                        rel_text = "/".join(parts[2:])
            if rel_text is None:
                expected_base = mod_ar_path or mod_def_ref or std_mod_path
                return (
                    None,
                    None,
                    f"definition path '{text}' does not belong to module '{mod_name}' (expected under '{expected_base}')",
                )
        else:
            rel_text = text.strip("/")

        rel_parts = [p for p in rel_text.split("/") if p]
        if not rel_parts:
            return None, None, f"definition path '{text}' names no container"

        candidates = module_def.containers
        current_def = None
        for seg in rel_parts:
            cdef = candidates.get(seg)
            if cdef is None and allow_eb_index:
                stripped = re.sub(r"_\w*\d+$", "", seg)
                if stripped != seg:
                    cdef = candidates.get(stripped)
            if cdef is None:
                return (
                    None,
                    None,
                    f"container definition segment '{seg}' in '{text}' not found in module '{mod_name}'",
                )
            current_def = cdef
            candidates = cdef.sub_containers

        return rel_parts, current_def, None

    @classmethod
    def _classify_action_def_mode(
        cls,
        container_def_path: Optional[str],
        path_template: Optional[str],
        container_def_path_explicit: Optional[bool] = None,
    ):
        """Distinguish explicit user-declared def paths from template-derived hints."""
        if container_def_path is not None:
            if container_def_path_explicit is False:
                derived = (
                    cls._derive_def_path_from_template(path_template)
                    if path_template is not None
                    else None
                )
                if path_template is None or container_def_path != derived:
                    return "explicit", container_def_path, None
            else:
                return "explicit", container_def_path, None
        if path_template is not None:
            derived_path = cls._derive_def_path_from_template(path_template)
            return "template", derived_path.split("/"), path_template.split("/")
        return "unhinted", None, None

    @staticmethod
    def _resolve_segment_def(
        candidates: Dict[str, Any],
        instance_name: str,
        def_hint: Optional[str] = None,
        *,
        is_explicit: bool = False,
    ):
        """Resolve a container definition by hint, exact name, or longest prefix."""
        if not candidates:
            return None
        if def_hint:
            exact = candidates.get(def_hint)
            if exact is not None:
                return exact
            if is_explicit:
                return None
            # Template-derived hint (e.g. Row_B from Row_B{id}, or static AdcGroup_Default):
            # match the longest real container definition prefix ending at '_'
            hint_matches = [
                (name, cdef)
                for name, cdef in candidates.items()
                if def_hint.startswith(f"{name}_")
            ]
            if hint_matches:
                hint_matches.sort(key=lambda item: len(item[0]), reverse=True)
                return hint_matches[0][1]
            return None
        exact = candidates.get(instance_name)
        if exact is not None:
            return exact
        prefix_matches = [
            (name, cdef)
            for name, cdef in candidates.items()
            if instance_name.startswith(f"{name}_")
        ]
        if not prefix_matches:
            return None
        prefix_matches.sort(key=lambda item: len(item[0]), reverse=True)
        return prefix_matches[0][1]

    @classmethod
    def _instance_matches_def(cls, inst, target_def, config_manager) -> bool:
        """Strictly verify that inst's definition_ref belongs to current module and target_def."""
        if inst is None or target_def is None:
            return False
        inst_def_ref = getattr(inst, 'definition_ref', '') or ''
        if not inst_def_ref:
            return False
        module_def = getattr(config_manager, 'module_def', None)
        if module_def is None:
            return False
        _rel, resolved_def, err = cls._parse_def_ref_for_module(
            inst_def_ref, module_def, allow_eb_index=True
        )
        if err is not None or resolved_def is None:
            return False
        if resolved_def is target_def:
            return True
        target_def_ref = getattr(target_def, 'definition_ref', '') or ''
        if target_def_ref:
            t_rel, t_def, t_err = cls._parse_def_ref_for_module(
                target_def_ref, module_def, allow_eb_index=False
            )
            if t_err is None and t_def is not None:
                return resolved_def is t_def or _rel == t_rel
        return False

    @classmethod
    def _match_instance_at_level(
        cls,
        instances,
        seg_name: str,
        seg_def,
        def_hint: Optional[str],
        config_manager,
        *,
        action_path: str = "",
        allow_def_fallback: bool = True,
        allow_custom_instance: bool = False,
        allowed_candidates: Optional[Dict[str, Any]] = None,
    ) -> _LevelMatch:
        target_label = action_path or seg_name
        module_def = getattr(config_manager, 'module_def', None)

        if seg_def is None:
            if allow_custom_instance:
                exact_matches = [c for c in instances if c.short_name == seg_name]
                if len(exact_matches) == 1:
                    inst = exact_matches[0]
                    inst_def_ref = getattr(inst, 'definition_ref', '') or ''
                    _rel, inst_def, err = cls._parse_def_ref_for_module(
                        inst_def_ref, module_def, allow_eb_index=True
                    )
                    if err is not None or inst_def is None:
                        return _LevelMatch(
                            "conflict",
                            reason=(
                                f"Identity conflict for '{target_label}' (instance '{inst.get_path()}'): "
                                f"invalid or foreign definition_ref '{inst_def_ref or '<empty>'}' ({err})"
                            ),
                        )
                    if allowed_candidates is not None and inst_def not in allowed_candidates.values():
                        return _LevelMatch(
                            "conflict",
                            reason=(
                                f"Identity conflict for '{target_label}' (instance '{inst.get_path()}'): "
                                f"definition '{cls._format_full_def_ref(inst_def, config_manager)}' "
                                f"is not allowed at this level"
                            ),
                        )
                    return _LevelMatch("ok", container=inst, container_def=inst_def)
                if len(exact_matches) > 1:
                    names = ", ".join(c.get_path() for c in exact_matches)
                    return _LevelMatch(
                        "ambiguous",
                        reason=(
                            f"Ambiguous target '{target_label}': {len(exact_matches)} "
                            f"instances share name '{seg_name}' ({names})"
                        ),
                    )
                if def_hint is not None:
                    return _LevelMatch(
                        "no_def",
                        reason=f"Container definition '{def_hint}' not found for '{target_label}'",
                    )
                return _LevelMatch(
                    "not_found",
                    reason=f"Container '{seg_name}' not found for '{target_label}'",
                )

            if def_hint is not None:
                return _LevelMatch(
                    "no_def",
                    reason=f"Container definition '{def_hint}' not found for '{target_label}'",
                )
            return _LevelMatch(
                "not_found",
                reason=f"Container '{seg_name}' not found for '{target_label}'",
            )

        exact_matches = [c for c in instances if c.short_name == seg_name]
        if exact_matches:
            matching = [c for c in exact_matches if cls._instance_matches_def(c, seg_def, config_manager)]
            if len(matching) == 1:
                return _LevelMatch("ok", container=matching[0], container_def=seg_def)
            if len(matching) == 0:
                actual = ", ".join(sorted({
                    (c.definition_ref or "<empty>") for c in exact_matches
                }))
                inst_paths = ", ".join(c.get_path() for c in exact_matches)
                expected_full = cls._format_full_def_ref(seg_def, config_manager)
                return _LevelMatch(
                    "conflict",
                    reason=(
                        f"Identity conflict for '{target_label}' (instance '{inst_paths}'): "
                        f"expected definition '{expected_full}', found '{actual}'"
                    ),
                )
            return _LevelMatch(
                "ambiguous",
                reason=(
                    f"Ambiguous container '{target_label}' matching definition "
                    f"'{cls._format_full_def_ref(seg_def, config_manager)}': {len(matching)} instances"
                ),
            )

        if allow_def_fallback and seg_name == seg_def.short_name:
            def_matches = [c for c in instances if cls._instance_matches_def(c, seg_def, config_manager)]
            if len(def_matches) == 1:
                return _LevelMatch("ok", container=def_matches[0], container_def=seg_def)
            if len(def_matches) > 1:
                names = ", ".join(c.short_name for c in def_matches)
                return _LevelMatch(
                    "ambiguous",
                    reason=(
                        f"Ambiguous target '{target_label}': {len(def_matches)} instances "
                        f"match definition '{cls._format_full_def_ref(seg_def, config_manager)}' ({names})"
                    ),
                )

        return _LevelMatch(
            "not_found",
            reason=(
                f"Container '{seg_name}' (definition "
                f"'{cls._format_full_def_ref(seg_def, config_manager)}') not found for '{target_label}'"
            ),
        )

    @classmethod
    def _resolve_explicit_def_chain(
        cls,
        raw_def_path: str,
        path_parts: List[str],
        config_manager,
        container_path: str,
        *,
        for_create: bool,
    ):
        """Parse an explicit container_def_path into exact per-segment definitions."""
        module_def = getattr(config_manager, 'module_def', None)
        rel_parts, _leaf_def, err = cls._parse_def_ref_for_module(
            raw_def_path, module_def, allow_eb_index=False
        )
        if err is not None:
            return None, (
                f"Invalid container_def_path '{raw_def_path}' for target '{container_path}': {err}"
            )
        if len(rel_parts) != len(path_parts):
            return None, (
                f"Invalid container_def_path '{raw_def_path}' for target '{container_path}': "
                f"expected {len(path_parts)} segment(s), got {len(rel_parts)} ({'/'.join(rel_parts)})"
            )
        chain = []
        candidates = module_def.containers
        for seg in rel_parts:
            cdef = candidates[seg]
            chain.append(cdef)
            candidates = cdef.sub_containers
        return chain, None

    @classmethod
    def _find_container_instance_detailed(
        cls,
        container_path: str,
        config_manager,
        container_def_path: Optional[str] = None,
        *,
        path_template: Optional[str] = None,
        container_def_path_explicit: Optional[bool] = None,
        allow_last_def_fallback: bool = False,
    ) -> _TargetResolution:
        parts = container_path.split('/')
        module_def = getattr(config_manager, 'module_def', None)
        if module_def is None:
            return _TargetResolution("no_def", reason=f"Module definition is missing for '{container_path}'")

        mode, mode_data, tpl_parts = cls._classify_action_def_mode(
            container_def_path, path_template, container_def_path_explicit
        )
        explicit_chain = None
        if mode == "explicit":
            explicit_chain, err = cls._resolve_explicit_def_chain(
                mode_data, parts, config_manager, container_path, for_create=False
            )
            if err is not None:
                return _TargetResolution("invalid_def_path", reason=err)

        def_hints = (
            mode_data
            if mode == "template" and mode_data is not None and len(mode_data) == len(parts)
            else [None] * len(parts)
        )
        tpl_segs = (
            tpl_parts
            if mode == "template" and tpl_parts is not None and len(tpl_parts) == len(parts)
            else [None] * len(parts)
        )

        candidates = module_def.containers
        instances = config_manager.configuration.containers
        parent = None
        current = None
        current_def = None

        for idx, (seg_name, def_hint, tpl_seg) in enumerate(zip(parts, def_hints, tpl_segs)):
            is_last = idx == len(parts) - 1
            if mode == "explicit":
                seg_def = explicit_chain[idx]
                match = cls._match_instance_at_level(
                    instances,
                    seg_name,
                    seg_def,
                    seg_def.short_name,
                    config_manager,
                    action_path=container_path,
                    allow_def_fallback=(not is_last or allow_last_def_fallback),
                    allow_custom_instance=False,
                )
            elif mode == "template":
                seg_def = cls._resolve_segment_def(candidates, seg_name, def_hint, is_explicit=False)
                is_literal_parent = (not is_last or allow_last_def_fallback) and (
                    tpl_seg is not None and '{' not in tpl_seg
                )
                match = cls._match_instance_at_level(
                    instances,
                    seg_name,
                    seg_def,
                    def_hint,
                    config_manager,
                    action_path=container_path,
                    allow_def_fallback=(not is_last or allow_last_def_fallback),
                    allow_custom_instance=is_literal_parent,
                    allowed_candidates=candidates,
                )
            else:
                # Unhinted standalone SET: exact instance lookup at leaf (no prefix guess,
                # no fallback_leaf); parent segments may match unique def or custom instance.
                if is_last and not allow_last_def_fallback:
                    seg_def = None
                    match = cls._match_instance_at_level(
                        instances,
                        seg_name,
                        None,
                        None,
                        config_manager,
                        action_path=container_path,
                        allow_def_fallback=False,
                        allow_custom_instance=True,
                        allowed_candidates=candidates,
                    )
                else:
                    seg_def = candidates.get(seg_name)
                    match = cls._match_instance_at_level(
                        instances,
                        seg_name,
                        seg_def,
                        None,
                        config_manager,
                        action_path=container_path,
                        allow_def_fallback=True,
                        allow_custom_instance=True,
                        allowed_candidates=candidates,
                    )

            if match.status != "ok":
                return _TargetResolution(match.status, reason=match.reason)
            parent = current
            current = match.container
            current_def = match.container_def
            candidates = current_def.sub_containers if current_def is not None else {}
            instances = current.sub_containers

        return _TargetResolution("ok", container=current, container_def=current_def, parent=parent)

    @classmethod
    def _resolve_create_target_detailed(
        cls,
        container_path: str,
        config_manager,
        container_def_path: Optional[str] = None,
        *,
        path_template: Optional[str] = None,
        container_def_path_explicit: Optional[bool] = None,
    ) -> _TargetResolution:
        parts = container_path.split('/')
        module_def = getattr(config_manager, 'module_def', None)
        if module_def is None:
            return _TargetResolution("no_def", reason=f"Module definition is missing for '{container_path}'")

        mode, mode_data, tpl_parts = cls._classify_action_def_mode(
            container_def_path, path_template, container_def_path_explicit
        )
        explicit_chain = None
        if mode == "explicit":
            explicit_chain, err = cls._resolve_explicit_def_chain(
                mode_data, parts, config_manager, container_path, for_create=True
            )
            if err is not None:
                return _TargetResolution("invalid_def_path", reason=err)

        def_hints = (
            mode_data
            if mode == "template" and mode_data is not None and len(mode_data) == len(parts)
            else [None] * len(parts)
        )
        tpl_segs = (
            tpl_parts
            if mode == "template" and tpl_parts is not None and len(tpl_parts) == len(parts)
            else [None] * len(parts)
        )

        if len(parts) == 1:
            if mode == "explicit":
                target_def = explicit_chain[0]
            else:
                target_def = cls._resolve_segment_def(
                    module_def.containers, parts[0], def_hints[0], is_explicit=False
                )
            if target_def is None:
                return _TargetResolution(
                    "no_def",
                    reason=f"Container definition not found for '{container_path}'",
                )
            return _TargetResolution("ok", container_def=target_def, parent=None)

        parent_path = '/'.join(parts[:-1])
        parent_def_path = None
        parent_template = None
        parent_explicit: Optional[bool] = None
        if mode == "explicit":
            parent_def_path = cls._format_full_def_ref(explicit_chain[-2], config_manager)
            parent_explicit = True
        elif mode == "template":
            parent_def_path = '/'.join(h or '' for h in def_hints[:-1])
            parent_template = '/'.join(t for t in tpl_segs[:-1] if t is not None)
            parent_explicit = False

        parent_res = cls._find_container_instance_detailed(
            parent_path,
            config_manager,
            container_def_path=parent_def_path,
            path_template=parent_template,
            container_def_path_explicit=parent_explicit,
            allow_last_def_fallback=True,
        )
        if parent_res.status != "ok":
            return parent_res

        parent = parent_res.container
        parent_def = parent_res.container_def
        if parent_def is None:
            _rel, parent_def, err = cls._parse_def_ref_for_module(
                parent.definition_ref, module_def, allow_eb_index=True
            )
            if err is not None or parent_def is None:
                return _TargetResolution(
                    "conflict",
                    reason=(
                        f"Identity conflict for parent '{parent_path}' "
                        f"(instance '{parent.get_path()}'): '{parent.definition_ref}' ({err})"
                    ),
                )

        if mode == "explicit":
            target_def = explicit_chain[-1]
            if target_def not in parent_def.sub_containers.values():
                return _TargetResolution(
                    "invalid_def_path",
                    reason=(
                        f"Invalid container_def_path '{container_def_path}' for target '{container_path}': "
                        f"'{cls._format_full_def_ref(target_def, config_manager)}' is not a sub-container of "
                        f"'{cls._format_full_def_ref(parent_def, config_manager)}'"
                    ),
                )
        else:
            target_def = cls._resolve_segment_def(
                parent_def.sub_containers, parts[-1], def_hints[-1], is_explicit=False
            )

        if target_def is None:
            return _TargetResolution(
                "no_def",
                reason=(
                    f"Sub-container definition not found for '{container_path}' "
                    f"under '{cls._format_full_def_ref(parent_def, config_manager)}'"
                ),
            )
        return _TargetResolution("ok", container_def=target_def, parent=parent)

    @staticmethod
    def _precheck_create_container(config_manager, container_def, parent, instance_name: str) -> None:
        if parent is not None:
            config_manager._check_multiplicity_before_add(container_def, parent)
        else:
            config_manager._check_multiplicity_before_add_toplevel(container_def)
        config_manager._check_duplicate_name(instance_name, container_def, parent)

    @staticmethod
    def _precheck_set_parameter(config_manager, container, param_name: str, value: Any) -> None:
        config_manager.check_editable(container, param_name)
        if value is None:
            container_def = config_manager.get_container_def(container.definition_ref)
            if not container_def:
                raise ValueError(f"Container definition not found: {container.definition_ref}")
            if param_name not in container_def.parameters:
                raise ValueError(f"Parameter '{param_name}' not found in {container_def.short_name}")
            return
        config_manager.convert_parameter_value(container, param_name, value)

    @classmethod
    def _resolve_reference_target(cls, config_manager, target_path: str):
        project_context = getattr(config_manager, 'project_context', None)
        target = None
        if project_context is not None:
            target = project_context.get_instance_by_path(target_path)
        if target is None:
            target = config_manager.configuration.get_instance_by_path(target_path)
        return target

    @classmethod
    def _target_matches_ref_destinations(cls, config_manager, target, ref_def) -> Tuple[bool, List[str]]:
        allowed = [
            d for d in [
                getattr(ref_def, 'destination_ref', None),
                *(getattr(ref_def, 'choice_destination_refs', None) or []),
            ]
            if d
        ]
        if not allowed:
            return True, allowed
        project_context = getattr(config_manager, 'project_context', None)
        target_mod_name = getattr(target, 'module_name', '') or ''
        target_mod_def = None
        if project_context is not None and target_mod_name:
            mgr = (getattr(project_context, 'module_managers', None) or {}).get(target_mod_name)
            target_mod_def = getattr(mgr, 'module_def', None) if mgr is not None else None
        if target_mod_def is None:
            target_mod_def = getattr(config_manager, 'module_def', None)
        t_rel, t_def, t_err = cls._parse_def_ref_for_module(
            target.definition_ref, target_mod_def, allow_eb_index=True
        )
        for dest in allowed:
            dest_mod_def = target_mod_def
            if project_context is not None:
                for m_name, mgr in (getattr(project_context, 'module_managers', None) or {}).items():
                    cand_def = getattr(mgr, 'module_def', None)
                    if cand_def is None:
                        continue
                    _, _, chk_err = cls._parse_def_ref_for_module(dest, cand_def, allow_eb_index=False)
                    if chk_err is None:
                        dest_mod_def = cand_def
                        break
            d_rel, d_def, d_err = cls._parse_def_ref_for_module(
                dest, dest_mod_def, allow_eb_index=False
            )
            if t_err is None and d_err is None and dest_mod_def is target_mod_def:
                if t_def is d_def or t_rel == d_rel:
                    return True, allowed
        return False, allowed

    @classmethod
    def _precheck_set_reference(cls, config_manager, container, ref_name: str, value: Any):
        config_manager.check_editable(container, ref_name)
        container_def = config_manager.get_container_def(container.definition_ref)
        if not container_def:
            raise ValueError(f"Container definition not found: {container.definition_ref}")
        ref_def = container_def.references.get(ref_name)
        if ref_def is None:
            raise ValueError(f"Reference '{ref_name}' not found in {container_def.short_name}")
        if value and getattr(ref_def, 'targets_container', True):
            target = cls._resolve_reference_target(config_manager, value)
            if target is not None:
                ok, allowed = cls._target_matches_ref_destinations(config_manager, target, ref_def)
                if not ok:
                    from ..config_manager import ValidationError
                    raise ValidationError(
                        f"Reference '{ref_name}' target '{value}' has definition "
                        f"'{target.definition_ref}', expected one of: {', '.join(allowed)}"
                    )
        return ref_def

    @classmethod
    def execute_actions(
        cls,
        actions: List[MappingAction],
        config_manager,
        *,
        on_create=None,
        on_set_parameter=None,
        on_set_reference=None,
    ) -> MappingResult:
        """Validate and execute mapping actions with shared identity and pre-check logic."""
        import logging

        logger = logging.getLogger(__name__)
        result = MappingResult()
        blocked_paths = set()

        for action in actions:
            try:
                # Skip actions targeted at a different module
                if action.module and hasattr(config_manager, 'module_def'):
                    if config_manager.module_def.short_name != action.module:
                        result.add_skip(
                            action,
                            f"Action targets module '{action.module}', active module is '{config_manager.module_def.short_name}'",
                        )
                        continue

                blocked_by = next(
                    (
                        bp for bp in sorted(blocked_paths)
                        if action.container_path == bp or action.container_path.startswith(f"{bp}/")
                    ),
                    None,
                )
                if blocked_by is not None:
                    result.add_skip(
                        action,
                        f"Blocked because container creation failed or was skipped at '{blocked_by}'",
                    )
                    continue

                if action.action_type == MappingActionType.CREATE_CONTAINER:
                    target = cls._resolve_create_target_detailed(
                        action.container_path,
                        config_manager,
                        container_def_path=action.container_def_path,
                        path_template=action.path_template,
                        container_def_path_explicit=action.container_def_path_explicit,
                    )
                    if target.status in ("conflict", "ambiguous", "invalid_def_path"):
                        blocked_paths.add(action.container_path)
                        result.add_error(action, ValueError(target.reason))
                        continue
                    if target.status != "ok" or target.container_def is None:
                        blocked_paths.add(action.container_path)
                        result.add_skip(action, target.reason or f"Unable to resolve create target '{action.container_path}'")
                        continue

                    container_def = target.container_def
                    parent = target.parent
                    instance_name = action.container_path.split('/')[-1]
                    siblings = (
                        parent.sub_containers
                        if parent is not None
                        else config_manager.configuration.containers
                    )
                    existing = [c for c in siblings if c.short_name == instance_name]
                    if existing:
                        if len(existing) == 1 and cls._instance_matches_def(
                            existing[0], container_def, config_manager
                        ):
                            result.applied += 1  # idempotent — matching container already exists
                            continue
                        actual = ", ".join(sorted({
                            (c.definition_ref or "<empty>") for c in existing
                        }))
                        inst_paths = ", ".join(c.get_path() for c in existing)
                        expected_full = cls._format_full_def_ref(container_def, config_manager)
                        blocked_paths.add(action.container_path)
                        result.add_error(
                            action,
                            ValueError(
                                f"Identity conflict for '{action.container_path}' (instance '{inst_paths}'): "
                                f"expected definition '{expected_full}', found '{actual}'"
                            ),
                        )
                        continue

                    try:
                        cls._precheck_create_container(
                            config_manager, container_def, parent, instance_name
                        )
                        if on_create is not None:
                            on_create(container_def, parent, instance_name)
                        else:
                            config_manager.create_container_instance(
                                container_def, parent=parent, instance_name=instance_name
                            )
                    except Exception:
                        blocked_paths.add(action.container_path)
                        raise
                    result.applied += 1

                elif action.action_type == MappingActionType.SET_PARAMETER:
                    target = cls._find_container_instance_detailed(
                        action.container_path,
                        config_manager,
                        container_def_path=action.container_def_path,
                        path_template=action.path_template,
                        container_def_path_explicit=action.container_def_path_explicit,
                    )
                    if target.status in ("conflict", "ambiguous", "invalid_def_path"):
                        result.add_error(action, ValueError(target.reason))
                        continue
                    if target.status != "ok" or target.container is None:
                        result.add_skip(action, target.reason or f"Target container '{action.container_path}' not found")
                        continue

                    container = target.container
                    cls._precheck_set_parameter(
                        config_manager, container, action.parameter_name, action.value
                    )
                    if on_set_parameter is not None:
                        on_set_parameter(container, action.parameter_name, action.value)
                    elif action.value is None:
                        container.remove_parameter_value(action.parameter_name)
                    else:
                        config_manager.set_parameter_value(
                            container, action.parameter_name, action.value
                        )
                    result.applied += 1

                elif action.action_type == MappingActionType.SET_REFERENCE:
                    target = cls._find_container_instance_detailed(
                        action.container_path,
                        config_manager,
                        container_def_path=action.container_def_path,
                        path_template=action.path_template,
                        container_def_path_explicit=action.container_def_path_explicit,
                    )
                    if target.status in ("conflict", "ambiguous", "invalid_def_path"):
                        result.add_error(action, ValueError(target.reason))
                        continue
                    if target.status != "ok" or target.container is None:
                        result.add_skip(action, target.reason or f"Target container '{action.container_path}' not found")
                        continue

                    container = target.container
                    ref_def = cls._precheck_set_reference(
                        config_manager, container, action.parameter_name, action.value
                    )
                    if on_set_reference is not None:
                        on_set_reference(container, action.parameter_name, action.value, ref_def)
                    else:
                        apply_reference_value_atomic(
                            container,
                            action.parameter_name,
                            action.value or "",
                            ref_def=ref_def,
                            resolve_target=lambda p: cls._resolve_reference_target(config_manager, p),
                        )
                    result.applied += 1

            except PreLockedError as e:      # a locked Pre value: skipped, not failed
                result.locked.append(e.key)
                result.add_skip(action, f"Pre-configured value is locked: {e.key}")
            except Exception as e:
                logger.warning(
                    "Failed to apply mapping action %s: %s", action, e, exc_info=True,
                )
                result.add_error(action, e)

        return result

    @staticmethod
    def apply_actions(actions: List[MappingAction], config_manager) -> MappingResult:
        """Apply mapping actions to a configuration manager."""
        return GenericResourceMapper.execute_actions(actions, config_manager)

    @staticmethod
    def _find_container_instance(
        container_path: str,
        config_manager,
        container_def_path: Optional[str] = None,
    ):
        """Find container instance by path with definition identity checks."""
        res = GenericResourceMapper._find_container_instance_detailed(
            container_path, config_manager, container_def_path=container_def_path
        )
        return res.container if res.status == "ok" else None

    @staticmethod
    def _resolve_create_target(
        container_path: str,
        config_manager,
        container_def_path: Optional[str] = None,
    ):
        """Return (container_def_for_new_container, parent_instance_or_None)."""
        res = GenericResourceMapper._resolve_create_target_detailed(
            container_path, config_manager, container_def_path=container_def_path
        )
        return (res.container_def, res.parent) if res.status == "ok" else (None, None)
