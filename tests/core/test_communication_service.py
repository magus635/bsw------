"""Unit tests for CommunicationWorkbenchService, DBC sync derivation, and CommunicationValidationRule."""

from pathlib import Path
from textwrap import dedent

import pytest

from autosar_configurator.core.communication import (
    CommunicationWorkbenchService,
    analyze_pdu_bit_layout,
    apply_dbc_sync,
    compute_signal_bits,
    plan_dbc_sync,
)
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
    EcucReferenceValue,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucReferenceDef,
)
from autosar_configurator.core.rules.communication_rules import CommunicationValidationRule
from autosar_configurator.core.validation_engine import ValidationEngine, ValidationSeverity
from autosar_configurator.core.workspace_manager import WorkspaceManager


def _add_container(parent, short_name: str, def_ref: str) -> EcucContainerValue:
    c = EcucContainerValue(
        short_name=short_name,
        definition_ref=def_ref,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    if isinstance(parent, EcucModuleConfiguration):
        parent.add_container(c)
    else:
        parent.add_sub_container(c)
    return c


def _set_p(c: EcucContainerValue, name: str, val, dest_type: str = "ECUC-INTEGER-PARAM-DEF"):
    c.set_parameter_value(name, val, f"{c.definition_ref}/{name}")
    c.parameter_values[name].dest_type = dest_type


def _set_r(c: EcucContainerValue, name: str, val_ref: str):
    c.set_reference_value(name, val_ref, f"{c.definition_ref}/{name}")


def _append_r(c: EcucContainerValue, name: str, val_ref: str):
    idx = len(c.multi_reference_values.get(name, []))
    c.add_multi_reference_value(name, val_ref, f"{c.definition_ref}/{name}", idx)


def build_synthetic_comm_project(tmp_path: Path):
    """Create an 8-module CAN/ComM/CanSM/CanIf/CanTrcv/PduR/Com/EcuC project."""
    proj_dir = tmp_path / "comm_proj"
    proj_dir.mkdir(parents=True, exist_ok=True)
    ws = WorkspaceManager()
    project = ws.create_project("CommTestProj", proj_dir / "CommTestProj.dpa", format_version=8)

    mods = {}
    for mod in ("Can", "CanTrcv", "CanIf", "CanSM", "ComM", "PduR", "Com", "EcuC"):
        mdef = EcucModuleDef(mod, definition_ref=f"/MICROSAR/{mod}")
        mgr = project.add_module(mdef, proj_dir / "Config" / "ECUC" / f"{mod}.arxml")
        mods[mod] = mgr.configuration

    # --- Can ---
    can_cfg_set = _add_container(mods["Can"], "CanConfigSet", "/MICROSAR/Can/CanConfigSet")
    can_ctrl = _add_container(can_cfg_set, "CanController_0", "/MICROSAR/Can/CanConfigSet/CanController")
    _set_p(can_ctrl, "CanControllerId", 0)
    _set_p(can_ctrl, "CanControllerActivation", True, "ECUC-BOOLEAN-PARAM-DEF")
    _set_p(can_ctrl, "CanRxProcessing", "INTERRUPT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(can_ctrl, "CanTxProcessing", "INTERRUPT", "ECUC-ENUMERATION-PARAM-DEF")
    baud_cfg = _add_container(can_ctrl, "CanControllerBaudrateConfig", "/MICROSAR/Can/CanConfigSet/CanController/CanControllerBaudrateConfig")
    _set_p(baud_cfg, "CanControllerBaudRate", 500, "ECUC-FLOAT-PARAM-DEF")
    fd_cfg = _add_container(baud_cfg, "CanControllerFdBaudrateConfig", "/MICROSAR/Can/CanConfigSet/CanController/CanControllerBaudrateConfig/CanControllerFdBaudrateConfig")
    _set_p(fd_cfg, "CanControllerFdBaudRate", 2000, "ECUC-FLOAT-PARAM-DEF")

    # --- CanTrcv ---
    trcv_set = _add_container(mods["CanTrcv"], "CanTrcvConfigSet", "/MICROSAR/CanTrcv/CanTrcvConfigSet")
    trcv_ch = _add_container(trcv_set, "CanTrcvChannel_0", "/MICROSAR/CanTrcv/CanTrcvConfigSet/CanTrcvChannel")
    _set_p(trcv_ch, "CanTrcvInitState", "CANTRCV_TRCVMODE_NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(trcv_ch, "CanTrcvMaxBaudrate", 500, "ECUC-INTEGER-PARAM-DEF")

    # --- ComM ---
    comm_set = _add_container(mods["ComM"], "ComMConfigSet", "/MICROSAR/ComM/ComMConfigSet")
    comm_ch = _add_container(comm_set, "CN_CAN00", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
    _set_p(comm_ch, "ComMChannelId", 0)
    _set_p(comm_ch, "ComMBusType", "COMM_BUS_TYPE_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    nm_c = _add_container(comm_ch, "ComMNetworkManagement", "/MICROSAR/ComM/ComMConfigSet/ComMChannel/ComMNetworkManagement")
    _set_p(nm_c, "ComMNmVariant", "FULL", "ECUC-ENUMERATION-PARAM-DEF")

    # --- CanIf ---
    canif_ctrl_drv = _add_container(mods["CanIf"], "CanIfCtrlDrvCfg", "/MICROSAR/CanIf/CanIfCtrlDrvCfg")
    canif_ctrl = _add_container(canif_ctrl_drv, "CanIfCtrlCfg_0", "/MICROSAR/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg")
    _set_r(canif_ctrl, "CanIfCtrlCanCtrlRef", "/ActiveEcuC/Can/CanConfigSet/CanController_0")
    _set_r(canif_ctrl, "CanIfCtrlTrcvCfgRef", "/ActiveEcuC/CanIf/CanIfTrcvDrvCfg/CanIfTrcvCfg_0")

    canif_trcv_drv = _add_container(mods["CanIf"], "CanIfTrcvDrvCfg", "/MICROSAR/CanIf/CanIfTrcvDrvCfg")
    canif_trcv = _add_container(canif_trcv_drv, "CanIfTrcvCfg_0", "/MICROSAR/CanIf/CanIfTrcvDrvCfg/CanIfTrcvCfg")
    _set_r(canif_trcv, "CanIfTrcvCanTrcvRef", "/ActiveEcuC/CanTrcv/CanTrcvConfigSet/CanTrcvChannel_0")

    canif_init = _add_container(mods["CanIf"], "CanIfInitCfg", "/MICROSAR/CanIf/CanIfInitCfg")
    hth_drv = _add_container(canif_init, "CanIfInitHohCfg", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg")
    hth = _add_container(hth_drv, "CanIfHthCfg_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg")
    _set_r(hth, "CanIfHthCanCtrlIdRef", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_0")
    hrh = _add_container(hth_drv, "CanIfHrhCfg_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg")
    _set_r(hrh, "CanIfHrhCanCtrlIdRef", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_0")
    buf = _add_container(canif_init, "CanIfBufferCfg_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfBufferCfg")
    _set_r(buf, "CanIfBufferHthRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg_0")

    # --- CanSM ---
    cansm_cfg = _add_container(mods["CanSM"], "CanSMConfiguration", "/MICROSAR/CanSM/CanSMConfiguration")
    cansm_net = _add_container(cansm_cfg, "CanSMManagerNetwork_0", "/MICROSAR/CanSM/CanSMConfiguration/CanSMManagerNetwork")
    _set_r(cansm_net, "CanSMComMNetworkHandleRef", "/ActiveEcuC/ComM/ComMConfigSet/CN_CAN00")
    cansm_ctrl = _add_container(cansm_net, "CanSMController_0", "/MICROSAR/CanSM/CanSMConfiguration/CanSMManagerNetwork/CanSMController")
    _set_r(cansm_ctrl, "CanSMControllerId", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_0")

    # --- EcuC ---
    ecuc_coll = _add_container(mods["EcuC"], "EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    pdu_tx_low = _add_container(ecuc_coll, "MCU_Status_Tx_CanIf", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _set_p(pdu_tx_low, "PduLength", 8)
    pdu_tx_up = _add_container(ecuc_coll, "MCU_Status_Tx", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _set_p(pdu_tx_up, "PduLength", 8)

    pdu_rx_low = _add_container(ecuc_coll, "VCU_Cmd_Rx_CanIf", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _set_p(pdu_rx_low, "PduLength", 8)
    pdu_rx_up = _add_container(ecuc_coll, "VCU_Cmd_Rx", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _set_p(pdu_rx_up, "PduLength", 8)

    # --- CanIf PDUs ---
    tx_pdu = _add_container(canif_init, "MCU_Status_Tx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(tx_pdu, "CanIfTxPduCanId", 0x227)
    _set_p(tx_pdu, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tx_pdu, "CanIfTxPduDlc", 8)
    _set_p(tx_pdu, "CanIfTxPduId", 0)
    _set_p(tx_pdu, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(tx_pdu, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_0")
    _set_r(tx_pdu, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx_CanIf")

    rx_pdu = _add_container(canif_init, "VCU_Cmd_Rx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(rx_pdu, "CanIfRxPduCanId", 0x224)
    _set_p(rx_pdu, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(rx_pdu, "CanIfRxPduDlc", 8)
    _set_p(rx_pdu, "CanIfRxPduId", 0)
    _set_p(rx_pdu, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(rx_pdu, "CanIfRxPduHrhIdRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg_0")
    _set_r(rx_pdu, "CanIfRxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/VCU_Cmd_Rx_CanIf")

    # --- PduR ---
    pdur_tables = _add_container(mods["PduR"], "PduRRoutingTables", "/MICROSAR/PduR/PduRRoutingTables")
    for bm in ("Com", "CanIf", "CanTp", "Dcm"):
        bm_c = _add_container(pdur_tables, bm, "/MICROSAR/PduR/PduRRoutingTables/PduRBswModules")
        _set_r(bm_c, "PduRBswModuleRef", f"/MICROSAR/{bm}")
    pdur_table = _add_container(pdur_tables, "PduRRoutingTable", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable")

    rp_tx = _add_container(pdur_table, "MCU_Status_Tx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    _set_p(rp_tx, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE", "ECUC-ENUMERATION-PARAM-DEF")
    src_tx = _add_container(rp_tx, "PduRSrc_MCU_Status_Tx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _set_p(src_tx, "PduRSourcePduHandleId", 0)
    _set_p(src_tx, "PduRSrcPduDirection", "TRANSMIT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(src_tx, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx")
    _set_r(src_tx, "PduRSrcPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/Com")
    dst_tx = _add_container(rp_tx, "MCU_Status_Tx_CanIf", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRDestPdu")
    _set_p(dst_tx, "PduRDestPduHandleId", 0)
    _set_p(dst_tx, "PduRDestPduDirection", "TRANSMIT", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(dst_tx, "PduRDestPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx_CanIf")
    _set_r(dst_tx, "PduRDestPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/CanIf")

    rp_rx = _add_container(pdur_table, "VCU_Cmd_Rx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    _set_p(rp_rx, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE", "ECUC-ENUMERATION-PARAM-DEF")
    src_rx = _add_container(rp_rx, "PduRSrc_VCU_Cmd_Rx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _set_p(src_rx, "PduRSourcePduHandleId", 1)
    _set_p(src_rx, "PduRSrcPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(src_rx, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/VCU_Cmd_Rx_CanIf")
    _set_r(src_rx, "PduRSrcPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/CanIf")
    dst_rx = _add_container(rp_rx, "VCU_Cmd_Rx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRDestPdu")
    _set_p(dst_rx, "PduRDestPduHandleId", 1)
    _set_p(dst_rx, "PduRDestPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(dst_rx, "PduRDestPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/VCU_Cmd_Rx")
    _set_r(dst_rx, "PduRDestPduPduRBswModulesRef", "/ActiveEcuC/PduR/PduRRoutingTables/Com")

    # --- Com ---
    com_cfg = _add_container(mods["Com"], "ComConfig", "/MICROSAR/Com/ComConfig")
    sig_moto = _add_container(com_cfg, "MCU_MaxTrq_EST", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_moto, "ComBitPosition", 27)
    _set_p(sig_moto, "ComBitSize", 12)
    _set_p(sig_moto, "ComSignalEndianness", "BIG_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_moto, "ComSignalType", "UINT16", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_moto, "ComSignalInitValue", "0", "ECUC-STRING-PARAM-DEF")
    _set_p(sig_moto, "ComTransferProperty", "PENDING", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_moto, "ComHandleId", 0)

    sig_intel = _add_container(com_cfg, "MCU_StatusByte", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_intel, "ComBitPosition", 40)
    _set_p(sig_intel, "ComBitSize", 8)
    _set_p(sig_intel, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_intel, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_intel, "ComSignalInitValue", "1", "ECUC-STRING-PARAM-DEF")
    _set_p(sig_intel, "ComTransferProperty", "PENDING", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_intel, "ComHandleId", 1)

    sig_rx = _add_container(com_cfg, "VCU_GearSelectorReq", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_rx, "ComBitPosition", 2)
    _set_p(sig_rx, "ComBitSize", 4)
    _set_p(sig_rx, "ComSignalEndianness", "BIG_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_rx, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_rx, "ComSignalInitValue", "0", "ECUC-STRING-PARAM-DEF")
    _set_p(sig_rx, "ComTimeout", 0.1, "ECUC-FLOAT-PARAM-DEF")
    _set_p(sig_rx, "ComHandleId", 2)

    ipdu_tx = _add_container(com_cfg, "MCU_Status_Tx", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(ipdu_tx, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(ipdu_tx, "ComIPduHandleId", 0)
    _set_p(ipdu_tx, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(ipdu_tx, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx")
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_MaxTrq_EST")
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_StatusByte")
    tx_ipdu = _add_container(ipdu_tx, "ComTxIPdu", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu")
    tm_true = _add_container(tx_ipdu, "ComTxModeTrue", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue")
    tm = _add_container(tm_true, "ComTxMode", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue/ComTxMode")
    _set_p(tm, "ComTxModeMode", "PERIODIC", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tm, "ComTxModeTimePeriod", 0.01, "ECUC-FLOAT-PARAM-DEF")

    ipdu_rx = _add_container(com_cfg, "VCU_Cmd_Rx", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(ipdu_rx, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(ipdu_rx, "ComIPduHandleId", 1)
    _set_p(ipdu_rx, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(ipdu_rx, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/VCU_Cmd_Rx")
    _append_r(ipdu_rx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/VCU_GearSelectorReq")

    project.resolve_all_references(force=True)
    return project, mods


def test_bit_layout_motorola_and_intel():
    # Motorola BIG_ENDIAN MSB forward stepping: start at bit 27 -> Byte 3 bit 3, step 12 bits into Byte 4 bits 7..0
    cells = compute_signal_bits(27, 12, "BIG_ENDIAN")
    assert len(cells) == 12
    assert cells[:4] == [(3, 3), (3, 2), (3, 1), (3, 0)]
    assert cells[4:] == [(4, 7), (4, 6), (4, 5), (4, 4), (4, 3), (4, 2), (4, 1), (4, 0)]

    # Intel LITTLE_ENDIAN: start at bit 40 -> Byte 5 bits 0..7
    intel_cells = compute_signal_bits(40, 8, "LITTLE_ENDIAN")
    assert intel_cells == [(5, b) for b in range(8)]

    # Overlap & out-of-bounds checks
    grid, overlaps, oob = analyze_pdu_bit_layout(
        [
            ("A", 27, 12, "BIG_ENDIAN"),
            ("B", 36, 8, "LITTLE_ENDIAN"),  # collides in Byte 4 bits 7..4
            ("C", 60, 8, "LITTLE_ENDIAN"),  # spills into Byte 8 >= DLC 8
        ],
        pdu_length_bytes=8,
    )
    assert overlaps == {"A", "B"}
    assert oob == {"C"}
    assert (4, 4) in grid and set(grid[(4, 4)]) == {"A", "B"}


def test_service_aggregates_channels_messages_signals_pdur(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    assert svc.has_comm_modules() is True
    assert CommunicationWorkbenchService.anchor_module_for_project(project) == "Com"

    channels = svc.list_channel_rows()
    assert len(channels) == 1
    ch = channels[0]
    assert ch.channel_name == "CN_CAN00"
    assert ch.comm_channel_id == 0
    assert ch.baudrate_kbps == 500.0
    assert ch.fd_baudrate_kbps == 2000.0
    assert ch.trcv_init_state == "CANTRCV_TRCVMODE_NORMAL"
    assert ch.has_broken_link is False

    msgs = {m.name: m for m in svc.list_message_rows()}
    assert {"MCU_Status_Tx", "VCU_Cmd_Rx"} == set(msgs.keys())
    tx = msgs["MCU_Status_Tx"]
    assert tx.direction == "TX"
    assert tx.category == "COM"
    assert tx.can_id == 0x227
    assert tx.canif_dlc == 8
    assert tx.ecuc_lower_length == 8
    assert tx.ecuc_upper_length == 8
    assert tx.tx_mode == "PERIODIC"
    assert tx.cycle_time_ms == pytest.approx(10.0)
    assert tx.signal_count == 2
    assert tx.has_length_mismatch is False
    assert tx.has_broken_chain is False

    sigs_tx = svc.list_signal_rows("MCU_Status_Tx")
    assert [s.signal_name for s in sigs_tx] == ["MCU_MaxTrq_EST", "MCU_StatusByte"]
    assert all(not s.has_overlap and not s.out_of_bounds for s in sigs_tx)

    routes = svc.list_pdur_routing_rows()
    assert len(routes) == 2
    assert all(not r.has_broken_ref for r in routes)
    assert svc.collect_diagnostics() == []


def test_service_edits_handle_ids_pdur_crud_and_snapshots(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    snaps = svc.capture_snapshots()

    # Cross-module message edit updates CanIf + EcuC lower/upper + ComTxMode
    svc.update_message_properties(
        "MCU_Status_Tx",
        "MCU_Status_Tx",
        can_id="0x333",
        can_id_type="EXTENDED_FD_CAN",
        dlc=16,
        tx_mode="MIXED",
        cycle_time_ms=25.0,
    )
    tx_after = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert tx_after.can_id == 0x333
    assert tx_after.can_id_type == "EXTENDED_FD_CAN"
    assert tx_after.canif_dlc == 16
    assert tx_after.ecuc_lower_length == 16
    assert tx_after.ecuc_upper_length == 16
    assert tx_after.tx_mode == "MIXED"
    assert tx_after.cycle_time_ms == pytest.approx(25.0)

    # Signal edit
    svc.update_signal_properties("MCU_StatusByte", bit_position=48, bit_size=16, signal_type="UINT16", init_value="7")
    sig_row = next(s for s in svc.list_signal_rows("MCU_Status_Tx") if s.signal_name == "MCU_StatusByte")
    assert sig_row.bit_position == 48
    assert sig_row.bit_size == 16
    assert sig_row.init_value == "7"

    # PduR CRUD
    svc.add_pdur_routing_path("Custom_Tx_Route", "Com", "MCU_Status_Tx", "CanIf", "MCU_Status_Tx_CanIf")
    assert any(r.path_name == "Custom_Tx_Route" for r in svc.list_pdur_routing_rows())
    svc.update_pdur_routing_path("Custom_Tx_Route", src_module="Dcm", comm_type="TRANSPORT_PROTOCOL")
    updated = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "Custom_Tx_Route")
    assert updated.src_module == "Dcm"
    assert updated.comm_type == "TRANSPORT_PROTOCOL"
    assert svc.remove_pdur_routing_path("Custom_Tx_Route") is True
    assert not any(r.path_name == "Custom_Tx_Route" for r in svc.list_pdur_routing_rows())

    # Snapshot rollback restores CanIf/EcuC/Com atomically
    svc.restore_snapshots(snaps)
    tx_restored = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert tx_restored.can_id == 0x227
    assert tx_restored.canif_dlc == 8
    assert tx_restored.cycle_time_ms == pytest.approx(10.0)


def test_diagnostics_all_ten_codes_and_validation_rule(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    # 1. CHANNEL_BROKEN_LINK
    canif_ctrl = next(c for c in mods["CanIf"].containers[0].sub_containers)
    canif_ctrl.reference_values.pop("CanIfCtrlCanCtrlRef", None)

    # 2. CAN_ID_DUPLICATE + 3. PDU_LENGTH_MISMATCH + 10. HANDLE_ID_DUPLICATE
    canif_init = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfInitCfg")
    dup_tx = _add_container(canif_init, "Dup_Tx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(dup_tx, "CanIfTxPduCanId", 0x227)  # duplicate ID
    _set_p(dup_tx, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(dup_tx, "CanIfTxPduDlc", 4)  # length mismatch against 8-byte EcuC PDU
    _set_p(dup_tx, "CanIfTxPduId", 0)  # duplicate HandleId
    _set_p(dup_tx, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(dup_tx, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_0")
    _set_r(dup_tx, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx_CanIf")  # also orphan because MCU_Status_Tx_CanIf maps PduR -> MCU_Status_Tx

    # 4. COM_ORPHAN_IPDU + 6. COM_TX_PERIOD_ZERO
    com_cfg = mods["Com"].containers[0]
    orphan_ipdu = _add_container(com_cfg, "Orphan_ComIPdu", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(orphan_ipdu, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(orphan_ipdu, "ComIPduHandleId", 0)  # duplicate handle id too
    tx_sub = _add_container(orphan_ipdu, "ComTxIPdu", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu")
    tm_true = _add_container(tx_sub, "ComTxModeTrue", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue")
    tm = _add_container(tm_true, "ComTxMode", "/MICROSAR/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue/ComTxMode")
    _set_p(tm, "ComTxModeMode", "PERIODIC", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tm, "ComTxModeTimePeriod", 0.0, "ECUC-FLOAT-PARAM-DEF")

    # 5. CANIF_ORPHAN_PDU (unlinked CanIf RX PDU)
    orphan_canif = _add_container(canif_init, "Orphan_CanIfRx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(orphan_canif, "CanIfRxPduCanId", 0x399)
    _set_p(orphan_canif, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(orphan_canif, "CanIfRxPduDlc", 8)
    _set_p(orphan_canif, "CanIfRxPduId", 9)

    # 7. PDUR_BROKEN_CHAIN
    pdur_table = mods["PduR"].containers[0].sub_containers[-1]
    broken_rp = _add_container(pdur_table, "Broken_Route", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    broken_src = _add_container(broken_rp, "Src", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _set_r(broken_src, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/Missing_Pdu")

    # 8. SIGNAL_BIT_OVERLAP & 9. SIGNAL_OUT_OF_BOUNDS
    svc.update_signal_properties("MCU_StatusByte", bit_position=32, bit_size=8)  # collides with MCU_MaxTrq_EST in Byte 4
    sig_oob = _add_container(com_cfg, "Oob_Sig", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_oob, "ComBitPosition", 60)
    _set_p(sig_oob, "ComBitSize", 8)
    _set_p(sig_oob, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_oob, "ComHandleId", 99)
    ipdu_tx = next(c for c in com_cfg.sub_containers if c.short_name == "MCU_Status_Tx")
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/Oob_Sig")

    diags = svc.collect_diagnostics()
    codes = {d.code for d in diags}
    expected_codes = {
        "CHANNEL_BROKEN_LINK",
        "CAN_ID_DUPLICATE",
        "PDU_LENGTH_MISMATCH",
        "COM_ORPHAN_IPDU",
        "CANIF_ORPHAN_PDU",
        "COM_TX_PERIOD_ZERO",
        "PDUR_BROKEN_CHAIN",
        "SIGNAL_BIT_OVERLAP",
        "SIGNAL_OUT_OF_BOUNDS",
        "HANDLE_ID_DUPLICATE",
    }
    missing_codes = expected_codes - codes
    assert not missing_codes, f"Missing diagnostics: {sorted(missing_codes)}, got: {sorted(codes)}"

    # ValidationEngine runs CommunicationValidationRule once on anchor module "Com"
    can_engine = ValidationEngine(
        project.module_managers["Can"].module_def,
        project.module_managers["Can"].configuration,
        project_context=project,
    )
    can_engine.register_default_rules()
    assert any(r.name == "CommunicationRule" for r in can_engine.rules)
    can_res = can_engine.validate()
    assert not any(m.rule_name == "CommunicationRule" for m in can_res.messages)

    com_engine = ValidationEngine(
        project.module_managers["Com"].module_def,
        project.module_managers["Com"].configuration,
        project_context=project,
    )
    com_engine.register_default_rules()
    com_res = com_engine.validate()
    comm_msgs = [m for m in com_res.messages if m.rule_name == "CommunicationRule"]
    assert comm_msgs
    assert all("workbench_tab=" in (m.details or "") for m in comm_msgs)
    assert any(m.severity == ValidationSeverity.ERROR for m in comm_msgs)

    # Recompute HandleIds fixes HANDLE_ID_DUPLICATE
    svc.recompute_handle_ids()
    assert not any(d.code == "HANDLE_ID_DUPLICATE" for d in svc.collect_diagnostics())


def test_plan_and_apply_dbc_sync_multi_module_and_pre_lock(tmp_path, monkeypatch):
    project, mods = build_synthetic_comm_project(tmp_path)
    dbc_file = tmp_path / "sync_test.dbc"
    dbc_file.write_text(
        dedent("""\
            VERSION ""
            NS_ :
            BS_:
            BU_: Tester VCU MCU

            BO_ 551 MCU_Status: 8 MCU
             SG_ MCU_MaxTrq_EST : 27|12@0+ (1,0) [0|4095] "Nm" VCU
             SG_ MCU_StatusByte : 40|8@1+ (1,0) [0|255] "" VCU
             SG_ MCU_NewFault : 48|8@1+ (1,0) [0|255] "" VCU

            BO_ 768 BMS_Heartbeat: 8 VCU
             SG_ BMS_AliveCnt : 0|8@1+ (1,0) [0|255] "" MCU

            BO_ 500 Other_Frame: 8 VCU
             SG_ TesterOnly : 0|8@1+ (1,0) [0|255] "" Tester

            BO_ 2015 DiagFunc: 8 Tester
             SG_ DiagReq : 7|64@0+ (1,0) [0|0] "" MCU

            BA_DEF_ BO_ "GenMsgCycleTime" INT 0 60000;
            BA_DEF_ BO_ "DiagRequest" INT 0 1;
            BA_ "GenMsgCycleTime" BO_ 551 20;
            BA_ "GenMsgCycleTime" BO_ 768 50;
            BA_ "DiagRequest" BO_ 2015 1;
        """),
        encoding="utf-8",
    )

    # Preview without diag: DiagFunc is skipped, Other_Frame is excluded, MCU_Status -> update, BMS_Heartbeat -> create
    plan = plan_dbc_sync(project, dbc_file, ecu_node="MCU", include_diag=False, update_existing=True)
    by_msg = {i.message_name: i for i in plan.items}
    assert "Other_Frame" not in by_msg
    assert by_msg["DiagFunc"].action == "skip"
    assert by_msg["MCU_Status"].action == "update"
    assert by_msg["BMS_Heartbeat"].action == "create"
    assert by_msg["BMS_Heartbeat"].direction == "RX"

    res = apply_dbc_sync(project, plan)
    assert res.created_ecuc_pdus >= 2
    assert res.created_canif_pdus == 1
    assert res.created_pdur_paths == 1
    assert res.created_com_ipdus == 1
    assert res.created_com_signals >= 2  # MCU_NewFault + BMS_AliveCnt

    svc = CommunicationWorkbenchService(project)
    rows = {m.name: m for m in svc.list_message_rows()}
    assert "BMS_Heartbeat_Rx" in rows
    bms = rows["BMS_Heartbeat_Rx"]
    assert bms.can_id == 768
    assert bms.direction == "RX"
    assert bms.signal_count == 1
    assert rows["MCU_Status_Tx"].cycle_time_ms == pytest.approx(20.0)
    assert rows["MCU_Status_Tx"].signal_count == 3

    # Re-planning same DBC now yields unchanged for both MCU_Status and BMS_Heartbeat
    plan2 = plan_dbc_sync(project, dbc_file, ecu_node="MCU", include_diag=False, update_existing=True)
    by_msg2 = {i.message_name: i for i in plan2.items}
    assert by_msg2["MCU_Status"].action == "unchanged"
    assert by_msg2["BMS_Heartbeat"].action == "unchanged"

    # PreLockedError resilience: locked module item is recorded in skipped_locked instead of crashing
    dbc2 = tmp_path / "locked_new.dbc"
    dbc2.write_text(
        dedent("""\
            VERSION ""
            NS_ :
            BS_:
            BU_: MCU VCU

            BO_ 800 MCU_NewLocked: 8 MCU
             SG_ SigL : 0|8@1+ (1,0) [0|255] "" VCU
        """),
        encoding="utf-8",
    )
    canif_mgr = project.module_managers["CanIf"]
    monkeypatch.setattr(canif_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("CanIf locked")))
    plan_locked = plan_dbc_sync(project, dbc2, ecu_node="MCU")
    res_locked = apply_dbc_sync(project, plan_locked)
    assert res_locked.skipped_locked


def test_real_startapplication1_dpa_readonly():
    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication1.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)
    assert svc.has_comm_modules() is True
    channels = svc.list_channel_rows()
    messages = svc.list_message_rows()
    signals = svc.list_signal_rows()
    routes = svc.list_pdur_routing_rows()
    assert len(channels) >= 1
    assert len(messages) >= 5
    assert len(signals) >= 5
    assert len(routes) >= 3


def test_handle_id_duplicate_scoped_by_direction_and_comm_type(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    # Align synthetic project so TX and RX ComIPdu, ComSignal, and PduR IF/TP buckets all reuse HandleId 0
    com_cfg = mods["Com"].containers[0]
    for c in com_cfg.sub_containers:
        if c.definition_ref.endswith("/ComIPdu"):
            _set_p(c, "ComIPduHandleId", 0)
    _, ipdu_signals, _, ipdu_dir = svc._collect_ipdu_signals()
    for _, sigs in ipdu_signals.items():
        for idx, sig in enumerate(sigs):
            _set_p(sig, "ComHandleId", idx)

    pdur_table = mods["PduR"].containers[0].sub_containers[-1]
    for path_c in pdur_table.sub_containers:
        for sub in path_c.sub_containers:
            if sub.definition_ref.endswith("/PduRSrcPdu"):
                _set_p(sub, "PduRSourcePduHandleId", 0)
            elif sub.definition_ref.endswith("/PduRDestPdu"):
                _set_p(sub, "PduRDestPduHandleId", 0)

    # Add TP RX and TP TX routing paths also using HandleId 0
    for rname, direction in [("TP_Rx_Path", "RECEIVE"), ("TP_Tx_Path", "TRANSMIT")]:
        rp = _add_container(pdur_table, rname, "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
        _set_p(rp, "PduRRoutingPathCommunicationType", "TRANSPORT_PROTOCOL", "ECUC-ENUMERATION-PARAM-DEF")
        sp = _add_container(rp, f"{rname}_Src", f"{rp.definition_ref}/PduRSrcPdu")
        _set_p(sp, "PduRSourcePduHandleId", 0)
        _set_p(sp, "PduRSrcPduDirection", direction, "ECUC-ENUMERATION-PARAM-DEF")
        dp = _add_container(rp, f"{rname}_Dst", f"{rp.definition_ref}/PduRDestPdu")
        _set_p(dp, "PduRDestPduHandleId", 0)
        _set_p(dp, "PduRDestPduDirection", direction, "ECUC-ENUMERATION-PARAM-DEF")

    # Distinct namespaces sharing HandleId 0 must NOT trigger HANDLE_ID_DUPLICATE
    assert not [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]

    # Inject true duplicates within the same namespace (RX ComSignal and IF/RECEIVE PduRSrcPdu)
    rx_ipdu = next(c for c in com_cfg.sub_containers if c.definition_ref.endswith("/ComIPdu") and ipdu_dir.get(c.short_name) == "RX")
    dup_sig = _add_container(com_cfg, "Dup_Rx_Sig", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(dup_sig, "ComBitPosition", 48)
    _set_p(dup_sig, "ComBitSize", 8)
    _set_p(dup_sig, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(dup_sig, "ComHandleId", 0)
    _append_r(rx_ipdu, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/Dup_Rx_Sig")

    dup_rp = _add_container(pdur_table, "IF_Rx_Dup", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    _set_p(dup_rp, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE", "ECUC-ENUMERATION-PARAM-DEF")
    dup_sp = _add_container(dup_rp, "IF_Rx_Dup_Src", f"{dup_rp.definition_ref}/PduRSrcPdu")
    _set_p(dup_sp, "PduRSourcePduHandleId", 0)
    _set_p(dup_sp, "PduRSrcPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")

    dup_diags = [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]
    assert any(d.module_name == "Com" and d.parameter_name == "ComHandleId" for d in dup_diags)
    assert any(d.module_name == "PduR" and d.parameter_name == "PduRSourcePduHandleId" for d in dup_diags)

    # recompute_handle_ids resolves duplicates while keeping each namespace dense 0..N-1
    svc.recompute_handle_ids()
    assert not [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]
    tx_ipdu_ids = [
        c.parameter_values["ComIPduHandleId"].value
        for c in com_cfg.sub_containers
        if c.definition_ref.endswith("/ComIPdu") and ipdu_dir.get(c.short_name) == "TX"
    ]
    rx_ipdu_ids = [
        c.parameter_values["ComIPduHandleId"].value
        for c in com_cfg.sub_containers
        if c.definition_ref.endswith("/ComIPdu") and ipdu_dir.get(c.short_name) == "RX"
    ]
    assert tx_ipdu_ids[0] == 0 and rx_ipdu_ids[0] == 0


def test_startapplication_no_false_positive_handle_id_duplicates():
    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)
    dup_diags = [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]
    assert not dup_diags, f"Unexpected HANDLE_ID_DUPLICATE diagnostics: {dup_diags}"


def test_message_conflict_flags_cover_can_id_and_handle_id(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    # Duplicate ComSignal HandleId within MCU_Status_Tx (TX namespace) -> flags MCU_Status_Tx row
    com_cfg = mods["Com"].containers[0]
    ipdu_tx = next(c for c in com_cfg.sub_containers if c.short_name == "MCU_Status_Tx")
    sig_dup = _add_container(com_cfg, "MCU_DupHandleSig", "/MICROSAR/Com/ComConfig/ComSignal")
    _set_p(sig_dup, "ComBitPosition", 48)
    _set_p(sig_dup, "ComBitSize", 8)
    _set_p(sig_dup, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(sig_dup, "ComHandleId", 0)  # collides with MCU_MaxTrq_EST in TX namespace
    _append_r(ipdu_tx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/MCU_DupHandleSig")

    # Duplicate CAN ID (same ID + direction + channel + frame format) on CanIfRxPduCfg
    canif_init = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfInitCfg")
    dup_rx = _add_container(canif_init, "VCU_Cmd_Dup_Rx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(dup_rx, "CanIfRxPduCanId", 0x224)
    _set_p(dup_rx, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(dup_rx, "CanIfRxPduDlc", 8)
    _set_p(dup_rx, "CanIfRxPduId", 5)
    _set_r(dup_rx, "CanIfRxPduHrhIdRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg_0")

    rows = {m.name: m for m in svc.list_message_rows()}
    assert rows["MCU_Status_Tx"].has_handle_id_duplicate is True
    assert rows["MCU_Status_Tx"].has_can_id_duplicate is False
    assert rows["VCU_Cmd_Rx"].has_can_id_duplicate is True
    assert rows["VCU_Cmd_Dup_Rx"].has_can_id_duplicate is True
    assert rows["VCU_Cmd_Rx"].has_handle_id_duplicate is False

    # Recompute clears HandleId flag while leaving CAN ID duplicate intact
    svc.recompute_handle_ids()
    rows_after = {m.name: m for m in svc.list_message_rows()}
    assert rows_after["MCU_Status_Tx"].has_handle_id_duplicate is False
    assert rows_after["VCU_Cmd_Rx"].has_can_id_duplicate is True


def test_pdur_direction_inference_auto_handle_id_and_update(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    assert CommunicationWorkbenchService.infer_pdur_direction("CanTp", "Dcm") == "RECEIVE"
    assert CommunicationWorkbenchService.infer_pdur_direction("Dcm", "CanTp") == "TRANSMIT"
    assert CommunicationWorkbenchService.infer_pdur_direction("CanIf", "Com") == "RECEIVE"
    assert CommunicationWorkbenchService.infer_pdur_direction("Com", "CanIf") == "TRANSMIT"

    ecuc_coll = mods["EcuC"].containers[0]
    _add_container(ecuc_coll, "DiagReq_CanTp", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _add_container(ecuc_coll, "DiagReq_Dcm", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    _add_container(ecuc_coll, "DiagReq_Dcm_Alt", "/MICROSAR/EcuC/EcucPduCollection/Pdu")

    # Add CanTp -> Dcm without explicit direction -> infers RECEIVE + HandleId 0 (no duplicate diag)
    rp = svc.add_pdur_routing_path(
        "Diag_Rx_Route",
        "CanTp",
        "DiagReq_CanTp",
        "Dcm",
        "DiagReq_Dcm",
        comm_type="TRANSPORT_PROTOCOL",
    )
    assert not [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]

    row = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "Diag_Rx_Route")
    assert row.direction == "RECEIVE"
    assert row.src_handle_id == 0
    assert row.dest_handle_id == 0

    # Adding another IF TX route gets HandleId 1 (does not collide with MCU_Status_Tx's 0)
    svc.add_pdur_routing_path(
        "Com_Tx_Extra",
        "Com",
        "MCU_Status_Tx",
        "CanIf",
        "MCU_Status_Tx_CanIf",
        comm_type="COMMUNICATION_INTERFACE",
    )
    extra = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "Com_Tx_Extra")
    assert extra.direction == "TRANSMIT"
    assert extra.src_handle_id == 1
    assert extra.dest_handle_id == 1
    assert not [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]

    # Fallback direction inference when PduRSrcPduDirection / PduRDestPduDirection are absent
    for sub in rp.sub_containers:
        sub.parameter_values.pop("PduRSrcPduDirection", None)
        sub.parameter_values.pop("PduRDestPduDirection", None)
    row_inferred = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "Diag_Rx_Route")
    assert row_inferred.direction == "RECEIVE"

    # Full field update via update_pdur_routing_path
    svc.update_pdur_routing_path(
        "Diag_Rx_Route",
        src_module="Dcm",
        src_pdu_leaf="DiagReq_Dcm_Alt",
        dest_module="CanTp",
        dest_pdu_leaf="DiagReq_CanTp",
        comm_type="TRANSPORT_PROTOCOL",
        direction="TRANSMIT",
    )
    row_updated = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "Diag_Rx_Route")
    assert row_updated.src_module == "Dcm"
    assert row_updated.src_pdu_name == "DiagReq_Dcm_Alt"
    assert row_updated.dest_module == "CanTp"
    assert row_updated.dest_pdu_name == "DiagReq_CanTp"
    assert row_updated.direction == "TRANSMIT"


def test_update_message_properties_validation_and_atomicity(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)

    # Standard CAN rejects ID > 0x7FF and leaves config untouched
    with pytest.raises(ValueError, match="CAN ID"):
        svc.update_message_properties("MCU_Status_Tx", "MCU_Status_Tx", can_id=0x800, dlc=4)
    row = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert row.can_id == 0x227
    assert row.canif_dlc == 8

    # Standard CAN rejects DLC > 8
    with pytest.raises(ValueError, match="DLC"):
        svc.update_message_properties("MCU_Status_Tx", "MCU_Status_Tx", can_id=0x100, dlc=12)
    row = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert row.can_id == 0x227
    assert row.canif_dlc == 8

    # Negative period rejected atomically before mutating CAN ID
    with pytest.raises(ValueError, match="负数"):
        svc.update_message_properties("MCU_Status_Tx", "MCU_Status_Tx", can_id=0x111, cycle_time_ms=-5.0)
    row = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert row.can_id == 0x227

    # Extended FD CAN allows 29-bit ID and DLC up to 64; switching back to STANDARD_CAN validates existing ID
    svc.update_message_properties(
        "MCU_Status_Tx", "MCU_Status_Tx", can_id=0x18FEF100, can_id_type="EXTENDED_FD_CAN", dlc=24
    )
    with pytest.raises(ValueError, match="CAN ID"):
        svc.update_message_properties("MCU_Status_Tx", "MCU_Status_Tx", can_id_type="STANDARD_CAN")
    row = next(m for m in svc.list_message_rows() if m.name == "MCU_Status_Tx")
    assert row.can_id_type == "EXTENDED_FD_CAN"
    assert row.canif_dlc == 24


def test_dbc_sync_signal_attribute_diff_and_diag_tp_cantp_derivation(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    # Add CanTp + Dcm modules so include_diag=True builds full CanIf -> CanTp -> PduR(TP) chain
    for mod in ("CanTp", "Dcm"):
        mdef = EcucModuleDef(mod, definition_ref=f"/MICROSAR/{mod}")
        project.add_module(mdef, project.path.parent / "Config" / "ECUC" / f"{mod}.arxml")

    dbc_file = tmp_path / "diff_and_diag.dbc"
    dbc_file.write_text(
        dedent("""\
            VERSION ""
            NS_ :
            BS_:
            BU_: Tester MCU VCU

            BO_ 551 MCU_Status: 8 MCU
             SG_ MCU_MaxTrq_EST : 27|12@0+ (1,0) [0|4095] "Nm" VCU
             SG_ MCU_StatusByte : 48|8@1+ (1,0) [0|255] "" VCU

            BO_ 2015 DiagPhysReq: 8 Tester
             SG_ DiagReqSig : 7|64@0+ (1,0) [0|0] "" MCU

            BA_DEF_ BO_ "GenMsgCycleTime" INT 0 60000;
            BA_DEF_ BO_ "DiagRequest" INT 0 1;
            BA_DEF_ SG_ "GenSigStartValue" INT 0 255;
            BA_ "GenMsgCycleTime" BO_ 551 10;
            BA_ "DiagRequest" BO_ 2015 1;
            BA_ "GenSigStartValue" SG_ 551 MCU_StatusByte 9;
        """),
        encoding="utf-8",
    )

    plan = plan_dbc_sync(project, dbc_file, ecu_node="MCU", include_diag=True, update_existing=True)
    by_msg = {i.message_name: i for i in plan.items}
    assert by_msg["MCU_Status"].action == "update"
    assert "变更 1 信号" in by_msg["MCU_Status"].target_summary
    assert by_msg["DiagPhysReq"].action == "create"
    assert "CanTp" in by_msg["DiagPhysReq"].module_name

    res = apply_dbc_sync(project, plan)
    assert res.updated_com_signals >= 1
    assert res.created_pdur_paths == 1

    svc = CommunicationWorkbenchService(project)
    sig_after = next(s for s in svc.list_signal_rows("MCU_Status_Tx") if s.signal_name == "MCU_StatusByte")
    assert sig_after.bit_position == 48
    assert sig_after.init_value == "9"

    # CanTp + PduR TP route resolves CAN ID 0x7DF and leaves zero PduR broken links or HandleId conflicts
    tp_route = next(r for r in svc.list_pdur_routing_rows() if r.path_name == "DiagPhysReq_Rx")
    assert tp_route.comm_type == "TRANSPORT_PROTOCOL"
    assert tp_route.direction == "RECEIVE"
    assert tp_route.can_id_hex == "0x7DF"
    assert tp_route.has_broken_ref is False
    assert not [d for d in svc.collect_diagnostics() if d.code in ("PDUR_BROKEN_CHAIN", "HANDLE_ID_DUPLICATE")]


def test_channel_baudrate_estimated_from_timing_params(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    mcu_def = EcucModuleDef("Mcu", definition_ref="/THA6_AS440_FuSa/Mcu")
    mcu_mgr = project.add_module(mcu_def, project.path.parent / "Config" / "ECUC" / "Mcu.arxml")
    mcu_cfg = _add_container(mcu_mgr.configuration, "McuModuleConfiguration", "/THA6_AS440_FuSa/Mcu/McuModuleConfiguration")
    clk_set = _add_container(mcu_cfg, "McuClockSettingConfig_0", f"{mcu_cfg.definition_ref}/McuClockSettingConfig")
    can_clk = _add_container(clk_set, "CAN_CLK", f"{clk_set.definition_ref}/McuClockReferencePoint")
    _set_p(can_clk, "McuClockReferencePointFrequency", 40_000_000, "ECUC-FLOAT-PARAM-DEF")

    can_ctrl = mods["Can"].containers[0].sub_containers[0]
    _set_r(can_ctrl, "CanCpuClockRef", "/Mcu/McuModuleConfiguration/McuClockSettingConfig_0/CAN_CLK")
    baud_cfg = can_ctrl.sub_containers[0]
    _set_p(baud_cfg, "CanControllerBaudRate", 0.0, "ECUC-FLOAT-PARAM-DEF")
    _set_p(baud_cfg, "CanControllerPRESDIV", 9)
    _set_p(baud_cfg, "CanControllerPropSeg", 0)
    _set_p(baud_cfg, "CanControllerSeg1", 10)
    _set_p(baud_cfg, "CanControllerSeg2", 3)
    project.resolve_all_references(force=True)

    svc = CommunicationWorkbenchService(project)
    ch = svc.list_channel_rows()[0]
    assert ch.baudrate_estimated is True
    assert ch.baudrate_kbps == pytest.approx(250.0)


def test_startapplication_cantp_pdur_can_ids_and_estimated_baudrate():
    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)

    routes = svc.list_pdur_routing_rows()
    tp_can_ids = {r.can_id_hex for r in routes if r.comm_type == "TRANSPORT_PROTOCOL"}
    assert {"0x7DF", "0x7E4", "0x7EC"}.issubset(tp_can_ids), f"Got TP CAN IDs: {tp_can_ids}"

    ch = svc.list_channel_rows()[0]
    assert ch.baudrate_estimated is True
    assert ch.baudrate_kbps == pytest.approx(701.75, abs=0.2)


def test_pdur_multicast_fanout_crud_diagnostics_and_message_chains(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)

    # Add second physical CAN channel (CN_CAN01 -> CanIfCtrlCfg_1 -> CanIfBufferCfg_1)
    can_cfg_set = mods["Can"].containers[0]
    can_ctrl1 = _add_container(can_cfg_set, "CanController_1", "/MICROSAR/Can/CanConfigSet/CanController")
    _set_p(can_ctrl1, "CanControllerId", 1)
    comm_set = mods["ComM"].containers[0]
    comm_ch1 = _add_container(comm_set, "CN_CAN01", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
    _set_p(comm_ch1, "ComMChannelId", 1)
    _set_p(comm_ch1, "ComMBusType", "COMM_BUS_TYPE_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    canif_ctrl_drv = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfCtrlDrvCfg")
    canif_ctrl1 = _add_container(canif_ctrl_drv, "CanIfCtrlCfg_1", "/MICROSAR/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg")
    _set_r(canif_ctrl1, "CanIfCtrlCanCtrlRef", "/ActiveEcuC/Can/CanConfigSet/CanController_1")
    canif_init = next(c for c in mods["CanIf"].containers if c.short_name == "CanIfInitCfg")
    hth_drv = next(c for c in canif_init.sub_containers if c.short_name == "CanIfInitHohCfg")
    hth1 = _add_container(hth_drv, "CanIfHthCfg_1", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg")
    _set_r(hth1, "CanIfHthCanCtrlIdRef", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_1")
    buf1 = _add_container(canif_init, "CanIfBufferCfg_1", "/MICROSAR/CanIf/CanIfInitCfg/CanIfBufferCfg")
    _set_r(buf1, "CanIfBufferHthRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg_1")
    cansm_cfg = mods["CanSM"].containers[0]
    cansm_net1 = _add_container(cansm_cfg, "CanSMManagerNetwork_1", "/MICROSAR/CanSM/CanSMConfiguration/CanSMManagerNetwork")
    _set_r(cansm_net1, "CanSMComMNetworkHandleRef", "/ActiveEcuC/ComM/ComMConfigSet/CN_CAN01")
    cansm_c1 = _add_container(cansm_net1, "CanSMController_1", f"{cansm_net1.definition_ref}/CanSMController")
    _set_r(cansm_c1, "CanSMControllerId", "/ActiveEcuC/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg_1")

    # TX 1-to-2 multicast target on CN_CAN01 + Gateway/Local fan-out PDUs
    ecuc_coll = mods["EcuC"].containers[0]
    for pdu_name in (
        "MCU_Status_Tx_CanIf_Ch1",
        "GwSrc_Rx_CanIf",
        "GwFwd_Tx_CanIf",
        "LocalGw_Rx",
        "LocalGw_Rx_Alt",
    ):
        p = _add_container(ecuc_coll, pdu_name, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _set_p(p, "PduLength", 8)

    tx_ch1 = _add_container(canif_init, "MCU_Status_Tx_Ch1", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(tx_ch1, "CanIfTxPduCanId", 0x227)
    _set_p(tx_ch1, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(tx_ch1, "CanIfTxPduDlc", 8)
    _set_p(tx_ch1, "CanIfTxPduId", 1)
    _set_p(tx_ch1, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(tx_ch1, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_1")
    _set_r(tx_ch1, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/MCU_Status_Tx_CanIf_Ch1")

    gw_rx = _add_container(canif_init, "GwSrc_Rx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _set_p(gw_rx, "CanIfRxPduCanId", 0x120)
    _set_p(gw_rx, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(gw_rx, "CanIfRxPduDlc", 8)
    _set_p(gw_rx, "CanIfRxPduId", 1)
    _set_p(gw_rx, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(gw_rx, "CanIfRxPduHrhIdRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg_0")
    _set_r(gw_rx, "CanIfRxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/GwSrc_Rx_CanIf")

    gw_tx = _add_container(canif_init, "GwFwd_Tx", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _set_p(gw_tx, "CanIfTxPduCanId", 0x220)
    _set_p(gw_tx, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(gw_tx, "CanIfTxPduDlc", 8)
    _set_p(gw_tx, "CanIfTxPduId", 2)
    _set_p(gw_tx, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(gw_tx, "CanIfTxPduBufferRef", "/ActiveEcuC/CanIf/CanIfInitCfg/CanIfBufferCfg_1")
    _set_r(gw_tx, "CanIfTxPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/GwFwd_Tx_CanIf")

    com_cfg = mods["Com"].containers[0]
    ipdu_gw = _add_container(com_cfg, "LocalGw_Rx", "/MICROSAR/Com/ComConfig/ComIPdu")
    _set_p(ipdu_gw, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _set_p(ipdu_gw, "ComIPduHandleId", 2)
    _set_p(ipdu_gw, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _set_r(ipdu_gw, "ComPduIdRef", "/ActiveEcuC/EcuC/EcucPduCollection/LocalGw_Rx")
    project.resolve_all_references(force=True)

    svc = CommunicationWorkbenchService(project)

    # 1. Append 2nd destination to TX route MCU_Status_Tx -> 1-to-2 multicast
    dest_ch1 = svc.add_pdur_dest_pdu("MCU_Status_Tx", "CanIf", "MCU_Status_Tx_CanIf_Ch1")
    assert dest_ch1.short_name == "MCU_Status_Tx_CanIf_Ch1"

    tx_branches = [r for r in svc.list_pdur_routing_rows() if r.path_name == "MCU_Status_Tx"]
    assert len(tx_branches) == 2
    assert [(b.dest_index, b.dest_count, b.dest_pdu_name) for b in tx_branches] == [
        (1, 2, "MCU_Status_Tx_CanIf"),
        (2, 2, "MCU_Status_Tx_CanIf_Ch1"),
    ]
    assert len({b.dest_handle_id for b in tx_branches}) == 2

    # 2. Create 1-to-2 CAN gateway + local Com fan-out path (CanIf dest first, Com dest second)
    svc.add_pdur_routing_path(
        "Gw_Rx_Fanout",
        "CanIf",
        "GwSrc_Rx_CanIf",
        "CanIf",
        "GwFwd_Tx_CanIf",
        direction="RECEIVE",
        extra_destinations=[("Com", "LocalGw_Rx", "RECEIVE")],
    )
    # Branch-scoped update on branch [1/2]: set dest_direction=TRANSMIT without touching [2/2] or PduRSrcPduDirection
    svc.update_pdur_routing_path(
        "Gw_Rx_Fanout",
        dest_name="GwFwd_Tx_CanIf",
        dest_direction="TRANSMIT",
    )
    gw_branches = [r for r in svc.list_pdur_routing_rows() if r.path_name == "Gw_Rx_Fanout"]
    assert len(gw_branches) == 2
    assert gw_branches[0].dest_container_name == "GwFwd_Tx_CanIf"
    assert gw_branches[0].direction == "TRANSMIT"
    assert gw_branches[0].can_id_hex == "0x120 → 0x220"
    assert gw_branches[1].dest_container_name == "LocalGw_Rx"
    assert gw_branches[1].direction == "RECEIVE"
    assert gw_branches[1].can_id_hex == "0x120"

    # Update only [2/2] PDU, verify [1/2] stays intact then restore LocalGw_Rx
    svc.update_pdur_routing_path("Gw_Rx_Fanout", dest_name="LocalGw_Rx", dest_pdu_leaf="LocalGw_Rx_Alt")
    gw_after_edit = [r for r in svc.list_pdur_routing_rows() if r.path_name == "Gw_Rx_Fanout"]
    assert gw_after_edit[0].dest_pdu_name == "GwFwd_Tx_CanIf"
    assert gw_after_edit[1].dest_pdu_name == "LocalGw_Rx_Alt"
    svc.update_pdur_routing_path("Gw_Rx_Fanout", dest_name="LocalGw_Rx", dest_pdu_leaf="LocalGw_Rx")

    # Message table aggregates TX multicast per channel and classifies gateway TX cleanly
    msgs_by_canif = {m.canif_pdu_name: m for m in svc.list_message_rows()}
    assert msgs_by_canif["MCU_Status_Tx"].channel_name == "CN_CAN00"
    assert msgs_by_canif["MCU_Status_Tx_Ch1"].channel_name == "CN_CAN01"
    assert msgs_by_canif["MCU_Status_Tx_Ch1"].category == "COM"
    assert msgs_by_canif["GwSrc_Rx"].category == "COM"
    assert msgs_by_canif["GwSrc_Rx"].com_ipdu_name == "LocalGw_Rx"
    assert msgs_by_canif["GwFwd_Tx"].category == "GATEWAY"
    assert msgs_by_canif["GwFwd_Tx"].has_broken_chain is False
    assert svc.collect_diagnostics() == []

    # 3. Broken branch diagnostics (source deduplicated + per-branch destination)
    broken_branch = svc.add_pdur_dest_pdu("Gw_Rx_Fanout", "Com", "Missing_Branch_Pdu", direction="RECEIVE")
    diags = svc.collect_diagnostics()
    pdur_diags = [d for d in diags if d.code == "PDUR_BROKEN_CHAIN"]
    assert len(pdur_diags) == 1
    assert broken_branch.short_name in pdur_diags[0].message
    assert pdur_diags[0].container_path.endswith(f"/Gw_Rx_Fanout/{broken_branch.short_name}")

    # Break source too: broken-src diagnostic emitted once across 3 branches
    gw_path_c = next(c for c in mods["PduR"].containers[0].sub_containers[-1].sub_containers if c.short_name == "Gw_Rx_Fanout")
    gw_src_c = next(s for s in gw_path_c.sub_containers if s.definition_ref.endswith("/PduRSrcPdu"))
    orig_src_ref = gw_src_c.reference_values["PduRSrcPduRef"].value_ref
    _set_r(gw_src_c, "PduRSrcPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/NoSuchSrcPdu")
    project.resolve_all_references(force=True)
    src_diags = [d for d in svc.collect_diagnostics() if d.code == "PDUR_BROKEN_CHAIN" and "源 EcuC PDU" in d.message]
    assert len(src_diags) == 1
    _set_r(gw_src_c, "PduRSrcPduRef", orig_src_ref)
    project.resolve_all_references(force=True)

    # 4. Recompute HandleIds across multicast & delete single branch cleanly
    assert svc.remove_pdur_dest_pdu("Gw_Rx_Fanout", broken_branch.short_name) is True
    assert svc.remove_pdur_dest_pdu("Gw_Rx_Fanout", "GwFwd_Tx_CanIf") is True
    with pytest.raises(ValueError, match="最后一个目的分支"):
        svc.remove_pdur_dest_pdu("Gw_Rx_Fanout", "LocalGw_Rx")

    svc.recompute_handle_ids(["PduR"])
    assert not [d for d in svc.collect_diagnostics() if d.code == "HANDLE_ID_DUPLICATE"]


def test_signal_group_crud_e2e_and_derivation(tmp_path):
    """ComSignalGroup / ComIPduGroup CRUD, E2E binding, and previewable derivation."""
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    com_cfg = mods["Com"].containers[0]

    # 1. IPduGroup listing (empty initially)
    assert svc.list_ipdu_group_rows() == []

    # 2. Create signal group on the TX IPdu and assign the two TX signals
    grp = svc.create_signal_group("MCU_Status_Tx_Group", ipdu_name="MCU_Status_Tx")
    assert grp.short_name == "MCU_Status_Tx_Group"
    svc.assign_signal_to_group("MCU_Status_Tx_Group", "MCU_MaxTrq_EST")
    svc.assign_signal_to_group("MCU_Status_Tx_Group", "MCU_StatusByte")
    # Reassign (idempotent)
    svc.assign_signal_to_group("MCU_Status_Tx_Group", "MCU_MaxTrq_EST")

    rows = {r.group_name: r for r in svc.list_signal_group_rows()}
    assert rows["MCU_Status_Tx_Group"].member_signals == ["MCU_MaxTrq_EST", "MCU_StatusByte"]
    assert rows["MCU_Status_Tx_Group"].ipdu_name == "MCU_Status_Tx"
    assert rows["MCU_Status_Tx_Group"].direction == "TX"

    # 3. E2E binding (defaults to ComE2EMsgRef for synthetic def-less module)
    svc.set_signal_group_e2e("MCU_Status_Tx_Group", "/MICROSAR/E2E/E2EProfile/Profile_04")
    assert _ref_leaf_bind(svc, "MCU_Status_Tx_Group") == "Profile_04"

    # 4. Remove one member, then delete the group
    assert svc.remove_signal_from_group("MCU_Status_Tx_Group", "MCU_StatusByte") is True
    rows = {r.group_name: r for r in svc.list_signal_group_rows()}
    assert rows["MCU_Status_Tx_Group"].member_signals == ["MCU_MaxTrq_EST"]
    assert svc.delete_signal_group("MCU_Status_Tx_Group") is True
    assert svc.list_signal_group_rows() == []

    # 5. Previewable batch derivation on RX IPdu
    plan = svc.plan_signal_group_assignment(
        "VCU_Cmd_Rx_Group", ["VCU_GearSelectorReq"], ipdu_name="VCU_Cmd_Rx"
    )
    assert plan.existing_group is False
    assert plan.actions == ["assign"]
    res = svc.apply_signal_group_assignment(plan)
    assert res.created_group is True
    assert res.assigned_signals == 1
    rows = {r.group_name: r for r in svc.list_signal_group_rows()}
    assert rows["VCU_Cmd_Rx_Group"].member_signals == ["VCU_GearSelectorReq"]
    assert rows["VCU_Cmd_Rx_Group"].direction == "RX"

    # 6. Diagnostics: broken member ref is caught, healthy groups produce none
    diags = svc.collect_diagnostics()
    assert not [d for d in diags if d.code in ("COM_SIGNAL_GROUP_BROKEN", "COM_IPDU_GROUP_BROKEN")]
    broken_grp = svc.create_signal_group("Broken_Group")
    broken_grp_ref = broken_grp
    # Manually append a dangling ComSignalRefs entry.
    broken_grp.add_multi_reference_value(
        "ComSignalRefs", "/ActiveEcuC/Com/ComConfig/NoSuchSig", f"{broken_grp.definition_ref}/ComSignalRefs", 0
    )
    project.resolve_all_references(force=True)
    diags = svc.collect_diagnostics()
    assert any(d.code == "COM_SIGNAL_GROUP_BROKEN" and "NoSuchSig" in d.message for d in diags)


def test_signal_group_e2e_fallback_to_com_signal_group_e2e_ref(tmp_path):
    """When the Com module def declares ComSignalGroupE2ERef (and no ComE2EMsgRef),
    set_signal_group_e2e() must write the fallback reference short-name."""
    from autosar_configurator.core.model.definition_model import (
        EcucContainerDef,
        EcucReferenceDef,
    )
    from autosar_configurator.core.communication.service import _iter_containers_by_def

    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    com_mgr = project.module_managers["Com"]

    # Give the synthetic Com def a ComSignalGroup container that only declares
    # ComSignalGroupE2ERef (the vendor-fallback reference short-name).
    cd = EcucContainerDef(
        short_name="ComSignalGroup",
        definition_ref="/MICROSAR/Com/ComConfig/ComSignalGroup",
    )
    cd.add_reference(
        EcucReferenceDef(
            short_name="ComSignalGroupE2ERef",
            destination_ref="/MICROSAR/E2E/E2EProfile",
            definition_ref="/MICROSAR/Com/ComConfig/ComSignalGroup/ComSignalGroupE2ERef",
        )
    )
    com_mgr.module_def.containers["ComSignalGroup"] = cd

    # With no ComE2EMsgRef anywhere in the def, the fallback must be chosen.
    assert svc._com_e2e_ref_name() == "ComSignalGroupE2ERef"

    svc.create_signal_group("E2E_Fallback_Group")
    svc.set_signal_group_e2e("E2E_Fallback_Group", "/MICROSAR/E2E/E2EProfile/Profile_07")

    grp = next(
        c for c in _iter_containers_by_def(svc._cfg("Com"), "ComSignalGroup")
        if c.short_name == "E2E_Fallback_Group"
    )
    refs = grp.reference_values
    assert "ComE2EMsgRef" not in refs
    assert "ComSignalGroupE2ERef" in refs
    assert refs["ComSignalGroupE2ERef"].value_ref == "/MICROSAR/E2E/E2EProfile/Profile_07"


def _ref_leaf_bind(svc, group_name):
    from autosar_configurator.core.model.configuration_model import EcucReferenceValue
    from autosar_configurator.core.communication.service import _iter_containers_by_def
    grp = next(
        c for c in _iter_containers_by_def(svc._cfg("Com"), "ComSignalGroup")
        if c.short_name == group_name
    )
    r = grp.reference_values.get("ComE2EMsgRef")
    return (r.value_ref or "").rstrip("/").rsplit("/", 1)[-1] if r else ""


def test_ipdu_group_reverse_com_ipdu_group_ref_and_dangling_signal_removal(tmp_path):
    """P0-#3 reverse ComIPdu.ComIPduGroupRef, P1-#5 dangling signal removal, P1-#6 MICROSAR ComGroupSignal."""
    project, mods = build_synthetic_comm_project(tmp_path)
    svc = CommunicationWorkbenchService(project)
    com_cfg = mods["Com"].containers[0]

    # ComIPduGroup with AUTOSAR 4.x / MICROSAR reverse ComIPduGroupRef from ComIPdu
    grp_tx = _add_container(com_cfg, "MCU_Grp_Tx", "/MICROSAR/Com/ComConfig/ComIPduGroup")
    ipdu_tx = next(c for c in com_cfg.sub_containers if c.short_name == "MCU_Status_Tx")
    _set_r(ipdu_tx, "ComIPduGroupRef", "/ActiveEcuC/Com/ComConfig/MCU_Grp_Tx")

    # MICROSAR ComSignalGroup with ComGroupSignal sub-containers & reverse ComIPduSignalGroupRef
    ms_grp = _add_container(com_cfg, "MS_SigGrp", "/MICROSAR/Com/ComConfig/ComSignalGroup")
    _add_container(ms_grp, "Member_A", "/MICROSAR/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _add_container(ms_grp, "Member_B", "/MICROSAR/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _set_r(ipdu_tx, "ComIPduSignalGroupRef", "/ActiveEcuC/Com/ComConfig/MS_SigGrp")
    project.resolve_all_references(force=True)

    ipdu_groups = {g.group_name: g for g in svc.list_ipdu_group_rows()}
    assert ipdu_groups["MCU_Grp_Tx"].member_ipdus == ["MCU_Status_Tx"]
    assert ipdu_groups["MCU_Grp_Tx"].direction == "TX"
    assert ipdu_groups["MCU_Grp_Tx"].has_broken_member is False

    sig_groups = {g.group_name: g for g in svc.list_signal_group_rows()}
    assert sig_groups["MS_SigGrp"].member_signals == ["Member_A", "Member_B"]
    assert sig_groups["MS_SigGrp"].ipdu_name == "MCU_Status_Tx"
    assert sig_groups["MS_SigGrp"].has_broken_member is False

    # Dangling ComIPdu.ComIPduGroupRef raises COM_IPDU_GROUP_BROKEN
    ipdu_rx = next(c for c in com_cfg.sub_containers if c.short_name == "VCU_Cmd_Rx")
    _set_r(ipdu_rx, "ComIPduGroupRef", "/ActiveEcuC/Com/ComConfig/NonExistent_Group")
    assert any(
        d.code == "COM_IPDU_GROUP_BROKEN" and "VCU_Cmd_Rx" in d.message
        for d in svc.collect_diagnostics()
    )

    # Removing a dangling ComSignalRefs member must succeed without AttributeError
    broken_grp = svc.create_signal_group("Dangling_Cleanup_Grp", ipdu_name="MCU_Status_Tx")
    broken_grp.add_multi_reference_value(
        "ComSignalRefs",
        "/ActiveEcuC/Com/ComConfig/DeletedSignal",
        f"{broken_grp.definition_ref}/ComSignalRefs",
        0,
    )
    assert svc.remove_signal_from_group("Dangling_Cleanup_Grp", "DeletedSignal") is True
    assert svc.remove_signal_from_group("Dangling_Cleanup_Grp", "DeletedSignal") is False
    sg_after = next(g for g in svc.list_signal_group_rows() if g.group_name == "Dangling_Cleanup_Grp")
    assert sg_after.member_signals == []
    assert sg_after.has_broken_member is False


def test_startapplication_extract_ipdu_groups_and_swc_ports_readonly():
    """Read-only acceptance test on real StartApplication.dpa (Extract match, ComIPduGroup, SWC ports)."""
    from autosar_configurator.core.communication import plan_extract_sync

    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication/StartApplication.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)

    ipdu_groups = {g.group_name: g for g in svc.list_ipdu_group_rows()}
    assert len(ipdu_groups["MCU_oMotorDomain_Tx_53eea0d5"].member_ipdus) == 6
    assert ipdu_groups["MCU_oMotorDomain_Tx_53eea0d5"].direction == "TX"
    assert len(ipdu_groups["MCU_oMotorDomain_Rx_05b40753"].member_ipdus) == 4
    assert ipdu_groups["MCU_oMotorDomain_Rx_05b40753"].direction == "RX"

    sig_rows = svc.list_signal_rows()
    with_swc = [s for s in sig_rows if s.swc_port]
    assert len(with_swc) >= 30

    plan = plan_extract_sync(project, str(real_dpa.parent / "system"), ecu_short_name="MCU")
    assert len(plan.items) == 10
    assert sum(1 for i in plan.items if i.direction == "TX") == 6
    assert sum(1 for i in plan.items if i.direction == "RX") == 4
    assert all(i.action == "unchanged" for i in plan.items)
    assert all(i.can_id is not None and i.dlc == 8 and i.signal_count > 0 for i in plan.items)
    assert plan.unmapped_signals == []


def test_startapplication1_can_mailbox_plan_and_diagnostics_readonly():
    """Read-only acceptance test on real StartApplication1.dpa (zero false Can mailbox/filter/polling gaps)."""
    from autosar_configurator.core.communication import plan_can_mailbox_sync

    real_dpa = Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa")
    if not real_dpa.is_file():
        pytest.skip("External StartApplication1.dpa fixture not available")
    project, _ = WorkspaceManager().load_project(real_dpa)
    svc = CommunicationWorkbenchService(project)

    plan = plan_can_mailbox_sync(project)
    creates = [i for i in plan.items if i.action == "create"]
    assert creates == []
    assert len(plan.items) == 5

    mailbox_diags = [
        d for d in svc.collect_diagnostics()
        if d.code in ("CAN_HARDWARE_OBJECT_MISSING", "CAN_FILTER_MISSING", "CAN_POLLING_PERIOD_MISSING")
    ]
    assert mailbox_diags == []
