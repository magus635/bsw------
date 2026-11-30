"""Qt UI tests for the 5-tab CommunicationWorkbench and DaVinciMainWindow integration."""

from pathlib import Path
from textwrap import dedent
from unittest.mock import patch

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QApplication, QMessageBox

from autosar_configurator.core.communication import CommunicationWorkbenchService
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.ui.commands import ReplaceMultipleModulesCommand
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.dialogs.communication_workbench import (
    CommunicationGuideDialog,
    CommunicationWorkbench,
)
from tests.core.test_communication_service import build_synthetic_comm_project
from tests.ui.test_rte_schm_workbench import _build_project_without_rte


def test_workbench_five_tabs_edits_bit_grid_and_revert(qtbot, tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.tabs.count() == 7
    assert wb.channels_tab.table.rowCount() == 1
    assert wb.messages_tab.table.rowCount() == 2
    assert wb.signals_tab.table.rowCount() == 3
    assert wb.pdur_tab.table.rowCount() == 2
    assert wb.health_ok_label.isVisible() is True

    # Edit MCU_Status_Tx inline in Tab 2
    wb.select_tab(1)
    tx_row = next(
        r for r in range(wb.messages_tab.table.rowCount())
        if wb.messages_tab.table.item(r, 2).text() == "MCU_Status_Tx"
    )
    wb.messages_tab.table.selectRow(tx_row)
    wb.messages_tab.edit_can_id.setText("0x255")
    wb.messages_tab.combo_id_type.setCurrentIndex(wb.messages_tab.combo_id_type.findData("STANDARD_FD_CAN"))
    wb.messages_tab.spin_dlc.setValue(16)
    wb.messages_tab.spin_cycle_ms.setValue(20.0)
    wb.messages_tab.apply_btn.click()

    assert wb.has_edits is True
    assert wb.revert_btn.isEnabled() is True
    after_edit = next(m for m in wb.service.list_message_rows() if m.name == "MCU_Status_Tx")
    assert after_edit.can_id == 0x255
    assert after_edit.canif_dlc == 16
    assert after_edit.cycle_time_ms == 20.0

    # Jump to Tab 3 via "查看信号位图" button and provoke overlap error
    wb.messages_tab.table.selectRow(tx_row)
    wb.messages_tab.signals_btn.click()
    assert wb.tabs.currentWidget() is wb.signals_tab
    assert wb.signals_tab.ipdu_combo.currentData() == "MCU_Status_Tx"

    intel_row = next(
        r for r in range(wb.signals_tab.table.rowCount())
        if wb.signals_tab.table.item(r, 0).text() == "MCU_StatusByte"
    )
    wb.signals_tab.table.selectRow(intel_row)
    wb.signals_tab.spin_bit_pos.setValue(32)  # overlaps MCU_MaxTrq_EST in Byte 4 bits 7..0
    wb.signals_tab.apply_sig_btn.click()

    # Overlap should surface error badge in header & red highlight in 8xN grid
    assert wb.btn_fix_sig_errors.isVisible() is True
    overlap_cell = wb.signals_tab.bit_grid_table.item(4, 0)  # Byte 4, Bit 7
    assert overlap_cell is not None
    assert "⚠️" in overlap_cell.text()

    # Revert restores pre-open state across all tabs
    wb.revert_btn.click()
    assert wb.has_edits is False
    assert wb.health_ok_label.isVisible() is True
    restored = next(m for m in wb.service.list_message_rows() if m.name == "MCU_Status_Tx")
    assert restored.can_id == 0x227
    assert restored.canif_dlc == 8


def test_workbench_pdur_crud_and_dbc_sync_tab(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    project, _ = build_synthetic_comm_project(tmp_path)

    dbc_path = tmp_path / "ui_sync.dbc"
    dbc_path.write_text(
        dedent("""\
            VERSION ""
            NS_ :
            BS_:
            BU_: VCU MCU

            BO_ 768 VCU_NewMsg: 8 VCU
             SG_ VCU_TorqueReq : 0|16@1+ (0.5,-500) [-500|500] "Nm" MCU

            BA_DEF_ BO_ "GenMsgCycleTime" INT 0 60000;
            BA_ "GenMsgCycleTime" BO_ 768 10;
        """),
        encoding="utf-8",
    )

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    # Tab 4: add and remove a PduRRoutingPath
    wb.select_tab(3)
    wb.pdur_tab.edit_path_name.setText("Manual_Route_Test")
    wb.pdur_tab.edit_src_pdu.setText("MCU_Status_Tx")
    wb.pdur_tab.edit_dest_pdu.setText("MCU_Status_Tx_CanIf")
    wb.pdur_tab.add_btn.click()
    assert wb.pdur_tab.table.rowCount() == 3

    new_row = next(
        r for r in range(wb.pdur_tab.table.rowCount())
        if wb.pdur_tab.table.item(r, 0).text() == "Manual_Route_Test"
    )
    wb.pdur_tab.table.selectRow(new_row)
    wb.pdur_tab.remove_btn.click()
    assert wb.pdur_tab.table.rowCount() == 2

    # Tab 5: DBC Sync preview & apply
    wb.select_tab(4)
    wb.dbc_tab.edit_dbc_path.setText(str(dbc_path))
    wb.dbc_tab._load_dbc_metadata()
    assert wb.dbc_tab.ecu_combo.currentText() == "MCU"

    wb.dbc_tab.preview_btn.click()
    assert wb.dbc_tab.preview_table.rowCount() == 1
    assert wb.dbc_tab.apply_btn.isEnabled() is True

    wb.dbc_tab.apply_btn.click()
    assert wb.has_edits is True
    assert "报文：3" in wb.header_summary_label.text()
    wb.select_tab(1)
    assert wb.messages_tab.table.rowCount() == 3
    assert any(m.name == "VCU_NewMsg_Rx" for m in wb.service.list_message_rows())


def test_main_window_launch_cancel_rollback_and_undo_redo(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _ = build_synthetic_comm_project(tmp_path)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    assert win.communication_workbench_action.isEnabled() is True
    assert win.nav_bar.buttons["communication"].isEnabled() is True
    assert win.home_dashboard.tool_comm_btn.isEnabled() is True

    # Cancel rollback leaves modules & undo_stack clean
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.service.update_message_properties(
        "MCU_Status_Tx", "MCU_Status_Tx", can_id="0x444", can_id_type="STANDARD_FD_CAN", dlc=12
    )
    wb.has_edits = True
    wb.reject()
    assert next(m for m in CommunicationWorkbenchService(project).list_message_rows() if m.name == "MCU_Status_Tx").can_id == 0x227

    # Simulate accept from DaVinciMainWindow._launch_communication_workbench -> ReplaceMultipleModulesCommand undo/redo
    def _accept_with_edit(self_dlg):
        self_dlg.service.update_message_properties(
            "MCU_Status_Tx", "MCU_Status_Tx", can_id="0x445", can_id_type="STANDARD_FD_CAN", dlc=16
        )
        self_dlg.has_edits = True
        return 1  # QDialog.Accepted

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _accept_with_edit)
        win.home_dashboard.tool_comm_btn.click()

    assert win._has_unsaved_changes is True
    assert win.undo_stack.count() == 1
    assert isinstance(win.undo_stack.command(0), ReplaceMultipleModulesCommand)
    assert next(m for m in CommunicationWorkbenchService(project).list_message_rows() if m.name == "MCU_Status_Tx").can_id == 0x445

    win.undo_stack.undo()
    reverted = next(m for m in CommunicationWorkbenchService(project).list_message_rows() if m.name == "MCU_Status_Tx")
    assert reverted.can_id == 0x227
    assert reverted.canif_dlc == 8

    win.undo_stack.redo()
    redone = next(m for m in CommunicationWorkbenchService(project).list_message_rows() if m.name == "MCU_Status_Tx")
    assert redone.can_id == 0x445
    assert redone.canif_dlc == 16


def test_problems_activation_and_no_comm_modules_prompt(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _, _ = _build_project_without_rte(tmp_path)  # contains only Com? Wait: use empty or Com
    # Remove Com so there are zero COMM modules
    project.module_managers.clear()
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    # Clicking nav bar "communication" when no COMM modules shows prompt; Cancel does not open workbench
    def _click_cancel():
        modal = QApplication.activeModalWidget()
        if isinstance(modal, QMessageBox):
            for btn in modal.buttons():
                if btn.text() == "取消":
                    btn.click()
                    return

    QTimer.singleShot(0, _click_cancel)
    with patch("autosar_configurator.ui.dialogs.communication_workbench.CommunicationWorkbench") as mock_cls:
        win.nav_bar.buttons["communication"].click()
    assert not mock_cls.called

    # ProblemsView CommunicationRule routes to matching initial_tab
    msg = ValidationMessage(
        severity=ValidationSeverity.ERROR,
        message="Signal overlap",
        rule_name="CommunicationRule",
        container_path="/Com/ComConfig/Sig",
        details="workbench_tab=2; code=SIGNAL_BIT_OVERLAP",
    )
    with patch.object(win, "_launch_communication_workbench") as launch_mock:
        win.impact_problems_controller._on_problem_activated(msg)
        launch_mock.assert_called_once_with(initial_tab=2)


def test_tab2_conflict_filter_and_banner_jump(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    from tests.core.test_communication_service import _add_container, _set_p, _set_r

    project, mods = build_synthetic_comm_project(tmp_path)
    canif_init = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfInitCfg")
    dup_tx = _add_container(canif_init, "Dup_Tx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(dup_tx, "CanIfTxPduCanId", 0x227)  # collides with MCU_Status_Tx
    _set_p(dup_tx, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(dup_tx, "CanIfTxPduDlc", 8)
    _set_p(dup_tx, "CanIfTxPduId", 0)  # collides with MCU_Status_Tx HandleId
    _set_r(dup_tx, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_0")

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.btn_fix_msg_errors.isVisible() is True
    wb.btn_fix_msg_errors.click()

    assert wb.tabs.currentWidget() is wb.messages_tab
    assert wb.messages_tab.only_issues_check.isChecked() is True
    assert wb.messages_tab.table.rowCount() >= 2
    statuses = [wb.messages_tab.table.item(r, 10).text() for r in range(wb.messages_tab.table.rowCount())]
    assert any("CAN ID 冲突" in s and "句柄冲突" in s for s in statuses)

    # Recompute clears HandleId conflict while CAN ID conflict remains visible
    wb.messages_tab.recompute_btn.click()
    statuses_after = [wb.messages_tab.table.item(r, 10).text() for r in range(wb.messages_tab.table.rowCount())]
    assert all("句柄冲突" not in s for s in statuses_after)
    assert any("CAN ID 冲突" in s for s in statuses_after)


def test_tab4_pdur_direction_inference_handle_id_and_update(qtbot, tmp_path):
    from tests.core.test_communication_service import _add_container

    project, mods = build_synthetic_comm_project(tmp_path)
    ecuc_coll = mods["EcuC"].containers[0]
    _add_container(ecuc_coll, "DiagReq_CanTp", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _add_container(ecuc_coll, "DiagReq_Dcm", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _add_container(ecuc_coll, "DiagReq_Dcm_New", "/MICROSAR/EcuC/EcucPduCollection/Pdu")

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.select_tab(3)

    tab = wb.pdur_tab
    assert tab.update_btn.isEnabled() is False

    # Add CanTp -> Dcm route with "自动推断" direction
    tab.edit_path_name.setText("Diag_Tp_Rx")
    tab.combo_direction.setCurrentIndex(0)  # 自动推断
    tab.combo_src_mod.setCurrentIndex(tab.combo_src_mod.findData("CanTp"))
    tab.edit_src_pdu.setText("DiagReq_CanTp")
    tab.combo_dest_mod.setCurrentIndex(tab.combo_dest_mod.findData("Dcm"))
    tab.edit_dest_pdu.setText("DiagReq_Dcm")
    tab.add_btn.click()

    assert tab.table.rowCount() == 3
    diag_row_idx = next(
        r for r in range(tab.table.rowCount()) if tab.table.item(r, 0).text() == "Diag_Tp_Rx"
    )
    assert tab.table.item(diag_row_idx, 1).text() == "TRANSPORT_PROTOCOL"
    assert tab.table.item(diag_row_idx, 2).text() == "RECEIVE"
    assert tab.table.item(diag_row_idx, 6).text() == "0"

    # Selecting row prefills controls and enables update_btn
    tab.table.selectRow(diag_row_idx)
    assert tab.update_btn.isEnabled() is True
    assert tab.edit_path_name.text() == "Diag_Tp_Rx"
    assert tab.combo_src_mod.currentData() == "CanTp"
    assert tab.edit_src_pdu.text() == "DiagReq_CanTp"
    assert tab.combo_dest_mod.currentData() == "Dcm"
    assert tab.edit_dest_pdu.text() == "DiagReq_Dcm"
    assert tab.combo_direction.currentData() == "RECEIVE"

    # Modify dest PDU and update in place
    tab.edit_dest_pdu.setText("DiagReq_Dcm_New")
    tab.update_btn.click()

    assert tab.table.rowCount() == 3
    updated = next(r for r in wb.service.list_pdur_routing_rows() if r.path_name == "Diag_Tp_Rx")
    assert updated.dest_pdu_name == "DiagReq_Dcm_New"
    assert updated.direction == "RECEIVE"


def test_tab2_inline_edit_validation_and_period_guard(qtbot, tmp_path, monkeypatch):
    from tests.core.test_communication_service import _add_container, _set_p, _set_r

    warnings = []
    monkeypatch.setattr(QMessageBox, "warning", lambda _p, title, text: warnings.append((title, text)))

    project, mods = build_synthetic_comm_project(tmp_path)
    ecuc_coll = mods["EcuC"].containers[0]
    _add_container(ecuc_coll, "EventMsg_Tx_CanIf", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _add_container(ecuc_coll, "EventMsg_Tx", "/MICROSAR/EcuC/EcucPduCollection/Pdu")

    canif_init = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfInitCfg")
    tx_ev = _add_container(canif_init, "EventMsg_Tx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(tx_ev, "CanIfTxPduCanId", 0x301)
    _set_p(tx_ev, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tx_ev, "CanIfTxPduDlc", 8)
    _set_p(tx_ev, "CanIfTxPduId", 1)
    _set_r(tx_ev, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_0")
    _set_r(tx_ev, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/EventMsg_Tx_CanIf")

    # TX ComIPdu without ComTxIPdu subcontainer, linked via PduR
    com_cfg = mods["Com"].containers[0]
    ipdu_ev = _add_container(com_cfg, "EventMsg_Tx", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(ipdu_ev, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(ipdu_ev, "ComIPduHandleId", 1)
    _set_r(ipdu_ev, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/EventMsg_Tx")

    pdur_table = mods["PduR"].containers[0].sub_containers[-1]
    rp_ev = _add_container(pdur_table, "EventMsg_Tx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    _set_p(rp_ev, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE", "ECUC-ENUMERATION-PARAM-DEF")
    src_ev = _add_container(rp_ev, "PduRSrc_EventMsg_Tx", f"{rp_ev.definition_ref}/PduRSrcPdu")
    _set_p(src_ev, "PduRSourcePduHandleId", 1)
    _set_p(src_ev, "PduRSrcPduDirection", "TRANSMIT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(src_ev, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/EventMsg_Tx")
    _set_r(src_ev, "PduRSrcPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/Com")
    dst_ev = _add_container(rp_ev, "EventMsg_Tx_CanIf", f"{rp_ev.definition_ref}/PduRDestPdu")
    _set_p(dst_ev, "PduRDestPduHandleId", 1)
    _set_p(dst_ev, "PduRDestPduDirection", "TRANSMIT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(dst_ev, "PduRDestPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/EventMsg_Tx_CanIf")
    _set_r(dst_ev, "PduRDestPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/CanIf")
    project.resolve_all_references(force=True)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.select_tab(1)

    ev_row = next(
        r for r in range(wb.messages_tab.table.rowCount())
        if wb.messages_tab.table.item(r, 2).text() == "EventMsg_Tx"
    )
    wb.messages_tab.table.selectRow(ev_row)

    # Without selecting PERIODIC/MIXED, cycle spinbox stays disabled and editing CAN ID must NOT create ComTxModeTimePeriod
    assert wb.messages_tab.spin_cycle_ms.isEnabled() is False
    wb.messages_tab.edit_can_id.setText("0x302")
    wb.messages_tab.apply_btn.click()

    ev_after = next(m for m in wb.service.list_message_rows() if m.name == "EventMsg_Tx")
    assert ev_after.can_id == 0x302
    assert ev_after.tx_mode == ""
    assert ev_after.cycle_time_ms is None
    assert not ipdu_ev.sub_containers

    # Selecting DIRECT also keeps cycle spinbox disabled and does not set ComTxModeTimePeriod
    ev_row = next(
        r for r in range(wb.messages_tab.table.rowCount())
        if wb.messages_tab.table.item(r, 2).text() == "EventMsg_Tx"
    )
    wb.messages_tab.table.selectRow(ev_row)
    wb.messages_tab.combo_tx_mode.setCurrentIndex(wb.messages_tab.combo_tx_mode.findData("DIRECT"))
    assert wb.messages_tab.spin_cycle_ms.isEnabled() is False
    wb.messages_tab.apply_btn.click()
    ev_direct = next(m for m in wb.service.list_message_rows() if m.name == "EventMsg_Tx")
    assert ev_direct.tx_mode == "DIRECT"
    assert ev_direct.cycle_time_ms is None

    # Invalid CAN ID and DLC for STANDARD_CAN trigger warning dialog without mutating data
    ev_row = next(
        r for r in range(wb.messages_tab.table.rowCount())
        if wb.messages_tab.table.item(r, 2).text() == "EventMsg_Tx"
    )
    wb.messages_tab.table.selectRow(ev_row)
    wb.messages_tab.edit_can_id.setText("0x800")
    wb.messages_tab.apply_btn.click()
    assert warnings and "CAN ID" in warnings[-1][1]

    wb.messages_tab.edit_can_id.setText("0x302")
    wb.messages_tab.spin_dlc.setValue(16)
    wb.messages_tab.apply_btn.click()
    assert len(warnings) >= 2 and "DLC" in warnings[-1][1]
    ev_unchanged = next(m for m in wb.service.list_message_rows() if m.name == "EventMsg_Tx")
    assert ev_unchanged.can_id == 0x302
    assert ev_unchanged.canif_dlc == 8


def test_communication_guide_dialog_and_help_button(qtbot, tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    assert wb.help_btn.text() == "使用说明 (?)"

    guide_md = CommunicationGuideDialog._load_guide_markdown()
    assert "EcuC" in guide_md
    assert "HandleId" in guide_md
    assert "PropSeg + Seg1 + Seg2 + 3" in guide_md

    dlg = CommunicationGuideDialog(wb)
    qtbot.addWidget(dlg)
    assert "通信" in dlg.windowTitle()
    assert dlg.browser.toPlainText().strip()


def test_modal_locate_navigation_commits_and_jumps_after_close(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _ = build_synthetic_comm_project(tmp_path)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    # Modal workbench without edits: clicking locate accepts modal and sets pending_navigate_path
    wb = CommunicationWorkbench(project, parent=win)
    qtbot.addWidget(wb)
    wb.setModal(True)
    wb.channels_tab.table.selectRow(0)
    expected_path = wb.channels_tab._rows[0].primary_container_path
    wb.channels_tab.locate_btn.click()
    assert wb.pending_navigate_path == expected_path

    # MainWindow launcher navigates AFTER dialog.exec() finishes (never behind modal)
    jumped = []
    monkeypatch.setattr(win.nav_controller, "_on_reference_jump_requested", lambda p: jumped.append(p))

    def _exec_and_locate(self_dlg):
        self_dlg.setModal(True)
        self_dlg.service.update_message_properties("MCU_Status_Tx", "MCU_Status_Tx", can_id="0x266")
        self_dlg.has_edits = True
        self_dlg.pending_navigate_path = expected_path
        return 1  # QDialog.Accepted

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _exec_and_locate)
        win.home_dashboard.tool_comm_btn.click()

    assert jumped == [expected_path]


def test_tab5_dbc_preview_invalidation_and_locked_no_dirty_flag(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)

    project, _ = build_synthetic_comm_project(tmp_path)
    dbc_path = tmp_path / "sync_inv.dbc"
    dbc_path.write_text(
        dedent("""\
            VERSION ""
            NS_ :
            BS_:
            BU_: VCU MCU

            BO_ 768 VCU_Extra: 8 VCU
             SG_ VCU_Val : 0|8@1+ (1,0) [0|255] "" MCU
        """),
        encoding="utf-8",
    )

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.select_tab(4)
    wb.dbc_tab.edit_dbc_path.setText(str(dbc_path))
    wb.dbc_tab._load_dbc_metadata()
    wb.dbc_tab.preview_btn.click()
    assert wb.dbc_tab.apply_btn.isEnabled() is True

    # Changing option invalidates stale preview plan and disables apply_btn
    wb.dbc_tab.chk_update_existing.setChecked(False)
    assert wb.dbc_tab._current_plan is None
    assert wb.dbc_tab.apply_btn.isEnabled() is False
    assert "重新" in wb.dbc_tab.summary_label.text()

    # Re-preview while all target modules are Pre-locked -> apply leaves wb.has_edits False
    for mname in ("EcuC", "CanIf", "PduR", "Com"):
        mgr = project.module_managers[mname]
        monkeypatch.setattr(mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError(f"{mname} locked")))

    wb.dbc_tab.preview_btn.click()
    assert wb.dbc_tab.apply_btn.isEnabled() is True
    wb.dbc_tab.apply_btn.click()
    assert wb.has_edits is False


def test_tab2_tab3_selection_preserved_rx_signal_and_fd_bits(qtbot, tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)

    # Tab 2 preserves selected row across CAN ID edit even when sort position shifts
    wb.select_tab(1)
    tx_row = next(
        r for r in range(wb.messages_tab.table.rowCount())
        if wb.messages_tab.table.item(r, 2).text() == "MCU_Status_Tx"
    )
    wb.messages_tab.table.selectRow(tx_row)
    wb.messages_tab.edit_can_id.setText("0x399")  # shifts after RX 0x224 if grouped, or updates inline
    wb.messages_tab.apply_btn.click()
    sel = wb.messages_tab.table.selectionModel().selectedRows()
    assert sel
    assert wb.messages_tab.table.item(sel[0].row(), 2).text() == "MCU_Status_Tx"
    assert wb.messages_tab.apply_btn.isEnabled() is True

    # Tab 3: RX signal disables combo_transfer & hides PENDING in table; timeout specialValueText + FD bit max=512
    wb.select_tab(2)
    tab3 = wb.signals_tab
    assert tab3.spin_bit_size.maximum() == 512
    assert tab3.spin_timeout.specialValueText() == "(未配置)"

    rx_row = next(
        r for r in range(tab3.table.rowCount())
        if tab3.table.item(r, 0).text() == "VCU_GearSelectorReq"
    )
    assert tab3.table.item(rx_row, 8).text() == "T=0.1s"
    tab3.table.selectRow(rx_row)
    assert tab3.combo_transfer.isEnabled() is False

    # Applying edit on TX signal keeps that row selected for consecutive edits
    sig_row = next(
        r for r in range(tab3.table.rowCount())
        if tab3.table.item(r, 0).text() == "MCU_StatusByte"
    )
    tab3.table.selectRow(sig_row)
    tab3.spin_bit_pos.setValue(48)
    tab3.apply_sig_btn.click()
    sig_sel = tab3.table.selectionModel().selectedRows()
    assert sig_sel
    assert tab3.table.item(sig_sel[0].row(), 0).text() == "MCU_StatusByte"
    assert tab3.apply_sig_btn.isEnabled() is True


def test_banner_other_errors_and_warning_jump_refreshes_dirty_tab(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.core.communication.models import CommDiagnostic
    from tests.core.test_communication_service import _add_container, _set_r

    project, mods = build_synthetic_comm_project(tmp_path)
    # Add PDUR_BROKEN_CHAIN warning on Tab 3 and simulated Tab 0 error
    pdur_table = mods["PduR"].containers[0].sub_containers[-1]
    broken_rp = _add_container(pdur_table, "Broken_Warn_Path", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    broken_src = _add_container(broken_rp, "Src", f"{broken_rp.definition_ref}/PduRSrcPdu")
    _set_r(broken_src, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/NoSuchPdu")

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    assert wb.btn_fix_warnings.isVisible() is True

    # Simulate dirty Tab 2 with stale search text before clicking warning jump
    wb.signals_tab.search_edit.setText("stale_filter")
    wb._dirty_tabs.add(wb.signals_tab)
    # Inject a Tab 0 error + Tab 1 warning cleanly via collect_diagnostics wrapper
    orig_collect = wb.service.collect_diagnostics
    monkeypatch.setattr(
        wb.service,
        "collect_diagnostics",
        lambda: [
            CommDiagnostic("error", "CUSTOM_CH_ERR", "Channel error", "Can", "/Can", workbench_tab=0),
            CommDiagnostic("warning", "COM_TX_PERIOD_ZERO", "Period zero", "Com", "/Com", workbench_tab=1),
        ] + orig_collect(),
    )
    wb._update_header_summary()
    assert wb.btn_fix_other_errors.isVisible() is True
    assert "1 个其他配置错误" in wb.btn_fix_other_errors.text()
    assert wb.health_ok_label.isVisible() is False

    wb.btn_fix_other_errors.click()
    assert wb.tabs.currentWidget() is wb.channels_tab

    wb.messages_tab.search_edit.setText("nonexistent")
    wb._dirty_tabs.add(wb.messages_tab)
    wb.btn_fix_warnings.click()
    assert wb.tabs.currentWidget() is wb.messages_tab
    assert wb.messages_tab not in wb._dirty_tabs
    assert wb.messages_tab.search_edit.text() == ""
    assert wb.messages_tab.only_issues_check.isChecked() is True


def test_channels_tab_baudrate_display_and_word_wrap(qtbot, tmp_path):
    from PySide6.QtWidgets import QLabel
    from tests.core.test_communication_service import _add_container, _set_p, _set_r

    project, mods = build_synthetic_comm_project(tmp_path)
    # Case 1: baudrate = 0 without timing params -> "0 (未配置)"
    can_ctrl = mods["Can"].containers[0].sub_containers[0]
    baud_cfg = can_ctrl.sub_containers[0]
    _set_p(baud_cfg, "CanControllerBaudRate", 0.0, "ECUC-FLOAT-PARAM-DEF")

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    assert wb.channels_tab.table.item(0, 7).text().startswith("0 (未配置)")
    top_labels = wb.channels_tab.findChildren(QLabel)
    assert any(lbl.wordWrap() for lbl in top_labels)

    # Case 2: add Mcu CAN_CLK (40 MHz) + timing params -> "~250 (按时序估算)"
    mcu_def = EcucModuleDef("Mcu", definition_ref="/THA6_AS440_FuSa/Mcu")
    mcu_mgr = project.add_module(mcu_def, project.path.parent / "Config" / "ECUC" / "Mcu.arxml")
    mcu_cfg = _add_container(mcu_mgr.configuration, "McuModuleConfiguration", "/THA6_AS440_FuSa/Mcu/McuModuleConfiguration")
    clk_set = _add_container(mcu_cfg, "McuClockSettingConfig_0", f"{mcu_cfg.definition_ref}/McuClockSettingConfig")
    can_clk = _add_container(clk_set, "CAN_CLK", f"{clk_set.definition_ref}/McuClockReferencePoint")
    _set_p(can_clk, "McuClockReferencePointFrequency", 40_000_000, "ECUC-FLOAT-PARAM-DEF")
    _set_r(can_ctrl, "CanCpuClockRef", "/Mcu/McuModuleConfiguration/McuClockSettingConfig_0/CAN_CLK")
    _set_p(baud_cfg, "CanControllerPRESDIV", 9)
    _set_p(baud_cfg, "CanControllerPropSeg", 0)
    _set_p(baud_cfg, "CanControllerSeg1", 10)
    _set_p(baud_cfg, "CanControllerSeg2", 3)
    project.resolve_all_references(force=True)

    wb.channels_tab.reload()
    assert wb.channels_tab.table.item(0, 7).text() == "~250 (按时序估算) / FD 2000"


def test_tab4_pdur_multicast_add_update_remove_dest_and_doc_sync(qtbot, tmp_path):
    from tests.core.test_communication_service import _add_container, _set_p

    project, mods = build_synthetic_comm_project(tmp_path)
    ecuc_coll = mods["EcuC"].containers[0]
    for name in ("MCU_Status_Tx_CanIf_2", "MCU_Status_Tx_CanIf_3"):
        p = _add_container(ecuc_coll, name, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _set_p(p, "PduLength", 8)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.select_tab(3)
    tab = wb.pdur_tab

    assert tab.add_dest_btn.isEnabled() is False
    assert tab.remove_dest_btn.isEnabled() is False
    assert "路由：2" in wb.header_summary_label.text()

    tx_idx = next(r for r in range(tab.table.rowCount()) if tab.table.item(r, 0).text() == "MCU_Status_Tx")
    tab.table.selectRow(tx_idx)
    assert tab.add_dest_btn.isEnabled() is True
    assert tab.remove_dest_btn.isEnabled() is False

    # Append 2nd destination (1-to-2 multicast)
    tab.edit_dest_pdu.setText("MCU_Status_Tx_CanIf_2")
    tab.add_dest_btn.click()

    path_cells = [tab.table.item(r, 0).text() for r in range(tab.table.rowCount())]
    assert "MCU_Status_Tx [1/2]" in path_cells
    assert "MCU_Status_Tx [2/2]" in path_cells
    assert tab.remove_dest_btn.isEnabled() is True
    # Header summary counts unique PduRRoutingPath objects (still 2)
    assert "路由：2" in wb.header_summary_label.text()

    # With [2/2] selected, update destination PDU -> only [2/2] changes, [1/2] stays intact
    idx_2 = path_cells.index("MCU_Status_Tx [2/2]")
    tab.table.selectRow(idx_2)
    tab.edit_dest_pdu.setText("MCU_Status_Tx_CanIf_3")
    tab.update_btn.click()

    rows_tx = [r for r in wb.service.list_pdur_routing_rows() if r.path_name == "MCU_Status_Tx"]
    assert [r.dest_pdu_name for r in rows_tx] == ["MCU_Status_Tx_CanIf", "MCU_Status_Tx_CanIf_3"]

    # Remove selected branch -> reverts to single row without [1/1] and disables remove_dest_btn
    tab.remove_dest_btn.click()
    path_cells_after = [tab.table.item(r, 0).text() for r in range(tab.table.rowCount())]
    assert "MCU_Status_Tx" in path_cells_after
    assert not any(c.startswith("MCU_Status_Tx [") for c in path_cells_after)
    assert tab.remove_dest_btn.isEnabled() is False

    # Verify CommunicationGuideDialog reflects synced #5-#11 features
    guide_md = CommunicationGuideDialog._load_guide_markdown()
    for token in ("1 对多", "按时序估算", "512", "CanTp", "GATEWAY"):
        assert token in guide_md


def test_tab6_signal_group_create_assign_and_e2e(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)
    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.tabs.count() == 7
    wb.select_tab(5)
    tab = wb.signal_group_tab

    # Create a signal group bound to the TX IPdu
    tab.edit_group_name.setText("MCU_Status_Tx_Group")
    tab.combo_ipdu.setCurrentText("MCU_Status_Tx")
    tab.create_btn.click()
    assert wb.has_edits is True

    # The new group row appears
    names = [tab.group_table.item(r, 0).text() for r in range(tab.group_table.rowCount())]
    assert "MCU_Status_Tx_Group" in names

    # Select it and assign the two TX signals
    row = names.index("MCU_Status_Tx_Group")
    tab.group_table.selectRow(row)
    # signal_combo lists all ComSignals; choose MCU_MaxTrq_EST and MCU_StatusByte
    for sig in ("MCU_MaxTrq_EST", "MCU_StatusByte"):
        idx = tab.signal_combo.findData(sig)
        if idx < 0:
            idx = tab.signal_combo.findText(sig)
        tab.signal_combo.setCurrentIndex(idx)
        tab.assign_btn.click()

    members = [tab.member_table.item(r, 0).text() for r in range(tab.member_table.rowCount())]
    assert members == ["MCU_MaxTrq_EST", "MCU_StatusByte"]

    # Bind E2E profile (default synthetic name path)
    tab.e2e_combo.addItem("Profile_04", "Profile_04")
    tab.e2e_combo.setCurrentText("Profile_04")
    tab.bind_e2e_btn.click()
    rows = {g.group_name: g for g in wb.service.list_signal_group_rows()}
    assert rows["MCU_Status_Tx_Group"].e2e_profile_ref == "Profile_04"

    # Remove a member then delete the group
    tab.member_table.selectRow(0)
    tab.remove_btn.click()
    members = [tab.member_table.item(r, 0).text() for r in range(tab.member_table.rowCount())]
    assert members == ["MCU_StatusByte"]
    tab.delete_grp_btn.click()
    names = [tab.group_table.item(r, 0).text() for r in range(tab.group_table.rowCount())]
    assert "MCU_Status_Tx_Group" not in names


def test_tab7_mailbox_preview_and_apply(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)
    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(6)
    tab = wb.can_mailbox_tab
    assert tab.preview_btn.isEnabled() is True

    tab.preview_btn.click()
    assert tab.apply_btn.isEnabled() is True
    assert tab.preview_table.rowCount() >= 3  # RX hw + TX hw + filter

    tab.apply_btn.click()
    # After apply, re-preview shows nothing to create
    tab.preview_btn.click()
    assert tab.apply_btn.isEnabled() is False

    from tests.core.test_communication_mailbox import _iter_def
    hohs = _iter_def(wb.service._cfg("Can"), "CanHardwareObject")
    assert len(hohs) == 2


def test_tab7_no_can_module_hint(qtbot, tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    project.module_managers.pop("Can", None)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.select_tab(6)
    tab = wb.can_mailbox_tab
    assert tab.preview_btn.isEnabled() is False
    assert "未加载" in tab.summary_label.text()
