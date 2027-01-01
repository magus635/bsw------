"""Tests for single-click Description navigation in ProblemsView (Info, Warning, Error)."""

from unittest.mock import patch

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMessageBox

from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.generator.rte.workbench_service import RteSchmDiagnostic
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.widgets.problems_view import ProblemsView
from tests.generator.test_rte_phase2_phase3 import build_phase23_project


def _make_main_window(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _, _ = build_phase23_project(tmp_path)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()
    win.show()
    return win, project


def test_single_click_description_emits_navigation_without_flickering_basic_editor(qtbot):
    """Single-clicking column 0 (Description) routes ECUC items via item_requested and workbench items via problem_activated."""
    view = ProblemsView()
    qtbot.addWidget(view)

    ecuc_info = ValidationMessage(
        severity=ValidationSeverity.INFO,
        message="可选引用未配置",
        rule_name="ResolutionError",
        container_path="/EcuC/EcucPduCollection",
        parameter_name="PduLengthTypeEnum",
    )
    rte_info = ValidationMessage(
        severity=ValidationSeverity.INFO,
        message="SWC SR 端口 MotorCtrl.SigRP_Proto_VcuCmd (RX) 尚未映射到 ComSignal 或 SWC 连接",
        rule_name="RteSchmRule",
        container_path="/Rte/MotorCtrl",
        details="workbench_tab=3; code=SWC_PORT_UNMAPPED_COM",
    )
    view.set_messages([ecuc_info, rte_info])

    requested = []
    activated = []
    view.item_requested.connect(lambda p, r: requested.append((p, r)))
    view.problem_activated.connect(activated.append)

    # Single-click column 0 on ECUC Info navigates to ECUC container/parameter.
    view.tree.itemClicked.emit(view.tree.topLevelItem(0), 0)
    assert requested == [("/EcuC/EcucPduCollection", "PduLengthTypeEnum")]
    assert activated == [ecuc_info]

    # Clicking non-description column (Resource=1) should NOT navigate on single click.
    requested.clear()
    activated.clear()
    view.tree.itemClicked.emit(view.tree.topLevelItem(0), 1)
    assert requested == []
    assert activated == []

    # Single-click column 0 on RteSchmRule Info routes directly via problem_activated (no Basic Editor flicker).
    view.tree.itemClicked.emit(view.tree.topLevelItem(1), 0)
    assert requested == []
    assert activated == [rte_info]


def test_click_rte_info_and_warning_description_focuses_exact_port_row(qtbot, tmp_path, monkeypatch):
    """Clicking an RTE Info or Warning description jumps straight to the matching sub-tab and exact port row."""
    win, _ = _make_main_window(qtbot, tmp_path, monkeypatch)
    win.validation_controller.validate_configuration()

    info_idx = None
    warn_idx = None
    for idx in range(win.problems_view.tree.topLevelItemCount()):
        item = win.problems_view.tree.topLevelItem(idx)
        msg = item.data(0, Qt.UserRole + 1)
        if getattr(msg, "rule_name", None) != "RteSchmRule":
            continue
        diag = getattr(msg, "solving_payload", None)
        if msg.severity == ValidationSeverity.INFO and getattr(diag, "code", None) == "SWC_PORT_UNMAPPED_COM":
            info_idx = idx
        elif msg.severity == ValidationSeverity.WARNING and getattr(diag, "code", None) == "SERVICE_PORT_UNCONNECTED":
            warn_idx = idx

    assert info_idx is not None, "Expected at least one SWC_PORT_UNMAPPED_COM Info row"
    assert warn_idx is not None, "Expected at least one SERVICE_PORT_UNCONNECTED Warning row"

    # 1. Click Info Description -> opens RTE workbench -> Tab 4 -> Data Mapping sub-tab -> selects exact port row.
    info_item = win.problems_view.tree.topLevelItem(info_idx)
    info_diag = info_item.data(0, Qt.UserRole + 1).solving_payload
    with patch.object(win.tree_view, "select_item_by_path") as tree_jump:
        win.problems_view.tree.itemClicked.emit(info_item, 0)
        QApplication.processEvents()
        tree_jump.assert_not_called()

    wb = win._open_editor_tabs.get("wb_rte")
    assert wb is not None
    assert wb.tabs.currentWidget() is wb.assistants_tab
    assert wb.assistants_tab.sub_tabs.currentWidget() is wb.data_mapping_tab
    selected_dm = wb.data_mapping_tab._current_row()
    assert selected_dm is not None
    assert selected_dm.target_key == info_diag.target_key

    # 2. Mark assistants_tab dirty and click Warning Description -> reloads and switches to Service Connection sub-tab.
    wb._dirty_tabs.add(wb.assistants_tab)
    warn_item = win.problems_view.tree.topLevelItem(warn_idx)
    warn_diag = warn_item.data(0, Qt.UserRole + 1).solving_payload
    win.problems_view.tree.itemClicked.emit(warn_item, 0)
    QApplication.processEvents()

    assert wb.assistants_tab not in wb._dirty_tabs
    assert wb.assistants_tab.sub_tabs.currentWidget() is wb.service_mapping_tab
    selected_sp = wb.service_mapping_tab._current_port()
    assert selected_sp is not None
    assert selected_sp.target_key == warn_diag.target_key

    # 3. Clicking the exact same Warning row again still keeps the exact row selected.
    wb.service_mapping_tab.ports_table.clearSelection()
    win.problems_view.tree.itemClicked.emit(warn_item, 0)
    QApplication.processEvents()
    selected_sp_again = wb.service_mapping_tab._current_port()
    assert selected_sp_again is not None
    assert selected_sp_again.target_key == warn_diag.target_key

    assert win.close()


def test_rte_diagnostic_without_target_key_still_calls_focus_diagnostic(qtbot, tmp_path, monkeypatch):
    """Non-target_key RteSchmRule findings (e.g. EA_INVALID_CONFIG) must still delegate to focus_diagnostic."""
    win, _ = _make_main_window(qtbot, tmp_path, monkeypatch)
    win._launch_rte_schm_workbench(initial_tab=0)
    wb = win._open_editor_tabs["wb_rte"]

    diag = RteSchmDiagnostic(
        severity="error",
        code="EA_INVALID_CONFIG",
        message="EA config invalid",
        container_path="/Rte/Com",
        workbench_tab=1,
        target_key=None,
    )
    msg = ValidationMessage(
        severity=ValidationSeverity.ERROR,
        message=diag.message,
        rule_name="RteSchmRule",
        container_path=diag.container_path,
        details="workbench_tab=1; code=EA_INVALID_CONFIG",
        solving_payload=diag,
    )

    with patch.object(wb, "focus_diagnostic", wraps=wb.focus_diagnostic) as focus_spy:
        win.impact_problems_controller._on_problem_activated(msg)
        focus_spy.assert_called_once_with(diag)

    assert wb.tabs.currentWidget() is wb.bsw_tab
    assert win.close()


def test_health_check_jump_clears_stale_search_filter_and_selects_remaining_issue(qtbot, tmp_path, monkeypatch):
    """Clicking health-check '[去连接]' / '[去绑定]' must clear stale search text left by prior focus_target()."""
    win, _ = _make_main_window(qtbot, tmp_path, monkeypatch)
    win.validation_controller.validate_configuration()

    # Open workbench via a service-port warning so search_edit holds a specific port query.
    win._launch_rte_schm_workbench(initial_tab=3)
    wb = win._open_editor_tabs["wb_rte"]
    wb.assistants_tab.select_service_mapping()
    sp_tab = wb.service_mapping_tab
    sp_tab.only_issues_check.setChecked(True)
    sp_tab._apply_filters()
    assert sp_tab.ports_table.rowCount() >= 2

    first_row = sp_tab._visible_ports[0]
    remaining_key = sp_tab._visible_ports[1].target_key

    # Simulate focusing first_row (populates search_edit), then manually connecting it so it is no longer an issue,
    # and also toggling only_service_check to ensure health-check resets secondary filters too.
    wb.assistants_tab.focus_target(first_row.target_key)
    assert sp_tab.search_edit.text().strip() != ""
    providers = wb.service.list_compatible_provider_ports(
        first_row.requester_component, first_row.requester_port
    )
    if providers:
        wb.service.connect_ports(
            first_row.requester_component, first_row.requester_port, providers[0][0], providers[0][1]
        )
        wb.service_mapping_tab.reload()
    else:
        # Even if the first port had no provider, put a stale non-matching filter in search_edit.
        sp_tab.search_edit.setText("NonExistentStalePortName_XYZ")
        sp_tab._apply_filters()
        assert sp_tab.ports_table.rowCount() == 0

    sp_tab.only_service_check.setChecked(True)
    sp_tab.only_issues_check.setChecked(True)
    sp_tab._apply_filters()
    assert sp_tab.ports_table.rowCount() == 0

    # Now user clicks the health-check button "[去连接]" -> search box clears and remaining issue row is selected!
    wb.btn_fix_service_map.click()
    QApplication.processEvents()

    assert sp_tab.search_edit.text() == ""
    assert sp_tab.only_service_check.isChecked() is False
    assert sp_tab.only_issues_check.isChecked() is True
    assert sp_tab.ports_table.rowCount() >= 1
    assert sp_tab._current_port() is not None
    if providers:
        assert any(r.target_key == remaining_key for r in sp_tab._visible_ports)

    # Same check for data mapping health-check button: stale search/direction filter must be cleared.
    dm_tab = wb.data_mapping_tab
    dm_tab.search_edit.setText("StaleSignalQuery_XYZ")
    dm_tab.dir_combo.setCurrentIndex(1)
    wb._jump_to_data_mapping()
    assert dm_tab.search_edit.text() == ""
    assert dm_tab.dir_combo.currentIndex() == 0
    assert dm_tab.status_combo.currentData() == "errors"

    assert win.close()


def test_live_workbench_edit_updates_validation_badge_and_problems(qtbot, tmp_path, monkeypatch):
    """Connecting a service port inside embedded RteSchmWorkbench must revalidate and drop the warning count."""
    win, _ = _make_main_window(qtbot, tmp_path, monkeypatch)
    win.validation_controller.validate_configuration()
    assert win._validation_counts is not None
    initial_warnings = win._validation_counts[1]
    assert initial_warnings > 0

    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    win._launch_rte_schm_workbench(initial_tab=3)
    wb = win._open_editor_tabs["wb_rte"]
    wb.assistants_tab.select_service_mapping()
    with monkeypatch.context() as mp:
        mp.setattr(AutoFixConfirmDialog, "exec", lambda _self: _QDialog.Accepted)
        wb.service_mapping_tab.auto_connect_btn.click()
    QApplication.processEvents()

    assert win._validation_counts is not None
    assert win._validation_counts[1] < initial_warnings
    assert win.close()

