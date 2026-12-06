"""Tests for P0 DaVinci UI upgrades: inline incoming refs, bottom docks, radix toggle, and nav history."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QMessageBox, QSpinBox

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
    EcucReferenceValue,
    ResolutionError,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.ui.controllers.navigation_controller import NavigationController
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.widgets.console_log_view import ConsoleLogView
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel
from autosar_configurator.ui.widgets.unresolved_references_view import UnresolvedReferencesView


def _make_panel_with_incoming_refs():
    target_def = EcucContainerDef(
        short_name="McuClockReferencePoint",
        definition_ref="/V/Mcu/McuModuleConfiguration/McuClockSettingConfig/McuClockReferencePoint",
    )
    target_def.add_parameter(
        EcucParameterDef(
            short_name="McuClockReferencePointFrequency",
            param_type=EcucParameterType.INTEGER,
            definition_ref=target_def.definition_ref + "/McuClockReferencePointFrequency",
            min_value=0,
            max_value=200000000,
        )
    )
    mcu_mod = EcucModuleDef(short_name="Mcu", definition_ref="/V/Mcu")
    mcu_mod.add_container(target_def)
    mcu_cfg = EcucModuleConfiguration(short_name="Mcu", definition_ref="/V/Mcu")
    target_inst = EcucContainerValue(
        short_name="McuClockRef_0",
        definition_ref=target_def.definition_ref,
        module_name="Mcu",
    )
    target_inst.set_parameter_value(
        "McuClockReferencePointFrequency",
        80000000,
        target_def.definition_ref + "/McuClockReferencePointFrequency",
    )
    mcu_cfg.add_container(target_inst)

    can_def = EcucContainerDef(
        short_name="CanController",
        definition_ref="/V/Can/CanConfigSet/CanController",
    )
    can_def.add_reference(
        EcucReferenceDef(
            short_name="CanCpuClockRef",
            definition_ref=can_def.definition_ref + "/CanCpuClockRef",
            destination_ref=target_def.definition_ref,
        )
    )
    can_mod = EcucModuleDef(short_name="Can", definition_ref="/V/Can")
    can_mod.add_container(can_def)
    can_cfg = EcucModuleConfiguration(short_name="Can", definition_ref="/V/Can")
    can_inst = EcucContainerValue(
        short_name="CanController_0",
        definition_ref=can_def.definition_ref,
        module_name="Can",
    )
    ref_val = EcucReferenceValue(
        definition_ref=can_def.definition_ref + "/CanCpuClockRef",
        value_ref=target_inst.get_path(),
    )
    ref_val.target = target_inst
    can_inst.reference_values["CanCpuClockRef"] = ref_val
    can_cfg.add_container(can_inst)
    target_inst.referenced_by.append(ref_val)

    mcu_mgr = ConfigurationManager(mcu_mod)
    mcu_mgr.configuration = mcu_cfg
    can_mgr = ConfigurationManager(can_mod)
    can_mgr.configuration = can_cfg
    project = SimpleNamespace(
        module_managers={"Mcu": mcu_mgr, "Can": can_mgr},
        active_variant="Default",
        get_instance_by_path=lambda p: target_inst if p == target_inst.get_path() else None,
    )
    return project, mcu_mgr, target_inst, target_def, can_inst, can_mgr, can_def


def test_inline_incoming_references_display_and_jump(qtbot):
    project, mcu_mgr, target_inst, target_def, can_inst, can_mgr, can_def = _make_panel_with_incoming_refs()
    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.show()

    panel.show_instance(target_inst, target_def, mcu_mgr, project)
    assert not panel.incoming_refs_group.isHidden()
    assert "Incoming References (1)" in panel.incoming_refs_group.title()
    assert panel.incoming_refs_table.rowCount() == 1
    assert panel.incoming_refs_table.item(0, 0).text() == can_inst.get_path()
    assert panel.incoming_refs_table.item(0, 1).text() == "CanCpuClockRef"
    assert panel.incoming_refs_table.item(0, 2).text() == "Can"

    jumped = []
    panel.reference_jump_requested.connect(jumped.append)
    panel._on_incoming_ref_double_clicked(0, 0)
    assert jumped == [can_inst.get_path()]

    # Instance with no incoming references hides the group
    panel.show_instance(can_inst, can_def, can_mgr, project)
    assert panel.incoming_refs_group.isHidden()


def test_radix_mode_toggles_integer_editor_display(qtbot):
    param_dec = EcucParameterDef(
        short_name="DecParam",
        param_type=EcucParameterType.INTEGER,
        definition_ref="/V/M/C/DecParam",
        min_value=0,
        max_value=65535,
    )
    param_hex = EcucParameterDef(
        short_name="HexParam",
        param_type=EcucParameterType.INTEGER,
        definition_ref="/V/M/C/HexParam",
        min_value=0,
        max_value=65535,
        display_format="HEX",
    )
    c_def = EcucContainerDef(short_name="C", definition_ref="/V/M/C")
    c_def.add_parameter(param_dec)
    c_def.add_parameter(param_hex)
    m_def = EcucModuleDef(short_name="M", definition_ref="/V/M")
    m_def.add_container(c_def)
    cfg = EcucModuleConfiguration(short_name="M", definition_ref="/V/M")
    inst = EcucContainerValue(short_name="C_0", definition_ref=c_def.definition_ref, module_name="M")
    inst.set_parameter_value("DecParam", 255, param_dec.definition_ref)
    inst.set_parameter_value("HexParam", 255, param_hex.definition_ref)
    cfg.add_container(inst)
    mgr = ConfigurationManager(m_def)
    mgr.configuration = cfg

    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.show_instance(inst, c_def, mgr, None)

    def _find_spinbox_for_param(name):
        for row in range(panel.params_table.rowCount()):
            item = panel.params_table.item(row, 0)
            if item and name in item.text():
                w = panel.params_table.cellWidget(row, 1)
                if isinstance(w, QSpinBox):
                    return w
        return None

    # AUTO preserves per-param display_format
    assert _find_spinbox_for_param("DecParam").displayIntegerBase() == 10
    assert _find_spinbox_for_param("HexParam").displayIntegerBase() == 16

    # HEX forces both to hex
    panel.set_radix_mode("HEX")
    assert _find_spinbox_for_param("DecParam").displayIntegerBase() == 16
    assert _find_spinbox_for_param("HexParam").displayIntegerBase() == 16

    # DEC forces both to decimal
    panel.set_radix_mode("DEC")
    assert _find_spinbox_for_param("DecParam").displayIntegerBase() == 10
    assert _find_spinbox_for_param("HexParam").displayIntegerBase() == 10


def test_console_log_and_unresolved_references_views(qtbot):
    console = ConsoleLogView()
    qtbot.addWidget(console)
    console.append_log("INFO", "Project", "Loaded project")
    console.append_log("ERROR", "Validation", "Broken ref")
    assert console.log_tree.topLevelItemCount() == 2

    console.level_combo.setCurrentText("ERROR")
    assert console.log_tree.topLevelItemCount() == 1
    console.level_combo.setCurrentText("All")
    console.filter_input.setText("Loaded")
    assert console.log_tree.topLevelItemCount() == 1
    console.clear_logs()
    assert console.log_tree.topLevelItemCount() == 0

    # Unresolved references view
    cfg = EcucModuleConfiguration(short_name="Can", definition_ref="/V/Can")
    c = EcucContainerValue(short_name="CanCtrl_0", definition_ref="/V/Can/CanCtrl", module_name="Can")
    broken_ref = EcucReferenceValue(definition_ref="/V/Can/CanCtrl/ClockRef", value_ref="/Mcu/MissingClk")
    broken_ref.resolution_error = ResolutionError(
        ResolutionError.PATH_NOT_FOUND,
        "/Mcu/MissingClk",
    )
    foreign_ref = EcucReferenceValue(
        definition_ref="/V/Can/CanCtrl/SysRef",
        value_ref="/System/Signal_1",
        dest_type="ECUC-FOREIGN-REFERENCE-DEF",
    )
    empty_ref = EcucReferenceValue(definition_ref="/V/Can/CanCtrl/OptRef", value_ref="")
    c.reference_values["ClockRef"] = broken_ref
    c.reference_values["SysRef"] = foreign_ref
    c.reference_values["OptRef"] = empty_ref
    cfg.add_container(c)
    mod_def = EcucModuleDef(short_name="Can", definition_ref="/V/Can")
    mgr = ConfigurationManager(mod_def)
    mgr.configuration = cfg
    project = SimpleNamespace(module_managers={"Can": mgr}, get_instance_by_path=lambda _p: None)

    view = UnresolvedReferencesView()
    qtbot.addWidget(view)
    count = view.refresh_from_project(project)
    assert count == 1
    assert view.tree.topLevelItemCount() == 1
    requested = []
    view.item_requested.connect(lambda p, r: requested.append((p, r)))
    view._on_item_double_clicked(view.tree.topLevelItem(0), 0)
    assert requested == [(c.get_path(), "ClockRef")]


def test_navigation_history_back_forward_and_last_edit():
    win = MagicMock()
    ctrl = NavigationController(win)

    ctrl.record_visit("/Can/C0")
    ctrl.record_visit("/Can/C0")  # deduplicated
    ctrl.record_visit("/Can/C1")
    ctrl.record_visit("/Mcu/M0")

    assert ctrl.navigate_back() is True
    win.tree_view.select_item_by_path.assert_called_with("/Can/C1")
    assert ctrl.navigate_back() is True
    win.tree_view.select_item_by_path.assert_called_with("/Can/C0")
    assert ctrl.navigate_back() is False

    assert ctrl.navigate_forward() is True
    win.tree_view.select_item_by_path.assert_called_with("/Can/C1")

    ctrl.record_edit("/Mcu/M0")
    assert ctrl.navigate_last_edit() is True
    win.tree_view.select_item_by_path.assert_called_with("/Mcu/M0")


def test_main_window_p0_docks_badges_and_radix_button(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "p0_settings.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )

    win = DaVinciMainWindow()
    qtbot.addWidget(win)

    # Bottom docks exist and are registered in View menu
    assert hasattr(win, "problems_dock")
    assert hasattr(win, "unresolved_refs_dock")
    assert hasattr(win, "console_dock")
    view_texts = [a.text() for a in win.view_menu.actions()]
    assert "Problems" in view_texts
    assert "Unresolved References" in view_texts
    assert "Workflow Log" in view_texts

    # Validation badge updates Problems dock title
    win.update_validation_badge(3, 2)
    assert win.problems_dock.windowTitle() == "Problems (3E / 2W)"
    win.update_validation_badge(0, 0)
    assert win.problems_dock.windowTitle() == "Problems (0)"

    # Workflow log writes into console_view
    win.log_workflow("Test", "Hello workflow", level="SUCCESS")
    assert win.console_view.log_tree.topLevelItemCount() == 1

    # Radix button cycles AUTO -> HEX -> DEC -> AUTO
    assert win.radix_toggle_btn.text() == "Radix: Auto"
    win.radix_toggle_btn.click()
    assert win.radix_toggle_btn.text() == "0x HEX"
    assert win.config_panel.radix_mode() == "HEX"
    win.radix_toggle_btn.click()
    assert win.radix_toggle_btn.text() == "10 DEC"
    assert win.config_panel.radix_mode() == "DEC"
    win.radix_toggle_btn.click()
    assert win.radix_toggle_btn.text() == "Radix: Auto"
    assert win.config_panel.radix_mode() == "AUTO"
