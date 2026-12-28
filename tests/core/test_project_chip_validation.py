"""Project-wide checks for configured values after a chip switch."""
from types import SimpleNamespace
from unittest.mock import Mock

from autosar_configurator.core.hardware.chip_database import (
    AdcResourceDef, ChipDatabase, ChipDefinition, PortPinDef,
)
from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef, EcucModuleDef, EcucParameterDef, EcucParameterType,
)
from autosar_configurator.core.workspace_manager import WorkspaceProject
from autosar_configurator.core.rules.chip_compatibility import validate_project_chip
from autosar_configurator.ui.controllers.validation_controller import ValidationController


def project_with_chip():
    project = WorkspaceProject("demo")
    project.chip_database = ChipDatabase()
    chip = ChipDefinition("Small")
    project.chip_database.register_chip(chip)
    project.selected_chip = chip.name
    return project, chip


def add_value(project, module, parameter, value, expr=None):
    base = f"/AUTOSAR/EcucDefs/{module}"
    ref = f"{base}/Unit"
    definition = EcucModuleDef(short_name=module, definition_ref=base)
    unit = EcucContainerDef(short_name="Unit", definition_ref=ref)
    kind = EcucParameterType.ENUMERATION if expr else EcucParameterType.INTEGER
    param = EcucParameterDef(short_name=parameter, definition_ref=f"{ref}/{parameter}", param_type=kind)
    param.range_expr = expr
    unit.add_parameter(param)
    definition.add_container(unit)
    config = EcucModuleConfiguration(short_name=module, definition_ref=base)
    instance = EcucContainerValue(short_name="Unit0", definition_ref=ref)
    instance.set_parameter_value(parameter, value, param.definition_ref)
    config.add_container(instance)
    project.module_managers[module] = SimpleNamespace(module_def=definition, configuration=config)
    return instance, unit


def test_validate_reports_one_warning_per_missing_key_and_clears_on_switch():
    project, chip = project_with_chip()
    instance, unit = add_value(project, "Adc", "Id", "A", "ecu:list('Adc.HwUnitId')")
    instance.add_multi_parameter_value("Id", "B", "Id", 0)
    unit.upper_multiplicity_expr = "num:i(count(ecu:list('Adc.HwUnitId')))"
    add_value(project, "Other", "OtherId", "A", "ecu:list('ADC.HWUNITID')")
    win = Mock(current_project=project)
    controller = ValidationController(win)
    project.load_ecu_resources()
    controller.validate_configuration()
    messages = win.problems_view.set_messages.call_args.args[0]
    warnings = [m for m in messages if m.rule_name == "ChipResource"]
    assert len(warnings) == 1
    warning = warnings[0]
    assert warning.severity.value == "warning"
    assert "Small" in warning.message and "Adc.HwUnitId" in warning.message
    assert "3 configured" in warning.message
    assert warning.container_path == "/Adc/Unit0" and warning.parameter_name == "Id"
    assert "Warning" in win.validation_status_label.setText.call_args.args[0]
    project.chip_database.register_chip(ChipDefinition("Full", ecu_resources={"Adc": {"HwUnitId": ["A", "B"]}}))
    project.selected_chip = "Full"
    project.load_ecu_resources()
    controller.validate_configuration()
    assert not win.problems_view.set_messages.call_args.args[0]


def test_sparse_pins_and_selector_mismatch_are_errors_without_rewriting_values():
    project, chip = project_with_chip()
    chip.ports = {"P10": [PortPinDef("P10_13", "P10", 13)]}
    chip.selectors = {"Port.Device": "Small"}
    instance, _ = add_value(project, "Port", "PortPinId", 172)
    config = project.module_managers["Port"].configuration
    config.set_parameter_value("Device", "Old", "Device")
    result = validate_project_chip(project)
    assert {m.parameter_name for m in result.errors} == {"Device", "PortPinId"}
    assert config.parameter_values["Device"].value == "Old"
    instance.set_parameter_value("PortPinId", 173, "PortPinId")
    config.set_parameter_value("Device", "Small", "Device")
    assert not validate_project_chip(project).messages


def test_missing_upper_bound_and_explicit_zero_are_distinct():
    project, _ = project_with_chip()
    _, unit = add_value(project, "Dma", "Index", 0)
    unit.upper_multiplicity_expr = "ecu:get('Dma.ChannelCount')"
    assert len(validate_project_chip(project).warnings) == 1
    project.ecu_resources = {"Dma.ChannelCount": 0}
    assert len(validate_project_chip(project).errors) == 1
    project.selected_chip = None
    assert not validate_project_chip(project).messages


def test_explicit_peripherals_checked_only_when_ecu_range_unavailable():
    project, chip = project_with_chip()
    instance, _ = add_value(project, "Adc", "Id", "ADC1", "ecu:list('Adc.HwUnitId')")
    chip.adc_resources = [AdcResourceDef("ADC0", 0, 4)]
    error, = validate_project_chip(project).errors
    assert error.rule_name == "ChipPeripheral" and "ADC1" in error.message
    instance.set_parameter_value("Id", "ADC0", "Id")
    assert not validate_project_chip(project).messages
    project.ecu_resources = {"adc.hwunitid": "ADC1, ADC0"}
    instance.set_parameter_value("Id", "ADC1", "Id")
    assert not validate_project_chip(project).messages


def test_dio_local_channel_and_global_id_follow_effective_pin_resources():
    project, chip = project_with_chip()
    chip.ports = {"P10": [PortPinDef("P10_12", "P10", 12)]}
    project.ecu_resources = {"Port.AvailablePortsID": "_10_", "Port.Port10_AvailablePins": "_13_"}
    instance, _ = add_value(project, "Dio", "DioChannelId", 13)
    parent = EcucContainerValue(short_name="DioPort", definition_ref="DioPort")
    parent.set_parameter_value("DioPortId", 10, "DioPortId")
    instance.parent = parent
    assert not validate_project_chip(project).messages
    instance.set_parameter_value("DioChannelId", 172, "DioChannelId")
    assert validate_project_chip(project).errors[0].rule_name == "ChipPin"
    instance.set_parameter_value("DioChannelId", 173, "DioChannelId")
    assert not validate_project_chip(project).messages


def test_empty_pin_data_and_missing_selector_warn_instead_of_guessing():
    project, _ = project_with_chip()
    add_value(project, "Port", "PortPinId", 13)
    add_value(project, "Resource", "ResourceSubderivative", "Old")
    result = validate_project_chip(project)
    assert not result.errors
    assert {m.rule_name for m in result.warnings} == {"ChipSelector", "ChipResource"}
