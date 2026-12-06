"""Cross-module validation rule surfacing CAN communication stack diagnostics."""

from ..communication.service import CommunicationWorkbenchService
from ..model.configuration_model import EcucModuleConfiguration
from ..model.definition_model import EcucModuleDef
from ..validation_engine import (
    ValidationMessage,
    ValidationResult,
    ValidationRule,
    ValidationSeverity,
)

_SEVERITY_MAP = {
    "error": ValidationSeverity.ERROR,
    "warning": ValidationSeverity.WARNING,
    "info": ValidationSeverity.INFO,
}


class CommunicationValidationRule(ValidationRule):
    """Validate cross-module CAN/ComM/CanSM/CanIf/PduR/Com/EcuC consistency once per project."""

    def __init__(self) -> None:
        super().__init__(
            name="CommunicationRule",
            description="Validates CAN communication stack channels, PDU lengths, HandleIds, PduR routing, and signal bit layouts",
        )

    def validate(
        self,
        module_def: EcucModuleDef,
        configuration: EcucModuleConfiguration,
        project_context=None,
    ) -> ValidationResult:
        result = ValidationResult()
        if project_context is None:
            return result

        mod_name = getattr(configuration, "short_name", None) or (
            getattr(module_def, "short_name", None) if module_def is not None else None
        )
        anchor = CommunicationWorkbenchService.anchor_module_for_project(project_context)
        if not anchor or mod_name != anchor:
            return result

        svc = CommunicationWorkbenchService(project_context)
        diags = svc.collect_diagnostics()
        solving_plan = svc.plan_comm_solving()
        action_by_pair = {
            (act.code, act.container_path): act for act in solving_plan.actions
        }
        action_by_code = {}
        for act in solving_plan.actions:
            action_by_code.setdefault(act.code, act)

        for diag in diags:
            matched_action = action_by_pair.get((diag.code, diag.container_path)) or action_by_code.get(diag.code)
            if matched_action is not None:
                action_id = f"comm:{matched_action.action_id}"
                action_label = f"⚡ {matched_action.title}"
                payload = matched_action
            else:
                action_id = "goto_tab"
                action_label = "前往工作台 →"
                payload = diag
            result.add_message(
                ValidationMessage(
                    severity=_SEVERITY_MAP.get(diag.severity, ValidationSeverity.WARNING),
                    message=diag.message,
                    rule_name=self.name,
                    container_path=diag.container_path,
                    parameter_name=diag.parameter_name,
                    details=f"workbench_tab={diag.workbench_tab}; code={diag.code}; module={diag.module_name}",
                    suggested_fix=diag.suggested_fix,
                    solving_action_id=action_id,
                    solving_action_label=action_label,
                    solving_payload=payload,
                )
            )
        return result
