"""Core unit tests for IpduM multiplexed PDUs, DBC M/m<N> derivation, and SecOC."""

from pathlib import Path

import pytest

from autosar_configurator.core.communication import (
    COMM_MODULES,
    CommunicationWorkbenchService,
    apply_dbc_sync,
    plan_dbc_sync,
)
from autosar_configurator.core.communication.service import _iter_containers_by_def, _param_int, _param_str
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.model.definition_model import EcucModuleDef
from tests.core.test_communication_service import (
    _add_container,
    _set_p,
    _set_r,
    build_synthetic_comm_project,
)


def _attach_ipdum_module(project, tmp_path: Path):
    """Attach an IpduM module and extra EcuC PDUs for mux/static/dynamic testing."""
    mdef = EcucModuleDef("IpduM", definition_ref="/MICROSAR/IpduM")
    mgr = project.add_module(mdef, tmp_path / "comm_proj" / "Config" / "ECUC" / "IpduM.arxml")
    mgr.configuration.definition_ref = "/MICROSAR/IpduM"

    ecuc_coll = project.module_managers["EcuC"].configuration.containers[0]
    for pname, plen in (
        ("MuxOut_Pdu", 8),
        ("MuxStatic_Pdu", 8),
        ("MuxDyn0_Pdu", 8),
        ("MuxDyn1_Pdu", 8),
        ("MuxRxIn_Pdu", 8),
        ("MuxRxStatic_Pdu", 8),
        ("MuxRxDyn0_Pdu", 8),
    ):
        p = _add_container(ecuc_coll, pname, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _set_p(p, "PduLength", plen)
    project.resolve_all_references(force=True)
    return mgr.configuration


def _attach_secoc_and_csm(project, tmp_path: Path):
    """Attach SecOC and Csm (with sample CsmJobs) modules plus EcuC PDUs."""
    csm_def = EcucModuleDef("Csm", definition_ref="/MICROSAR/Csm")
    csm_mgr = project.add_module(csm_def, tmp_path / "comm_proj" / "Config" / "ECUC" / "Csm.arxml")
    csm_mgr.configuration.definition_ref = "/MICROSAR/Csm"
    csm_jobs = _add_container(csm_mgr.configuration, "CsmJobs", "/MICROSAR/Csm/CsmJobs")
    _add_container(csm_jobs, "CsmJob_MacGen", "/MICROSAR/Csm/CsmJobs/CsmJob")
    _add_container(csm_jobs, "CsmJob_MacVerify", "/MICROSAR/Csm/CsmJobs/CsmJob")

    secoc_def = EcucModuleDef("SecOC", definition_ref="/MICROSAR/SecOC")
    secoc_mgr = project.add_module(secoc_def, tmp_path / "comm_proj" / "Config" / "ECUC" / "SecOC.arxml")
    secoc_mgr.configuration.definition_ref = "/MICROSAR/SecOC"

    ecuc_coll = project.module_managers["EcuC"].configuration.containers[0]
    for pname, plen in (
        ("SecTx_Auth", 8),
        ("SecTx_Secured", 16),
        ("SecRx_Secured", 16),
        ("SecRx_Auth", 8),
        ("SecSplit_Auth", 8),
        ("SecSplit_Crypto", 8),
        ("CanIf_SecTx", 16),
        ("CanIf_SecRx", 16),
    ):
        p = _add_container(ecuc_coll, pname, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _set_p(p, "PduLength", plen)

    # Extra CanIf TX/RX PDUs and ComIPdus for chain wiring test
    canif_init = next(
        c for c in _iter_containers_by_def(project.module_managers["CanIf"].configuration, "CanIfInitCfg")
    )
    tx_pdu = _add_container(canif_init, "CanIf_SecTx_Msg", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(tx_pdu, "CanIfTxPduCanId", 0x310)
    _set_p(tx_pdu, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tx_pdu, "CanIfTxPduDlc", 16)
    _set_p(tx_pdu, "CanIfTxPduId", 1)
    _set_p(tx_pdu, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(tx_pdu, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_0")
    _set_r(tx_pdu, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/CanIf_SecTx")

    rx_pdu = _add_container(canif_init, "CanIf_SecRx_Msg", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(rx_pdu, "CanIfRxPduCanId", 0x311)
    _set_p(rx_pdu, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(rx_pdu, "CanIfRxPduDlc", 16)
    _set_p(rx_pdu, "CanIfRxPduId", 1)
    _set_p(rx_pdu, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(rx_pdu, "CanIfRxPduHrhIdRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg_0")
    _set_r(rx_pdu, "CanIfRxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/CanIf_SecRx")

    com_root = project.module_managers["Com"].configuration.containers[0]
    com_tx = _add_container(com_root, "Com_SecTx_Ipdu", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(com_tx, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(com_tx, "ComIPduHandleId", 1)
    _set_p(com_tx, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(com_tx, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/SecTx_Auth")

    com_rx = _add_container(com_root, "Com_SecRx_Ipdu", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(com_rx, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(com_rx, "ComIPduHandleId", 2)
    _set_p(com_rx, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(com_rx, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/SecRx_Auth")

    project.resolve_all_references(force=True)
    return secoc_mgr.configuration


def test_ipdum_global_tx_rx_crud_and_handle_ids(tmp_path):
    assert "IpduM" in COMM_MODULES and "SecOC" in COMM_MODULES
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    svc = CommunicationWorkbenchService(project)

    svc.update_ipdum_global_config(
        static_part_exists=True,
        header_byte_order="BIG_ENDIAN",
        tx_time_base_ms=10.0,
        rx_time_base_ms=5.0,
    )
    g = svc.get_ipdum_global_config()
    assert g is not None
    assert g.static_part_exists is True
    assert g.header_byte_order == "BIG_ENDIAN"
    assert g.tx_time_base_sec == pytest.approx(0.01)
    assert g.rx_time_base_sec == pytest.approx(0.005)

    svc.add_ipdum_pathway(
        pathway_name="TxMux_0",
        direction="TX",
        mux_pdu_ref="MuxOut_Pdu",
        selector_position=0,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        trigger_mode="DYNAMIC_PART_TRIGGER",
        static_pdu_ref="MuxStatic_Pdu",
        static_segments=[(8, 8)],
        dynamic_parts=[("Dyn_m0", "MuxDyn0_Pdu", 0, [(16, 16)])],
    )
    svc.add_ipdum_dynamic_part(
        "TxMux_0",
        part_name="Dyn_m1",
        pdu_ref="MuxDyn1_Pdu",
        selector_value=1,
        segments=[(16, 24)],
    )
    svc.add_ipdum_pathway(
        pathway_name="RxMux_0",
        direction="RX",
        mux_pdu_ref="MuxRxIn_Pdu",
        selector_position=0,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        static_pdu_ref="MuxRxStatic_Pdu",
        static_segments=[(8, 8)],
        dynamic_parts=[("RxDyn_m0", "MuxRxDyn0_Pdu", 0, [(16, 16)])],
    )

    rows = {r.pathway_name: r for r in svc.list_ipdum_pathway_rows()}
    assert set(rows) == {"TxMux_0", "RxMux_0"}
    assert rows["TxMux_0"].static_part is not None and rows["TxMux_0"].static_part.pdu_name == "MuxStatic_Pdu"
    assert [d.part_name for d in rows["TxMux_0"].dynamic_parts] == ["Dyn_m0", "Dyn_m1"]
    assert [d.selector_value for d in rows["RxMux_0"].dynamic_parts] == [0]
    assert rows["RxMux_0"].direction == "RX"

    svc.update_ipdum_pathway("TxMux_0", selector_position=0, selector_length=4, static_segments=[(8, 8)])
    updated = {r.pathway_name: r for r in svc.list_ipdum_pathway_rows()}["TxMux_0"]
    assert updated.selector_length == 4

    # Introduce duplicate HandleIds on IpduMTxDynamicPart -> verify detection & recomputation
    ipdum_cfg = project.module_managers["IpduM"].configuration
    dyn_parts = list(_iter_containers_by_def(ipdum_cfg, "IpduMTxDynamicPart"))
    assert len(dyn_parts) == 2
    _set_p(dyn_parts[1], "IpduMTxDynamicHandleId", _param_int(dyn_parts[0], "IpduMTxDynamicHandleId"))
    assert any(
        d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "IpduM"
        for d in svc.collect_diagnostics()
    )
    counts = svc.recompute_handle_ids(modules=("IpduM",))
    assert counts["IpduM"] >= 1
    assert not any(
        d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "IpduM"
        for d in svc.collect_diagnostics()
    )

    assert svc.delete_ipdum_pathway("RxMux_0") is True
    assert "RxMux_0" not in {r.pathway_name for r in svc.list_ipdum_pathway_rows()}


def test_ipdum_all_five_diagnostics_and_pre_locked(tmp_path, monkeypatch):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_ipdum_module(project, tmp_path)
    svc = CommunicationWorkbenchService(project)

    # static_part_exists=True but pathway has no static part -> IPDUM_STATIC_FLAG_MISMATCH
    svc.update_ipdum_global_config(static_part_exists=True)
    # Selector overlaps static + dynamic parts + duplicate selector value + broken ref + out-of-bounds selector
    svc.add_ipdum_pathway(
        pathway_name="BadMux",
        direction="RX",
        mux_pdu_ref="MuxRxIn_Pdu",
        selector_position=0,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        dynamic_parts=[
            ("BadDyn0", "MuxDyn0_Pdu", 2, [(0, 8)]),
            ("BadDyn1", "Missing_Pdu_Ref", 2, [(16, 16)]),
        ],
    )
    # Set selector position invalid (out of bounds for 8-byte PDU) on another pathway
    svc.add_ipdum_pathway(
        pathway_name="InvalidSelMux",
        direction="TX",
        mux_pdu_ref="MuxOut_Pdu",
        selector_position=60,
        selector_length=8,
        byte_order="LITTLE_ENDIAN",
        dynamic_parts=[("D0", "MuxDyn0_Pdu", 0, [(0, 8)])],
    )

    codes = {d.code for d in svc.collect_diagnostics() if d.code.startswith("IPDUM_")}
    assert {
        "IPDUM_STATIC_FLAG_MISMATCH",
        "IPDUM_SELECTOR_DUPLICATE",
        "IPDUM_SEGMENT_OVERLAP",
        "IPDUM_BROKEN_REF",
        "IPDUM_SELECTOR_INVALID",
    } <= codes

    # PreLockedError must prevent mutation
    ipdum_mgr = project.module_managers["IpduM"]
    monkeypatch.setattr(ipdum_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("locked")))
    with pytest.raises(PreLockedError):
        svc.update_ipdum_global_config(static_part_exists=False)


def test_dbc_multiplexed_derivation_ipdum_and_legacy_fallback(tmp_path):
    dbc_file = tmp_path / "mux_sample.dbc"
    dbc_file.write_text(
        'VERSION ""\n\n'
        "NS_ :\n\nBS_:\n\n"
        "BU_: MCU VCU\n\n"
        "BO_ 512 MuxFrame_Tx: 8 MCU\n"
        ' SG_ MuxSel M : 0|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ StaticSig : 8|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Dyn0Sig m0 : 16|16@1+ (1,0) [0|65535] "" VCU\n'
        ' SG_ Dyn1Sig m1 : 16|8@1+ (1,0) [0|255] "" VCU\n'
        ' SG_ Dyn1Sig2 m1 : 24|16@1+ (1,0) [0|65535] "" VCU\n\n'
        "BO_ 513 MuxFrame_Rx: 8 VCU\n"
        ' SG_ RxSel M : 0|8@1+ (1,0) [0|255] "" MCU\n'
        ' SG_ RxDyn0 m0 : 8|8@1+ (1,0) [0|255] "" MCU\n'
        ' SG_ RxDyn1 m1 : 8|16@1+ (1,0) [0|65535] "" MCU\n\n'
        'BA_DEF_ BO_ "GenMsgCycleTime" INT 0 65535;\n'
        'BA_ "GenMsgCycleTime" BO_ 512 20;\n',
        encoding="utf-8",
    )

    # 1) With IpduM loaded & derive_ipdum=True -> end-to-end CanIf <-> PduR <-> IpduM <-> PduR <-> Com
    project, _ = build_synthetic_comm_project(tmp_path / "ipdum_on")
    _attach_ipdum_module(project, tmp_path / "ipdum_on")
    plan = plan_dbc_sync(project, dbc_file, ecu_node="MCU", derive_ipdum=True)
    assert any(it.is_multiplexed and it.use_ipdum for it in plan.items)
    res = apply_dbc_sync(project, plan)
    assert res.created_ipdum_pathways == 2

    svc = CommunicationWorkbenchService(project)
    pathways = {r.pathway_name: r for r in svc.list_ipdum_pathway_rows()}
    assert "MuxFrame_Tx_Tx_IpduM" in pathways
    assert "MuxFrame_Rx_Rx_IpduM" in pathways
    tx_pw = pathways["MuxFrame_Tx_Tx_IpduM"]
    assert tx_pw.static_part is not None
    assert [d.selector_value for d in tx_pw.dynamic_parts] == [0, 1]

    # Per-branch selector copies retain their selector value in ComSignalInitValue
    sig_by_name = {s.signal_name: s for s in svc.list_signal_rows()}
    assert sig_by_name["MuxSel_m0"].init_value == "0"
    assert sig_by_name["MuxSel_m1"].init_value == "1"
    assert "StaticSig" in sig_by_name
    assert "Dyn0Sig" in sig_by_name and "Dyn1Sig" in sig_by_name

    # Idempotent second run & no false orphan warnings for mux PDUs
    plan2 = plan_dbc_sync(project, dbc_file, ecu_node="MCU", derive_ipdum=True)
    assert all(it.action == "unchanged" for it in plan2.items if it.is_multiplexed)
    diags = svc.collect_diagnostics()
    orphan_names = {
        d.container_path.rsplit("/", 1)[-1]
        for d in diags
        if d.code in ("COM_ORPHAN_IPDU", "CANIF_ORPHAN_PDU")
    }
    assert "MuxFrame_Tx" not in orphan_names
    assert "MuxFrame_Rx" not in orphan_names

    # 2) Legacy fallback when derive_ipdum=False OR IpduM not loaded
    proj_legacy, _ = build_synthetic_comm_project(tmp_path / "ipdum_off")
    _attach_ipdum_module(proj_legacy, tmp_path / "ipdum_off")
    plan_legacy = plan_dbc_sync(proj_legacy, dbc_file, ecu_node="MCU", derive_ipdum=False)
    assert all(not it.use_ipdum for it in plan_legacy.items)
    res_legacy = apply_dbc_sync(proj_legacy, plan_legacy)
    assert res_legacy.created_ipdum_pathways == 0

    proj_no_ipdum, _ = build_synthetic_comm_project(tmp_path / "no_ipdum")
    plan_no_mod = plan_dbc_sync(proj_no_ipdum, dbc_file, ecu_node="MCU", derive_ipdum=True)
    assert all(not it.use_ipdum for it in plan_no_mod.items)


def test_secoc_global_tx_rx_crud_dual_collection_and_wire_chain(tmp_path, monkeypatch):
    project, _ = build_synthetic_comm_project(tmp_path)
    secoc_cfg = _attach_secoc_and_csm(project, tmp_path)
    svc = CommunicationWorkbenchService(project)

    csm_opts = svc.list_csm_job_options()
    assert [name for name, _ in csm_opts] == ["CsmJob_MacGen", "CsmJob_MacVerify"]

    svc.update_secoc_global_config(
        query_freshness_value="CFUNC",
        enable_forced_pass_override=True,
        ignore_verification_result=False,
        use_get_tx_freshness=True,
        use_get_rx_freshness=True,
    )
    g = svc.get_secoc_global_config()
    assert g is not None
    assert g.query_freshness_value == "CFUNC"
    assert g.enable_forced_pass_override is True
    assert g.use_get_tx_freshness is True

    # Flat TX and RX entries
    svc.add_secoc_pdu_processing(
        name="SecOC_Tx_0",
        direction="TX",
        data_id=0x101,
        freshness_value_id=1,
        freshness_value_length=64,
        freshness_value_tx_length=16,
        auth_info_tx_length=24,
        auth_pdu_header_length=0,
        authentic_pdu_ref="SecTx_Auth",
        secured_pdu_ref="SecTx_Secured",
        csm_job_ref="CsmJob_MacGen",
    )
    svc.add_secoc_pdu_processing(
        name="SecOC_Rx_0",
        direction="RX",
        data_id=0x102,
        freshness_value_id=2,
        freshness_value_length=64,
        freshness_value_tx_length=16,
        auth_info_tx_length=24,
        auth_pdu_header_length=0,
        authentic_pdu_ref="SecRx_Auth",
        secured_pdu_ref="SecRx_Secured",
        csm_job_ref="CsmJob_MacVerify",
    )

    # Also build a nested SecOCTxSecuredPduCollection choice container directly
    proc_split = _add_container(secoc_cfg, "SecOC_Tx_Split", "/MICROSAR/SecOC/SecOCTxPduProcessing")
    _set_p(proc_split, "SecOCDataId", 0x103)
    _set_p(proc_split, "SecOCFreshnessValueId", 3)
    _set_p(proc_split, "SecOCFreshnessValueLength", 64)
    _set_p(proc_split, "SecOCFreshnessValueTxLength", 16)
    _set_p(proc_split, "SecOCAuthInfoTxLength", 24)
    _set_r(proc_split, "SecOCTxAuthServiceConfigRef", "/ActiveEcuC/Csm/CsmJobs/CsmJob_MacGen")
    auth_sub = _add_container(proc_split, "SecOCTxAuthenticPduLayer", "/MICROSAR/SecOC/SecOCTxPduProcessing/SecOCTxAuthenticPduLayer")
    _set_p(auth_sub, "SecOCTxAuthenticLayerPduId", 99)
    _set_r(auth_sub, "SecOCTxAuthenticLayerPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/SecTx_Auth")
    coll_sub = _add_container(
        proc_split,
        "SecOCTxSecuredPduCollection",
        "/MICROSAR/SecOC/SecOCTxPduProcessing/SecOCTxSecuredPduLayer/SecOCTxSecuredPduCollection",
    )
    auth_part = _add_container(
        coll_sub,
        "SecOCTxAuthenticPdu",
        "/MICROSAR/SecOC/SecOCTxPduProcessing/SecOCTxSecuredPduLayer/SecOCTxSecuredPduCollection/SecOCTxAuthenticPdu",
    )
    _set_r(auth_part, "SecOCTxAuthenticPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/SecSplit_Auth")
    crypto_part = _add_container(
        coll_sub,
        "SecOCTxCryptographicPdu",
        "/MICROSAR/SecOC/SecOCTxPduProcessing/SecOCTxSecuredPduLayer/SecOCTxSecuredPduCollection/SecOCTxCryptographicPdu",
    )
    _set_r(crypto_part, "SecOCTxCryptographicPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/SecSplit_Crypto")
    project.resolve_all_references(force=True)

    rows_by_name = {r.name: r for r in svc.list_secoc_pdu_rows()}
    assert rows_by_name["SecOC_Tx_Split"].is_split_collection is True
    assert rows_by_name["SecOC_Tx_Split"].secured_pdu_name == "SecSplit_Auth"
    assert rows_by_name["SecOC_Tx_Split"].crypto_pdu_name == "SecSplit_Crypto"

    # Before wiring PduR chain -> SECOC_PDUR_CHAIN_INCOMPLETE is reported
    assert any(
        d.code == "SECOC_PDUR_CHAIN_INCOMPLETE" and "SecOC_Tx_0" in d.container_path
        for d in svc.collect_diagnostics()
    )
    svc.wire_secoc_pdur_chain("SecOC_Tx_0", com_ipdu_name="Com_SecTx_Ipdu", canif_pdu_name="CanIf_SecTx_Msg")
    svc.wire_secoc_pdur_chain("SecOC_Rx_0", com_ipdu_name="Com_SecRx_Ipdu", canif_pdu_name="CanIf_SecRx_Msg")
    diags_after = svc.collect_diagnostics()
    assert not any(
        d.code == "SECOC_PDUR_CHAIN_INCOMPLETE" and ("SecOC_Tx_0" in d.container_path or "SecOC_Rx_0" in d.container_path)
        for d in diags_after
    )
    # Orphan warnings along wired SecOC chain must be suppressed
    orphan_msgs = " ".join(d.message for d in diags_after if d.code in ("COM_ORPHAN_IPDU", "CANIF_ORPHAN_PDU"))
    assert "Com_SecTx_Ipdu" not in orphan_msgs and "CanIf_SecTx_Msg" not in orphan_msgs
    assert "Com_SecRx_Ipdu" not in orphan_msgs and "CanIf_SecRx_Msg" not in orphan_msgs

    # Trigger remaining 4 SecOC diagnostics + HandleId conflict
    svc.update_secoc_pdu_processing(
        "SecOC_Tx_0",
        data_id=0x103,  # duplicates SecOC_Tx_Split (TX namespace) -> SECOC_DATA_ID_DUPLICATE
        freshness_value_length=16,
        freshness_value_tx_length=32,  # > length -> SECOC_FRESHNESS_TRUNC_INVALID
        auth_info_tx_length=96,  # 8 + 0 + 4 + 12 = 24 > 16 -> SECOC_PDU_LENGTH_INSUFFICIENT
        csm_job_ref="NonExistentCsmJob",  # -> SECOC_BROKEN_REF
    )
    secoc_codes = {d.code for d in svc.collect_diagnostics() if d.code.startswith("SECOC_")}
    assert {
        "SECOC_DATA_ID_DUPLICATE",
        "SECOC_FRESHNESS_TRUNC_INVALID",
        "SECOC_PDU_LENGTH_INSUFFICIENT",
        "SECOC_BROKEN_REF",
    } <= secoc_codes

    # Duplicate SecOCTxAuthenticLayerPduId -> HandleId conflict -> recompute clears
    _set_p(auth_sub, "SecOCTxAuthenticLayerPduId", 0)
    assert any(
        d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "SecOC"
        for d in svc.collect_diagnostics()
    )
    svc.recompute_handle_ids(modules=("SecOC",))
    assert not any(
        d.code == "HANDLE_ID_DUPLICATE" and d.module_name == "SecOC"
        for d in svc.collect_diagnostics()
    )

    assert svc.delete_secoc_pdu_processing("SecOC_Tx_Split") is True
    assert "SecOC_Tx_Split" not in {r.name for r in svc.list_secoc_pdu_rows()}

    # PreLockedError check
    secoc_mgr = project.module_managers["SecOC"]
    monkeypatch.setattr(secoc_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("locked")))
    with pytest.raises(PreLockedError):
        svc.update_secoc_global_config(ignore_verification_result=True)
