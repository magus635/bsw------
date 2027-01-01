"""Qt UI tests for the 6-tab RteSchmWorkbench (Phase 2/3 Data Mapping, Service Mapping, SWC Task Mapping)."""

from unittest.mock import patch

from PySide6.QtWidgets import QCheckBox, QGroupBox, QLabel, QMessageBox, QPushButton

from autosar_configurator.core.model.configuration_model import EcucContainerValue
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.generator.rte import RteWorkbenchService
from autosar_configurator.ui.commands import ReplaceModuleContainersCommand
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.dialogs.rte_schm_workbench import RteSchmWorkbench
from tests.generator.test_rte_core_api_parity import _setup_core_parity_project
from tests.generator.test_rte_phase2_phase3 import build_phase23_project


def test_rte_workbench_six_tabs_data_service_mapping_and_live_preview(qtbot, tmp_path):
    project, _, _ = build_phase23_project(tmp_path)
    wb = RteSchmWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    assert wb.tabs.count() == 5

    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    # View 4 (index 3): Batch Assistants -> Data Mapping auto-match binds VcuCmd_Rx
    wb.select_tab(3)
    wb.assistants_tab.select_data_mapping()
    assert wb.data_mapping_tab.table.rowCount() >= 4
    with patch.object(AutoFixConfirmDialog, "exec", return_value=_QDialog.Accepted):
        wb.data_mapping_tab.auto_match_btn.click()
    assert wb.has_edits is True
    vcu_row = next(
        r for r in range(wb.data_mapping_tab.table.rowCount())
        if wb.data_mapping_tab.table.item(r, 1).text() == "SigRP_Proto_VcuCmd"
    )
    assert wb.data_mapping_tab.table.item(vcu_row, 6).text() == "VcuCmd_Rx"
    assert "已映射 Com" in wb.data_mapping_tab.table.item(vcu_row, 7).text()

    # View 4 (index 3): Batch Assistants -> Service Mapping auto-connect binds UR_CN_CAN00 -> ComM
    wb.assistants_tab.select_service_mapping()
    assert wb.service_mapping_tab.ports_table.rowCount() >= 2
    assert wb.service_mapping_tab.swc_table.rowCount() == 3
    with patch.object(AutoFixConfirmDialog, "exec", return_value=_QDialog.Accepted):
        wb.service_mapping_tab.auto_connect_btn.click()
    comm_row = next(
        r for r in range(wb.service_mapping_tab.ports_table.rowCount())
        if wb.service_mapping_tab.ports_table.item(r, 1).text() == "UR_CN_CAN00"
    )
    assert wb.service_mapping_tab.ports_table.item(comm_row, 4).text() == "ComM"
    assert "已连接" in wb.service_mapping_tab.ports_table.item(comm_row, 7).text()

    # View 3 (index 2): opt-in SWC event mapping checkbox maps Init_MotorCtrl
    wb.select_tab(2)
    assert wb.task_tab.edit_swc_check.isChecked() is False
    wb.task_tab.edit_swc_check.setChecked(True)
    init_u_row = next(
        r for r in range(wb.task_tab.unmapped_table.rowCount())
        if wb.task_tab.unmapped_table.item(r, 1).text() == "Init_MotorCtrl"
    )
    wb.task_tab.unmapped_table.selectRow(init_u_row)
    wb.task_tab.target_task_combo.setCurrentIndex(
        wb.task_tab.target_task_combo.findData("OsTask_ApplicationInit_Core0")
    )
    wb.task_tab.map_btn.click()

    # View 5 (index 4): live preview includes Phase 2/3 files with newly bound VcuCmd_Rx & ComM call
    wb.select_tab(4)
    assert wb.generate_tab.chk_phase2_3.isChecked() is True
    c0_row = next(
        r for r in range(wb.generate_tab.files_table.rowCount())
        if wb.generate_tab.files_table.item(r, 0).text() == "Rte_SystemApplication_OsCore0.c"
    )
    wb.generate_tab.files_table.selectRow(c0_row)
    preview_txt = wb.generate_tab.preview_edit.toPlainText()
    assert "Com_ReceiveSignal(ComConf_ComSignal_VcuCmd_Rx" in preview_txt
    assert "ComM_RequestComMode(0U, ComMode)" in preview_txt

    # Revert rolls back overlays and ECUC edits atomically
    wb.revert_btn.click()
    assert wb.has_edits is False
    assert project.rte_data_mappings == []
    assert project.rte_service_connectors == []


def test_rte_workbench_phase23_undo_redo_and_problems_tab_routing(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    project, _, _ = build_phase23_project(tmp_path)
    win.current_project = project
    win.tree_view.set_project(project)
    win._update_mode_actions()

    # Cancel rollback leaves overlays empty & undo_stack untouched
    wb = RteSchmWorkbench(project)
    qtbot.addWidget(wb)
    wb.service.auto_match_data_mappings()
    wb.has_edits = True
    wb.reject()
    assert project.rte_data_mappings == []

    # Accept pushes ReplaceModuleContainersCommand that undoes/redoes overlays + ECUC together
    def _accept_phase23(self_dlg):
        self_dlg.service.auto_match_data_mappings()
        self_dlg.service.auto_connect_service_ports()
        self_dlg.has_edits = True
        return 1

    with monkeypatch.context() as mp:
        mp.setattr(RteSchmWorkbench, "exec", _accept_phase23)
        win.nav_bar.buttons["rte_workbench"].click()

    assert win.undo_stack.count() == 1
    assert isinstance(win.undo_stack.command(0), ReplaceModuleContainersCommand)
    assert len(project.rte_data_mappings) == 1
    assert len(project.rte_service_connectors) == 1

    win.undo_stack.undo()
    assert project.rte_data_mappings == []
    assert project.rte_service_connectors == []

    win.undo_stack.redo()
    assert len(project.rte_data_mappings) == 1
    assert len(project.rte_service_connectors) == 1

    # ProblemsView RteSchmRule routes directly to 5-view workbench tabs
    for tab_idx, code in (
        (0, "SWC_TYPE_UNRESOLVED"),
        (1, "EA_INVALID_CONFIG"),
        (3, "SERVICE_PORT_UNCONNECTED"),
    ):
        msg = ValidationMessage(
            severity=ValidationSeverity.ERROR,
            message="Test",
            rule_name="RteSchmRule",
            container_path="/Rte/MotorCtrl",
            details=f"workbench_tab={tab_idx}; code={code}",
        )
        with patch.object(win, "_launch_rte_schm_workbench") as launch_mock:
            win.impact_problems_controller._on_problem_activated(msg)
            launch_mock.assert_called_once_with(initial_tab=tab_idx)


def test_ui1_swc_master_detail_bsw_behavior_contract_gen_and_solving_actions(qtbot, tmp_path):
    project, _, _ = _setup_core_parity_project(tmp_path / "ui1")
    project.rte_data_mappings.clear()
    project.rte_service_connectors.clear()
    os_cfg = project.module_managers["Os"].configuration
    os_cfg.add_container(EcucContainerValue(short_name="OsResource_Rte", definition_ref="/MICROSAR/Os/OsResource"))
    rte_cfg = project.module_managers["Rte"].configuration
    c1_inst = next(c for c in rte_cfg.containers if c.short_name == "Core1DiagSwc_EcuSwComposition")
    rte_cfg.remove_container(c1_inst)
    com_bsw = next(c for c in rte_cfg.containers if c.short_name == "Com")
    com_ea = EcucContainerValue(
        short_name="COM_EXCLUSIVE_AREA_RX",
        definition_ref="/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaImpl",
    )
    com_ea.set_parameter_value(
        "RteExclusiveAreaImplMechanism",
        "ALL_INTERRUPT_BLOCKING",
        "/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaImpl/RteExclusiveAreaImplMechanism",
    )
    com_bsw.add_sub_container(com_ea)

    wb = RteSchmWorkbench(project)
    qtbot.addWidget(wb)
    wb.show()

    # 1. View 1 (SwcComponentsTab) & Composition auto-discovery
    assert wb.tabs.currentWidget() is wb.swc_tab
    assert not wb.btn_discover_swcs.isHidden()
    assert wb.swc_tab.discover_btn.isEnabled() is True
    assert "(1)" in wb.swc_tab.discover_btn.text()

    from PySide6.QtWidgets import QDialog as _QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    with patch.object(AutoFixConfirmDialog, "exec", return_value=_QDialog.Accepted):
        wb.swc_tab.discover_btn.click()
    assert wb.has_edits is True
    assert wb.btn_discover_swcs.isHidden() is True
    assert wb.swc_tab.discover_btn.isEnabled() is False
    assert wb.service._find_swc_instance("Core1DiagSwc") is not None

    wb.swc_tab.select_instance("MotorCtrl", sub_tab=0)
    hdr_txt = wb.swc_tab.detail_header_label.text()
    assert "Multi-Inst" in hdr_txt
    assert "SystemApplication_OsCore0" in hdr_txt

    # Sub-tab 0: Ports & Data Mapping (Queued flag + inline bind/unbind ComSignal)
    assert any(
        wb.swc_tab.ports_table.item(r, 0).text() == "PpQScalar"
        and "QUEUED" in wb.swc_tab.ports_table.item(r, 5).text()
        for r in range(wb.swc_tab.ports_table.rowCount())
    )
    vcu_r = next(
        r for r in range(wb.swc_tab.ports_table.rowCount())
        if wb.swc_tab.ports_table.item(r, 0).text() == "SigRP_Proto_VcuCmd"
    )
    wb.swc_tab.ports_table.selectRow(vcu_r)
    vcu_sig_idx = wb.swc_tab.port_com_combo.findData("VcuCmd_Rx")
    assert vcu_sig_idx >= 0
    wb.swc_tab.port_com_combo.setCurrentIndex(vcu_sig_idx)
    wb.swc_tab.port_bind_btn.click()
    vcu_r2 = next(
        r for r in range(wb.swc_tab.ports_table.rowCount())
        if wb.swc_tab.ports_table.item(r, 0).text() == "SigRP_Proto_VcuCmd"
    )
    assert "VcuCmd_Rx" in wb.swc_tab.ports_table.item(vcu_r2, 7).text()
    wb.swc_tab.ports_table.selectRow(vcu_r2)
    assert wb.swc_tab.port_unbind_btn.isEnabled() is True
    wb.swc_tab.port_unbind_btn.click()

    # Sub-tab 1: Service Mapping (inline connect UR_CN_CAN00 -> ComM + PortArg display on ComM)
    wb.swc_tab.select_instance("MotorCtrl", sub_tab=1)
    srv_r = next(
        r for r in range(wb.swc_tab.services_table.rowCount())
        if wb.swc_tab.services_table.item(r, 0).text() == "UR_CN_CAN00"
    )
    wb.swc_tab.services_table.selectRow(srv_r)
    prov_idx = next(
        (
            i for i in range(wb.swc_tab.srv_provider_combo.count())
            if tuple(wb.swc_tab.srv_provider_combo.itemData(i) or ()) == ("ComM", "UR_CN_CAN00")
        ),
        -1,
    )
    assert prov_idx >= 0
    wb.swc_tab.srv_provider_combo.setCurrentIndex(prov_idx)
    wb.swc_tab.srv_connect_btn.click()
    srv_r2 = next(
        r for r in range(wb.swc_tab.services_table.rowCount())
        if wb.swc_tab.services_table.item(r, 0).text() == "UR_CN_CAN00"
    )
    assert wb.swc_tab.services_table.item(srv_r2, 7).text() == "connected"

    wb.swc_tab.select_instance("ComM", sub_tab=1)
    assert any(
        wb.swc_tab.services_table.item(r, 0).text() == "UR_CN_CAN00"
        and "0" in wb.swc_tab.services_table.item(r, 6).text()
        for r in range(wb.swc_tab.services_table.rowCount())
    )
    wb.swc_tab.select_instance("ComM", sub_tab=3)
    assert not wb.swc_tab.internal_data_empty_label.isHidden()

    # Sub-tab 2: Runnables & Events ([DRE] badge)
    wb.swc_tab.select_instance("MotorCtrl", sub_tab=2)
    assert any(
        wb.swc_tab.runnables_table.item(r, 3).text() == "[DRE]"
        for r in range(wb.swc_tab.runnables_table.rowCount())
    )

    # Sub-tab 3: Internal Data (PIM / IRV)
    wb.swc_tab.select_instance("MotorCtrl", sub_tab=3)
    assert wb.swc_tab.internal_data_empty_label.isHidden()
    int_names = {
        (wb.swc_tab.internal_data_table.item(r, 0).text(), wb.swc_tab.internal_data_table.item(r, 1).text())
        for r in range(wb.swc_tab.internal_data_table.rowCount())
    }
    assert ("PIM", "CounterPim") in int_names
    assert any(kind.startswith("IRV") and name == "ScalarIrv" for kind, name in int_names)

    # Sub-tab 4: ExclusiveAreas inline mechanism + OsResource update
    wb.swc_tab.select_instance("MotorCtrl", sub_tab=4)
    ea_r = next(
        r for r in range(wb.swc_tab.ea_table.rowCount())
        if wb.swc_tab.ea_table.item(r, 0).text() == "EA_OnlyViaRef"
    )
    mech_combo = wb.swc_tab.ea_table.cellWidget(ea_r, 2)
    mech_combo.setCurrentIndex(mech_combo.findData("OS_RESOURCE"))
    ea_r2 = next(
        r for r in range(wb.swc_tab.ea_table.rowCount())
        if wb.swc_tab.ea_table.item(r, 0).text() == "EA_OnlyViaRef"
    )
    tgt_combo = wb.swc_tab.ea_table.cellWidget(ea_r2, 3)
    tgt_combo.setCurrentIndex(tgt_combo.findData("OsResource_Rte"))
    detail_mc = wb.service.get_swc_component_detail("MotorCtrl")
    ea_mc = next(e for e in detail_mc.exclusive_areas if e.ea_name == "EA_OnlyViaRef")
    assert ea_mc.mechanism == "OS_RESOURCE" and ea_mc.os_resource == "OsResource_Rte"

    # Atomic Revert rolls back SWC discovery, bindings, and EA edits
    wb.revert_btn.click()
    assert wb.has_edits is False
    assert wb.service._find_swc_instance("Core1DiagSwc") is None
    assert project.rte_data_mappings == []
    assert project.rte_service_connectors == []

    # 2. View 2 (BswBehaviorTab): Master-Detail filter + show_all
    wb.select_tab(1)
    assert wb.tabs.currentWidget() is wb.bsw_tab
    com_r = next(
        r for r in range(wb.bsw_tab.instances_tab.table.rowCount())
        if wb.bsw_tab.instances_tab.table.item(r, 0).text() == "Com"
    )
    wb.bsw_tab.instances_tab.table.selectRow(com_r)
    assert "Com" in wb.bsw_tab.selected_bsw_label.text()
    assert wb.bsw_tab.ea_tab.module_filter.currentData() == "Com"
    wb.bsw_tab.show_all_ea_btn.click()
    assert wb.bsw_tab.ea_tab.module_filter.currentIndex() == 0

    # 3. View 3 (TaskMappingTab): [DRE] badge and RteUsedOsActivation hint
    wb.select_tab(2)
    t10 = next(
        wb.task_tab.mapped_tree.topLevelItem(i)
        for i in range(wb.task_tab.mapped_tree.topLevelItemCount())
        if wb.task_tab.mapped_tree.topLevelItem(i).text(0) == "OsTask_10ms_Core0"
    )
    assert "Alarm (10 ms)" in t10.text(5)
    assert "Act_OsTask_10ms_Core0" in t10.toolTip(5)
    t_ext = next(
        wb.task_tab.mapped_tree.topLevelItem(i)
        for i in range(wb.task_tab.mapped_tree.topLevelItemCount())
        if wb.task_tab.mapped_tree.topLevelItem(i).text(0) == "OsTask_Ext_Core0"
    )
    assert any("[DRE]" in t_ext.child(i).text(5) for i in range(t_ext.childCount()))

    # 4. View 5 (GeneratePreviewTab): input strip, clean headings, Contract Phase, Solving Actions
    wb.select_tab(4)
    assert "Input Files: system/ 已加载" in wb.generate_tab.input_status_label.text()
    wb.generate_tab.rescan_inputs_btn.click()
    assert "ARXML" in wb.generate_tab.input_status_label.text()

    all_texts = [w.title() for w in wb.generate_tab.findChildren(QGroupBox)] + [
        w.text() for w in wb.generate_tab.findChildren(QLabel)
    ] + [
        w.text() for w in wb.generate_tab.findChildren(QCheckBox)
    ]
    joined = "\n".join(all_texts)
    assert "阶段 1 生效开关" not in joined
    assert "ECUC 预留参数" not in joined
    assert "阶段 1 仅生成" not in joined

    wb.generate_tab.chk_contract_preview.setChecked(True)
    contract_names = {
        wb.generate_tab.files_table.item(r, 0).text()
        for r in range(wb.generate_tab.files_table.rowCount())
    }
    assert "Components/Rte_MotorCtrl.h" in contract_names
    assert "Rte_Type.h" in contract_names
    assert "Rte.c" not in contract_names
    assert "Rte_SystemApplication_OsCore0.c" not in contract_names
    assert "Rte.h" not in contract_names
    wb.generate_tab.chk_contract_preview.setChecked(False)

    custom_out = tmp_path / "ui_contract_out"
    wb.generate_tab._custom_output_dir = custom_out
    _, is_flat, _, _ = wb.service.default_output_layout()
    src_sub = "src" if is_flat else "Rte/src"
    inc_sub = "include" if is_flat else "Rte/include"
    (custom_out / src_sub).mkdir(parents=True, exist_ok=True)
    rte_c = custom_out / src_sub / "Rte.c"
    c0_c = custom_out / src_sub / "Rte_SystemApplication_OsCore0.c"
    rte_c.write_text("/* keep Rte.c */\n", encoding="utf-8")
    c0_c.write_text("/* keep OsCore0 */\n", encoding="utf-8")
    with patch("autosar_configurator.ui.dialogs.rte_schm_workbench.QMessageBox.information"):
        wb.generate_tab.contract_gen_btn.click()
    assert (custom_out / inc_sub / "Components" / "Rte_MotorCtrl.h").is_file()
    assert rte_c.read_text(encoding="utf-8") == "/* keep Rte.c */\n"
    assert c0_c.read_text(encoding="utf-8") == "/* keep OsCore0 */\n"

    # Clickable ⚡ Solving Action in diag_table resolves SWC_UNREGISTERED_PROTOTYPE & updates diag_table
    unreg_row = next(
        r for r in range(wb.generate_tab.diag_table.rowCount())
        if wb.generate_tab.diag_table.item(r, 1).text() == "SWC_UNREGISTERED_PROTOTYPE"
    )
    from PySide6.QtWidgets import QDialog
    from autosar_configurator.ui.dialogs.auto_fix_confirm_dialog import AutoFixConfirmDialog

    solve_btn = wb.generate_tab.diag_table.cellWidget(unreg_row, 3)
    assert isinstance(solve_btn, QPushButton)
    assert "⚡" in solve_btn.text()
    with patch.object(AutoFixConfirmDialog, "exec", return_value=QDialog.Accepted) as confirm:
        solve_btn.click()
    confirm.assert_called_once()
    assert wb.has_edits is True
    assert wb.service._find_swc_instance("Core1DiagSwc") is not None
    remaining_codes = {
        wb.generate_tab.diag_table.item(r, 1).text()
        for r in range(wb.generate_tab.diag_table.rowCount())
        if wb.generate_tab.diag_table.item(r, 1) is not None
    }
    assert "SWC_UNREGISTERED_PROTOTYPE" not in remaining_codes
