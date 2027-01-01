"""Qt UI tests for the 5-tab SystemServicesWorkbench and DaVinciMainWindow integration."""

from unittest.mock import patch

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QComboBox, QDialog, QLineEdit, QMessageBox

from autosar_configurator.core.services import SystemServicesWorkbenchService
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.ui.commands import ReplaceMultipleModulesCommand
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.dialogs.system_services_workbench import SystemServicesWorkbench
from tests.core.test_system_services_service import build_synthetic_services_project
from tests.ui.test_rte_schm_workbench import _build_project_without_rte


def test_system_services_workbench_five_tabs_edits_and_revert(qtbot, tmp_path):
    project, _ = build_synthetic_services_project(tmp_path)
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.tabs.count() == 5
    assert wb.ecum_tab.init_table.rowCount() == 3
    assert wb.bswm_tab.rules_table.rowCount() == 1
    assert wb.os_tab.cores_table.rowCount() == 2
    assert wb.diag_tab.diag_channels_table.rowCount() == 2
    assert wb.det_cdd_tab.cdd_table.rowCount() >= 2
    assert wb.health_ok_label.isVisible() is True

    # Tab 1: reorder EcuMDriverInitListOne
    wb.select_tab(0)
    custom_row = next(
        r for r in range(wb.ecum_tab.init_table.rowCount())
        if wb.ecum_tab.init_table.item(r, 2).text() == "Custom_Code"
    )
    wb.ecum_tab.init_table.selectRow(custom_row)
    wb.ecum_tab.btn_move_up.click()
    assert wb.has_edits is True
    assert wb.revert_btn.isEnabled() is True

    # Tab 2: edit BswM Rule
    wb.select_tab(1)
    wb.bswm_tab.rules_table.selectRow(0)
    wb.bswm_tab.rule_init_combo.setCurrentText("BSWM_TRUE")
    wb.bswm_tab.rule_apply_btn.click()
    assert wb.service.list_bswm_rules()[0].init_state == "BSWM_TRUE"

    # Tab 3: edit Os Task stack & priority
    wb.select_tab(2)
    t_row = next(
        r for r in range(wb.os_tab.tasks_table.rowCount())
        if wb.os_tab.tasks_table.item(r, 0).text() == "OsTask_10ms_Core0"
    )
    wb.os_tab.tasks_table.selectRow(t_row)
    wb.os_tab.task_stack_spin.setValue(4096)
    wb.os_tab.btn_task_apply.click()
    assert next(t for t in wb.service.list_os_tasks() if t.short_name == "OsTask_10ms_Core0").stack_size == 4096

    # Tab 4: tune CanTp BS & DcmBufferSize
    wb.select_tab(3)
    rx_row = next(
        r for r in range(wb.diag_tab.diag_channels_table.rowCount())
        if wb.diag_tab.diag_channels_table.item(r, 1).text() == "RX"
    )
    wb.diag_tab.diag_channels_table.selectRow(rx_row)
    wb.diag_tab.cantp_bs_spin.setValue(32)
    wb.diag_tab.dcm_buf_spin.setValue(512)
    wb.diag_tab.btn_diag_apply.click()
    rx_ch = next(c for c in wb.service.list_diag_channels() if c.direction == "RX")
    assert rx_ch.bs == 32 and rx_ch.buffer_size == 512

    # Tab 5: batch toggle DET + register CddMotor into EcuM
    wb.select_tab(4)
    wb.det_cdd_tab.btn_det_all_on.click()
    assert all(f.enabled for f in wb.service.list_module_det_flags())
    cdd_row = next(
        r for r in range(wb.det_cdd_tab.cdd_table.rowCount())
        if wb.det_cdd_tab.cdd_table.item(r, 0).text() == "CddMotor"
    )
    wb.det_cdd_tab.cdd_table.selectRow(cdd_row)
    QTimer.singleShot(0, lambda: QApplication.activeModalWidget().reject())
    wb.det_cdd_tab.btn_reg_ecum.click()
    assert not any(x.module_id == "CddMotor" for x in wb.service.list_ecum_init_items())

    def configure_init():
        dialog = QApplication.activeModalWidget()
        assert isinstance(dialog, QDialog)
        stage = dialog.findChild(QComboBox)
        assert stage.currentText() == "EcuMDriverInitListOne"
        name, module, function, header = dialog.findChildren(QLineEdit)
        assert module.isReadOnly() and module.text() == "CddMotor"
        assert name.text() == function.text() == "CddMotor_Init"
        assert header.text() == "CddMotor.h"
        stage.setCurrentText("EcuMDriverInitListTwo")
        name.setText("MotorStart")
        function.setText("Motor_Boot")
        header.setText("Motor.h")
        dialog.accept()

    QTimer.singleShot(0, configure_init)
    wb.det_cdd_tab.btn_reg_ecum.click()
    item = next(x for x in wb.service.list_ecum_init_items() if x.module_id == "CddMotor")
    assert item.list_name == "EcuMDriverInitListTwo"
    assert (item.short_name, item.service_name, item.header_file) == ("MotorStart", "Motor_Boot", "Motor.h")

    # Revert restores initial snapshot cleanly
    wb.revert_btn.click()
    assert wb.has_edits is False
    assert wb.service.list_bswm_rules()[0].init_state == "BSWM_FALSE"
    assert next(t for t in wb.service.list_os_tasks() if t.short_name == "OsTask_10ms_Core0").stack_size == 1024
    assert next(c for c in wb.service.list_diag_channels() if c.direction == "RX").bs == 8


def test_main_window_launch_cancel_undo_redo_and_problems_routing(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _ = build_synthetic_services_project(tmp_path)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    assert win.system_services_workbench_action.isEnabled() is True
    assert win.nav_bar.buttons["system_services"].isEnabled() is True
    assert win.home_dashboard.tool_sys_btn.isEnabled() is True

    # Cancel restores snapshot cleanly
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.service.update_os_task("OsTask_10ms_Core0", priority=88)
    wb.has_edits = True
    wb.reject()
    assert next(t for t in SystemServicesWorkbenchService(project).list_os_tasks() if t.short_name == "OsTask_10ms_Core0").priority == 40

    # Accept pushes single ReplaceMultipleModulesCommand onto undo_stack
    def _accept_with_edits(self_dlg):
        self_dlg.service.update_os_task("OsTask_10ms_Core0", priority=75)
        self_dlg.service.update_cantp_nsdu("CanTpRxNSdu_Phys", bs=24)
        self_dlg.has_edits = True
        return 1

    with monkeypatch.context() as mp:
        mp.setattr(SystemServicesWorkbench, "exec", _accept_with_edits)
        win.home_dashboard.tool_sys_btn.click()

    assert win.undo_stack.count() == 1
    assert isinstance(win.undo_stack.command(0), ReplaceMultipleModulesCommand)
    svc = SystemServicesWorkbenchService(project)
    assert next(t for t in svc.list_os_tasks() if t.short_name == "OsTask_10ms_Core0").priority == 75
    assert next(c for c in svc.list_diag_channels() if c.direction == "RX").bs == 24

    win.undo_stack.undo()
    assert next(t for t in svc.list_os_tasks() if t.short_name == "OsTask_10ms_Core0").priority == 40
    assert next(c for c in svc.list_diag_channels() if c.direction == "RX").bs == 8

    win.undo_stack.redo()
    assert next(t for t in svc.list_os_tasks() if t.short_name == "OsTask_10ms_Core0").priority == 75

    # ProblemsView SystemServicesRule routes straight to matching initial_tab
    msg = ValidationMessage(
        severity=ValidationSeverity.ERROR,
        message="BswM cycle",
        rule_name="SystemServicesRule",
        container_path="/BswM/BswMConfig/BswMArbitration/Rule_Run",
        details="workbench_tab=1; code=BSWM_CYCLE_DETECTED",
    )
    with patch.object(win, "_launch_system_services_workbench") as sys_launch:
        win.impact_problems_controller._on_problem_activated(msg)
        sys_launch.assert_called_once_with(initial_tab=1)

    # Empty project prompt Cancel does not open workbench
    empty_proj, _, _ = _build_project_without_rte(tmp_path)
    empty_proj.module_managers.clear()
    win.current_project = empty_proj
    win.tree_view.set_project(empty_proj)
    win._update_mode_actions()

    def _click_cancel():
        modal = QApplication.activeModalWidget()
        if isinstance(modal, QMessageBox):
            for btn in modal.buttons():
                if btn.text() == "取消":
                    btn.click()
                    return

    QTimer.singleShot(0, _click_cancel)
    with patch("autosar_configurator.ui.dialogs.system_services_workbench.SystemServicesWorkbench") as mock_cls:
        win.nav_bar.buttons["system_services"].click()
    assert not mock_cls.called


def test_det_tab_diagnostics_pill_and_revert_non_service_det(qtbot, tmp_path):
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    from autosar_configurator.core.model.definition_model import EcucModuleDef

    project, _ = build_synthetic_services_project(tmp_path)
    can_mgr = project.add_module(
        EcucModuleDef("Can", definition_ref="/MICROSAR/Can"),
        tmp_path / "Can.arxml",
    )
    can_gen = EcucContainerValue(short_name="CanGeneral", definition_ref="/MICROSAR/Can/CanGeneral")
    can_gen.set_parameter_value("CanDevErrorDetect", False, "/MICROSAR/Can/CanGeneral/CanDevErrorDetect")
    can_gen.parameter_values["CanDevErrorDetect"].dest_type = "ECUC-BOOLEAN-PARAM-DEF"
    can_mgr.configuration.add_container(can_gen)

    # Turn off global DetEnableDet while modules still have DevErrorDetect=True -> Tab 4 diagnostic
    svc = SystemServicesWorkbenchService(project)
    svc.update_det_general(enable_det=False)

    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.health_ok_label.isVisible() is False
    assert hasattr(wb, "btn_fix_det")
    assert wb.btn_fix_det.isVisible() is True
    wb.btn_fix_det.click()
    assert wb.tabs.currentIndex() == 4

    # Batch turn ON all module DET flags (including Can), then Revert -> Can reverts to False
    wb.det_cdd_tab.btn_det_all_on.click()
    assert project.module_managers["Can"].configuration.containers[0].parameter_values["CanDevErrorDetect"].value is True
    wb.revert_btn.click()
    assert project.module_managers["Can"].configuration.containers[0].parameter_values["CanDevErrorDetect"].value is False


def test_system_services_guide_dialog_adapts_to_active_tab(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.ui.dialogs.system_services_guide_content import (
        FULL_GUIDE_KEY,
        GUIDE_TOPICS,
        get_guide_topic,
        resolve_guide_key,
    )
    from autosar_configurator.ui.dialogs.system_services_workbench import SystemServicesGuideDialog

    # 1) All 5 workbench tabs resolve to 5 distinct progressive beginner topics
    keys = [resolve_guide_key(i) for i in range(5)]
    assert len(set(keys)) == 5
    assert len(GUIDE_TOPICS) == 5
    for k in keys:
        title, md = get_guide_topic(k)
        assert title.strip()
        assert md.strip()
        assert "先懂原理" in md
        assert "影响什么功能" in md
        assert "操作步骤" in md
        assert "常见告警" in md
        assert "健康检查" in md

    project, _ = build_synthetic_services_project(tmp_path)
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    cases = [
        (0, "tab0", "EcuMDriverInitList", "EcuMWakeupSource"),
        (1, "tab1", "BswMActionList", "ModeRequestPort"),
        (2, "tab2", "StackMonitoring", "ScheduleTable"),
        (3, "tab3", "DcmDslBufferSize", "DcmDsdService"),
        (4, "tab4", "DetEnableDet", "注册选中模块到 EcuM…"),
    ]

    for tab_idx, expected_key, tok1, tok2 in cases:
        wb.select_tab(tab_idx)
        expected_title, _ = get_guide_topic(expected_key)
        assert wb.help_btn.text() == "使用说明 (?)"
        assert expected_title in wb.help_btn.toolTip()

        dlg = SystemServicesGuideDialog(wb)
        qtbot.addWidget(dlg)
        assert dlg.current_guide_key == expected_key
        assert expected_title in dlg.windowTitle()
        rendered = dlg.browser.toPlainText()
        assert "健康检查" in rendered
        assert tok1 in rendered and tok2 in rendered

    # 2) Clicking help_btn uses current tab context and supports full-guide / topic switching
    wb.select_tab(3)
    opened = []
    with monkeypatch.context() as mp:
        mp.setattr(
            SystemServicesGuideDialog,
            "exec",
            lambda self_dlg: (opened.append((self_dlg.current_guide_key, self_dlg.browser.toPlainText())), 0)[1],
        )
        wb.help_btn.click()
    assert len(opened) == 1
    assert opened[0][0] == "tab3"
    assert "DcmDslBufferSize" in opened[0][1]

    dlg = SystemServicesGuideDialog(wb)
    qtbot.addWidget(dlg)
    assert dlg.current_guide_key == "tab3"
    assert dlg.full_guide_btn.text() == "查看完整手册"

    dlg.full_guide_btn.click()
    assert dlg.current_guide_key == FULL_GUIDE_KEY
    assert dlg.full_guide_btn.text() == "返回当前页签说明"
    full_text = dlg.browser.toPlainText()
    assert "EcuMDriverInitList" in full_text
    assert "DetEnableDet" in full_text

    dlg.full_guide_btn.click()
    assert dlg.current_guide_key == "tab3"
    assert "DcmDslBufferSize" in dlg.browser.toPlainText()

    idx_tab0 = dlg.topic_combo.findData("tab0")
    assert idx_tab0 >= 0
    dlg.topic_combo.setCurrentIndex(idx_tab0)
    assert dlg.current_guide_key == "tab0"
    assert "EcuMWakeupSource" in dlg.browser.toPlainText()



def test_add_ecum_init_item_supports_additional_code(qtbot, tmp_path):
    from PySide6.QtWidgets import QPlainTextEdit

    project, _ = build_synthetic_services_project(tmp_path)
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    def fill_dialog():
        dialog = QApplication.activeModalWidget()
        assert isinstance(dialog, QDialog)
        name, module, function, header = dialog.findChildren(QLineEdit)
        add_code = dialog.findChild(QPlainTextEdit, "additionalCodeEdit")
        assert add_code is not None
        module.setText("")
        name.setText("ClockLockSequence")
        function.setText("")
        header.setText("Mcu.h")
        add_code.setPlainText("Mcu_InitClock(0);\nwhile (MCU_PLL_LOCKED != Mcu_GetPllStatus());")
        dialog.accept()

    QTimer.singleShot(0, fill_dialog)
    wb.ecum_tab.btn_add_init.click()

    item = next(x for x in wb.service.list_ecum_init_items() if x.short_name == "ClockLockSequence")
    assert item.module_id == "Code"
    assert item.header_file == "Mcu.h"
    assert "Mcu_InitClock(0);" in item.additional_code
    assert "while (MCU_PLL_LOCKED != Mcu_GetPllStatus());" in item.additional_code

    rows = [
        wb.ecum_tab.init_table.item(r, 4).text()
        for r in range(wb.ecum_tab.init_table.rowCount())
        if wb.ecum_tab.init_table.item(r, 2).text() == "ClockLockSequence"
    ]
    assert rows and "Mcu_InitClock(0);" in rows[0]


def test_ecum_sync_callout_stubs_button_and_drift_diagnostic(qtbot, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QMessageBox as _QMsgBox

    project, _ = build_synthetic_services_project(tmp_path)
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    info_calls = []
    monkeypatch.setattr(_QMsgBox, "information", lambda _p, title, text: info_calls.append((title, text)))
    monkeypatch.setattr(AutoFixConfirmDialog, "exec", lambda _self: _QDialog.Accepted)

    # 1. Sync writes <project>/integration/EcuM_Callout_Stubs.c
    wb.ecum_tab.btn_sync_callouts.click()
    stubs_path = project.path.parent / "integration" / "EcuM_Callout_Stubs.c"
    assert stubs_path.is_file()
    assert info_calls and "EcuM_Callout_Stubs.c" in info_calls[-1][0]
    assert not any(d.code == "ECUM_CALLOUT_STUBS_OUT_OF_SYNC" for d in wb.service.collect_diagnostics())

    # Preserve custom user code inside <USERBLOCK EcuM_StartOS>
    txt = stubs_path.read_text(encoding="utf-8").replace(
        "  StartOS(appMode);",
        "  /* KEEP_USER_OS */\n  StartOS(appMode);",
    )
    stubs_path.write_text(txt, encoding="utf-8")

    # 2. Mutating EcuMDriverInitList triggers ECUM_CALLOUT_STUBS_OUT_OF_SYNC diagnostic & health badge
    wb.service.add_ecum_init_item(
        "EcuMDriverInitListOne",
        "UserPostInit",
        "Code",
        header="UserPost.h",
        additional_code="UserPost_Init();",
    )
    wb.ecum_tab.reload()
    wb._update_header_summary()
    diags = wb.service.collect_diagnostics()
    assert any(d.code == "ECUM_CALLOUT_STUBS_OUT_OF_SYNC" for d in diags)
    assert wb.btn_fix_ecum.isVisible() is True

    # 3. Re-syncing clears the drift warning and keeps USERBLOCK contents verbatim
    wb.ecum_tab.btn_sync_callouts.click()
    assert not any(d.code == "ECUM_CALLOUT_STUBS_OUT_OF_SYNC" for d in wb.service.collect_diagnostics())
    synced = stubs_path.read_text(encoding="utf-8")
    assert "UserPost_Init();" in synced
    assert "/* KEEP_USER_OS */" in synced
