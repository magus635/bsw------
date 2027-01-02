"""Independent EcuC PDU capacity checks recovered from EcuC_AsrEcuC.

Queries select exact definition paths, not parameter-name heuristics. Length
checks aggregate the project's variant views and use the invariant (base) type.
Improvements retain their supplier category and are presented as non-blocking
warnings by the existing UI. This module neither writes configuration nor changes
code-generation control flow. Other EcuC validators are outside its scope.
"""

import re
from typing import Iterable, Optional
from ..model.configuration_model import (
    DEFAULT_VARIANT, EcucModuleConfiguration, normalize_config_variant,
)
from ..model.definition_refs import module_relative
from ..validation_engine import (
    ValidationMessage, ValidationResult, ValidationRule, ValidationSeverity,
)
from .pdu_capacity_queries import PDU_HANDLE_QUERIES


def _relative(ref, module):
    # Package qualifiers are deliberately unrestricted (the supplier uses /[ANY]),
    # but the module and complete definition scope must still match.
    if ref and ref.startswith("/") and module not in ref.split("/"):
        return ""
    return module_relative(ref or "", module)


def _walk(configuration, module, variant):
    """Yield active instances and their physical paths, without mutating the tree."""
    def visit(container, parent_path):
        selected = getattr(container, "variant", None)
        if selected and selected != variant:
            return
        path = f"{parent_path}/{container.short_name}"
        yield container, path
        for sub in container.sub_containers:
            yield from visit(sub, path)

    for top in configuration.containers:
        yield from visit(top, f"/{module}")


def _parameters(container):
    """Keep indexed parameters as separate candidates, as the model traverser does."""
    yield from container.parameter_values.items()
    for name, values in container.multi_parameter_values.items():
        for value in values:
            yield name, value


def _value(configuration, container, parameter, name, path, variant):
    """Mirror the existing overlay's physical-path/short-name override convention."""
    overrides = configuration.variant_overrides.get(variant, {}) if variant != DEFAULT_VARIANT else {}
    prefixes = [container.get_path(), path]
    if container.parent is None:
        prefixes.append(container.short_name)
    for prefix in dict.fromkeys(prefixes):
        key = f"{prefix}.{name}"
        if parameter.index is not None:
            indexed = f"{key}[{parameter.index}]"
            if indexed in overrides:
                return overrides[indexed]
        if key in overrides:
            raw = overrides[key]
            if isinstance(raw, (list, tuple)) and parameter.index is not None:
                return raw[parameter.index] if 0 <= parameter.index < len(raw) else parameter.value
            return raw
    return parameter.value


def _numeric_parameter(parameter, raw) -> Optional[int]:
    # MITextualValue (strings/enums) must never become a capacity candidate just
    # because its text looks like a number. Legacy in-memory values may omit DEST;
    # their type is implied by the exact numeric query path and checked below.
    if parameter.dest_type and parameter.dest_type not in (
        "ECUC-INTEGER-PARAM-DEF", "ECUC-FLOAT-PARAM-DEF",
    ):
        return None
    return _integer(raw)


def _integer(raw) -> Optional[int]:
    if isinstance(raw, bool):
        return None
    if isinstance(raw, int):
        return raw
    if isinstance(raw, str):
        text = raw.strip()
        if re.fullmatch(r"[+-]?[0-9]+", text):
            return int(text, 10)
        if re.fullmatch(r"[+-]?0[xX][0-9a-fA-F]+", text):
            return int(text, 16)
    return None


def _collection(configuration, variant):
    for container, path in _walk(configuration, "EcuC", variant):
        if _relative(container.definition_ref, "EcuC") == "EcucPduCollection":
            return container, path
    return None, None


def _enum(configuration, collection, name, path, variant):
    parameter = collection.parameter_values.get(name)
    if parameter is None:
        return None
    if _relative(parameter.definition_ref, "EcuC") != f"EcucPduCollection/{name}":
        return None
    raw = _value(configuration, collection, parameter, name, path, variant)
    return raw if isinstance(raw, str) else None


def _loadable(configuration):
    return normalize_config_variant(configuration.implementation_config_variant) == "VARIANT-POST-BUILD-LOADABLE"


def _anchored(configuration, project):
    if project is None:
        return False
    manager = (getattr(project, "module_managers", {}) or {}).get("EcuC")
    return manager is not None and manager.configuration is configuration


def _views(configuration, project):
    """Project variants, saved override layers and explicitly tagged instances.

    Default is the base view, not an override layer. Respect an explicit project
    variant list; do not include the base view when every declared view overrides
    it. Minimal standalone project contexts fall back to Default.
    """
    declared = getattr(project, "variants", None)
    if declared:
        return sorted(set(declared))
    variants = {v for v in configuration.variant_overrides if v != DEFAULT_VARIANT}

    def tagged(containers):
        for container in containers:
            if container.variant:
                variants.add(container.variant)
            tagged(container.sub_containers)
    tagged(configuration.containers)
    return sorted(variants or {DEFAULT_VARIANT})


def _handles(project, variant) -> Iterable[int]:
    for number, _path in _located_handles(project, variant):
        yield number


def _located_handles(project, variant):
    managers = project.module_managers
    for module, queries in sorted(PDU_HANDLE_QUERIES.items()):
        manager = managers.get(module)
        cfg = getattr(manager, "configuration", None)
        if cfg is None:
            continue
        wanted = set(queries)
        for container, path in _walk(cfg, module, variant):
            container_ref = _relative(container.definition_ref, module)
            for name, parameter in _parameters(container):
                ref = _relative(parameter.definition_ref, module)
                if ref not in wanted or ref.rpartition("/")[0] != container_ref:
                    continue
                number = _numeric_parameter(parameter, _value(cfg, container, parameter, name, path, variant))
                if number is not None:
                    yield number, f"{path}.{name}"


def _lengths(configuration, project) -> Iterable[int]:
    for number, _path in _located_lengths(configuration, project):
        yield number


def _located_lengths(configuration, project):
    for variant in _views(configuration, project):
        for container, path in _walk(configuration, "EcuC", variant):
            if _relative(container.definition_ref, "EcuC") != "EcucPduCollection/Pdu":
                continue
            for name, parameter in _parameters(container):
                if _relative(parameter.definition_ref, "EcuC") != "EcucPduCollection/Pdu/PduLength":
                    continue
                number = _numeric_parameter(parameter, _value(configuration, container, parameter, name, path, variant))
                if number is not None:
                    yield number, f"{path}.{name}"


def _max_with_path(located):
    """Return (maximum, path of the first item holding it) or (None, None)."""
    best = max(located, key=lambda item: item[0], default=None)
    return best if best is not None else (None, None)


def _cantp_sdu_path(project):
    """Locate an actual transport SDU in any project view sharing PduLengthType."""
    cfg = getattr(project.module_managers.get("CanTp"), "configuration", None)
    if cfg is None:
        return None
    for variant in _views(cfg, project):
        for container, path in _walk(cfg, "CanTp", variant):
            if _relative(container.definition_ref, "CanTp") in (
                "CanTpConfig/CanTpChannel/CanTpRxNSdu",
                "CanTpConfig/CanTpChannel/CanTpTxNSdu",
            ):
                return path
    return None


def _diagnostic(rule, collection, parameter, maximum, recommended, improvement=False, repair=None, culprit=None, reason=""):
    kind = "PDUID" if parameter == "PduIdTypeEnum" else "PDULENGTH"
    code = f"TOO_BIG_{kind}_TYPE_IMROVEMENT" if improvement else f"TOO_SMALL_{kind}_TYPE_ERROR"
    subject = "PDU handle" if kind == "PDUID" else "PduLength"
    return ValidationMessage(
        severity=ValidationSeverity.WARNING if improvement else ValidationSeverity.ERROR,
        message=f"{parameter} shall be configured to {recommended}. {reason}The maximum configured {subject} is {maximum}",
        rule_name=rule.name,
        container_path=collection.get_path(),
        parameter_name=parameter,
        details=(f"code={code}; maximum={maximum}; category={'improvement' if improvement else 'error'}"
                 + (f"; source={culprit}" if culprit else "")),
        culprit_path=culprit,
        suggested_fix=f"Set {parameter} to {repair or recommended}.",
        diagnostic_code=code,
        diagnostic_category="improvement" if improvement else "error",
    )


class PduIdTypeValidationRule(ValidationRule):
    def __init__(self):
        super().__init__("PduIdTypeCapacity", "PduIdTypeEnum capacity for the selected cross-module handles")

    def validate(self, module_def, configuration, project_context=None):
        result = ValidationResult()
        if not _anchored(configuration, project_context):
            return result
        variant = getattr(project_context, "active_variant", None) or DEFAULT_VARIANT
        collection, path = _collection(configuration, variant)
        if collection is None:
            return result
        value = _enum(configuration, collection, "PduIdTypeEnum", path, variant)
        if value not in ("UINT8", "UINT16"):
            return result
        maximum, culprit = _max_with_path(_located_handles(project_context, variant))
        if maximum is None:
            return result
        if value == "UINT8" and maximum > 255:
            result.add_message(_diagnostic(self, collection, "PduIdTypeEnum", maximum, "UINT16", culprit=culprit))
        elif value == "UINT16" and maximum <= 255 and not _loadable(configuration):
            result.add_message(_diagnostic(self, collection, "PduIdTypeEnum", maximum, "UINT8", improvement=True, culprit=culprit))
        return result


class PduLengthTypeValidationRule(ValidationRule):
    def __init__(self):
        super().__init__("PduLengthTypeCapacity", "PduLengthTypeEnum capacity across post-build variant views")

    def validate(self, module_def, configuration, project_context=None):
        result = ValidationResult()
        if not _anchored(configuration, project_context):
            return result
        collection, path = _collection(configuration, DEFAULT_VARIANT)
        if collection is None:
            return result
        value = _enum(configuration, collection, "PduLengthTypeEnum", path, DEFAULT_VARIANT)
        if value not in ("UINT8", "UINT16", "UINT32"):
            return result
        maximum, culprit = _max_with_path(_located_lengths(configuration, project_context))
        if maximum is None:
            return result
        sdu = _cantp_sdu_path(project_context)
        if sdu and maximum <= 255:
            # CanTp also stores the segmented transfer length, even when EcuC
            # only describes the individual CAN frames.
            if value == "UINT8" or (value == "UINT32" and not _loadable(configuration)):
                result.add_message(_diagnostic(
                    self, collection, "PduLengthTypeEnum", maximum, "UINT16",
                    improvement=value == "UINT32", culprit=sdu,
                    reason="CanTp requires at least 16 bits for segmented transfers. ",
                ))
        elif maximum > 65535 and value != "UINT32":
            # Preserve the recovered supplier wording outside CanTp integration.
            result.add_message(_diagnostic(self, collection, "PduLengthTypeEnum", maximum,
                                           "UINT32" if sdu else "UINT16", repair="UINT32", culprit=culprit))
        elif 255 < maximum <= 65535 and value == "UINT8":
            result.add_message(_diagnostic(self, collection, "PduLengthTypeEnum", maximum, "UINT16", culprit=culprit))
        elif not _loadable(configuration):
            recommended = "UINT8" if maximum <= 255 else "UINT16" if maximum <= 65535 else "UINT32"
            if value != recommended:
                result.add_message(_diagnostic(self, collection, "PduLengthTypeEnum", maximum, recommended, improvement=True, culprit=culprit))
        return result
