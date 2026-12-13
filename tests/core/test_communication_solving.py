"""Core unit and real-project read-only tests for deep validation and Comm Solving Actions."""

from pathlib import Path

import pytest

from autosar_configurator.core.communication import (
    CommunicationWorkbenchService,
    apply_comm_solving,
    compute_minimal_covering_filter,
    plan_comm_solving,
)
from autosar_configurator.core.communication.service import _iter_containers_by_def
from autosar_configurator.core.communication.solving import (
    collect_can_filter_coverage_diagnostics,
    collect_period_divisibility_diagnostics,
)
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_communication_cannm_gw import (
    _add_gw_signals_and_group,
    _attach_cannm_module,
    _attach_com_gw_bswmd,
)
from tests.core.test_communication_service import (
    _add_container,
    _append_r,
    _set_p,
    _set_r,
    build_synthetic_comm_project,
)


def _add_com_main_functions(project, tx_sec: float = 0.01, rx_sec: float = 0.01):
    """Attach ComMainFunctionTx/Rx containers and bind synthetic IPdus to them."""
    com_cfg = project.module_managers["Com"].configuration
    com_root = com_cfg.containers[0]
    mf_tx = _add_container(com_root, "ComMainFunctionTx_0", "/MICROSAR/Com/ComConfig/ComMainFunctionTx")
    _set_p(mf_tx, "ComMainTxTimeBase", tx_sec, "ECUC-FLOAT-PARAM-DEF")
    mf_rx = _add_container(com_root, "ComMainFunctionRx_0", "/MICROSAR/Com/ComConfig/ComMainFunctionRx")
    _set_p(mf_rx, "ComMainRxTimeBase", rx_sec, "ECUC-FLOAT-PARAM-DEF")

    for c in com_root.sub_containers:
        if c.short_name == "MCU_Status_Tx":
            _set_r(c, "ComIPduMainFunctionRef", "/ActiveEcuC/Com/ComConfig/ComMainFunctionTx_0")
        elif c.short_name == "VCU_Cmd_Rx":
            _set_r(c, "ComIPduMainFunctionRef", "/ActiveEcuC/Com/ComConfig/ComMainFunctionRx_0")
    project.resolve_all_references(force=True)
    return mf_tx, mf_rx


def test_com_period_divisibility_main_function_and_timebase_fallback(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    _add_com_main_functions(project, tx_sec=0.01, rx_sec=0.01)
    svc = CommunicationWorkbenchService(project)

    # Default TX period 0.01 s & RX timeout 0.1 s are multiples -> 0 diagnostics
    assert collect_period_divisibility_diagnostics(svc) == []

    # Set non-multiple TX period (25 ms) and RX timeout (15 ms)
    com_root = project.module_managers["Com"].configuration.containers[0]
    ipdu_tx = next(c for c in com_root.sub_containers if c.short_name == "MCU_Status_Tx")
    tm = ipdu_tx.sub_containers[0].sub_containers[0].sub_containers[0]
    _set_p(tm, "ComTxModeTimePeriod", 0.025, "ECUC-FLOAT-PARAM-DEF")

    sig_rx = next(c for c in com_root.sub_containers if c.short_name == "VCU_GearSelectorReq")
    _set_p(sig_rx, "ComTimeout", 0.015, "ECUC-FLOAT-PARAM-DEF")

    diags = collect_period_divisibility_diagnostics(svc)
    assert len(diags) == 2
    by_param = {d.parameter_name: d for d in diags}
    assert by_param["ComTxModeTimePeriod"].code == "COM_PERIOD_NOT_MULTIPLE"
    assert by_param["ComTxModeTimePeriod"].workbench_tab == 1
    assert by_param["ComTxModeTimePeriod"].auto_fixable is True
    assert by_param["ComTimeout"].code == "COM_PERIOD_NOT_MULTIPLE"
    assert by_param["ComTimeout"].workbench_tab == 2
    assert by_param["ComTimeout"].auto_fixable is True

    # Valid multiples (20 ms, 50 ms) clear diagnostics
    _set_p(tm, "ComTxModeTimePeriod", 0.02, "ECUC-FLOAT-PARAM-DEF")
    _set_p(sig_rx, "ComTimeout", 0.05, "ECUC-FLOAT-PARAM-DEF")
    assert collect_period_divisibility_diagnostics(svc) == []

    # ComTimeBase fallback when ComMainFunctionTx/Rx containers are absent
    com_root.sub_containers = [
        c for c in com_root.sub_containers
        if not c.definition_ref.endswith("/ComMainFunctionTx") and not c.definition_ref.endswith("/ComMainFunctionRx")
    ]
    tb_c = _add_container(com_root, "ComTimeBase", "/MICROSAR/Com/ComConfig/ComTimeBase")
    _set_p(tb_c, "ComTxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")
    _set_p(tb_c, "ComRxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")
    _set_p(tm, "ComTxModeTimePeriod", 0.014, "ECUC-FLOAT-PARAM-DEF")
    fb_diags = collect_period_divisibility_diagnostics(svc)
    assert len(fb_diags) == 1
    assert fb_diags[0].parameter_name == "ComTxModeTimePeriod"


def test_compute_minimal_covering_filter_and_coverage_diagnostics(tmp_path):
    assert compute_minimal_covering_filter([(0x123, False)]) == (0x123, 0x7FF, "STANDARD")
    assert compute_minimal_covering_filter([(0x200, False), (0x201, False)]) == (0x200, 0x7FE, "STANDARD")
    ext_code, ext_mask, ext_kind = compute_minimal_covering_filter([(0x18FEF100, True)])
    assert (ext_code, ext_mask, ext_kind) == (0x18FEF100, 0x1FFFFFFF, "EXTENDED")
    mix_code, mix_mask, mix_kind = compute_minimal_covering_filter([(0x100, False), (0x18FEF100, True)])
    assert mix_kind == "MIXED"
    assert (0x100 & mix_mask) == (mix_code & mix_mask)
    assert (0x18FEF100 & mix_mask) == (mix_code & mix_mask)

    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    can_cfg_set = mods["Can"].containers[0]

    # Add HRH HOH with exact tight filter for 0x100 (while CanIfRxPdu_VCU_Cmd_Rx uses 0x301)
    hoh = _add_container(can_cfg_set, "CanIfHrhCfg_0_Hoh", "/MICROSAR/Can/CanConfigSet/CanHardwareObject")
    _set_p(hoh, "CanObjectType", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh, "CanHandleType", "BASIC", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh, "CanIdType", "STANDARD", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh, "CanObjectId", 0)
    _set_r(hoh, "CanControllerRef", "/ActiveEcuC/Can/CanConfigSet/CanController_0")
    flt = _add_container(hoh, "CanHwFilter", "/MICROSAR/Can/CanConfigSet/CanHardwareObject/CanHwFilter")
    _set_p(flt, "CanHwFilterCode", 0x100)
    _set_p(flt, "CanHwFilterMask", 0x7FF)

    # Link CanIfHrhCfg_0 via CanIfHrhIdSymRef
    canif_cfg = mods["CanIf"]
    hrh = next(c for c in _iter_containers_by_def(canif_cfg, "CanIfHrhCfg") if c.short_name == "CanIfHrhCfg_0")
    _set_r(hrh, "CanIfHrhIdSymRef", "/ActiveEcuC/Can/CanConfigSet/CanIfHrhCfg_0_Hoh")
    project.resolve_all_references(force=True)

    diags = collect_can_filter_coverage_diagnostics(svc)
    assert len(diags) == 1
    assert diags[0].code == "CAN_FILTER_NOT_COVERED"
    assert diags[0].workbench_tab == 6
    assert diags[0].auto_fixable is True

    # Extended CAN ID on STANDARD HOH triggers CAN_FILTER_NOT_COVERED even with mask=0
    _set_p(flt, "CanHwFilterCode", 0)
    _set_p(flt, "CanHwFilterMask", 0)
    # Current RX PDU is 0x301 STANDARD -> BASIC accept-all (0, 0) passes
    assert collect_can_filter_coverage_diagnostics(svc) == []

    # Switching RX PDU to extended ID on STANDARD HOH fails id_type check
    rx_pdu = _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg")[0]
    _set_p(rx_pdu, "CanIfRxPduCanId", 0x18FEF100)
    _set_p(rx_pdu, "CanIfRxPduCanIdType", "EXTENDED_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    ext_diags = collect_can_filter_coverage_diagnostics(svc)
    assert len(ext_diags) == 1
    assert ext_diags[0].code == "CAN_FILTER_NOT_COVERED"


def test_solving_all_10_families_end_to_end_and_idempotent(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)
    _attach_com_gw_bswmd(project)
    _add_gw_signals_and_group(project)
    _add_com_main_functions(project, tx_sec=0.01, rx_sec=0.01)
    svc = CommunicationWorkbenchService(project)

    # 1) PDU_LENGTH_MISMATCH (CanIf DLC=8 vs lower EcuC PduLength=4)
    ecuc_coll = mods["EcuC"].containers[0]
    tx_low = next(c for c in ecuc_coll.sub_containers if c.short_name == "MCU_Status_Tx_CanIf")
    _set_p(tx_low, "PduLength", 4)

    # 2) HANDLE_ID_DUPLICATE on CanNm (and CanIf/Com covered too)
    svc.update_cannm_global_config(main_function_period_ms=10.0, passive_mode_enabled=False)
    comm_nm = mods["ComM"].containers[0].sub_containers[0].sub_containers[0]
    _set_p(comm_nm, "ComMNmVariant", "NONE", "ECUC-ENUMERATION-PARAM-DEF")  # 9) CANNM_COMM_VARIANT_MISMATCH
    ch1 = svc.add_cannm_channel(
        channel_name="CanNmCh_0",
        comm_channel_ref="CN_CAN00",
        node_id=1,
        nid_position="CANNM_PDU_BYTE_0",   # 7) CANNM_NID_CBV_CONFLICT
        cbv_position="CANNM_PDU_BYTE_0",
        timeout_time_ms=125.0,             # 8) CANNM_TIMING_INVALID + CANNM_PERIOD_NOT_MULTIPLE
        msg_cycle_time_ms=200.0,
        msg_timeout_time_ms=210.0,
        repeat_message_time_ms=333.0,
        wait_bus_sleep_time_ms=0.0,
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )
    ch2 = svc.add_cannm_channel(
        channel_name="CanNmCh_1",
        comm_channel_ref="CN_CAN00",
        node_id=2,
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_1",
        timeout_time_ms=1000.0,
        msg_cycle_time_ms=100.0,
        msg_timeout_time_ms=60.0,
        repeat_message_time_ms=400.0,
        wait_bus_sleep_time_ms=500.0,
        rx_pdu_ref="NM_Rx_Pdu_2",
        tx_pdu_ref="NM_Tx_Pdu_2",
    )
    for sub in ch2.sub_containers:
        if "CanNmRxPduId" in sub.parameter_values:
            _set_p(sub, "CanNmRxPduId", 0)
        if "CanNmTxConfirmationPduId" in sub.parameter_values:
            _set_p(sub, "CanNmTxConfirmationPduId", 0)

    # 3) CAN_HARDWARE_OBJECT_MISSING / CAN_FILTER_MISSING / CAN_POLLING_PERIOD_MISSING (CanController_0 POLLING)
    can_ctrl0 = mods["Can"].containers[0].sub_containers[0]
    _set_p(can_ctrl0, "CanRxProcessing", "POLLING", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(can_ctrl0, "CanTxProcessing", "POLLING", "ECUC-ENUMERATION-PARAM-DEF")

    # 4) CAN_FILTER_NOT_COVERED on second CanController_1 + HRH_1 + existing HOH with tight filter
    can_ctrl1 = _add_container(mods["Can"].containers[0], "CanController_1", "/MICROSAR/Can/CanConfigSet/CanController")
    _set_p(can_ctrl1, "CanControllerId", 1)
    _set_p(can_ctrl1, "CanControllerActivation", True, "ECUC-BOOLEAN-PARAM-DEF")
    _set_p(can_ctrl1, "CanRxProcessing", "INTERRUPT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(can_ctrl1, "CanTxProcessing", "INTERRUPT", "ECUC-ENUMERATION-PARAM-DEF")

    hoh_cov = _add_container(mods["Can"].containers[0], "HOH_TightRx", "/MICROSAR/Can/CanConfigSet/CanHardwareObject")
    _set_p(hoh_cov, "CanObjectType", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh_cov, "CanHandleType", "BASIC", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh_cov, "CanIdType", "STANDARD", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(hoh_cov, "CanObjectId", 99)
    _set_r(hoh_cov, "CanControllerRef", "/ActiveEcuC/Can/CanConfigSet/CanController_1")
    flt_cov = _add_container(hoh_cov, "CanHwFilter", "/MICROSAR/Can/CanConfigSet/CanHardwareObject/CanHwFilter")
    _set_p(flt_cov, "CanHwFilterCode", 0x100)
    _set_p(flt_cov, "CanHwFilterMask", 0x7FF)

    canif_ctrl1 = _add_container(mods["CanIf"].containers[0], "CanIfCtrlCfg_1", "/MICROSAR/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg")
    _set_r(canif_ctrl1, "CanIfCtrlCanCtrlRef", "/ActiveEcuC/Can/CanConfigSet/CanController_1")
    hoh_drv = _iter_containers_by_def(mods["CanIf"], "CanIfInitHohCfg")[0]
    hrh1 = _add_container(hoh_drv, "CanIfHrhCfg_1", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg")
    _set_r(hrh1, "CanIfHrhCanCtrlIdRef", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_1")
    _set_r(hrh1, "CanIfHrhIdSymRef", "/ActiveEcuC/Can/CanConfigSet/HOH_TightRx")
    canif_init = _iter_containers_by_def(mods["CanIf"], "CanIfInitCfg")[0]
    rx_pdu1 = _add_container(canif_init, "CanIfRxPdu_Ext", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(rx_pdu1, "CanIfRxPduId", 1)
    _set_p(rx_pdu1, "CanIfRxPduCanId", 0x222)
    _set_p(rx_pdu1, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(rx_pdu1, "CanIfRxPduDlc", 8)
    _set_r(rx_pdu1, "CanIfRxPduHrhIdRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg_1")

    # 5) COM_PERIOD_NOT_MULTIPLE (TX + RX)
    com_root = mods["Com"].containers[0]
    ipdu_tx = next(c for c in com_root.sub_containers if c.short_name == "MCU_Status_Tx")
    tm = ipdu_tx.sub_containers[0].sub_containers[0].sub_containers[0]
    _set_p(tm, "ComTxModeTimePeriod", 0.025, "ECUC-FLOAT-PARAM-DEF")
    sig_rx = next(c for c in com_root.sub_containers if c.short_name == "VCU_GearSelectorReq")
    _set_p(sig_rx, "ComTimeout", 0.015, "ECUC-FLOAT-PARAM-DEF")

    # 6) COM_SIGNAL_GROUP_BROKEN + COM_IPDU_GROUP_BROKEN
    sgrp = next(c for c in com_root.sub_containers if c.short_name == "TxMirrorGrp")
    _append_r(sgrp, "ComSignalRefs", "/ActiveEcuC/Com/ComConfig/GhostSig")
    igrp = _add_container(com_root, "BrokenIpduGrp", "/MICROSAR/Com/ComConfig/ComIPduGroup")
    _append_r(igrp, "ComIPduRef", "/ActiveEcuC/Com/ComConfig/GhostIpdu")
    _append_r(ipdu_tx, "ComIPduGroupRef", "/ActiveEcuC/Com/ComConfig/GhostIpduGrp")

    # 10) COM_GW_DISABLED
    svc.add_com_gw_mapping(
        mapping_name="Gw_Gear",
        source_signal_ref="VCU_GearSelectorReq",
        dest_signal_refs=["MCU_GearEcho"],
        enable_gateway=False,
    )
    project.resolve_all_references(force=True)

    plan = plan_comm_solving(project)
    action_codes = {a.code for a in plan.actions}
    assert {
        "PDU_LENGTH_MISMATCH",
        "HANDLE_ID_DUPLICATE",
        "CAN_HARDWARE_OBJECT_MISSING",
        "CAN_FILTER_NOT_COVERED",
        "COM_PERIOD_NOT_MULTIPLE",
        "COM_SIGNAL_GROUP_BROKEN",
        "COM_IPDU_GROUP_BROKEN",
        "CANNM_NID_CBV_CONFLICT",
        "CANNM_TIMING_INVALID",
        "CANNM_COMM_VARIANT_MISMATCH",
        "COM_GW_DISABLED",
    }.issubset(action_codes)

    res = apply_comm_solving(project, plan)
    assert not res.failed
    assert not res.skipped_locked
    assert res.applied_count == len(plan.actions)

    # Verify ComGeneral/ComSignalGateway picked BSWMD MINIMALSIGNALPROCESSING
    com_gen = next(c for c in mods["Com"].containers if c.short_name == "ComGeneral")
    assert com_gen.parameter_values["ComSignalGateway"].value == "MINIMALSIGNALPROCESSING"
    # Verify filter updated to cover 0x222
    assert flt_cov.parameter_values["CanHwFilterCode"].value == 0x222
    assert flt_cov.parameter_values["CanHwFilterMask"].value == 0x7FF
    # Verify ComMNmVariant updated to FULL
    assert comm_nm.parameter_values["ComMNmVariant"].value == "FULL"
    # Verify TX length synchronized back to 8
    assert tx_low.parameter_values["PduLength"].value == 8
    # Verify NID/CBV conflict resolved cleanly
    assert ch1.parameter_values["CanNmPduNidPosition"].value == "CANNM_PDU_BYTE_0"
    assert ch1.parameter_values["CanNmPduCbvPosition"].value == "CANNM_PDU_BYTE_1"

    # Re-planning is now idempotent (0 auto-fixable actions left)
    replan = plan_comm_solving(project)
    assert replan.actions == []


def test_solving_global_cannm_period_zero(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    cannm_cfg = _attach_cannm_module(project, tmp_path)
    global_c = _add_container(cannm_cfg, "CanNmGlobalConfig", "/MICROSAR/CanNm/CanNmGlobalConfig")
    _set_p(global_c, "CanNmMainFunctionPeriod", 0.0, "ECUC-FLOAT-PARAM-DEF")

    plan = plan_comm_solving(project)
    mf_actions = [a for a in plan.actions if a.payload.get("kind") == "CANNM_GLOBAL_PERIOD"]
    assert len(mf_actions) == 1
    res = apply_comm_solving(project, plan)
    assert not res.failed and res.applied_count == 1
    assert global_c.parameter_values["CanNmMainFunctionPeriod"].value == pytest.approx(0.01)


def test_solving_selective_apply_and_pre_locked_skip(tmp_path, monkeypatch):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)
    _attach_com_gw_bswmd(project)
    _add_gw_signals_and_group(project)
    svc = CommunicationWorkbenchService(project)

    svc.update_cannm_global_config(main_function_period_ms=10.0)
    svc.add_cannm_channel(
        channel_name="Ch_Pos",
        comm_channel_ref="CN_CAN00",
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_0",
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )
    svc.add_com_gw_mapping(
        mapping_name="Gw_1",
        source_signal_ref="VCU_GearSelectorReq",
        dest_signal_refs=["MCU_GearEcho"],
        enable_gateway=False,
    )

    plan = plan_comm_solving(project)
    gw_act = next(a for a in plan.actions if a.code == "COM_GW_DISABLED")
    nm_act = next(a for a in plan.actions if a.code == "CANNM_NID_CBV_CONFLICT")

    # Selective apply only fixes COM_GW_DISABLED, leaving CANNM_NID_CBV_CONFLICT pending
    sel_res = apply_comm_solving(project, plan, selected_action_ids=[gw_act.action_id])
    assert sel_res.applied_actions == [gw_act.action_id]
    remaining_codes = {a.code for a in plan_comm_solving(project).actions}
    assert "COM_GW_DISABLED" not in remaining_codes
    assert nm_act.code in remaining_codes

    # PreLockedError on CanNm is skipped cleanly while Com actions would still run
    cannm_mgr = project.module_managers["CanNm"]
    monkeypatch.setattr(
        cannm_mgr,
        "check_editable",
        lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("CanNm locked")),
    )
    locked_res = apply_comm_solving(project)
    assert locked_res.skipped_locked


def test_real_startapplication_no_false_period_cannm_or_gw_diags():
    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)
    diags = svc.collect_diagnostics()
    bad = [
        d for d in diags
        if d.code == "COM_PERIOD_NOT_MULTIPLE" or d.code.startswith(("CANNM_", "COM_GW_"))
    ]
    assert bad == [], f"Unexpected diagnostics in StartApplication.dpa: {bad}"


def test_real_startapplication1_filter_coverage_and_in_memory_solving():
    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication1.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)

    assert [d for d in svc.collect_diagnostics() if d.code == "COM_PERIOD_NOT_MULTIPLE"] == []

    flt_diags = [d for d in svc.collect_diagnostics() if d.code == "CAN_FILTER_NOT_COVERED"]
    if not any("CN_MotorDomain_83da2737_Rx" in d.message for d in flt_diags):
        can_cfg = svc._cfg("Can")
        for hoh in _iter_containers_by_def(can_cfg, "CanHardwareObject"):
            if hoh.short_name == "CN_MotorDomain_83da2737_Rx":
                for sub in hoh.sub_containers:
                    if sub.short_name == "CanHwFilter":
                        _set_p(sub, "CanHwFilterCode", 0x7FF)
                        _set_p(sub, "CanHwFilterMask", 0x7FF)
        flt_diags = [d for d in svc.collect_diagnostics() if d.code == "CAN_FILTER_NOT_COVERED"]
    assert any("CN_MotorDomain_83da2737_Rx" in d.message for d in flt_diags)

    plan = plan_comm_solving(svc)
    flt_actions = [a for a in plan.actions if a.code == "CAN_FILTER_NOT_COVERED"]
    assert flt_actions
    res = apply_comm_solving(svc, plan, selected_action_ids=[a.action_id for a in flt_actions])
    assert not res.failed and res.applied_count == len(flt_actions)
    assert [d for d in svc.collect_diagnostics() if d.code == "CAN_FILTER_NOT_COVERED"] == []


def test_solving_p3b_five_families_and_ipdum_secoc_handle_ids(tmp_path):
    from tests.core.test_communication_ipdum_secoc import _attach_ipdum_module, _attach_secoc_and_csm
    from tests.core.test_communication_pnc import _setup_pnc_project

    project, svc = _setup_pnc_project(tmp_path)
    ipdum_cfg = _attach_ipdum_module(project, tmp_path)
    secoc_cfg = _attach_secoc_and_csm(project, tmp_path)

    # 1) IPDUM_STATIC_FLAG_MISMATCH + IpduM HandleId duplicate
    svc.update_ipdum_global_config(static_part_exists=True)
    svc.add_ipdum_pathway(
        pathway_name="TxMux_0",
        direction="TX",
        mux_pdu_ref="MuxOut_Pdu",
        selector_position=0,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        dynamic_parts=[
            ("Dyn0", "MuxDyn0_Pdu", 0, [(8, 8)]),
            ("Dyn1", "MuxDyn1_Pdu", 1, [(8, 8)]),
        ],
    )
    dyn_parts = list(_iter_containers_by_def(ipdum_cfg, "IpduMTxDynamicPart"))
    _set_p(dyn_parts[1], "IpduMTxDynamicHandleId", 0)

    # 2) SECOC_FRESHNESS_TRUNC_INVALID + SECOC_PDU_LENGTH_INSUFFICIENT + SecOC HandleId duplicate
    svc.add_secoc_pdu_processing(
        name="SecOC_Tx_0",
        direction="TX",
        data_id=0x201,
        freshness_value_id=1,
        freshness_value_length=16,
        freshness_value_tx_length=32,  # invalid > 16
        auth_info_tx_length=96,        # insufficient length for 16-byte SecTx_Secured
        auth_pdu_header_length=1,
        authentic_pdu_ref="SecTx_Auth",
        secured_pdu_ref="SecTx_Secured",
        csm_job_ref="CsmJob_MacGen",
    )
    svc.add_secoc_pdu_processing(
        name="SecOC_Tx_1",
        direction="TX",
        data_id=0x202,
        freshness_value_id=2,
        freshness_value_length=64,
        freshness_value_tx_length=16,
        auth_info_tx_length=24,
        authentic_pdu_ref="SecTx_Auth",
        secured_pdu_ref="SecTx_Secured",
        csm_job_ref="CsmJob_MacGen",
    )
    auth_layers = list(_iter_containers_by_def(secoc_cfg, "SecOCTxAuthenticPduLayer"))
    _set_p(auth_layers[1], "SecOCTxAuthenticLayerPduId", 0)

    # 3) CANNM_PNC_OFFSET_OVERLAP + CANNM_PNC_MASK_MISMATCH
    svc.update_cannm_pnc_info(
        pn_info_offset=0,  # overlaps Byte 0 NID & Byte 1 CBV
        pn_info_length=8,
        counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE",
        comm_pnc_support=True,
    )
    svc.add_comm_pnc(pnc_name="ComMPnc_16", pnc_id=16, channel_refs=["CN_CAN00"], sync_mask=False)

    plan = plan_comm_solving(svc)
    action_codes = {a.code for a in plan.actions}
    assert {
        "IPDUM_STATIC_FLAG_MISMATCH",
        "SECOC_FRESHNESS_TRUNC_INVALID",
        "SECOC_PDU_LENGTH_INSUFFICIENT",
        "CANNM_PNC_OFFSET_OVERLAP",
        "HANDLE_ID_DUPLICATE",
    } <= action_codes

    res = apply_comm_solving(svc, plan)
    assert not res.failed
    assert res.applied_count >= 5

    # Once offset overlap is fixed (offset -> 2), CANNM_PNC_MASK_MISMATCH becomes actionable & repairable
    plan2 = plan_comm_solving(svc)
    mask_actions = [a for a in plan2.actions if a.code == "CANNM_PNC_MASK_MISMATCH"]
    assert mask_actions
    res2 = apply_comm_solving(svc, plan2, selected_action_ids=[a.action_id for a in mask_actions])
    assert not res2.failed and res2.applied_count == len(mask_actions)

    # Check repaired states and idempotency
    assert svc.get_ipdum_global_config().static_part_exists is False
    sec_row = next(r for r in svc.list_secoc_pdu_rows() if r.name == "SecOC_Tx_0")
    assert sec_row.freshness_value_tx_length == 16
    assert sec_row.secured_pdu_length >= 8 + 1 + 2 + 12
    pnc_info = svc.get_cannm_pnc_info()
    assert pnc_info.pn_info_offset >= 2
    assert pnc_info.filter_mask_bytes.get(0, 0) & 0x01

    remaining_codes = {a.code for a in plan_comm_solving(svc).actions}
    assert not (
        {
            "IPDUM_STATIC_FLAG_MISMATCH",
            "SECOC_FRESHNESS_TRUNC_INVALID",
            "SECOC_PDU_LENGTH_INSUFFICIENT",
            "CANNM_PNC_OFFSET_OVERLAP",
            "CANNM_PNC_MASK_MISMATCH",
        }
        & remaining_codes
    )
    assert not any(
        d.code == "HANDLE_ID_DUPLICATE" and d.module_name in ("IpduM", "SecOC")
        for d in svc.collect_diagnostics()
    )


def test_real_projects_no_false_ipdum_secoc_pnc_diags():
    candidates = [
        Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa"),
        Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa"),
        Path("/Users/qlwang/Desktop/未命名文件夹/StartApplication1/StartApplication1.dpa"),
    ]
    existing = [p for p in candidates if p.is_file()]
    if not existing:
        pytest.skip("No external real-project .dpa fixtures available")
    for dpa in existing:
        project, _ = WorkspaceManager().load_project(dpa)
        svc = CommunicationWorkbenchService(project)
        bad = [
            d
            for d in svc.collect_diagnostics()
            if d.code.startswith(("IPDUM_", "SECOC_", "CANNM_PNC_"))
        ]
        assert bad == [], f"Unexpected P3-B diagnostics in {dpa}: {bad}"
