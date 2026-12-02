"""Core unit and real-project read-only tests for 3-way DBC/Extract incremental update workflow."""

from pathlib import Path

import pytest

from autosar_configurator.core.communication import (
    CommunicationWorkbenchService,
    apply_comm_update,
    apply_dbc_sync,
    apply_extract_sync,
    capture_active_comm_snapshot,
    format_update_audit_report,
    load_comm_matrix_baseline,
    plan_comm_update,
    plan_dbc_sync,
    plan_extract_sync,
)
from autosar_configurator.core.communication.service import _iter_containers_by_def
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_communication_ipdum_secoc import _attach_ipdum_module
from tests.core.test_communication_service import (
    _set_p,
    build_synthetic_comm_project,
)
from tests.core.test_extract_sync import _write_extract


def _write_dbc_v1(path: Path) -> Path:
    path.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 256 Msg_Keep: 8 MCU\n"
        ' SG_ Sig_Preserved : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Sig_Conflict : 8|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 257 Msg_FF: 8 MCU\n"
        ' SG_ Sig_FF : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 258 Msg_Rename: 8 MCU\n"
        ' SG_ Sig_Rename : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 259 Msg_IdChg: 8 MCU\n"
        ' SG_ Sig_IdChg : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 260 Msg_RxTuned: 8 VCU\n"
        ' SG_ Sig_RxPreserved : 0|8@1+ (1,0) [0|255] "" MCU\n\n'
        'BA_DEF_ BO_ "GenMsgCycleTime" INT 0 65535;\n'
        'BA_ "GenMsgCycleTime" BO_ 256 20;\n'
        'BA_ "GenMsgCycleTime" BO_ 257 50;\n'
        'BA_ "GenMsgCycleTime" BO_ 258 40;\n'
        'BA_ "GenMsgCycleTime" BO_ 259 100;\n',
        encoding="utf-8",
    )
    return path


def _write_dbc_v2(path: Path) -> Path:
    path.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 256 Msg_Keep: 8 MCU\n"
        ' SG_ Sig_Preserved : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Sig_Conflict : 8|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 257 Msg_FF: 16 MCU\n"
        ' SG_ Sig_FF : 0|16@1+ (1,0) [0|65535] "" VCU\n\n'
        "BO_ 258 Msg_Rename_v2: 8 MCU\n"
        ' SG_ Sig_Rename : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 262 Msg_IdChg: 8 MCU\n"
        ' SG_ Sig_IdChg : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 260 Msg_RxTuned: 8 VCU\n"
        ' SG_ Sig_RxPreserved : 0|16@1+ (1,0) [0|65535] "" MCU\n\n'
        "BO_ 261 Msg_Added: 8 MCU\n"
        ' SG_ Sig_Added : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        'BA_DEF_ BO_ "GenMsgCycleTime" INT 0 65535;\n'
        'BA_ "GenMsgCycleTime" BO_ 256 20;\n'
        'BA_ "GenMsgCycleTime" BO_ 257 100;\n'
        'BA_ "GenMsgCycleTime" BO_ 258 40;\n'
        'BA_ "GenMsgCycleTime" BO_ 262 100;\n'
        'BA_ "GenMsgCycleTime" BO_ 261 25;\n'
        'BA_ "GenSigStartValue" SG_ 256 Sig_Conflict 77;\n',
        encoding="utf-8",
    )
    return path


def test_baseline_save_and_reload_roundtrip(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    ws = WorkspaceManager()
    ws.current_project = project

    dbc1 = _write_dbc_v1(tmp_path / "v1.dbc")
    plan1 = plan_dbc_sync(project, dbc1, ecu_node="MCU")
    apply_dbc_sync(project, plan1)

    baseline_file = tmp_path / "comm_proj" / "config" / "base" / "comm_matrix_baseline.json"
    assert not baseline_file.exists()  # Must NOT write disk before save_project()

    ws.save_project()
    assert baseline_file.is_file()

    # Clear in-memory cache and reload from disk
    project.comm_matrix_baseline = None
    project._comm_matrix_baseline_loaded = False
    reloaded = load_comm_matrix_baseline(project)
    assert reloaded is not None
    assert len(reloaded["messages"]) >= 5


def test_dbc_three_way_merge_preserve_fast_forward_conflict_and_idempotency(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    dbc1 = _write_dbc_v1(tmp_path / "v1.dbc")
    apply_dbc_sync(project, plan_dbc_sync(project, dbc1, ecu_node="MCU"))

    # Local manual ECUC tuning after v1 import:
    # 1) Msg_Keep TX cycle: 20 -> 35ms (upstream v2 stays 20 -> MUST preserve 35ms!)
    # 2) Sig_Preserved init_value: 0 -> 99 (upstream v2 stays 0 -> MUST preserve 99!)
    # 3) Sig_Conflict init_value: 0 -> 42 (upstream v2 changes 0 -> 77 -> genuine 3-way CONFLICT!)
    # 4) Sig_RxPreserved RX ComTimeout: 0.25s (DBC doesn't own ComTimeout -> MUST preserve 0.25s!)
    svc.update_message_properties("Msg_Keep_Tx", "Msg_Keep_Tx", cycle_time_ms=35.0)
    svc.update_signal_properties("Sig_Preserved", init_value="99")
    svc.update_signal_properties("Sig_Conflict", init_value="42")
    svc.update_signal_properties("Sig_RxPreserved", timeout_sec=0.25)

    dbc2 = _write_dbc_v2(tmp_path / "v2.dbc")
    plan2 = plan_comm_update(project, dbc2, ecu_node="MCU")
    assert plan2.has_baseline is True

    by_key = {(it.entity_kind, it.display_name): it for it in plan2.items}
    assert by_key[("message", "Msg_Keep")].change_kind == "local_preserved"
    assert by_key[("signal", "Sig_Preserved")].change_kind == "local_preserved"
    assert by_key[("signal", "Sig_Conflict")].change_kind == "conflict"
    assert by_key[("signal", "Sig_Conflict")].resolution == "keep_local"

    assert by_key[("message", "Msg_FF")].change_kind == "update"
    assert by_key[("message", "Msg_FF")].resolution == "accept_new"
    assert by_key[("signal", "Sig_FF")].change_kind == "update"

    # In-place matching on rename and CAN ID change
    assert by_key[("message", "Msg_Rename_v2")].change_kind == "unchanged"
    assert by_key[("message", "Msg_IdChg")].change_kind == "update"
    assert any(d.field_name == "can_id" and d.new_value == 262 for d in by_key[("message", "Msg_IdChg")].field_diffs)
    assert by_key[("message", "Msg_Added")].change_kind == "add"

    res = apply_comm_update(project, plan2)
    assert res.added_messages == 1
    assert res.updated_messages >= 2
    assert res.updated_signals >= 2
    assert res.preserved_local_fields >= 2

    msgs = {m.name: m for m in svc.list_message_rows()}
    sigs = {s.signal_name: s for s in svc.list_signal_rows()}
    assert msgs["Msg_Keep_Tx"].cycle_time_ms == pytest.approx(35.0)
    assert sigs["Sig_Preserved"].init_value == "99"
    assert sigs["Sig_Conflict"].init_value == "42"
    assert msgs["Msg_FF_Tx"].canif_dlc == 16 and msgs["Msg_FF_Tx"].cycle_time_ms == pytest.approx(100.0)
    assert sigs["Sig_FF"].bit_size == 16
    assert msgs["Msg_IdChg_Tx"].can_id == 0x106
    assert "Msg_Added_Tx" in msgs and msgs["Msg_Added_Tx"].can_id == 0x105
    assert sigs["Sig_RxPreserved"].bit_size == 16 and sigs["Sig_RxPreserved"].timeout_sec == pytest.approx(0.25)

    # Re-running the same v2 DBC must be completely clean (0 add/update/conflict)
    replan = plan_comm_update(project, dbc2, ecu_node="MCU")
    assert all(it.change_kind in ("local_preserved", "unchanged", "local_only") for it in replan.items)


def test_dbc_multiplexed_ipdum_incremental_update(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    svc = CommunicationWorkbenchService(project)

    dbc_v1 = tmp_path / "mux_v1.dbc"
    dbc_v1.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 512 MuxMsg: 8 MCU\n"
        ' SG_ Sel M : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Br0 m0 : 8|8@1+ (1,0) [0|255] "" VCU\n',
        encoding="utf-8",
    )
    apply_dbc_sync(project, plan_dbc_sync(project, dbc_v1, ecu_node="MCU", derive_ipdum=True))

    dbc_v2 = tmp_path / "mux_v2.dbc"
    dbc_v2.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 512 MuxMsg: 8 MCU\n"
        ' SG_ Sel M : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Br0 m0 : 8|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Br1 m1 : 8|16@1+ (1,0) [0|65535] "" VCU\n',
        encoding="utf-8",
    )
    plan = plan_comm_update(project, dbc_v2, ecu_node="MCU", derive_ipdum=True)
    mux_it = next(it for it in plan.items if it.entity_kind == "message" and it.display_name == "MuxMsg")
    assert mux_it.change_kind == "update"
    res = apply_comm_update(project, plan)
    assert res.updated_messages == 1
    pws = {r.pathway_name: r for r in svc.list_ipdum_pathway_rows()}
    assert [d.selector_value for d in pws["MuxMsg_Tx_IpduM"].dynamic_parts] == [0, 1]


def test_extract_three_way_update_and_signal_groups(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    sys1 = _write_extract(tmp_path / "ext_v1").parent
    apply_extract_sync(project, plan_extract_sync(project, str(sys1), ecu_short_name="ECU1"))

    # Local manual Com tuning on Extract-derived signals/IPdu
    svc.update_message_properties("NewFrame_Tx", "NewFrame_Tx", tx_mode="PERIODIC", cycle_time_ms=40.0)
    svc.update_signal_properties("NewSigTx", init_value="88")
    svc.update_signal_properties("NewSigRx", timeout_sec=0.5)

    # Extract v2 increases DLC on NewFrame_Tx (8 -> 16)
    sys2 = _write_extract(tmp_path / "ext_v2")
    comm_xml = (sys2 / "Communication.arxml").read_text(encoding="utf-8")
    (sys2 / "Communication.arxml").write_text(
        comm_xml.replace("<FRAME-LENGTH>8</FRAME-LENGTH>", "<FRAME-LENGTH>16</FRAME-LENGTH>"),
        encoding="utf-8",
    )
    plan = plan_comm_update(project, sys2.parent, source_type="extract", ecu_node="ECU1")
    assert plan.has_baseline is True
    frame_it = next(it for it in plan.items if it.entity_kind == "message" and it.display_name == "NewFrame_Tx")
    assert frame_it.change_kind == "update"

    res = apply_comm_update(project, plan)
    assert res.updated_messages == 1
    msgs = {m.name: m for m in svc.list_message_rows()}
    sigs = {s.signal_name: s for s in svc.list_signal_rows()}
    assert msgs["NewFrame_Tx"].canif_dlc == 16
    # Local TX cycle, InitValue & RX ComTimeout are NEVER overwritten by Extract update
    assert msgs["NewFrame_Tx"].cycle_time_ms == pytest.approx(40.0)
    assert sigs["NewSigTx"].init_value == "88"
    assert sigs["NewSigRx"].timeout_sec == pytest.approx(0.5)


def test_bootstrap_without_baseline_never_deletes_local_only(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    dbc = _write_dbc_v1(tmp_path / "partial.dbc")

    # Project has pre-existing MCU_Status_Tx / VCU_Cmd_Rx and NO baseline JSON
    plan = plan_comm_update(project, dbc, ecu_node="MCU")
    assert plan.has_baseline is False
    local_items = {it.display_name: it for it in plan.items if it.change_kind == "local_only"}
    assert "MCU_Status_Tx" in local_items and "VCU_Cmd_Rx" in local_items
    assert not any(it.change_kind in ("delete", "delete_conflict") for it in plan.items)


def test_impact_aware_delete_escalation_safe_cascade_and_pre_locked(tmp_path, monkeypatch):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    dbc_v1 = tmp_path / "del_v1.dbc"
    dbc_v1.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 300 Msg_Gw: 8 MCU\n"
        ' SG_ Sig_GwDst : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 301 Msg_Clean: 8 MCU\n"
        ' SG_ Sig_Clean : 0|8@1+ (1,0) [0|255] "" VCU\n\n'
        "BO_ 302 Msg_PartDel: 8 MCU\n"
        ' SG_ Sig_Keep : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Sig_Drop : 8|8@1+ (1,0) [0|255] "" VCU\n',
        encoding="utf-8",
    )
    apply_dbc_sync(project, plan_dbc_sync(project, dbc_v1, ecu_node="MCU"))

    # Wire downstream ComGwMapping onto Sig_GwDst so Msg_Gw deletion MUST escalate to delete_conflict
    svc.add_com_gw_mapping(
        mapping_name="Gw_Downstream",
        source_signal_ref="VCU_GearSelectorReq",
        dest_signal_refs=["Sig_GwDst"],
        enable_gateway=False,
    )

    dbc_v2 = tmp_path / "del_v2.dbc"
    dbc_v2.write_text(
        'VERSION ""\n\nNS_ :\n\nBS_:\n\nBU_: MCU VCU\n\n'
        "BO_ 302 Msg_PartDel: 8 MCU\n"
        ' SG_ Sig_Keep : 0|8@1+ (1,0) [0|255] "" VCU\n',
        encoding="utf-8",
    )

    plan = plan_comm_update(project, dbc_v2, ecu_node="MCU")
    by_disp = {(it.entity_kind, it.display_name): it for it in plan.items}

    gw_it = by_disp[("message", "Msg_Gw_Tx")]
    assert gw_it.change_kind == "delete_conflict"
    assert gw_it.resolution == "keep_local"
    assert any("ComGwMapping:Gw_Downstream" in imp for imp in gw_it.impact_refs)

    clean_it = by_disp[("message", "Msg_Clean_Tx")]
    assert clean_it.change_kind == "delete"
    assert clean_it.resolution == "delete"

    drop_it = by_disp[("signal", "Sig_Drop")]
    assert drop_it.change_kind == "delete"
    assert drop_it.resolution == "delete"

    # 1) PreLockedError on CanIf -> atomic skip of Msg_Clean deletion without leaving orphan ComIPdu
    canif_mgr = project.module_managers["CanIf"]
    with monkeypatch.context() as mp:
        mp.setattr(canif_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("CanIf locked")))
        locked_res = apply_comm_update(project, plan)
    assert locked_res.skipped_locked
    assert "Msg_Clean_Tx" in {m.name for m in svc.list_message_rows()}

    # 2) Unlock CanIf -> safe cascade deletes Msg_Clean and Sig_Drop, preserves Msg_Gw
    res = apply_comm_update(project, plan)
    assert res.deleted_messages == 1
    assert res.deleted_signals == 1
    msg_names = {m.name for m in svc.list_message_rows()}
    sig_names = {s.signal_name for s in svc.list_signal_rows()}
    assert "Msg_Clean_Tx" not in msg_names
    assert "Msg_Gw_Tx" in msg_names
    assert "Sig_Drop" not in sig_names and "Sig_Keep" in sig_names

    diags = [d for d in svc.collect_diagnostics() if d.code in ("COM_ORPHAN_IPDU", "CANIF_ORPHAN_PDU", "PDUR_BROKEN_CHAIN")]
    assert diags == []

    report_md = format_update_audit_report(plan, res)
    assert "# 通信矩阵增量 Update 审计报告" in report_md
    assert "Msg_Clean_Tx" in report_md
    assert "ComGwMapping:Gw_Downstream" in report_md


def test_real_startapplication_readonly_snapshot_and_dry_run_update(tmp_path):
    candidates = [
        Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa"),
        Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa"),
    ]
    existing = [p for p in candidates if p.is_file()]
    if not existing:
        pytest.skip("External real-project .dpa fixtures not available")
    dbc_tmp = _write_dbc_v1(tmp_path / "readonly_probe.dbc")
    for dpa in existing:
        project, _ = WorkspaceManager().load_project(dpa)
        snap = capture_active_comm_snapshot(project)
        assert snap["messages"]
        plan = plan_comm_update(project, dbc_tmp, ecu_node="MCU", baseline=snap)
        assert plan.has_baseline is True
        assert len(plan.items) >= len(snap["messages"])
