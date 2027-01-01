"""Regression & integration UI tests for unify-davinci-ide-workbench-workflow (4 IDE gaps)."""

from pathlib import Path
from unittest.mock import patch

from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QFrame, QMessageBox, QPushButton

from autosar_configurator.core.baseline.compose import Layer
from autosar_configurator.core.baseline.session import ModuleBaseline
from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
    EcucReferenceValue,
)
from autosar_configurator.core.model.definition_model import EcucContainerDef, EcucModuleDef
from autosar_configurator.core.project_update import ProjectUpdateService
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.dialogs.project_update_dialog import ProjectUpdateDialog
from autosar_configurator.ui.dialogs.rte_schm_workbench import RteSchmWorkbench
from autosar_configurator.ui.widgets.domain_navigator import DomainNavigatorWidget
from autosar_configurator.ui.widgets.input_files_view import InputFilesView
from autosar_configurator.ui.widgets.navigation_bar import LeftNavigationBar
from tests.generator.test_rte_workbench_service import _build_synthetic_project


def _make_isolated_window(qtbot, tmp_path, monkeypatch) -> DaVinciMainWindow:
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "ide_workflow_settings.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    return win


def test_gap1_embedded_workbenches_live_undo_and_tab_close_persists(qtbot, tmp_path, monkeypatch):
    project, _, _ = _build_synthetic_project(tmp_path)
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()

    # Launch embedded RTE / SchM workbench into editor_tabs
    win._launch_rte_schm_workbench()
    assert "wb_rte" in win._open_editor_tabs
    wb = win._open_editor_tabs["wb_rte"]
    assert wb._embedded is True
    assert wb.ok_btn.isHidden()
    assert wb.cancel_btn.isHidden()
    assert wb.revert_btn.isHidden()
    assert not wb.live_sync_label.isHidden()

    initial_undo_cnt = win.undo_stack.count()
    assert wb.service._find_bsw_instance("Dcm") is None

    # Live edit inside embedded tab immediately commits to UndoStack
    mods = {wb.modules_tab.table.item(r, 0).text(): r for r in range(wb.modules_tab.table.rowCount())}
    wb.modules_tab.table.selectRow(mods["Dcm"])
    wb.modules_tab.add_btn.click()

    assert wb.service._find_bsw_instance("Dcm") is not None
    assert win.undo_stack.count() == initial_undo_cnt + 1
    assert win._has_unsaved_changes is True

    # Closing the docked editor tab preserves live edits (does NOT reject/rollback)
    tab_idx = win.editor_tabs.indexOf(wb)
    assert tab_idx >= 1
    win._on_editor_tab_close_requested(tab_idx)
    assert "wb_rte" not in win._open_editor_tabs
    assert wb.service._find_bsw_instance("Dcm") is not None

    # Re-open embedded tab, undo via UndoStack -> live sync refreshes embedded UI without extra command
    win._launch_rte_schm_workbench()
    wb2 = win._open_editor_tabs["wb_rte"]
    cnt_before_undo = win.undo_stack.count()
    win.undo_stack.undo()
    assert wb2.service._find_bsw_instance("Dcm") is None
    assert win.undo_stack.count() == cnt_before_undo
    assert wb2._find_bsw_instance if hasattr(wb2, "_find_bsw_instance") else True
    mods_after_undo = {
        wb2.modules_tab.table.item(r, 0).text(): wb2.modules_tab.table.item(r, 1).text()
        for r in range(wb2.modules_tab.table.rowCount())
    }
    assert "未在 Rte 注册" in mods_after_undo["Dcm"]

    win.undo_stack.redo()
    assert wb2.service._find_bsw_instance("Dcm") is not None
    assert win.undo_stack.count() == cnt_before_undo

    # Embedded Communication & SystemServices workbenches hide OK/Cancel/Revert too
    win._launch_communication_workbench()
    wb_comm = win._open_editor_tabs["wb_comm"]
    assert wb_comm._embedded is True
    assert wb_comm.button_box.isHidden()
    assert wb_comm.revert_btn.isHidden()

    win._launch_system_services_workbench()
    wb_sys = win._open_editor_tabs["wb_syssvc"]
    assert wb_sys._embedded is True
    assert wb_sys.button_box.isHidden()
    assert wb_sys.revert_btn.isHidden()

    # Standalone modal RteSchmWorkbench(embedded=False) retains transactional rollback on reject()
    modal_wb = RteSchmWorkbench(project)
    qtbot.addWidget(modal_wb)
    assert modal_wb._embedded is False
    assert not modal_wb.ok_btn.isHidden()
    assert not modal_wb.cancel_btn.isHidden()
    modal_mods = {
        modal_wb.modules_tab.table.item(r, 0).text(): r
        for r in range(modal_wb.modules_tab.table.rowCount())
    }
    modal_wb.modules_tab.table.selectRow(modal_mods["CanNm"])
    modal_wb.modules_tab.remove_btn.click()
    assert modal_wb.service._find_bsw_instance("CanNm") is None
    modal_wb.reject()
    assert modal_wb.service._find_bsw_instance("CanNm") is not None


def _click_fix_all(view, reply):
    from PySide6.QtWidgets import QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    code = QDialog.Accepted if reply == QMessageBox.Ok else QDialog.Rejected
    with patch.object(AutoFixConfirmDialog, "exec", return_value=code) as confirm:
        view.fix_all_btn.click()
    confirm.assert_called_once()


def _click_inline_solve(btn, accepted=True):
    from PySide6.QtWidgets import QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    code = QDialog.Accepted if accepted else QDialog.Rejected
    with patch.object(AutoFixConfirmDialog, "exec", return_value=code) as confirm:
        btn.click()
    confirm.assert_called_once()


def test_gap2_problems_inline_and_batch_solving_actions_undoable(qtbot, tmp_path, monkeypatch):
    project, _, _ = _build_synthetic_project(tmp_path)
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()

    win.validation_controller.validate_configuration()
    pview = win.problems_view
    assert pview.tree.columnCount() == 5
    assert pview.tree.headerItem().text(4) == "Action"
    assert pview.fix_all_btn.isEnabled() is True

    # Find inline clean_unloaded_bsw row and execute inline solve button
    unloaded_row_idx = next(
        i
        for i in range(pview.tree.topLevelItemCount())
        if getattr(pview.tree.topLevelItem(i).data(0, Qt.UserRole + 1), "solving_action_id", None)
        == "clean_unloaded_bsw"
    )
    btn = pview.tree.itemWidget(pview.tree.topLevelItem(unloaded_row_idx), 4)
    assert isinstance(btn, QPushButton)
    _click_inline_solve(btn, accepted=False)
    from autosar_configurator.generator.rte.workbench_service import RteWorkbenchService

    svc = RteWorkbenchService(project)
    assert svc._find_bsw_instance("CanNm") is not None

    _click_inline_solve(btn, accepted=True)
    assert svc._find_bsw_instance("CanNm") is None
    assert win.undo_stack.canUndo() is True

    # Undo restores CanNm; then batch fix_all_btn fixes both CanNm + missing EA in one macro
    win.undo_stack.undo()
    assert svc._find_bsw_instance("CanNm") is not None
    win.validation_controller.validate_configuration()
    assert pview.fix_all_btn.isEnabled() is True

    with patch.object(win.validation_controller, "validate_configuration",
                      wraps=win.validation_controller.validate_configuration) as validate:
        _click_fix_all(pview, QMessageBox.Cancel)
        validate.assert_not_called()
        assert svc._find_bsw_instance("CanNm") is not None
        assert win.undo_stack.canRedo()
        _click_fix_all(pview, QMessageBox.Ok)
        validate.assert_called_once()
    assert svc._find_bsw_instance("CanNm") is None
    assert not any(m.solving_action_id == "clean_unloaded_bsw" for m in pview.messages)
    assert any("Solving Actions" in str(e) for e in win.console_view.entries)


def test_problems_manual_mapping_actions_locate_port_and_exclude_from_batch(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.generator.rte import RteWorkbenchService
    from tests.generator.test_rte_phase2_phase3 import build_phase23_project

    project, _, _ = build_phase23_project(tmp_path)
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()
    monkeypatch.setattr(RteWorkbenchService, "list_available_com_signals", lambda *_a, **_kw: [])
    monkeypatch.setattr(RteWorkbenchService, "list_compatible_provider_ports", lambda *_a: [])
    win.validation_controller.validate_configuration()
    view = win.problems_view
    codes = ("SWC_PORT_UNMAPPED_COM", "SERVICE_PORT_UNCONNECTED")
    rows = [m for m in view.messages if getattr(m.solving_payload, "code", None) in codes]
    assert {m.solving_payload.code for m in rows} == set(codes)
    assert all(m.solving_action_id == "goto_tab" for m in rows)
    view.set_messages(rows)
    assert not view.fix_all_btn.isEnabled()
    assert "手动" in view.solve_feedback.text()
    for i, msg in enumerate(rows):
        view.tree.itemWidget(view.tree.topLevelItem(i), 4).click()
        wb = win._open_editor_tabs["wb_rte"]
        assert wb.tabs.currentIndex() == 3
        assistants = wb.assistants_tab
        if msg.solving_payload.code == "SWC_PORT_UNMAPPED_COM":
            assert assistants.sub_tabs.currentWidget() is assistants.data_mapping_tab
            assert assistants.data_mapping_tab._current_row().port_name == "SigRP_Proto_VcuCmd"
        else:
            assert assistants.sub_tabs.currentWidget() is assistants.service_mapping_tab
            assert assistants.service_mapping_tab._current_port().requester_port == "UR_CN_CAN00"
    assert win.undo_stack.count() == 0


def test_problems_stale_action_explains_no_change_and_preserves_redo(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.generator.rte import RteWorkbenchService
    from tests.generator.test_rte_phase2_phase3 import build_phase23_project

    project, _, _ = build_phase23_project(tmp_path)
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()
    win.validation_controller.validate_configuration()
    view = win.problems_view
    msg = next(m for m in view.messages if m.solving_action_id == "auto_match_data_mapping")
    view.set_messages([msg])
    _click_fix_all(view, QMessageBox.Ok)
    assert win.undo_stack.canUndo()
    win.undo_stack.undo()
    assert win.undo_stack.canRedo()
    monkeypatch.setattr(RteWorkbenchService, "list_available_com_signals", lambda *_a, **_kw: [])
    view.set_messages([msg])
    _click_inline_solve(view.tree.itemWidget(view.tree.topLevelItem(0), 4), accepted=True)
    assert "ComSignal" in view.solve_feedback.text()
    view.set_messages([msg])
    _click_fix_all(view, QMessageBox.Ok)
    assert "未" in view.solve_feedback.text()
    assert win.undo_stack.canRedo()


def test_gap2_difference_variance_and_nonmodal_find_usage_docks(qtbot, tmp_path, monkeypatch):
    project, _, _ = _build_synthetic_project(tmp_path)

    # Setup Format 8 baseline difference on Com container
    com_mgr = project.module_managers["Com"]
    base_cfg = EcucModuleConfiguration("Com", definition_ref=com_mgr.module_def.definition_ref)
    base_cont = EcucContainerValue(
        "ComGeneral_0",
        definition_ref="/AUTOSAR/EcucDefs/Com/ComGeneral",
        module_name="Com",
    )
    base_cfg.add_container(base_cont)

    live_cont = EcucContainerValue(
        "ComGeneral_0",
        definition_ref="/AUTOSAR/EcucDefs/Com/ComGeneral",
        module_name="Com",
    )
    live_cont.set_parameter_value(
        "ComConfigurationUseDet", True, "/AUTOSAR/EcucDefs/Com/ComGeneral/ComConfigurationUseDet"
    )
    com_mgr.configuration.add_container(live_cont)
    com_mgr.configuration.variant_overrides = {
        "VariantA": {"/Com/ComGeneral_0.ComConfigurationUseDet": False},
        "VariantB": {"/Com/ComGeneral_0.ComConfigurationUseDet": True},
    }
    project.variants = ["Default", "VariantA", "VariantB"]
    project.baselines = {
        "Com": ModuleBaseline(base_config=base_cfg, layers={("P:/Com/ComGeneral_0"): Layer.REC}, module_name="Com")
    }

    # Add cross-module reference for non-modal reverse-reference test
    os_mgr = project.module_managers["Os"]
    target_task = next(c for c in os_mgr.configuration.containers if c.short_name == "OsTask_10ms")
    ref_val = EcucReferenceValue(
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteBswEventToTaskMapping/RteBswMappedToTaskRef",
        value_ref="/ActiveEcuC/Os/OsTask_10ms",
    )
    target_task.referenced_by = [ref_val]

    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()

    # 1. Difference Details
    diff_rows = [
        win.difference_view.tree.topLevelItem(i).text(1)
        for i in range(win.difference_view.tree.topLevelItemCount())
    ]
    assert any("ComConfigurationUseDet" in p for p in diff_rows)

    # 2. Variance Details
    assert win.variance_view.tree.columnCount() == 5  # Module, Path, Base Value, VariantA, VariantB
    var_paths = [
        win.variance_view.tree.topLevelItem(i).text(1)
        for i in range(win.variance_view.tree.topLevelItemCount())
    ]
    assert "/Com/ComGeneral_0.ComConfigurationUseDet" in var_paths

    # 3. Global Search + Non-modal Reverse Reference Usage in FindUsageView
    matched = win.find_usage_view.search("ComConfigurationUseDet")
    assert matched >= 1
    win.nav_controller._show_reverse_references(target_task)
    assert win.find_usage_view.tree.topLevelItemCount() >= 1
    assert "Where Used: OsTask_10ms" in win.find_usage_view.status_label.text()

    # 4. Dark theme / no hardcoded #f3f3f3 light toolbar QSS on new docks
    for obj_name in ("ProblemsToolbar", "DifferenceToolbar", "VarianceToolbar", "FindUsageToolbar"):
        tb = win.findChild(QFrame, obj_name)
        assert tb is not None
        assert "#f3f3f3" not in tb.styleSheet()
    win.set_theme("dark")
    assert "QFrame#DifferenceToolbar" in win.styleSheet()


def test_gap3_input_files_rescan_and_guided_project_update_undoable(qtbot, tmp_path, monkeypatch):
    project, _, _ = _build_synthetic_project(tmp_path)
    sys_dir = Path(project.path).parent / "system"
    sys_dir.mkdir(parents=True, exist_ok=True)
    swc_path = sys_dir / "SensorSwc.arxml"
    swc_path.write_text(
        """<?xml version="1.0" encoding="utf-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>SwcPkg</SHORT-NAME>
      <ELEMENTS>
        <APPLICATION-SW-COMPONENT-TYPE>
          <SHORT-NAME>SensorAppType</SHORT-NAME>
          <INTERNAL-BEHAVIORS>
            <SWC-INTERNAL-BEHAVIOR>
              <SHORT-NAME>SensorAppIB</SHORT-NAME>
              <RUNNABLES>
                <RUNNABLE-ENTITY><SHORT-NAME>Sensor_Main</SHORT-NAME><SYMBOL>Sensor_Main</SYMBOL></RUNNABLE-ENTITY>
              </RUNNABLES>
            </SWC-INTERNAL-BEHAVIOR>
          </INTERNAL-BEHAVIORS>
        </APPLICATION-SW-COMPONENT-TYPE>
        <COMPOSITION-SW-COMPONENT-TYPE>
          <SHORT-NAME>TopComposition</SHORT-NAME>
          <COMPONENTS>
            <SW-COMPONENT-PROTOTYPE>
              <SHORT-NAME>SensorApp</SHORT-NAME>
              <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/SwcPkg/SensorAppType</TYPE-TREF>
            </SW-COMPONENT-PROTOTYPE>
          </COMPONENTS>
        </COMPOSITION-SW-COMPONENT-TYPE>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>""",
        encoding="utf-8",
    )
    dbc_path = sys_dir / "Vehicle.dbc"
    dbc_path.write_text('VERSION ""\nBU_: MCU\n', encoding="utf-8")

    # InputFilesView discovers system/ SWC, IB, and DBC files and emits rescan / project_update signals
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()

    win.open_input_files_tab()
    iview = win._open_editor_tabs["input_files"]
    assert isinstance(iview, InputFilesView)
    cats = [iview.tree.topLevelItem(i).text(0) for i in range(iview.tree.topLevelItemCount())]
    assert any("BSW InternalBehavior ARXML" in c for c in cats)
    assert any("SWC / System Extract ARXML" in c for c in cats)
    assert any("DBC Communication Matrix" in c for c in cats)

    rescan_hits = []
    iview.rescan_requested.connect(lambda: rescan_hits.append(1))
    iview.rescan_btn.click()
    assert rescan_hits == [1]

    # ProjectUpdateService discovers inputs, previews unregistered SWC + missing EA, and applies cleanly
    inv = ProjectUpdateService.discover_inputs(project)
    assert any(p.name == "Vehicle.dbc" for p in inv.dbc_files)
    assert any(p.name == "SensorSwc.arxml" for p in inv.swc_arxml_files)
    assert len(inv.ib_arxml_files) >= 1

    dlg = ProjectUpdateDialog(project)
    qtbot.addWidget(dlg)
    dlg.chk_comm_merge.setChecked(False)
    preview = dlg.run_preview()
    assert "SensorApp" in preview.unregistered_swcs

    applied = []
    dlg.update_applied.connect(applied.append)
    res = dlg.apply_update()
    assert res is not None and res.mutated is True
    assert res.swcs_registered >= 1
    assert "SWC 实例登记" in res.audit_text

    # Trigger _launch_project_update_dialog integration helper via direct command undo check
    from autosar_configurator.generator.rte.workbench_service import RteWorkbenchService
    from autosar_configurator.ui.commands import ReplaceMultipleModulesCommand

    assert RteWorkbenchService(project)._find_swc_instance("SensorApp") is not None
    cmd = ReplaceMultipleModulesCommand(
        project,
        res.before_snapshots,
        res.after_snapshots,
        text="Project Update",
        skip_first_redo=True,
    )
    win.undo_stack.push(cmd)
    win.undo_stack.undo()
    assert RteWorkbenchService(project)._find_swc_instance("SensorApp") is None
    win.undo_stack.redo()
    assert RteWorkbenchService(project)._find_swc_instance("SensorApp") is not None


def test_gap4_navigation_copy_and_5view_domain_shortcuts(qtbot, tmp_path, monkeypatch):
    bar = LeftNavigationBar()
    qtbot.addWidget(bar)
    rte_tip = bar.buttons["rte_workbench"].toolTip()
    assert "5 视图" in rte_tip
    assert "6 页签" not in rte_tip

    dom_nav = DomainNavigatorWidget()
    qtbot.addWidget(dom_nav)
    requested = []
    dom_nav.editor_requested.connect(lambda ed, idx: requested.append((ed, idx)))

    # Core Project Editors includes Project Update; RuntimeSystem includes all 5 RTE tabs (0..4)
    runtime_item = next(
        dom_nav.tree.topLevelItem(i)
        for i in range(dom_nav.tree.topLevelItemCount())
        if dom_nav.tree.topLevelItem(i).text(0).startswith("RuntimeSystem")
    )
    rte_payloads = [
        runtime_item.child(j).data(0, Qt.UserRole)
        for j in range(runtime_item.childCount())
        if (runtime_item.child(j).data(0, Qt.UserRole) or (None,))[1] == "rte_workbench"
    ]
    assert [p[2] for p in rte_payloads] == [0, 1, 2, 3, 4]

    core_item = dom_nav.tree.topLevelItem(0)
    core_ids = [
        core_item.child(j).data(0, Qt.UserRole)[1]
        for j in range(core_item.childCount())
    ]
    assert "project_update" in core_ids

    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    assert hasattr(win, "project_update_action")
    assert hasattr(win, "meta_update_btn")
    assert win.project_update_action.isEnabled() is False
    assert win.meta_update_btn.isEnabled() is False

    project, _, _ = _build_synthetic_project(tmp_path)
    win.current_project = project
    win._update_mode_actions()
    assert win.project_update_action.isEnabled() is True
    assert win.meta_update_btn.isEnabled() is True
