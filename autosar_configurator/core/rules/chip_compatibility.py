"""Project checks for hardware dependencies that static module rules cannot verify."""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..hardware.ecu_resource_diagnostics import UNIT_ID_KEYS, check_consistency, _port_numbers
from ..hardware.ecu_resource_resolver import chip_for_project
from ..hardware.generic_resource import port_number_of
from ..model.definition_model import EcucParameterType
from ..parser.xdm_expression_resolver import _strip_outer_parens
from ..validation_engine import ValidationMessage, ValidationResult, ValidationSeverity
from .base_rules import _PLAIN_ECU_LIST, _chip_range, _containers_with_definitions


_GET_MAX = re.compile(r"""ecu:get\s*\(\s*['"]([^'"]+)['"]\s*\)""")
_COUNT_MAX = re.compile(r"""num:i\s*\(\s*count\s*\(\s*(ecu:list.*)\s*\)\s*\)""")
_PIN_PARAMS = {"Port": "PortPinId", "Dio": "DioChannelId"}


@dataclass
class _Dependency:
    key: str
    path: str
    parameter: str | None = None
    values: int = 0
    containers: int = 0
    modules: set = field(default_factory=set)


def _pins_by_port(chip, resources):
    """Prefer the project's effective pin lists, including properties overrides."""
    pins = {}
    if chip:
        for name, entries in chip.ports.items():
            pins[port_number_of(name)] = {entry.pin for entry in entries}
        for port in chip.resources.get("gpio_port", []):
            props = port.properties
            numbers = props.get("pins")
            if numbers is None and isinstance(props.get("pin_count"), int) and props["pin_count"] > 0:
                numbers = range(props["pin_count"])
            if isinstance(numbers, (list, tuple, range)):
                index = props.get("port_index")
                if index is None:
                    index = port_number_of(port.resource_id)
                if isinstance(index, int):
                    pins.setdefault(index, {int(n) for n in numbers if str(n).isdigit()} or None)
        for entry in chip.resources.get("gpio_pin", []):
            props = entry.properties
            index, number = props.get("port_index"), props.get("pin")
            if isinstance(index, int) and isinstance(number, int):
                if pins.get(index) is None:
                    pins[index] = set()
                pins[index].add(number)
    ports = _port_numbers(resources.get("port.availableportsid"))
    if ports:
        pins = {number: pins.get(number) for number in ports}
        for number in ports:
            key = f"port.port{number}_availablepins"
            if key in resources:
                pins[number] = set(_port_numbers(resources[key])) or None
    return pins


def _pin_number(module, container, value):
    """Dio imports can use a local channel ID under a numbered port."""
    number = int(str(value))
    if module == "Dio" and 0 <= number < 16 and container.parent:
        port = container.parent.parameter_values.get("DioPortId")
        if port is not None and port.value is not None:
            return int(str(port.value)), number
    return divmod(number, 16)


def validate_project_chip(project) -> ValidationResult:
    """Check configured instances only. Group unresolved dependencies across modules."""
    result = ValidationResult()
    name = getattr(project, "selected_chip", None)
    if not isinstance(name, str) or not name:
        return result
    try:
        _, chip = chip_for_project(project, strict=True)
    except ValueError as exc:
        result.add_message(ValidationMessage(
            ValidationSeverity.ERROR, f"Cannot validate chip {name}: {exc}", "ChipResource",
        ))
        return result
    selectors = chip.selectors if chip else {}
    peripherals = chip.effective_resources() if chip else {}
    hardware_ids = {
        key.lower(): {item.resource_id for item in peripherals[kind]}
        for kind, keys in UNIT_ID_KEYS.items() if kind in peripherals
        for key in keys
    }
    resources = getattr(project, "ecu_resources", None) or {}
    lower = {k.lower(): v for k, v in resources.items()}
    pins = _pins_by_port(chip, lower)
    missing = {}

    def report(severity, rule, text, path=None, parameter=None):
        result.add_message(ValidationMessage(
            severity, f"Chip {name}: {text}", rule,
            container_path=path, parameter_name=parameter,
        ))

    def unresolved(key, module, container, parameter=None):
        item = missing.get(key.lower())
        if item is None:
            item = missing[key.lower()] = _Dependency(key, container.get_path())
        item.modules.add(module)
        if parameter:
            if not item.parameter:
                item.path, item.parameter = container.get_path(), parameter
            item.values += 1
        else:
            item.containers += 1

    def check_selector(module, param, value, container=None):
        key = f"{module}.{param}"
        if value in (None, ""):
            return
        if key in selectors and str(value) != str(selectors[key]):
            report(ValidationSeverity.ERROR, "ChipSelector",
                   f"{key} is '{value}', expected '{selectors[key]}'.",
                   container.get_path() if container else f"/{module}", param)
        elif chip and key not in selectors and key in (
                "Resource.ResourceSubderivative", "Os.OsResourceSubderivative"):
            report(ValidationSeverity.WARNING, "ChipSelector",
                   f"No selector declared for {key}. Cannot verify '{value}'.",
                   container.get_path() if container else f"/{module}", param)

    def check_limit(module, container, expression):
        # Only direct limits are conclusive. A fallback/conditional may not use the key.
        expr = _strip_outer_parens(expression.strip())
        direct = _GET_MAX.fullmatch(expr)
        if direct:
            key = direct[1]
            value = lower.get(key.lower())
            if str(value).strip() == "0":
                report(ValidationSeverity.ERROR, "ChipCapacity",
                       f"{key} is zero, but {container.short_name} is configured.",
                       container.get_path())
            elif value is None or not str(value).strip():
                unresolved(key, module, container)
        else:
            count = _COUNT_MAX.fullmatch(expr)
            match = count and _PLAIN_ECU_LIST.fullmatch(count[1])
            if match and _chip_range(count[1], resources, lower) is None:
                unresolved(match[1], module, container)

    def check_value(module, container, definition, param, value):
        if value is None:
            return
        check_selector(module, param, value, container)
        if _PIN_PARAMS.get(module) == param:
            try:
                port, pin = _pin_number(module, container, value)
            except (TypeError, ValueError):
                return  # TypeValidation reports malformed IDs.
            if not pins or (port in pins and pins[port] is None):
                unresolved("Port.AvailablePortsID" if not pins else f"Port.Port{port}_AvailablePins",
                           module, container, param)
            elif pin not in pins.get(port, ()):
                report(ValidationSeverity.ERROR, "ChipPin",
                       f"{param}={value} refers to unavailable pin P{port:02d}_{pin}.",
                       container.get_path(), param)
        param_def = definition.parameters.get(param)
        if param_def and param_def.param_type == EcucParameterType.ENUMERATION:
            expr = param_def.range_expr or ""
            match = _PLAIN_ECU_LIST.fullmatch(expr)
            if match and _chip_range(expr, resources, lower) is None:
                # The regular enum rule handles populated ranges. For a custom
                # chip with only a hardware inventory, use declared unit IDs.
                ids = hardware_ids.get(match[1].lower())
                if ids is None:
                    unresolved(match[1], module, container, param)
                elif str(value) not in ids:
                    report(ValidationSeverity.ERROR, "ChipPeripheral",
                           f"{param}='{value}' is unavailable. {match[1]} hardware IDs: "
                           f"{', '.join(sorted(ids)) or '(none)'}.", container.get_path(), param)

    for module, manager in project.module_managers.items():
        config, definition = manager.configuration, manager.module_def
        if not config or not definition:
            continue
        for param, entry in config.parameter_values.items():
            check_selector(module, param, entry.value)
        for container, cdef in _containers_with_definitions(definition, config):
            if not cdef:
                continue
            if cdef.upper_multiplicity_expr:
                check_limit(module, container, cdef.upper_multiplicity_expr)
            for param, entry in container.parameter_values.items():
                check_value(module, container, cdef, param, entry.value)
            for param, entries in container.multi_parameter_values.items():
                for entry in entries:
                    check_value(module, container, cdef, param, entry.value)

    for item in missing.values():
        affected = []
        if item.values:
            affected.append(f"{item.values} configured value(s)")
        if item.containers:
            affected.append(f"capacity for {item.containers} container(s)")
        report(ValidationSeverity.WARNING, "ChipResource",
               f"{item.key} is missing or empty. Cannot verify {' and '.join(affected)} "
               f"in {', '.join(sorted(item.modules))}.", item.path, item.parameter)
    for issue in check_consistency(resources):
        report(ValidationSeverity.WARNING, "ChipResource", issue)
    return result
