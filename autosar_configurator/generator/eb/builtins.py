"""
Built-in Functions for EB Template Engine

Implements the required function library:
- Node functions: node:ref, node:path, node:name, node:value, node:exists, node:current
- Model functions: as:modconf, as:container
- Number functions: num:i, num:inttohex, num:is_nan, num:round, num:floor, num:ceiling, num:abs
- String functions: string:concat, string:split, string:trim, string:upper, string:lower, string:match,
                   string:starts-with, string:ends-with, string:translate
- Aggregate functions: sum, avg, min, max
- Math functions: round, floor, ceiling, abs
- Format functions: format-number
- XPath compatibility: translate, starts-with, ends-with, document, id, key
"""
import re
import logging

logger = logging.getLogger(__name__)
from typing import Any, List, Optional, Callable, Union, TYPE_CHECKING

from .errors import DeferredExpressionFailed

if TYPE_CHECKING:
    from .symbol_table import ConfigurationNode, SymbolTable
    from .context import ContextStack


class BuiltinFunctions:
    """Registry and implementation of all built-in functions"""

    def __init__(
        self,
        symbol_table: 'SymbolTable',
        context_stack: 'ContextStack',
        ecu_resources: Optional[dict] = None,
        chip_definition: Optional[Any] = None,
        memory_map_config: Optional[Any] = None,
    ):
        self.symbol_table = symbol_table
        self.context_stack = context_stack

        # ECU resource dictionary for ecu:get function
        self.ecu_resources = ecu_resources or {}
        # Optional loaded ChipDefinition and MemoryMapConfig for chip:* / memmap:* builtins
        self.chip_definition = chip_definition
        self.memory_map_config = memory_map_config
        # Lazily-built case-insensitive index over flat ecu_resources keys.
        # EB Tresos resolves ecu:get keys case-insensitively (e.g. a template
        # that builds 'Port.OutputModesA' via num:inttohex matches the resource
        # key 'Port.OutputModesa'). Cached and rebuilt when the dict identity
        # changes. None until first use.
        self._ecu_resources_ci = None
        self._ecu_resources_ci_src = None

        # Variant name and project variant list (will be set by renderer)
        self._variant_name = ""
        self._variants: List[str] = []
        self.renderer = None
        self.unimplemented_calls = set()

        # Proactively create EcuC stub module for cross-module references.
        # Os templates use count(/AUTOSAR/.../EcuC/.../EcucCoreDefinition/*) and
        # node:ref(./OsCoreId)/EcucCoreId which need the EcuC module to exist.
        try:
            self._ensure_ecuc_stubs()
        except Exception:
            pass  # Don't let stub creation failure break rendering

        # Build function registry
        self._functions = {
            # Node functions
            'node:value': self.node_value,
            'node:name': self.node_name,
            'node:path': self.node_path,
            'node:ref': self.node_ref,
            'node:refs': self.node_refs,
            'node:exists': self.node_exists,
            'node:exist': self.node_exists,  # alias used by some vendor templates
            'node:containsValue': self.node_contains_value,
            'node:empty': self.node_empty,
            'node:refexists': self.node_refexists,
            'node:current': self.node_current,
            'node:order': self.node_order,
            'node:isconsecutive': self.node_isconsecutive,
            'node:fallback': self.node_fallback,
            'node:when': self.node_when,
            
            # EcuC interface functions (per spec 4.1/4.2)
            'ecuC:getParamValue': self.ecuc_get_param_value,
            'ecuC:getContainers': self.ecuc_get_containers,
            'ecuC:hasParam': self.node_exists,  # Alias
            'ecuC:getReference': self.ecuc_get_reference,
            
            # Model functions
            'as:modconf': self.as_modconf,
            'as:name': self.as_name,
            'as:container': self.as_container,
            
            # Number functions
            'num:i': self.num_i,
            'num:f': self.num_f,                  # Convert to float
            'num:mul': self.num_mul,              # NEW: Point-to-point multiplication
            'num:inttohex': self.num_inttohex,
            'num:hextoint': self.num_hextoint,
            'num:is_nan': self.num_is_nan,
            'num:isnumber': self.num_isnumber,  # NEW: Check if value is a number
            'num:round': self.xpath_round,      # Alias for round()
            'num:floor': self.xpath_floor,      # Alias for floor()
            'num:ceiling': self.xpath_ceiling,  # Alias for ceiling()
            'num:abs': self.xpath_abs,          # Alias for abs()
            'num:max': self.xpath_max,          # Alias for max()
            'num:min': self.xpath_min,          # Alias for min()
            
            # String functions
            'string:concat': self.string_concat,
            'string:split': self.string_split,
            'string:trim': self.string_trim,
            'string:upper': self.string_upper,
            'string:lower': self.string_lower,
            'string:match': self.string_match,
            'string:length': self.string_length,
            'string:contains': self.string_contains,
            'string:substring': self.string_substring,
            'string:substring-before': self.string_substring_before,
            'string:substring-after': self.string_substring_after,
            'string:starts-with': self.xpath_starts_with,    # Alias for starts-with()
            'string:ends-with': self.xpath_ends_with,        # Alias for ends-with()
            'string:translate': self.xpath_translate,        # Alias for translate()
            
            # Text functions (Namespace aliases)
            'text:split': self.string_split,
            'text:concat': self.text_concat,
            'text:join': self.string_join,
            'text:order': self.text_order,
            'text:tolower': self.string_lower,
            'text:toupper': self.string_upper,
            'text:replace': self.string_replace,
            'text:replaceAll': self.string_replace,
            'text:contains': self.string_contains,
            'text:grep': self.text_grep,
            'text:match': self.string_match,
            
            # XPath standard function aliases (for compatibility)
            'string': self.to_string,  # XPath string() type conversion
            'string-length': self.string_length,
            'concat': self.string_concat,
            'contains': self.string_contains,
            'replace': self.string_replace,
            'substring': self.string_substring,
            'substring-before': self.string_substring_before,
            'substring-after': self.string_substring_after,
            'normalize-space': self.normalize_space,
            
            # Count function
            'count': self.count,

            # XPath position functions
            'position': self.xpath_position,
            'last': self.xpath_last,

            # Aggregate functions (XPath 2.0 / common extensions)
            'sum': self.xpath_sum,
            'avg': self.xpath_avg,
            'min': self.xpath_min,
            'max': self.xpath_max,

            # Math functions
            'round': self.xpath_round,
            'floor': self.xpath_floor,
            'ceiling': self.xpath_ceiling,
            'abs': self.xpath_abs,
            'number': self.xpath_number,

            # Additional string functions
            'translate': self.xpath_translate,
            'starts-with': self.xpath_starts_with,
            'ends-with': self.xpath_ends_with,
            'format-number': self.xpath_format_number,

            # Special XPath functions (limited implementation)
            'document': self.xpath_document,
            'id': self.xpath_id,
            'key': self.xpath_key,

            # Boolean helpers
            'not': self.logical_not,
            'true': lambda: True,      # XPath true() / false(); bare true is a path
            'false': lambda: False,
            'name': self.node_name,
            
            # Variant functions (MUST-Minimal per spec 4.4)
            'variant:name': self.variant_name,
            'variant:check': self.variant_check,
            'variant:exists': self.variant_exists,
            'variant:size': self.variant_size,
            'variant:all': self.variant_all,

            # Variable functions
            'var:defined': self.var_defined,
            'var:set': self.var_set,

            # ECU Resource functions
            'ecu:get': self.ecu_get,
            'ecu:has': self.ecu_has,
            'ecu:list': self.ecu_list,

            # Chip metadata functions
            'chip:get': self.chip_get,
            'chip:has': self.chip_has,

            # Memory layout functions
            'memmap:has-region': self.memmap_has_region,
            'memmap:region-size': self.memmap_region_size,

            # Bit manipulation functions
            'bit:shl': self.bit_shl,
            'bit:or': self.bit_or,
            'bit:and': self.bit_and,
            'bit:xor': self.bit_xor,
            'bit:not': self.bit_not,
            'bit:shr': self.bit_shr,
            'bit:getbit': self.bit_getbit,
            'bit:bitset': self.bit_bitset,

            # Additional node functions
            'node:refvalid': self.node_refvalid,
            'node:index': self.node_index,
            'node:id': self.node_index,   # Alias
            'node:pos': self.node_index,  # Alias
            'as:index': self.node_index,  # Alias
            'num:order': self.num_order,  # NEW: Numeric sorting
            'node:isFirst': self.node_isfirst,
            'node:islast': self.node_islast,
        }
    
    def get(self, name: str) -> Optional[Callable]:
        """Get a function by name"""
        return self._functions.get(name)
    
    def has(self, name: str) -> bool:
        """Check if a function exists"""
        return name in self._functions
    
    # Result types of EB tresos' functions (Java Double / Long / String), see
    # openspec/changes/align-eb-value-semantics/design.md
    _DOUBLE_RESULT = frozenset({
        'count', 'string-length', 'sum', 'avg', 'round', 'floor', 'ceiling', 'abs', 'number',
        'num:round', 'num:floor', 'num:ceiling', 'num:abs', 'num:max', 'num:min', 'max', 'min',
        'position', 'last',
    })
    _LONG_RESULT = frozenset({
        'num:i', 'num:hextoint',
        'bit:shl', 'bit:shr', 'bit:or', 'bit:and', 'bit:xor', 'bit:not', 'bit:bitset',
    })

    def call(self, name: str, *args) -> Any:
        """Call a function by name with arguments.

        Integral XPath numbers (2.0) are passed as int, which every function accepts as
        an index, a count or a width; the result gets EB's type (Double, Long, String)."""
        func = self._functions.get(name)
        if func is None:
            self.unimplemented_calls.add(name)
            raise NameError(f"Unknown function: {name}")
        args = tuple(int(a) if isinstance(a, float) and a.is_integer() else a for a in args)
        result = func(*args)
        if result is None or isinstance(result, bool):
            return result
        if name in self._DOUBLE_RESULT:
            if isinstance(result, (int, float)):
                return float(result)
        elif name in self._LONG_RESULT:
            if isinstance(result, float) and result.is_integer():
                return int(result)
        elif name == 'num:f':
            # num:f returns a String in EB ("5.0")
            if isinstance(result, (int, float)):
                return self._format_float_java(float(result))
        elif name == 'string':
            # XPath string(): an integral number has no fractional part
            from . import values as ebv
            return ebv.xpath_string(args[0] if args else None)
        elif name == 'node:value':
            # a configuration value is the text of the configuration in EB
            from . import values as ebv
            if not ebv.is_node(result) and not isinstance(result, (list, tuple)):
                arg = args[0] if args else None
                if isinstance(arg, list) and len(arg) == 1:
                    arg = arg[0]
                if ebv.is_node(arg) and arg.node_type == 'parameter' and \
                        'BOOLEAN' in (getattr(arg, 'param_type', '') or '').upper():
                    return ebv.node_text(arg)          # 'true' / 'false', also for 1 / 0
                return ebv.scalar_text(result)
        return result

    def _ensure_ecuc_stubs(self):
        """Proactively create EcuC module stubs in the symbol table.

        Os templates reference EcuC core definitions:
        - count(/AUTOSAR/.../EcuC/.../EcucCoreDefinition/*) for core count
        - node:ref(./OsCoreId)/EcucCoreId for core ID resolution

        These require the EcuC module to exist before any template is rendered.
        We derive the core count from the Os module's OsCoreIdMappingConfig instances.
        """
        if not self.symbol_table:
            return
        # Fast read-only check before entering allow_mutation() (avoids unfreeze/refreeze
        # overhead when EcuC core stubs were already pre-populated on a shared table).
        ecuc_mod = self.symbol_table.get_module('EcuC')
        if ecuc_mod:
            hw_node = ecuc_mod.get_child('EcucHardware')
            if hw_node:
                core_def = hw_node.get_child('EcucCoreDefinition')
                if core_def and len(core_def.children) > 0:
                    return
        with self.symbol_table.allow_mutation():
            self._ensure_ecuc_core_stubs_locked()

    def _ensure_ecuc_core_stubs_locked(self):
        # Check if the EcucHardware/EcucCoreDefinition hierarchy already exists
        ecuc_mod = self.symbol_table.get_module('EcuC')
        if ecuc_mod:
            hw_node = ecuc_mod.get_child('EcucHardware')
            if hw_node:
                core_def = hw_node.get_child('EcucCoreDefinition')
                if core_def and len(core_def.children) > 0:
                    return  # Already has core definitions

        # Determine core count from the Os module's OsCoreIdMappingConfig
        core_count = 0
        os_mod = self.symbol_table.get_module('Os')
        if os_mod:
            # Find OsCoreIdMappingConfig wrapper
            for child in os_mod.children:
                if child.short_name == 'OsCoreIdMappingConfig':
                    if getattr(child, 'is_wrapper', False):
                        core_count = len(child.children)
                    else:
                        core_count = 1
                    break

        if core_count == 0:
            return

        from .symbol_table import ConfigurationNode

        # If EcuC module doesn't exist yet, create it
        if not ecuc_mod:
            ecuc_mod = ConfigurationNode(
                short_name='EcuC', node_type='module', path='/EcuC'
            )
            self.symbol_table.register_module('EcuC', ecuc_mod)
            self.symbol_table._path_index[ecuc_mod.path] = ecuc_mod

        # Add EcucHardware → EcucCoreDefinition hierarchy
        hw_node = ecuc_mod.get_child('EcucHardware')
        if not hw_node:
            hw_node = ConfigurationNode(
                short_name='EcucHardware', node_type='container',
                path='/EcuC/EcucHardware'
            )
            ecuc_mod.add_child(hw_node)
            self.symbol_table._path_index[hw_node.path] = hw_node

        core_def_wrapper = hw_node.get_child('EcucCoreDefinition')
        if not core_def_wrapper:
            core_def_wrapper = ConfigurationNode(
                short_name='EcucCoreDefinition', node_type='container',
                path='/EcuC/EcucHardware/EcucCoreDefinition',
                is_wrapper=True
            )
            hw_node.add_child(core_def_wrapper)
            self.symbol_table._path_index[core_def_wrapper.path] = core_def_wrapper

        # Create individual core definition stubs
        for i in range(core_count):
            stub_name = f"EcucCoreDefinition_{i}"
            core_path = f"/EcuC/EcucHardware/EcucCoreDefinition/{stub_name}"
            stub = ConfigurationNode(
                short_name=stub_name,
                node_type='container',
                path=core_path,
                definition_ref='/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition',
                index=i
            )
            stub.add_child(ConfigurationNode(
                short_name='EcucCoreId',
                node_type='parameter',
                path=f"{core_path}/EcucCoreId",
                value=i,
                param_type='INTEGER'
            ))
            core_def_wrapper.add_child(stub)
            # Index for path lookups
            self.symbol_table._path_index[core_path] = stub
            for child in stub.children:
                self.symbol_table._path_index[child.path] = child
            # Also register the ARXML-style reference path (double EcuC/EcuC form)
            arxml_path = f"/EcuC/EcuC/EcucHardware/EcucCoreDefinition_{i}"
            self.symbol_table._path_index[arxml_path] = stub

    # ========== Node Functions ==========
    
    def node_value(self, node_or_path: Any) -> Any:
        """Get the value of a node (with default fallback).
        ...
        """
        node = node_or_path
        path = None
        # Inside node:fallback("->...") a missing node is an error, as node:value() is in EB:
        # that is what makes the default apply (elsewhere it gives '', which templates expect)
        deferred = getattr(self, '_deferred', 0)
        if deferred and (node is None or (isinstance(node, list) and not node)):
            raise DeferredExpressionFailed("node:value() of a missing node")

        # Auto-resolve string paths
        if isinstance(node, str):
            # If the value is already a primitive (not a path-like string),
            # return it directly. This handles the case where the implicit VALUE
            # rule already extracted the scalar from a parameter node before
            # node:value() is called.
            # Path-like strings contain '/' or start with '.' or are a known child name.
            stripped = node.strip()
            if '/' not in stripped and not stripped.startswith('.'):
                current = self.context_stack.current_node()
                if current and hasattr(current, 'get_child') and current.get_child(stripped) is not None:
                    # It's a child name — resolve it
                    path = node
                    child = current.get_child(stripped)
                    resolved_val = child.get_value() if hasattr(child, 'get_value') else child
                    return resolved_val
                elif stripped.startswith('/'):
                    pass  # absolute path, proceed with resolution below
                else:
                    # Not a child name and not a path — it's already a value
                    return node

            path = str(node).strip()
            if path.startswith('/'):
                # Absolute path
                node = self.symbol_table.get_by_path(path)
            else:
                # Relative path
                current = self.context_stack.current_node()
                if current:
                    try:
                        # Attempt simple child lookup first
                        # For full XPath support, we rely on the renderer evaluating XPaths
                        # But bare paths passed as strings end up here.
                        # Simple traversal for now:
                        parts = path.split('/')
                        node = current
                        for part in parts:
                            if node is None: break
                            # Evaluate predicate? No, simplified
                            node = node.get_child(part)
                    except:
                        node = None
                        
            # If simple lookup failed, try XPath evaluation from current context
            # This handles both absolute and relative paths with complex predicates (like *[1])
            if node is None:
                try:
                    from . import xpath_engine
                    engine = xpath_engine.XPathEngine(self.symbol_table, self.context_stack, self)
                    result = engine.evaluate(path)
                    if result is not None:
                        # XPath may return list; get first element
                        if isinstance(result, list) and result:
                            node = result[0]
                        else:
                            node = result
                except Exception as e:
                    import logging
                    logging.debug(f"node:value(): XPath evaluation failed for '{path}': {e}")
                    node = None
        
        if node is None:
            if deferred:
                raise DeferredExpressionFailed(f"node:value() of a missing node: {path}")
            # If resolution failed, log a warning and return empty string
            # Do NOT return the path string as if it were the value - this causes template output errors
            if isinstance(path, str):
                import logging
                logging.warning(f"node:value(): Could not resolve path '{path}' to a node. Returning empty string.")
            # Always return '' (never None) so template truthiness is consistent
            # regardless of whether the input was a string path or already None.
            return ''
        
        # Robustness: If node is already a value (not a ConfigurationNode), return it
        if not hasattr(node, 'get_value') and not hasattr(node, 'value'):
            return node

        value = node.get_value() if hasattr(node, 'get_value') else node.value
        if deferred and value is None:
            raise DeferredExpressionFailed(
                f"node:value() of a parameter without a value: {getattr(node, 'path', '')}")

        param_type = getattr(node, 'param_type', None)
        if param_type:
            param_type = param_type.upper()

            # EB Tresos node:value() of a boolean returns the canonical XPath
            # boolean string 'true'/'false' (lowercase). Templates compare with
            # `node:value(X) = 'true'` and do their OWN C mapping to STD_ON/TRUE
            # via explicit [!IF!] blocks — the standard reference output contains
            # STD_ON/TRUE/FALSE but never a bare lowercase 'true', confirming the
            # mapping lives in the templates, not here. A name-based STD_ON/TRUE
            # heuristic here breaks every `= 'true'` comparison (e.g. SpiEnableCs,
            # SpiEnableDMA -> wrong CS mode, missing DMA blocks).
            if 'BOOLEAN' in param_type:
                return 'true' if self._parse_boolean(value) else 'false'

            # Reference -> Resolve
            if 'REFERENCE' in param_type or node.node_type == 'reference':
                return value

        return value
    
    def _parse_boolean(self, value: Any) -> bool:
        """Parse value as boolean"""
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ('true', '1', 'yes', 'on', 'std_on')
        if isinstance(value, (int, float)):
            return bool(value)
        return False
    
    def node_name(self, node: Optional['ConfigurationNode'] = None) -> str:
        """Get the short name of a node.

        For XDM choice containers (virtual nodes from /AUTOSAR/TOP-LEVEL-PACKAGES/*/ELEMENTS/*),
        returns the choice value (e.g. 'MODULE-DEF') to match EB Tresos behavior.
        """
        if node is None:
            return ""
        # XDM choice containers report their choice value as name
        xdm_val = getattr(node, '_xdm_choice_value', None)
        res = xdm_val if xdm_val else node.short_name
        return res
    
    def node_refs(self, nodes: Any) -> List['ConfigurationNode']:
        """Resolve each reference in a Tresos node set, retaining its order."""
        if not isinstance(nodes, list):
            nodes = [nodes]
        return [target for node in nodes if (target := self.node_ref(node)) is not None]

    def as_name(self, node: Optional['ConfigurationNode'] = None) -> str:
        """Return the configured AUTOSAR short name of a node or its singleton container."""
        if isinstance(node, list):
            node = node[0] if node else None
        if getattr(node, 'is_wrapper', False):
            if len(node.children) != 1:
                return ''
            node = node.children[0]
        return getattr(node, 'short_name', '')

    def node_path(self, node: Optional['ConfigurationNode'] = None) -> str:
        """Get the absolute path of a node"""
        if node is None:
            node = self.context_stack.current_node()
        if node is None:
            return ""
        return node.path

    def node_index(self, node: Optional['ConfigurationNode'] = None) -> int:
        """Get the index of a node (used for IDs).
        
        EB Tresos node:index() returns the master index of the node 
        within its container type.
        """
        if node is None:
            node = self.context_stack.current_node()
        if node is None:
            return 0
            
        # If it's a string (path), resolve it first
        if isinstance(node, str):
            node = self.node_ref(node)
            
        if node is None:
            return 0
            
        return getattr(node, 'index', 0)


    def node_ref(self, path_or_node: Union[str, 'ConfigurationNode']) -> Optional['ConfigurationNode']:
        """Resolve a reference node or path to its target node.

        For EB Tresos compatibility, this handles:
        1. Relative paths: Look for container by name or definition within current context
        2. Absolute paths: Resolve via symbol table
        3. Reference nodes: Get the target of the reference
        """
        if path_or_node is None:
            return None

        if isinstance(path_or_node, str):
            path_str = path_or_node.strip()

            # For relative paths with XPath features (contains /, *, [ etc.),
            # evaluate as XPath expression first to get the actual node
            if ('/' in path_str or '*' in path_str or '[' in path_str) and not path_str.startswith('/AUTOSAR'):
                # Use xpath engine to navigate to the node
                engine = getattr(self.renderer, '_xpath_engine', None) if self.renderer else None
                if engine:
                    node = engine.evaluate(path_str, return_node=True)
                    # evaluate() may return a list of nodes — take the first
                    if isinstance(node, list):
                        node = node[0] if node else None
                    if node is not None:
                        # Got the node via XPath - now recursively call node_ref
                        # to follow the reference if it's a reference node
                        return self.node_ref(node)

            # For simple names (not starting with /), look within current context first
            if not path_str.startswith('/'):
                current = self.context_stack.current_node()
                if current:
                    # Try direct child lookup by short_name
                    child = current.get_child(path_str)
                    if child:
                        return child

                    # EB Tresos behavior: If not found by exact name, try to find by definition name
                    # e.g., looking for 'McuModuleConfiguration' might match 'McuModuleConfiguration_0'
                    # if its definition ends with '/McuModuleConfiguration'
                    for child_node in current.children:
                        # Check if child's definition_ref matches the search term
                        if child_node.definition_ref:
                            def_name = child_node.definition_ref.split('/')[-1]
                            if def_name == path_str:
                                return child_node
                        # Also check if child's short_name starts with the search term
                        # (handles cases like McuModuleConfiguration_0 for McuModuleConfiguration)
                        if child_node.short_name.startswith(path_str + '_') or child_node.short_name == path_str:
                            return child_node

            # Try absolute path resolution via symbol table
            if self.symbol_table:
                res = self.symbol_table.resolve_reference(path_str)
                if res:
                    return res
            else:
                # If no symbol table, try fallback navigation from context
                current = self.context_stack.current_node()
                if current:
                    # For relative paths, try to navigate relative to current
                    parts = path_str.strip('/').split('/')
                    nav_current = current
                    for part in parts:
                        child = nav_current.get_child(part)
                        if child:
                            nav_current = child
                        else:
                            nav_current = None
                            break
                    if nav_current:
                        return nav_current

            return None

        # If it's a node, check if it's a reference type
        # EB Tresos behavior: If called on a non-reference node, usually returns the node itself
        # unless it strictly requires a reference. Given the template usage on containers,
        # we should pass through non-reference nodes.
        if hasattr(path_or_node, 'node_type') and path_or_node.node_type != 'reference':
            # Also check param_type just in case
            param_type = getattr(path_or_node, 'param_type', '')
            if 'REFERENCE' not in str(param_type).upper():
                return path_or_node

        # It is a reference node (or we treat it as one)
        target_path = path_or_node.get_value()
        if not target_path:
             return None

        target_path_str = str(target_path).strip()
        res = self.symbol_table.resolve_reference(target_path_str) if self.symbol_table else None

        # Fallback: vendor-specific ARXML stores MemoryBlock references as bare short-names
        # (e.g. 'EX_CODE' instead of a full path '/Os/MemoryBlock/EX_CODE').
        # When resolve_reference fails for a simple name (no '/'), search the path_index.
        if not res and '/' not in target_path_str and self.symbol_table:
            for _path, _node in self.symbol_table._path_index.items():
                if getattr(_node, 'short_name', None) == target_path_str:
                    res = _node
                    break

        # Virtual Node Fallback for EcuC Core Definitions (Fix for multi-core duplication)
        # EB Tresos templates often rely on EcuC hardware definitions that might be missing from exported ARXML.
        # We create stubs AND register them in the symbol table so that both node:ref() and
        # count(/AUTOSAR/.../EcuC/.../EcucCoreDefinition/*) work correctly.
        if not res and 'EcucHardware/EcucCoreDefinition_' in target_path_str:
            import re
            match = re.search(r'EcucHardware/EcucCoreDefinition_(\d+)$', target_path_str)
            if match:
                from .symbol_table import ConfigurationNode
                core_idx = match.group(1)
                stub_name = f"EcucCoreDefinition_{core_idx}"

                # Check if already registered in EcuC module
                ecuc_mod = self.symbol_table.get_module('EcuC')
                if ecuc_mod:
                    hw_node = ecuc_mod.get_child('EcucHardware')
                    if hw_node:
                        core_def_parent = hw_node.get_child('EcucCoreDefinition')
                        if core_def_parent:
                            existing = core_def_parent.get_child(stub_name)
                            if existing:
                                res = existing

                if not res:
                    with self.symbol_table.allow_mutation():
                        # Double-check after acquiring lock
                        existing_now = self.symbol_table._path_index.get(target_path_str)
                        if existing_now is not None:
                            return existing_now
                        # Create stub node
                        tree_path = f"/EcuC/EcucHardware/EcucCoreDefinition/{stub_name}"
                        res = ConfigurationNode(
                            short_name=stub_name,
                            node_type='container',
                            path=tree_path,
                            definition_ref='/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition'
                        )
                        # Add the EcucCoreId parameter child required by Os templates
                        res.add_child(ConfigurationNode(
                            short_name='EcucCoreId',
                            node_type='parameter',
                            path=f"{tree_path}/EcucCoreId",
                            value=core_idx,
                            param_type='INTEGER'
                        ))

                        # Register in symbol table under EcuC module hierarchy
                        ecuc_mod = self.symbol_table.get_module('EcuC')
                        if not ecuc_mod:
                            ecuc_mod = ConfigurationNode(
                                short_name='EcuC', node_type='module', path='/EcuC'
                            )
                            hw_node = ConfigurationNode(
                                short_name='EcucHardware', node_type='container',
                                path='/EcuC/EcucHardware'
                            )
                            ecuc_mod.add_child(hw_node)
                            core_def_parent = ConfigurationNode(
                                short_name='EcucCoreDefinition', node_type='container',
                                path='/EcuC/EcucHardware/EcucCoreDefinition',
                                is_wrapper=True
                            )
                            hw_node.add_child(core_def_parent)
                            self.symbol_table.register_module('EcuC', ecuc_mod)
                        else:
                            hw_node = ecuc_mod.get_child('EcucHardware')
                            core_def_parent = hw_node.get_child('EcucCoreDefinition') if hw_node else None

                        if core_def_parent:
                            core_def_parent.add_child(res)
                            # Index the new nodes for path lookup
                            self.symbol_table._path_index[res.path] = res
                            for child in res.children:
                                self.symbol_table._path_index[child.path] = child
                            # Also index by the original ARXML reference path for direct lookups
                            self.symbol_table._path_index[target_path_str] = res

        return res

    def node_contains_value(self, nodes, value) -> bool:
        """True if any node in the node-set has the given value (EB tresos node:containsValue)."""
        if nodes is None:
            return False
        items = nodes if isinstance(nodes, (list, tuple, set)) else [nodes]
        wanted = str(value).strip() if value is not None else None
        for item in items:
            if item is None:
                continue
            val = item.get_value() if hasattr(item, 'get_value') else item
            if val is None:
                continue
            if isinstance(val, bool):
                val = 'true' if val else 'false'
            if str(val).strip() == wanted:
                return True
        return False

    def node_isconsecutive(self, nodes: Any, start_value: Any = 0) -> bool:
        """True if numeric values of ``nodes`` form a contiguous range starting at ``start_value`` (EB tresos node:isconsecutive)."""
        def _to_int(val: Any) -> Optional[int]:
            if hasattr(val, 'get_value'):
                val = val.get_value()
            if val is None or isinstance(val, bool):
                return None
            if isinstance(val, int):
                return val
            if isinstance(val, float):
                return int(val) if val.is_integer() else None
            if isinstance(val, str):
                text = val.strip()
                if not text:
                    return None
                try:
                    if text.lower().startswith(('0x', '-0x', '+0x')):
                        return int(text, 16)
                    return int(text, 10)
                except ValueError:
                    try:
                        fval = float(text)
                        return int(fval) if fval.is_integer() else None
                    except ValueError:
                        return None
            return None

        start = _to_int(start_value)
        if start is None:
            start = 0

        if nodes is None:
            return True
        items = list(nodes) if isinstance(nodes, (list, tuple, set)) else [nodes]
        if not items:
            return True

        values: List[int] = []
        for item in items:
            if item is None:
                return False
            num = _to_int(item)
            if num is None:
                return False
            values.append(num)

        values.sort()
        return values == list(range(start, start + len(values)))

    def node_exists(self, path_or_node) -> bool:
        """Check if a path or node exists.

        Handles:
        1. String: Relative or absolute path check.
        2. Node: Returns True (unless it's a reference with no value).
        3. List: Returns True if non-empty.

        Important: For reference type nodes, this function checks whether the
        reference has a configured value. A reference node that exists in the
        definition but has no configured value is considered "not exists".
        """
        if path_or_node is None:
            return False

        if isinstance(path_or_node, list):
            # Handle node lists: check if any node is non-empty
            valid_items = [item for item in path_or_node if not self._is_node_empty(item)]
            return len(valid_items) > 0

        if hasattr(path_or_node, 'short_name') or hasattr(path_or_node, 'node_type'):
            # It's already a node - check if it's "empty" (param with no value or empty ref)
            if self._is_node_empty(path_or_node):
                return False
            return True

        if isinstance(path_or_node, str):
            # Handle XPath descendant syntax // which starts with / but is not a simple absolute path
            if path_or_node.startswith('//'):
                # Treat as XPath expression - fall through to XPath evaluation
                pass
            elif path_or_node.startswith('/'):
                node = self.symbol_table.get_by_path(path_or_node)
                if node is None:
                    node = self.symbol_table.resolve_reference(path_or_node)
                if node is not None:
                    return not self._is_node_empty(node)
                # Fall through to XPath engine for /ActiveEcuC/... or wrapper paths
            
            # Relative path or XPath expression
            current = self.context_stack.current_node()
            # Even if current is None, we might be able to evaluate absolute XPath like //Node
            
            # Check if it's a child name (only for simple relative names)
            if current and not '/' in path_or_node and not '[' in path_or_node:
                child = current.get_child(path_or_node)
                if child is not None:
                    # Check if it's an empty node
                    if self._is_node_empty(child):
                        return False
                    return True
            
            # Check if it's an XPath
            try:
                # Use renderer's xpath engine if available
                engine = getattr(self.renderer, '_xpath_engine', None)
                if not engine:
                    # Fallback if renderer not linked
                    from .xpath_engine import XPathEngine
                    engine = XPathEngine(self.symbol_table, self.context_stack, self)
                
                # For node:exists, we want the NODE, not the value.
                # So we must instruct evaluate() to return the node.
                # But XPathEngine.evaluate() signature varies. 
                # Let's check if we can pass return_node=True or use a specific method.
                # The current implementation of evaluate in xpath_engine.py supports return_node arg.
                res = engine.evaluate(path_or_node, return_node=True)
                
                if res is not None:
                    if isinstance(res, list):
                        # Filter out empty nodes
                        valid_items = [item for item in res if not self._is_node_empty(item)]
                        return len(valid_items) > 0
                    # Single result - check if it's empty
                    if self._is_node_empty(res):
                        return False
                    return True
            except Exception as e:
                pass
                
            return False

        return bool(path_or_node)

    def _is_node_empty(self, node) -> bool:
        """Check if a node represents a missing configuration.

        A node is "empty" if:
        1. It's a parameter with no configured value (value is None or empty string).
        2. It's a reference with no target (value is None or empty string).
        3. EB Tresos convention: ECUC-TEXTUAL-PARAM-VALUE with VALUE="None"
           marks an optional parameter as "not configured".
        """
        if not hasattr(node, 'node_type'):
            return False

        # Get the value
        value = node.value if hasattr(node, 'value') else getattr(node, 'value', None)

        if node.node_type == 'parameter':
            # Parameters with no value (None) or empty strings are considered non-existent
            if value is None or str(value).strip() == '':
                return True
            # EB Tresos convention: VALUE="None" in ECUC-TEXTUAL-PARAM-VALUE
            # marks an optional parameter as "not configured"
            if str(value).strip() == 'None':
                return True
            # NOTE: A configured value of 0.0 (e.g. a timeout/offset of 0.0) is a
            # legitimate value. EB Tresos does NOT treat 0.0 as absent, so we must
            # not special-case it here (previously this made node:exists() return
            # False for any '.'-containing string equal to 0.0).
            return False

        if node.node_type == 'reference':
            # References with no value are empty
            return value is None or str(value).strip() == ''

        return False
        
    def node_empty(self, path_or_node) -> bool:
        """Check if a node or path is empty.
        
        This is the functional opposite of node_exists.
        """
        return not self.node_exists(path_or_node)
    
    
    def node_refexists(self, path_or_node) -> bool:
        """Check if a reference exists and its target exists"""
        target = self.node_ref(path_or_node)
        return target is not None
    
    def node_current(self) -> Optional['ConfigurationNode']:
        """Get the current context node"""
        return self.context_stack.current_node()
    
    def node_fallback(self, value: Any, fallback: Any = None) -> Any:
        """Return value if it is not None/empty, otherwise return fallback.
        
        This is used in XPath expressions like:
            node:fallback(SomeParam, 0)
            node:fallback(../ParentParam, 'default')
        
        Args:
            value: The value to check (can be a node, parameter value, or None)
            fallback: The fallback value to return if value is None/empty
        
        Returns:
            value if non-empty, otherwise fallback
        """
        # EB's deferred form node:fallback("->expression", default): the expression is evaluated
        # here, in the current context, and an error or an empty result gives the default.  As in
        # EB, node:value() of a missing node is an error in it (see node_value).  A call the
        # engine does not implement still shows (unimplemented_calls), not hidden by the default.
        if isinstance(value, str) and value.lstrip().startswith('->'):
            renderer = getattr(self, 'renderer', None)
            if renderer is None:
                return fallback
            self._deferred = getattr(self, '_deferred', 0) + 1
            try:
                value = renderer._evaluate_expression(value.lstrip()[2:].strip())
            except Exception:  # noqa: BLE001 - a deferred expression that fails gives the default
                return fallback
            finally:
                self._deferred -= 1

        # If value is a ConfigurationNode, get its value
        if hasattr(value, 'get_value'):
            val = value.get_value()
        elif hasattr(value, 'value'):
            val = value.value
        else:
            val = value
        
        # Check if value is "empty" (None, empty string, or empty list)
        if val is None or val == '' or val == []:
            return fallback

        return val

    def node_when(self, condition: Any, when_true: Any = None, when_false: Any = None) -> Any:
        """EB node:when(condition, a, b): ``a`` when the condition is true, else ``b``.

        The condition is an XPath boolean: an empty node set, '' and 0 are false, so
        node:when(../Param, ...) tests that the parameter exists, not its value.
        """
        from . import values as ebv
        return when_true if ebv.to_boolean(condition) else when_false

    def text_concat(self, *args) -> Any:
        """EB text:concat: concatenate texts item by item.

        A sequence (node set, list) takes part item by item and a single value is repeated:
        text:concat('P_', list) prefixes every item, text:concat(list1, list2) joins them
        pairwise (up to the shorter one).  Without a sequence the result is one text.  An empty
        selection (None, e.g. an index past the end) is an empty sequence: the result is empty.
        """
        sequences = [[] if a is None else a for a in args if a is None or isinstance(a, (list, tuple))]
        if not sequences:
            return "".join(self.to_string(a) for a in args)
        length = min(len(s) for s in sequences)
        return ["".join(self.to_string(a[i] if isinstance(a, (list, tuple)) else a) for a in args)
                for i in range(length)]
    
    def node_order(self, nodes: Any, sort_expr: Optional[str] = None) -> List['ConfigurationNode']:
        """Sort nodes by a property or expression.

        Args:
            nodes: List of nodes to sort
            sort_expr: XPath expression to evaluate for each node as sort key
        """
        if nodes is None:
            return []

        # If it's a single node, wrap it in a list
        if hasattr(nodes, 'short_name') and not isinstance(nodes, list):
            nodes = [nodes]

        if not isinstance(nodes, (list, tuple)):
            try:
                nodes = list(nodes)
            except TypeError:
                return []

        if not nodes:
            return []

        # Filter out non-node objects (e.g. strings) that may have crept into the list
        nodes = [n for n in nodes if hasattr(n, 'get_child') or hasattr(n, 'short_name')]
        if not nodes:
            return []

        if sort_expr is None:
            # Default sort by short_name
            return sorted(nodes, key=lambda n: n.short_name if hasattr(n, 'short_name') else '')

        # If sort_expr got evaluated to a ConfigurationNode (because XPath was evaluated),
        # it means the sorting key couldn't be determined properly - fall back to short_name
        if hasattr(sort_expr, 'short_name'):
            # sort_expr is actually a ConfigurationNode, not a string expression
            return sorted(nodes, key=lambda n: n.short_name if hasattr(n, 'short_name') else '')

        # Ensure sort_expr is a string
        if not isinstance(sort_expr, str):
            return sorted(nodes, key=lambda n: n.short_name if hasattr(n, 'short_name') else '')

        # Cleanup sort_expr (strip quotes if present)
        sort_expr = sort_expr.strip().strip("'\"")

        # Create a sorting function
        def get_sort_key(node):
            # Guard: if node is not a real node object, return stable fallback
            if not hasattr(node, 'get_child'):
                return (2, '', str(node))
            # Temporarily push node to context for evaluation
            self.context_stack.push(node)
            try:
                inner_expr = sort_expr
                if inner_expr.startswith('node:value(') and inner_expr.endswith(')'):
                    inner_expr = inner_expr[11:-1].strip().strip("'\"")

                # Strip leading ./ if present
                if inner_expr.startswith('./'):
                    inner_expr = inner_expr[2:]

                # Handle common case: node:value(ParamName) or just ParamName
                inner_expr_orig = inner_expr
                val = None

                # Check if this is a complex expression (contains function calls or operators)
                has_functions = '(' in inner_expr or 'num:' in inner_expr or 'text:' in inner_expr or 'string:' in inner_expr

                if inner_expr == '@index':
                    # Document order index
                    val = getattr(node, 'index', getattr(node, 'config_index', 0))
                elif inner_expr == '.':
                    val = node.get_value() if hasattr(node, 'get_value') else getattr(node, 'value', None)
                elif has_functions and self.renderer:
                    # For complex expressions, use renderer's expression evaluator
                    val = self.renderer._evaluate_expression(inner_expr)
                elif '/' not in inner_expr and not '(' in inner_expr:
                    # Simple attribute lookup
                    child = node.get_child(inner_expr) if hasattr(node, 'get_child') else None
                    if child:
                        val = child.get_value()

                if val is None:
                    # Fallback to short_name if value not found, or empty string
                    if inner_expr == 'short_name':
                        val = node.short_name
                    else:
                        # Path traversal logic for complex expressions relative to node
                        if '/' in inner_expr and not has_functions:
                            current = node
                            parts = [p for p in inner_expr.split('/') if p and p != '.']
                            for part in parts:
                                if current:
                                    current = current.get_child(part) if hasattr(current, 'get_child') else None
                            if current:
                                val = current.get_value()

                # Robust sorting key generation
                if val is None:
                    return (2, "", node.short_name)

                # If it's numeric, use numeric sort
                try:
                    if isinstance(val, (int, float)):
                        return (0, float(val), node.short_name)
                    if isinstance(val, str) and val.strip():
                        s = val.strip()
                        # Handle hex
                        if s.startswith('0x') or s.startswith('0X'):
                            return (0, float(int(s, 16)), node.short_name)
                        # Handle decimal
                        if all(c.isdigit() or c in '.-' for c in s):
                            return (0, float(s), node.short_name)
                except:
                    pass

                # Fallback to string sort
                sort_key = (1, str(val), node.short_name)
                return sort_key
            finally:
                self.context_stack.pop()
        
        result = sorted(nodes, key=get_sort_key)
        
        return result

    
    # ========== Model Functions ==========

    def _current_module_root(self) -> Optional['ConfigurationNode']:
        """Return the root ConfigurationNode of the module currently being rendered."""
        renderer = getattr(self, 'renderer', None)
        cur_root = getattr(renderer, '_current_module_root', None) if renderer is not None else None
        if cur_root is not None:
            return cur_root
        stack = getattr(self.context_stack, '_stack', None)
        if stack:
            node = getattr(stack[0], 'node', None)
            while node is not None and getattr(node, 'parent', None) is not None:
                if getattr(node, 'node_type', None) == 'module':
                    return node
                node = node.parent
            if node is not None and getattr(node, 'node_type', None) == 'module':
                return node
        return None

    def as_modconf_all(self, module_name: str) -> List['ConfigurationNode']:
        """Get all module root nodes matching definition name ``module_name`` (current module first)."""
        from .renderer import _debug_log

        if module_name is None:
            return []

        preferred = self._current_module_root()
        if hasattr(self.symbol_table, 'get_modules_by_def'):
            nodes = self.symbol_table.get_modules_by_def(module_name, preferred=preferred)
        else:
            single = self.symbol_table.get_module(module_name)
            nodes = [single] if single is not None else []
        if not nodes:
            _debug_log(f"WARNING: Module '{module_name}' not loaded")
        return nodes

    def as_modconf(self, module_name: str) -> Optional['ConfigurationNode']:
        """Get a module's root configuration node strictly by definition name (current module first).

        This is the key function for cross-module access.
        Example: as:modconf('Mcu') returns the Mcu module root.
        """
        nodes = self.as_modconf_all(module_name)
        return nodes[0] if nodes else None


    
    def as_container(self, path: str) -> Optional['ConfigurationNode']:
        """Get a container by path from current context"""
        current = self.context_stack.current_node()
        if current is None:
            return None
        
        # Navigate from current node
        parts = [p for p in path.split('/') if p]
        node = current
        for part in parts:
            child = node.get_child(part)
            if child is None:
                return None
            node = child
        return node
    
    # ========== Number Functions ==========
    
    def num_i(self, value: Any) -> int:
        """Convert value to integer"""
        if value is None:
            return 0
            return 0
        if isinstance(value, list):
            if not value: return 0
            value = value[0]
            
        if isinstance(value, (int, bool)):
            return int(value)
        if isinstance(value, float):
            import math
            if math.isnan(value) or math.isinf(value):
                return 0
            return int(value)

        if isinstance(value, str):
            # Handle hex and fuzzy booleans
            val_lower = value.strip().lower()
            if val_lower.startswith('0x'):
                try:
                    return int(val_lower, 16)
                except ValueError:
                    return 0
            if val_lower == 'true':
                return 1
            if val_lower == 'false':
                return 0
            try:
                # Try as int first
                return int(val_lower)
            except ValueError:
                # Try as float, then truncate to int
                try:
                    return int(float(val_lower))
                except ValueError:
                    return 0

        # If it's a node, get its value
        if hasattr(value, 'get_value'):
            res = value.get_value()
            if res is None:
                return 0
            return self.num_i(res)

        if hasattr(value, 'value'):
            return self.num_i(value.value)

        return 0
    
    def num_f(self, value: Any) -> float:
        """Convert value to float (num:f function)"""
        if value is None:
            return 0.0
        if isinstance(value, list):
            if not value: return 0.0
            value = value[0]
            
        if isinstance(value, float):
            return value
        if isinstance(value, (int, bool)):
            return float(value)

        if isinstance(value, str):
            val_stripped = value.strip()
            if not val_stripped:
                return 0.0
            # Handle scientific notation and regular floats
            try:
                return float(val_stripped)
            except ValueError:
                return 0.0

        # If it's a node, get its value
        if hasattr(value, 'get_value'):
            return self.num_f(value.get_value())
        if hasattr(value, 'value'):
            return self.num_f(value.value)
        return 0.0
    
    def num_mul(self, list1: Any, list2: Any) -> Union[List[float], float]:
        """Multiply two values or two lists point-to-point (EB extension)."""
        def to_list(v):
            if isinstance(v, list):
                return v
            return [v]

        l1 = to_list(list1)
        l2 = to_list(list2)
        
        max_len = max(len(l1), len(l2))
        res = []
        for i in range(max_len):
            v1 = self.num_f(l1[i]) if i < len(l1) else 1.0
            v2 = self.num_f(l2[i]) if i < len(l2) else 1.0
            # EB specific: if product is integer-like, return as int
            prod = v1 * v2
            if prod == int(prod):
                res.append(int(prod))
            else:
                res.append(prod)
            
        if len(res) == 1 and not isinstance(list1, list) and not isinstance(list2, list):
            return res[0]
            
        return res
    
    def num_inttohex(self, value: Any, width: int = 0) -> str:
        """Convert integer to hex string."""
        int_val = self.num_i(value)


        # EB Tresos num:inttohex emits LOWERCASE hex digits (a-f). The standard
        # reference output confirms this: inttohex-generated values are lowercase
        # (e.g. (uint16)0x7f), while uppercase hex in the reference comes from
        # template string LITERALS (0xFF written verbatim), which this function
        # never touches. Emitting uppercase here diverges from the golden files.
        if width > 0:
            hex_str = format(int_val, f'0{width}x')
        else:
            hex_str = format(int_val, 'x') if int_val else '0'
        return f"0x{hex_str}"
    
    def num_hextoint(self, value: Any) -> int:
        """Convert hex string to integer"""
        if value is None:
            return 0
        if isinstance(value, (int, float)):
            return int(value)
        s = str(value).strip().lower()
        if s.startswith('0x'):
            try:
                return int(s, 16)
            except ValueError:
                return 0
        try:
            return int(s, 16)
        except ValueError:
            return 0

    def num_is_nan(self, value: Any) -> bool:
        """Check if value is not a number"""
        try:
            float(value)
            return False
        except (ValueError, TypeError):
            return True
    
    def num_isnumber(self, value: Any) -> bool:
        """Check if value is a number"""
        if value is None:
            return False
            
        # Unwrap ConfigurationNode if passed
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value
            
        if isinstance(value, (int, float)):
            return True
            
        if isinstance(value, str):
            # Strip quotes
            v = value.strip().strip('"\'')
            if not v:
                return False
                
            # Handle hex
            if v.lower().startswith('0x'):
                try:
                    int(v, 16)
                    return True
                except ValueError:
                    return False
            
            # Handle float/int
            try:
                float(v)
                return True
            except (ValueError, TypeError):
                return False
                
        return False
    
    # ========== String Functions ==========
    
    def to_string(self, value: Any) -> str:
        """XPath string() function - convert any value to string.
        
        Args:
            value: Any value to convert
            
        Returns:
            String representation of the value
        """
        if value is None:
            return ''
        
        # Unwrap list (NodeSet)
        if isinstance(value, list):
            if not value:
                return ''
            value = value[0]

        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value
        if isinstance(value, bool):
            return 'true' if value else 'false'       # Java Boolean.toString()
        if isinstance(value, float):
            return self._format_float_java(value)
        return str(value) if value is not None else ''

    def num_order(self, values: Any) -> List[Any]:
        """Numeric sort of a list (EB Tresos num:order).
        
        Handles:
        - List of numbers: [3, 1, 2] -> [1, 2, 3]
        - List of strings: ['10', '2'] -> ['2', '10'] (numeric conversion)
        - Single value: 1 -> [1]
        - None: -> []
        - Duplicate values: ['0', '100', '1', '0'] -> ['0', '1', '100'] (EB removes
          them; Os ORTI templates rely on it). Configuration nodes are kept as given.
        """
        if values is None:
            return []
            
        if not isinstance(values, (list, tuple)):
            values = [values]
            
        def parse_num(x):
            """Numeric value of x (a ConfigurationNode gives its value); None if not a number."""
            try:
                # If it's a ConfigurationNode, get its value
                if hasattr(x, 'get_value'):
                    v = x.get_value()
                elif hasattr(x, 'value'):
                    v = x.value
                else:
                    v = x

                if isinstance(v, str):
                    v = v.strip()
                    if not v: return 0
                    if v.startswith('0x') or v.startswith('0X'):
                        return int(v, 16)
                    if '.' in v: return float(v)
                    return int(v)
                if v is None: return 0
                return v
            except (ValueError, TypeError):
                return None

        # Helper to convert to numeric for sorting
        def to_num(x):
            n = parse_num(x)
            return 0 if n is None else n

        unique, seen = [], set()
        for x in values:
            if not (hasattr(x, 'get_value') or hasattr(x, 'value')):
                n = parse_num(x)
                key = n if n is not None else str(x)    # '0' and '00' are the same number
                if key in seen:
                    continue
                seen.add(key)
            unique.append(x)
        return sorted(unique, key=to_num)

    def node_isfirst(self, path_or_node: Optional[Any] = None) -> bool:
        """Check if current node is the first in iteration (EB Tresos node:isFirst)."""
        idx = self.context_stack.get_loop_index()
        return idx == 0

    def node_islast(self, path_or_node: Optional[Any] = None) -> bool:
        """Check if current node is the last in iteration (EB Tresos node:islast)."""
        idx = self.context_stack.get_loop_index()
        length = self.context_stack.get_loop_count()
        return idx == length - 1 and length > 0
    
    def string_concat(self, *args) -> str:
        """Concatenate strings"""
        # Special handling for concat('_', '') to result in '' (empty string)
        # This addresses the issue where variant:name() returns '' for "Default" variant,
        # and template's concat('_', variant:name()) incorrectly produces '_'
        if len(args) == 2 and (args[0] == '_' and (args[1] is None or str(args[1]) == '')) or \
                           ((args[0] is None or str(args[0]) == '') and args[1] == '_'):
            return ""

        return "".join(str(a) if a in (False, 0) or a else "" for a in args)
    
    def string_split(self, s: str, delimiter: str = " ") -> List[str]:
        """Split string by delimiter.

        Behavior varies by delimiter to match EB Tresos:
        - Space delimiter: filter ALL empty strings (handles multiple spaces,
          leading/trailing spaces in space-separated arrays like '2 2 ')
        - Other delimiters: preserve middle empty strings (critical for
          comma-separated data like '0,,4,256' where index positions matter),
          but filter leading and trailing empty strings. Leading empty strings
          are filtered because EB Tresos templates use hardcoded indices
          like text:split(path,'/')[4] assuming no leading empty from paths
          starting with '/'.
        """
        if not isinstance(s, str):
            # For lists (e.g. from num:mul), use Python str() to get "[2, 2]"
            # NOT to_string() which only takes the first element
            if isinstance(s, list):
                s = str(s)
            else:
                s = self.to_string(s)
        res = s.split(delimiter)
        if delimiter == ' ':
            # For space delimiter, filter all empty strings
            res = [x for x in res if x]
        else:
            # For other delimiters: remove leading and trailing empties,
            # but preserve middle empty strings
            while res and res[-1] == '':
                res.pop()
            while res and res[0] == '':
                res.pop(0)
        return res

    def string_join(self, items: Any, separator: str = " ") -> str:
        """Join list elements with a separator (EB Tresos text:join).

        text:join(list, separator) → separator.join(list)
        """
        if isinstance(items, list):
            return separator.join(str(x) for x in items)
        # If not a list, just return as string
        return str(items) if items is not None else ''

    def text_order(self, values: Any, direction: int = 0) -> List[str]:
        """Sort a Tresos string list in ascending or descending lexical order."""
        if values is None:
            return []
        if not isinstance(values, list):
            values = [values]
        return sorted((self.to_string(value) for value in values), reverse=self.num_i(direction) < 0)

    def string_trim(self, s: str) -> str:
        """Trim whitespace from string"""
        if not isinstance(s, str):
            s = str(s)
        return s.strip()
    
    def string_upper(self, s: str) -> str:
        """Convert string to uppercase"""
        if not isinstance(s, str):
            s = str(s)
        return s.upper()
    
    def string_lower(self, s: str) -> str:
        """Convert string to lowercase.
        
        Special handling for integers: if the value is a large integer 
        (likely a memory address from ECU resources), convert it to 
        lowercase hex string with 0x prefix.
        """
        if isinstance(s, int):
            # Large integers (> 0xFFFF) are likely memory addresses
            # Convert to hex string for proper template processing
            if s > 0xFFFF:
                return hex(s).lower()
            return str(s).lower()
        if not isinstance(s, str):
            s = str(s)
        return s.lower()
    
    def string_match(self, s: str, pattern: str) -> bool:
        """Check if string matches regex pattern"""
        if not isinstance(s, str):
            s = str(s)
        try:
            return bool(re.search(pattern, s))
        except re.error:
            return False
    
    def string_length(self, s: str) -> int:
        """Get string length. Formats floats like Java's Double.toString()
        for EB Tresos compatibility."""
        if s is None:
            return 0
        if not isinstance(s, str):
            if isinstance(s, float):
                s = self._format_float_java(s)
            else:
                s = str(s)
        return len(s)

    @staticmethod
    def _format_float_java(value: float) -> str:
        """Format float like Java's Double.toString() for EB Tresos compatibility.

        Java uses scientific notation for |value| >= 1e7 or |value| < 1e-3.
        Python: str(200000000.0) -> "200000000.0", str(4e-08) -> "4e-08"
        Java:   "2.0E8",                           "4.0E-8"
        """
        import math
        if value == 0.0:
            return '-0.0' if str(value) == '-0.0' else '0.0'
        abs_val = abs(value)
        sign = '-' if value < 0 else ''
        # Java uses scientific notation for values >= 1e7 or < 1e-3
        if abs_val >= 1e7 or abs_val < 1e-3:
            exp = int(math.floor(math.log10(abs_val)))
            mantissa = abs_val / (10.0 ** exp)
            m_str = f"{mantissa:.15g}"
            if '.' not in m_str:
                m_str += '.0'
            else:
                m_str = m_str.rstrip('0')
                if m_str.endswith('.'):
                    m_str += '0'
            return f"{sign}{m_str}E{exp}"
        else:
            s = repr(value)
            if '.' not in s:
                s += '.0'
            return s
    
    def string_contains(self, s, substring: str) -> bool:
        """Check if string contains substring, or if list contains element.

        In EB Tresos, text:contains(list, value) checks list membership.
        Standard XPath contains(string, substring) checks string containment.
        """
        if isinstance(s, list):
            # EB Tresos text:contains(ecu:list(...), value): list membership
            # Unwrap ConfigurationNode to value if needed
            items_str = []
            for item in s:
                if hasattr(item, 'get_value'):
                    items_str.append(str(item.get_value()))
                else:
                    items_str.append(str(item))
            # Also unwrap substring (may be a ConfigurationNode or list of nodes)
            sub_str = str(substring)
            if hasattr(substring, 'get_value'):
                sub_str = str(substring.get_value())
            elif isinstance(substring, list):
                if len(substring) >= 1:
                    # Use the first value - in correct parent navigation,
                    # ../../../../IntcIntSrcClass should return a single node.
                    # If multiple are returned, use the first (closest match).
                    v = substring[0]
                    sub_str = str(v.get_value()) if hasattr(v, 'get_value') else str(v)
            return sub_str in items_str
        if not isinstance(s, str):
            s = str(s)
        return str(substring) in s
    
    def text_grep(self, items: Any, pattern: str) -> List[str]:
        """Filter list items matching a regex pattern (text:grep).
        
        Args:
            items: List of strings, or a single string (will be treated as list of 1)
            pattern: Regex pattern
            
        Returns:
            List of matching strings
        """
        if items is None:
            return []
            
        # Normalize to list
        if not isinstance(items, list):
            # Unwrap a single ConfigurationNode to its value, matching the
            # per-item unwrapping done inside the loop below. Otherwise str()
            # would stringify the object repr rather than the parameter value.
            if hasattr(items, 'get_value'):
                items = [str(items.get_value())]
            else:
                items = [str(items)]
            
        import re
        result = []
        try:
            regex = re.compile(str(pattern))
            for item in items:
                # Unwrap node value if needed
                if hasattr(item, 'get_value'):
                    s = str(item.get_value())
                else:
                    s = str(item)
                    
                if regex.search(s):
                    result.append(s)
        except re.error:
            # Invalid regex, return empty or log error
            pass
            
        return result  # empty list [] when no matches — never the string '[]'

    def string_substring(self, s: str, start: Any, length: Any = None) -> str:
        """Extract substring from string."""
        if s is None: return ""
        if not isinstance(s, str): s = str(s)
        
        try:
            start_num = int(self.num_i(start))
            length_num = int(self.num_i(length)) if length is not None else None
            
            # 1-indexed to 0-indexed
            py_start = max(0, start_num - 1)
            if length_num is not None:
                return s[py_start : py_start + length_num]
            return s[py_start:]
        except (ValueError, TypeError):
            return ""

    def string_substring_after(self, s: str, delimiter: str) -> str:
        """Extract portion of string after delimiter"""
        if s is None or delimiter is None: return ""
        s, d = str(s), str(delimiter)
        if d not in s: return ""
        return s.split(d, 1)[1]

    def string_substring_before(self, s: str, delimiter: str) -> str:
        """Extract portion of string before delimiter"""
        if s is None or delimiter is None: return ""
        s, d = str(s), str(delimiter)
        if d not in s: return ""
        return s.split(d, 1)[0]
    
    def string_replace(self, s: Any, old: str, new: str) -> str:
        """Replace substrings"""
        if s is None: return ""
        return str(s).replace(str(old), str(new))
    
    def normalize_space(self, s: Any = None) -> str:
        """XPath normalize-space() function.
        
        Strips leading and trailing whitespace and replaces sequences of
        whitespace characters with a single space.
        
        Args:
            s: String to normalize. If None or not provided, uses current context node's value.
            
        Returns:
            Normalized string
        """
        if s is None:
            # Get value from current context node
            current = self.context_stack.current_node()
            if current:
                s = current.get_value() if hasattr(current, 'get_value') else str(current)
            else:
                return ""
        
        # Unwrap ConfigurationNode if needed
        if hasattr(s, 'get_value'):
            s = s.get_value()
        elif hasattr(s, 'value'):
            s = s.value
        
        if s is None:
            return ""
        
        # Convert to string and normalize whitespace
        import re
        s = str(s)
        # Replace all whitespace sequences with single space and strip
        return re.sub(r'\s+', ' ', s).strip()

    def set_variant(self, variant: str):
        """Set the current variant name."""
        self._variant_name = variant or ""

    def set_variants(self, variants: Optional[List[str]]):
        """Set the full list of variants defined in the project."""
        self._variants = [v for v in (variants or []) if v]

    def _is_real_variant(self) -> bool:
        """Whether a non-Default variant is active in the project."""
        return bool(self._variant_name) and self._variant_name != "Default"

    def _effective_variants(self) -> List[str]:
        """Return configured variants, treating sole implicit 'Default' as none."""
        if self._variants:
            if len(self._variants) == 1 and self._variants[0] == "Default":
                return []
            return list(self._variants)
        if self._is_real_variant():
            return [self._variant_name]
        return []
 
    def variant_name(self) -> str:
        """Get the current variant name ('' for the implicit Default)."""
        return self._variant_name if self._variant_name and self._variant_name != "Default" else ""

    def count(self, items) -> int:
        """Count items in a collection or node's children.
        
        EB Templates often use count(XPath) where XPath might return a single node or a list.
        """
        if items is None:
            return 0
            
        if isinstance(items, list):
            return len(items)
            
        if hasattr(items, 'short_name') or hasattr(items, 'node_type'):
            # It's a single ConfigurationNode (wrapped or overlay)
            return 1
            
        # For non-node, non-list items (like simple strings or numbers)
        # If it's a string, we treat it as 1 item (don't count characters!)
        if isinstance(items, str):
            return 1 if items else 0
            
        # collections/iterables except strings/bytes
        if hasattr(items, '__len__') and not isinstance(items, (str, bytes)):
            try:
                return len(items)
            except:
                pass
                
        # Default truthiness count
        return 1 if items else 0

    def xpath_position(self) -> int:
        """XPath position() function - returns current context position.

        In a LOOP or predicate, this returns the 1-based position of the current item.
        The position is set by the XPath engine during iteration.
        """
        if hasattr(self, 'context_stack') and self.context_stack.has_variable('position'):
            return self.context_stack.get_variable('position')
        # Default to 1 if position not set
        return 1

    def xpath_last(self) -> int:
        """XPath last() function - returns the total count of items in current context.

        In a LOOP or predicate, this returns the total number of items being iterated.
        The last value is set by the XPath engine during iteration.
        """
        if hasattr(self, 'context_stack') and self.context_stack.has_variable('last'):
            return self.context_stack.get_variable('last')
        # Default to 1 if last not set
        return 1

    # ========== Aggregate Functions (XPath 2.0 / Extensions) ==========

    def _extract_numeric_values(self, items: Any) -> List[float]:
        """Helper to extract numeric values from items (nodes or values).

        Args:
            items: A node, list of nodes, list of values, or single value

        Returns:
            List of numeric values (floats)
        """
        if items is None:
            return []

        # Normalize to list
        if not isinstance(items, list):
            items = [items]

        values = []
        for item in items:
            # Extract value from node if needed
            if hasattr(item, 'get_value'):
                val = item.get_value()
            elif hasattr(item, 'value'):
                val = item.value
            else:
                val = item

            # Convert to numeric
            if val is None:
                continue
            if isinstance(val, (int, float)):
                values.append(float(val))
            elif isinstance(val, str):
                val_stripped = val.strip()
                if not val_stripped:
                    continue
                # Handle hex
                if val_stripped.lower().startswith('0x'):
                    try:
                        values.append(float(int(val_stripped, 16)))
                    except ValueError:
                        continue
                else:
                    try:
                        values.append(float(val_stripped))
                    except ValueError:
                        continue
            elif isinstance(val, bool):
                values.append(1.0 if val else 0.0)

        return values

    def xpath_sum(self, items: Any) -> float:
        """XPath sum() - Sum of numeric values in a node-set.

        Args:
            items: A node-set or list of numeric values

        Returns:
            Sum of all numeric values (0 if empty)
        """
        values = self._extract_numeric_values(items)
        return sum(values) if values else 0.0

    def xpath_avg(self, items: Any) -> float:
        """XPath avg() - Average of numeric values (XPath 2.0 extension).

        Args:
            items: A node-set or list of numeric values

        Returns:
            Average of all numeric values (0 if empty)
        """
        values = self._extract_numeric_values(items)
        if not values:
            return 0.0
        return sum(values) / len(values)

    def xpath_min(self, items: Any) -> Optional[float]:
        """XPath min() - Minimum numeric value in a node-set.

        Args:
            items: A node-set or list of numeric values

        Returns:
            Minimum value, or None if empty
        """
        values = self._extract_numeric_values(items)
        if not values:
            return None
        return min(values)

    def xpath_max(self, items: Any) -> Optional[float]:
        """XPath max() - Maximum numeric value in a node-set.

        Args:
            items: A node-set or list of numeric values

        Returns:
            Maximum value, or None if empty
        """
        values = self._extract_numeric_values(items)
        if not values:
            return None
        return max(values)

    # ========== Math Functions ==========

    def xpath_round(self, value: Any) -> int:
        """XPath round() - Round to nearest integer.

        Uses "round half away from zero" semantics (XPath standard):
        - round(2.5) = 3
        - round(-2.5) = -3

        Args:
            value: Numeric value to round

        Returns:
            Rounded integer
        """
        if value is None:
            return 0

        # Unwrap node
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value

        if isinstance(value, str):
            value = value.strip()
            if value.lower().startswith('0x'):
                try:
                    return int(value, 16)
                except ValueError:
                    return 0
            try:
                value = float(value)
            except ValueError:
                return 0

        if isinstance(value, (int, float)):
            # XPath uses "round half away from zero"
            import math
            if value >= 0:
                return int(math.floor(value + 0.5))
            else:
                return int(math.ceil(value - 0.5))

        return 0

    def xpath_floor(self, value: Any) -> int:
        """XPath floor() - Round down to nearest integer.

        Args:
            value: Numeric value

        Returns:
            Floor of value
        """
        import math

        if value is None:
            return 0

        # Unwrap node
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value

        if isinstance(value, str):
            value = value.strip()
            if value.lower().startswith('0x'):
                try:
                    return int(value, 16)
                except ValueError:
                    return 0
            try:
                value = float(value)
            except ValueError:
                return 0

        if isinstance(value, (int, float)):
            return int(math.floor(value))

        return 0

    def xpath_ceiling(self, value: Any) -> int:
        """XPath ceiling() - Round up to nearest integer.

        Args:
            value: Numeric value

        Returns:
            Ceiling of value
        """
        import math

        if value is None:
            return 0

        # Unwrap node
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value

        if isinstance(value, str):
            value = value.strip()
            if value.lower().startswith('0x'):
                try:
                    return int(value, 16)
                except ValueError:
                    return 0
            try:
                value = float(value)
            except ValueError:
                return 0

        if isinstance(value, (int, float)):
            return int(math.ceil(value))

        return 0

    def xpath_abs(self, value: Any) -> float:
        """XPath abs() - Absolute value (XPath 2.0).

        Args:
            value: Numeric value

        Returns:
            Absolute value
        """
        if value is None:
            return 0.0

        # Unwrap node
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value

        if isinstance(value, str):
            value = value.strip()
            if value.lower().startswith('0x'):
                try:
                    return abs(int(value, 16))
                except ValueError:
                    return 0.0
            try:
                value = float(value)
            except ValueError:
                return 0.0

        if isinstance(value, (int, float)):
            return abs(value)

        return 0.0

    def xpath_number(self, value: Any = None) -> float:
        """XPath number() - Convert a value to a number.

        Args:
            value: Value to convert to number

        Returns:
            Numeric value as float
        """
        if value is None:
            return float('nan')

        # Unwrap node
        if hasattr(value, 'get_value'):
            value = value.get_value()
        elif hasattr(value, 'value'):
            value = value.value

        if isinstance(value, bool):
            return 1.0 if value else 0.0

        if isinstance(value, (int, float)):
            return float(value)

        if isinstance(value, str):
            value = value.strip()
            if value.lower().startswith('0x'):
                try:
                    return float(int(value, 16))
                except ValueError:
                    return float('nan')
            try:
                return float(value)
            except ValueError:
                return float('nan')

        return float('nan')

    # ========== Additional String Functions ==========

    def xpath_translate(self, s: Any, from_chars: str, to_chars: str) -> str:
        """XPath translate() - Character-by-character replacement.

        Each character in 'from_chars' is replaced by the corresponding
        character in 'to_chars'. If 'from_chars' is longer, extra characters
        are deleted.

        Example:
            translate('bar', 'abc', 'ABC') = 'BAr'
            translate('--aaa--', 'abc-', 'ABC') = 'AAA' (- is deleted)

        Args:
            s: Source string
            from_chars: Characters to replace
            to_chars: Replacement characters

        Returns:
            Translated string
        """
        if s is None:
            return ""

        # Unwrap node
        if hasattr(s, 'get_value'):
            s = s.get_value()
        elif hasattr(s, 'value'):
            s = s.value

        s = str(s) if s is not None else ""
        from_chars = str(from_chars) if from_chars else ""
        to_chars = str(to_chars) if to_chars else ""

        # Build translation table
        result = []
        for char in s:
            if char in from_chars:
                idx = from_chars.index(char)
                if idx < len(to_chars):
                    result.append(to_chars[idx])
                # else: character is deleted (from_chars longer than to_chars)
            else:
                result.append(char)

        return ''.join(result)

    def xpath_starts_with(self, s: Any, prefix: str) -> bool:
        """XPath starts-with() - Check if string starts with prefix.

        Args:
            s: Source string
            prefix: Prefix to check

        Returns:
            True if s starts with prefix
        """
        if s is None:
            return prefix == "" or prefix is None

        # Unwrap node
        if hasattr(s, 'get_value'):
            s = s.get_value()
        elif hasattr(s, 'value'):
            s = s.value

        s = str(s) if s is not None else ""
        prefix = str(prefix) if prefix else ""

        return s.startswith(prefix)

    def xpath_ends_with(self, s: Any, suffix: str) -> bool:
        """XPath ends-with() - Check if string ends with suffix (XPath 2.0).

        Args:
            s: Source string
            suffix: Suffix to check

        Returns:
            True if s ends with suffix
        """
        if s is None:
            return suffix == "" or suffix is None

        # Unwrap node
        if hasattr(s, 'get_value'):
            s = s.get_value()
        elif hasattr(s, 'value'):
            s = s.value

        s = str(s) if s is not None else ""
        suffix = str(suffix) if suffix else ""

        return s.endswith(suffix)

    def xpath_format_number(self, number: Any, format_str: str, decimal_format: str = None) -> str:
        """XPath format-number() - Format a number according to a pattern.

        Supports common format patterns:
        - '#' - Digit, zero shows as absent
        - '0' - Digit, zero shows as 0
        - '.' - Decimal separator
        - ',' - Grouping separator
        - '%' - Multiply by 100 and show as percentage

        Examples:
            format-number(1234.5, '#,###.##') = '1,234.5'
            format-number(0.75, '#.00') = '.75'
            format-number(0.75, '0.00') = '0.75'
            format-number(0.5, '#%') = '50%'

        Args:
            number: Number to format
            format_str: Format pattern
            decimal_format: Optional decimal format name (ignored in this impl)

        Returns:
            Formatted number string
        """
        if number is None:
            return ""

        # Unwrap node
        if hasattr(number, 'get_value'):
            number = number.get_value()
        elif hasattr(number, 'value'):
            number = number.value

        # Convert to float
        if isinstance(number, str):
            number = number.strip()
            if number.lower().startswith('0x'):
                try:
                    number = int(number, 16)
                except ValueError:
                    return ""
            else:
                try:
                    number = float(number)
                except ValueError:
                    return ""

        if not isinstance(number, (int, float)):
            return ""

        format_str = str(format_str) if format_str else "#"

        # Handle percentage
        is_percent = '%' in format_str
        if is_percent:
            number = number * 100
            format_str = format_str.replace('%', '')

        # Parse format pattern
        use_grouping = ',' in format_str
        format_str = format_str.replace(',', '')

        # Split into integer and decimal parts
        if '.' in format_str:
            int_fmt, dec_fmt = format_str.split('.', 1)
        else:
            int_fmt = format_str
            dec_fmt = ""

        # Determine decimal places
        dec_places = len(dec_fmt)

        # Format the number
        if dec_places > 0:
            formatted = f"{number:.{dec_places}f}"
        else:
            formatted = str(int(round(number)))

        # Split formatted number
        if '.' in formatted:
            int_part, dec_part = formatted.split('.')
        else:
            int_part = formatted
            dec_part = ""

        # Handle integer format (leading zeros vs optional digits)
        min_int_digits = int_fmt.count('0')
        if min_int_digits > 0 and len(int_part.lstrip('-')) < min_int_digits:
            sign = '-' if int_part.startswith('-') else ''
            int_part = sign + int_part.lstrip('-').zfill(min_int_digits)

        # Add grouping separators
        if use_grouping:
            sign = ''
            if int_part.startswith('-'):
                sign = '-'
                int_part = int_part[1:]
            # Add commas every 3 digits from the right
            int_part = sign + ','.join([
                int_part[max(0, i-3):i]
                for i in range(len(int_part), 0, -3)
            ][::-1])

        # Handle decimal format
        if dec_fmt:
            # Determine min decimal digits (count of '0')
            min_dec_digits = dec_fmt.count('0')
            # Pad or trim decimal part
            if len(dec_part) < min_dec_digits:
                dec_part = dec_part.ljust(min_dec_digits, '0')
            # Strip trailing zeros for '#' positions
            optional_positions = len(dec_fmt) - min_dec_digits
            if optional_positions > 0:
                # Keep at least min_dec_digits
                while len(dec_part) > min_dec_digits and dec_part.endswith('0'):
                    dec_part = dec_part[:-1]
            result = f"{int_part}.{dec_part}" if dec_part else int_part
        else:
            result = int_part

        # Add percent sign back
        if is_percent:
            result += '%'

        return result

    # ========== Special XPath Functions ==========

    def xpath_document(self, uri: Any, base: Any = None) -> Optional[Any]:
        """XPath document() - Load external XML document.

        Note: This is a limited implementation. Full external document
        loading is not supported in this context. Returns None with a warning.

        Args:
            uri: URI of the document to load
            base: Optional base URI for resolution

        Returns:
            None (external documents not supported)
        """
        from .renderer import _debug_log
        _debug_log(f"WARNING: document('{uri}') - external document loading not supported")
        return None

    def xpath_id(self, id_value: Any) -> Optional[Any]:
        """XPath id() - Select element by ID.

        Note: This requires DTD/Schema ID attribute declarations which
        are not available in this AUTOSAR configuration context.
        Falls back to searching for elements with matching short_name.

        Args:
            id_value: ID value to search for (can be space-separated list)

        Returns:
            Matching node(s) or None
        """
        if id_value is None:
            return None

        # Unwrap node
        if hasattr(id_value, 'get_value'):
            id_value = id_value.get_value()
        elif hasattr(id_value, 'value'):
            id_value = id_value.value

        id_str = str(id_value) if id_value else ""
        ids = id_str.split()

        if not ids:
            return None

        # Search for nodes with matching short_name
        results = []
        for module in self.symbol_table.get_all_modules():
            module_node = self.symbol_table.get_module(module)
            if module_node:
                for child in module_node.get_children_recursive():
                    if hasattr(child, 'short_name') and child.short_name in ids:
                        results.append(child)

        if not results:
            return None
        if len(results) == 1:
            return results[0]
        return results

    def xpath_key(self, key_name: str, value: Any) -> Optional[Any]:
        """XPath key() - Select elements using a key defined by xsl:key.

        Note: This requires XSLT key definitions which are not available.
        This is a stub implementation that always returns None.

        Args:
            key_name: Name of the key (as defined in xsl:key)
            value: Value to look up

        Returns:
            None (key definitions not supported)
        """
        from .renderer import _debug_log
        _debug_log(f"WARNING: key('{key_name}', '{value}') - XSLT key definitions not supported")
        return None

    def logical_not(self, value: Any) -> bool:
        """Logical NOT"""
        return not bool(value)
    
    # ========== Variant Functions (MUST-Minimal per spec 4.4) ==========
    
    def variant_check(self, condition: str = "") -> bool:
        """Check a Variant condition.

        Per spec 4.4: If Project has no Variant information,
        all Variant judgments return true.
        """
        cond = (condition or "").strip()
        if cond in ("false", "False", "0"):
            return False
        if not cond or cond in ("true", "True", "1"):
            return True
        if not self._variants and not self._is_real_variant():
            return True
        eff_active = self._variant_name or ("Default" if "Default" in self._variants else "")
        if eff_active:
            return cond == eff_active
        return cond in self._variants
    
    def variant_exists(self, variant_name: str = "") -> bool:
        """Check if a Variant exists in the project's effective variant list."""
        vname = (variant_name or "").strip()
        if not vname:
            return True
        return vname in self._effective_variants()

    def variant_all(self) -> List[str]:
        """Get all variant names defined in the project.

        Returns a list of all variant names. A sole implicit 'Default' variant
        is treated as no explicit post-build variant ([]).
        """
        return self._effective_variants()

    # ========== Variable Functions ==========

    def var_defined(self, var_name: str) -> bool:
        """Check if a variable is defined in the current context.

        Args:
            var_name: Name of the variable (without $ prefix)

        Returns:
            True if the variable is defined, False otherwise
        """
        # Remove $ prefix if present
        if var_name.startswith('$'):
            var_name = var_name[1:]
        return self.context_stack.has_variable(var_name)

    def var_set(self, var_name: str, value: Any) -> str:
        """Set a variable in the current context.

        Args:
            var_name: Name of the variable (without $ prefix)
            value: Value to set

        Returns:
            Empty string (no output)
        """
        # Remove $ prefix if present
        if var_name.startswith('$'):
            var_name = var_name[1:]
        self.context_stack.set_variable(var_name, value)
        return ""

    # ========== EcuC Interface Functions (per spec 4.1/4.2) ==========
    
    def ecuc_get_param_value(self, path: str) -> Any:
        """Get parameter value by path.
        
        Per spec 4.1: If parameter does not exist, throw diagnosable error (not silent fail).
        
        Args:
            path: Path to parameter
            
        Returns:
            TypedValue or raises error
        """
        # Start from current context
        current = self.context_stack.current_node()
        if current is None:
            from .errors import DanglingReferenceError
            raise DanglingReferenceError(path, "ecuC:getParamValue called with no context")
        
        # Navigate to parameter
        parts = [p for p in path.split('/') if p]
        node = current
        for part in parts:
            if node is None:
                break
            node = node.get_child(part)
        
        if node is None:
            from .errors import DanglingReferenceError
            raise DanglingReferenceError(path, f"Parameter not found from {current.path}")
        
        return self.node_value(node)
    
    def ecuc_get_containers(self, container_path: str) -> List['ConfigurationNode']:
        """Get containers by path.
        
        Per spec 4.2: Returns list of containers with stable index.
        
        Args:
            container_path: Path to container definition
            
        Returns:
            List of Container objects with index attribute
        """
        current = self.context_stack.current_node()
        if current is None:
            return []
        
        # Navigate to container parent
        parts = [p for p in container_path.split('/') if p]
        node = current
        for part in parts[:-1]:
            if node is None:
                return []
            node = node.get_child(part)
        
        if node is None:
            return []
        
        # Get all children matching the container name
        target_name = parts[-1] if parts else ""
        containers = []
        for child in node.children:
            if child.short_name.startswith(target_name) or target_name == "*":
                containers.append(child)
        
        return containers
    
    def ecuc_get_reference(self, ref_path: str) -> Optional['ConfigurationNode']:
        """Get reference target by path.
        
        Per spec 8.1: Must support ECUC Reference resolution.
        Per spec 8.2: Must allow cross-module access.
        
        Args:
            ref_path: Path to reference parameter
            
        Returns:
            Target object or raises error
        """
        # Get the reference node first
        current = self.context_stack.current_node()
        if current is None:
            from .errors import DanglingReferenceError
            raise DanglingReferenceError(ref_path, "No context for reference resolution")
        
        # Navigate to reference
        parts = [p for p in ref_path.split('/') if p]
        node = current
        for part in parts:
            if node is None:
                break
            node = node.get_child(part)
        
        if node is None:
            from .errors import DanglingReferenceError
            raise DanglingReferenceError(ref_path, f"Reference not found from {current.path}")
        
        # Resolve the reference to its target
        return self.node_ref(node)

    def ecu_get(self, path: str, warn: bool = True) -> Any:
        """Get ECU resource parameter (XDM-G).

        Lookup order:
        1. User-provided ecu_resources dictionary (for testing/overrides)
        2. Module configuration query (from loaded define files)
        3. Module definition default values
        4. Return None with warning if not found

        Args:
            path: Resource path like 'Port.RXMUX_IOMMON0_33_0'.
            warn: When False, suppress the "not found"/"not loaded" log
                warnings. Used by ecu:has(), which is an existence probe and
                must stay silent for absent paths (otherwise every guarded
                lookup spams the log).
        """
        from .renderer import _debug_log

        # Helper: ecu:get always returns scalar/string (not list).
        # Lists are for ecu:list(). If value is a list, join back to
        # comma-separated string to match EB Tresos ecu:get() semantics.
        # (Properties files use comma-separated values; templates split by ', ')
        def _as_scalar(val):
            if isinstance(val, list):
                return ', '.join(str(v) for v in val)
            return val

        # 1. User override (retained for testing)
        # Try exact match first (flat key like "Eth.MaxTxRam")
        if path in self.ecu_resources:
            return _as_scalar(self.ecu_resources[path])

        # Try nested match (if ecu_resources is structured as {module: {param: val}})
        if '.' in path:
            p_parts = path.split('.')
            curr = self.ecu_resources
            for p in p_parts:
                if isinstance(curr, dict) and p in curr:
                    curr = curr[p]
                else:
                    curr = None
                    break
            if curr is not None:
                return _as_scalar(curr)

        # 1c. Case-insensitive fallback over flat resource keys. EB Tresos
        # resolves ecu:get keys case-insensitively; templates that build a key
        # from num:inttohex output (uppercase 'A') must still match a lowercase
        # resource key ('...a'). Resource keys have no case-collisions, so this
        # is unambiguous. Built once and cached per ecu_resources identity.
        if self.ecu_resources:
            if self._ecu_resources_ci is None or self._ecu_resources_ci_src is not self.ecu_resources:
                self._ecu_resources_ci = {
                    k.lower(): v for k, v in self.ecu_resources.items()
                    if isinstance(k, str)
                }
                self._ecu_resources_ci_src = self.ecu_resources
            ci_val = self._ecu_resources_ci.get(path.lower())
            if ci_val is not None:
                return _as_scalar(ci_val)

        # 2. Parse path "Module.ParamName" or "Module.Container.ParamName"

        # 2. Parse path "Module.ParamName" or "Module.Container.ParamName"
        parts = path.split('.')
        if len(parts) < 2:
            _debug_log(f"WARNING: ecu:get('{path}') - invalid path format")
            return None

        # Custom logic for Resource.NumOfCores which is usually derived from the module configuration
        if path == "Resource.NumOfCores":
            res_mod = self.symbol_table.get_module('Resource')
            if res_mod:
                try:
                    # Use local XPath engine to avoid imports loop
                    from .xpath_engine import XPathEngine
                    engine = XPathEngine(self.symbol_table, self.context_stack, self)
                    cores = engine.evaluate("as:modconf('Resource')[1]/ResourceCoreConfigSet/ResourceCoreConfig/*", return_node=True)
                    if isinstance(cores, list):
                        return len(cores)
                except Exception:
                    pass

        module_name = parts[0]
        param_parts = parts[1:]

        # 3. Get module from SymbolTable
        module = self.symbol_table.get_module(module_name)
        if module is None:
            # Do NOT silently fall back to the 'Resource' module: a same-named
            # parameter there would yield a wrong value with no caller signal.
            # The caller can use ecu:has() to decide on a fallback explicitly.
            if warn:
                logger.warning(f"ecu:get('{path}') - module '{module_name}' not loaded")
            return None

        # 4. Search for the parameter in the module
        param_name = param_parts[-1]

        # First try navigating the exact path (e.g., "Container.ParamName")
        if len(param_parts) > 1:
            current = module
            for part in param_parts[:-1]:
                found = False
                for child in current.children:
                    if child.short_name == part:
                        current = child
                        found = True
                        break
                if not found:
                    break
            else:
                # Exact path traversal succeeded, look for param in this container
                for child in current.children:
                    if child.short_name == param_name:
                        val = child.get_value()
                        if val is not None:
                            return val

        # Fallback: recursive search for param_name anywhere in the module
        for child in module.get_children_recursive():
            if child.short_name == param_name:
                val = child.get_value()
                if val is not None:
                    return val

        # 5. Not found
        if warn:
            logger.warning(f"ecu:get('{path}') - parameter not found in module")
        return None

    def ecu_has(self, path: str) -> bool:
        """Check if an ECU resource parameter exists.

        Same lookup logic as ecu:get but returns boolean.
        """
        # warn=False: an existence probe for an absent path is normal control
        # flow, not an error worth logging.
        result = self.ecu_get(path, warn=False)
        return result is not None and result != ''

    def ecu_list(self, path: str) -> List[Any]:
        """Get ECU resource list (XDM-G).

        Lookup order:
        1. User-provided ecu_resources dictionary (for testing/overrides)
        2. Module configuration query (from loaded define files)
        3. Return empty list with warning if not found

        Args:
            path: Resource path like 'Adc.ReqSrcClass', 'Adc.HwUnitId', etc.

        Returns:
            List of resource values
        """
        from .renderer import _debug_log

        # 1. Check user-provided resources first
        if path in self.ecu_resources:
            val = self.ecu_resources[path]
            if isinstance(val, list):
                return val
            return [val]

        # 2. Parse path
        parts = path.split('.')
        if len(parts) < 2:
            _debug_log(f"WARNING: ecu:list('{path}') - invalid path format")
            return []

        module_name = parts[0]
        param_name = parts[-1]

        # 3. Try the named module first
        module = self.symbol_table.get_module(module_name)
        if module is not None:
            for child in module.get_children_recursive():
                if child.short_name == param_name:
                    val = child.get_value()
                    if isinstance(val, list):
                        return val
                    if val is not None:
                        return [val]

        # 4. Fallback to Resource module
        res = self.symbol_table.get_module('Resource')
        if res is not None:
            for child in res.get_children_recursive():
                if child.short_name == param_name:
                    val = child.get_value()
                    if isinstance(val, list):
                        return val
                    if val is not None:
                        return [val]

        # 5. Not found
        _debug_log(f"WARNING: ecu:list('{path}') not found in any module, returning empty list")
        return []

    # ========== Chip Metadata & Memory Layout Functions ==========

    def chip_get(self, key: Any) -> Any:
        """Read a chip metadata field from the active ChipDefinition without inventing defaults."""
        chip = self.chip_definition
        if chip is None or key is None:
            return ""
        k = str(key).strip()
        if not k:
            return ""
        if k == "name":
            return chip.name or ""
        if k == "family":
            return chip.family or ""
        if k == "package":
            return chip.package or ""
        if k == "description":
            return chip.description or ""
        meta = getattr(chip, "metadata", None) or {}
        if k == "core_count":
            cores = meta.get("cores")
            if isinstance(cores, dict):
                val = cores.get("count")
                return val if val is not None else ""
            return ""
        if k == "master_core":
            cores = meta.get("cores")
            if isinstance(cores, dict):
                val = cores.get("master")
                return val if val is not None else ""
            return ""
        val = meta.get(k)
        return val if val is not None else ""

    def chip_has(self, key: Any) -> bool:
        """Return True iff the requested chip metadata field is present and non-empty."""
        val = self.chip_get(key)
        return val is not None and val != ""

    def _find_memmap_region(self, region_name: Any) -> Optional[Any]:
        mm = self.memory_map_config
        if mm is None or region_name is None:
            return None
        target = str(region_name).strip()
        if not target:
            return None
        for region in getattr(mm, "regions", None) or ():
            if getattr(region, "name", None) == target:
                return region
        return None

    def memmap_has_region(self, region_name: Any) -> bool:
        """Return True iff the memory layout defines an ExecRegion with a positive explicit size."""
        region = self._find_memmap_region(region_name)
        if region is None:
            return False
        size = getattr(region, "size", None)
        return isinstance(size, int) and not isinstance(size, bool) and size > 0

    def memmap_region_size(self, region_name: Any) -> Optional[int]:
        """Return the configured size (in bytes) of an ExecRegion, or None when absent."""
        region = self._find_memmap_region(region_name)
        if region is None:
            return None
        size = getattr(region, "size", None)
        if isinstance(size, int) and not isinstance(size, bool) and size > 0:
            return size
        return None

    # ========== Bit Manipulation Functions ==========

    def bit_shl(self, value: Any, shift: Any) -> int:
        """Bit shift left operation.

        Args:
            value: The value to shift
            shift: Number of bits to shift left

        Returns:
            value << shift
        """
        int_val = self.num_i(value)
        shift_val = self.num_i(shift)
        return int_val << shift_val

    def bit_shr(self, value: Any, shift: Any) -> int:
        """Bit shift right operation.

        Args:
            value: The value to shift
            shift: Number of bits to shift right

        Returns:
            value >> shift
        """
        int_val = self.num_i(value)
        shift_val = self.num_i(shift)
        return int_val >> shift_val

    def bit_or(self, value1: Any, value2: Any) -> int:
        """Bitwise OR operation.

        Args:
            value1: First operand
            value2: Second operand

        Returns:
            value1 | value2
        """
        int_val1 = self.num_i(value1)
        int_val2 = self.num_i(value2)
        return int_val1 | int_val2

    def bit_and(self, value1: Any, value2: Any) -> int:
        """Bitwise AND operation.

        Args:
            value1: First operand
            value2: Second operand

        Returns:
            value1 & value2
        """
        int_val1 = self.num_i(value1)
        int_val2 = self.num_i(value2)
        return int_val1 & int_val2

    def bit_xor(self, value1: Any, value2: Any) -> int:
        """Bitwise XOR operation.

        Args:
            value1: First operand
            value2: Second operand

        Returns:
            value1 ^ value2
        """
        int_val1 = self.num_i(value1)
        int_val2 = self.num_i(value2)
        return int_val1 ^ int_val2

    def bit_getbit(self, value: Any, bit_pos: Any) -> str:
        """Get the value of a specific bit.
        
        Args:
            value: The integer value to check
            bit_pos: The bit position (0-indexed)
            
        Returns:
            'true' if the bit is set, 'false' otherwise
        """
        int_val = self.num_i(value)
        bit_pos_val = self.num_i(bit_pos)
        
        if (int_val >> bit_pos_val) & 1:
            return 'true'
        else:
            return 'false'

    def bit_bitset(self, value: Any, bit_pos: Any) -> int:
        """Sets a specific bit in an integer value.
        
        Args:
            value: The integer value to modify.
            bit_pos: The bit position to set (0-indexed).
            
        Returns:
            The integer with the specified bit set to 1.
        """
        int_val = self.num_i(value)
        bit_pos_val = self.num_i(bit_pos)
        
        return int_val | (1 << bit_pos_val)

    def bit_not(self, value: Any, width: int = 32) -> int:
        """Bitwise NOT operation.

        Args:
            value: The value to negate
            width: Bit width for masking (default 32)

        Returns:
            ~value (masked to specified width)
        """
        int_val = self.num_i(value)
        mask = (1 << width) - 1
        return (~int_val) & mask

    # ========== Additional Node Functions ==========

    def node_refvalid(self, path_or_node: Any) -> str:
        """Check if a reference is valid (exists and points to a valid target).

        This function checks whether:
        1. The reference node/path exists
        2. The reference target can be resolved

        Args:
            path_or_node: A reference path string or a reference node

        Returns:
            String 'true' if reference is valid and resolvable, 'false' otherwise.
            Note: Returns string for EB Tresos template compatibility where
            templates use string comparison like: node:refvalid(./ref) = 'true'
        """
        if path_or_node is None:
            return 'false'

        # If it's a string path, try to resolve it
        if isinstance(path_or_node, str):
            # First check if the path itself exists
            if path_or_node.startswith('/'):
                node = self.symbol_table.get_by_path(path_or_node)
                if node is None:
                    node = self.symbol_table.resolve_reference(path_or_node)
            else:
                # Relative path from current context
                # Handle ./ prefix and multi-level paths like ./foo/bar
                rel_path = path_or_node
                if rel_path.startswith('./'):
                    rel_path = rel_path[2:]  # Remove ./ prefix

                current = self.context_stack.current_node()
                if current:
                    # Navigate through path segments
                    node = current
                    for part in rel_path.split('/'):
                        if part and node:
                            node = node.get_child(part)
                else:
                    node = None

            if node is None:
                return 'false'

            # Check if it's a reference and can be resolved
            if hasattr(node, 'node_type') and node.node_type == 'reference':
                target = self.node_ref(node)
                return 'true' if target is not None else 'false'

            # If it's not a reference node, check if the path is valid
            return 'true'

        # If it's a node, check if it's a valid reference
        if hasattr(path_or_node, 'node_type'):
            if path_or_node.node_type == 'reference':
                target = self.node_ref(path_or_node)
                return 'true' if target is not None else 'false'
            # Non-reference node - considered valid
            return 'true'

        # For any other value, return false
        return 'false'

    # ========== Additional Variant Functions ==========

    def variant_size(self) -> int:
        """Get the number of variants defined in the project.

        Per EB Tresos spec: Returns the count of variants available.
        A sole implicit 'Default' variant counts as 0.

        Returns:
            Number of variants (0 if no explicit variants defined)
        """
        return len(self._effective_variants())


