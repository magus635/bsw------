"""Tests for unified AutoFixConfirmDialog across ProblemsView, RTE Workbench, and Comm Workbench."""
from unittest.mock import patch

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog

from autosar_configurator.core.communication.models import CommSolvingAction
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.generator.rte.workbench_service import (
    RteSchmDiagnostic,
    RteWorkbenchService,
)
from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import (
    AutoFixConfirmDialog,
    build_auto_fix_item_from_message,
    build_auto_fix_item_from_rte_diagnostic,
)


def _sample_comm_message() -> ValidationMessage:
    act = CommSolvingAction(
        action_id="pdu_len:/EcuC/Pdu_A",
        code="PDU_LENGTH_MISMATCH",
        severity="error",
        module_name="EcuC",
        container_path="/EcuC/EcucPduCollection/Pdu_A",
        workbench_tab=1,
        title="同步 EcuC PduLength",
        description="将 EcuC Pdu_A 的 PduLength 从 8 修改为 16 以匹配 CanIf DLC",
    )
    return ValidationMessage(
        severity=ValidationSeverity.ERROR,
        message="CanIf DLC (16) 与 EcuC PduLength (8) 不一致",
        rule_name="CommunicationRule",
        container_path="/EcuC/EcucPduCollection/Pdu_A",
        parameter_name="PduLength",
        details="workbench_tab=1; code=PDU_LENGTH_MISMATCH; module=EcuC",
        suggested_fix="将 PduLength 对齐为 16 字节",
        solving_action_id=f"comm:{act.action_id}",
        solving_action_label=f"⚡ {act.title}",
        solving_payload=act,
    )


def _sample_rte_message() -> ValidationMessage:
    diag = RteSchmDiagnostic(
        severity="warning",
        code="BSW_EA_MISSING",
        message="BSW 模块 Com 缺少 2 个 ExclusiveArea 临界区配置",
        container_path="/Rte/Com",
        workbench_tab=1,
        suggested_fix="在 Rte/Com 下补齐缺失的 RteBswExclusiveAreaImpl",
        solving_action_id="sync_missing_ea",
        solving_action_label="⚡ 同步缺失临界区",
    )
    return ValidationMessage(
        severity=ValidationSeverity.WARNING,
        message=diag.message,
        rule_name="RteSchmRule",
        container_path=diag.container_path,
        details="workbench_tab=1; code=BSW_EA_MISSING",
        suggested_fix=diag.suggested_fix,
        solving_action_id=diag.solving_action_id,
        solving_action_label=diag.solving_action_label,
        solving_payload=diag,
    )


def test_single_auto_fix_dialog_shows_cause_plan_and_risk(qtbot):
    item = build_auto_fix_item_from_message(_sample_comm_message())
    dlg = AutoFixConfirmDialog([item], batch=False)
    qtbot.addWidget(dlg)

    assert dlg.table is None
    detail = dlg.detail_view.toPlainText()
    assert "【问题发生原因】" in detail
    assert "CanIf DLC (16) 与 EcuC PduLength (8) 不一致" in detail
    assert "【修复方案与预期变更】" in detail
    assert "将 EcuC Pdu_A 的 PduLength 从 8 修改为 16" in detail
    assert "【风险与注意事项】" in detail
    assert "Ctrl+Z" in detail
    assert dlg.confirm_btn.isEnabled()
    assert dlg.selected_items() == [item]


def test_batch_auto_fix_dialog_per_item_details_and_selective_check(qtbot):
    items = [
        build_auto_fix_item_from_message(_sample_comm_message(), index=0),
        build_auto_fix_item_from_message(_sample_rte_message(), index=1),
    ]
    dlg = AutoFixConfirmDialog(items, batch=True)
    qtbot.addWidget(dlg)

    assert dlg.table is not None
    assert dlg.table.rowCount() == 2
    assert len(dlg.selected_items()) == 2
    assert "(2)" in dlg.confirm_btn.text()
    assert "EcuC" in dlg.summary_label.text()
    assert "Rte" in dlg.summary_label.text()

    # Row 0 detail shows comm cause & plan; switching to row 1 shows RTE cause & plan
    assert "PDU_LENGTH_MISMATCH" in dlg.detail_view.toPlainText()
    dlg.table.selectRow(1)
    row1_detail = dlg.detail_view.toPlainText()
    assert "BSW_EA_MISSING" in row1_detail
    assert "ExclusiveArea" in row1_detail
    assert "RteBswExclusiveAreaImpl" in row1_detail

    # Toggling "查看全部已勾选明细" renders both items together
    dlg.toggle_all_details_btn.setChecked(True)
    combined = dlg.detail_view.toPlainText()
    assert "#1 " in combined and "#2 " in combined
    assert "PDU_LENGTH_MISMATCH" in combined
    assert "BSW_EA_MISSING" in combined

    # Unchecking row 0 updates selected_items, button count, and combined view
    dlg.table.item(0, 0).setCheckState(Qt.Unchecked)
    assert len(dlg.selected_items()) == 1
    assert dlg.selected_items()[0].code == "BSW_EA_MISSING"
    assert "(1)" in dlg.confirm_btn.text()
    assert "PDU_LENGTH_MISMATCH" not in dlg.detail_view.toPlainText()

    # "仅选错误 (ERROR)" selects only the error item
    assert dlg.errors_only_btn is not None
    dlg.errors_only_btn.click()
    assert [i.code for i in dlg.selected_items()] == ["PDU_LENGTH_MISMATCH"]

    # "全不选" disables confirm button
    dlg.deselect_all_btn.click()
    assert dlg.selected_items() == []
    assert not dlg.confirm_btn.isEnabled()


def test_batch_fix_respects_user_unchecked_items_in_problems_controller(qtbot, tmp_path, monkeypatch):
    """Batch confirmation lets the user uncheck one item so only checked fixes are executed."""
    from tests.ui.test_unify_davinci_ide_workflow import (
        _build_synthetic_project,
        _make_isolated_window,
    )

    project, _, _ = _build_synthetic_project(tmp_path)
    win = _make_isolated_window(qtbot, tmp_path, monkeypatch)
    win.current_project = project
    win._update_mode_actions()
    win.validation_controller.validate_configuration()

    pview = win.problems_view
    # Both clean_unloaded_bsw and sync_missing_ea are present in the synthetic project
    auto_ids = {
        m.solving_action_id
        for m in pview.messages
        if pview.is_automated_solving_message(m)
    }
    assert "clean_unloaded_bsw" in auto_ids
    assert "sync_missing_ea" in auto_ids

    def _keep_only_ea(self):
        # Uncheck clean_unloaded_bsw, keep sync_missing_ea checked
        for row, item in enumerate(self.items):
            if getattr(item.payload, "solving_action_id", None) == "clean_unloaded_bsw":
                self.table.item(row, 0).setCheckState(Qt.Unchecked)
        return QDialog.Accepted

    with patch.object(AutoFixConfirmDialog, "exec", _keep_only_ea):
        pview.fix_all_btn.click()

    svc = RteWorkbenchService(project)
    # Unchecked clean_unloaded_bsw was NOT applied -> CanNm still exists
    assert svc._find_bsw_instance("CanNm") is not None
    # Checked sync_missing_ea WAS applied -> no more sync_missing_ea diagnostics
    assert not any(m.solving_action_id == "sync_missing_ea" for m in pview.messages)


def test_rte_workbench_inline_solving_requires_confirmation(qtbot, tmp_path):
    """RteSchmWorkbench._on_solving_action_requested confirms before mutating config."""
    from autosar_configurator.ui.dialogs.rte_schm_workbench import RteSchmWorkbench
    from tests.ui.test_unify_davinci_ide_workflow import _build_synthetic_project

    project, _, _ = _build_synthetic_project(tmp_path)
    wb = RteSchmWorkbench(project)
    qtbot.addWidget(wb)

    svc = wb.service
    diags = svc.collect_diagnostics()
    unloaded = next(d for d in diags if d.solving_action_id == "clean_unloaded_bsw")
    assert svc._find_bsw_instance("CanNm") is not None

    # Preview builder captures concrete cause & plan
    item = build_auto_fix_item_from_rte_diagnostic(unloaded)
    assert "RteBswModuleInstance" in item.plan
    assert unloaded.message in item.cause

    # Rejecting leaves CanNm untouched
    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Rejected) as rej:
        wb._on_solving_action_requested(unloaded)
    rej.assert_called_once()
    assert svc._find_bsw_instance("CanNm") is not None

    # Accepting executes the fix
    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Accepted) as acc:
        wb._on_solving_action_requested(unloaded)
    acc.assert_called_once()
    assert svc._find_bsw_instance("CanNm") is None


def test_comm_solving_dialog_shows_cause_and_plan_detail_panel(qtbot):
    """CommSolvingDialog exposes problem cause + repair plan in its detail panel."""
    from unittest.mock import MagicMock

    from autosar_configurator.core.communication.models import (
        CommDiagnostic,
        CommSolvingPlan,
    )
    from autosar_configurator.ui.dialogs.communication_advanced_tabs import CommSolvingDialog

    act = CommSolvingAction(
        action_id="pdu_len:/EcuC/Pdu_A",
        code="PDU_LENGTH_MISMATCH",
        severity="error",
        module_name="EcuC",
        container_path="/EcuC/EcucPduCollection/Pdu_A",
        workbench_tab=1,
        title="同步 EcuC PduLength",
        description="将 EcuC Pdu_A 的 PduLength 从 8 修改为 16",
    )
    diag = CommDiagnostic(
        severity="error",
        code="PDU_LENGTH_MISMATCH",
        module_name="EcuC",
        container_path="/EcuC/EcucPduCollection/Pdu_A",
        parameter_name="PduLength",
        message="CanIf DLC (16) 与 EcuC PduLength (8) 不一致",
        suggested_fix="将 PduLength 对齐为 16 字节",
        workbench_tab=1,
    )
    svc = MagicMock()
    svc.plan_comm_solving.return_value = CommSolvingPlan(actions=[act], unfixable_count=1)
    svc.collect_diagnostics.return_value = [diag]

    dlg = CommSolvingDialog(svc)
    qtbot.addWidget(dlg)

    detail = dlg.detail_view.toPlainText()
    assert "【问题发生原因】" in detail
    assert "CanIf DLC (16) 与 EcuC PduLength (8) 不一致" in detail
    assert "【修复方案与具体变更】" in detail
    assert "将 EcuC Pdu_A 的 PduLength 从 8 修改为 16" in detail
    assert "(1)" in dlg.apply_btn.text()

    dlg.toggle_all_details_btn.setChecked(True)
    assert "#1 " in dlg.detail_view.toPlainText()
    dlg.deselect_all_btn.click()
    assert "(0)" in dlg.apply_btn.text()
    assert "当前未勾选任何修复项" in dlg.detail_view.toPlainText()


def test_rte_dry_run_preview_lists_exact_targets_without_mutating(qtbot, tmp_path):
    """preview_solving_action returns exact concrete targets and leaves config untouched."""
    from tests.generator.test_rte_phase2_phase3 import build_phase23_project
    from tests.ui.test_unify_davinci_ide_workflow import _build_synthetic_project

    # 1. clean_unloaded_bsw + sync_missing_ea on synthetic project
    syn_proj, _, _ = _build_synthetic_project(tmp_path / "syn")
    syn_svc = RteWorkbenchService(syn_proj)

    clean_lines = syn_svc.preview_solving_action("clean_unloaded_bsw")
    assert any("CanNm" in line for line in clean_lines)
    # Read-only check: CanNm is NOT removed by preview
    assert syn_svc._find_bsw_instance("CanNm") is not None

    ea_lines = syn_svc.preview_solving_action("sync_missing_ea")
    assert any("RteBswExclusiveAreaImpl" in line for line in ea_lines)
    # Build AutoFixItem with service -> concrete preview is embedded in plan
    diags = syn_svc.collect_diagnostics()
    unloaded_diag = next(d for d in diags if d.solving_action_id == "clean_unloaded_bsw")
    item = build_auto_fix_item_from_rte_diagnostic(unloaded_diag, service=syn_svc)
    assert "预期具体变更：" in item.plan
    assert "CanNm" in item.plan

    # 2. auto_match_data_mapping + auto_connect_services on phase23 project
    p23_proj, _, _ = build_phase23_project(tmp_path / "p23")
    p23_svc = RteWorkbenchService(p23_proj)

    dm_lines = p23_svc.preview_solving_action("auto_match_data_mapping")
    assert any("SigRP_Proto_VcuCmd" in line and "VcuCmd_Rx" in line for line in dm_lines)
    assert p23_proj.rte_data_mappings == []

    srv_lines = p23_svc.preview_solving_action("auto_connect_services")
    assert any("UR_CN_CAN00" in line and "ComM" in line for line in srv_lines)
    assert p23_proj.rte_service_connectors == []


def test_ecum_callout_sync_confirm_and_cancel_leaves_disk_untouched(qtbot, tmp_path, monkeypatch):
    """SystemServices '同步 Callout_Stubs.c' previews diff and does not write disk when cancelled."""
    from PySide6.QtWidgets import QMessageBox

    from autosar_configurator.ui.dialogs.system_services_workbench import SystemServicesWorkbench
    from tests.core.test_system_services_service import build_synthetic_services_project

    project, _ = build_synthetic_services_project(tmp_path)
    wb = SystemServicesWorkbench(project)
    qtbot.addWidget(wb)

    captured_details = []

    def _reject_and_capture(self):
        captured_details.append(self.detail_view.toPlainText())
        return QDialog.Rejected

    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)
    with patch.object(AutoFixConfirmDialog, "exec", _reject_and_capture):
        wb.ecum_tab.btn_sync_callouts.click()

    stubs_path = project.path.parent / "integration" / "EcuM_Callout_Stubs.c"
    assert not stubs_path.exists()
    assert captured_details and "【问题发生原因】" in captured_details[0]
    assert "EcuM_Callout_Stubs.c" in captured_details[0]
    assert "文件变更预览 (Diff)" in captured_details[0]

    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Accepted):
        wb.ecum_tab.btn_sync_callouts.click()
    assert stubs_path.is_file()


def test_comm_recompute_handle_ids_preview_and_selective_cancel(qtbot, tmp_path, monkeypatch):
    """Communication '一键重排 HandleId' previews per-module old->new changes and respects cancel."""
    from PySide6.QtWidgets import QMessageBox

    from autosar_configurator.ui.dialogs.communication_workbench import CommunicationWorkbench
    from tests.core.test_communication_service import build_synthetic_comm_project

    project, mods = build_synthetic_comm_project(tmp_path)
    # Force a duplicate HandleId in CanIf
    canif_cfg = mods["CanIf"]
    tx_pdus = [
        c for top in canif_cfg.containers for c in top.sub_containers
        if c.definition_ref.endswith("CanIfTxPduCfg")
    ]
    if len(tx_pdus) >= 2:
        tx_pdus[0].parameter_values["CanIfTxPduId"].value = 9
        tx_pdus[1].parameter_values["CanIfTxPduId"].value = 9
    else:
        tx_pdus[0].parameter_values["CanIfTxPduId"].value = 9

    wb = CommunicationWorkbench(project)
    qtbot.addWidget(wb)
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)

    captured = []

    def _reject_and_capture(self):
        captured.append(self.format_all_selected_details())
        return QDialog.Rejected

    with patch.object(AutoFixConfirmDialog, "exec", _reject_and_capture):
        wb.messages_tab.recompute_btn.click()

    assert captured and "→ 0" in captured[0]
    # Cancelled -> value still 9
    assert tx_pdus[0].parameter_values["CanIfTxPduId"].value == 9

    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Accepted):
        wb.messages_tab.recompute_btn.click()
    assert tx_pdus[0].parameter_values["CanIfTxPduId"].value == 0


def test_rte_bsw_sync_and_missing_ea_buttons_confirm_before_mutating(qtbot, tmp_path, monkeypatch):
    """RTE BSW '一键同步' and '同步缺失临界区' confirm with dry-run preview before mutating."""
    from PySide6.QtWidgets import QMessageBox

    from autosar_configurator.ui.dialogs.rte_schm_workbench import RteSchmWorkbench
    from tests.ui.test_unify_davinci_ide_workflow import _build_synthetic_project

    project, _, _ = _build_synthetic_project(tmp_path)
    wb = RteSchmWorkbench(project)
    qtbot.addWidget(wb)
    monkeypatch.setattr(QMessageBox, "information", lambda *_a, **_kw: QMessageBox.Ok)

    wb.modules_tab.chk_clean_unloaded.setChecked(True)
    captured = []

    def _reject_and_capture(self):
        captured.append(self.detail_view.toPlainText())
        return QDialog.Rejected

    with patch.object(AutoFixConfirmDialog, "exec", _reject_and_capture):
        wb.modules_tab.sync_btn.click()

    assert captured and "CanNm" in captured[0]
    assert wb.service._find_bsw_instance("CanNm") is not None

    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Accepted):
        wb.modules_tab.sync_btn.click()
    assert wb.service._find_bsw_instance("CanNm") is None
