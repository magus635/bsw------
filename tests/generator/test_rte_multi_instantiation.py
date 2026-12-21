"""Tests for Stage 3 SWC multi-instantiation support (add-rte-multi-instantiation)."""

from pathlib import Path
import shutil
import subprocess
from textwrap import dedent

import pytest

from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator.platform_gen import (
    _rte_partition_sections,
    render_ioc_h,
    render_module_memmap_h,
)
from autosar_configurator.generator.rte import (
    RteModelExtractor,
    RteSchMGenerator,
    RteWorkbenchService,
    SwcCalParamData,
    SwcCalParamModel,
    restore_rte_config,
    snapshot_rte_config,
)
from tests.generator.test_rte_core_api_parity import _write_autosar_stubs
from tests.generator.test_rte_phase2_phase3 import _c, _p, _r, build_phase23_project


def _build_multi_inst_project(
    tmp_path: Path,
    *,
    supports_multi: bool = True,
    concurrent: bool = True,
    heterogeneous_ea: bool = False,
    enforce_ioc: bool = True,
):
    """Build a dual-core AUTOSAR project with multi-instantiated WindowCtrl & MotorDrv plus single-instantiated Monitor."""
    proj, proj_dir, ws = build_phase23_project(tmp_path)
    sys_dir = proj_dir / "system"
    multi_str = "true" if supports_multi else "false"
    conc_str = "true" if concurrent else "false"

    (sys_dir / "MultiSwcs.arxml").write_text(
        dedent(f"""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>MultiTypes</SHORT-NAME><ELEMENTS>
                  <MODE-DECLARATION-GROUP><SHORT-NAME>WinModeGroup</SHORT-NAME>
                    <INITIAL-MODE-REF DEST="MODE-DECLARATION">/MultiTypes/WinModeGroup/WinIdle</INITIAL-MODE-REF>
                    <MODE-DECLARATIONS>
                      <MODE-DECLARATION><SHORT-NAME>WinIdle</SHORT-NAME><VALUE>0</VALUE></MODE-DECLARATION>
                      <MODE-DECLARATION><SHORT-NAME>WinMoving</SHORT-NAME><VALUE>1</VALUE></MODE-DECLARATION>
                      <MODE-DECLARATION><SHORT-NAME>WinFault</SHORT-NAME><VALUE>2</VALUE></MODE-DECLARATION>
                    </MODE-DECLARATIONS>
                  </MODE-DECLARATION-GROUP>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>MultiIfs</SHORT-NAME><ELEMENTS>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_Pos</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Val</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_Cmd8</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Cmd</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_QEvt</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Evt</SHORT-NAME>
                        <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                          <SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>
                        </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <CLIENT-SERVER-INTERFACE><SHORT-NAME>If_MotorDrv</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <OPERATIONS>
                      <CLIENT-SERVER-OPERATION><SHORT-NAME>SetTarget</SHORT-NAME>
                        <ARGUMENTS>
                          <ARGUMENT-DATA-PROTOTYPE><SHORT-NAME>target</SHORT-NAME><DIRECTION>IN</DIRECTION>
                            <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          </ARGUMENT-DATA-PROTOTYPE>
                          <ARGUMENT-DATA-PROTOTYPE><SHORT-NAME>actual</SHORT-NAME><DIRECTION>OUT</DIRECTION>
                            <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          </ARGUMENT-DATA-PROTOTYPE>
                        </ARGUMENTS>
                        <POSSIBLE-ERROR-REFS>
                          <POSSIBLE-ERROR-REF DEST="APPLICATION-ERROR">/MultiIfs/If_MotorDrv/E_BUSY</POSSIBLE-ERROR-REF>
                        </POSSIBLE-ERROR-REFS>
                      </CLIENT-SERVER-OPERATION>
                    </OPERATIONS>
                    <POSSIBLE-ERRORS>
                      <APPLICATION-ERROR><SHORT-NAME>E_BUSY</SHORT-NAME><ERROR-CODE>1</ERROR-CODE></APPLICATION-ERROR>
                    </POSSIBLE-ERRORS>
                  </CLIENT-SERVER-INTERFACE>
                  <MODE-SWITCH-INTERFACE><SHORT-NAME>If_WinMode</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <MODE-GROUP><SHORT-NAME>WinMode</SHORT-NAME>
                      <TYPE-TREF DEST="MODE-DECLARATION-GROUP">/MultiTypes/WinModeGroup</TYPE-TREF>
                    </MODE-GROUP>
                  </MODE-SWITCH-INTERFACE>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>MultiSwcs</SHORT-NAME><ELEMENTS>
                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>MotorDrv</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpSrv</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/MultiIfs/If_MotorDrv</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>MotorDrv_IB</SHORT-NAME>
                      <SUPPORTS-MULTIPLE-INSTANTIATION>{multi_str}</SUPPORTS-MULTIPLE-INSTANTIATION>
                      <AR-TYPED-PER-INSTANCE-MEMORYS>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>DrvState</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>100</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </VARIABLE-DATA-PROTOTYPE>
                      </AR-TYPED-PER-INSTANCE-MEMORYS>
                      <PORT-API-OPTIONS>
                        <PORT-API-OPTION>
                          <PORT-ARG-VALUES>
                            <PORT-DEFINED-ARGUMENT-VALUE>
                              <VALUE-TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</VALUE-TYPE-TREF>
                              <VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>7</VALUE></NUMERICAL-VALUE-SPECIFICATION></VALUE>
                            </PORT-DEFINED-ARGUMENT-VALUE>
                          </PORT-ARG-VALUES>
                          <PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</PORT-REF>
                        </PORT-API-OPTION>
                      </PORT-API-OPTIONS>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_MotorDrv_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/MultiSwcs/MotorDrv/MotorDrv_IB/MotorDrv_Step</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                        <OPERATION-INVOKED-EVENT><SHORT-NAME>Oie_SetTarget</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/MultiSwcs/MotorDrv/MotorDrv_IB/MotorDrv_SetTarget</START-ON-EVENT-REF>
                          <OPERATION-IREF>
                            <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</CONTEXT-P-PORT-REF>
                            <TARGET-PROVIDED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/MultiIfs/If_MotorDrv/SetTarget</TARGET-PROVIDED-OPERATION-REF>
                          </OPERATION-IREF>
                        </OPERATION-INVOKED-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>MotorDrv_Step</SHORT-NAME><SYMBOL>MotorDrv_Step</SYMBOL>
                          <CAN-BE-INVOKED-CONCURRENTLY>{conc_str}</CAN-BE-INVOKED-CONCURRENTLY>
                        </RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>MotorDrv_SetTarget</SHORT-NAME><SYMBOL>MotorDrv_SetTarget</SYMBOL>
                          <CAN-BE-INVOKED-CONCURRENTLY>{conc_str}</CAN-BE-INVOKED-CONCURRENTLY>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>WindowCtrl</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpPosTx</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_Pos</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpQEvt</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_QEvt</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpExtCmd</SHORT-NAME>
                        <REQUIRED-COM-SPECS><NONQUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_Cmd8/Cmd</DATA-ELEMENT-REF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>5</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </NONQUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_Cmd8</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpMotor</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/MultiIfs/If_MotorDrv</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpMode</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/MultiIfs/If_WinMode</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpSysMode</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/MultiIfs/If_WinMode</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>WindowCtrl_IB</SHORT-NAME>
                      <SUPPORTS-MULTIPLE-INSTANTIATION>{multi_str}</SUPPORTS-MULTIPLE-INSTANTIATION>
                      <EXCLUSIVE-AREAS>
                        <EXCLUSIVE-AREA><SHORT-NAME>EA_Uniform</SHORT-NAME></EXCLUSIVE-AREA>
                        <EXCLUSIVE-AREA><SHORT-NAME>EA_Guard</SHORT-NAME></EXCLUSIVE-AREA>
                      </EXCLUSIVE-AREAS>
                      <AR-TYPED-PER-INSTANCE-MEMORYS>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>PosPim</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>10</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </VARIABLE-DATA-PROTOTYPE>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>InfoPim</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                        </VARIABLE-DATA-PROTOTYPE>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>BufPim</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
                        </VARIABLE-DATA-PROTOTYPE>
                      </AR-TYPED-PER-INSTANCE-MEMORYS>
                      <EXPLICIT-INTER-RUNNABLE-VARIABLES>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>ScalarIrv</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>3</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </VARIABLE-DATA-PROTOTYPE>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>StructIrv</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                        </VARIABLE-DATA-PROTOTYPE>
                        <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>ArrayIrv</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
                        </VARIABLE-DATA-PROTOTYPE>
                      </EXPLICIT-INTER-RUNNABLE-VARIABLES>
                      <PER-INSTANCE-PARAMETERS>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>StepSize</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>10</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                      </PER-INSTANCE-PARAMETERS>
                      <SHARED-PARAMETERS>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>MaxLimit</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>100</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                      </SHARED-PARAMETERS>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_WindowCtrl_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/MultiSwcs/WindowCtrl/WindowCtrl_IB/WindowCtrl_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>WindowCtrl_Init</SHORT-NAME><SYMBOL>WindowCtrl_Init</SYMBOL>
                          <CAN-BE-INVOKED-CONCURRENTLY>true</CAN-BE-INVOKED-CONCURRENTLY>
                          <CAN-ENTER-EXCLUSIVE-AREA-REFS>
                            <CAN-ENTER-EXCLUSIVE-AREA-REF DEST="EXCLUSIVE-AREA">/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Uniform</CAN-ENTER-EXCLUSIVE-AREA-REF>
                            <CAN-ENTER-EXCLUSIVE-AREA-REF DEST="EXCLUSIVE-AREA">/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Guard</CAN-ENTER-EXCLUSIVE-AREA-REF>
                          </CAN-ENTER-EXCLUSIVE-AREA-REFS>
                          <WRITTEN-LOCAL-VARIABLES>
                            <VARIABLE-ACCESS><SHORT-NAME>W_Sc</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/ScalarIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_St</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/StructIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_Ar</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/ArrayIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </WRITTEN-LOCAL-VARIABLES>
                        </RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>WindowCtrl_10ms</SHORT-NAME><SYMBOL>WindowCtrl_10ms</SYMBOL>
                          <CAN-BE-INVOKED-CONCURRENTLY>{conc_str}</CAN-BE-INVOKED-CONCURRENTLY>
                          <CAN-ENTER-EXCLUSIVE-AREA-REFS>
                            <CAN-ENTER-EXCLUSIVE-AREA-REF DEST="EXCLUSIVE-AREA">/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Uniform</CAN-ENTER-EXCLUSIVE-AREA-REF>
                            <CAN-ENTER-EXCLUSIVE-AREA-REF DEST="EXCLUSIVE-AREA">/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Guard</CAN-ENTER-EXCLUSIVE-AREA-REF>
                          </CAN-ENTER-EXCLUSIVE-AREA-REFS>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Cmd</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpExtCmd</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_Cmd8/Cmd</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                          <DATA-SEND-POINTS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_Pos</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpPosTx</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_Pos/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_QEvt</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpQEvt</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_QEvt/Evt</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-SEND-POINTS>
                          <MODE-ACCESS-POINTS>
                            <MODE-ACCESS-POINT><SHORT-NAME>MA_Sys</SHORT-NAME><MODE-GROUP-IREF><R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpSysMode</CONTEXT-R-PORT-REF>
                              <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/MultiIfs/If_WinMode/WinMode</TARGET-MODE-GROUP-REF>
                            </R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF></MODE-GROUP-IREF></MODE-ACCESS-POINT>
                          </MODE-ACCESS-POINTS>
                          <MODE-SWITCH-POINTS>
                            <MODE-SWITCH-POINT><SHORT-NAME>MS_Win</SHORT-NAME><MODE-GROUP-IREF><P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                              <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpMode</CONTEXT-P-PORT-REF>
                              <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/MultiIfs/If_WinMode/WinMode</TARGET-MODE-GROUP-REF>
                            </P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF></MODE-GROUP-IREF></MODE-SWITCH-POINT>
                          </MODE-SWITCH-POINTS>
                          <READ-LOCAL-VARIABLES>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Sc</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/ScalarIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_St</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/StructIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Ar</SHORT-NAME><ACCESSED-VARIABLE><LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiSwcs/WindowCtrl/WindowCtrl_IB/ArrayIrv</LOCAL-VARIABLE-REF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </READ-LOCAL-VARIABLES>
                          <SERVER-CALL-POINTS>
                            <SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>Call_Motor</SHORT-NAME>
                              <OPERATION-IREF>
                                <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpMotor</CONTEXT-R-PORT-REF>
                                <TARGET-REQUIRED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/MultiIfs/If_MotorDrv/SetTarget</TARGET-REQUIRED-OPERATION-REF>
                              </OPERATION-IREF>
                            </SYNCHRONOUS-SERVER-CALL-POINT>
                          </SERVER-CALL-POINTS>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Monitor</SHORT-NAME>
                    <PORTS>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpWinFrPos</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_Pos</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpQEvt</SHORT-NAME>
                        <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_QEvt/Evt</DATA-ELEMENT-REF>
                          <QUEUE-LENGTH>4</QUEUE-LENGTH>
                        </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_QEvt</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpWinFrCmd</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/MultiIfs/If_Cmd8</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpMotorFL</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/MultiIfs/If_MotorDrv</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpMotorFR</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/MultiIfs/If_MotorDrv</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpSysMode</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/MultiIfs/If_WinMode</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpFlMode</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/MultiIfs/If_WinMode</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Monitor_IB</SHORT-NAME>
                      <SUPPORTS-MULTIPLE-INSTANTIATION>false</SUPPORTS-MULTIPLE-INSTANTIATION>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Monitor_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/MultiSwcs/Monitor/Monitor_IB/Monitor_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>Monitor_10ms</SHORT-NAME><SYMBOL>Monitor_10ms</SYMBOL>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Pos</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpWinFrPos</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_Pos/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_QE</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpQEvt</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_QEvt/Evt</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                          <DATA-SEND-POINTS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_Cmd</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/Monitor/PpWinFrCmd</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/MultiIfs/If_Cmd8/Cmd</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-SEND-POINTS>
                          <MODE-ACCESS-POINTS>
                            <MODE-ACCESS-POINT><SHORT-NAME>MA_FL</SHORT-NAME><MODE-GROUP-IREF><R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpFlMode</CONTEXT-R-PORT-REF>
                              <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/MultiIfs/If_WinMode/WinMode</TARGET-MODE-GROUP-REF>
                            </R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF></MODE-GROUP-IREF></MODE-ACCESS-POINT>
                          </MODE-ACCESS-POINTS>
                          <MODE-SWITCH-POINTS>
                            <MODE-SWITCH-POINT><SHORT-NAME>MS_Sys</SHORT-NAME><MODE-GROUP-IREF><P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                              <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/Monitor/PpSysMode</CONTEXT-P-PORT-REF>
                              <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/MultiIfs/If_WinMode/WinMode</TARGET-MODE-GROUP-REF>
                            </P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF></MODE-GROUP-IREF></MODE-SWITCH-POINT>
                          </MODE-SWITCH-POINTS>
                          <SERVER-CALL-POINTS>
                            <SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>Call_FL</SHORT-NAME>
                              <OPERATION-IREF>
                                <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpMotorFL</CONTEXT-R-PORT-REF>
                                <TARGET-REQUIRED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/MultiIfs/If_MotorDrv/SetTarget</TARGET-REQUIRED-OPERATION-REF>
                              </OPERATION-IREF>
                            </SYNCHRONOUS-SERVER-CALL-POINT>
                            <SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>Call_FR</SHORT-NAME>
                              <OPERATION-IREF>
                                <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpMotorFR</CONTEXT-R-PORT-REF>
                                <TARGET-REQUIRED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/MultiIfs/If_MotorDrv/SetTarget</TARGET-REQUIRED-OPERATION-REF>
                              </OPERATION-IREF>
                            </SYNCHRONOUS-SERVER-CALL-POINT>
                          </SERVER-CALL-POINTS>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )

    (sys_dir / "MultiComposition.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MultiComp</SHORT-NAME><ELEMENTS>
                <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>MultiRoot</SHORT-NAME>
                  <COMPONENTS>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Window_FL</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/MultiSwcs/WindowCtrl</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Window_FR</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/MultiSwcs/WindowCtrl</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>MotorDrv_FL</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/MultiSwcs/MotorDrv</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>MotorDrv_FR</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/MultiSwcs/MotorDrv</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Monitor</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/MultiSwcs/Monitor</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                  </COMPONENTS>
                  <CONNECTORS>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_FL_QEvt</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpQEvt</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpQEvt</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_FR_PosTx</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FR</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpPosTx</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpWinFrPos</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_Mon_WinFrCmd</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/Monitor/PpWinFrCmd</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FR</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpExtCmd</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_FL_Motor</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/MotorDrv_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpMotor</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_FR_Motor</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/MotorDrv_FR</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FR</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpMotor</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_Mon_MotorFL</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/MotorDrv_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpMotorFL</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_Mon_MotorFR</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/MotorDrv_FR</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/MotorDrv/PpSrv</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpMotorFR</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_SysMode_FL</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/Monitor/PpSysMode</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/RpSysMode</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>C_FL_Mode_Mon</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Window_FL</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/MultiSwcs/WindowCtrl/PpMode</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/MultiComp/MultiRoot/Monitor</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/MultiSwcs/Monitor/RpFlMode</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                  </CONNECTORS>
                </COMPOSITION-SW-COMPONENT-TYPE>
              </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )

    os_cfg = proj.module_managers["Os"].configuration
    _c(os_cfg, "Res_Core0", "/MICROSAR/Os/OsResource")
    _c(os_cfg, "Res_Core1", "/MICROSAR/Os/OsResource")

    rte_cfg = proj.module_managers["Rte"].configuration
    rgen = next(c for c in rte_cfg.containers if c.short_name == "RteGeneration")
    _p(rgen, "RteEnforceIoc", enforce_ioc)

    def _add_inst(name: str, proto_path: str, ev_ref: str, task_name: str, pos: int):
        ic = _c(rte_cfg, f"{name}_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
        _r(
            ic,
            "RteSoftwareComponentInstanceRef",
            proto_path,
            dt="ECUC-FOREIGN-REFERENCE-DEF",
            vdest="SW-COMPONENT-PROTOTYPE",
        )
        mc = _c(ic, f"Map_{name}", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
        _r(mc, "RteEventRef", ev_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
        _r(mc, "RteMappedToTaskRef", f"/ActiveEcuC/Os/{task_name}")
        _p(mc, "RtePositionInTask", pos, "ECUC-INTEGER-PARAM-DEF")
        return ic

    # Both MotorDrv instances mapped to the SAME Core0 task in deterministic order (pos 10, 11)
    _add_inst(
        "MotorDrv_FL",
        "/MultiComp/MultiRoot/MotorDrv_FL",
        "/MultiSwcs/MotorDrv/MotorDrv_IB/Te_MotorDrv_10ms",
        "OsTask_10ms_Core0",
        10,
    )
    _add_inst(
        "MotorDrv_FR",
        "/MultiComp/MultiRoot/MotorDrv_FR",
        "/MultiSwcs/MotorDrv/MotorDrv_IB/Te_MotorDrv_10ms",
        "OsTask_10ms_Core0",
        11,
    )
    # Monitor on Core0
    _add_inst(
        "Monitor",
        "/MultiComp/MultiRoot/Monitor",
        "/MultiSwcs/Monitor/Monitor_IB/Te_Monitor_10ms",
        "OsTask_10ms_Core0",
        12,
    )
    # Window_FL on Core0, Window_FR on Core1 (cross-core multi-instantiation)
    w_fl = _add_inst(
        "Window_FL",
        "/MultiComp/MultiRoot/Window_FL",
        "/MultiSwcs/WindowCtrl/WindowCtrl_IB/Te_WindowCtrl_10ms",
        "OsTask_10ms_Core0",
        13,
    )
    w_fr = _add_inst(
        "Window_FR",
        "/MultiComp/MultiRoot/Window_FR",
        "/MultiSwcs/WindowCtrl/WindowCtrl_IB/Te_WindowCtrl_10ms",
        "OsTask_10ms_Core1",
        5,
    )

    if heterogeneous_ea:
        ea_fl = _c(w_fl, "EA_Guard", "/MICROSAR/Rte/RteSwComponentInstance/RteExclusiveAreaImplementation")
        _r(
            ea_fl,
            "RteExclusiveAreaRef",
            "/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Guard",
            dt="ECUC-FOREIGN-REFERENCE-DEF",
            vdest="EXCLUSIVE-AREA",
        )
        _p(ea_fl, "RteExclusiveAreaImplMechanism", "OS_RESOURCE", "ECUC-ENUMERATION-PARAM-DEF")
        _r(ea_fl, "RteExclusiveAreaOsResourceRef", "/ActiveEcuC/Os/Res_Core0")

        ea_fr = _c(w_fr, "EA_Guard", "/MICROSAR/Rte/RteSwComponentInstance/RteExclusiveAreaImplementation")
        _r(
            ea_fr,
            "RteExclusiveAreaRef",
            "/MultiSwcs/WindowCtrl/WindowCtrl_IB/EA_Guard",
            dt="ECUC-FOREIGN-REFERENCE-DEF",
            vdest="EXCLUSIVE-AREA",
        )
        _p(ea_fr, "RteExclusiveAreaImplMechanism", "OS_RESOURCE", "ECUC-ENUMERATION-PARAM-DEF")
        _r(ea_fr, "RteExclusiveAreaOsResourceRef", "/ActiveEcuC/Os/Res_Core1")

    svc = RteWorkbenchService(proj)
    svc.set_data_mapping("Window_FL", "PpPosTx", "TrqMeas_Tx", direction="TX")
    svc.set_instance_param_value("Window_FL", "StepSize", "15")
    svc.set_instance_param_value("Window_FR", "StepSize", "20")
    svc.sync_ioc_channels_to_os()
    ws.save_project()
    return proj, proj_dir, ws


def test_multi_inst_parsing_extraction_and_diagnostics(tmp_path):
    # 1. Valid multi-instantiation with non-concurrent cross-core runnable warning
    proj, _, _ = _build_multi_inst_project(
        tmp_path / "conc_warn", supports_multi=True, concurrent=False, heterogeneous_ea=True
    )
    model, rep = RteModelExtractor.extract(proj)
    assert rep.ok
    assert any(code == "RTE_MULTI_INST_CONCURRENCY_WARN" for code, _ in rep.swc_input_warnings)
    assert not any(code == "RTE_MULTI_INST_NOT_SUPPORTED" for code, _ in rep.swc_input_warnings)

    win_fl = next(s for s in model.swc_components if s.instance_name == "Window_FL")
    win_fr = next(s for s in model.swc_components if s.instance_name == "Window_FR")
    assert win_fl.is_multi_instantiated is True
    assert win_fr.is_multi_instantiated is True
    assert win_fl.heterogeneous_eas == ["EA_Guard"]
    assert win_fr.heterogeneous_eas == ["EA_Guard"]

    # Per-instance PIM / IRV / CData / Mode variable names are distinct; Shared CData is shared
    assert {p.var_name for p in win_fl.pims} != {p.var_name for p in win_fr.pims}
    assert {i.var_name for i in win_fl.irvs} != {i.var_name for i in win_fr.irvs}
    fl_step = next(c for c in win_fl.cal_params if c.short_name == "StepSize")
    fr_step = next(c for c in win_fr.cal_params if c.short_name == "StepSize")
    fl_max = next(c for c in win_fl.cal_params if c.short_name == "MaxLimit")
    fr_max = next(c for c in win_fr.cal_params if c.short_name == "MaxLimit")
    assert fl_step.var_name == "Rte_Calprm_Window_FL_StepSize" and fl_step.init_value == "15U"
    assert fr_step.var_name == "Rte_Calprm_Window_FR_StepSize" and fr_step.init_value == "20U"
    assert fl_max.var_name == fr_max.var_name == "Rte_Calprm_WindowCtrl_MaxLimit"

    # Server instance handle resolved for both multi-instance client and single-instance client
    fl_call = next(c for c in win_fl.calls if c.operation_name == "SetTarget")
    fr_call = next(c for c in win_fr.calls if c.operation_name == "SetTarget")
    assert fl_call.server_instance_handle == "Rte_Inst_MotorDrv_FL"
    assert fr_call.server_instance_handle == "Rte_Inst_MotorDrv_FR"
    mon = next(s for s in model.swc_components if s.instance_name == "Monitor")
    assert mon.is_multi_instantiated is False
    mon_fl = next(c for c in mon.calls if c.port_name == "RpMotorFL")
    mon_fr = next(c for c in mon.calls if c.port_name == "RpMotorFR")
    assert mon_fl.server_instance_handle == "Rte_Inst_MotorDrv_FL"
    assert mon_fr.server_instance_handle == "Rte_Inst_MotorDrv_FR"

    # Same-task multi-instance calls NOT deduplicated away (MotorDrv_FL & MotorDrv_FR + Window_FL)
    t_core0 = next(t for t in model.task_schedules if t.task_name == "OsTask_10ms_Core0")
    md_calls = [c for c in t_core0.calls if c.symbol == "MotorDrv_Step"]
    assert [c.instance_handle for c in md_calls] == ["Rte_Inst_MotorDrv_FL", "Rte_Inst_MotorDrv_FR"]

    # 2. Multiple instances with SUPPORTS-MULTIPLE-INSTANTIATION = false emits RTE_MULTI_INST_NOT_SUPPORTED
    proj_bad, _, _ = _build_multi_inst_project(tmp_path / "not_supported", supports_multi=False, concurrent=True)
    m_bad, rep_bad = RteModelExtractor.extract(proj_bad)
    assert any(code == "RTE_MULTI_INST_NOT_SUPPORTED" for code, _ in rep_bad.swc_input_warnings)
    wfl_bad = next(s for s in m_bad.swc_components if s.instance_name == "Window_FL")
    assert wfl_bad.is_multi_instantiated is False


def test_multi_inst_workbench_dpa_roundtrip_and_undo(tmp_path):
    proj, proj_dir, _ = _build_multi_inst_project(tmp_path / "wb", supports_multi=True, concurrent=False)
    svc = RteWorkbenchService(proj)

    # 1. list_multi_instance_groups & SwcComponentDetail CData/(self) API strings
    groups = svc.list_multi_instance_groups()
    win_grp = next(g for g in groups if g["swc_type_name"] == "WindowCtrl")
    assert win_grp["active_multi_instantiation"] is True
    assert set(win_grp["instance_names"]) == {"Window_FL", "Window_FR"}
    assert set(win_grp["core_ids"]) == {0, 1}
    assert win_grp["per_instance_params"]["Window_FL"]["StepSize"] == "15"
    assert win_grp["per_instance_params"]["Window_FR"]["StepSize"] == "20"

    detail_fl = svc.get_swc_component_detail("Window_FL")
    assert detail_fl is not None and detail_fl.supports_multiple_instantiation is True
    cdata_row = next(d for d in detail_fl.internal_data if d.short_name == "StepSize")
    assert cdata_row.init_value == "15"
    assert cdata_row.generated_api == "Rte_CData_StepSize(self)"
    pim_row = next(d for d in detail_fl.internal_data if d.short_name == "PosPim")
    assert pim_row.generated_api == "Rte_Pim_PosPim(self)"

    # 2. DataMapping isolation across instances (no bleed from Window_FL COM mapping into Window_FR)
    dm_rows = svc.list_data_mapping_rows()
    dm_fl = next(r for r in dm_rows if r.component_name == "Window_FL" and r.port_name == "PpPosTx")
    dm_fr = next(r for r in dm_rows if r.component_name == "Window_FR" and r.port_name == "PpPosTx")
    assert dm_fl.com_signal_name == "TrqMeas_Tx" and dm_fl.status == "mapped"
    assert dm_fr.com_signal_name == "" and dm_fr.status == "inter_swc"
    svc.clear_data_mapping("Window_FR", "PpPosTx")
    dm_fl_after = next(r for r in svc.list_data_mapping_rows() if r.component_name == "Window_FL" and r.port_name == "PpPosTx")
    assert dm_fl_after.com_signal_name == "TrqMeas_Tx"

    # 3. Diagnostics routing for RTE_MULTI_INST_CONCURRENCY_WARN & RTE_MULTI_INST_NOT_SUPPORTED
    diags = svc.collect_diagnostics()
    c_diag = next(d for d in diags if d.code == "RTE_MULTI_INST_CONCURRENCY_WARN")
    assert c_diag.severity == "warning" and c_diag.workbench_tab == 2

    # 4. Snapshot/restore undo rollback & .dpa v8 save/reload persistence
    snap = svc.capture_snapshot()
    svc.set_instance_param_value("Window_FL", "StepSize", "99")
    assert any(d.init_value == "99" for d in svc.get_swc_component_detail("Window_FL").internal_data if d.short_name == "StepSize")
    svc.restore_snapshot(snap)
    assert any(d.init_value == "15" for d in svc.get_swc_component_detail("Window_FL").internal_data if d.short_name == "StepSize")

    ws_save = WorkspaceManager()
    ws_save.current_project = proj
    ws_save.save_project()
    ws_reload = WorkspaceManager()
    reloaded, _ = ws_reload.load_project(proj_dir / "Phase23Test.dpa")
    rel_params = RteModelExtractor.resolve_effective_instance_params(reloaded)
    assert rel_params[("Window_FL", "StepSize")] == "15"
    assert rel_params[("Window_FR", "StepSize")] == "20"
    RteWorkbenchService(reloaded).clear_instance_param_value("Window_FR", "StepSize")
    assert ("Window_FR", "StepSize") not in RteModelExtractor.resolve_effective_instance_params(reloaded)

    # Check non-supported diagnostic routing
    proj_bad, _, _ = _build_multi_inst_project(tmp_path / "bad_diag", supports_multi=False, concurrent=True)
    bad_diags = RteWorkbenchService(proj_bad).collect_diagnostics()
    ns_diag = next(d for d in bad_diags if d.code == "RTE_MULTI_INST_NOT_SUPPORTED")
    assert ns_diag.severity == "error" and ns_diag.workbench_tab == 0


def test_multi_inst_clang_c99_compile_and_runtime_execution(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not available")

    proj, proj_dir, _ = _build_multi_inst_project(
        tmp_path, supports_multi=True, concurrent=True, heterogeneous_ea=True, enforce_ioc=True
    )
    out = proj_dir / "gen_multi"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected generation errors: {rep.errors}"

    inc = out / "Rte/include"
    comp_inc = inc / "Components"
    src = out / "Rte/src"
    stubs = tmp_path / "stubs"
    rte_mm_host = render_module_memmap_h("Rte", compiler="host", extra_sections=_rte_partition_sections(proj))
    _write_autosar_stubs(stubs, com_signals=("TrqMeas_Tx", "VcuCmd_Rx"), rte_memmap_text=rte_mm_host)
    os_h = (stubs / "Os.h").read_text(encoding="utf-8")
    os_h = os_h.replace(
        "#endif",
        "#define Res_Core0 ((uint8)1U)\n#define Res_Core1 ((uint8)2U)\n#endif",
    )
    (stubs / "Os.h").write_text(os_h, encoding="utf-8")
    (stubs / "ComM_MemMap.h").write_text(render_module_memmap_h("ComM", compiler="host"), encoding="utf-8")

    ioc_text = render_ioc_h(proj)
    assert ioc_text, "Expected Ioc.h to be synthesized for cross-partition Window_FR -> Monitor link"
    (stubs / "Ioc.h").write_text(ioc_text, encoding="utf-8")

    # Separate C99 translation units per SWC type
    win_c = tmp_path / "swc_windowctrl.c"
    win_c.write_text(
        dedent("""\
            #include <assert.h>
            #include "Components/Rte_WindowCtrl.h"

            int g_win_step_calls = 0;

            FUNC(void, WindowCtrl_CODE) WindowCtrl_Init(Rte_Instance self) {
                MotorInfo_Struct st = { (uint16)(Rte_CData_StepSize(self) + 100U), 2U };
                DiagBytes8_Type arr = { (uint8)Rte_CData_StepSize(self), 1U, 2U, 3U, 4U, 5U, 6U, 7U };
                Rte_IrvWrite_WindowCtrl_Init_ScalarIrv(self, (uint16)(Rte_CData_StepSize(self) * 2U));
                Rte_IrvWrite_WindowCtrl_Init_StructIrv(self, &st);
                Rte_IrvWrite_WindowCtrl_Init_ArrayIrv(self, arr);
            }

            FUNC(void, WindowCtrl_CODE) WindowCtrl_10ms(Rte_Instance self) {
                g_win_step_calls++;
                (void)self;
            }

            uint16 wc_get_cdata_step(Rte_Instance self) { return Rte_CData_StepSize(self); }
            uint16 wc_get_cdata_max(Rte_Instance self) { return Rte_CData_MaxLimit(self); }
            uint16 wc_inc_pim_pos(Rte_Instance self, uint16 delta) {
                *Rte_Pim_PosPim(self) = (uint16)(*Rte_Pim_PosPim(self) + delta);
                return *Rte_Pim_PosPim(self);
            }
            void wc_set_struct_arr_pim(Rte_Instance self, uint16 trq, uint8 b0) {
                Rte_Pim_InfoPim(self)->Torque = trq;
                (*Rte_Pim_BufPim(self))[0] = b0;
            }
            uint16 wc_get_struct_pim_trq(Rte_Instance self) { return Rte_Pim_InfoPim(self)->Torque; }
            uint8 wc_get_arr_pim_b0(Rte_Instance self) { return (*Rte_Pim_BufPim(self))[0]; }

            uint16 wc_read_scalar_irv(Rte_Instance self) { return Rte_IrvRead_WindowCtrl_10ms_ScalarIrv(self); }
            MotorInfo_Struct wc_read_struct_irv(Rte_Instance self) { return Rte_IrvRead_WindowCtrl_10ms_StructIrv(self); }
            uint8 wc_read_array_irv_b0(Rte_Instance self) {
                DiagBytes8_Type out = {0};
                Rte_IrvRead_WindowCtrl_10ms_ArrayIrv(self, out);
                return out[0];
            }

            Std_ReturnType wc_write_pos(Rte_Instance self, SigTrq_Type v) { return Rte_Write_PpPosTx_Val(self, v); }
            Std_ReturnType wc_send_qevt(Rte_Instance self, SigTrq_Type v) { return Rte_Send_PpQEvt_Evt(self, v); }
            Std_ReturnType wc_read_cmd(Rte_Instance self, uint8 *out) { return Rte_Read_RpExtCmd_Cmd(self, out); }
            Std_ReturnType wc_call_motor(Rte_Instance self, uint16 target, uint16 *actual) {
                return Rte_Call_RpMotor_SetTarget(self, target, actual);
            }
            Std_ReturnType wc_switch_mode(Rte_Instance self, Rte_ModeType_WinModeGroup m) {
                return Rte_Switch_PpMode_WinMode(self, m);
            }
            Rte_ModeType_WinModeGroup wc_get_sys_mode(Rte_Instance self) {
                return Rte_Mode_RpSysMode_WinMode(self);
            }
            void wc_lock_both_eas(Rte_Instance self) {
                Rte_Enter_EA_Uniform(self);
                Rte_Enter_EA_Guard(self);
                Rte_Exit_EA_Guard(self);
                Rte_Exit_EA_Uniform(self);
            }
        """),
        encoding="utf-8",
    )

    drv_c = tmp_path / "swc_motordrv.c"
    drv_c.write_text(
        dedent("""\
            #include <assert.h>
            #include "Components/Rte_MotorDrv.h"

            const struct Rte_CDS_MotorDrv * g_drv_call_order[8] = { NULL_PTR };
            int g_drv_step_count = 0;

            FUNC(void, MotorDrv_CODE) MotorDrv_Step(Rte_Instance self) {
                if (g_drv_step_count < 8) {
                    g_drv_call_order[g_drv_step_count++] = self;
                }
            }

            FUNC(Std_ReturnType, MotorDrv_CODE) MotorDrv_SetTarget(Rte_Instance self, uint8 parg0, uint16 target, uint16 *actual) {
                assert(parg0 == 7U);
                *Rte_Pim_DrvState(self) = (uint16)(*Rte_Pim_DrvState(self) + target);
                *actual = *Rte_Pim_DrvState(self);
                return RTE_E_OK;
            }

            uint16 drv_get_state(Rte_Instance self) { return *Rte_Pim_DrvState(self); }
        """),
        encoding="utf-8",
    )

    mon_c = tmp_path / "swc_monitor.c"
    mon_c.write_text(
        dedent("""\
            #include "Components/Rte_Monitor.h"

            FUNC(void, Monitor_CODE) Monitor_10ms(void) {}

            Std_ReturnType mon_read_fr_pos(SigTrq_Type *p) { return Rte_Read_RpWinFrPos_Val(p); }
            Std_ReturnType mon_recv_qevt(SigTrq_Type *p) { return Rte_Receive_RpQEvt_Evt(p); }
            Std_ReturnType mon_write_fr_cmd(uint8 cmd) { return Rte_Write_PpWinFrCmd_Cmd(cmd); }
            Std_ReturnType mon_call_fl(uint16 target, uint16 *actual) { return Rte_Call_RpMotorFL_SetTarget(target, actual); }
            Std_ReturnType mon_call_fr(uint16 target, uint16 *actual) { return Rte_Call_RpMotorFR_SetTarget(target, actual); }
            Std_ReturnType mon_switch_sys_mode(Rte_ModeType_WinModeGroup m) { return Rte_Switch_PpSysMode_WinMode(m); }
            Rte_ModeType_WinModeGroup mon_get_fl_mode(void) { return Rte_Mode_RpFlMode_WinMode(); }
        """),
        encoding="utf-8",
    )

    # Also compile unused base template SWC runnables referenced by Task tables from build_phase23_project
    mc_c = tmp_path / "swc_motorctrl.c"
    mc_c.write_text(
        dedent("""\
            #include "Components/Rte_MotorCtrl.h"
            FUNC(void, MotorCtrl_CODE) MotorCtrl_Init(void) {}
            FUNC(void, MotorCtrl_CODE) MotorCtrl_10ms(void) {}
        """),
        encoding="utf-8",
    )
    c1_c = tmp_path / "swc_core1diag.c"
    c1_c.write_text(
        dedent("""\
            #include "Components/Rte_Core1DiagSwc.h"
            FUNC(void, Core1DiagSwc_CODE) Core1Diag_10ms(void) {}
        """),
        encoding="utf-8",
    )

    app_c = tmp_path / "app_main.c"
    app_c.write_text(
        dedent("""\
            #include <assert.h>
            #include <string.h>
            #include "Os.h"
            #include "Com.h"
            #include "Ioc.h"
            #include "Rte.h"
            #include "Rte_Main.h"
            #include "Rte_Type.h"

            /* Generated multi-instance handles (avoid Rte_<Swc>.h double-include with opaque forward decl or via helpers) */
            struct Rte_CDS_WindowCtrl;
            struct Rte_CDS_MotorDrv;
            extern const struct Rte_CDS_WindowCtrl * const Rte_Inst_Window_FL;
            extern const struct Rte_CDS_WindowCtrl * const Rte_Inst_Window_FR;
            extern const struct Rte_CDS_MotorDrv * const Rte_Inst_MotorDrv_FL;
            extern const struct Rte_CDS_MotorDrv * const Rte_Inst_MotorDrv_FR;

            extern void WindowCtrl_Init(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 wc_get_cdata_step(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 wc_get_cdata_max(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 wc_inc_pim_pos(const struct Rte_CDS_WindowCtrl * const self, uint16 delta);
            extern void wc_set_struct_arr_pim(const struct Rte_CDS_WindowCtrl * const self, uint16 trq, uint8 b0);
            extern uint16 wc_get_struct_pim_trq(const struct Rte_CDS_WindowCtrl * const self);
            extern uint8 wc_get_arr_pim_b0(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 wc_read_scalar_irv(const struct Rte_CDS_WindowCtrl * const self);
            extern MotorInfo_Struct wc_read_struct_irv(const struct Rte_CDS_WindowCtrl * const self);
            extern uint8 wc_read_array_irv_b0(const struct Rte_CDS_WindowCtrl * const self);
            extern Std_ReturnType wc_write_pos(const struct Rte_CDS_WindowCtrl * const self, SigTrq_Type v);
            extern Std_ReturnType wc_send_qevt(const struct Rte_CDS_WindowCtrl * const self, SigTrq_Type v);
            extern Std_ReturnType wc_read_cmd(const struct Rte_CDS_WindowCtrl * const self, uint8 *out);
            extern Std_ReturnType wc_call_motor(const struct Rte_CDS_WindowCtrl * const self, uint16 target, uint16 *actual);
            extern Std_ReturnType wc_switch_mode(const struct Rte_CDS_WindowCtrl * const self, uint8 m);
            extern uint8 wc_get_sys_mode(const struct Rte_CDS_WindowCtrl * const self);
            extern void wc_lock_both_eas(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 drv_get_state(const struct Rte_CDS_MotorDrv * const self);

            extern Std_ReturnType mon_read_fr_pos(SigTrq_Type *p);
            extern Std_ReturnType mon_recv_qevt(SigTrq_Type *p);
            extern Std_ReturnType mon_write_fr_cmd(uint8 cmd);
            extern Std_ReturnType mon_call_fl(uint16 target, uint16 *actual);
            extern Std_ReturnType mon_call_fr(uint16 target, uint16 *actual);
            extern Std_ReturnType mon_switch_sys_mode(uint8 m);
            extern uint8 mon_get_fl_mode(void);

            extern const struct Rte_CDS_MotorDrv * g_drv_call_order[8];
            extern int g_drv_step_count;
            extern int g_win_step_calls;

            extern void OsTaskFn_OsTask_10ms_Core0(void);
            extern void OsTaskFn_OsTask_10ms_Core1(void);

            /* OS & driver runtime stubs */
            static uint32 g_core_id = 0U;
            static int g_irq_all = 0;
            static int g_res_calls[4] = {0};
            static uint8 g_last_res = 0U;
            static int g_com_tx_count = 0;
            static SigTrq_Type g_com_tx_val = 0U;
            static SigTrq_Type g_ioc_fr_pos = 0U;
            static FsmState_Type g_ioc_fsm = 0U;
            static uint8 g_ioc_fr_cmd = 0U;

            uint32 GetCoreID(void) { return g_core_id; }
            void SuspendAllInterrupts(void) { g_irq_all++; }
            void ResumeAllInterrupts(void) { g_irq_all--; }
            void SuspendOSInterrupts(void) {}
            void ResumeOSInterrupts(void) {}
            void DisableAllInterrupts(void) {}
            void EnableAllInterrupts(void) {}
            Std_ReturnType ActivateTask(TaskType t) { (void)t; return E_OK; }
            Std_ReturnType SetEvent(TaskType t, EventMaskType m) { (void)t; (void)m; return E_OK; }
            Std_ReturnType WaitEvent(EventMaskType m) { (void)m; return E_OK; }
            Std_ReturnType GetEvent(TaskType t, EventMaskType *m) { (void)t; *m = 0U; return E_OK; }
            Std_ReturnType ClearEvent(EventMaskType m) { (void)m; return E_OK; }
            Std_ReturnType TerminateTask(void) { return E_OK; }
            Std_ReturnType SetRelAlarm(AlarmType a, TickType i, TickType c) { (void)a; (void)i; (void)c; return E_OK; }
            Std_ReturnType CancelAlarm(AlarmType a) { (void)a; return E_OK; }
            Std_ReturnType StartScheduleTableRel(uint32 s, TickType o) { (void)s; (void)o; return E_OK; }
            Std_ReturnType StopScheduleTable(uint32 s) { (void)s; return E_OK; }
            void GetResource(uint8 res) { g_last_res = res; if (res < 4U) { g_res_calls[res]++; } }
            void ReleaseResource(uint8 res) { (void)res; }
            void GetSpinlock(uint8 lock) { (void)lock; }
            void ReleaseSpinlock(uint8 lock) { (void)lock; }
            Std_ReturnType Com_SendSignal(Com_SignalIdType s, const void *d) {
                (void)s;
                g_com_tx_count++;
                g_com_tx_val = *(const SigTrq_Type *)d;
                return E_OK;
            }
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType s, void *d) { (void)s; memset(d, 0, 2U); return E_OK; }
            FUNC(Std_ReturnType, RTE_CODE) ComM_RequestComMode(uint8 p, uint8 m) { (void)p; (void)m; return RTE_E_OK; }
            Std_ReturnType IocWrite_Rte_Ioc_Monitor_RpWinFrPos_Val(SigTrq_Type data) {
                g_ioc_fr_pos = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Monitor_RpWinFrPos_Val(SigTrq_Type *data) {
                *data = g_ioc_fr_pos;
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Core1DiagSwc_RpInterFsm_State(FsmState_Type data) {
                g_ioc_fsm = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Core1DiagSwc_RpInterFsm_State(FsmState_Type *data) {
                *data = g_ioc_fsm;
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Window_FR_RpExtCmd_Cmd(uint8 data) {
                g_ioc_fr_cmd = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Window_FR_RpExtCmd_Cmd(uint8 *data) {
                *data = g_ioc_fr_cmd;
                return IOC_E_OK;
            }

            int main(void) {
                g_core_id = 0U;
                Rte_InitMemory();
                g_core_id = 1U;
                Rte_InitMemory();
                g_core_id = 0U;

                /* 1. Per-instance & shared Rte_CData calibration values */
                assert(wc_get_cdata_step(Rte_Inst_Window_FL) == 15U);
                assert(wc_get_cdata_step(Rte_Inst_Window_FR) == 20U);
                assert(wc_get_cdata_max(Rte_Inst_Window_FL) == 100U);
                assert(wc_get_cdata_max(Rte_Inst_Window_FR) == 100U);

                /* 2. Per-instance PIM isolation (scalar, struct, array) */
                assert(wc_inc_pim_pos(Rte_Inst_Window_FL, 5U) == 15U);
                assert(wc_inc_pim_pos(Rte_Inst_Window_FR, 40U) == 50U);
                assert(wc_inc_pim_pos(Rte_Inst_Window_FL, 1U) == 16U);
                wc_set_struct_arr_pim(Rte_Inst_Window_FL, 777U, 0xAAU);
                wc_set_struct_arr_pim(Rte_Inst_Window_FR, 888U, 0x55U);
                assert(wc_get_struct_pim_trq(Rte_Inst_Window_FL) == 777U);
                assert(wc_get_struct_pim_trq(Rte_Inst_Window_FR) == 888U);
                assert(wc_get_arr_pim_b0(Rte_Inst_Window_FL) == 0xAAU);
                assert(wc_get_arr_pim_b0(Rte_Inst_Window_FR) == 0x55U);

                /* 3. Per-instance IRV isolation (scalar, struct, array via Rte_Irv*(self)) */
                WindowCtrl_Init(Rte_Inst_Window_FL);
                WindowCtrl_Init(Rte_Inst_Window_FR);
                assert(wc_read_scalar_irv(Rte_Inst_Window_FL) == 30U);
                assert(wc_read_scalar_irv(Rte_Inst_Window_FR) == 40U);
                assert(wc_read_struct_irv(Rte_Inst_Window_FL).Torque == 115U);
                assert(wc_read_struct_irv(Rte_Inst_Window_FR).Torque == 120U);
                assert(wc_read_array_irv_b0(Rte_Inst_Window_FL) == 15U);
                assert(wc_read_array_irv_b0(Rte_Inst_Window_FR) == 20U);

                /* 4. Heterogeneous S/R TX/RX per instance (COM vs IOC, Queued vs Unconnected, Unconnected vs INTER_SWC) */
                assert(wc_write_pos(Rte_Inst_Window_FL, 456U) == RTE_E_OK);
                assert(g_com_tx_count == 1 && g_com_tx_val == 456U);
                assert(wc_write_pos(Rte_Inst_Window_FR, 789U) == RTE_E_OK);
                SigTrq_Type fr_pos = 0U;
                assert(mon_read_fr_pos(&fr_pos) == RTE_E_OK && fr_pos == 789U);

                assert(wc_send_qevt(Rte_Inst_Window_FL, 333U) == RTE_E_OK);
                assert(wc_send_qevt(Rte_Inst_Window_FR, 999U) == RTE_E_OK); /* UNCONNECTED TX */
                SigTrq_Type qe = 0U;
                assert(mon_recv_qevt(&qe) == RTE_E_OK && qe == 333U);
                assert(mon_recv_qevt(&qe) == RTE_E_NO_DATA);

                uint8 cmd_fl = 0U, cmd_fr = 0U;
                assert(wc_read_cmd(Rte_Inst_Window_FL, &cmd_fl) == RTE_E_UNCONNECTED && cmd_fl == 5U);
                assert(mon_write_fr_cmd(99U) == RTE_E_OK);
                assert(wc_read_cmd(Rte_Inst_Window_FR, &cmd_fr) == RTE_E_OK && cmd_fr == 99U);

                /* 5. Multi-instance C/S server called by multi-inst WindowCtrl AND single-inst Monitor */
                uint16 actual = 0U;
                assert(wc_call_motor(Rte_Inst_Window_FL, 25U, &actual) == RTE_E_OK && actual == 125U);
                assert(wc_call_motor(Rte_Inst_Window_FR, 50U, &actual) == RTE_E_OK && actual == 150U);
                assert(drv_get_state(Rte_Inst_MotorDrv_FL) == 125U);
                assert(drv_get_state(Rte_Inst_MotorDrv_FR) == 150U);
                assert(mon_call_fl(5U, &actual) == RTE_E_OK && actual == 130U);
                assert(mon_call_fr(10U, &actual) == RTE_E_OK && actual == 160U);

                /* 6. ModeSwitch / ModeAccess per instance */
                assert(wc_switch_mode(Rte_Inst_Window_FL, 1U) == RTE_E_OK);
                assert(mon_get_fl_mode() == 1U);
                assert(wc_switch_mode(Rte_Inst_Window_FR, 2U) == RTE_E_OK); /* Unconnected stub -> no bleed */
                assert(mon_get_fl_mode() == 1U);
                assert(mon_switch_sys_mode(2U) == RTE_E_OK);
                assert(wc_get_sys_mode(Rte_Inst_Window_FL) == 2U);
                assert(wc_get_sys_mode(Rte_Inst_Window_FR) == 0U); /* Unconnected init mode */

                /* 7. Uniform (ALL_INTERRUPT_BLOCKING) & Heterogeneous (Res_Core0 vs Res_Core1) ExclusiveAreas */
                g_irq_all = 0;
                wc_lock_both_eas(Rte_Inst_Window_FL);
                assert(g_res_calls[Res_Core0] == 1 && g_res_calls[Res_Core1] == 0 && g_irq_all == 0);
                wc_lock_both_eas(Rte_Inst_Window_FR);
                assert(g_res_calls[Res_Core0] == 1 && g_res_calls[Res_Core1] == 1 && g_irq_all == 0);

                /* 8. Task dispatch calls every instance handle in order */
                g_core_id = 0U;
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 1U;
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 0U;
                OsTaskFn_OsTask_10ms_Core0();
                assert(g_drv_step_count == 2);
                assert(g_drv_call_order[0] == Rte_Inst_MotorDrv_FL);
                assert(g_drv_call_order[1] == Rte_Inst_MotorDrv_FR);
                assert(g_win_step_calls == 1);
                OsTaskFn_OsTask_10ms_Core1();
                assert(g_win_step_calls == 2);

                return 0;
            }
        """),
        encoding="utf-8",
    )

    c_files = [
        str(src / "Rte.c"),
        str(src / "Rte_SystemApplication_OsCore0.c"),
        str(src / "Rte_SystemApplication_OsCore1.c"),
        str(win_c),
        str(drv_c),
        str(mon_c),
        str(mc_c),
        str(c1_c),
        str(app_c),
    ]
    inc_flags = ["-I", str(inc), "-I", str(comp_inc), "-I", str(stubs)]

    res_syn = subprocess.run(
        [clang, "-fsyntax-only", "-std=c99", "-Wall", "-Wextra", "-Werror", *inc_flags, *c_files],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res_syn.returncode == 0, f"clang syntax check failed:\n{res_syn.stderr}"

    exe_path = tmp_path / "rte_multi_inst_runner"
    res_build = subprocess.run(
        [clang, "-std=c99", "-Wall", "-Wextra", "-Werror", *inc_flags, *c_files, "-o", str(exe_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res_build.returncode == 0, f"clang link failed:\n{res_build.stderr}"

    res_run = subprocess.run([str(exe_path)], capture_output=True, text=True, check=False)
    assert res_run.returncode == 0, f"runtime execution failed:\n{res_run.stderr}"
