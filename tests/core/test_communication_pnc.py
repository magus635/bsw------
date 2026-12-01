"""Core unit tests for CanNm / ComM PNC bit-vector matrix and filter masks."""

import pytest

from autosar_configurator.core.communication import (
    CommunicationWorkbenchService,
    bit_coord_to_pnc_id,
    pnc_id_to_bit_coord,
)
from autosar_configurator.core.config_manager import PreLockedError
from tests.core.test_communication_cannm_gw import _attach_cannm_module
from tests.core.test_communication_service import (
    _add_container,
    _set_p,
    build_synthetic_comm_project,
)


def _setup_pnc_project(tmp_path):
    project, _ = build_synthetic_comm_project(tmp_path)
    _attach_cannm_module(project, tmp_path)
    com_root = project.module_managers["Com"].configuration.containers[0]
    _add_container(com_root, "ComIPduGroup_Pnc16", "/MICROSAR/Com/ComConfig/ComIPduGroup")
    _add_container(com_root, "ComIPduGroup_Pnc17", "/MICROSAR/Com/ComConfig/ComIPduGroup")
    svc = CommunicationWorkbenchService(project)
    svc.update_cannm_global_config(main_function_period_ms=10.0)
    svc.add_cannm_channel(
        channel_name="CanNmChannelConfig_0",
        comm_channel_ref="CN_CAN00",
        node_id=0x10,
        nid_position="CANNM_PDU_BYTE_0",
        cbv_position="CANNM_PDU_BYTE_1",
        msg_cycle_time_ms=100.0,
        timeout_time_ms=1000.0,
        msg_timeout_time_ms=50.0,
        repeat_message_time_ms=400.0,
        wait_bus_sleep_time_ms=750.0,
        rx_pdu_ref="NM_Rx_Pdu",
        tx_pdu_ref="NM_Tx_Pdu",
        pn_enabled=True,
    )
    return project, svc


def test_pnc_coord_helpers_and_both_counting_modes():
    # NM message mode: PNC 16 at Offset=2 -> vector byte 0, bit 0 (NM frame Byte 2.0)
    assert pnc_id_to_bit_coord(16, offset=2, length=6, counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE") == (0, 0)
    assert bit_coord_to_pnc_id(0, 0, offset=2, counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE") == 16
    assert pnc_id_to_bit_coord(8, offset=2, length=6, counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE") is None

    # PNC vector mode (vector-relative byte index 0..length-1)
    assert pnc_id_to_bit_coord(0, offset=2, length=6, counting_mode="COMM_PNC_ID_COUNT_FROM_PNC_VECTOR") == (0, 0)
    assert pnc_id_to_bit_coord(17, offset=2, length=6, counting_mode="COMM_PNC_ID_COUNT_FROM_PNC_VECTOR") == (2, 1)
    assert bit_coord_to_pnc_id(2, 1, offset=2, counting_mode="COMM_PNC_ID_COUNT_FROM_PNC_VECTOR") == 17


def test_pnc_global_and_comm_pnc_crud_and_sync_mask(tmp_path):
    _, svc = _setup_pnc_project(tmp_path)

    svc.update_cannm_pnc_info(
        pn_eira_calc_enabled=True,
        pn_reset_time_ms=1500.0,
        pn_eira_rx_pdu_ref="NM_Rx_Pdu",
        pn_info_offset=2,
        pn_info_length=6,
        counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE",
        comm_pnc_support=True,
    )
    info = svc.get_cannm_pnc_info()
    assert info is not None
    assert info.pn_eira_calc_enabled is True
    assert info.pn_reset_time_ms == pytest.approx(1500.0)
    assert info.pn_info_offset == 2 and info.pn_info_length == 6
    assert info.counting_mode == "COMM_PNC_ID_COUNT_FROM_NM_MESSAGE"
    assert info.comm_pnc_support is True

    svc.add_comm_pnc(
        pnc_name="ComMPnc_16",
        pnc_id=16,
        channel_refs=["CN_CAN00"],
        ipdu_group_refs=["ComIPduGroup_Pnc16"],
    )
    rows = {r.pnc_name: r for r in svc.list_comm_pnc_rows()}
    assert rows["ComMPnc_16"].byte_index == 0 and rows["ComMPnc_16"].bit_index == 0
    assert rows["ComMPnc_16"].mask_bit_enabled is True
    assert rows["ComMPnc_16"].channel_names == ["CN_CAN00"]
    assert rows["ComMPnc_16"].ipdu_group_names == ["ComIPduGroup_Pnc16"]
    assert svc.get_cannm_pnc_info().filter_mask_bytes[0] == 0x01

    svc.update_comm_pnc("ComMPnc_16", pnc_id=17, ipdu_group_refs=["ComIPduGroup_Pnc17"])
    assert svc.get_cannm_pnc_info().filter_mask_bytes[0] == 0x02

    # Switch to vector-relative mode -> PNC 17 moves from vector byte 0.1 to vector byte 2.1 after sync
    svc.update_cannm_pnc_info(counting_mode="COMM_PNC_ID_COUNT_FROM_PNC_VECTOR")
    assert any(d.code == "CANNM_PNC_MASK_MISMATCH" for d in svc.collect_diagnostics())
    mask = svc.sync_pnc_filter_mask()
    assert mask[0] == 0x00 and mask[2] == 0x02
    assert not any(d.code == "CANNM_PNC_MASK_MISMATCH" for d in svc.collect_diagnostics())

    assert svc.delete_comm_pnc("ComMPnc_16", sync_mask=True) is True
    assert svc.get_cannm_pnc_info().filter_mask_bytes[2] == 0x00


def test_pnc_diagnostics_and_pre_locked(tmp_path, monkeypatch):
    project, svc = _setup_pnc_project(tmp_path)

    # 1) Offset 0 overlaps Byte 0 NID & Byte 1 CBV, plus duplicate ID
    svc.update_cannm_pnc_info(
        pn_info_offset=0,
        pn_info_length=8,
        counting_mode="COMM_PNC_ID_COUNT_FROM_NM_MESSAGE",
        comm_pnc_support=True,
    )
    svc.add_comm_pnc(pnc_name="Pnc_A", pnc_id=16, channel_refs=["CN_CAN00"], sync_mask=False)
    svc.add_comm_pnc(pnc_name="Pnc_B", pnc_id=16, channel_refs=["CN_CAN00"], sync_mask=False)

    pnc_codes = {d.code for d in svc.collect_diagnostics() if d.code.startswith("CANNM_PNC_")}
    assert {"CANNM_PNC_OFFSET_OVERLAP", "CANNM_PNC_ID_DUPLICATE"} <= pnc_codes

    # 2) Valid offset (2) with unsynced ComMPnc triggers CANNM_PNC_MASK_MISMATCH
    svc.update_cannm_pnc_info(pn_info_offset=2, pn_info_length=6)
    pnc_codes2 = {d.code for d in svc.collect_diagnostics() if d.code.startswith("CANNM_PNC_")}
    assert "CANNM_PNC_MASK_MISMATCH" in pnc_codes2

    # Also test exceeding NM PDU length (offset=6, length=4 -> 10 > 8)
    svc.update_cannm_pnc_info(pn_info_offset=6, pn_info_length=4)
    assert any(d.code == "CANNM_PNC_OFFSET_OVERLAP" for d in svc.collect_diagnostics())

    # PreLockedError on CanNm and ComM
    cannm_mgr = project.module_managers["CanNm"]
    monkeypatch.setattr(cannm_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("locked")))
    with pytest.raises(PreLockedError):
        svc.sync_pnc_filter_mask()

    comm_mgr = project.module_managers["ComM"]
    monkeypatch.setattr(comm_mgr, "check_editable", lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("locked")))
    with pytest.raises(PreLockedError):
        svc.add_comm_pnc(pnc_name="Pnc_C", pnc_id=24, sync_mask=False)
