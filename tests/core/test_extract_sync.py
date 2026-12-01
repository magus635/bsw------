"""Unit tests for System Extract ARXML -> BSW communication derivation (extract_sync).

Covers plan/apply across EcuC/CanIf/PduR/Com, DBC<->Extract de-duplication, re-plan
idempotence, unmapped-signal diagnostics, and PreLockedError skip.
"""

from pathlib import Path
from textwrap import dedent

import pytest

from autosar_configurator.core.communication import (
    apply_extract_sync,
    plan_extract_sync,
)
from autosar_configurator.core.communication.service import (
    CommunicationWorkbenchService,
    _iter_containers_by_def,
)
from autosar_configurator.core.config_manager import PreLockedError

# Reuse the synthetic 8-module project builder (EB-style /ActiveEcuC paths).
from tests.core.test_communication_service import build_synthetic_comm_project

_FRAME_TMPL = dedent("""\
        <AR-PACKAGE><SHORT-NAME>{pdu_pkg}</SHORT-NAME><ELEMENTS>
          <I-SIGNAL-I-PDU><SHORT-NAME>{pdu}</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
            <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>{sig}</SHORT-NAME>
              <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/{sig}_oECU</I-SIGNAL-REF>
            </I-SIGNAL-TO-I-PDU-MAPPING>
          </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
        </ELEMENTS></AR-PACKAGE>
        <AR-PACKAGE><SHORT-NAME>Frames</SHORT-NAME><ELEMENTS>
          <CAN-FRAME-TRIGGERING><SHORT-NAME>{pdu}_Frame</SHORT-NAME>
            <FRAME-IDENTIFIER>0x{can_id:X}</FRAME-IDENTIFIER>
            <FRAME-LENGTH>{dlc}</FRAME-LENGTH>
            <CAN-IPDU-REF DEST="I-SIGNAL-I-PDU">/PDU/{pdu_pkg}/{pdu}</CAN-IPDU-REF>
          </CAN-FRAME-TRIGGERING>
        </ELEMENTS></AR-PACKAGE>
    """)


def _write_extract(sys_dir: Path) -> Path:
    """Write a System Extract with one TX frame (0x226) and one RX frame (0x225)."""
    system = sys_dir / "System"
    system.mkdir(parents=True, exist_ok=True)
    tx = _FRAME_TMPL.format(sig="NewSigTx", pdu_pkg="NewFramePkg", pdu="NewFrame_Tx",
                            can_id=0x226, dlc=8)
    rx = _FRAME_TMPL.format(sig="NewSigRx", pdu_pkg="NewRxPkg", pdu="NewRxPdu_Rx",
                            can_id=0x225, dlc=4)
    sigs = '<AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>' \
           '<SYSTEM-SIGNAL><SHORT-NAME>NewSigTx</SHORT-NAME></SYSTEM-SIGNAL>' \
           '<SYSTEM-SIGNAL><SHORT-NAME>NewSigRx</SHORT-NAME></SYSTEM-SIGNAL></ELEMENTS></AR-PACKAGE>'
    isigs = '<AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>' \
            '<I-SIGNAL><SHORT-NAME>NewSigTx_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/NewSigTx</SYSTEM-SIGNAL-REF></I-SIGNAL>' \
            '<I-SIGNAL><SHORT-NAME>NewSigRx_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/NewSigRx</SYSTEM-SIGNAL-REF></I-SIGNAL>' \
            '</ELEMENTS></AR-PACKAGE>'
    pdus = f'<AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><AR-PACKAGES>{tx} {rx}</AR-PACKAGES></AR-PACKAGE>'
    (system / "Communication.arxml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"><AR-PACKAGES>'
        f'{sigs} {isigs} {pdus}'
        '</AR-PACKAGES></AUTOSAR>',
        encoding="utf-8",
    )
    return system


def _iter_def(cfg, leaf):
    out = []

    def walk(c):
        if (c.definition_ref or "").rstrip("/").rsplit("/", 1)[-1] == leaf:
            out.append(c)
        for s in getattr(c, "sub_containers", []) or []:
            walk(s)

    for top in getattr(cfg, "containers", []) or []:
        walk(top)
    return out


def test_extract_plan_derives_tx_rx_frames(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    system = _write_extract(tmp_path / "system")

    plan = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    assert not plan.missing_modules
    tx = [i for i in plan.items if i.direction == "TX"]
    rx = [i for i in plan.items if i.direction == "RX"]
    assert any(i.pdu_short_name == "NewFrame_Tx" and i.can_id == 0x226 for i in tx)
    assert any(i.pdu_short_name == "NewRxPdu_Rx" and i.can_id == 0x225 for i in rx)
    assert all(i.action == "create" for i in plan.items)


def test_extract_apply_creates_multi_module_and_replan_is_unchanged(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    system = _write_extract(tmp_path / "system")
    plan = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    res = apply_extract_sync(project, plan)

    assert res.created_ecuc_pdus >= 2
    assert res.created_canif_pdus >= 2
    assert res.created_com_ipdus >= 2
    assert res.created_com_signals >= 2
    assert res.skipped_locked == []

    # Re-plan: the derived frames are now matched.
    plan2 = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    assert all(i.action == "unchanged" for i in plan2.items)


def test_extract_matches_existing_dbc_rows_as_unchanged(tmp_path):
    """A DBC-derived frame (MCU_Status_Tx 0x227) must de-duplicate against an Extract frame."""
    project, mods = build_synthetic_comm_project(tmp_path)
    system = _write_extract(tmp_path / "system")
    # Add an extract frame matching the existing DBC-derived MCU_Status_Tx (0x227).
    tx_existing = _FRAME_TMPL.format(
        sig="MCU_StatusSig", pdu_pkg="MCU_Status", pdu="MCU_Status_Tx",
        can_id=0x227, dlc=8,
    )
    (system / "Communication.arxml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<AUTOSAR xmlns="http://autosar.org/schema/r4.0">\n<AR-PACKAGES>'
        f'<AR-PACKAGE><SHORT-NAME>Pkg</SHORT-NAME><AR-PACKAGES>'
        f'{tx_existing} {_FRAME_TMPL.format(sig="NewSigRx", pdu_pkg="NewRxPkg", pdu="NewRxPdu_Rx", can_id=0x225, dlc=4)}'
        f'</AR-PACKAGES></AR-PACKAGE></AR-PACKAGES></AUTOSAR>',
        encoding="utf-8",
    )

    plan = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    existing = [i for i in plan.items if i.pdu_short_name == "MCU_Status_Tx"]
    assert existing and existing[0].action == "unchanged"
    new_rx = [i for i in plan.items if i.pdu_short_name == "NewRxPdu_Rx"]
    assert new_rx and new_rx[0].action == "create"


def test_extract_unmapped_signal_diagnostics_sync_scoped(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    system = _write_extract(tmp_path / "system")
    svc = CommunicationWorkbenchService(project)

    # Before any sync ran, no EXTRACT_* diagnostics (stub-safety marker).
    assert not [d for d in svc.collect_diagnostics() if d.code.startswith("EXTRACT_")]

    plan = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    assert "NewSigTx" in plan.unmapped_signals or "NewSigRx" in plan.unmapped_signals
    apply_extract_sync(project, plan)

    # After apply the derived signals are mapped; unmapped SystemSignals from unrelated
    # frames may still be flagged as EXTRACT_SIGNAL_UNMAPPED.
    diags = svc.collect_diagnostics()
    unmapped = [d for d in diags if d.code == "EXTRACT_SIGNAL_UNMAPPED"]
    assert all("NewSigTx" not in d.message and "NewSigRx" not in d.message for d in unmapped)


def test_extract_pre_locked_is_skipped(tmp_path, monkeypatch):
    project, mods = build_synthetic_comm_project(tmp_path)
    system = _write_extract(tmp_path / "system")
    com_mgr = project.module_managers["Com"]
    plan = plan_extract_sync(project, str(system.parent), ecu_short_name="ECU1")
    monkeypatch.setattr(
        com_mgr, "check_editable",
        lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("Com locked")),
    )
    res = apply_extract_sync(project, plan)
    assert res.skipped_locked
    assert res.created_com_ipdus == 0


def test_extract_fd_frame_replan_unchanged_and_system_signal_ref_written(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    sys_dir = tmp_path / "fd_extract" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>MotorTorqueSys</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>MotorTorque_oECU</SHORT-NAME>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/MotorTorqueSys</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL-I-PDU><SHORT-NAME>FdStatus_Tx</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>MotorTorqueMap</SHORT-NAME>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/MotorTorque_oECU</I-SIGNAL-REF>
                      <BIT-POSITION>0</BIT-POSITION>
                      <SIGNAL-LENGTH>16</SIGNAL-LENGTH>
                    </I-SIGNAL-TO-I-PDU-MAPPING>
                  </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Frames</SHORT-NAME><ELEMENTS>
                  <CAN-FRAME-TRIGGERING><SHORT-NAME>FdStatus_Frame</SHORT-NAME>
                    <FRAME-IDENTIFIER>0x315</FRAME-IDENTIFIER>
                    <FRAME-LENGTH>16</FRAME-LENGTH>
                    <FRAME-TYPE>CAN-FD</FRAME-TYPE>
                    <CAN-IPDU-REF DEST="I-SIGNAL-I-PDU">/PDU/FdStatus_Tx</CAN-IPDU-REF>
                  </CAN-FRAME-TRIGGERING>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    plan = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="ECU1")
    assert len(plan.items) == 1
    assert plan.items[0].action == "create"
    res = apply_extract_sync(project, plan)
    assert res.created_com_signals == 1

    svc = CommunicationWorkbenchService(project)
    msg = next(m for m in svc.list_message_rows() if m.can_id == 0x315)
    assert msg.can_id_type == "STANDARD_FD_CAN"
    assert msg.canif_dlc == 16

    # ComSystemTemplateSystemSignalRef is written with SystemSignal path -> recognized as mapped
    sig = next(s for s in svc.list_signal_rows() if s.signal_name == "MotorTorqueMap")
    assert sig.system_signal_name == "MotorTorqueSys"

    # Re-plan must classify FD frame as unchanged (not STANDARD_FD_CAN -> STANDARD_CAN!)
    plan2 = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="ECU1")
    assert plan2.items[0].action == "unchanged"
    assert plan2.unmapped_signals == []
    assert not [d for d in svc.collect_diagnostics() if d.code in ("EXTRACT_PDU_UNMAPPED", "EXTRACT_SIGNAL_UNMAPPED")]


def test_extract_no_frame_id_falls_back_to_pdu_name_with_warning(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    sys_dir = tmp_path / "pdu_only" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>SigOnly</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>SigOnly_oECU</SHORT-NAME>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/SigOnly</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><ELEMENTS>
                  <CAN-IPDU><SHORT-NAME>PduOnly_Rx</SHORT-NAME><LENGTH>8</LENGTH></CAN-IPDU>
                  <I-SIGNAL-I-PDU><SHORT-NAME>PduOnly_Rx</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>SigOnly</SHORT-NAME>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/SigOnly_oECU</I-SIGNAL-REF>
                    </I-SIGNAL-TO-I-PDU-MAPPING>
                  </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    plan = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="ECU1")
    assert any("缺少 CAN-FRAME-TRIGGERING" in w for w in plan.warnings)
    assert len(plan.items) == 1
    assert plan.items[0].can_id is None
    apply_extract_sync(project, plan)

    svc = CommunicationWorkbenchService(project)
    assert not [d for d in svc.collect_diagnostics() if d.code in ("EXTRACT_PDU_UNMAPPED", "EXTRACT_SIGNAL_UNMAPPED")]


def test_extract_derives_com_signal_group_idempotently(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    sys_dir = tmp_path / "siggrp" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>CRC_Sig</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>Cnt_Sig</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>Val1_Sig</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>Val2_Sig</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL-GROUP><SHORT-NAME>E2E_SafeGrp</SHORT-NAME>
                    <SYSTEM-SIGNAL-REFS>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/CRC_Sig</SYSTEM-SIGNAL-REF>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Cnt_Sig</SYSTEM-SIGNAL-REF>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Val1_Sig</SYSTEM-SIGNAL-REF>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Val2_Sig</SYSTEM-SIGNAL-REF>
                    </SYSTEM-SIGNAL-REFS>
                  </SYSTEM-SIGNAL-GROUP>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>CRC_Sig_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/CRC_Sig</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>Cnt_Sig_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Cnt_Sig</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>Val1_Sig_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Val1_Sig</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>Val2_Sig_oECU</SHORT-NAME><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/Val2_Sig</SYSTEM-SIGNAL-REF></I-SIGNAL>
                  <I-SIGNAL-GROUP><SHORT-NAME>E2E_SafeGrp_ISig</SHORT-NAME>
                    <SYSTEM-SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Signal/E2E_SafeGrp</SYSTEM-SIGNAL-GROUP-REF>
                    <I-SIGNAL-REFS>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/CRC_Sig_oECU</I-SIGNAL-REF>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Cnt_Sig_oECU</I-SIGNAL-REF>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Val1_Sig_oECU</I-SIGNAL-REF>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Val2_Sig_oECU</I-SIGNAL-REF>
                    </I-SIGNAL-REFS>
                  </I-SIGNAL-GROUP>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL-I-PDU><SHORT-NAME>SafeMsg_Tx</SHORT-NAME><I-SIGNAL-TO-PDU-MAPPINGS>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>CRC_Sig</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/CRC_Sig_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>Cnt_Sig</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Cnt_Sig_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>Val1_Sig</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Val1_Sig_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>Val2_Sig</SHORT-NAME><I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/Val2_Sig_oECU</I-SIGNAL-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                    <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>E2E_SafeGrp_Map</SHORT-NAME><I-SIGNAL-GROUP-REF DEST="I-SIGNAL-GROUP">/ISignal/E2E_SafeGrp_ISig</I-SIGNAL-GROUP-REF></I-SIGNAL-TO-I-PDU-MAPPING>
                  </I-SIGNAL-TO-PDU-MAPPINGS></I-SIGNAL-I-PDU>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Frames</SHORT-NAME><ELEMENTS>
                  <CAN-FRAME-TRIGGERING><SHORT-NAME>SafeMsg_Frame</SHORT-NAME>
                    <FRAME-IDENTIFIER>0x401</FRAME-IDENTIFIER>
                    <FRAME-LENGTH>8</FRAME-LENGTH>
                    <CAN-IPDU-REF DEST="I-SIGNAL-I-PDU">/PDU/SafeMsg_Tx</CAN-IPDU-REF>
                  </CAN-FRAME-TRIGGERING>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    plan = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="ECU1")
    assert len(plan.signal_groups) == 1
    gp = plan.signal_groups[0]
    assert gp.group_name == "E2E_SafeGrp"
    assert gp.action == "create"
    assert gp.actions == ["assign", "assign", "assign", "assign"]

    res = apply_extract_sync(project, plan)
    # 4 ComSignals (NOT 5 — the I-SIGNAL-GROUP-REF mapping must not create a fake signal)
    assert res.created_com_signals == 4
    assert res.created_signal_groups == 1
    assert res.assigned_group_signals == 4

    svc = CommunicationWorkbenchService(project)
    groups = svc.list_signal_group_rows()
    assert len(groups) == 1
    assert groups[0].group_name == "E2E_SafeGrp"
    assert groups[0].ipdu_name == "SafeMsg_Tx"
    assert groups[0].ipdu_name in {m.com_ipdu_name for m in svc.list_message_rows()}
    assert groups[0].member_signals == ["CRC_Sig", "Cnt_Sig", "Val1_Sig", "Val2_Sig"]

    # Idempotent re-plan
    plan2 = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="ECU1")
    assert all(i.action == "unchanged" for i in plan2.items)
    assert len(plan2.signal_groups) == 1
    assert plan2.signal_groups[0].action == "unchanged"


def test_extract_autosar4_standard_identifier_pdu_triggering_and_frame_ports(tmp_path):
    """Canonical AUTOSAR 4.x Extract: IDENTIFIER, CAN-FRAME, PDU-TRIGGERING, FRAME-PORT, START-POSITION=0, I-SIGNAL LENGTH, DCM/N-PDU skip."""
    project, _ = build_synthetic_comm_project(tmp_path)
    sys_dir = tmp_path / "ar4_extract" / "System"
    sys_dir.mkdir(parents=True)
    (sys_dir / "Communication.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Cluster</SHORT-NAME><ELEMENTS>
                  <CAN-CLUSTER><SHORT-NAME>Bus</SHORT-NAME><PHYSICAL-CHANNELS>
                    <CAN-PHYSICAL-CHANNEL><SHORT-NAME>CHNL</SHORT-NAME>
                      <FRAME-TRIGGERINGS>
                        <CAN-FRAME-TRIGGERING><SHORT-NAME>FT_MCU_DiagResp</SHORT-NAME>
                          <FRAME-PORT-REFS>
                            <FRAME-PORT-REF DEST="FRAME-PORT">/ECU/MCU/CN_Bus/FP_Diag_Tx</FRAME-PORT-REF>
                          </FRAME-PORT-REFS>
                          <FRAME-REF DEST="CAN-FRAME">/CanFrame/MCU_DiagResp_Frame</FRAME-REF>
                          <PDU-TRIGGERINGS><PDU-TRIGGERING-REF-CONDITIONAL>
                            <PDU-TRIGGERING-REF DEST="PDU-TRIGGERING">/Cluster/Bus/CHNL/PT_Diag</PDU-TRIGGERING-REF>
                          </PDU-TRIGGERING-REF-CONDITIONAL></PDU-TRIGGERINGS>
                          <CAN-ADDRESSING-MODE>STANDARD</CAN-ADDRESSING-MODE>
                          <IDENTIFIER>2015</IDENTIFIER>
                        </CAN-FRAME-TRIGGERING>
                        <CAN-FRAME-TRIGGERING><SHORT-NAME>FT_MotorFd</SHORT-NAME>
                          <FRAME-PORT-REFS>
                            <FRAME-PORT-REF DEST="FRAME-PORT">/ECU/MCU/CN_Bus/FP_MotorFd_Tx</FRAME-PORT-REF>
                          </FRAME-PORT-REFS>
                          <FRAME-REF DEST="CAN-FRAME">/CanFrame/MotorFd_Frame</FRAME-REF>
                          <PDU-TRIGGERINGS><PDU-TRIGGERING-REF-CONDITIONAL>
                            <PDU-TRIGGERING-REF DEST="PDU-TRIGGERING">/Cluster/Bus/CHNL/PT_MotorFd</PDU-TRIGGERING-REF>
                          </PDU-TRIGGERING-REF-CONDITIONAL></PDU-TRIGGERINGS>
                          <CAN-ADDRESSING-MODE>EXTENDED</CAN-ADDRESSING-MODE>
                          <CAN-FD-FRAME-SUPPORT>true</CAN-FD-FRAME-SUPPORT>
                          <IDENTIFIER>305</IDENTIFIER>
                        </CAN-FRAME-TRIGGERING>
                        <CAN-FRAME-TRIGGERING><SHORT-NAME>FT_VcuCmd</SHORT-NAME>
                          <FRAME-PORT-REFS>
                            <FRAME-PORT-REF DEST="FRAME-PORT">/ECU/MCU/CN_Bus/FP_VcuCmd_Rx</FRAME-PORT-REF>
                          </FRAME-PORT-REFS>
                          <FRAME-REF DEST="CAN-FRAME">/CanFrame/VcuCmd_Frame</FRAME-REF>
                          <PDU-TRIGGERINGS><PDU-TRIGGERING-REF-CONDITIONAL>
                            <PDU-TRIGGERING-REF DEST="PDU-TRIGGERING">/Cluster/Bus/CHNL/PT_VcuCmd</PDU-TRIGGERING-REF>
                          </PDU-TRIGGERING-REF-CONDITIONAL></PDU-TRIGGERINGS>
                          <CAN-ADDRESSING-MODE>STANDARD</CAN-ADDRESSING-MODE>
                          <IDENTIFIER>389</IDENTIFIER>
                        </CAN-FRAME-TRIGGERING>
                        <CAN-FRAME-TRIGGERING><SHORT-NAME>FT_OtherEcuOnly</SHORT-NAME>
                          <FRAME-PORT-REFS>
                            <FRAME-PORT-REF DEST="FRAME-PORT">/ECU/VCU/CN_Bus/FP_Other_Tx</FRAME-PORT-REF>
                          </FRAME-PORT-REFS>
                          <FRAME-REF DEST="CAN-FRAME">/CanFrame/Other_Frame</FRAME-REF>
                          <PDU-TRIGGERINGS><PDU-TRIGGERING-REF-CONDITIONAL>
                            <PDU-TRIGGERING-REF DEST="PDU-TRIGGERING">/Cluster/Bus/CHNL/PT_Other</PDU-TRIGGERING-REF>
                          </PDU-TRIGGERING-REF-CONDITIONAL></PDU-TRIGGERINGS>
                          <CAN-ADDRESSING-MODE>STANDARD</CAN-ADDRESSING-MODE>
                          <IDENTIFIER>400</IDENTIFIER>
                        </CAN-FRAME-TRIGGERING>
                      </FRAME-TRIGGERINGS>
                      <PDU-TRIGGERINGS>
                        <PDU-TRIGGERING><SHORT-NAME>PT_Diag</SHORT-NAME>
                          <I-PDU-REF DEST="DCM-I-PDU">/PDU/MCU_DiagResp</I-PDU-REF>
                        </PDU-TRIGGERING>
                        <PDU-TRIGGERING><SHORT-NAME>PT_MotorFd</SHORT-NAME>
                          <I-PDU-PORT-REFS>
                            <I-PDU-PORT-REF DEST="I-PDU-PORT">/ECU/MCU/CN_Bus/PP_MotorFd_Tx</I-PDU-PORT-REF>
                          </I-PDU-PORT-REFS>
                          <I-PDU-REF DEST="I-SIGNAL-I-PDU">/PDU/MotorFd_NoSuffix</I-PDU-REF>
                        </PDU-TRIGGERING>
                        <PDU-TRIGGERING><SHORT-NAME>PT_VcuCmd</SHORT-NAME>
                          <I-PDU-PORT-REFS>
                            <I-PDU-PORT-REF DEST="I-PDU-PORT">/ECU/MCU/CN_Bus/PP_VcuCmd_Rx</I-PDU-PORT-REF>
                          </I-PDU-PORT-REFS>
                          <I-PDU-REF DEST="I-SIGNAL-I-PDU">/PDU/VcuCmd_Rx</I-PDU-REF>
                        </PDU-TRIGGERING>
                        <PDU-TRIGGERING><SHORT-NAME>PT_Other</SHORT-NAME>
                          <I-PDU-REF DEST="I-SIGNAL-I-PDU">/PDU/OtherEcu_Pdu</I-PDU-REF>
                        </PDU-TRIGGERING>
                      </PDU-TRIGGERINGS>
                    </CAN-PHYSICAL-CHANNEL>
                  </PHYSICAL-CHANNELS></CAN-CLUSTER>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ECU</SHORT-NAME><ELEMENTS>
                  <ECU-INSTANCE><SHORT-NAME>MCU</SHORT-NAME><CONNECTORS>
                    <CAN-COMMUNICATION-CONNECTOR><SHORT-NAME>CN_Bus</SHORT-NAME><ECU-COMM-PORT-INSTANCES>
                      <FRAME-PORT><SHORT-NAME>FP_Diag_Tx</SHORT-NAME><COMMUNICATION-DIRECTION>OUT</COMMUNICATION-DIRECTION></FRAME-PORT>
                      <FRAME-PORT><SHORT-NAME>FP_MotorFd_Tx</SHORT-NAME><COMMUNICATION-DIRECTION>OUT</COMMUNICATION-DIRECTION></FRAME-PORT>
                      <FRAME-PORT><SHORT-NAME>FP_VcuCmd_Rx</SHORT-NAME><COMMUNICATION-DIRECTION>IN</COMMUNICATION-DIRECTION></FRAME-PORT>
                      <I-PDU-PORT><SHORT-NAME>PP_MotorFd_Tx</SHORT-NAME><COMMUNICATION-DIRECTION>OUT</COMMUNICATION-DIRECTION></I-PDU-PORT>
                      <I-PDU-PORT><SHORT-NAME>PP_VcuCmd_Rx</SHORT-NAME><COMMUNICATION-DIRECTION>IN</COMMUNICATION-DIRECTION></I-PDU-PORT>
                    </ECU-COMM-PORT-INSTANCES></CAN-COMMUNICATION-CONNECTOR>
                  </CONNECTORS></ECU-INSTANCE>
                  <ECU-INSTANCE><SHORT-NAME>VCU</SHORT-NAME><CONNECTORS>
                    <CAN-COMMUNICATION-CONNECTOR><SHORT-NAME>CN_Bus</SHORT-NAME><ECU-COMM-PORT-INSTANCES>
                      <FRAME-PORT><SHORT-NAME>FP_Other_Tx</SHORT-NAME><COMMUNICATION-DIRECTION>OUT</COMMUNICATION-DIRECTION></FRAME-PORT>
                    </ECU-COMM-PORT-INSTANCES></CAN-COMMUNICATION-CONNECTOR>
                  </CONNECTORS></ECU-INSTANCE>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>CanFrame</SHORT-NAME><ELEMENTS>
                  <CAN-FRAME><SHORT-NAME>MCU_DiagResp_Frame</SHORT-NAME><FRAME-LENGTH>8</FRAME-LENGTH></CAN-FRAME>
                  <CAN-FRAME><SHORT-NAME>MotorFd_Frame</SHORT-NAME><FRAME-LENGTH>16</FRAME-LENGTH></CAN-FRAME>
                  <CAN-FRAME><SHORT-NAME>VcuCmd_Frame</SHORT-NAME><FRAME-LENGTH>8</FRAME-LENGTH></CAN-FRAME>
                  <CAN-FRAME><SHORT-NAME>Other_Frame</SHORT-NAME><FRAME-LENGTH>8</FRAME-LENGTH></CAN-FRAME>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Signal</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>MotorSpeed</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>CmdMode</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>ISignal</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>MotorSpeed_ISig</SHORT-NAME><LENGTH>12</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/MotorSpeed</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>CmdMode_ISig</SHORT-NAME><LENGTH>4</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Signal/CmdMode</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>PDU</SHORT-NAME><ELEMENTS>
                  <DCM-I-PDU><SHORT-NAME>MCU_DiagResp</SHORT-NAME><LENGTH>8</LENGTH></DCM-I-PDU>
                  <I-SIGNAL-I-PDU><SHORT-NAME>MotorFd_NoSuffix</SHORT-NAME><LENGTH>16</LENGTH>
                    <I-SIGNAL-TO-PDU-MAPPINGS>
                      <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>MotorSpeedMap</SHORT-NAME>
                        <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/MotorSpeed_ISig</I-SIGNAL-REF>
                        <PACKING-BYTE-ORDER>MOST-SIGNIFICANT-BYTE-LAST</PACKING-BYTE-ORDER>
                        <START-POSITION>0</START-POSITION>
                      </I-SIGNAL-TO-I-PDU-MAPPING>
                    </I-SIGNAL-TO-PDU-MAPPINGS>
                  </I-SIGNAL-I-PDU>
                  <I-SIGNAL-I-PDU><SHORT-NAME>VcuCmd_Rx</SHORT-NAME><LENGTH>8</LENGTH>
                    <I-SIGNAL-TO-PDU-MAPPINGS>
                      <I-SIGNAL-TO-I-PDU-MAPPING><SHORT-NAME>CmdModeMap</SHORT-NAME>
                        <I-SIGNAL-REF DEST="I-SIGNAL">/ISignal/CmdMode_ISig</I-SIGNAL-REF>
                        <PACKING-BYTE-ORDER>MOST-SIGNIFICANT-BYTE-FIRST</PACKING-BYTE-ORDER>
                        <START-POSITION>7</START-POSITION>
                      </I-SIGNAL-TO-I-PDU-MAPPING>
                    </I-SIGNAL-TO-PDU-MAPPINGS>
                  </I-SIGNAL-I-PDU>
                  <I-SIGNAL-I-PDU><SHORT-NAME>OtherEcu_Pdu</SHORT-NAME><LENGTH>8</LENGTH></I-SIGNAL-I-PDU>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    plan = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="MCU")
    by_pdu = {i.pdu_short_name: i for i in plan.items}
    # DCM-I-PDU and VCU-only frame must not appear; only MotorFd_NoSuffix (TX) and VcuCmd_Rx (RX).
    assert set(by_pdu) == {"MotorFd_NoSuffix", "VcuCmd_Rx"}
    tx = by_pdu["MotorFd_NoSuffix"]
    assert tx.direction == "TX"
    assert tx.can_id == 305
    assert tx.is_extended is True
    assert tx.dlc == 16
    assert tx.signal_count == 1
    rx = by_pdu["VcuCmd_Rx"]
    assert rx.direction == "RX"
    assert rx.can_id == 389
    assert rx.is_extended is False
    assert rx.dlc == 8

    res = apply_extract_sync(project, plan)
    assert res.created_com_ipdus == 2
    assert res.created_com_signals == 2

    svc = CommunicationWorkbenchService(project)
    msgs = {m.name: m for m in svc.list_message_rows()}
    # No double _Rx_Rx suffix; no-suffix PDU gets single _Tx.
    assert "MotorFd_NoSuffix_Tx" in msgs
    assert "VcuCmd_Rx" in msgs
    assert "VcuCmd_Rx_Rx" not in msgs
    assert msgs["MotorFd_NoSuffix_Tx"].can_id_type == "EXTENDED_FD_CAN"

    sigs = {s.signal_name: s for s in svc.list_signal_rows()}
    assert sigs["MotorSpeedMap"].bit_position == 0
    assert sigs["MotorSpeedMap"].bit_size == 12
    assert sigs["MotorSpeedMap"].endianness == "LITTLE_ENDIAN"
    assert sigs["CmdModeMap"].bit_position == 7
    assert sigs["CmdModeMap"].bit_size == 4
    assert sigs["CmdModeMap"].endianness == "BIG_ENDIAN"

    # Idempotent re-plan
    plan2 = plan_extract_sync(project, str(sys_dir.parent), ecu_short_name="MCU")
    assert len(plan2.items) == 2
    assert all(i.action == "unchanged" for i in plan2.items)