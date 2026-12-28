"""
Configuration Model - ECUC Configuration (VALUE) layer
Represents user-created instances and their configured values
"""
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Any, Set, Tuple
from datetime import datetime
import copy

from . import definition_refs as defrefs
from .definition_refs import same_definition
from .ecuc_paths import (
    is_active_ecuc_path,
    normalize_ecuc_path,
    strip_active_ecuc_prefix,
    strip_ecuc_prefixes,
)


@dataclass
class EcucParameterValue:
    """ECUC Parameter Value (ECUC-TEXTUAL-PARAM-VALUE / ECUC-NUMERICAL-PARAM-VALUE)

    Stores the actual configured value for a parameter
    """
    definition_ref: str  # Path to EcucParameterDef, e.g., "/AUTOSAR/EcucDefs/Adc/AdcConfigSet/AdcPrescale"
    value: Any  # Actual value: "SARADC0", 14, True, etc.

    # Index for multi-valued parameters
    index: Optional[int] = None

    # DEST attribute from DEFINITION-REF (e.g., ECUC-INTEGER-PARAM-DEF, ECUC-ENUMERATION-PARAM-DEF)
    dest_type: Optional[str] = None

    # Metadata
    is_modified: bool = False
    last_modified: Optional[datetime] = None
    
    def mark_modified(self):
        """Mark this value as modified"""
        self.is_modified = True
        self.last_modified = datetime.now()


class ResolutionSeverity:
    """Severity levels for resolution errors"""
    INFO = "info"        # 等待加载
    WARNING = "warning"  # 可运行但需注意
    ERROR = "error"      # 必须修复


class ResolutionError:
    """Engineering-grade resolution error with explainable information for UI and AI
    
    工程级设计目标：失败也要"可诊断、可定位、可解释、可恢复"
    
    Provides structured error information that can be:
    1. Displayed in UI (warnings, tooltips, validation reports)
    2. Used by AI to explain problems and suggest fixes
    3. Used for impact analysis
    """
    
    # ===== Error Types (10 engineering-grade categories) =====
    
    # Basic resolution errors
    PATH_NOT_FOUND = "path_not_found"           # 路径不存在
    MODULE_NOT_LOADED = "module_not_loaded"     # 模块未加载
    INVALID_PATH = "invalid_path"               # 路径格式错误
    
    # Type/semantic errors
    TYPE_MISMATCH = "type_mismatch"             # 目标类型不匹配
    AMBIGUOUS_REFERENCE = "ambiguous_reference" # 多候选歧义
    DEF_VALUE_MISMATCH = "def_value_mismatch"   # 定义/值层级混淆
    
    # Lifecycle errors
    UNRESOLVED = "unresolved"                   # 尚未解析
    STALE_REFERENCE = "stale_reference"         # 陈旧引用（目标已删除）
    
    # Structural warnings
    CIRCULAR_REFERENCE = "circular_reference"   # 循环引用
    DEEP_CHAIN = "deep_chain"                   # 过深引用链
    
    # Optional reference
    OPTIONAL_NOT_SET = "optional_not_set"       # 可选引用未配置
    
    def __init__(
        self, 
        error_type: str, 
        path: str,
        message: str = None,
        suggestion: str = None,
        severity: str = None,
        # AI-ready fields
        expected_type: str = None,
        actual_type: str = None,
        candidates: list = None,
        impact_scope: list = None,
        recoverable: bool = True
    ):
        self.error_type = error_type
        self.path = path
        self.severity = severity or self._default_severity(error_type)
        self.message = message or self._default_message(error_type, path)
        self.suggestion = suggestion or self._default_suggestion(error_type)
        
        # AI-ready fields
        self.expected_type = expected_type
        self.actual_type = actual_type
        self.candidates = candidates or []
        self.impact_scope = impact_scope or []
        self.recoverable = recoverable
    
    def _default_severity(self, error_type: str) -> str:
        severity_map = {
            self.UNRESOLVED: ResolutionSeverity.INFO,
            self.OPTIONAL_NOT_SET: ResolutionSeverity.INFO,
            self.CIRCULAR_REFERENCE: ResolutionSeverity.WARNING,
            self.DEEP_CHAIN: ResolutionSeverity.WARNING,
            # All others are ERROR
        }
        return severity_map.get(error_type, ResolutionSeverity.ERROR)
    
    def _default_message(self, error_type: str, path: str) -> str:
        module_hint = path.split('/')[2] if path and '/' in path and len(path.split('/')) > 2 else "Unknown"
        
        messages = {
            self.PATH_NOT_FOUND: f"目标容器不存在: {path}",
            self.MODULE_NOT_LOADED: f"模块 '{module_hint}' 尚未加载到当前工程",
            self.INVALID_PATH: f"无效的引用路径格式: {path}",
            self.TYPE_MISMATCH: f"目标类型不匹配: {path}",
            self.AMBIGUOUS_REFERENCE: f"引用存在多个候选目标: {path}",
            self.DEF_VALUE_MISMATCH: f"引用错误地指向了定义而非实例: {path}",
            self.UNRESOLVED: f"该引用尚未解析: {path}",
            self.STALE_REFERENCE: f"目标对象已被删除/替换: {path}",
            self.CIRCULAR_REFERENCE: f"检测到循环引用: {path}",
            self.DEEP_CHAIN: f"引用链过深: {path}",
            self.OPTIONAL_NOT_SET: f"可选引用未配置: {path}",
        }
        return messages.get(error_type, f"解析错误: {path}")
    
    def _default_suggestion(self, error_type: str) -> str:
        suggestions = {
            self.PATH_NOT_FOUND: "检查目标容器是否存在或创建它",
            self.MODULE_NOT_LOADED: "将引用的模块添加到项目中",
            self.INVALID_PATH: "检查引用路径格式，使用完整路径",
            self.TYPE_MISMATCH: "确保引用指向正确类型的容器",
            self.AMBIGUOUS_REFERENCE: "使用完整路径消除歧义",
            self.DEF_VALUE_MISMATCH: "引用应指向 EcucContainerValue 而非 EcucContainerDef",
            self.UNRESOLVED: "请先完成配置加载",
            self.STALE_REFERENCE: "重新创建目标容器或更新此引用",
            self.CIRCULAR_REFERENCE: "检查配置逻辑，避免循环依赖",
            self.DEEP_CHAIN: "考虑简化配置结构",
            self.OPTIONAL_NOT_SET: "系统将采用默认行为，如需覆盖请配置此引用",
        }
        return suggestions.get(error_type, "检查引用配置")
    
    def to_dict(self) -> dict:
        """Convert to dict for AI/API consumption
        
        Provides all information AI needs to explain and diagnose the error.
        """
        result = {
            "reference_path": self.path,
            "state": "Error" if self.severity == ResolutionSeverity.ERROR else self.severity.capitalize(),
            "error_type": self.error_type,
            "severity": self.severity,
            "message": self.message,
            "suggestion": self.suggestion,
            "recoverable": self.recoverable,
        }
        
        # Add optional AI-ready fields if present
        if self.expected_type:
            result["expected_type"] = self.expected_type
        if self.actual_type:
            result["actual_type"] = self.actual_type
        if self.candidates:
            result["available_candidates"] = self.candidates
        if self.impact_scope:
            result["impact_scope"] = self.impact_scope
        
        return result
    
    def to_user_message(self) -> str:
        """Format for user display"""
        icon = {"error": "❌", "warning": "⚠️", "info": "ℹ️"}.get(self.severity, "❓")
        return f"{icon} {self.message}\n   💡 {self.suggestion}"
    
    def __str__(self) -> str:
        return f"[{self.severity.upper()}] {self.message}"


@dataclass
class EcucReferenceValue:
    """ECUC Reference Value (ECUC-REFERENCE-VALUE)
    
    Stores a reference to another container instance.
    
    EMF-Style Object Navigation:
    - `value_ref`: Original string path (for serialization)
    - `target`: Resolved EcucContainerValue object (for object navigation)
    - `resolution_error`: Structured error if resolution failed
    
    After resolution, you can navigate directly:
        ref.target.parameter_values['SomeParam'].value
    Instead of:
        lookup_by_path(ref.value_ref).parameter_values[...]
    """
    definition_ref: str  # Path to EcucReferenceDef
    value_ref: str  # Path to target container instance

    # DEST attribute from DEFINITION-REF (e.g., ECUC-REFERENCE-DEF, ECUC-FOREIGN-REFERENCE-DEF)
    dest_type: Optional[str] = None

    # DEST attribute from VALUE-REF / TARGET-REF (e.g., SW-ADDR-METHOD, I-SIGNAL)
    value_ref_dest: Optional[str] = None

    # Ordered (DEST, path) pairs from <VALUE-IREF>/<CONTEXT-ELEMENT-REF>
    context_element_refs: List[Tuple[str, str]] = field(default_factory=list)

    # True when backed by <ECUC-INSTANCE-REFERENCE-VALUE> / <VALUE-IREF>
    is_instance_reference: bool = False
    
    # EMF-style resolved target object (populated after resolve_references() is called)
    target: Optional['EcucContainerValue'] = None
    
    # Resolution error (if resolution failed)
    resolution_error: Optional[ResolutionError] = field(default=None, repr=False)
    
    # Index for multi-valued references
    index: Optional[int] = None

    # Metadata
    is_modified: bool = False

    @property
    def is_resolved(self) -> bool:
        """Check if this reference has been resolved to an object"""
        return self.target is not None
    
    @property
    def has_error(self) -> bool:
        """Check if resolution failed with an error"""
        return self.resolution_error is not None

    @property
    def is_foreign_reference(self) -> bool:
        """True for AUTOSAR foreign/instance references targeting non-ECUC elements."""
        return self.dest_type in (
            "ECUC-FOREIGN-REFERENCE-DEF",
            "ECUC-INSTANCE-REFERENCE-DEF",
        )


def add_reference_backlink(
    target: Optional['EcucContainerValue'],
    ref_value: Optional[EcucReferenceValue],
) -> bool:
    """Append ``ref_value`` to ``target.referenced_by`` using object identity (``is``)."""
    if target is None or ref_value is None:
        return False
    if any(existing is ref_value for existing in target.referenced_by):
        return False
    target.referenced_by.append(ref_value)
    return True


def remove_reference_backlink(
    target: Optional['EcucContainerValue'],
    ref_value: Optional[EcucReferenceValue],
) -> bool:
    """Remove ``ref_value`` from ``target.referenced_by`` using object identity (``is``)."""
    if target is None or ref_value is None:
        return False
    before = len(target.referenced_by)
    target.referenced_by[:] = [existing for existing in target.referenced_by if existing is not ref_value]
    return len(target.referenced_by) != before


def snapshot_reference_fields(ref_value: EcucReferenceValue) -> Tuple[Any, ...]:
    """Capture an immutable snapshot of all semantic/metadata fields of ``EcucReferenceValue``."""
    return (
        ref_value.definition_ref,
        ref_value.value_ref,
        ref_value.dest_type,
        ref_value.value_ref_dest,
        tuple(ref_value.context_element_refs or ()),
        bool(ref_value.is_instance_reference),
        ref_value.index,
        bool(ref_value.is_modified),
    )


def restore_reference_fields(ref_value: EcucReferenceValue, snapshot: Tuple[Any, ...]) -> None:
    """Restore fields previously captured by :func:`snapshot_reference_fields`."""
    (
        ref_value.definition_ref,
        ref_value.value_ref,
        ref_value.dest_type,
        ref_value.value_ref_dest,
        context_refs,
        ref_value.is_instance_reference,
        ref_value.index,
        ref_value.is_modified,
    ) = snapshot
    ref_value.context_element_refs = list(context_refs)


def apply_reference_value_atomic(
    container: 'EcucContainerValue',
    ref_name: str,
    new_target: Optional[str],
    *,
    ref_def: Any = None,
    resolve_target: Optional[Callable[[str], Optional['EcucContainerValue']]] = None,
    reuse_ref_obj: Optional[EcucReferenceValue] = None,
) -> Optional[EcucReferenceValue]:
    """Atomically set/replace/clear a single reference value and identity-based backlinks.

    Preserves the existing ``EcucReferenceValue`` object on same-target no-op writes,
    and silently restores the exact pre-step model/backlink state if ``mark_modified()``
    (or any attached observer) raises.
    """
    had_prev = ref_name in container.reference_values
    prev_ref = container.reference_values.get(ref_name)
    prev_fields = snapshot_reference_fields(prev_ref) if prev_ref is not None else None
    prev_target = prev_ref.target if prev_ref is not None else None
    prev_error = prev_ref.resolution_error if prev_ref is not None else None
    prev_had_backlink = (
        prev_ref is not None
        and prev_target is not None
        and any(r is prev_ref for r in prev_target.referenced_by)
    )
    prev_dirty = (container.is_modified, container.last_modified)

    active_ref: Optional[EcucReferenceValue] = None
    resolved: Optional['EcucContainerValue'] = None

    try:
        if not new_target:
            if had_prev:
                remove_reference_backlink(prev_target, prev_ref)
                del container.reference_values[ref_name]
                container.mark_modified()
            return None

        expected_def_ref = getattr(ref_def, 'definition_ref', '') if ref_def is not None else ''
        is_container_target = getattr(ref_def, 'targets_container', True) if ref_def is not None else True
        dest_type: Optional[str] = None
        is_instance_ref: Optional[bool] = None
        if ref_def is not None and not is_container_target:
            dest_type = defrefs.reference_dest(ref_def)
            is_instance_ref = getattr(ref_def, 'reference_kind', 'CONTAINER') == 'INSTANCE'

        same_target = (
            prev_ref is not None
            and prev_ref.value_ref == new_target
            and (not expected_def_ref or prev_ref.definition_ref == expected_def_ref)
            and (
                is_container_target
                or (
                    prev_ref.dest_type == dest_type
                    and bool(prev_ref.is_instance_reference) == bool(is_instance_ref)
                )
            )
        )
        if same_target:
            active_ref = prev_ref
        else:
            remove_reference_backlink(prev_target, prev_ref)
            inherit = (
                prev_ref is not None
                and (
                    not expected_def_ref
                    or not prev_ref.definition_ref
                    or prev_ref.definition_ref == expected_def_ref
                )
            )
            resolved_def_ref = expected_def_ref or (prev_ref.definition_ref if inherit else "")
            resolved_dest_type = dest_type if dest_type is not None else (prev_ref.dest_type if inherit else None)
            resolved_value_ref_dest = prev_ref.value_ref_dest if inherit else None
            resolved_context_refs = list(prev_ref.context_element_refs) if inherit else []
            resolved_is_iref = (
                is_instance_ref
                if is_instance_ref is not None
                else (prev_ref.is_instance_reference if inherit else False)
            )
            if reuse_ref_obj is not None:
                reuse_ref_obj.definition_ref = resolved_def_ref
                reuse_ref_obj.value_ref = new_target
                reuse_ref_obj.dest_type = resolved_dest_type
                reuse_ref_obj.value_ref_dest = resolved_value_ref_dest
                reuse_ref_obj.context_element_refs = resolved_context_refs
                reuse_ref_obj.is_instance_reference = resolved_is_iref
                reuse_ref_obj.is_modified = True
                reuse_ref_obj.target = None
                reuse_ref_obj.resolution_error = None
                active_ref = reuse_ref_obj
            else:
                active_ref = EcucReferenceValue(
                    definition_ref=resolved_def_ref,
                    value_ref=new_target,
                    dest_type=resolved_dest_type,
                    value_ref_dest=resolved_value_ref_dest,
                    context_element_refs=resolved_context_refs,
                    is_instance_reference=resolved_is_iref,
                    is_modified=True,
                )
            container.reference_values[ref_name] = active_ref

        if not is_container_target:
            if active_ref is prev_ref and prev_target is not None:
                remove_reference_backlink(prev_target, active_ref)
            active_ref.target = None
            active_ref.resolution_error = None
        else:
            resolved = resolve_target(new_target) if resolve_target is not None else None
            if active_ref is prev_ref and prev_target is not None and prev_target is not resolved:
                remove_reference_backlink(prev_target, active_ref)
            if resolved is not None:
                active_ref.target = resolved
                active_ref.resolution_error = None
                add_reference_backlink(resolved, active_ref)
            else:
                active_ref.target = None
                active_ref.resolution_error = ResolutionError(
                    ResolutionError.PATH_NOT_FOUND,
                    new_target,
                )

        container.mark_modified()
        return active_ref
    except Exception:
        if resolved is not None and active_ref is not None:
            if not (prev_had_backlink and active_ref is prev_ref and resolved is prev_target):
                remove_reference_backlink(resolved, active_ref)
        if had_prev and prev_ref is not None:
            if prev_fields is not None:
                restore_reference_fields(prev_ref, prev_fields)
            prev_ref.target = prev_target
            prev_ref.resolution_error = prev_error
            container.reference_values[ref_name] = prev_ref
            if prev_had_backlink:
                add_reference_backlink(prev_target, prev_ref)
        else:
            container.reference_values.pop(ref_name, None)
        container.is_modified, container.last_modified = prev_dirty
        raise


def restore_reference_value_atomic(
    container: 'EcucContainerValue',
    ref_name: str,
    *,
    had_orig: bool,
    orig_ref_obj: Optional[EcucReferenceValue],
    orig_fields: Optional[Tuple[Any, ...]],
    orig_target: Optional['EcucContainerValue'],
    orig_error: Optional[ResolutionError],
    ref_def: Any = None,
    resolve_target: Optional[Callable[[str], Optional['EcucContainerValue']]] = None,
) -> None:
    """Atomically restore the exact original ``EcucReferenceValue`` object and metadata (or remove)."""
    had_curr = ref_name in container.reference_values
    curr_ref = container.reference_values.get(ref_name)
    curr_fields = snapshot_reference_fields(curr_ref) if curr_ref is not None else None
    curr_target = curr_ref.target if curr_ref is not None else None
    curr_error = curr_ref.resolution_error if curr_ref is not None else None
    curr_had_backlink = (
        curr_ref is not None
        and curr_target is not None
        and any(r is curr_ref for r in curr_target.referenced_by)
    )
    prev_dirty = (container.is_modified, container.last_modified)

    resolved: Optional['EcucContainerValue'] = None
    try:
        if had_orig and orig_ref_obj is not None:
            if curr_ref is not None and curr_target is not None:
                remove_reference_backlink(curr_target, curr_ref)
            if orig_fields is not None:
                restore_reference_fields(orig_ref_obj, orig_fields)
            container.reference_values[ref_name] = orig_ref_obj

            if ref_def is not None:
                is_container_target = getattr(ref_def, 'targets_container', True)
            else:
                is_container_target = not orig_ref_obj.is_foreign_reference

            if not is_container_target:
                orig_ref_obj.target = None
                orig_ref_obj.resolution_error = None
            else:
                if resolve_target is not None and orig_ref_obj.value_ref:
                    resolved = resolve_target(orig_ref_obj.value_ref)
                else:
                    resolved = orig_target
                if resolved is not None:
                    orig_ref_obj.target = resolved
                    orig_ref_obj.resolution_error = orig_error if (resolved is orig_target and orig_error is not None) else None
                    add_reference_backlink(resolved, orig_ref_obj)
                else:
                    orig_ref_obj.target = None
                    orig_ref_obj.resolution_error = orig_error

            container.mark_modified()
        else:
            if had_curr:
                remove_reference_backlink(curr_target, curr_ref)
                del container.reference_values[ref_name]
                container.mark_modified()
    except Exception:
        if resolved is not None and orig_ref_obj is not None:
            if not (curr_had_backlink and orig_ref_obj is curr_ref and resolved is curr_target):
                remove_reference_backlink(resolved, orig_ref_obj)
        if had_curr and curr_ref is not None:
            if curr_fields is not None:
                restore_reference_fields(curr_ref, curr_fields)
            curr_ref.target = curr_target
            curr_ref.resolution_error = curr_error
            container.reference_values[ref_name] = curr_ref
            if curr_had_backlink:
                add_reference_backlink(curr_target, curr_ref)
        else:
            container.reference_values.pop(ref_name, None)
        container.is_modified, container.last_modified = prev_dirty
        raise


@dataclass
class EcucContainerValue:
    """ECUC Container Value (ECUC-CONTAINER-VALUE)
    
    Represents a user-created instance of a container definition
    """
    short_name: str  # User-defined instance name, e.g., "AdcHwUnit_0", "AdcConfigSet"
    definition_ref: str  # Path to EcucContainerDef, e.g., "/AUTOSAR/EcucDefs/Adc/AdcHwUnit"

    # DEST attribute from DEFINITION-REF (e.g., ECUC-PARAM-CONF-CONTAINER-DEF, ECUC-CHOICE-CONTAINER-DEF)
    def_dest_type: Optional[str] = None
    
    # Configured parameter values
    parameter_values: Dict[str, EcucParameterValue] = field(default_factory=dict)
    
    # Configured reference values
    reference_values: Dict[str, EcucReferenceValue] = field(default_factory=dict)

    # Multi-valued reference values (for UPPER-MULTIPLICITY > 1 or INFINITE)
    multi_reference_values: Dict[str, List[EcucReferenceValue]] = field(default_factory=dict)

    # Multi-valued parameter values
    multi_parameter_values: Dict[str, List[EcucParameterValue]] = field(default_factory=dict)

    # Index of parameters present in an imported value file but absent from
    # the module definition.  The values THEMSELVES stay in parameter_values /
    # multi_parameter_values (generator and serializer read from there, so
    # nothing is ever dropped); this dict references the same objects and
    # exists so the UI/export tooling can flag them.
    unknown_parameters: Dict[str, object] = field(default_factory=dict)

    # Sub-container instances
    sub_containers: List['EcucContainerValue'] = field(default_factory=list)
    
    # Parent container (for path generation)
    parent: Optional['EcucContainerValue'] = field(default=None, repr=False)
    
    # Reverse references: who references this container?
    # Populated by WorkspaceProject.build_reverse_reference_index()
    referenced_by: List['EcucReferenceValue'] = field(default_factory=list, repr=False)
    
    # Module association (for path uniqueness and registration)
    module_name: str = ""
    module_config: Optional['EcucModuleConfiguration'] = field(default=None, repr=False)
    
    # Metadata
    index: int = 0  # Instance index (for sorting)
    is_modified: bool = False
    last_modified: Optional[datetime] = None
    uuid: Optional[str] = None  # UUID from original ARXML (preserved for round-trip fidelity)
    
    # Validation state
    validation_errors: List[str] = field(default_factory=list)
    
    # Variant Selection: which variant this instance belongs to (None = All)
    variant: Optional[str] = None

    def __eq__(self, other: object) -> bool:
        # Identity equality: the dataclass's default structural __eq__ compares
        # every field, and parent / sub_containers / referenced_by / module_config
        # form reference cycles. Comparing two distinct container objects then
        # recurses infinitely (RecursionError). Containers are unique runtime
        # objects, so object identity is the correct semantics.
        return self is other

    def __hash__(self) -> int:
        # Keep the instance hashable and consistent with identity equality.
        return id(self)

    def get_path(self) -> str:
        """Get full path of this container instance"""
        if self.parent:
            return f"{self.parent.get_path()}/{self.short_name}"
        
        # Use module name if available to avoid cross-module clashing
        root = f"/{self.module_name}" if self.module_name else "/Config"
        return f"{root}/{self.short_name}"
    
    @property
    def path(self) -> str:
        """Compatibility property for get_path()"""
        return self.get_path()
    
    def set_parameter_value(self, param_name: str, value: Any, definition_ref: str):
        """Set or update a parameter value (rolls back silently if observers raise)."""
        had_param = param_name in self.parameter_values
        prev_param = self.parameter_values.get(param_name)
        prev_val = copy.deepcopy(prev_param.value) if prev_param is not None else None
        prev_mod = prev_param.is_modified if prev_param is not None else None
        prev_last_mod = prev_param.last_modified if prev_param is not None else None
        prev_dirty = (self.is_modified, self.last_modified)
        try:
            if had_param:
                param_value = self.parameter_values[param_name]
                param_value.value = value
                param_value.mark_modified()
            else:
                self.parameter_values[param_name] = EcucParameterValue(
                    definition_ref=definition_ref,
                    value=value,
                    is_modified=True,
                    last_modified=datetime.now()
                )
            self.mark_modified()
        except Exception:
            if had_param and prev_param is not None:
                prev_param.value = prev_val
                prev_param.is_modified = prev_mod
                prev_param.last_modified = prev_last_mod
                self.parameter_values[param_name] = prev_param
            else:
                self.parameter_values.pop(param_name, None)
            self.is_modified, self.last_modified = prev_dirty
            raise

    def add_multi_parameter_value(self, param_name: str, value: Any, definition_ref: str, index: int):
        """Add an indexed parameter value for multi-valued parameters"""
        if param_name not in self.multi_parameter_values:
            self.multi_parameter_values[param_name] = []
        
        param_value = EcucParameterValue(
            definition_ref=definition_ref,
            value=value,
            index=index,
            is_modified=True,
            last_modified=datetime.now()
        )
        # Use index if possible to maintain order
        if index < len(self.multi_parameter_values[param_name]):
            self.multi_parameter_values[param_name][index] = param_value
        else:
            self.multi_parameter_values[param_name].append(param_value)
            
        self.mark_modified()

    def remove_parameter_value(self, param_name: str) -> bool:
        """Remove a parameter value (revert to unconfigured state)

        Used to clear optional parameters back to their default/unconfigured state.
        The parameter will not be saved to ARXML after removal.

        Args:
            param_name: Name of the parameter to remove

        Returns:
            True if parameter was removed, False if it didn't exist
        """
        if param_name in self.parameter_values:
            prev_param = self.parameter_values[param_name]
            prev_dirty = (self.is_modified, self.last_modified)
            try:
                del self.parameter_values[param_name]
                self.mark_modified()
            except Exception:
                self.parameter_values[param_name] = prev_param
                self.is_modified, self.last_modified = prev_dirty
                raise
            return True
        return False

    def has_parameter_value(self, param_name: str) -> bool:
        """Check if a parameter has been explicitly configured

        Args:
            param_name: Name of the parameter to check

        Returns:
            True if parameter has a configured value (single or multi), False if using default
        """
        return param_name in self.parameter_values or param_name in self.multi_parameter_values

    def set_reference_value(
        self,
        ref_name: str,
        value_ref: str,
        definition_ref: str,
        *,
        dest_type: Optional[str] = None,
        value_ref_dest: Optional[str] = None,
        context_element_refs: Optional[List[Tuple[str, str]]] = None,
        is_instance_reference: Optional[bool] = None,
    ):
        """Set or update a reference value, preserving existing foreign/iref metadata unless specified."""
        existing = self.reference_values.get(ref_name)
        inherit = (
            existing is not None
            and (not definition_ref or not existing.definition_ref or existing.definition_ref == definition_ref)
        )
        resolved_dest_type = dest_type if dest_type is not None else (existing.dest_type if inherit else None)
        resolved_value_ref_dest = (
            value_ref_dest if value_ref_dest is not None else (existing.value_ref_dest if inherit else None)
        )
        resolved_context_refs = (
            list(context_element_refs)
            if context_element_refs is not None
            else (list(existing.context_element_refs) if inherit else [])
        )
        resolved_is_iref = (
            is_instance_reference
            if is_instance_reference is not None
            else (existing.is_instance_reference if inherit else False)
        )
        had_prev = ref_name in self.reference_values
        prev_dirty = (self.is_modified, self.last_modified)
        try:
            self.reference_values[ref_name] = EcucReferenceValue(
                definition_ref=definition_ref or (existing.definition_ref if inherit else ""),
                value_ref=value_ref,
                dest_type=resolved_dest_type,
                value_ref_dest=resolved_value_ref_dest,
                context_element_refs=resolved_context_refs,
                is_instance_reference=resolved_is_iref,
                is_modified=True,
            )
            self.mark_modified()
        except Exception:
            if had_prev and existing is not None:
                self.reference_values[ref_name] = existing
            else:
                self.reference_values.pop(ref_name, None)
            self.is_modified, self.last_modified = prev_dirty
            raise

    def add_multi_reference_value(
        self,
        ref_name: str,
        value_ref: str,
        definition_ref: str,
        index: int,
        *,
        dest_type: Optional[str] = None,
        value_ref_dest: Optional[str] = None,
        context_element_refs: Optional[List[Tuple[str, str]]] = None,
        is_instance_reference: bool = False,
    ):
        """Add an indexed reference value for multi-valued references (UPPER-MULTIPLICITY > 1)"""
        if ref_name not in self.multi_reference_values:
            self.multi_reference_values[ref_name] = []
        self.multi_reference_values[ref_name].append(EcucReferenceValue(
            definition_ref=definition_ref,
            value_ref=value_ref,
            dest_type=dest_type,
            value_ref_dest=value_ref_dest,
            context_element_refs=list(context_element_refs) if context_element_refs is not None else [],
            is_instance_reference=is_instance_reference,
            index=index,
            is_modified=True,
        ))
        self.mark_modified()

    def add_sub_container(self, sub_container: 'EcucContainerValue'):
        """Add a sub-container instance (rolls back silently if observers raise)."""
        prev_parent = sub_container.parent
        prev_mod_name = sub_container.module_name
        prev_mod_cfg = sub_container.module_config
        prev_dirty = (self.is_modified, self.last_modified)
        registered = False
        try:
            sub_container.parent = self
            sub_container.module_name = self.module_name
            sub_container.module_config = self.module_config

            self.sub_containers.append(sub_container)

            # Register in module if possible
            if self.module_config:
                self.module_config._register_instance(sub_container)
                registered = True

            self.mark_modified()
        except Exception:
            if registered and self.module_config:
                self.module_config._unregister_instance(sub_container)
            self.sub_containers[:] = [c for c in self.sub_containers if c is not sub_container]
            sub_container.parent = prev_parent
            sub_container.module_name = prev_mod_name
            sub_container.module_config = prev_mod_cfg
            self.is_modified, self.last_modified = prev_dirty
            raise

    def remove_sub_container(self, sub_container: 'EcucContainerValue'):
        """Remove a sub-container instance (rolls back silently if observers raise)."""
        idx = self.sub_containers.index(sub_container)
        prev_dirty = (self.is_modified, self.last_modified)
        try:
            self.sub_containers.pop(idx)
            self.mark_modified()
        except Exception:
            if not any(c is sub_container for c in self.sub_containers):
                self.sub_containers.insert(idx, sub_container)
            self.is_modified, self.last_modified = prev_dirty
            raise
    
    def attach(self, observer):
        """Attach an observer to be notified of structural/modification changes"""
        observers = self.__dict__.setdefault('_observers', [])
        if observer not in observers:
            observers.append(observer)

    def detach(self, observer):
        """Detach a previously attached observer"""
        observers = self.__dict__.get('_observers')
        if observers and observer in observers:
            observers.remove(observer)

    def notify(self, event: str, data: Any = None):
        """Notify all attached observers of a change event"""
        for observer in self.__dict__.get('_observers', []):
            observer.handle_update(event, data)

    def mark_modified(self):
        """Mark this container as modified"""
        self.is_modified = True
        self.last_modified = datetime.now()
        # Notify observers so structural changes (rename/move) propagate
        self.notify('modified', self)

    def has_validation_errors(self) -> bool:
        """Check if this container has validation errors"""
        return len(self.validation_errors) > 0

    def clone(self) -> 'EcucContainerValue':
        """Deep copy of the container instance"""
        new_instance = EcucContainerValue(
            short_name=self.short_name,
            definition_ref=self.definition_ref,
            variant=self.variant,
            is_modified=True,
            last_modified=datetime.now()
        )

        
        # Clone parameters (single)
        for name, param in self.parameter_values.items():
            new_instance.parameter_values[name] = EcucParameterValue(
                definition_ref=param.definition_ref,
                value=param.value[:] if isinstance(param.value, list) else param.value, # Handle list cloning
                index=param.index,
                dest_type=param.dest_type,
                is_modified=True,
                last_modified=datetime.now()
            )
        
        # Clone plural parameters
        for name, param_list in self.multi_parameter_values.items():
            new_instance.multi_parameter_values[name] = [
                EcucParameterValue(
                    definition_ref=p.definition_ref,
                    value=p.value[:] if isinstance(p.value, list) else p.value,
                    index=p.index,
                    dest_type=p.dest_type,
                    is_modified=True,
                    last_modified=datetime.now()
                ) for p in param_list
            ]
            
        # Clone references
        for name, ref in self.reference_values.items():
            new_instance.reference_values[name] = EcucReferenceValue(
                definition_ref=ref.definition_ref,
                value_ref=ref.value_ref,
                dest_type=ref.dest_type,
                value_ref_dest=ref.value_ref_dest,
                context_element_refs=list(ref.context_element_refs),
                is_instance_reference=ref.is_instance_reference,
                is_modified=True
            )

        # Clone multi-valued references
        for name, ref_list in self.multi_reference_values.items():
            new_instance.multi_reference_values[name] = [
                EcucReferenceValue(
                    definition_ref=ref.definition_ref,
                    value_ref=ref.value_ref,
                    index=ref.index,
                    dest_type=ref.dest_type,
                    value_ref_dest=ref.value_ref_dest,
                    context_element_refs=list(ref.context_element_refs),
                    is_instance_reference=ref.is_instance_reference,
                    is_modified=True
                ) for ref in ref_list
            ]

        # Clone sub-containers
        for sub in self.sub_containers:
            new_sub = sub.clone()
            new_instance.add_sub_container(new_sub)
            
        return new_instance


# ECUC-CONFIGURATION-VARIANT values allowed in IMPLEMENTATION-CONFIG-VARIANT
STANDARD_CONFIG_VARIANTS = (
    "VARIANT-PRE-COMPILE", "VARIANT-LINK-TIME", "VARIANT-POST-BUILD",
    "VARIANT-POST-BUILD-LOADABLE", "VARIANT-POST-BUILD-SELECTABLE",
    "PRECONFIGURED-CONFIGURATION", "RECOMMENDED-CONFIGURATION",
)
DEFAULT_CONFIG_VARIANT = "VARIANT-PRE-COMPILE"
_VARIANT_KEYS = {v.replace("-", "").lower(): v for v in STANDARD_CONFIG_VARIANTS}

# The project variant that is the base configuration itself (not an ECUC configuration variant)
DEFAULT_VARIANT = "Default"


def override_layer(active_variant: Optional[str]) -> Optional[str]:
    """The variant whose override layer is read and written, None for the base configuration.

    "Default" is the base configuration, so it has no override layer.
    """
    return active_variant if active_variant and active_variant != DEFAULT_VARIANT else None


def normalize_config_variant(value: Any) -> str:
    """Standard AUTOSAR spelling of a configuration variant.

    EB tresos writes ``VariantPreCompile`` / ``VariantPostBuild`` in XDM; the
    ARXML enumeration is ``VARIANT-PRE-COMPILE`` / ``VARIANT-POST-BUILD``.
    Empty gives the default (pre-compile); an unknown value is kept as it is.
    """
    text = str(value or "").strip()
    if not text:
        return DEFAULT_CONFIG_VARIANT
    return _VARIANT_KEYS.get(text.replace("-", "").replace("_", "").lower(), text)


@dataclass
class EcucModuleConfiguration:
    """ECUC Module Configuration Values (ECUC-MODULE-CONFIGURATION-VALUES)
    
    Top-level configuration for a BSW module, containing all user-created instances
    """
    short_name: str  # e.g., "Adc"
    definition_ref: str  # Path to EcucModuleDef, e.g., "/AUTOSAR/EcucDefs/Adc"

    # Top-level container instances
    containers: List[EcucContainerValue] = field(default_factory=list)

    # Values of module-level parameters (EB tresos v:var directly on the module,
    # e.g. Os "OsResourceSubderivative"); AUTOSAR has no place for them, so ARXML
    # keeps them in the module's ADMIN-DATA (see ecuc_serializer)
    parameter_values: Dict[str, 'EcucParameterValue'] = field(default_factory=dict)

    # Metadata
    implementation_config_variant: str = DEFAULT_CONFIG_VARIANT
    package_name: Optional[str] = None  # AR-PACKAGE SHORT-NAME (preserved from original)
    is_modified: bool = False
    last_saved: Optional[datetime] = None
    
    # All created instance paths (for quick lookup)
    _instance_registry: Dict[str, EcucContainerValue] = field(default_factory=dict)
    
    # Variant Management: stores parameter overrides per variant
    # Structure: {"VariantName": {"Container.ParamName": value, ...}}
    variant_overrides: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    
    def set_parameter_value(self, param_name: str, value: Any, definition_ref: str):
        """Set the value of a module-level parameter."""
        self.parameter_values[param_name] = EcucParameterValue(definition_ref=definition_ref, value=value)

    def get_module_parameter(self, param_name: str, default: Any = None) -> Any:
        param = self.parameter_values.get(param_name)
        return param.value if param is not None else default

    def get_value_for_variant(self, param_path: str, variant: Optional[str]) -> tuple:
        """Get parameter value considering variant override
        
        Args:
            param_path: Full parameter path (e.g., "AdcConfigSet.AdcPrescale")
            variant: Variant name, or None for base configuration
            
        Returns:
            Tuple of (value, is_override) where is_override indicates if value
            comes from variant override layer
        """
        if variant and variant in self.variant_overrides:
            overrides = self.variant_overrides[variant]
            if param_path in overrides:
                return (overrides[param_path], True)
        
        # Fall back to base value - search in containers
        return (None, False)  # Caller should use container's value
    
    def set_value_for_variant(self, param_path: str, value: Any, variant: Optional[str]):
        """Set parameter value for a specific variant
        
        Args:
            param_path: Full parameter path
            value: New value to set
            variant: Variant name (None means modify base configuration directly)
        """
        if variant:
            if variant not in self.variant_overrides:
                self.variant_overrides[variant] = {}
            self.variant_overrides[variant][param_path] = value
            self.is_modified = True
        # If variant is None, caller should modify container directly
    
    def clear_variant_override(self, param_path: str, variant: str):
        """Remove a variant-specific override (revert to base value)"""
        if variant in self.variant_overrides:
            if param_path in self.variant_overrides[variant]:
                del self.variant_overrides[variant][param_path]
                self.is_modified = True
    
    def get_variant_overrides_count(self, variant: str) -> int:
        """Get number of parameter overrides for a variant"""
        if variant in self.variant_overrides:
            return len(self.variant_overrides[variant])
        return 0

    
    def add_container(self, container: EcucContainerValue):
        """Add a top-level container instance"""
        container.module_name = self.short_name
        container.module_config = self
        
        # Recursively propagate module info to all sub-containers
        # (important for containers loaded from ARXML where sub-containers
        # were added before the top-level container was added to config)
        def propagate_module_info(c: EcucContainerValue):
            c.module_name = self.short_name
            c.module_config = self
            for sub in c.sub_containers:
                propagate_module_info(sub)
        
        propagate_module_info(container)
        
        self.containers.append(container)
        self._register_instance(container)
        self.is_modified = True
    
    def remove_container(self, container: EcucContainerValue):
        """Remove a container instance"""
        self.containers.remove(container)
        self._unregister_instance(container)
        self.is_modified = True
    
    def _register_instance(self, container: EcucContainerValue):
        """Register a container instance and all its sub-containers"""
        path = container.get_path()
        self._instance_registry[path] = container
        
        # Recursively register sub-containers
        for sub_container in container.sub_containers:
            self._register_instance(sub_container)
    
    def _unregister_instance(self, container: EcucContainerValue):
        """Unregister a container instance and all its sub-containers by identity"""
        path = container.get_path()
        if self._instance_registry.get(path) is container:
            del self._instance_registry[path]
        
        # Recursively unregister sub-containers
        for sub_container in container.sub_containers:
            self._unregister_instance(sub_container)
    
    def get_instance_by_path(self, path: str) -> Optional[EcucContainerValue]:
        """Get a container instance by its full path (supports ActiveEcuC/Config/package prefixes)."""
        norm = normalize_ecuc_path(path)
        if not norm:
            return None

        hit = self._instance_registry.get(norm)
        if hit is not None:
            return hit

        stripped = strip_active_ecuc_prefix(norm)
        if stripped != norm:
            hit = self._instance_registry.get(stripped)
            if hit is not None:
                return hit

        def_leaf = (
            self.definition_ref.rstrip("/").rsplit("/", 1)[-1]
            if self.definition_ref
            else ""
        )
        known = {n for n in (self.short_name, def_leaf) if n}
        cand = strip_ecuc_prefixes(norm, known_modules=known)
        if cand != norm:
            hit = self._instance_registry.get(cand)
            if hit is not None:
                return hit

        if def_leaf and def_leaf != self.short_name and cand.startswith(f"/{def_leaf}/"):
            hit = self._instance_registry.get(f"/{self.short_name}" + cand[len(def_leaf) + 1 :])
            if hit is not None:
                return hit

        if norm.startswith("/Config/") and self.short_name:
            hit = self._instance_registry.get(f"/{self.short_name}/{norm[8:]}")
            if hit is not None:
                return hit

        return None
    
    def get_all_instances_of_def(self, definition_ref: str) -> List[EcucContainerValue]:
        """Get all instances of a specific container definition"""
        instances = []
        for container in self.containers:
            instances.extend(self._find_instances_by_def(container, definition_ref))
        return instances
    
    def _find_instances_by_def(self, container: EcucContainerValue, definition_ref: str) -> List[EcucContainerValue]:
        """Recursively find all instances matching a definition"""
        instances = []
        mod_name = (
            self.definition_ref.rstrip('/').rsplit('/', 1)[-1]
            if self.definition_ref
            else self.short_name
        ) or None
        if same_definition(container.definition_ref, definition_ref, mod_name):
            instances.append(container)
        
        for sub_container in container.sub_containers:
            instances.extend(self._find_instances_by_def(sub_container, definition_ref))
        
        return instances
    
    def mark_saved(self):
        """Mark configuration as saved"""
        self.is_modified = False
        self.last_saved = datetime.now()
    
    def resolve_references(self, resolver: callable, force: bool = False) -> tuple:
        """Resolve all references in this configuration to object pointers
        
        EMF-style reference resolution: converts string paths to object references.
        Also tracks resolution errors for UI/AI display.
        
        Args:
            resolver: A callable that takes a path string and returns the
                      EcucContainerValue object, or None if not found.
                      Signature: (path: str) -> Optional[EcucContainerValue]
            force: When True, clear any cached target/error and re-resolve every
                   reference from scratch (e.g. after module add/remove/replace).
        
        Returns:
            Tuple of (resolved_count, error_count)
        """
        resolved_count = 0
        error_count = 0

        def resolve_ref(ref_value: EcucReferenceValue):
            nonlocal resolved_count, error_count
            if not ref_value.value_ref:
                if force:
                    ref_value.target = None
                    ref_value.resolution_error = None
                return
            if not force and ref_value.is_resolved:
                return
            if force:
                ref_value.target = None
                ref_value.resolution_error = None
            target = resolver(ref_value.value_ref)
            if target is not None:
                ref_value.target = target
                ref_value.resolution_error = None  # Clear any previous error
                resolved_count += 1
                return

            path = ref_value.value_ref
            norm = normalize_ecuc_path(path)
            if not path or not path.strip().startswith('/') or not norm:
                ref_value.resolution_error = ResolutionError(
                    ResolutionError.INVALID_PATH,
                    path,
                )
                error_count += 1
                return

            if ref_value.is_foreign_reference:
                # Foreign/instance refs targeting /ActiveEcuC/... still refer to ECUC modules/containers;
                # all other targets live outside ECUC (SwAddrMethods, SWC, SystemExtract /PDU/, DataTypes).
                if is_active_ecuc_path(norm):
                    sparts = strip_active_ecuc_prefix(norm).split('/')
                    mod_hint = sparts[1] if len(sparts) > 1 else ""
                    if len(sparts) == 2:
                        ref_value.resolution_error = ResolutionError(
                            ResolutionError.MODULE_NOT_LOADED,
                            path,
                            suggestion=f"检查 '{mod_hint}' 模块是否已启用并加载到当前工程",
                        )
                    else:
                        ref_value.resolution_error = ResolutionError(
                            ResolutionError.PATH_NOT_FOUND,
                            path,
                            suggestion=f"检查 '{mod_hint}' 模块是否已加载，或目标容器是否存在",
                        )
                    error_count += 1
                else:
                    ref_value.resolution_error = None
                return

            if is_active_ecuc_path(norm):
                sparts = strip_active_ecuc_prefix(norm).split('/')
                module_hint = sparts[1] if len(sparts) > 1 else ""
            else:
                parts = norm.split('/')
                module_hint = parts[2] if len(parts) > 2 else ""
            ref_value.resolution_error = ResolutionError(
                ResolutionError.PATH_NOT_FOUND,
                path,
                suggestion=f"检查 '{module_hint}' 模块是否已加载，或目标容器是否存在",
            )
            error_count += 1

        def resolve_container(container: EcucContainerValue):
            for ref_value in container.reference_values.values():
                resolve_ref(ref_value)

            # Multi-valued references (REFERENCE-VALUE with INDEX or duplicate names)
            for ref_list in container.multi_reference_values.values():
                for ref_value in ref_list:
                    resolve_ref(ref_value)

            for sub in container.sub_containers:
                resolve_container(sub)
        
        for container in self.containers:
            resolve_container(container)
        
        return resolved_count, error_count
    
    def get_resolution_errors(self) -> List[ResolutionError]:
        """Get all resolution errors in this configuration
        
        Returns:
            List of ResolutionError objects for UI/AI display
        """
        errors = []
        
        def collect_errors(container: EcucContainerValue):
            for ref_name, ref_value in container.reference_values.items():
                if ref_value.has_error:
                    errors.append(ref_value.resolution_error)
            for ref_name, ref_list in container.multi_reference_values.items():
                for ref_value in ref_list:
                    if ref_value.has_error:
                        errors.append(ref_value.resolution_error)
            for sub in container.sub_containers:
                collect_errors(sub)
        
        for container in self.containers:
            collect_errors(container)
        
        return errors
