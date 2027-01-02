"""
Symbol Table for Cross-Module References
Provides global access to all loaded module configurations.
"""
from contextlib import contextmanager
from typing import Dict, Optional, Any, List, Set, Tuple
from dataclasses import dataclass, field
import threading


@dataclass
class ConfigurationNode:
    """Unified node representing either a container or parameter value.
    
    This is the core data structure for the Overlay mechanism.
    """
    short_name: str
    node_type: str  # 'module', 'container', 'parameter', 'reference'
    path: str  # Absolute path like /Mcu/McuConfig/McuClockSource
    
    # Value (for parameters)
    value: Any = None
    default_value: Any = None
    
    # Definition reference
    definition_ref: str = ""
    
    # Children (for containers) - now a list to support multiple nodes with same name
    children: List['ConfigurationNode'] = field(default_factory=list)
    
    # Lookup map for fast name-based access (returns the latest added child if name conflicts)
    _children_by_name: Dict[str, 'ConfigurationNode'] = field(default_factory=dict, repr=False)
    # Lowercase lookup map for O(1) case-insensitive resolution (preserves first child on conflict)
    _children_by_name_lower: Dict[str, 'ConfigurationNode'] = field(default_factory=dict, repr=False, compare=False)
    
    # Parent reference
    parent: Optional['ConfigurationNode'] = field(default=None, repr=False)
    
    # Metadata from definition
    lower_multiplicity: int = 0
    upper_multiplicity: int = 1
    param_type: str = ""  # For parameters
    
    # Instance index
    index: int = 0
    
    # Is this a wrapper node (OverlayEngine implementation detail)?
    is_wrapper: bool = False

    # Configuration object the node was built from (EcucContainerValue /
    # EcucParameterValue / EcucReferenceValue), None for defaults and wrappers
    source: Any = field(default=None, repr=False, compare=False)
    # Read-only guard enabled when parent SymbolTable.freeze() is called
    _frozen: bool = field(default=False, repr=False, compare=False)

    def __post_init__(self):
        # If children were passed as a dict during construction (for legacy reasons), 
        # convert them to list and populate lookup
        if isinstance(self.children, dict):
            legacy_dict = self.children
            self.children = []
            self._children_by_name = {}
            self._children_by_name_lower = {}
            for name, node in legacy_dict.items():
                self.add_child(node)
        else:
            if not hasattr(self, '_children_by_name') or self._children_by_name is None:
                self._children_by_name = {}
                for node in self.children:
                    self._children_by_name[node.short_name] = node
            if not hasattr(self, '_children_by_name_lower') or self._children_by_name_lower is None:
                self._children_by_name_lower = {}
            if not self._children_by_name_lower and self.children:
                for node in self.children:
                    low = node.short_name.lower()
                    if low not in self._children_by_name_lower:
                        self._children_by_name_lower[low] = node
    
    def get_value(self) -> Any:
        """Get value with fallback to default"""
        if self.value is not None:
            return self.value
        return self.default_value
    
    def get_child(self, name: str) -> Optional['ConfigurationNode']:
        """Get child node by name"""
        return self._children_by_name.get(name)
    
    def get_children_list(self) -> List['ConfigurationNode']:
        """Get all children as a list"""
        return self.children
    
    def get_children_recursive(self) -> List['ConfigurationNode']:
        """Recursively get all children/descendants"""
        results = []
        for child in self.children:
            results.append(child)
            results.extend(child.get_children_recursive())
        return results
    
    def add_child(self, node: 'ConfigurationNode'):
        """Add a child node"""
        if self._frozen:
            raise RuntimeError(
                f"Cannot mutate frozen ConfigurationNode '{self.path}' (add_child '{node.short_name}')"
            )
        # Cycle Prevention: Check if adding 'node' as a child would create a cycle.
        # Use identity check ('is') rather than dataclass structural '==' to avoid
        # recursive field comparisons across the entire subtree.
        ancestor = self
        while ancestor is not None:
            if ancestor is node:
                from .renderer import _debug_log
                _debug_log(f"ERROR_CYCLE_DETECTED: Computed parent {self.short_name} (path={self.path}) is a descendant of child {node.short_name} (path={node.path}). Rejecting add_child to prevent cycle.")
                return
            ancestor = ancestor.parent

        # FIX: If the child's path is the same as the parent's path, and parent is a wrapper,
        # it means this child instance effectively 'replaces' the wrapper in the hierarchy.
        # In this case, the child's logical parent should be the wrapper's parent.
        if node.path == self.path and self.is_wrapper:
            node.parent = self.parent
        else:
            node.parent = self
            
        self.children.append(node)
        self._children_by_name[node.short_name] = node
        low = node.short_name.lower()
        if low not in self._children_by_name_lower:
            self._children_by_name_lower[low] = node

    def remove_child(self, node: 'ConfigurationNode'):
        """Remove a child (by identity), and every name-map entry pointing at it."""
        if self._frozen:
            raise RuntimeError(
                f"Cannot mutate frozen ConfigurationNode '{self.path}' (remove_child '{node.short_name}')"
            )
        self.children = [c for c in self.children if c is not node]
        self._children_by_name = {k: v for k, v in self._children_by_name.items() if v is not node}
        # the latest remaining child of the same name becomes the name-map entry (as add_child)
        for c in reversed(self.children):
            if c.short_name not in self._children_by_name:
                self._children_by_name[c.short_name] = c
        self._children_by_name_lower = {}
        for c in self.children:
            low = c.short_name.lower()
            if low not in self._children_by_name_lower:
                self._children_by_name_lower[low] = c

    def add_alias(self, node: 'ConfigurationNode'):
        """Add a child reference WITHOUT changing the node's parent pointer.

        Used by _alias_active_instance to make sub-containers accessible
        from the wrapper node while preserving the original parent chain
        needed for correct '..' (parent axis) XPath navigation.

        Note: Aliases are added ONLY to the lookup map (_children_by_name),
        NOT to the main children list. This ensures that:
        1. Wildcard iteration (count(*)) only counts distinct structural children (instances)
        2. Named lookup (node.get_child('name')) still works via the map
        """
        if self._frozen:
            raise RuntimeError(
                f"Cannot mutate frozen ConfigurationNode '{self.path}' (add_alias '{node.short_name}')"
            )
        # Do not append to self.children to avoid duplication in iteration
        # self.children.append(node)
        self._children_by_name[node.short_name] = node


    def __str__(self):
        """String representation showing value or short name"""
        val = self.get_value()
        if val is not None:
            return str(val)
        return self.short_name



class SymbolTable:
    """Global registry for all loaded module configurations.
    
    Enables cross-module references like as:modconf('Port') from Mcu templates.
    """
    
    def __init__(self):
        # Module name -> root ConfigurationNode (first/primary instance per definition name)
        self._modules: Dict[str, ConfigurationNode] = {}
        # Module definition name (lowercase) -> all instance root nodes
        self._modules_by_def: Dict[str, List[ConfigurationNode]] = {}
        # Secondary lookup aliases (e.g. configuration.short_name) without polluting _modules
        self._module_aliases: Dict[str, ConfigurationNode] = {}
        # Absolute path -> ConfigurationNode (cache for fast lookup)
        self._path_index: Dict[str, ConfigurationNode] = {}
        # Modules that have code generation templates (MODULE-DEF in XDM terms)
        # Only these appear when enumerating /AUTOSAR/TOP-LEVEL-PACKAGES/*/ELEMENTS/*
        self._template_modules: set = set()
        # Memoization cache for resolve_reference(); auto-invalidates on mutation
        self._version: int = 0
        self._ref_cache: Dict[str, Optional[ConfigurationNode]] = {}
        self._ref_cache_state: Tuple[int, int] = (0, 0)
        self._lock = threading.RLock()
        # Freeze guard (prevents accidental silent mutations on shared read-only tables)
        self._frozen: bool = False
        self._mutation_depth: int = 0
        # Cross-module access tracking (for sound incremental dependency caching)
        self._tracking_count: int = 0
        self._tracker_local = threading.local()

    def __getstate__(self) -> Dict[str, Any]:
        """Exclude unpicklable RLock/thread-local and transient ref cache."""
        state = self.__dict__.copy()
        state.pop('_lock', None)
        state.pop('_tracker_local', None)
        state['_ref_cache'] = {}
        state['_ref_cache_state'] = (state.get('_version', 0), len(state.get('_path_index', {})))
        state['_tracking_count'] = 0
        state['_mutation_depth'] = 0
        return state

    def __setstate__(self, state: Dict[str, Any]) -> None:
        self.__dict__.update(state)
        self._lock = threading.RLock()
        self._tracker_local = threading.local()
        self._tracking_count = 0
        self._mutation_depth = 0
        if '_frozen' not in self.__dict__:
            self._frozen = False
        if '_ref_cache' not in self.__dict__:
            self._ref_cache = {}
        if '_ref_cache_state' not in self.__dict__:
            self._ref_cache_state = (self._version, len(self._path_index))

    @property
    def is_frozen(self) -> bool:
        """True when this SymbolTable is sealed against unguarded mutation."""
        return self._frozen

    def _set_nodes_frozen(self, frozen: bool) -> None:
        """Iteratively set ``_frozen`` on all registered nodes."""
        seen: Set[int] = set()
        stack: List[ConfigurationNode] = []
        if self._modules_by_def:
            for entries in self._modules_by_def.values():
                stack.extend(entries)
        else:
            stack.extend(self._modules.values())
        while stack:
            node = stack.pop()
            nid = id(node)
            if nid in seen:
                continue
            seen.add(nid)
            node._frozen = frozen
            if node.children:
                stack.extend(node.children)

    def freeze(self) -> None:
        """Seal this SymbolTable and all registered nodes against accidental mutation."""
        with self._lock:
            self._set_nodes_frozen(True)
            self._frozen = True

    @contextmanager
    def allow_mutation(self):
        """Controlled thread-safe mutation scope for a frozen SymbolTable.

        Temporarily unfreezes nodes under ``_lock``, then bumps ``_version``,
        invalidates ``_ref_cache``, and re-freezes all nodes (including newly
        added ones) on exit.
        """
        with self._lock:
            was_frozen = self._frozen
            if was_frozen and self._mutation_depth == 0:
                self._set_nodes_frozen(False)
            self._mutation_depth += 1
            try:
                yield self
            finally:
                self._mutation_depth -= 1
                if self._mutation_depth == 0:
                    self._version += 1
                    self._ref_cache.clear()
                    if was_frozen:
                        self._set_nodes_frozen(True)

    def _check_mutable(self, action: str) -> None:
        if self._frozen and self._mutation_depth == 0:
            raise RuntimeError(
                f"Cannot {action} on frozen SymbolTable; wrap controlled updates in allow_mutation()"
            )

    @contextmanager
    def track_access(self):
        """Record module names read via this SymbolTable on the current thread."""
        accessed: Set[str] = set()
        stack = getattr(self._tracker_local, 'stack', None)
        if stack is None:
            stack = []
            self._tracker_local.stack = stack
        stack.append(accessed)
        self._tracking_count += 1
        try:
            yield accessed
        finally:
            self._tracking_count -= 1
            stack.pop()

    def _record_module_name(self, name: Optional[str]) -> None:
        if not self._tracking_count or not name:
            return
        stack = getattr(self._tracker_local, 'stack', None)
        if stack:
            for s in stack:
                s.add(name)

    def _record_node_access(self, node: Optional[ConfigurationNode]) -> None:
        if not self._tracking_count or node is None:
            return
        stack = getattr(self._tracker_local, 'stack', None)
        if not stack:
            return
        # Walk up to root module node (typically 1-5 hops)
        cur = node
        while cur.parent is not None:
            cur = cur.parent
        mod_name = cur.short_name
        if mod_name:
            for s in stack:
                s.add(mod_name)
    
    def register_module(self, module_name: str, root_node: ConfigurationNode):
        """Register a module's configuration tree keyed by definition name."""
        self._check_mutable(f"register_module('{module_name}')")
        key = module_name.lower()
        entries = self._modules_by_def.setdefault(key, [])
        root_key = root_node.short_name.lower()
        replaced = False
        for i, existing in enumerate(entries):
            if existing.short_name.lower() == root_key:
                entries[i] = root_node
                replaced = True
                break
        if not replaced:
            entries.append(root_node)
        self._modules[key] = entries[0]
        self._index_node(root_node)
        self._version += 1
        self._ref_cache.clear()

    def register_module_alias(self, alias: str, root_node: ConfigurationNode):
        """Register a secondary module alias (e.g. configuration.short_name)."""
        self._check_mutable(f"register_module_alias('{alias}')")
        if alias:
            self._module_aliases[alias.lower()] = root_node
            self._version += 1
            self._ref_cache.clear()
    
    def _index_node(self, node: ConfigurationNode):
        """Recursively index all nodes by their path"""
        self._path_index[node.path] = node
        for child in node.children:
            self._index_node(child)

    def rebuild_path_index(self):
        """Rebuild the absolute-path → node cache from the registered module trees.

        The path index is a cache keyed by ``node.path``. After a rename or move
        the node paths change, leaving the cache stale (old paths still resolving
        to moved/renamed nodes). Callers that mutate the tree in place must invoke
        this to refresh the cache so ``get_by_path`` / ``resolve_reference``
        return current data instead of pointing at outdated paths.
        """
        self._check_mutable("rebuild_path_index")
        self._path_index.clear()
        if self._modules_by_def:
            for entries in self._modules_by_def.values():
                for root in entries:
                    self._index_node(root)
        else:
            for root in self._modules.values():
                self._index_node(root)
        self._version += 1
        self._ref_cache.clear()

    def get_modules_by_def(
        self,
        def_name: str,
        preferred: Optional[ConfigurationNode] = None,
    ) -> List[ConfigurationNode]:
        """Return all registered module root nodes for ``def_name`` (strictly by definition name)."""
        if not def_name:
            return []
        nodes = list(self._modules_by_def.get(def_name.lower(), []))
        if preferred is not None and len(nodes) > 1:
            pref_name = preferred.short_name.lower()
            for i, node in enumerate(nodes):
                if node is preferred or node.short_name.lower() == pref_name:
                    if i > 0:
                        nodes.insert(0, nodes.pop(i))
                    break
        if self._tracking_count:
            for n in nodes:
                self._record_module_name(n.short_name)
        return nodes

    def get_module(self, module_name: str) -> Optional[ConfigurationNode]:
        """Get a module's root configuration node by name."""
        if not module_name:
            return None
        
        name_lower = module_name.lower()
        res = self._module_aliases.get(name_lower) or self._modules.get(name_lower)
        if res:
            if self._tracking_count:
                self._record_module_name(res.short_name)
            return res
            
        # Fallback for Resource module if not explicitly loaded
        if name_lower == 'resource':
            # Note: builtins will populate this if called from Renderer
            # For now, return None if not registered to avoid circular dependency
            res = self._modules.get('resource')
            if res and self._tracking_count:
                self._record_module_name(res.short_name)
            return res
            
        return None

    
    def get_by_path(self, path: str) -> Optional[ConfigurationNode]:
        """Get any node by its absolute path"""
        res = self._path_index.get(path)
        if res is not None and self._tracking_count:
            self._record_node_access(res)
        return res
    
    def resolve_reference(self, ref_path: str) -> Optional[ConfigurationNode]:
        """Resolve a reference path to its target node.

        Args:
            ref_path: Reference path like /AUTOSAR/EcucDefs/Mcu/McuConfig/...

        Returns:
            Target ConfigurationNode or None
        """
        # Try direct path lookup first
        direct = self._path_index.get(ref_path)
        if direct is not None:
            if self._tracking_count:
                self._record_node_access(direct)
            return direct

        # Check memoization cache (auto-invalidates if symbol table or _path_index changed)
        cur_state = (self._version, len(self._path_index))
        if cur_state != self._ref_cache_state:
            self._ref_cache.clear()
            self._ref_cache_state = cur_state
        elif ref_path in self._ref_cache:
            cached = self._ref_cache[ref_path]
            if cached is not None and self._tracking_count:
                self._record_node_access(cached)
            return cached

        result = self._resolve_reference_uncached(ref_path)
        self._ref_cache[ref_path] = result
        if result is not None and self._tracking_count:
            self._record_node_access(result)
        return result

    def _resolve_reference_uncached(self, ref_path: str) -> Optional[ConfigurationNode]:
        # Cleanup path
        parts = [p for p in ref_path.split('/') if p]
        if not parts:
            return None

        # Identify candidate modules.
        # ARXML references often wrap the module name multiple times or use /AUTOSAR prefix.
        # We look for ANY part that matches a registered module name.
        candidates = []
        for i, part in enumerate(parts):
            mod = self.get_module(part)
            if mod:
                candidates.append((mod, i))
        
        if not candidates:
            return None

        parts_lower = [p.lower() for p in parts]

        # Strategy: Successively try to resolve starting from each candidate module.
        # ARXML paths might have wrapper segments like /Os/Os/Task1 where we have /Os/Os/OsTask/Task1.
        for root, start_idx in candidates:
            # Simple path traversal first
            remaining_parts = parts[start_idx + 1:]
            remaining_lower = parts_lower[start_idx + 1:]
            n_rem = len(remaining_parts)

            def find_path(current: ConfigurationNode, idx: int) -> Optional[ConfigurationNode]:
                if idx >= n_rem:
                    return current

                target = remaining_parts[idx]
                target_low = remaining_lower[idx]

                # Try direct child (exact match)
                child = current._children_by_name.get(target)
                if child is not None:
                    res = find_path(child, idx + 1)
                    if res is not None:
                        return res

                # Try case-insensitive child lookup in O(1)
                low_child = current._children_by_name_lower.get(target_low)
                if low_child is not None and low_child is not child:
                    res = find_path(low_child, idx + 1)
                    if res is not None:
                        return res

                # CASE 1: Skip intermediate container nodes if target might be inside
                # (e.g. tree has /OsTask wrapper, ARXML ref is /Os/Task1)
                # Also traverse non-wrapper instance containers to handle
                # wrapper→instance→wrapper chains (e.g. Mcu module references)
                for c_node in current.children:
                    if c_node.node_type == 'container' and c_node.children:
                        res = find_path(c_node, idx)
                        if res is not None:
                            return res

                # CASE 2: Skip redundant segments in the ARXML path
                # (e.g. ARXML ref is /Os/Os/Task1, tree is /Os/OsTask/Task1)
                if current.short_name.lower() == target_low:
                    return find_path(current, idx + 1)

                return None

            result = find_path(root, 0)
            if result is not None:
                return result

        return None
    
    def get_all_modules(self) -> List[str]:
        """Get list of all registered module names"""
        return list(self._modules.keys())

    def mark_template_module(self, module_name: str):
        """Mark a module as having code generation templates (MODULE-DEF in XDM)."""
        self._template_modules.add(module_name.lower())

    def get_template_modules(self) -> List[str]:
        """Get module names that have code generation templates.

        If no modules have been explicitly marked, fall back to all modules
        (backward compatibility for cases where marking isn't done).
        """
        if self._template_modules:
            return [m for m in self._modules.keys() if m in self._template_modules]
        return list(self._modules.keys())

    def clear(self):
        """Clear all registered modules"""
        self._check_mutable("clear")
        self._modules.clear()
        self._modules_by_def.clear()
        self._module_aliases.clear()
        self._path_index.clear()
        self._template_modules.clear()
        self._version += 1
        self._ref_cache.clear()
