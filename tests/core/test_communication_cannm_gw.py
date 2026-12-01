"""Core unit tests for CanNm network management and ComGwMapping signal gateways."""

from pathlib import Path

import pytest

from autosar_configurator.core.communication import (
    COMM_MODULES,
    CommunicationWorkbenchService,
)
from autosar_configurator.core.communication.cannm_gw import (
    collect_cannm_diagnostics,
    collect_com_gw_diagnostics,
    resolve_com_signal_gateway_enable_value,
)
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from tests.core.test_communication_service import (
    _add_container,
    _append_r,
    _set_p,
    _set_r,
    build_synthetic_comm_project,
)


def _attach_cannm_module(project, tmp_path: Path):
    """Attach a CanNm module plus extra NM PDUs under EcuC/EcucPduCollection."""
    mdef = EcucModuleDef("CanNm", definition_ref="/MICROSAR/CanNm")
    mgr = project.add_module(mdef, tmp_path / "comm_proj" / "Config" / "ECUC" / "CanNm.arxml")
    mgr.configuration.definition_ref = "/MICROSAR/CanNm"

    ecuc_cfg = project.module_managers["EcuC"].configuration
    ecuc_coll = ecuc_cfg.containers[0]
    for pdu_name in ("NM_Rx_Pdu", "NM_Tx_Pdu", "NM_Rx_Pdu_2", "NM_Tx_Pdu_2"):
        p = _add_container(ecuc_coll, pdu_name, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _set_p(p, "PduLength", 8)
    project.resolve_all_references(force=True)
    return mgr.configuration


def _attach_com_gw_bswmd(project):
    """Populate MICROSAR-like ComGeneral/ComSignalGateway enum literals on Com BSWMD."""
    com_mgr = project.module_managers["Com"]
    gen_def = EcucContainerDef("ComGeneral", definition_ref="/MICROSAR/Com/ComGeneral")
    gen_def.add_parameter(
        EcucParameterDef(
            short_name="ComSignalGateway",
            param_type=EcucParameterType.ENUMERATION,
            literals=["NONE", "MINIMALSIGNALPROCESSING", "COMPLETESIGNALPROCESSING"],
            default_value="NONE",
            definition_ref="/MICROSAR/Com/ComGeneral/ComSignalGateway",
        )
    )
    com_mgr.module_def.containers["ComGeneral"] = gen_def


def _add_gw_signals_and_group(project):
    """Add 4-bit TX signals (ComSignal + ComGroupSignal) matching VCU_GearSelectorReq width."""
    com_cfg = project.module_managers["Com"].configuration
    com_root = com_cfg.containers[0]
    ipdu_tx = next(c for c in com_root.sub_containers if c.short_name == "MCU_Status_Tx")

    sig_tx_4b = _add_container(com_root, "MCU_GearEcho", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_tx_4b, "ComBitPosition", 48)
    _set_p(sig_tx_4b, "ComBitSize", 4)
    _set_p(sig_tx_4b, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_tx_4b, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_tx_4b, "ComHandleId", 3)
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_GearEcho")

    sig_tx_4b_2 = _add_container(com_root, "MCU_GearEcho2", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_tx_4b_2, "ComBitPosition", 52)
    _set_p(sig_tx_4b_2, "ComBitSize", 4)
    _set_p(sig_tx_4b_2, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_tx_4b_2, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_tx_4b_2, "ComHandleId", 4)
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_GearEcho2")

    sgrp = _add_container(com_root, "TxMirrorGrp", "/MICROSAR/Com/ComConfig/ComSignalGroup")
    _set_p(sgrp, "ComHandleId", 0)
    gsig = _add_container(sgrp, "GrpTxGear", "/MICROSAR/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _set_p(gsig, "ComBitPosition", 56)
    _set_p(gsig, "ComBitSize", 4)
    _set_p(gsig, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _append_r(ipdu_tx, "ComIPduSignalGroupRef", "/ActiveEcuC/Com/ComConfig/TxMirrorGrp")

    project.resolve_all_references(force=True)
    return sig_tx_4b, sig_tx_4b_2, gsig


def test_cannm_global_and_channel_crud_and_handle_ids(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    assert "CanNm" in COMM_MODULES
    assert svc.get_cannm_global_config() is None
    assert svc.list_cannm_channel_rows() == []

    _attach_cannm_module(project, tmp_path)
    svc.update_cannm_global_config(
        main_function_period_ms=10.0,
        passive_mode_enabled=False,
        bus_load_reduction_enabled=True,
        com_user_data_support=True,
        pn_eira_calc_enabled=True,
    )
    ginfo = svc.get_cannm_global_config()
    assert ginfo is not None
    assert ginfo.main_function_period_sec == pytest.approx(0.01)
    assert ginfo.passive_mode_enabled is False
    assert ginfo.bus_load_reduction_enabled is True
    assert ginfo.com_user_data_support is True
    assert ginfo.pn_eira_calc_enabled is True

    svc.add_cannm_channel(
        channel_name="CanNmCh_0",
        comm_channel_ref="CN_CAN00",
        node_id=0x1A,
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_1",
        timeout_time_ms=1000.0,
        msg_cycle_time_ms=100.0,
        msg_cycle_offset_ms=10.0,
        msg_timeout_time_ms=60.0,
        repeat_message_time_ms=400.0,
        wait_bus_sleep_time_ms=750.0,
        immediate_nm_transmissions=3,
        immediate_nm_cycle_time_ms=20.0,
        user_data_length=6,
        active_wakeup_bit_enabled=True,
        pn_enabled=True,
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )

    rows = svc.list_cannm_channel_rows()
    assert len(rows) == 1
    row = rows[0]
    assert row.channel_name == "CanNmCh_0"
    assert row.comm_channel_name == "CN_CAN00"
    assert row.comm_nm_variant == "FULL"
    assert row.node_id == 0x1A
    assert row.nid_position == "CANNM_PDU_BYTE_0"
    assert row.cbv_position == "CANNM_PDU_BYTE_1"
    assert row.timeout_time_ms == pytest.approx(1000.0)
    assert row.msg_cycle_time_ms == pytest.approx(100.0)
    assert row.msg_cycle_offset_ms == pytest.approx(10.0)
    assert row.msg_timeout_time_ms == pytest.approx(60.0)
    assert row.repeat_message_time_ms == pytest.approx(400.0)
    assert row.wait_bus_sleep_time_ms == pytest.approx(750.0)
    assert row.immediate_nm_transmissions == 3
    assert row.immediate_nm_cycle_time_ms == pytest.approx(20.0)
    assert row.user_data_length == 6
    assert row.active_wakeup_bit_enabled is True
    assert row.pn_enabled is True
    assert row.rx_pdu_names == ["NM_Rx_Pdu"]
    assert row.rx_pdu_ids == [0]
    assert row.tx_pdu_name == "NM_Tx_Pdu"
    assert row.tx_pdu_id == 0
    assert not collect_cannm_diagnostics(svc)

    # Update fields
    svc.update_cannm_channel(
        "CanNmCh_0",
        node_id=0x2B,
        msg_cycle_time_ms=200.0,
        timeout_time_ms=1200.0,
        active_wakeup_bit_enabled=False,
        rx_pdu_ref="NM_Rx_Pdu_2",
        tx_pdu_ref="NM_Tx_Pdu_2",
    )
    updated = svc.list_cannm_channel_rows()[0]
    assert updated.node_id == 0x2B
    assert updated.msg_cycle_time_ms == pytest.approx(200.0)
    assert updated.timeout_time_ms == pytest.approx(1200.0)
    assert updated.active_wakeup_bit_enabled is False
    assert updated.rx_pdu_names == ["NM_Rx_Pdu_2"]
    assert updated.tx_pdu_name == "NM_Tx_Pdu_2"

    # Second channel with duplicate CanNmRxPduId / CanNmTxConfirmationPduId
    ch2 = svc.add_cannm_channel(
        channel_name="CanNmCh_1",
        comm_channel_ref="CN_CAN00",
        node_id=0x2C,
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )
    for sub in ch2.sub_containers:
        if "CanNmRxPduId" in sub.parameter_values:
            _set_p(sub, "CanNmRxPduId", 0)
        if "CanNmTxConfirmationPduId" in sub.parameter_values:
            _set_p(sub, "CanNmTxConfirmationPduId", 0)

    dup_diags = [
        d for d in svc.collect_diagnostics()
        if d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "CanNm"
    ]
    assert len(dup_diags) == 2
    assert all(d.workbench_tab == 7 and d.auto_fixable for d in dup_diags)

    counts = svc.recompute_handle_ids(("CanNm",))
    assert counts["CanNm"] == 2
    rows_after = {r.channel_name: r for r in svc.list_cannm_channel_rows()}
    assert {rows_after["CanNmCh_0"].rx_pdu_ids[0], rows_after["CanNmCh_1"].rx_pdu_ids[0]} == {0, 1}
    assert {rows_after["CanNmCh_0"].tx_pdu_id, rows_after["CanNmCh_1"].tx_pdu_id} == {0, 1}
    assert not [
        d for d in svc.collect_diagnostics()
        if d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "CanNm"
    ]

    assert svc.delete_cannm_channel("CanNmCh_1") is True
    assert [r.channel_name for r in svc.list_cannm_channel_rows()] == ["CanNmCh_0"]
    assert svc.delete_cannm_channel("MissingCh") is False


def test_cannm_diagnostics_rules(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    cannm_cfg = _attach_cannm_module(project, tmp_path)
    svc = CommunicationWorkbenchService(project)
    svc.update_cannm_global_config(main_function_period_ms=10.0, passive_mode_enabled=False)

    # 1) Same byte NID/CBV conflict + timing invalid + period not multiple + broken refs + variant mismatch
    comm_cfg = project.module_managers["ComM"].configuration
    comm_nm = comm_cfg.containers[0].sub_containers[0].sub_containers[0]
    _set_p(comm_nm, "ComMNmVariant", "NONE", "ECUC-ENUMERATION-PARAM-DEF")

    svc.add_cannm_channel(
        channel_name="Ch_Err",
        comm_channel_ref="CN_CAN00",
        node_id=1,
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_0",
        timeout_time_ms=125.0,
        msg_cycle_time_ms=200.0,
        msg_timeout_time_ms=210.0,
        repeat_message_time_ms=400.0,
        wait_bus_sleep_time_ms=0.0,
        rx_pdu_ref="",
        tx_pdu_ref="",
    )

    diags = collect_cannm_diagnostics(svc)
    codes = {d.code for d in diags}
    assert {
        "CANNM_NID_CBV_CONFLICT",
        "CANNM_TIMING_INVALID",
        "CANNM_PERIOD_NOT_MULTIPLE",
        "CANNM_BROKEN_REF",
        "CANNM_COMM_VARIANT_MISMATCH",
    }.issubset(codes)
    assert all(d.workbench_tab == 7 for d in diags)

    # 2) Gap rule: CANNM_PDU_OFF + CANNM_PDU_BYTE_1 is also a conflict
    svc.update_cannm_channel(
        "Ch_Err",
        nid_position="CANNM_PDU_OFF",
        cbv_position="CANNM_PDU_BYTE_1",
        timeout_time_ms=1000.0,
        msg_cycle_time_ms=100.0,
        msg_timeout_time_ms=60.0,
        wait_bus_sleep_time_ms=500.0,
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
    )
    codes_gap = {d.code for d in collect_cannm_diagnostics(svc)}
    assert "CANNM_NID_CBV_CONFLICT" in codes_gap
    assert "CANNM_TIMING_INVALID" not in codes_gap
    assert "CANNM_PERIOD_NOT_MULTIPLE" not in codes_gap
    assert "CANNM_BROKEN_REF" not in codes_gap

    # 3) Passive mode suppresses CanNmMsgCycleTime=0 / TxPdu checks, but checks PASSIVE variant
    svc.update_cannm_global_config(passive_mode_enabled=True)
    _set_p(comm_nm, "ComMNmVariant", "FULL", "ECUC-ENUMERATION-PARAM-DEF")
    svc.update_cannm_channel(
        "Ch_Err",
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_1",
        msg_cycle_time_ms=0.0,
        msg_timeout_time_ms=0.0,
        tx_pdu_ref="",
    )
    passive_diags = collect_cannm_diagnostics(svc)
    passive_codes = {d.code for d in passive_diags}
    assert "CANNM_TIMING_INVALID" not in passive_codes
    assert "CANNM_BROKEN_REF" not in passive_codes
    assert "CANNM_COMM_VARIANT_MISMATCH" in passive_codes

    # 4) Broken CanNmComMNetworkHandleRef reports CANNM_BROKEN_REF
    ch_c = next(c for c in cannm_cfg.containers[0].sub_containers if c.short_name == "Ch_Err")
    _set_r(ch_c, "CanNmComMNetworkHandleRef", "/ActiveEcuC/ComM/ComMConfigSet/DoesNotExist")
    assert "CANNM_BROKEN_REF" in {d.code for d in collect_cannm_diagnostics(svc)}


def test_com_gw_dual_reader_1_to_n_crud_and_diagnostics(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_com_gw_bswmd(project)
    _add_gw_signals_and_group(project)
    svc = CommunicationWorkbenchService(project)

    # Resolving BSWMD ComSignalGateway prefers MINIMALSIGNALPROCESSING over NONE
    val, dtype = resolve_com_signal_gateway_enable_value(svc)
    assert val == "MINIMALSIGNALPROCESSING"
    assert dtype == "ECUC-ENUMERATION-PARAM-DEF"

    # Canonical flat mapping + 1-to-N fan-out (ComSignal + ComGroupSignal)
    svc.add_com_gw_mapping(
        mapping_name="Gw_GearFanOut",
        source_signal_ref="VCU_GearSelectorReq",
        dest_signal_refs=["MCU_GearEcho"],
        enable_gateway=True,
    )
    svc.add_com_gw_destination("Gw_GearFanOut", "GrpTxGear")

    rows = svc.list_com_gw_rows()
    assert len(rows) == 2
    assert all(r.mapping_name == "Gw_GearFanOut" for r in rows)
    assert {r.dest_signal_name for r in rows} == {"MCU_GearEcho", "GrpTxGear"}
    assert all(r.source_direction == "RX" and r.dest_direction == "TX" for r in rows)
    assert all(
        r.dest_bit_size == 4
        and not (
            r.has_broken_src
            or r.has_broken_dest
            or r.has_direction_error
            or r.has_size_mismatch
            or r.has_dest_conflict
        )
        for r in rows
    )
    assert not collect_com_gw_diagnostics(svc)

    # Also read legacy/manual nested wrapper container structure (ComGwSource -> ComGwSignal)
    com_cfg = project.module_managers["Com"].configuration
    com_root = com_cfg.containers[0]
    nested_map = _add_container(com_root, "Gw_Nested", "/MICROSAR/Com/ComConfig/ComGwMapping")
    n_src_wrap = _add_container(nested_map, "ComGwSource", "/MICROSAR/Com/ComConfig/ComGwMapping/ComGwSource")
    n_src_sig = _add_container(n_src_wrap, "ComGwSignal", "/MICROSAR/Com/ComConfig/ComGwMapping/ComGwSource/ComGwSignal")
    _set_r(n_src_sig, "ComGwSignalRef", "/ActiveEcuC/Com/ComConfig/VCU_GearSelectorReq")
    n_dst_wrap = _add_container(nested_map, "ComGwDestination", "/MICROSAR/Com/ComConfig/ComGwMapping/ComGwDestination")
    n_dst_sig = _add_container(
        n_dst_wrap, "ComGwSignal", "/MICROSAR/Com/ComConfig/ComGwMapping/ComGwDestination/ComGwSignal"
    )
    _set_r(n_dst_sig, "ComGwSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_GearEcho2")
    project.resolve_all_references(force=True)

    nested_rows = [r for r in svc.list_com_gw_rows() if r.mapping_name == "Gw_Nested"]
    assert len(nested_rows) == 1
    assert nested_rows[0].source_signal_name == "VCU_GearSelectorReq"
    assert nested_rows[0].dest_signal_name == "MCU_GearEcho2"
    assert not (
        nested_rows[0].has_broken_src
        or nested_rows[0].has_broken_dest
        or nested_rows[0].has_direction_error
        or nested_rows[0].has_size_mismatch
        or nested_rows[0].has_dest_conflict
    )

    # Update destination & remove one branch
    svc.update_com_gw_mapping(
        "Gw_Nested",
        source_signal_ref="VCU_GearSelectorReq",
        dest_container_name="ComGwDestination",
        dest_signal_ref="MCU_GearEcho",
    )
    # Now both Gw_GearFanOut and Gw_Nested write to MCU_GearEcho -> COM_GW_DEST_CONFLICT
    assert "COM_GW_DEST_CONFLICT" in {d.code for d in collect_com_gw_diagnostics(svc)}

    # Removing 1 branch of Gw_GearFanOut keeps the other; removing the last raises ValueError
    fan_rows = [r for r in svc.list_com_gw_rows() if r.mapping_name == "Gw_GearFanOut"]
    echo_branch = next(r.dest_container_name for r in fan_rows if r.dest_signal_name == "MCU_GearEcho")
    assert svc.remove_com_gw_destination("Gw_GearFanOut", echo_branch) is True
    rem_rows = [r for r in svc.list_com_gw_rows() if r.mapping_name == "Gw_GearFanOut"]
    assert len(rem_rows) == 1 and rem_rows[0].dest_signal_name == "GrpTxGear"
    with pytest.raises(ValueError, match="最后一个目的分支"):
        svc.remove_com_gw_destination("Gw_GearFanOut", rem_rows[0].dest_container_name)

    assert svc.delete_com_gw_mapping("Gw_Nested") is True

    # Diagnostic checks: COM_GW_DISABLED, COM_GW_SIZE_MISMATCH, COM_GW_DIRECTION_INVALID, COM_GW_BROKEN_REF
    com_gen = next(c for c in com_cfg.containers if c.short_name == "ComGeneral")
    _set_p(com_gen, "ComSignalGateway", "NONE", "ECUC-ENUMERATION-PARAM-DEF")
    svc.add_com_gw_mapping(
        mapping_name="Gw_SizeBad",
        source_signal_ref="VCU_GearSelectorReq",  # 4-bit RX
        dest_signal_refs=["MCU_StatusByte"],     # 8-bit TX
        enable_gateway=False,
    )
    svc.add_com_gw_mapping(
        mapping_name="Gw_DirBad",
        source_signal_ref="MCU_MaxTrq_EST",       # TX used as source
        dest_signal_refs=["VCU_GearSelectorReq"],  # RX used as dest
        enable_gateway=False,
    )
    svc.add_com_gw_mapping(
        mapping_name="Gw_Broken",
        source_signal_ref="NoSuchSrcSig",
        dest_signal_refs=["NoSuchDstSig"],
        enable_gateway=False,
    )

    gw_diags = collect_com_gw_diagnostics(svc)
    gw_codes = {d.code for d in gw_diags}
    assert {
        "COM_GW_DISABLED",
        "COM_GW_SIZE_MISMATCH",
        "COM_GW_DIRECTION_INVALID",
        "COM_GW_BROKEN_REF",
    }.issubset(gw_codes)
    assert all(d.workbench_tab == 3 for d in gw_diags)
    disabled_diag = next(d for d in gw_diags if d.code == "COM_GW_DISABLED")
    assert disabled_diag.auto_fixable is True


def test_cannm_and_com_gw_pre_locked_guards(tmp_path, monkeypatch):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)
    _add_gw_signals_and_group(project)
    svc = CommunicationWorkbenchService(project)

    cannm_mgr = project.module_managers["CanNm"]
    monkeypatch.setattr(
        cannm_mgr,
        "check_editable",
        lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("CanNm locked")),
    )
    with pytest.raises(PreLockedError):
        svc.add_cannm_channel(channel_name="LockedCh", comm_channel_ref="CN_CAN00")
    assert svc.list_cannm_channel_rows() == []

    com_mgr = project.module_managers["Com"]
    monkeypatch.setattr(
        com_mgr,
        "check_editable",
        lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("Com locked")),
    )
    with pytest.raises(PreLockedError):
        svc.add_com_gw_mapping(
            mapping_name="LockedGw",
            source_signal_ref="VCU_GearSelectorReq",
            dest_signal_refs=["MCU_GearEcho"],
        )
    assert svc.list_com_gw_rows() == []
