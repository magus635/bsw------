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

    assert wb.tabs.count() == 9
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


def test_tab5_extract_source_selector_and_sync(qtbot, tmp_path, monkeypatch):
    """Tab 5 System Extract source: toggle, preview, apply derive BSW matrix."""
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    project, _ = build_synthetic_comm_project(tmp_path)

    sys_dir = tmp_path / "extract" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>ExtSigA</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>ExtSigA_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/ExtSigA</SYSTEM-SIGNAL-REF></I-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><AR-PACKAGES>
                  <AR-PACKAGE><SHORT-NAME>ExtPkg</SHORT-NAME><ELEMENTS>
                    <I-SIGNAL-I-PDU><SHORT-NAME>ExtFrame_Tx</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
                      <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>ExtSigA</SHORT-NAME>
                        <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/ExtSigA_oECU</I-SIGNAL-REF>
                      </I-SIGNAL-TO-I-PDU-MAPPING>
                    </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
                  </ELEMENTS></AR-PACKAGE>
                </AR-PACKAGES></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Frames</SHORT-NAME><ELEMENTS>
                  <CAN-FRAME-TRIGGERING><SHORT-NAME>ExtFrame_Frame</SHORT-NAME>
                    <FRAME-IDENTIFIER>0x311</FRAME-IDENTIFIER>
                    <FRAME-LENGTH>8</FRAME-LENGTH>
                    <CAN-IPDU-REF DEST="I-SIGNAL-I-PDU">/PDU/ExtPkg/ExtFrame_Tx</CAN-IPDU-REF>
                  </CAN-FRAME-TRIGGERING>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.select_tab(4)

    # Toggle to System Extract source.
    wb.dbc_tab.rb_extract.setChecked(True)
    wb.dbc_tab.edit_dbc_path.setText(str(sys_dir.parent))
    wb.dbc_tab._load_dbc_metadata()
    assert wb.dbc_tab.summary_label.text().startswith("已加载 System Extract")

    # ECU combo may be empty (no SWC types in comm-only extract); preview requires a node.
    # Force the node combo to the default project node so the plan can classify by suffix.
    if wb.dbc_tab.ecu_combo.count() == 0:
        wb.dbc_tab.ecu_combo.addItem("ECU1", "ECU1")
        wb.dbc_tab.ecu_combo.setCurrentIndex(0)

    wb.dbc_tab.preview_btn.click()
    assert wb.dbc_tab.preview_table.rowCount() >= 1
    assert wb.dbc_tab.apply_btn.isEnabled() is True

    wb.dbc_tab.apply_btn.click()
    assert wb.has_edits is True
    assert any(m.name.startswith("ExtFrame_Tx") for m in wb.service.list_message_rows())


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
        launch_mock.assert_called_once_with(initial_tab=2, diagnostic_code="SIGNAL_BIT_OVERLAP")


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
    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    with monkeypatch.context() as mp:
        mp.setattr(AutoFixConfirmDialog, "exec", lambda _self: _QDialog.Accepted)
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

    assert wb.tabs.count() == 9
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


def test_tab5_extract_browse_dir_signal_group_and_guide_sync(qtbot, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QFileDialog

    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    project, _ = build_synthetic_comm_project(tmp_path)

    sys_dir = tmp_path / "ui_extract" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>GrpSig1</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>GrpSig2</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL-GROUP><SHORT-NAME>UI_E2E_Grp</SHORT-NAME>
                    <SYSTEM-SIGNAL-REFS>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/GrpSig1</SYSTEM-SIGNAL-REF>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/GrpSig2</SYSTEM-SIGNAL-REF>
                    </SYSTEM-SIGNAL-REFS>
                  </SYSTEM-SIGNAL-GROUP>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>GrpSig1_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/GrpSig1</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>GrpSig2_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/GrpSig2</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL-GROUP><SHORT-NAME>UI_E2E_Grp_ISig</SHORT-NAME>
                    <SYSTEM-SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Signal/UI_E2E_Grp</SYSTEM-SIGNAL-GROUP-REF>
                    <I-SIGNAL-REFS>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/GrpSig1_oECU</I-SIGNAL-REF>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/GrpSig2_oECU</I-SIGNAL-REF>
                    </I-SIGNAL-REFS>
                  </I-SIGNAL-GROUP>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL-I-PDU><SHORT-NAME>UiGrpMsg_Tx</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>GrpSig1</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/GrpSig1_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>GrpSig2</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/GrpSig2_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>UI_E2E_Map</SHORT-NAME><I-SIGNAL-GROUP-REF DEST="I-SIGNAL-GROUP">/ISignal/UI_E2E_Grp_ISig</I-SIGNAL-GROUP-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                  </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Frames</SHORT-NAME><ELEMENTS>
                  <CAN-FRAME-TRIGGERING><SHORT-NAME>UiGrpMsg_Frame</SHORT-NAME>
                    <FRAME-IDENTIFIER>0x412</FRAME-IDENTIFIER>
                    <FRAME-LENGTH>8</FRAME-LENGTH>
                    <CAN-IPDU-REF DEST="I-SIGNAL-I-PDU">/PDU/UiGrpMsg_Tx</CAN-IPDU-REF>
                  </CAN-FRAME-TRIGGERING>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()
    wb.select_tab(4)
    tab = wb.dbc_tab

    # Switching to System Extract mode updates label, enables editable ECU box, and routes browse_btn to getExistingDirectory
    assert tab.file_row_label.text() == "DBC 文件:"
    tab.rb_extract.setChecked(True)
    assert tab.file_row_label.text() == "Extract 目录:"
    assert tab.ecu_combo.isEditable() is True
    assert tab.chk_include_diag.isEnabled() is False

    dir_calls = []
    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *_a, **_kw: (dir_calls.append(True) or str(sys_dir.parent)))
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *_a, **_kw: (_ for _ in ()).throw(AssertionError("Must not call getOpenFileName in Extract mode")))
    tab.browse_btn.click()
    assert dir_calls == [True]
    assert tab.ecu_combo.count() >= 1  # fallback "ECU" populated

    tab.preview_btn.click()
    cats = [tab.preview_table.item(r, 2).text() for r in range(tab.preview_table.rowCount())]
    names = [tab.preview_table.item(r, 3).text() for r in range(tab.preview_table.rowCount())]
    assert "SIG_GRP" in cats
    assert "UI_E2E_Grp" in names
    assert tab.apply_btn.isEnabled() is True

    tab.apply_btn.click()
    wb.select_tab(5)
    grp_names = [wb.signal_group_tab.group_table.item(r, 0).text() for r in range(wb.signal_group_tab.group_table.rowCount())]
    assert "UI_E2E_Grp" in grp_names
    grp_row = next(g for g in wb.service.list_signal_group_rows() if g.group_name == "UI_E2E_Grp")
    assert grp_row.member_signals == ["GrpSig1", "GrpSig2"]

    # Verify guide Markdown has no stray line numbers and includes 9 tabs, 42 diagnostics & 15 solving families
    guide_md = CommunicationGuideDialog._load_guide_markdown()
    assert "155\t" not in guide_md
    assert "System Extract" in guide_md
    assert "42 项" in guide_md
    assert "15 类" in guide_md
    assert "一键修复" in guide_md
    assert "CanNm" in guide_md
    assert "IpduM" in guide_md
    assert "SecOC" in guide_md
    assert "PNC" in guide_md


def test_tab3_swc_port_column_tab6_ipdu_group_safety_and_tab7_polling_dirty(qtbot, tmp_path, monkeypatch):
    """P1-#4 Tab 3 SWC port column, P1-#6 Tab 6 IPduGroup selection gating/display, P0-#2 Tab 7 polling dirty flag."""
    from tests.core.test_communication_service import _add_container, _set_p, _set_r
    from tests.core.test_communication_mailbox import _iter_def

    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)

    project, mods = build_synthetic_comm_project(tmp_path)

    # 1. Setup System Extract SR mapping matched via SystemSignal (com_signal="")
    sys_dir = tmp_path / "sw_extract" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "FlatExtract.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>SysGearReq</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>SwcMapping</SHORT-NAME><ELEMENTS>
                  <SENDER-RECEIVER-TO-SIGNAL-MAPPING><SHORT-NAME>MapGear</SHORT-NAME>
                    <DATA-ELEMENT-IREF>
                      <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Comp/MotorCtrl</CONTEXT-COMPONENT-REF>
                      <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/Swc/MotorCtrl/RpGearReq</CONTEXT-PORT-REF>
                      <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/If/IfGear/Val</TARGET-DATA-PROTOTYPE-REF>
                    </DATA-ELEMENT-IREF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/SysGearReq</SYSTEM-SIGNAL-REF>
                  </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )
    setattr(project, "communication_extract_sync_dir", str(sys_dir.parent))
    com_cfg = mods["Com"].containers[0]
    sig_rx = next(c for c in com_cfg.sub_containers if c.short_name == "VCU_GearSelectorReq")
    sig_rx.set_reference_value(
        "ComSystemTemplateSystemSignalRef",
        "/Signal/SysGearReq",
        f"{sig_rx.definition_ref}/ComSystemTemplateSystemSignalRef",
    )

    # 2. Setup ComIPduGroup with reverse ComIPdu.ComIPduGroupRef
    _add_container(com_cfg, "MCU_Grp_Tx", "/MICROSAR/Com/ComConfig/ComIPduGroup")
    ipdu_tx = next(c for c in com_cfg.sub_containers if c.short_name == "MCU_Status_Tx")
    _set_r(ipdu_tx, "ComIPduGroupRef", "/ActiveEcuC/Com/ComConfig/MCU_Grp_Tx")

    # 3. Setup Can with existing HOH/Filter but POLLING missing CanMainFunctionRWPeriodRef
    can_cfg = mods["Can"]
    config_set = can_cfg.containers[0]
    ctrl = config_set.sub_containers[0]
    _set_p(ctrl, "CanRxProcessing", "POLLING", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(ctrl, "CanTxProcessing", "POLLING", "ECUC-ENUMERATION-PARAM-DEF")
    general = _add_container(can_cfg, "CanGeneral", "/MICROSAR/Can/CanGeneral")
    _add_container(general, "CanMainFunctionRWPeriods_0", "/MICROSAR/Can/CanGeneral/CanMainFunctionRWPeriods")
    tx_hoh = _add_container(config_set, "CanIfHthCfg_0_Hoh", "/MICROSAR/Can/CanConfigSet/CanHardwareObject")
    _set_p(tx_hoh, "CanObjectType", "TRANSMIT", "ECUC-ENUMERATION-PARAM-DEF")
    rx_hoh = _add_container(config_set, "CanIfHrhCfg_0_Hoh", "/MICROSAR/Can/CanConfigSet/CanHardwareObject")
    _set_p(rx_hoh, "CanObjectType", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _add_container(rx_hoh, "CanIfHrhCfg_0_Flt", "/MICROSAR/Can/CanConfigSet/CanHardwareObject/CanHwFilter")
    project.resolve_all_references(force=True)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    # Tab 3 column 10 shows SWC port
    wb.select_tab(2)
    tab3 = wb.signals_tab
    assert tab3.table.columnCount() == 11
    rx_sig_row = next(
        r for r in range(tab3.table.rowCount())
        if tab3.table.item(r, 0).text() == "VCU_GearSelectorReq"
    )
    assert tab3.table.item(rx_sig_row, 10).text() == "MotorCtrl/RpGearReq"

    # Tab 6 selecting IPdu group shows member_ipdus and disables signal-group actions
    wb.select_tab(5)
    tab6 = wb.signal_group_tab
    grp_row = next(
        r for r in range(tab6.group_table.rowCount())
        if tab6.group_table.item(r, 0).text() == "MCU_Grp_Tx"
    )
    tab6.group_table.selectRow(grp_row)
    assert tab6.locate_grp_btn.isEnabled() is True
    assert tab6.assign_btn.isEnabled() is False
    assert tab6.remove_btn.isEnabled() is False
    assert tab6.bind_e2e_btn.isEnabled() is False
    assert tab6.delete_grp_btn.isEnabled() is False
    assert tab6.member_table.rowCount() == 1
    assert tab6.member_table.item(0, 0).text() == "MCU_Status_Tx"

    # Tab 7 polling-only apply marks wb.has_edits True
    assert wb.has_edits is False
    wb.select_tab(6)
    tab7 = wb.can_mailbox_tab
    tab7.preview_btn.click()
    assert tab7.apply_btn.isEnabled() is True
    tab7.apply_btn.click()
    assert wb.has_edits is True
    assert all(
        "CanMainFunctionRWPeriodRef" in h.reference_values
        for h in _iter_def(can_cfg, "CanHardwareObject")
    )


def test_tab8_cannm_editor_and_revert(qtbot, tmp_path, monkeypatch):
    import pytest
    from autosar_configurator.ui.dialogs.communication_advanced_tabs import Qt
    from tests.core.test_communication_cannm_gw import _attach_cannm_module

    warn_calls = []
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: warn_calls.append(_a) or QMessageBox.Ok)

    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(7)
    assert wb.tabs.currentIndex() == 7
    tab = wb.cannm_tab
    assert not tab.empty_label.isVisible()

    # Global config update
    tab.spin_main_period_ms.setValue(10.0)
    tab.chk_bus_load_reduction.setChecked(True)
    tab.apply_global_btn.click()
    ginfo = wb.service.get_cannm_global_config()
    assert ginfo is not None and ginfo.main_function_period_sec == pytest.approx(0.01)
    assert ginfo.bus_load_reduction_enabled is True

    # Add channel
    tab.edit_channel_name.setText("CanNmCh_UI")
    c_idx = tab.combo_comm_channel.findText("CN_CAN00", Qt.MatchContains)
    assert c_idx >= 0
    tab.combo_comm_channel.setCurrentIndex(c_idx)
    tab.spin_node_id.setValue(0x33)
    tab.combo_nid_pos.setCurrentIndex(tab.combo_nid_pos.findData("CANNM_PDU_BYTE_0"))
    tab.combo_cbv_pos.setCurrentIndex(tab.combo_cbv_pos.findData("CANNM_PDU_BYTE_1"))
    tab.combo_rx_pdu.setCurrentIndex(tab.combo_rx_pdu.findText("NM_Rx_Pdu"))
    tab.combo_tx_pdu.setCurrentIndex(tab.combo_tx_pdu.findText("NM_Tx_Pdu"))
    tab.spin_msg_cycle_ms.setValue(100.0)
    tab.btn_add_channel.click()

    assert not warn_calls
    assert tab.table.rowCount() == 1
    assert wb.service.list_cannm_channel_rows()[0].node_id == 0x33

    # Update & delete channel
    tab.table.selectRow(0)
    tab.spin_msg_cycle_ms.setValue(200.0)
    tab.btn_update_channel.click()
    assert wb.service.list_cannm_channel_rows()[0].msg_cycle_time_ms == pytest.approx(200.0)

    tab.table.selectRow(0)
    tab.delete_channel_btn.click()
    assert tab.table.rowCount() == 0

    # Re-add and verify Revert restores initial empty snapshot
    tab.edit_channel_name.setText("CanNmCh_Temp")
    tab.btn_add_channel.click()
    assert tab.table.rowCount() == 1
    wb.revert_btn.click()
    assert wb.service.list_cannm_channel_rows() == []


def test_tab4_com_gw_subtab_1_to_n_workflow(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.ui.dialogs.communication_advanced_tabs import Qt
    from tests.core.test_communication_cannm_gw import (
        _add_gw_signals_and_group,
        _attach_com_gw_bswmd,
    )

    warn_calls = []
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: warn_calls.append(_a) or QMessageBox.Ok)

    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_com_gw_bswmd(project)
    _add_gw_signals_and_group(project)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(3)
    assert wb.pdur_tab.sub_tabs.count() == 2
    wb.pdur_tab.show_com_gw_subtab()
    assert wb.pdur_tab.sub_tabs.currentIndex() == 1

    gw = wb.pdur_tab.com_gw_widget
    gw.edit_mapping_name.setText("Gw_UI_Fan")
    s_idx = gw.combo_src_signal.findText("VCU_GearSelectorReq", Qt.MatchStartsWith)
    d1_idx = gw.combo_dest_signal.findText("MCU_GearEcho  (", Qt.MatchStartsWith)
    assert s_idx >= 0 and d1_idx >= 0
    gw.combo_src_signal.setCurrentIndex(s_idx)
    gw.combo_dest_signal.setCurrentIndex(d1_idx)
    gw.btn_add_mapping.click()

    assert not warn_calls
    assert gw.table.rowCount() == 1
    assert "MINIMALSIGNALPROCESSING" in gw.gw_status_label.text()

    # Add second destination branch (1-to-N)
    gw.table.selectRow(0)
    d2_idx = gw.combo_dest_signal.findText("GrpTxGear  (", Qt.MatchStartsWith)
    assert d2_idx >= 0
    gw.combo_dest_signal.setCurrentIndex(d2_idx)
    gw.btn_add_dest.click()
    assert gw.table.rowCount() == 2

    # Remove GrpTxGear branch
    grp_row = next(idx for idx, r in enumerate(gw._visible_rows) if r.dest_signal_name == "GrpTxGear")
    gw.table.selectRow(grp_row)
    gw.remove_dest_btn.click()
    assert gw.table.rowCount() == 1
    assert gw._visible_rows[0].dest_signal_name == "MCU_GearEcho"


def test_solving_dialog_banner_apply_revert_and_undo_redo(qtbot, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QApplication
    from autosar_configurator.core.communication import apply_comm_solving
    from autosar_configurator.ui.dialogs.communication_advanced_tabs import CommSolvingDialog, Qt
    from tests.core.test_communication_cannm_gw import (
        _add_gw_signals_and_group,
        _attach_cannm_module,
        _attach_com_gw_bswmd,
    )
    from tests.core.test_communication_solving import _add_com_main_functions
    from tests.core.test_communication_service import _set_p

    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)

    project, mods = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)
    _attach_com_gw_bswmd(project)
    _add_gw_signals_and_group(project)
    _add_com_main_functions(project, tx_sec=0.01, rx_sec=0.01)

    svc_setup = CommunicationWorkbenchService(project)
    svc_setup.update_cannm_global_config(main_function_period_ms=10.0)
    svc_setup.add_cannm_channel(
        channel_name="CanNmCh_UI",
        comm_channel_ref="CN_CAN00",
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_0",
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )
    svc_setup.add_com_gw_mapping(
        mapping_name="Gw_Dis",
        source_signal_ref="VCU_GearSelectorReq",
        dest_signal_refs=["MCU_GearEcho"],
        enable_gateway=False,
    )
    com_root = mods["Com"].containers[0]
    ipdu_tx = next(c for c in com_root.sub_containers if c.short_name == "MCU_Status_Tx")
    _set_p(ipdu_tx.sub_containers[0].sub_containers[0].sub_containers[0], "ComTxModeTimePeriod", 0.025, "ECUC-FLOAT-PARAM-DEF")

    # 1) Workbench health banner + selective apply + full apply + reject revert
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.btn_solve_issues.isVisible()
    assert "一键修复" in wb.btn_solve_issues.text()

    dlg = CommSolvingDialog(wb.service, wb)
    qtbot.addWidget(dlg)
    initial_rows = dlg.table.rowCount()
    assert initial_rows >= 3

    dlg.deselect_all_btn.click()
    dlg.table.item(0, 0).setCheckState(Qt.Checked)
    dlg._on_apply()
    assert dlg.result is not None and dlg.result.applied_count == 1

    wb.has_edits = True
    wb.reload_all()

    dlg2 = CommSolvingDialog(wb.service, wb)
    qtbot.addWidget(dlg2)
    assert dlg2.table.rowCount() == initial_rows - 1
    dlg2._on_apply()
    wb.reload_all()

    assert not wb.btn_solve_issues.isVisible()
    assert wb.service.plan_comm_solving().actions == []

    # Cancel/reject rolls back all edits cleanly
    wb.reject()
    assert wb.service.plan_comm_solving().actions

    # 2) MainWindow integration -> ReplaceMultipleModulesCommand Undo/Redo
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    def _accept_solve(self_dlg):
        res = apply_comm_solving(self_dlg.service)
        assert res.applied_count >= 3
        self_dlg.has_edits = True
        return 1

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _accept_solve)
        win.home_dashboard.tool_comm_btn.click()

    QApplication.processEvents()
    assert win.undo_stack.count() == 1
    assert isinstance(win.undo_stack.command(0), ReplaceMultipleModulesCommand)
    assert CommunicationWorkbenchService(project).plan_comm_solving().actions == []

    win.undo_stack.undo()
    undone_codes = {d.code for d in CommunicationWorkbenchService(project).collect_diagnostics()}
    assert {"COM_PERIOD_NOT_MULTIPLE", "CANNM_NID_CBV_CONFLICT", "COM_GW_DISABLED"}.issubset(undone_codes)

    win.undo_stack.redo()
    assert CommunicationWorkbenchService(project).plan_comm_solving().actions == []


def test_problems_activation_routes_to_cannm_tab8_and_com_gw_subtab(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    project, _ = build_synthetic_comm_project(tmp_path)
    from tests.core.test_communication_cannm_gw import _attach_cannm_module

    _attach_cannm_module(project, tmp_path)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    seen = []

    def _capture_tabs(self_dlg):
        seen.append((self_dlg.tabs.currentIndex(), self_dlg.pdur_tab.sub_tabs.currentIndex()))
        return 0

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _capture_tabs)
        win.impact_problems_controller._on_problem_activated(
            ValidationMessage(
                severity=ValidationSeverity.ERROR,
                message="CanNm NID/CBV overlap",
                rule_name="CommunicationRule",
                container_path="/CanNm/CanNmGlobalConfig/Ch0",
                details="workbench_tab=7; code=CANNM_NID_CBV_CONFLICT",
            )
        )
        win.impact_problems_controller._on_problem_activated(
            ValidationMessage(
                severity=ValidationSeverity.WARNING,
                message="GW bit size mismatch",
                rule_name="CommunicationRule",
                container_path="/Com/ComConfig/Gw0",
                details="workbench_tab=3; code=COM_GW_SIZE_MISMATCH",
            )
        )

    assert seen[0][0] == 7
    assert seen[1] == (3, 1)


def test_tab8_pnc_subtab_crud_matrix_and_revert(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)
    from tests.core.test_communication_pnc import _setup_pnc_project

    project, _ = _setup_pnc_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(7, diagnostic_code="CANNM_PNC_MASK_MISMATCH")
    assert wb.cannm_tab.sub_tabs.currentIndex() == 1
    pnc = wb.cannm_tab.pnc_widget
    pnc.chk_pn_eira.setChecked(True)
    pnc.spin_pn_offset.setValue(2)
    pnc.spin_pn_length.setValue(6)
    pnc.chk_comm_pnc_support.setChecked(True)
    pnc.apply_info_btn.click()

    pnc.edit_pnc_name.setText("ComMPnc_16")
    pnc.spin_pnc_id.setValue(16)
    pnc.edit_channels.setText("CN_CAN00")
    pnc.edit_ipdu_groups.setText("ComIPduGroup_Pnc16")
    pnc.btn_add_pnc.click()

    assert wb.has_edits is True
    assert pnc.pnc_table.rowCount() == 1
    assert pnc.matrix_table.rowCount() == 6
    # Byte 0 (NM Byte 2) Bit 0 should be checked after add + auto sync_mask
    assert pnc.matrix_table.item(0, 2).checkState() == Qt.Checked

    # Toggle vector Byte 0 Bit 1 directly via interactive matrix cell -> sets FilterMask bit
    pnc.matrix_table.item(0, 3).setCheckState(Qt.Checked)
    assert wb.service.get_cannm_pnc_info().filter_mask_bytes[0] & 0x02

    # Sync mask aligns back to exact active ComMPnc IDs
    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    with monkeypatch.context() as mp:
        mp.setattr(AutoFixConfirmDialog, "exec", lambda _self: _QDialog.Accepted)
        pnc.sync_mask_btn.click()
    assert wb.service.get_cannm_pnc_info().filter_mask_bytes[0] == 0x01

    wb._on_revert()
    assert pnc.pnc_table.rowCount() == 0


def test_tab9_ipdum_secoc_subtabs_bitgrid_chain_and_revert(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)
    from tests.core.test_communication_ipdum_secoc import _attach_ipdum_module, _attach_secoc_and_csm

    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    _attach_secoc_and_csm(project, tmp_path)

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    # Tab 9 -> IpduM sub-tab
    wb.select_tab(8, diagnostic_code="IPDUM_BROKEN_REF")
    assert wb.ipdum_secoc_tab.sub_tabs.currentIndex() == 0
    ipdum_w = wb.ipdum_secoc_tab.ipdum_widget
    ipdum_w.chk_static_part_exists.setChecked(True)
    ipdum_w.apply_global_btn.click()

    ipdum_w.edit_pathway_name.setText("UI_TxMux")
    ipdum_w.combo_direction.setCurrentText("TX")
    ipdum_w.combo_mux_pdu.setEditText("MuxOut_Pdu")
    ipdum_w.combo_byte_order.setCurrentText("LITTLE_ENDIAN")
    ipdum_w.spin_selector_pos.setValue(0)
    ipdum_w.spin_selector_len.setValue(8)
    ipdum_w.combo_static_pdu.setEditText("MuxStatic_Pdu")
    ipdum_w.edit_static_segments.setText("8:8")
    ipdum_w.btn_add_pathway.click()

    ipdum_w.table.selectRow(0)
    ipdum_w.edit_dyn_part_name.setText("UI_Dyn0")
    ipdum_w.spin_dyn_selector_val.setValue(0)
    ipdum_w.combo_dyn_pdu.setEditText("MuxDyn0_Pdu")
    ipdum_w.edit_dyn_segments.setText("16:16")
    ipdum_w.btn_add_dynamic_part.click()

    assert ipdum_w.table.rowCount() == 1
    assert ipdum_w.bitgrid_table.rowCount() == 8

    # Tab 9 -> SecOC sub-tab
    wb.select_tab(8, diagnostic_code="SECOC_PDUR_CHAIN_INCOMPLETE")
    assert wb.ipdum_secoc_tab.sub_tabs.currentIndex() == 1
    sec_w = wb.ipdum_secoc_tab.secoc_widget
    sec_w.edit_name.setText("UI_SecOC_Tx")
    sec_w.combo_direction.setCurrentText("TX")
    sec_w.spin_data_id.setValue(77)
    sec_w.combo_auth_pdu.setEditText("SecTx_Auth")
    sec_w.combo_secured_pdu.setEditText("SecTx_Secured")
    sec_w.combo_csm_job.setEditText("CsmJob_MacGen")
    sec_w.btn_add.click()

    assert sec_w.table.rowCount() == 1
    sec_w.table.selectRow(0)
    sec_w.combo_chain_com_ipdu.setEditText("Com_SecTx_Ipdu")
    sec_w.combo_chain_canif_pdu.setEditText("CanIf_SecTx_Msg")
    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    with monkeypatch.context() as mp:
        mp.setattr(AutoFixConfirmDialog, "exec", lambda _self: _QDialog.Accepted)
        sec_w.wire_chain_btn.click()

    rows = {r.name: r for r in wb.service.list_secoc_pdu_rows()}
    assert rows["UI_SecOC_Tx"].pdur_chain_complete is True

    wb._on_revert()
    assert wb.service.list_ipdum_pathway_rows() == []
    assert wb.service.list_secoc_pdu_rows() == []


def test_tab5_dbc_derive_ipdum_checkbox_and_extract_visibility(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)
    from tests.core.test_communication_ipdum_secoc import _attach_ipdum_module

    dbc_file = tmp_path / "ui_mux.dbc"
    dbc_file.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        'BO_ 600 UI_Mux_Msg: 8 MCU\n'
        ' SG_ UiSel M : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ UiDyn0 m0 : 8|8@1+ (1,0) [0|255] "" VCU\n',
        encoding="utf-8",
    )

    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(4)
    dbc_tab = wb.dbc_tab
    assert dbc_tab.chk_derive_ipdum.isChecked() is True
    assert dbc_tab.chk_derive_ipdum.isVisible() is True

    # Switching to System Extract hides/disables chk_derive_ipdum; switching back re-enables it
    dbc_tab.rb_extract.setChecked(True)
    assert dbc_tab.chk_derive_ipdum.isEnabled() is False
    dbc_tab.rb_dbc.setChecked(True)
    assert dbc_tab.chk_derive_ipdum.isEnabled() is True

    dbc_tab.edit_dbc_path.setText(str(dbc_file))
    dbc_tab._load_dbc_metadata()
    idx_ecu = dbc_tab.ecu_combo.findText("MCU")
    if idx_ecu >= 0:
        dbc_tab.ecu_combo.setCurrentIndex(idx_ecu)
    dbc_tab.preview_btn.click()
    assert dbc_tab._current_plan is not None and dbc_tab._current_plan.derive_ipdum is True
    dbc_tab.apply_btn.click()
    assert any(r.pathway_name == "UI_Mux_Msg_Tx_IpduM" for r in wb.service.list_ipdum_pathway_rows())


def test_problems_activation_routes_to_pnc_ipdum_secoc_and_solving_undo(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)

    from tests.core.test_communication_ipdum_secoc import _attach_ipdum_module, _attach_secoc_and_csm
    from tests.core.test_communication_pnc import _setup_pnc_project

    project, svc = _setup_pnc_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    _attach_secoc_and_csm(project, tmp_path)
    svc.update_ipdum_global_config(static_part_exists=True)  # triggers IPDUM_STATIC_FLAG_MISMATCH with dynamic-only pathway
    svc.add_ipdum_pathway(
        pathway_name="TxMux_UI",
        direction="TX",
        mux_pdu_ref="MuxOut_Pdu",
        selector_position=0,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        dynamic_parts=[("D0", "MuxDyn0_Pdu", 0, [(8, 8)])],
    )
    svc.update_cannm_pnc_info(pn_info_offset=0, pn_info_length=8, comm_pnc_support=True)  # CANNM_PNC_OFFSET_OVERLAP

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    # 1) Verify Problems activation sub-tab routing (Tab 8 PNC, Tab 9 IpduM, Tab 9 SecOC, Tab 9 SecOC HandleId)
    routed = []

    def _capture(self_dlg):
        routed.append((
            self_dlg.tabs.currentIndex(),
            self_dlg.cannm_tab.sub_tabs.currentIndex(),
            self_dlg.ipdum_secoc_tab.sub_tabs.currentIndex(),
        ))
        return 0

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _capture)
        for msg in (
            ValidationMessage(
                severity=ValidationSeverity.ERROR,
                message="PNC offset overlap",
                rule_name="CommunicationRule",
                container_path="/CanNm/CanNmGlobalConfig/CanNmPnInfo",
                details="workbench_tab=7; code=CANNM_PNC_OFFSET_OVERLAP; module=CanNm",
            ),
            ValidationMessage(
                severity=ValidationSeverity.WARNING,
                message="IpduM static flag mismatch",
                rule_name="CommunicationRule",
                container_path="/IpduM/IpduMGeneral",
                details="workbench_tab=8; code=IPDUM_STATIC_FLAG_MISMATCH; module=IpduM",
            ),
            ValidationMessage(
                severity=ValidationSeverity.ERROR,
                message="SecOC freshness trunc invalid",
                rule_name="CommunicationRule",
                container_path="/SecOC/SecOC_Tx",
                details="workbench_tab=8; code=SECOC_FRESHNESS_TRUNC_INVALID; module=SecOC",
            ),
            ValidationMessage(
                severity=ValidationSeverity.ERROR,
                message="SecOC duplicate HandleId",
                rule_name="CommunicationRule",
                container_path="/SecOC/SecOC_Tx/SecOCTxSecuredPdu",
                details="workbench_tab=8; code=HANDLE_ID_DUPLICATE; module=SecOC",
            ),
        ):
            win.impact_problems_controller._on_problem_activated(msg)

    assert routed[0][:2] == (7, 1)
    assert (routed[1][0], routed[1][2]) == (8, 0)
    assert (routed[2][0], routed[2][2]) == (8, 1)
    assert (routed[3][0], routed[3][2]) == (8, 1)

    # 2) Execute Solving inside modal workbench -> push to undo stack -> verify Undo / Redo
    from autosar_configurator.ui.dialogs.communication_advanced_tabs import CommSolvingDialog

    def _auto_accept_solving(self_solving):
        self_solving._on_apply()
        return 1

    with monkeypatch.context() as mp:
        mp.setattr(CommSolvingDialog, "exec", _auto_accept_solving)

        def _accept_wb_after_solving(self_wb):
            self_wb._on_open_solving_dialog()
            assert self_wb.has_edits is True
            return 1

        mp.setattr(CommunicationWorkbench, "exec", _accept_wb_after_solving)
        win._launch_communication_workbench()

    assert CommunicationWorkbenchService(project).get_ipdum_global_config().static_part_exists is False
    assert CommunicationWorkbenchService(project).get_cannm_pnc_info().pn_info_offset >= 2

    win.undo_stack.undo()
    assert CommunicationWorkbenchService(project).get_ipdum_global_config().static_part_exists is True
    assert CommunicationWorkbenchService(project).get_cannm_pnc_info().pn_info_offset == 0

    win.undo_stack.redo()
    assert CommunicationWorkbenchService(project).get_ipdum_global_config().static_part_exists is False
    assert CommunicationWorkbenchService(project).get_cannm_pnc_info().pn_info_offset >= 2


def test_tab5_incremental_update_subtab_review_audit_and_undo_redo(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)

    from autosar_configurator.core.communication import apply_dbc_sync, plan_dbc_sync
    from tests.core.test_communication_update_workflow import _write_dbc_v1, _write_dbc_v2

    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    dbc1 = _write_dbc_v1(tmp_path / "ui_v1.dbc")
    dbc2 = _write_dbc_v2(tmp_path / "ui_v2.dbc")

    # Seed v1 + manual local edits
    apply_dbc_sync(project, plan_dbc_sync(project, dbc1, ecu_node="MCU"))
    svc.update_message_properties("Msg_Keep_Tx", "Msg_Keep_Tx", cycle_time_ms=35.0)
    svc.update_signal_properties("Sig_Conflict", init_value="42")

    # 1) Direct CommunicationWorkbench Tab 5 Update sub-tab + revert test
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    wb.select_tab(4)
    assert wb.dbc_tab.sub_tabs.count() == 2
    assert hasattr(wb.dbc_tab, "chk_derive_ipdum")
    wb.dbc_tab.show_update_subtab()
    assert wb.dbc_tab.sub_tabs.currentIndex() == 1

    upd = wb.dbc_tab.update_widget
    upd.edit_source_path.setText(str(dbc2))
    upd._load_source_metadata()
    idx_ecu = upd.ecu_combo.findText("MCU")
    if idx_ecu >= 0:
        upd.ecu_combo.setCurrentIndex(idx_ecu)
    upd.preview_btn.click()

    assert upd.item_table.rowCount() >= 5
    # Verify conflict row populates 3-column field diff table (Base | Active | New)
    conf_row = next(
        r for r in range(upd.item_table.rowCount())
        if "Sig_Conflict" in upd.item_table.item(r, 3).text()
    )
    upd.item_table.selectRow(conf_row)
    assert upd.field_table.rowCount() >= 1
    assert upd.field_table.item(0, 1).text() == "0"
    assert upd.field_table.item(0, 2).text() == "42"
    assert upd.field_table.item(0, 3).text() == "77"

    md_report = wb.service.format_update_audit_report(upd._current_plan)
    assert "Sig_Conflict" in md_report

    from autosar_configurator.ui.dialogs.communication_update_tab import UpdateAuditReportDialog

    upd.apply_btn.click()
    assert wb.has_edits is True
    assert upd._last_result is not None
    assert upd._last_result.added_messages == 1
    assert any("[ADD] 报文 Msg_Added" in line for line in upd._last_result.audit_log)
    assert upd._last_applied_plan is not None
    # Verify post-apply preview table refreshed cleanly while preserving the applied plan for reporting
    assert upd._current_plan is not None and upd._current_plan is not upd._last_applied_plan
    assert all(
        it.change_kind in ("local_preserved", "unchanged", "local_only")
        for it in upd._current_plan.items
    )
    assert not any(
        "新增" in upd.item_table.item(r, 2).text() or "三方冲突" in upd.item_table.item(r, 2).text()
        for r in range(upd.item_table.rowCount())
    )
    captured_reports = []
    with monkeypatch.context() as mp_dlg:
        mp_dlg.setattr(
            UpdateAuditReportDialog,
            "exec",
            lambda self_dlg: (captured_reports.append(self_dlg.report_md), 0)[1],
        )
        upd.report_btn.click()
    assert len(captured_reports) == 1
    assert "## 执行结果" in captured_reports[0]
    assert "- 报文：+1 新增" in captured_reports[0]
    assert any(m.name == "Msg_Added_Tx" for m in wb.service.list_message_rows())
    assert next(s for s in wb.service.list_signal_rows() if s.signal_name == "Sig_Conflict").init_value == "42"

    # Revert restores BOTH ECUC & comm_matrix_baseline cleanly
    wb._on_revert()
    assert not any(m.name == "Msg_Added_Tx" for m in wb.service.list_message_rows())

    # 2) MainWindow Undo/Redo integration for Update Workflow + baseline
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    def _apply_update_in_modal(self_wb):
        self_wb.dbc_tab.show_update_subtab()
        u = self_wb.dbc_tab.update_widget
        u.edit_source_path.setText(str(dbc2))
        u._load_source_metadata()
        idx = u.ecu_combo.findText("MCU")
        if idx >= 0:
            u.ecu_combo.setCurrentIndex(idx)
        u._on_preview_update()
        # Accept the Signal Conflict via UI combo/override
        for r in range(u.item_table.rowCount()):
            if "Sig_Conflict" in u.item_table.item(r, 3).text():
                cb = u.item_table.cellWidget(r, 0)
                cb.setCurrentIndex(cb.findData("accept_new"))
                break
        u._on_apply_update()
        assert u._last_applied_plan is not None
        assert u._last_result is not None
        assert u._current_plan is not u._last_applied_plan
        modal_report = self_wb.service.format_update_audit_report(u._last_applied_plan, u._last_result)
        assert "Sig_Conflict" in modal_report
        assert "## 执行结果" in modal_report
        self_wb.has_edits = True
        return 1

    with monkeypatch.context() as mp:
        mp.setattr(CommunicationWorkbench, "exec", _apply_update_in_modal)
        win._launch_communication_workbench()

    assert next(s for s in CommunicationWorkbenchService(project).list_signal_rows() if s.signal_name == "Sig_Conflict").init_value == "77"
    assert any(
        m.get("name") == "Msg_Added"
        for m in (CommunicationWorkbenchService(project).get_comm_matrix_baseline() or {}).get("messages", {}).values()
    )

    win.undo_stack.undo()
    assert next(s for s in CommunicationWorkbenchService(project).list_signal_rows() if s.signal_name == "Sig_Conflict").init_value == "42"
    assert not any(
        m.get("name") == "Msg_Added"
        for m in (CommunicationWorkbenchService(project).get_comm_matrix_baseline() or {}).get("messages", {}).values()
    )

    win.undo_stack.redo()
    assert next(s for s in CommunicationWorkbenchService(project).list_signal_rows() if s.signal_name == "Sig_Conflict").init_value == "77"
    assert any(
        m.get("name") == "Msg_Added"
        for m in (CommunicationWorkbenchService(project).get_comm_matrix_baseline() or {}).get("messages", {}).values()
    )


def test_communication_guide_dialog_adapts_to_active_tab_and_subtabs(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.ui.dialogs.communication_guide_content import (
        FULL_GUIDE_KEY,
        GUIDE_TOPICS,
        get_guide_topic,
        resolve_guide_key,
    )

    # 1) All 13 workbench tab/sub-tab combinations resolve to 13 distinct targeted topics
    combos = [
        (0, 0),
        (1, 0),
        (2, 0),
        (3, 0),
        (3, 1),
        (4, 0),
        (4, 1),
        (5, 0),
        (6, 0),
        (7, 0),
        (7, 1),
        (8, 0),
        (8, 1),
    ]
    resolved_keys = [resolve_guide_key(t, s) for t, s in combos]
    assert len(set(resolved_keys)) == 13
    assert len(GUIDE_TOPICS) == 13
    for k in resolved_keys:
        title, md = get_guide_topic(k)
        assert title.strip()
        assert md.strip()
        assert "先懂原理" in md
        assert "影响什么功能" in md
        assert "操作步骤" in md
        assert "常见告警" in md

    project, _ = build_synthetic_comm_project(tmp_path)
    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    cases = [
        (0, None, "tab0", "CanControllerBaudRate", "CHANNEL_BROKEN_LINK"),
        (2, None, "tab2", "Motorola", "SIGNAL_BIT_OVERLAP"),
        (3, 0, "tab3_0", "PduRRoutingPath", "追加目的 (1对多)"),
        (3, 1, "tab3_1", "ComGwMapping", "COM_GW_SIZE_MISMATCH"),
        (4, 0, "tab4_0", "System Extract", "预览派生差异"),
        (4, 1, "tab4_1", "3-Way", "comm_matrix_baseline.json"),
        (7, 0, "tab7_0", "CanNmChannelConfig", "CANNM_NID_CBV_CONFLICT"),
        (7, 1, "tab7_1", "CanNmPnFilterMaskByte", "同步 Mask 掩码"),
        (8, 0, "tab8_0", "IpduMStaticPartExists", "IPDUM_SEGMENT_OVERLAP"),
        (8, 1, "tab8_1", "SecOCDataId", "一键补全 PduR 安全链路"),
    ]

    for tab_idx, sub_idx, expected_key, tok1, tok2 in cases:
        wb.select_tab(tab_idx)
        cur_w = wb.tabs.currentWidget()
        if sub_idx is not None and hasattr(cur_w, "sub_tabs"):
            cur_w.sub_tabs.setCurrentIndex(sub_idx)

        expected_title, _ = get_guide_topic(expected_key)
        assert wb.help_btn.text() == "使用说明 (?)"
        assert expected_title in wb.help_btn.toolTip()

        dlg = CommunicationGuideDialog(wb)
        qtbot.addWidget(dlg)
        assert dlg.current_guide_key == expected_key
        assert expected_title in dlg.windowTitle()
        rendered = dlg.browser.toPlainText()
        assert tok1 in rendered and tok2 in rendered

    # 2) Clicking wb.help_btn passes active context & switching full/other topics works
    wb.select_tab(4)
    wb.dbc_tab.show_update_subtab()
    opened = []
    with monkeypatch.context() as mp:
        mp.setattr(
            CommunicationGuideDialog,
            "exec",
            lambda self_dlg: (opened.append((self_dlg.current_guide_key, self_dlg.browser.toPlainText())), 0)[1],
        )
        wb.help_btn.click()
    assert len(opened) == 1
    assert opened[0][0] == "tab4_1"
    assert "3-Way" in opened[0][1]

    dlg = CommunicationGuideDialog(wb)
    qtbot.addWidget(dlg)
    assert dlg.current_guide_key == "tab4_1"
    assert dlg.full_guide_btn.text() == "查看完整手册"

    dlg.full_guide_btn.click()
    assert dlg.current_guide_key == FULL_GUIDE_KEY
    assert dlg.full_guide_btn.text() == "返回当前页签说明"
    assert "PropSeg + Seg1 + Seg2 + 3" in dlg.browser.toPlainText()

    dlg.full_guide_btn.click()
    assert dlg.current_guide_key == "tab4_1"
    assert "comm_matrix_baseline.json" in dlg.browser.toPlainText()

    idx_tab6 = dlg.topic_combo.findData("tab6")
    assert idx_tab6 >= 0
    dlg.topic_combo.setCurrentIndex(idx_tab6)
    assert dlg.current_guide_key == "tab6"
    assert "CanHwFilter" in dlg.browser.toPlainText()


def test_tab7_filter_not_covered_and_only_issues_filter(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.core.communication import apply_can_mailbox_sync, plan_can_mailbox_sync
    from autosar_configurator.core.communication.service import _iter_containers_by_def

    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *_a, **_kw: QMessageBox.Ok)

    project, mods = build_synthetic_comm_project(tmp_path)
    apply_can_mailbox_sync(project, plan_can_mailbox_sync(project))

    svc = CommunicationWorkbenchService(project)
    flt = _iter_containers_by_def(mods["Can"], "CanHwFilter")[0]
    svc._set_param("Can", flt, "CanHwFilterCode", 0x100, "ECUC-INTEGER-PARAM-DEF")
    svc._set_param("Can", flt, "CanHwFilterMask", 0x7FF, "ECUC-INTEGER-PARAM-DEF")

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.btn_fix_warnings.isVisible() is True
    assert "1 个链路/配置告警" in wb.btn_fix_warnings.text()

    # Clicking top warning jump selects Tab 7 and focuses only the failing filter item
    wb.btn_fix_warnings.click()
    assert wb.tabs.currentIndex() == 6

    tab7 = wb.can_mailbox_tab
    assert tab7.only_issues_check.isChecked() is True
    assert tab7.preview_table.rowCount() == 1
    assert "需更新" in tab7.preview_table.item(0, 0).text()
    assert tab7.apply_btn.isEnabled() is True
    assert wb.has_edits is False

    # Unchecking the filter reveals all unchanged existing items as well
    tab7.only_issues_check.setChecked(False)
    assert tab7.preview_table.rowCount() > 1
    statuses = [tab7.preview_table.item(r, 0).text() for r in range(tab7.preview_table.rowCount())]
    assert any("已存在 (正常)" in s for s in statuses)
    assert any("需更新" in s for s in statuses)

    # Re-enable issue-only filter and apply the fix directly from Tab 7
    tab7.only_issues_check.setChecked(True)
    assert tab7.preview_table.rowCount() == 1
    tab7.apply_btn.click()

    assert tab7.preview_table.rowCount() == 0
    assert tab7.apply_btn.isEnabled() is False
    assert wb.btn_fix_warnings.isVisible() is False
    assert wb.health_ok_label.isVisible() is True
    assert wb.has_edits is True

