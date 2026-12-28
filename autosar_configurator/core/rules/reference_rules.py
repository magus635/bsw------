"""
Reference Validation Rules - Reference integrity and dependency checking

These rules validate reference relationships between containers,
including the critical TODO item: checking if an instance is referenced
before allowing deletion.
"""
from typing import Set, Dict, List, Optional

from ..validation_engine import ValidationRule, ValidationResult, ValidationMessage, ValidationSeverity
from ..model.definition_model import EcucModuleDef, EcucContainerDef
from ..model.configuration_model import (
    EcucModuleConfiguration,
    EcucContainerValue,
    EcucReferenceValue
)
from ..model.ecuc_paths import (
    ecuc_ref_matches_container,
    normalize_ecuc_path,
    strip_ecuc_prefixes,
)


def _reference_target_exists(
    ref_value: EcucReferenceValue,
    all_paths: Set[str],
    module_name: Optional[str],
) -> bool:
    """Check whether ``ref_value`` resolves to a known container in ``all_paths``."""
    if getattr(ref_value, "is_resolved", False) and getattr(ref_value, "target", None) is not None:
        return True
    norm = normalize_ecuc_path(ref_value.value_ref)
    if not norm:
        return False
    if norm in all_paths:
        return True
    known = {module_name} if module_name else None
    if strip_ecuc_prefixes(norm, known_modules=known) in all_paths:
        return True
    if norm.startswith("/Config/") and module_name and f"/{module_name}/{norm[8:]}" in all_paths:
        return True
    return False


class ResolutionErrorValidationRule(ValidationRule):
    """Convert ResolutionError objects to ValidationMessages
    
    This rule leverages the pre-computed resolution status
    on EcucReferenceValue instead of rebuilding path registries.
    
    Benefits:
    - Uses existing resolution_error info
    - Rich error messages with type, severity, suggestion
    - No duplicate path registry building
    """
    
    def __init__(self):
        super().__init__(
            name="ResolutionError",
            description="Converts reference resolution errors to validation messages"
        )
    
    def validate(self, module_def: EcucModuleDef, configuration: EcucModuleConfiguration, project_context=None) -> ValidationResult:
        result = ValidationResult()
        
        for container in configuration.containers:
            self._check_container(container, result)
        
        return result
    
    def _check_container(self, container: EcucContainerValue, result: ValidationResult):
        """Check references using has_error property"""
        severity_map = {
            "error": ValidationSeverity.ERROR,
            "warning": ValidationSeverity.WARNING,
            "info": ValidationSeverity.INFO
        }

        for ref_name, ref_value in container.reference_values.items():
            if ref_value.has_error:
                error = ref_value.resolution_error
                severity = severity_map.get(error.severity, ValidationSeverity.ERROR)
                
                result.add_message(ValidationMessage(
                    severity=severity,
                    message=f"Reference '{ref_name}': {error.message}",
                    rule_name=self.name,
                    container_path=container.get_path(),
                    details=f"Error type: {error.error_type}",
                    suggested_fix=error.suggestion
                ))
        
        # Also check multi-valued references
        for ref_name, ref_list in container.multi_reference_values.items():
            for ref_value in ref_list:
                if ref_value.has_error:
                    error = ref_value.resolution_error
                    severity = severity_map.get(error.severity, ValidationSeverity.ERROR)
                    result.add_message(ValidationMessage(
                        severity=severity,
                        message=f"Multi-Reference '{ref_name}[{ref_value.index}]': {error.message}",
                        rule_name=self.name,
                        container_path=container.get_path(),
                        details=f"Error type: {error.error_type}",
                        suggested_fix=error.suggestion
                    ))

        for sub in container.sub_containers:
            self._check_container(sub, result)


class ReferenceIntegrityRule(ValidationRule):
    """Validate reference integrity - all references point to existing containers
    
    This rule implements the TODO from config_manager.py:123:
    "Check if instance is referenced by other containers"
    """
    
    def __init__(self):
        super().__init__(
            name="ReferenceIntegrity",
            description="Validates that all references point to existing container instances"
        )
    
    def validate(self, module_def: EcucModuleDef, configuration: EcucModuleConfiguration) -> ValidationResult:
        result = ValidationResult()
        
        # Build registry of all container paths
        all_paths = self._build_path_registry(configuration)
        
        # Check all references
        for container in configuration.containers:
            self._validate_container_references(
                container, all_paths, result, configuration.short_name
            )
        
        return result
    
    def _build_path_registry(self, configuration: EcucModuleConfiguration) -> Set[str]:
        """Build a set of all valid container paths"""
        paths = set()
        
        def collect_paths(container: EcucContainerValue):
            paths.add(container.get_path())
            for sub_container in container.sub_containers:
                collect_paths(sub_container)
        
        for container in configuration.containers:
            collect_paths(container)
        
        return paths
    
    def _validate_container_references(self, container: EcucContainerValue,
                                       all_paths: Set[str],
                                       result: ValidationResult,
                                       module_name: Optional[str] = None):
        """Recursively validate references in container"""
        # Check each reference
        for ref_name, ref_value in container.reference_values.items():
            if ref_value.is_foreign_reference:
                continue
            target_path = ref_value.value_ref
            
            if not _reference_target_exists(ref_value, all_paths, module_name):
                result.add_message(self._create_error(
                    f"Reference '{ref_name}' points to non-existent container: {target_path}",
                    container_path=container.get_path(),
                    details="Dangling reference detected",
                    suggested_fix=f"Remove reference or create target container at {target_path}"
                ))
        
        # Check multi-valued references
        for ref_name, ref_list in container.multi_reference_values.items():
            for ref_value in ref_list:
                if ref_value.is_foreign_reference:
                    continue
                target_path = ref_value.value_ref
                if not _reference_target_exists(ref_value, all_paths, module_name):
                    result.add_message(self._create_error(
                        f"Multi-Reference '{ref_name}[{ref_value.index}]' points to non-existent container: {target_path}",
                        container_path=container.get_path(),
                        details="Dangling multi-reference detected",
                        suggested_fix=f"Remove reference or create target container at {target_path}"
                    ))
        
        # Recursively check sub-containers
        for sub_container in container.sub_containers:
            self._validate_container_references(sub_container, all_paths, result, module_name)
    
    @staticmethod
    def find_references_to(
        target_container: EcucContainerValue,
        configuration: EcucModuleConfiguration,
        *,
        ignore_ref_values: Optional[Set[int]] = None,
    ) -> List[tuple]:
        """Find all references pointing to a specific container
        
        This is a utility method that can be used by ConfigurationManager
        to implement the TODO check before deletion.
        
        Args:
            target_container: Container to search references for
            configuration: Configuration to search in
            ignore_ref_values: Optional set of ``id(EcucReferenceValue)`` entries
                to exclude (used only for pre-existing dangling refs during undo).
            
        Returns:
            List of tuples (source_container, reference_name) that reference the target
        """
        references = []
        
        def search_references(container: EcucContainerValue):
            for ref_name, ref_value in container.reference_values.items():
                if ignore_ref_values and id(ref_value) in ignore_ref_values:
                    continue
                if ecuc_ref_matches_container(ref_value, target_container):
                    references.append((container, ref_name))
            
            for ref_name, ref_list in container.multi_reference_values.items():
                for ref_value in ref_list:
                    if ignore_ref_values and id(ref_value) in ignore_ref_values:
                        continue
                    if ecuc_ref_matches_container(ref_value, target_container):
                        references.append((container, ref_name))
            
            for sub_container in container.sub_containers:
                search_references(sub_container)
        
        for container in configuration.containers:
            search_references(container)
        
        return references


class DanglingReferenceRule(ValidationRule):
    """Detect dangling references (references to deleted containers)
    
    This is related to ReferenceIntegrityRule but focuses specifically
    on detecting references that may have become invalid.
    """
    
    def __init__(self):
        super().__init__(
            name="DanglingReference",
            description="Detects references that point to containers that no longer exist"
        )
    
    def validate(self, module_def: EcucModuleDef, configuration: EcucModuleConfiguration) -> ValidationResult:
        # This is essentially the same as ReferenceIntegrityRule
        # but could be extended with more sophisticated checks
        result = ValidationResult()
        
        all_paths = set()
        for container in configuration.containers:
            self._collect_paths(container, all_paths)
        
        for container in configuration.containers:
            self._check_dangling(container, all_paths, result, configuration.short_name)
        
        return result
    
    def _collect_paths(self, container: EcucContainerValue, paths: Set[str]):
        """Collect all container paths"""
        paths.add(container.get_path())
        for sub_container in container.sub_containers:
            self._collect_paths(sub_container, paths)
    
    def _check_dangling(self, container: EcucContainerValue, all_paths: Set[str],
                        result: ValidationResult, module_name: Optional[str] = None):
        """Check for dangling references"""
        for ref_name, ref_value in container.reference_values.items():
            if ref_value.is_foreign_reference:
                continue
            if not _reference_target_exists(ref_value, all_paths, module_name):
                result.add_message(self._create_warning(
                    f"Dangling reference '{ref_name}' detected",
                    container_path=container.get_path(),
                    details=f"Target {ref_value.value_ref} does not exist",
                    suggested_fix="Remove this reference or restore the target container"
                ))
        
        for ref_name, ref_list in container.multi_reference_values.items():
            for ref_value in ref_list:
                if ref_value.is_foreign_reference:
                    continue
                if not _reference_target_exists(ref_value, all_paths, module_name):
                    result.add_message(self._create_warning(
                        f"Dangling multi-reference '{ref_name}[{ref_value.index}]' detected",
                        container_path=container.get_path(),
                        details=f"Target {ref_value.value_ref} does not exist",
                        suggested_fix="Remove this reference or restore the target container"
                    ))
        
        for sub_container in container.sub_containers:
            self._check_dangling(sub_container, all_paths, result, module_name)


class RequiredReferenceRule(ValidationRule):
    """Validate that required references are set"""
    
    def __init__(self):
        super().__init__(
            name="RequiredReference",
            description="Validates that all required references are configured"
        )
    
    def validate(self, module_def: EcucModuleDef, configuration: EcucModuleConfiguration) -> ValidationResult:
        result = ValidationResult()
        
        for container in configuration.containers:
            self._validate_container(container, module_def, result)
        
        return result
    
    def _validate_container(self, container: EcucContainerValue, module_def: EcucModuleDef, result: ValidationResult):
        """Recursively validate required references"""
        container_def = self._get_container_def(container.definition_ref, module_def)
        if not container_def:
            return
        
        # Check reference multiplicity (single- and multi-valued references)
        for ref_name, ref_def in container_def.references.items():
            multi_vals = container.multi_reference_values.get(ref_name)
            if multi_vals:
                count = len(multi_vals)
            elif ref_name in container.reference_values:
                count = 1
            else:
                count = 0

            if getattr(ref_def, "targets_container", True):
                dest_details = f"Destination: {ref_def.destination_ref}"
            else:
                kind = getattr(ref_def, "reference_kind", "FOREIGN")
                meta = getattr(ref_def, "destination_meta_class", "") or kind
                ctx = getattr(ref_def, "destination_context", None) or []
                ctx_suffix = f" [Context: {' -> '.join(ctx)}]" if ctx else ""
                dest_details = f"Destination ({kind}): {meta}{ctx_suffix}"

            if count < ref_def.lower_multiplicity:
                if count == 0:
                    msg = f"Required reference '{ref_name}' is missing"
                else:
                    msg = (
                        f"Reference '{ref_name}' requires at least "
                        f"{ref_def.lower_multiplicity} value(s), but only {count} exist"
                    )
                result.add_message(self._create_error(
                    msg,
                    container_path=container.get_path(),
                    details=dest_details,
                    suggested_fix=f"Add reference '{ref_name}'",
                ))

            if ref_def.upper_multiplicity != -1 and count > ref_def.upper_multiplicity:
                result.add_message(self._create_error(
                    f"Reference '{ref_name}' allows at most "
                    f"{ref_def.upper_multiplicity} value(s), but {count} exist",
                    container_path=container.get_path(),
                    details=dest_details,
                    suggested_fix=f"Remove {count - ref_def.upper_multiplicity} value(s) of '{ref_name}'",
                ))
        
        # Recursively validate sub-containers
        for sub_container in container.sub_containers:
            self._validate_container(sub_container, module_def, result)
    
    def _get_container_def(self, definition_ref: str, module_def: EcucModuleDef) -> Optional[EcucContainerDef]:
        """Get container definition from reference path"""
        from .base_rules import _resolve_container_def
        return _resolve_container_def(definition_ref, module_def)
