"""Tests for Stage 2 ComSignalGroup, Transformer chains (ComXf/E2EXf), and LdCom IF/TP support."""

from pathlib import Path
import shutil
import subprocess
from textwrap import dedent

import pytest

from autosar_configurator.generator.platform_gen import (
    _rte_partition_sections,
    render_module_memmap_h,
)
from autosar_configurator.generator.rte import (
    RteModelExtractor,
    RteSchMGenerator,
    RteWorkbenchService,
    restore_rte_config,
    snapshot_rte_config,
)
from tests.generator.test_rte_core_api_parity import _write_autosar_stubs
from tests.generator.test_rte_phase2_phase3 import (
    _c,
    _minimal_module_def_arxml,
    _p,
    _r,
    build_phase23_project,
)


def _add_custom_mod(proj, bswmd_dir: Path, name: str):
    p = bswmd_dir / f"{name}_bswmd.arxml"
    p.write_bytes(_minimal_module_def_arxml(name, pkg_prefix="MICROSAR"))
    return proj.add_custom_module_from_file(p)


def _build_stage2_project(
    tmp_path: Path,
    *,
    enable_sg_array_api: bool = True,
    sg_arr_access: bool = True,
    omit_e2e_ecuc_mapping: bool = False,
    omit_sg_state_member: bool = False,
    bad_ldcom_cbk_name: bool = False,
):
    """Build a multi-core project covering Shadow SG, Array SG + ComXf + E2EXf, and LdCom IF/TP + OutOfPlace."""
    proj, proj_dir, _ws = build_phase23_project(tmp_path)
    sys_dir = proj_dir / "system"
    bswmd_dir = tmp_path / "bswmds"
    bswmd_dir.mkdir(parents=True, exist_ok=True)

    # 1. Stage 2 Interfaces & SWCs (Stage2Tx on Core0, Stage2Rx on Core1)
    (sys_dir / "Stage2Swcs.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>Stage2Ifs</SHORT-NAME><ELEMENTS>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_MotorInfo</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Info</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_SafeInfo</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>SafeInfo</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_LdComQMsg</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Payload</SHORT-NAME>
                        <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                          <SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>
                        </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_LdComBytes</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Buf</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>Stage2Swcs</SHORT-NAME><ELEMENTS>
                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Stage2Tx</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpShadowSG</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_MotorInfo</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpSafeSG</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_SafeInfo</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpLdComIf</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_LdComQMsg</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpLdComTp</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_LdComBytes</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Stage2Tx_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Stage2Tx_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Stage2Swcs/Stage2Tx/Stage2Tx_IB/Stage2Tx_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>Stage2Tx_10ms</SHORT-NAME><SYMBOL>Stage2Tx_10ms</SYMBOL>
                        <DATA-SEND-POINTS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_Shadow</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpShadowSG</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_Safe</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpSafeSG</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_SafeInfo/SafeInfo</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_LdComIf</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpLdComIf</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_LdComTp</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpLdComTp</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComBytes/Buf</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                        </DATA-SEND-POINTS>
                      </RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Stage2Rx</SHORT-NAME>
                    <PORTS>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpShadowSG</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_MotorInfo</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpSafeSG</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_SafeInfo</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpLdComIf</SHORT-NAME>
                        <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</DATA-ELEMENT-REF>
                          <QUEUE-LENGTH>2</QUEUE-LENGTH>
                        </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_LdComQMsg</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpLdComTp</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/Stage2Ifs/If_LdComBytes</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Stage2Rx_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Stage2Rx_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Stage2Rx_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                        <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_ShadowSG</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Stage2Rx_OnShadow</START-ON-EVENT-REF>
                          <DATA-IREF>
                            <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpShadowSG</CONTEXT-R-PORT-REF>
                            <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_MotorInfo/Info</TARGET-DATA-ELEMENT-REF>
                          </DATA-IREF>
                        </DATA-RECEIVED-EVENT>
                        <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_LdComIf</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Stage2Rx_OnLdComIf</START-ON-EVENT-REF>
                          <DATA-IREF>
                            <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComIf</CONTEXT-R-PORT-REF>
                            <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</TARGET-DATA-ELEMENT-REF>
                          </DATA-IREF>
                        </DATA-RECEIVED-EVENT>
                        <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_LdComTp</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Stage2Rx_OnLdComTp</START-ON-EVENT-REF>
                          <DATA-IREF>
                            <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComTp</CONTEXT-R-PORT-REF>
                            <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComBytes/Buf</TARGET-DATA-ELEMENT-REF>
                          </DATA-IREF>
                        </DATA-RECEIVED-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>Stage2Rx_10ms</SHORT-NAME><SYMBOL>Stage2Rx_10ms</SYMBOL>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Shadow</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpShadowSG</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Safe</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpSafeSG</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_SafeInfo/SafeInfo</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_LdComIf</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComIf</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_LdComTp</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComTp</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComBytes/Buf</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                        </RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>Stage2Rx_OnShadow</SHORT-NAME><SYMBOL>Stage2Rx_OnShadow</SYMBOL></RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>Stage2Rx_OnLdComIf</SHORT-NAME><SYMBOL>Stage2Rx_OnLdComIf</SYMBOL></RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>Stage2Rx_OnLdComTp</SHORT-NAME><SYMBOL>Stage2Rx_OnLdComTp</SYMBOL></RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )

    # 2. System Extract: SignalGroups, Transformers, LdCom signals, PDUs, DataMappings
    (sys_dir / "Stage2Extract.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>XfrmSet</SHORT-NAME><ELEMENTS>
                  <DATA-TRANSFORMATION-SET><SHORT-NAME>XfrmDefs</SHORT-NAME>
                    <TRANSFORMATION-TECHNOLOGIES>
                      <TRANSFORMATION-TECHNOLOGY><SHORT-NAME>ComXf_InPlace</SHORT-NAME>
                        <BUFFER-PROPERTIES><HEADER-LENGTH>0</HEADER-LENGTH><IN-PLACE>true</IN-PLACE></BUFFER-PROPERTIES>
                        <PROTOCOL>COMBased</PROTOCOL><TRANSFORMER-CLASS>SERIALIZER</TRANSFORMER-CLASS><VERSION>1</VERSION>
                      </TRANSFORMATION-TECHNOLOGY>
                      <TRANSFORMATION-TECHNOLOGY><SHORT-NAME>E2EXf_InPlace</SHORT-NAME>
                        <BUFFER-PROPERTIES><HEADER-LENGTH>32</HEADER-LENGTH><IN-PLACE>true</IN-PLACE></BUFFER-PROPERTIES>
                        <PROTOCOL>E2E</PROTOCOL><TRANSFORMER-CLASS>SAFETY</TRANSFORMER-CLASS><VERSION>1</VERSION>
                        <TRANSFORMATION-DESCRIPTIONS><END-TO-END-TRANSFORMATION-DESCRIPTION>
                          <PROFILE-NAME>PROFILE_05</PROFILE-NAME><MIN-DATA-LENGTH>24</MIN-DATA-LENGTH><MAX-DATA-LENGTH>64</MAX-DATA-LENGTH><OFFSET>0</OFFSET>
                        </END-TO-END-TRANSFORMATION-DESCRIPTION></TRANSFORMATION-DESCRIPTIONS>
                      </TRANSFORMATION-TECHNOLOGY>
                      <TRANSFORMATION-TECHNOLOGY><SHORT-NAME>ComXf_OutPlace</SHORT-NAME>
                        <BUFFER-PROPERTIES><HEADER-LENGTH>0</HEADER-LENGTH><IN-PLACE>false</IN-PLACE></BUFFER-PROPERTIES>
                        <PROTOCOL>COMBased</PROTOCOL><TRANSFORMER-CLASS>SERIALIZER</TRANSFORMER-CLASS><VERSION>1</VERSION>
                      </TRANSFORMATION-TECHNOLOGY>
                      <TRANSFORMATION-TECHNOLOGY><SHORT-NAME>E2EXf_OutPlace</SHORT-NAME>
                        <BUFFER-PROPERTIES><HEADER-LENGTH>32</HEADER-LENGTH><IN-PLACE>false</IN-PLACE></BUFFER-PROPERTIES>
                        <PROTOCOL>E2E</PROTOCOL><TRANSFORMER-CLASS>SAFETY</TRANSFORMER-CLASS><VERSION>1</VERSION>
                        <TRANSFORMATION-DESCRIPTIONS><END-TO-END-TRANSFORMATION-DESCRIPTION>
                          <PROFILE-NAME>PROFILE_05</PROFILE-NAME>
                        </END-TO-END-TRANSFORMATION-DESCRIPTION></TRANSFORMATION-DESCRIPTIONS>
                      </TRANSFORMATION-TECHNOLOGY>
                    </TRANSFORMATION-TECHNOLOGIES>
                    <DATA-TRANSFORMATIONS>
                      <DATA-TRANSFORMATION><SHORT-NAME>DT_SafeSG</SHORT-NAME>
                        <EXECUTE-DESPITE-DATA-UNAVAILABILITY>true</EXECUTE-DESPITE-DATA-UNAVAILABILITY>
                        <TRANSFORMER-CHAIN-REFS>
                          <TRANSFORMER-CHAIN-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/ComXf_InPlace</TRANSFORMER-CHAIN-REF>
                          <TRANSFORMER-CHAIN-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/E2EXf_InPlace</TRANSFORMER-CHAIN-REF>
                        </TRANSFORMER-CHAIN-REFS>
                      </DATA-TRANSFORMATION>
                      <DATA-TRANSFORMATION><SHORT-NAME>DT_LdComOutPlace</SHORT-NAME>
                        <EXECUTE-DESPITE-DATA-UNAVAILABILITY>false</EXECUTE-DESPITE-DATA-UNAVAILABILITY>
                        <TRANSFORMER-CHAIN-REFS>
                          <TRANSFORMER-CHAIN-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/ComXf_OutPlace</TRANSFORMER-CHAIN-REF>
                          <TRANSFORMER-CHAIN-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/E2EXf_OutPlace</TRANSFORMER-CHAIN-REF>
                        </TRANSFORMER-CHAIN-REFS>
                      </DATA-TRANSFORMATION>
                    </DATA-TRANSFORMATIONS>
                  </DATA-TRANSFORMATION-SET>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>Stage2Signals</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>SS_Shadow_Torque</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>SS_Shadow_State</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL-GROUP><SHORT-NAME>SSG_Shadow</SHORT-NAME>
                    <SYSTEM-SIGNAL-REFS>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_Torque</SYSTEM-SIGNAL-REF>
                      <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_State</SYSTEM-SIGNAL-REF>
                    </SYSTEM-SIGNAL-REFS>
                  </SYSTEM-SIGNAL-GROUP>
                  <SYSTEM-SIGNAL-GROUP><SHORT-NAME>SSG_Safe</SHORT-NAME></SYSTEM-SIGNAL-GROUP>
                  <SYSTEM-SIGNAL><SHORT-NAME>SS_LdComIf</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>SS_LdComTp</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>Stage2ISignals</SHORT-NAME><ELEMENTS>
                  <I-SIGNAL><SHORT-NAME>ISig_Shadow_Torque</SHORT-NAME>
                    <LENGTH>16</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_Torque</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>ISig_Shadow_State</SHORT-NAME>
                    <LENGTH>8</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_State</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                  <I-SIGNAL-GROUP><SHORT-NAME>ISG_Shadow</SHORT-NAME>
                    <I-SIGNAL-REFS>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/Stage2ISignals/ISig_Shadow_Torque</I-SIGNAL-REF>
                      <I-SIGNAL-REF DEST="I-SIGNAL">/Stage2ISignals/ISig_Shadow_State</I-SIGNAL-REF>
                    </I-SIGNAL-REFS>
                    <SYSTEM-SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Shadow</SYSTEM-SIGNAL-GROUP-REF>
                  </I-SIGNAL-GROUP>
                  <I-SIGNAL-GROUP><SHORT-NAME>ISG_Safe</SHORT-NAME>
                    <COM-BASED-SIGNAL-GROUP-TRANSFORMATIONS>
                      <DATA-TRANSFORMATION-REF-CONDITIONAL>
                        <DATA-TRANSFORMATION-REF DEST="DATA-TRANSFORMATION">/XfrmSet/XfrmDefs/DT_SafeSG</DATA-TRANSFORMATION-REF>
                      </DATA-TRANSFORMATION-REF-CONDITIONAL>
                    </COM-BASED-SIGNAL-GROUP-TRANSFORMATIONS>
                    <SYSTEM-SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Safe</SYSTEM-SIGNAL-GROUP-REF>
                    <TRANSFORMATION-I-SIGNAL-PROPSS>
                      <END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS>
                        <TRANSFORMER-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/E2EXf_InPlace</TRANSFORMER-REF>
                        <DATA-IDS><DATA-ID>4660</DATA-ID></DATA-IDS>
                        <DATA-LENGTH>64</DATA-LENGTH>
                      </END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS>
                    </TRANSFORMATION-I-SIGNAL-PROPSS>
                  </I-SIGNAL-GROUP>
                  <I-SIGNAL><SHORT-NAME>ISig_LdComIf</SHORT-NAME>
                    <LENGTH>64</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComIf</SYSTEM-SIGNAL-REF>
                    <DATA-TRANSFORMATION-REFS>
                      <DATA-TRANSFORMATION-REF DEST="DATA-TRANSFORMATION">/XfrmSet/XfrmDefs/DT_LdComOutPlace</DATA-TRANSFORMATION-REF>
                    </DATA-TRANSFORMATION-REFS>
                    <TRANSFORMATION-I-SIGNAL-PROPSS>
                      <END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS>
                        <TRANSFORMER-REF DEST="TRANSFORMATION-TECHNOLOGY">/XfrmSet/XfrmDefs/E2EXf_OutPlace</TRANSFORMER-REF>
                        <DATA-IDS><DATA-ID>4661</DATA-ID></DATA-IDS>
                        <DATA-LENGTH>64</DATA-LENGTH>
                      </END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS>
                    </TRANSFORMATION-I-SIGNAL-PROPSS>
                  </I-SIGNAL>
                  <I-SIGNAL><SHORT-NAME>ISig_LdComTp</SHORT-NAME>
                    <LENGTH>64</LENGTH>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComTp</SYSTEM-SIGNAL-REF>
                  </I-SIGNAL>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>Stage2Comp</SHORT-NAME><ELEMENTS>
                  <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>Comp</SHORT-NAME>
                    <COMPONENTS>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Stage2Tx</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/Stage2Swcs/Stage2Tx</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Stage2Rx</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/Stage2Swcs/Stage2Rx</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                    </COMPONENTS>
                  </COMPOSITION-SW-COMPONENT-TYPE>
                  <SYSTEM><SHORT-NAME>System</SHORT-NAME><MAPPINGS><SYSTEM-MAPPING><SHORT-NAME>Stage2Mappings</SHORT-NAME>
                    <DATA-MAPPINGS>
                      <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING><SHORT-NAME>Map_Tx_Shadow</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Tx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpShadowSG</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Shadow</SIGNAL-GROUP-REF>
                        <TYPE-MAPPING><SENDER-REC-RECORD-TYPE-MAPPING><RECORD-ELEMENT-MAPPINGS>
                          <SENDER-REC-RECORD-ELEMENT-MAPPING>
                            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="IMPLEMENTATION-DATA-TYPE-ELEMENT">/DataTypes/MotorInfo_Struct/Torque</IMPLEMENTATION-RECORD-ELEMENT-REF>
                            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_Torque</SYSTEM-SIGNAL-REF>
                          </SENDER-REC-RECORD-ELEMENT-MAPPING>
                          <SENDER-REC-RECORD-ELEMENT-MAPPING>
                            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="IMPLEMENTATION-DATA-TYPE-ELEMENT">/DataTypes/MotorInfo_Struct/State</IMPLEMENTATION-RECORD-ELEMENT-REF>
                            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_State</SYSTEM-SIGNAL-REF>
                          </SENDER-REC-RECORD-ELEMENT-MAPPING>
                        </RECORD-ELEMENT-MAPPINGS></SENDER-REC-RECORD-TYPE-MAPPING></TYPE-MAPPING>
                      </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING><SHORT-NAME>Map_Rx_Shadow</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Rx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpShadowSG</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Shadow</SIGNAL-GROUP-REF>
                        <TYPE-MAPPING><SENDER-REC-RECORD-TYPE-MAPPING><RECORD-ELEMENT-MAPPINGS>
                          <SENDER-REC-RECORD-ELEMENT-MAPPING>
                            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="IMPLEMENTATION-DATA-TYPE-ELEMENT">/DataTypes/MotorInfo_Struct/Torque</IMPLEMENTATION-RECORD-ELEMENT-REF>
                            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_Torque</SYSTEM-SIGNAL-REF>
                          </SENDER-REC-RECORD-ELEMENT-MAPPING>
                          <SENDER-REC-RECORD-ELEMENT-MAPPING>
                            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="IMPLEMENTATION-DATA-TYPE-ELEMENT">/DataTypes/MotorInfo_Struct/State</IMPLEMENTATION-RECORD-ELEMENT-REF>
                            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_Shadow_State</SYSTEM-SIGNAL-REF>
                          </SENDER-REC-RECORD-ELEMENT-MAPPING>
                        </RECORD-ELEMENT-MAPPINGS></SENDER-REC-RECORD-TYPE-MAPPING></TYPE-MAPPING>
                      </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING><SHORT-NAME>Map_Tx_Safe</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Tx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpSafeSG</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_SafeInfo/SafeInfo</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Safe</SIGNAL-GROUP-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING><SHORT-NAME>Map_Rx_Safe</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Rx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpSafeSG</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_SafeInfo/SafeInfo</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SIGNAL-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/Stage2Signals/SSG_Safe</SIGNAL-GROUP-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING><SHORT-NAME>Map_Tx_LdComIf</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Tx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpLdComIf</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComIf</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING><SHORT-NAME>Map_Rx_LdComIf</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Rx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComIf</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComQMsg/Payload</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComIf</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING><SHORT-NAME>Map_Tx_LdComTp</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Tx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Stage2Swcs/Stage2Tx/PpLdComTp</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComBytes/Buf</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComTp</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING><SHORT-NAME>Map_Rx_LdComTp</SHORT-NAME>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Stage2Comp/Comp/Stage2Rx</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/Stage2Swcs/Stage2Rx/RpLdComTp</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Stage2Ifs/If_LdComBytes/Buf</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Stage2Signals/SS_LdComTp</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                    </DATA-MAPPINGS>
                  </SYSTEM-MAPPING></MAPPINGS></SYSTEM>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )

    # 3. Extra OS tasks for Stage2 DRE callbacks
    os_cfg = proj.module_managers["Os"].configuration
    app1 = next(c for c in os_cfg.containers if c.short_name == "SystemApplication_OsCore1")
    for tname in ("OsTask_DreShadow_Core1", "OsTask_DreLdComIf_Core1", "OsTask_DreLdComTp_Core1"):
        tc = _c(os_cfg, tname, "/MICROSAR/Os/OsTask")
        _p(tc, "OsTaskPriority", 22, "ECUC-INTEGER-PARAM-DEF")
        app1.add_multi_reference_value("OsAppTaskRef", f"/ActiveEcuC/Os/{tname}", "/MICROSAR/Os/OsApplication/OsAppTaskRef", 1)

    # 4. Com: ComGeneral + ComSignalGroup (Shadow & Safe/Array)
    com_cfg = proj.module_managers["Com"].configuration
    com_cc = next(c for c in com_cfg.containers if c.short_name == "ComConfig")
    com_gen = _c(com_cfg, "ComGeneral", "/MICROSAR/Com/ComGeneral")
    _p(com_gen, "ComEnableSignalGroupArrayApi", enable_sg_array_api)

    for direction, sfx, ipdu_name, pdu_dir in (("TX", "Tx", "MCU_Out_Tx", "SEND"), ("RX", "Rx", "VCU_In_Rx", "RECEIVE")):
        ipdu_c = next(c for c in com_cc.sub_containers if c.short_name == ipdu_name)
        sg_sh = _c(com_cc, f"SG_Shadow_{sfx}", "/MICROSAR/Com/ComConfig/ComSignalGroup")
        _p(sg_sh, "ComSignalGroupArrayAccess", False)
        _r(sg_sh, "ComSystemTemplateSignalGroupRef", "/Stage2ISignals/ISG_Shadow", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL-GROUP")
        if sfx == "Rx":
            _p(sg_sh, "ComNotification", "Rte_COMCbk_SG_Shadow_Rx_Custom", "ECUC-FUNCTION-NAME-DEF")
        gs_t = _c(sg_sh, f"GS_Shadow_Torque_{sfx}", "/MICROSAR/Com/ComConfig/ComSignalGroup/ComGroupSignal")
        _r(gs_t, "ComSystemTemplateSystemSignalRef", "/Stage2Signals/SS_Shadow_Torque", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SYSTEM-SIGNAL")
        _p(gs_t, "ComBitPosition", 0, "ECUC-INTEGER-PARAM-DEF")
        _p(gs_t, "ComBitSize", 16, "ECUC-INTEGER-PARAM-DEF")
        if not omit_sg_state_member:
            gs_s = _c(sg_sh, f"GS_Shadow_State_{sfx}", "/MICROSAR/Com/ComConfig/ComSignalGroup/ComGroupSignal")
            _r(gs_s, "ComSystemTemplateSystemSignalRef", "/Stage2Signals/SS_Shadow_State", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SYSTEM-SIGNAL")
            _p(gs_s, "ComBitPosition", 16, "ECUC-INTEGER-PARAM-DEF")
            _p(gs_s, "ComBitSize", 8, "ECUC-INTEGER-PARAM-DEF")
        ipdu_c.add_multi_reference_value(
            "ComIPduSignalGroupRef",
            f"/ActiveEcuC/Com/ComConfig/SG_Shadow_{sfx}",
            "/MICROSAR/Com/ComConfig/ComIPdu/ComIPduSignalGroupRef",
            1,
        )

        sg_sf = _c(com_cc, f"SG_Safe_{sfx}", "/MICROSAR/Com/ComConfig/ComSignalGroup")
        _p(sg_sf, "ComSignalGroupArrayAccess", sg_arr_access)
        _r(sg_sf, "ComSystemTemplateSignalGroupRef", "/Stage2ISignals/ISG_Safe", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL-GROUP")
        ipdu_c.add_multi_reference_value(
            "ComIPduSignalGroupRef",
            f"/ActiveEcuC/Com/ComConfig/SG_Safe_{sfx}",
            "/MICROSAR/Com/ComConfig/ComIPdu/ComIPduSignalGroupRef",
            1,
        )

    # 5. EcuC PDUs for LdCom byte length resolution
    ecuc_mgr = _add_custom_mod(proj, bswmd_dir, "EcuC")
    ecuc_col = _c(ecuc_mgr.configuration, "EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    for p_name, p_len in (("Pdu_LdComIf_Tx", 8), ("Pdu_LdComIf_Rx", 8), ("Pdu_LdComTp_Tx", 8), ("Pdu_LdComTp_Rx", 8)):
        pc = _c(ecuc_col, p_name, "/MICROSAR/EcuC/EcucPduCollection/Pdu")
        _p(pc, "PduLength", p_len, "ECUC-INTEGER-PARAM-DEF")

    # 6. LdCom module (IF queued TX/RX + TP TX/RX)
    ldcom_mgr = _add_custom_mod(proj, bswmd_dir, "LdCom")
    ld_cfg = _c(ldcom_mgr.configuration, "LdComConfig", "/MICROSAR/LdCom/LdComConfig")

    ld_if_tx = _c(ld_cfg, "LdComIPdu_If_Tx", "/MICROSAR/LdCom/LdComConfig/LdComIPdu")
    _p(ld_if_tx, "LdComApiType", "LDCOM_IF", "ECUC-ENUMERATION-PARAM-DEF")
    _p(ld_if_tx, "LdComIPduDirection", "LDCOM_SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _r(ld_if_tx, "LdComSystemTemplateSignalRef", "/Stage2ISignals/ISig_LdComIf", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL")
    _r(ld_if_tx, "LdComPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/Pdu_LdComIf_Tx")

    ld_if_rx = _c(ld_cfg, "LdComIPdu_If_Rx", "/MICROSAR/LdCom/LdComConfig/LdComIPdu")
    _p(ld_if_rx, "LdComApiType", "LDCOM_IF", "ECUC-ENUMERATION-PARAM-DEF")
    _p(ld_if_rx, "LdComIPduDirection", "LDCOM_RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _r(ld_if_rx, "LdComSystemTemplateSignalRef", "/Stage2ISignals/ISig_LdComIf", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL")
    _r(ld_if_rx, "LdComPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/Pdu_LdComIf_Rx")
    _p(
        ld_if_rx,
        "LdComRxIndication",
        "Bad_Callback_Name" if bad_ldcom_cbk_name else "Rte_LdComCbkRxIndication_LdComIPdu_If_Rx",
        "ECUC-FUNCTION-NAME-DEF",
    )

    ld_tp_tx = _c(ld_cfg, "LdComIPdu_Tp_Tx", "/MICROSAR/LdCom/LdComConfig/LdComIPdu")
    _p(ld_tp_tx, "LdComApiType", "LDCOM_TP", "ECUC-ENUMERATION-PARAM-DEF")
    _p(ld_tp_tx, "LdComIPduDirection", "LDCOM_SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _r(ld_tp_tx, "LdComSystemTemplateSignalRef", "/Stage2ISignals/ISig_LdComTp", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL")
    _r(ld_tp_tx, "LdComPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/Pdu_LdComTp_Tx")
    _p(ld_tp_tx, "LdComTxCopyTxData", "Rte_LdComCbkCopyTxData_LdComIPdu_Tp_Tx", "ECUC-FUNCTION-NAME-DEF")
    _p(ld_tp_tx, "LdComTpTxConfirmation", "Rte_LdComCbkTpTxConfirmation_LdComIPdu_Tp_Tx", "ECUC-FUNCTION-NAME-DEF")

    ld_tp_rx = _c(ld_cfg, "LdComIPdu_Tp_Rx", "/MICROSAR/LdCom/LdComConfig/LdComIPdu")
    _p(ld_tp_rx, "LdComApiType", "LDCOM_TP", "ECUC-ENUMERATION-PARAM-DEF")
    _p(ld_tp_rx, "LdComIPduDirection", "LDCOM_RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _r(ld_tp_rx, "LdComSystemTemplateSignalRef", "/Stage2ISignals/ISig_LdComTp", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL")
    _r(ld_tp_rx, "LdComPduRef", "/ActiveEcuC/EcuC/EcucPduCollection/Pdu_LdComTp_Rx")
    _p(ld_tp_rx, "LdComRxStartOfReception", "Rte_LdComCbkStartOfReception_LdComIPdu_Tp_Rx", "ECUC-FUNCTION-NAME-DEF")
    _p(ld_tp_rx, "LdComRxCopyRxData", "Rte_LdComCbkCopyRxData_LdComIPdu_Tp_Rx", "ECUC-FUNCTION-NAME-DEF")
    _p(ld_tp_rx, "LdComTpRxIndication", "Rte_LdComCbkTpRxIndication_LdComIPdu_Tp_Rx", "ECUC-FUNCTION-NAME-DEF")

    # 7. ComXf & E2EXf XfrmImplementationMapping (using nested XfrmSignal/XfrmSignalChoice hierarchy per BSWMD)
    comxf_mgr = _add_custom_mod(proj, bswmd_dir, "ComXf")
    e2exf_mgr = _add_custom_mod(proj, bswmd_dir, "E2EXf")

    def _add_xfrm_map(mgr, name: str, tech_ref: str, tx_fn: str, rx_fn: str, *, grp_ref: str = "", sig_ref: str = ""):
        mod_n = mgr.module_def.short_name
        m = _c(mgr.configuration, name, f"/MICROSAR/{mod_n}/XfrmImplementationMapping")
        _r(m, "XfrmTransformationTechnologyRef", tech_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TRANSFORMATION-TECHNOLOGY")
        if tx_fn:
            _r(m, "XfrmTransformerBswModuleEntryRef", f"/BswEntry/{tx_fn}", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="BSW-MODULE-ENTRY")
        if rx_fn:
            _r(m, "XfrmInvTransformerBswModuleEntryRef", f"/BswEntry/{rx_fn}", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="BSW-MODULE-ENTRY")
        xs = _c(m, "XfrmSignal", f"/MICROSAR/{mod_n}/XfrmImplementationMapping/XfrmSignal")
        xc = _c(xs, "XfrmSignalChoice", f"/MICROSAR/{mod_n}/XfrmImplementationMapping/XfrmSignal/XfrmSignalChoice")
        if grp_ref:
            xgc = _c(xc, "XfrmISignalGroupRefChoice", f"/MICROSAR/{mod_n}/XfrmImplementationMapping/XfrmSignal/XfrmSignalChoice/XfrmISignalGroupRefChoice")
            _r(xgc, "XfrmISignalGroupRef", grp_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL-GROUP")
        if sig_ref:
            xsc = _c(xc, "XfrmISignalRefChoice", f"/MICROSAR/{mod_n}/XfrmImplementationMapping/XfrmSignal/XfrmSignalChoice/XfrmISignalRefChoice")
            _r(xsc, "XfrmISignalRef", sig_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="I-SIGNAL")

    _add_xfrm_map(
        comxf_mgr,
        "ComXf_SafeSG_Map",
        "/XfrmSet/XfrmDefs/ComXf_InPlace",
        "ComXf_Serialize_SafeSG",
        "ComXf_Inv_Deserialize_SafeSG",
        grp_ref="/Stage2ISignals/ISG_Safe",
    )
    _add_xfrm_map(
        comxf_mgr,
        "ComXf_LdComIf_Map",
        "/XfrmSet/XfrmDefs/ComXf_OutPlace",
        "ComXf_Serialize_LdComIf",
        "ComXf_Inv_Deserialize_LdComIf",
        sig_ref="/Stage2ISignals/ISig_LdComIf",
    )
    if not omit_e2e_ecuc_mapping:
        _add_xfrm_map(
            e2exf_mgr,
            "E2EXf_SafeSG_Map",
            "/XfrmSet/XfrmDefs/E2EXf_InPlace",
            "E2EXf_Protect_SafeSG",
            "E2EXf_Inv_Check_SafeSG",
            grp_ref="/Stage2ISignals/ISG_Safe",
        )
    _add_xfrm_map(
        e2exf_mgr,
        "E2EXf_LdComIf_Map",
        "/XfrmSet/XfrmDefs/E2EXf_OutPlace",
        "E2EXf_Protect_LdComIf",
        "E2EXf_Inv_Check_LdComIf",
        sig_ref="/Stage2ISignals/ISig_LdComIf",
    )

    # 8. Register Stage2Tx (Core0) & Stage2Rx (Core1) in Rte ECUC
    rte_cfg = proj.module_managers["Rte"].configuration
    tx_inst = _c(rte_cfg, "Stage2Tx_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(tx_inst, "RteSoftwareComponentInstanceRef", "/Stage2Comp/Comp/Stage2Tx", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")
    m_tx = _c(tx_inst, "Map_Stage2Tx_10ms", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_tx, "RteEventRef", "/Stage2Swcs/Stage2Tx/Stage2Tx_IB/Te_Stage2Tx_10ms", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
    _r(m_tx, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core0")

    rx_inst = _c(rte_cfg, "Stage2Rx_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(rx_inst, "RteSoftwareComponentInstanceRef", "/Stage2Comp/Comp/Stage2Rx", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")
    m_rx = _c(rx_inst, "Map_Stage2Rx_10ms", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_rx, "RteEventRef", "/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Te_Stage2Rx_10ms", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
    _r(m_rx, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core1")

    for map_n, ev_ref, task_n in (
        ("Map_Dre_Shadow", "/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Dre_ShadowSG", "OsTask_DreShadow_Core1"),
        ("Map_Dre_LdComIf", "/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Dre_LdComIf", "OsTask_DreLdComIf_Core1"),
        ("Map_Dre_LdComTp", "/Stage2Swcs/Stage2Rx/Stage2Rx_IB/Dre_LdComTp", "OsTask_DreLdComTp_Core1"),
    ):
        dm = _c(rx_inst, map_n, "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
        _r(dm, "RteEventRef", ev_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="DATA-RECEIVED-EVENT")
        _r(dm, "RteMappedToTaskRef", f"/ActiveEcuC/Os/{task_n}")

    return proj, proj_dir


def test_signal_group_shadow_and_array_extraction_and_diagnostics(tmp_path):
    # Problematic project: SignalGroup Array API disabled + unmapped SG member + missing E2E ECUC mapping + bad LdCom cbk
    proj, _ = _build_stage2_project(
        tmp_path / "diag",
        enable_sg_array_api=False,
        sg_arr_access=False,
        omit_e2e_ecuc_mapping=True,
        omit_sg_state_member=True,
        bad_ldcom_cbk_name=True,
    )
    model, report = RteModelExtractor.extract(proj)
    assert report.ok
    warn_codes = {code for code, _ in report.swc_input_warnings}
    assert {
        "RTE_SG_ARRAY_API_DISABLED",
        "RTE_SG_MEMBER_UNMAPPED",
        "RTE_XFRM_MAPPING_MISSING",
        "RTE_LDCOM_CALLBACK_MISMATCH",
    } <= warn_codes

    tx_swc = next(s for s in model.swc_components if s.swc_type_name == "Stage2Tx")
    ep_shadow = next(w for w in tx_swc.writes if w.port_name == "PpShadowSG")
    assert ep_shadow.binding_kind == "COM_SIGNAL_GROUP"
    assert ep_shadow.com_sg_array_access is False
    assert [g.field_name for g in ep_shadow.com_group_signals] == ["Torque"]

    ep_safe = next(w for w in tx_swc.writes if w.port_name == "PpSafeSG")
    assert ep_safe.binding_kind == "COM_SIGNAL_GROUP"
    assert ep_safe.com_sg_array_access is True
    assert ep_safe.execute_despite_data_unavailability is True
    assert [s.tx_function for s in ep_safe.transformer_chain] == [
        "ComXf_Serialize_SafeSG",
        "E2EXf_E2EXf_InPlace_SG_Safe_Tx",
    ]

    # Workbench DataMappingRow classification & undo-safe sync_com_sg_array_api
    svc = RteWorkbenchService(proj)
    dm_rows = svc.list_data_mapping_rows()
    by_key = {(r.component_name, r.port_name): r for r in dm_rows}
    assert by_key[("Stage2Tx", "PpShadowSG")].status == "mapped"
    assert by_key[("Stage2Tx", "PpShadowSG")].binding_target_kind == "COM_SIGNAL_GROUP"
    assert by_key[("Stage2Tx", "PpSafeSG")].transformer_summary == "ComXf -> E2EXf"
    assert by_key[("Stage2Tx", "PpLdComIf")].status == "mapped"
    assert by_key[("Stage2Tx", "PpLdComIf")].binding_target_kind == "LDCOM_IPDU"
    assert by_key[("Stage2Tx", "PpLdComIf")].transformer_summary == "ComXf -> E2EXf"

    diags = svc.collect_diagnostics()
    sg_arr_diags = [d for d in diags if d.code == "RTE_SG_ARRAY_API_DISABLED"]
    assert sg_arr_diags and sg_arr_diags[0].solving_action_id == "sync_com_sg_array_api"

    snap = snapshot_rte_config(proj.module_managers["Rte"].configuration, project=proj)
    mutated, msg = svc.apply_solving_action("sync_com_sg_array_api")
    assert mutated is True and "3" in msg
    assert not any(d.code == "RTE_SG_ARRAY_API_DISABLED" for d in svc.collect_diagnostics())

    # Restore Com & Rte via snapshot
    restore_rte_config(proj.module_managers["Rte"].configuration, snap, project=proj)
    assert any(d.code == "RTE_SG_ARRAY_API_DISABLED" for d in svc.collect_diagnostics())


def test_transformer_chain_and_ldcom_extraction_and_isolation(tmp_path):
    # Clean Stage 2 project
    proj, proj_dir = _build_stage2_project(tmp_path / "clean")
    svc = RteWorkbenchService(proj)
    assert svc.collect_diagnostics() == [] or all(
        d.code not in {"RTE_SG_ARRAY_API_DISABLED", "RTE_SG_MEMBER_UNMAPPED", "RTE_XFRM_MAPPING_MISSING", "RTE_LDCOM_CALLBACK_MISMATCH"}
        for d in svc.collect_diagnostics()
    )
    chains = svc.list_transformer_chains()
    assert len(chains) == 4  # Tx/Rx SafeSG + Tx/Rx LdComIf
    ld_chs = svc.list_ldcom_channels()
    assert {c.pdu_name: c.api_type for c in ld_chs} == {
        "LdComIPdu_If_Tx": "LDCOM_IF",
        "LdComIPdu_If_Rx": "LDCOM_IF",
        "LdComIPdu_Tp_Tx": "LDCOM_TP",
        "LdComIPdu_Tp_Rx": "LDCOM_TP",
    }

    out = proj_dir / "gen"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok
    type_h = (out / "Rte/include/Rte_Type.h").read_text(encoding="utf-8")
    cbk_h = (out / "Rte/include/Rte_Cbk.h").read_text(encoding="utf-8")
    assert "Rte_TransformerError" in type_h
    assert "Rte_COMCbk_SG_Shadow_Rx_Custom" in cbk_h
    assert "Rte_LdComCbkRxIndication_LdComIPdu_If_Rx" in cbk_h
    assert "Rte_LdComCbkCopyTxData_LdComIPdu_Tp_Tx" in cbk_h
    assert "Rte_LdComCbkTpRxIndication_LdComIPdu_Tp_Rx" in cbk_h

    # Isolation: plain project has NO Rte_TransformerError, NO LdCom.h, NO Rte_LdComCbk
    plain_proj, plain_dir, _ = build_phase23_project(tmp_path / "plain")
    plain_out = plain_dir / "gen_plain"
    RteSchMGenerator(plain_proj, include_phase2_3=True).generate(plain_out, flat=False)
    plain_type_h = (plain_out / "Rte/include/Rte_Type.h").read_text(encoding="utf-8")
    plain_cbk_h = (plain_out / "Rte/include/Rte_Cbk.h").read_text(encoding="utf-8")
    assert "Rte_TransformerError" not in plain_type_h
    assert "LdCom.h" not in plain_cbk_h
    assert "Rte_LdComCbk" not in plain_cbk_h


def test_transformer_signalgroup_ldcom_clang_compile_and_runtime(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not available")

    proj, proj_dir = _build_stage2_project(tmp_path)
    out = proj_dir / "gen_s2"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected RTE errors: {rep.errors}"

    inc = out / "Rte/include"
    comp_inc = inc / "Components"
    src = out / "Rte/src"
    stubs = tmp_path / "stubs"
    rte_mm_host = render_module_memmap_h("Rte", compiler="host", extra_sections=_rte_partition_sections(proj))
    _write_autosar_stubs(stubs, com_signals=("TrqMeas_Tx", "VcuCmd_Rx"), rte_memmap_text=rte_mm_host)
    (stubs / "ComM_MemMap.h").write_text(render_module_memmap_h("ComM", compiler="host"), encoding="utf-8")

    # Extend Os.h stub with Stage 2 DRE tasks
    os_h = stubs / "Os.h"
    os_h.write_text(
        os_h.read_text(encoding="utf-8")
        + dedent("""\
            #define OsTask_DreShadow_Core1 ((TaskType)10U)
            #define OsTask_DreLdComIf_Core1 ((TaskType)11U)
            #define OsTask_DreLdComTp_Core1 ((TaskType)12U)
        """),
        encoding="utf-8",
    )

    # Extend Com.h stub with ComSignalGroup, ComGroupSignal, Array API, COM_SERVICE_NOT_AVAILABLE, COM_BUSY
    (stubs / "Com.h").write_text(
        dedent("""\
            #ifndef COM_H
            #define COM_H
            #include "Std_Types.h"
            typedef uint16 Com_SignalIdType;
            typedef uint16 Com_SignalGroupIdType;
            #define COM_SERVICE_NOT_AVAILABLE ((Std_ReturnType)0x80U)
            #define COM_BUSY                  ((Std_ReturnType)0x81U)
            #define ComConf_ComSignal_TrqMeas_Tx ((Com_SignalIdType)0U)
            #define ComConf_ComSignal_VcuCmd_Rx ((Com_SignalIdType)1U)
            #define ComConf_ComGroupSignal_GS_Shadow_Torque_Tx ((Com_SignalIdType)2U)
            #define ComConf_ComGroupSignal_GS_Shadow_State_Tx ((Com_SignalIdType)3U)
            #define ComConf_ComGroupSignal_GS_Shadow_Torque_Rx ((Com_SignalIdType)4U)
            #define ComConf_ComGroupSignal_GS_Shadow_State_Rx ((Com_SignalIdType)5U)
            #define ComConf_ComSignalGroup_SG_Shadow_Tx ((Com_SignalGroupIdType)0U)
            #define ComConf_ComSignalGroup_SG_Shadow_Rx ((Com_SignalGroupIdType)1U)
            #define ComConf_ComSignalGroup_SG_Safe_Tx ((Com_SignalGroupIdType)2U)
            #define ComConf_ComSignalGroup_SG_Safe_Rx ((Com_SignalGroupIdType)3U)
            Std_ReturnType Com_SendSignal(Com_SignalIdType SignalId, const void *SignalDataPtr);
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType SignalId, void *SignalDataPtr);
            Std_ReturnType Com_SendSignalGroup(Com_SignalGroupIdType SignalGroupId);
            Std_ReturnType Com_ReceiveSignalGroup(Com_SignalGroupIdType SignalGroupId);
            Std_ReturnType Com_SendSignalGroupArray(Com_SignalGroupIdType SignalGroupId, P2CONST(uint8, AUTOMATIC, COM_APPL_DATA) SignalGroupArrayPtr);
            Std_ReturnType Com_ReceiveSignalGroupArray(Com_SignalGroupIdType SignalGroupId, P2VAR(uint8, AUTOMATIC, COM_APPL_VAR) SignalGroupArrayPtr);
            #endif
        """),
        encoding="utf-8",
    )

    # LdCom.h, ComXf.h, E2EXf.h stubs
    (stubs / "LdCom.h").write_text(
        dedent("""\
            #ifndef LDCOM_H
            #define LDCOM_H
            #include "Std_Types.h"
            typedef uint16 PduIdType;
            typedef uint16 PduLengthType;
            typedef struct { P2VAR(uint8, AUTOMATIC, AUTOSAR_APPL_DATA) SduDataPtr; PduLengthType SduLength; } PduInfoType;
            typedef enum { BUFREQ_OK = 0, BUFREQ_E_NOT_OK = 1, BUFREQ_E_BUSY = 2, BUFREQ_E_OVFL = 3 } BufReq_ReturnType;
            typedef struct { uint8 TpDataState; PduLengthType TxTpDataCnt; } RetryInfoType;
            #define LdComConf_LdComIPdu_LdComIPdu_If_Tx ((PduIdType)0U)
            #define LdComConf_LdComIPdu_LdComIPdu_If_Rx ((PduIdType)1U)
            #define LdComConf_LdComIPdu_LdComIPdu_Tp_Tx ((PduIdType)2U)
            #define LdComConf_LdComIPdu_LdComIPdu_Tp_Rx ((PduIdType)3U)
            Std_ReturnType LdCom_Transmit(PduIdType Id, P2CONST(PduInfoType, AUTOMATIC, LDCOM_APPL_DATA) PduInfoPtr);
            #endif
        """),
        encoding="utf-8",
    )
    (stubs / "ComXf.h").write_text(
        dedent("""\
            #ifndef COMXF_H
            #define COMXF_H
            #include "Rte_Type.h"
            Std_ReturnType ComXf_Serialize_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_APPL_DATA) dataElement);
            Std_ReturnType ComXf_Inv_Deserialize_SafeSG(P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) buffer, uint32 bufferLength, P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_APPL_VAR) dataElement);
            Std_ReturnType ComXf_Serialize_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_APPL_DATA) dataElement);
            Std_ReturnType ComXf_Inv_Deserialize_LdComIf(P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) buffer, uint32 bufferLength, P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_APPL_VAR) dataElement);
            #endif
        """),
        encoding="utf-8",
    )
    (stubs / "E2EXf.h").write_text(
        dedent("""\
            #ifndef E2EXF_H
            #define E2EXF_H
            #include "Std_Types.h"
            #define E_SAFETY_VALID_REP        (0x01U)
            #define E_SAFETY_NODATA_OK        (0x20U)
            #define E_SAFETY_INVALID_ERR      (0x43U)
            #define E_SAFETY_HARD_RUNTIMEERROR (0xFFU)
            Std_ReturnType E2EXf_Protect_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength);
            Std_ReturnType E2EXf_Inv_Check_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength);
            Std_ReturnType E2EXf_Protect_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength);
            Std_ReturnType E2EXf_Inv_Check_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength);
            #endif
        """),
        encoding="utf-8",
    )

    # Separate per-SWC translation units (respecting RTE_APPLICATION_HEADER_FILE guard)
    swc_files = []
    for swc_name, body in (
        ("MotorCtrl", "FUNC(void, MotorCtrl_CODE) MotorCtrl_10ms(void) {}\n"),
        ("Core1DiagSwc", "FUNC(void, Core1DiagSwc_CODE) Core1Diag_10ms(void) {}\n"),
        ("Stage2Tx", "FUNC(void, Stage2Tx_CODE) Stage2Tx_10ms(void) {}\n"),
        (
            "Stage2Rx",
            "FUNC(void, Stage2Rx_CODE) Stage2Rx_10ms(void) {}\n"
            "FUNC(void, Stage2Rx_CODE) Stage2Rx_OnShadow(void) {}\n"
            "FUNC(void, Stage2Rx_CODE) Stage2Rx_OnLdComIf(void) {}\n"
            "FUNC(void, Stage2Rx_CODE) Stage2Rx_OnLdComTp(void) {}\n",
        ),
    ):
        p = tmp_path / f"swc_{swc_name.lower()}.c"
        p.write_text(f'#include "Components/Rte_{swc_name}.h"\n\n{body}', encoding="utf-8")
        swc_files.append(str(p))

    driver_c = tmp_path / "stage2_driver.c"
    driver_c.write_text(
        dedent("""\
            #include <assert.h>
            #include <string.h>
            #include "Os.h"
            #include "Com.h"
            #include "LdCom.h"
            #include "ComXf.h"
            #include "E2EXf.h"
            #include "Rte.h"
            #include "Rte_Main.h"
            #include "Rte_Cbk.h"
            #include "Rte_Type.h"

            extern Std_ReturnType Rte_Write_Stage2Tx_PpShadowSG_Info(P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2TX_APPL_DATA) data);
            extern Std_ReturnType Rte_Read_Stage2Rx_RpShadowSG_Info(P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2RX_APPL_VAR) data);
            extern Std_ReturnType Rte_Write_Stage2Tx_PpSafeSG_SafeInfo(P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2TX_APPL_DATA) data);
            extern Std_ReturnType Rte_Read_Stage2Rx_RpSafeSG_SafeInfo(P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2RX_APPL_VAR) data);
            extern Std_ReturnType Rte_Send_Stage2Tx_PpLdComIf_Payload(P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2TX_APPL_DATA) data);
            extern Std_ReturnType Rte_Receive_Stage2Rx_RpLdComIf_Payload(P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_STAGE2RX_APPL_VAR) data);
            extern Std_ReturnType Rte_Write_Stage2Tx_PpLdComTp_Buf(DiagBytes8_Type data);
            extern Std_ReturnType Rte_Read_Stage2Rx_RpLdComTp_Buf(DiagBytes8_Type data);

            /* OS / ComM stubs */
            static uint32 g_core_id = 0U;
            static int g_dre_shadow = 0, g_dre_ldif = 0, g_dre_ldtp = 0;
            uint32 GetCoreID(void) { return g_core_id; }
            void SuspendAllInterrupts(void) {}
            void ResumeAllInterrupts(void) {}
            void SuspendOSInterrupts(void) {}
            void ResumeOSInterrupts(void) {}
            void DisableAllInterrupts(void) {}
            void EnableAllInterrupts(void) {}
            Std_ReturnType ActivateTask(TaskType task_id) {
                if (task_id == OsTask_DreShadow_Core1) { g_dre_shadow++; }
                else if (task_id == OsTask_DreLdComIf_Core1) { g_dre_ldif++; }
                else if (task_id == OsTask_DreLdComTp_Core1) { g_dre_ldtp++; }
                return E_OK;
            }
            Std_ReturnType SetEvent(TaskType t, EventMaskType m) { (void)t; (void)m; return E_OK; }
            Std_ReturnType WaitEvent(EventMaskType m) { (void)m; return E_OK; }
            Std_ReturnType GetEvent(TaskType t, EventMaskType *m) { (void)t; *m = 0U; return E_OK; }
            Std_ReturnType ClearEvent(EventMaskType m) { (void)m; return E_OK; }
            Std_ReturnType TerminateTask(void) { return E_OK; }
            Std_ReturnType SetRelAlarm(AlarmType a, TickType i, TickType c) { (void)a; (void)i; (void)c; return E_OK; }
            Std_ReturnType CancelAlarm(AlarmType a) { (void)a; return E_OK; }
            Std_ReturnType StartScheduleTableRel(uint32 s, TickType o) { (void)s; (void)o; return E_OK; }
            Std_ReturnType StopScheduleTable(uint32 s) { (void)s; return E_OK; }
            void GetResource(uint8 r) { (void)r; }
            void ReleaseResource(uint8 r) { (void)r; }
            void GetSpinlock(uint8 l) { (void)l; }
            void ReleaseSpinlock(uint8 l) { (void)l; }
            FUNC(Std_ReturnType, RTE_CODE) ComM_RequestComMode(uint8 p, uint8 m) { (void)p; (void)m; return RTE_E_OK; }

            /* Simulated COM Shadow + Array + Failure modes */
            static uint16 g_shadow_trq_tx = 0U, g_shadow_trq_rx = 0U;
            static uint8 g_shadow_st_tx = 0U, g_shadow_st_rx = 0U;
            static int g_sg_send_calls = 0, g_sg_arr_send_calls = 0;
            static uint8 g_sg_arr_buf[8] = {0U};
            static Std_ReturnType g_force_com_sg_rx_ret = E_OK;

            Std_ReturnType Com_SendSignal(Com_SignalIdType s, const void *d) {
                if (s == ComConf_ComGroupSignal_GS_Shadow_Torque_Tx) { g_shadow_trq_tx = *(const uint16 *)d; }
                else if (s == ComConf_ComGroupSignal_GS_Shadow_State_Tx) { g_shadow_st_tx = *(const uint8 *)d; }
                return E_OK;
            }
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType s, void *d) {
                if (s == ComConf_ComGroupSignal_GS_Shadow_Torque_Rx) { *(uint16 *)d = g_shadow_trq_rx; }
                else if (s == ComConf_ComGroupSignal_GS_Shadow_State_Rx) { *(uint8 *)d = g_shadow_st_rx; }
                else { *(uint16 *)d = 0U; }
                return E_OK;
            }
            Std_ReturnType Com_SendSignalGroup(Com_SignalGroupIdType sg) {
                (void)sg;
                g_sg_send_calls++;
                g_shadow_trq_rx = g_shadow_trq_tx;
                g_shadow_st_rx = g_shadow_st_tx;
                return E_OK;
            }
            Std_ReturnType Com_ReceiveSignalGroup(Com_SignalGroupIdType sg) {
                (void)sg;
                return E_OK;
            }
            Std_ReturnType Com_SendSignalGroupArray(Com_SignalGroupIdType sg, P2CONST(uint8, AUTOMATIC, COM_APPL_DATA) p) {
                (void)sg;
                g_sg_arr_send_calls++;
                memcpy(g_sg_arr_buf, p, 8U);
                return E_OK;
            }
            Std_ReturnType Com_ReceiveSignalGroupArray(Com_SignalGroupIdType sg, P2VAR(uint8, AUTOMATIC, COM_APPL_VAR) p) {
                (void)sg;
                if (g_force_com_sg_rx_ret != E_OK) { return g_force_com_sg_rx_ret; }
                memcpy(p, g_sg_arr_buf, 8U);
                return E_OK;
            }

            /* Simulated ComXf + E2EXf */
            static int g_comxf_inv_safe_calls = 0, g_e2e_inv_safe_calls = 0;
            static uint32 g_last_e2e_inv_inlen = 999U;
            static Std_ReturnType g_force_e2e_tx_ret = E_OK;
            static Std_ReturnType g_force_e2e_rx_ret = E_OK;

            Std_ReturnType ComXf_Serialize_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_APPL_DATA) dataElement) {
                buffer[0] = (uint8)(dataElement->Torque & 0xFFU);
                buffer[1] = (uint8)((dataElement->Torque >> 8U) & 0xFFU);
                buffer[2] = dataElement->State;
                *bufferLength = 3U;
                return E_OK;
            }
            Std_ReturnType ComXf_Inv_Deserialize_SafeSG(P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) buffer, uint32 bufferLength, P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_APPL_VAR) dataElement) {
                g_comxf_inv_safe_calls++;
                assert(bufferLength >= 3U);
                dataElement->Torque = (uint16)(((uint16)buffer[1] << 8U) | (uint16)buffer[0]);
                dataElement->State = buffer[2];
                return E_OK;
            }
            Std_ReturnType E2EXf_Protect_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength) {
                assert(buffer == inputBuffer); /* IN-PLACE */
                if (g_force_e2e_tx_ret != E_OK) { return g_force_e2e_tx_ret; }
                buffer[3] = (uint8)(inputBuffer[0] ^ inputBuffer[1] ^ inputBuffer[2] ^ 0xA5U);
                *bufferLength = inputBufferLength + 4U;
                return E_OK;
            }
            Std_ReturnType E2EXf_Inv_Check_SafeSG(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength) {
                g_e2e_inv_safe_calls++;
                g_last_e2e_inv_inlen = inputBufferLength;
                if (inputBufferLength == 0U) {
                    assert(inputBuffer == NULL_PTR);
                    *bufferLength = 0U;
                    return E_SAFETY_NODATA_OK;
                }
                assert(buffer == inputBuffer); /* IN-PLACE */
                if (g_force_e2e_rx_ret != E_OK) { return g_force_e2e_rx_ret; }
                uint8 chk = (uint8)(inputBuffer[0] ^ inputBuffer[1] ^ inputBuffer[2] ^ 0xA5U);
                if (inputBuffer[3] != chk) {
                    *bufferLength = 3U;
                    return E_SAFETY_INVALID_ERR;
                }
                *bufferLength = 3U;
                return E_OK;
            }

            /* Out-of-place ComXf + E2EXf for LdComIf */
            Std_ReturnType ComXf_Serialize_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_APPL_DATA) dataElement) {
                buffer[0] = (uint8)(dataElement->Torque & 0xFFU);
                buffer[1] = (uint8)((dataElement->Torque >> 8U) & 0xFFU);
                buffer[2] = dataElement->State;
                *bufferLength = 3U;
                return E_OK;
            }
            Std_ReturnType ComXf_Inv_Deserialize_LdComIf(P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) buffer, uint32 bufferLength, P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_APPL_VAR) dataElement) {
                assert(bufferLength == 3U);
                dataElement->Torque = (uint16)(((uint16)buffer[1] << 8U) | (uint16)buffer[0]);
                dataElement->State = buffer[2];
                return E_OK;
            }
            Std_ReturnType E2EXf_Protect_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength) {
                assert(buffer != inputBuffer); /* OUT-OF-PLACE ping-pong */
                assert(inputBufferLength == 3U);
                memcpy(buffer, inputBuffer, 3U);
                buffer[3] = 0x5AU;
                *bufferLength = 7U;
                return E_OK;
            }
            Std_ReturnType E2EXf_Inv_Check_LdComIf(P2VAR(uint8, AUTOMATIC, RTE_APPL_VAR) buffer, P2VAR(uint32, AUTOMATIC, RTE_APPL_VAR) bufferLength, P2CONST(uint8, AUTOMATIC, RTE_APPL_DATA) inputBuffer, uint32 inputBufferLength) {
                assert(buffer != inputBuffer); /* OUT-OF-PLACE ping-pong */
                assert(inputBufferLength == 7U && inputBuffer[3] == 0x5AU);
                memcpy(buffer, inputBuffer, 3U);
                *bufferLength = 3U;
                return E_OK;
            }

            /* Simulated LdCom lower layer routing TX -> RTE RX callbacks (both IF and multi-chunk TP!) */
            static uint8 g_tp_wire[16] = {0U};
            Std_ReturnType LdCom_Transmit(PduIdType Id, P2CONST(PduInfoType, AUTOMATIC, LDCOM_APPL_DATA) PduInfoPtr) {
                if (Id == LdComConf_LdComIPdu_LdComIPdu_If_Tx) {
                    assert(PduInfoPtr->SduLength == 7U);
                    Rte_LdComCbkRxIndication_LdComIPdu_If_Rx(PduInfoPtr);
                    return E_OK;
                }
                if (Id == LdComConf_LdComIPdu_LdComIPdu_Tp_Tx) {
                    PduLengthType total = PduInfoPtr->SduLength;
                    assert(total == 8U);
                    /* Pull 2 chunks of 4 bytes via CopyTxData */
                    PduLengthType avail = 0U;
                    uint8 cbuf[4];
                    PduInfoType cinfo;
                    cinfo.SduDataPtr = cbuf; cinfo.SduLength = 4U;
                    assert(Rte_LdComCbkCopyTxData_LdComIPdu_Tp_Tx(&cinfo, NULL_PTR, &avail) == BUFREQ_OK && avail == 4U);
                    memcpy(&g_tp_wire[0], cbuf, 4U);
                    assert(Rte_LdComCbkCopyTxData_LdComIPdu_Tp_Tx(&cinfo, NULL_PTR, &avail) == BUFREQ_OK && avail == 0U);
                    memcpy(&g_tp_wire[4], cbuf, 4U);
                    Rte_LdComCbkTpTxConfirmation_LdComIPdu_Tp_Tx(E_OK);

                    /* Push 2 chunks of 4 bytes into RX TP callbacks */
                    PduLengthType rem = 0U;
                    assert(Rte_LdComCbkStartOfReception_LdComIPdu_Tp_Rx(NULL_PTR, 8U, &rem) == BUFREQ_OK && rem == 8U);
                    PduInfoType rx1 = { &g_tp_wire[0], 4U };
                    PduInfoType rx2 = { &g_tp_wire[4], 4U };
                    assert(Rte_LdComCbkCopyRxData_LdComIPdu_Tp_Rx(&rx1, &rem) == BUFREQ_OK && rem == 4U);
                    assert(Rte_LdComCbkCopyRxData_LdComIPdu_Tp_Rx(&rx2, &rem) == BUFREQ_OK && rem == 0U);
                    Rte_LdComCbkTpRxIndication_LdComIPdu_Tp_Rx(E_OK);
                    return E_OK;
                }
                return E_NOT_OK;
            }

            int main(void) {
                g_core_id = 0U;
                Rte_InitMemory();
                g_core_id = 1U;
                Rte_InitMemory();

                /* 1. Shadow-buffer ComSignalGroup + ComNotification DRE */
                MotorInfo_Struct in_sh = { 1234U, 9U }, out_sh = { 0U, 0U };
                assert(Rte_Write_Stage2Tx_PpShadowSG_Info(&in_sh) == RTE_E_OK);
                assert(g_sg_send_calls == 1);
                assert(Rte_Read_Stage2Rx_RpShadowSG_Info(&out_sh) == RTE_E_OK);
                assert(out_sh.Torque == 1234U && out_sh.State == 9U);
                Rte_COMCbk_SG_Shadow_Rx_Custom();
                assert(g_dre_shadow == 1);

                /* 2. ComXf + E2EXf (in-place) + ComSignalGroupArray */
                MotorInfo_Struct in_sf = { 0x1234U, 0x77U }, out_sf = { 0U, 0U };
                assert(Rte_Write_Stage2Tx_PpSafeSG_SafeInfo(&in_sf) == RTE_E_OK);
                assert(g_sg_arr_send_calls == 1);
                assert(Rte_Read_Stage2Rx_RpSafeSG_SafeInfo(&out_sf) == RTE_E_OK);
                assert(out_sf.Torque == 0x1234U && out_sf.State == 0x77U);

                /* Soft E2E error on RX: returns RTE_E_SOFT_TRANSFORMER_ERROR AND still deserializes payload */
                out_sf.Torque = 0U; out_sf.State = 0U;
                g_sg_arr_buf[3] ^= 0x01U; /* Corrupt E2E byte -> E_SAFETY_INVALID_ERR (0x43) */
                assert(Rte_Read_Stage2Rx_RpSafeSG_SafeInfo(&out_sf) == RTE_E_SOFT_TRANSFORMER_ERROR);
                assert(out_sf.Torque == 0x1234U && out_sf.State == 0x77U);

                /* Hard E2E error on TX aborts before Com_SendSignalGroupArray */
                int prev_arr_calls = g_sg_arr_send_calls;
                g_force_e2e_tx_ret = E_SAFETY_HARD_RUNTIMEERROR;
                assert(Rte_Write_Stage2Tx_PpSafeSG_SafeInfo(&in_sf) == RTE_E_HARD_TRANSFORMER_ERROR);
                assert(g_sg_arr_send_calls == prev_arr_calls);
                g_force_e2e_tx_ret = E_OK;

                /* Hard E2E error on RX aborts before ComXf_Inv and leaves caller buffer untouched */
                int prev_comxf_calls = g_comxf_inv_safe_calls;
                MotorInfo_Struct sentinel = { 0xBEEFU, 0x42U };
                g_force_e2e_rx_ret = E_SAFETY_HARD_RUNTIMEERROR;
                assert(Rte_Read_Stage2Rx_RpSafeSG_SafeInfo(&sentinel) == RTE_E_HARD_TRANSFORMER_ERROR);
                assert(g_comxf_inv_safe_calls == prev_comxf_calls);
                assert(sentinel.Torque == 0xBEEFU && sentinel.State == 0x42U);
                g_force_e2e_rx_ret = E_OK;

                /* EXECUTE-DESPITE-DATA-UNAVAILABILITY on RX when Com returns COM_SERVICE_NOT_AVAILABLE */
                int prev_e2e_calls = g_e2e_inv_safe_calls;
                prev_comxf_calls = g_comxf_inv_safe_calls;
                g_force_com_sg_rx_ret = COM_SERVICE_NOT_AVAILABLE;
                assert(Rte_Read_Stage2Rx_RpSafeSG_SafeInfo(&sentinel) == RTE_E_SOFT_TRANSFORMER_ERROR);
                assert(g_e2e_inv_safe_calls == prev_e2e_calls + 1);
                assert(g_last_e2e_inv_inlen == 0U);
                assert(g_comxf_inv_safe_calls == prev_comxf_calls);
                g_force_com_sg_rx_ret = E_OK;

                /* Soft E2E error on TX returns RTE_E_SOFT_TRANSFORMER_ERROR while still transmitting */
                g_force_e2e_tx_ret = E_SAFETY_VALID_REP;
                assert(Rte_Write_Stage2Tx_PpSafeSG_SafeInfo(&in_sf) == RTE_E_SOFT_TRANSFORMER_ERROR);
                assert(g_sg_arr_send_calls == prev_arr_calls + 1);
                g_force_e2e_tx_ret = E_OK;

                /* 3. Out-of-place ComXf + E2EXf + Queued LdCom IF TX/RX + DRE + overflow/no-data */
                MotorInfo_Struct lq_out = { 0U, 0U };
                assert(Rte_Receive_Stage2Rx_RpLdComIf_Payload(&lq_out) == RTE_E_NO_DATA);
                MotorInfo_Struct lq1 = { 100U, 1U }, lq2 = { 200U, 2U }, lq3 = { 300U, 3U };
                assert(Rte_Send_Stage2Tx_PpLdComIf_Payload(&lq1) == RTE_E_OK);
                assert(Rte_Send_Stage2Tx_PpLdComIf_Payload(&lq2) == RTE_E_OK);
                assert(Rte_Send_Stage2Tx_PpLdComIf_Payload(&lq3) == RTE_E_OK); /* Overflows len=2 queue in callback */
                assert(g_dre_ldif == 3);
                assert(Rte_Receive_Stage2Rx_RpLdComIf_Payload(&lq_out) == RTE_E_LOST_DATA && lq_out.Torque == 100U);
                assert(Rte_Receive_Stage2Rx_RpLdComIf_Payload(&lq_out) == RTE_E_OK && lq_out.Torque == 200U);
                assert(Rte_Receive_Stage2Rx_RpLdComIf_Payload(&lq_out) == RTE_E_NO_DATA);

                /* 4. LdCom TP multi-chunk TX/RX + DRE */
                DiagBytes8_Type tp_in = { 1U, 2U, 3U, 4U, 5U, 6U, 7U, 8U };
                DiagBytes8_Type tp_out = { 0U };
                assert(Rte_Read_Stage2Rx_RpLdComTp_Buf(tp_out) == RTE_E_NO_DATA);
                assert(Rte_Write_Stage2Tx_PpLdComTp_Buf(tp_in) == RTE_E_OK);
                assert(g_dre_ldtp == 1);
                assert(Rte_Read_Stage2Rx_RpLdComTp_Buf(tp_out) == RTE_E_OK);
                assert(tp_out[0] == 1U && tp_out[3] == 4U && tp_out[7] == 8U);

                /* Verify TP OVFL check in StartOfReception */
                PduLengthType ovfl_sz = 99U;
                assert(Rte_LdComCbkStartOfReception_LdComIPdu_Tp_Rx(NULL_PTR, 64U, &ovfl_sz) == BUFREQ_E_OVFL && ovfl_sz == 0U);
                return 0;
            }
        """),
        encoding="utf-8",
    )

    exe = tmp_path / "stage2_runtime_bin"
    c_files = [
        str(src / "Rte.c"),
        str(src / "Rte_SystemApplication_OsCore0.c"),
        str(src / "Rte_SystemApplication_OsCore1.c"),
        *swc_files,
        str(driver_c),
    ]
    comp = subprocess.run(
        [
            clang,
            "-std=c99",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-I",
            str(inc),
            "-I",
            str(comp_inc),
            "-I",
            str(stubs),
            *c_files,
            "-o",
            str(exe),
        ],
        capture_output=True,
        text=True,
    )
    assert comp.returncode == 0, f"clang Stage 2 compile failed:\n{comp.stderr}"
    run_proc = subprocess.run([str(exe)], capture_output=True, text=True)
    assert run_proc.returncode == 0, f"Stage 2 runtime binary failed:\n{run_proc.stderr}"
