"""Tests for Stage 4 Post-Build Selectable (PB-S) RTE support (add-rte-postbuild-selectable)."""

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
    PostBuildCriterionData,
    PostBuildCriterionValueSetData,
    PredefinedVariantData,
    RteModelExtractor,
    RtePbVariantModel,
    RteSchMGenerator,
    RteWorkbenchService,
    SwcSystemIndex,
    render_rte_pbcfg_c,
    render_rte_pbcfg_h,
)
from tests.generator.test_rte_core_api_parity import _write_autosar_stubs
from tests.generator.test_rte_phase2_phase3 import _c, _mr, _p, _r, build_phase23_project


def _write_pb_arxml_fixture(sys_dir: Path, *, use_var_names: bool = False) -> None:
    """Write PB-S criteria, value sets, predefined variants, SWCs, and conditional mappings/connectors."""
    pv_low_name = "Variant_Low" if use_var_names else "PV_Low"
    pv_high_name = "Variant_High" if use_var_names else "PV_High"
    (sys_dir / "System_PB.arxml").write_text(
        dedent(f"""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>PbVariants</SHORT-NAME><ELEMENTS>
                  <POST-BUILD-VARIANT-CRITERION><SHORT-NAME>Crit_Trim</SHORT-NAME></POST-BUILD-VARIANT-CRITERION>
                  <POST-BUILD-VARIANT-CRITERION><SHORT-NAME>Crit_Feature</SHORT-NAME></POST-BUILD-VARIANT-CRITERION>

                  <POST-BUILD-VARIANT-CRITERION-VALUE-SET><SHORT-NAME>VS_Base</SHORT-NAME>
                    <POST-BUILD-VARIANT-CRITERION-VALUES>
                      <POST-BUILD-VARIANT-CRITERION-VALUE>
                        <VARIANT-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</VARIANT-CRITERION-REF>
                        <VALUE>0</VALUE>
                      </POST-BUILD-VARIANT-CRITERION-VALUE>
                    </POST-BUILD-VARIANT-CRITERION-VALUES>
                  </POST-BUILD-VARIANT-CRITERION-VALUE-SET>

                  <POST-BUILD-VARIANT-CRITERION-VALUE-SET><SHORT-NAME>VS_Low</SHORT-NAME>
                    <POST-BUILD-VARIANT-CRITERION-VALUES>
                      <POST-BUILD-VARIANT-CRITERION-VALUE>
                        <VARIANT-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</VARIANT-CRITERION-REF>
                        <VALUE>0</VALUE>
                      </POST-BUILD-VARIANT-CRITERION-VALUE>
                    </POST-BUILD-VARIANT-CRITERION-VALUES>
                  </POST-BUILD-VARIANT-CRITERION-VALUE-SET>

                  <POST-BUILD-VARIANT-CRITERION-VALUE-SET><SHORT-NAME>VS_High</SHORT-NAME>
                    <POST-BUILD-VARIANT-CRITERION-VALUES>
                      <POST-BUILD-VARIANT-CRITERION-VALUE>
                        <VARIANT-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</VARIANT-CRITERION-REF>
                        <VALUE>1</VALUE>
                      </POST-BUILD-VARIANT-CRITERION-VALUE>
                      <POST-BUILD-VARIANT-CRITERION-VALUE>
                        <VARIANT-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</VARIANT-CRITERION-REF>
                        <VALUE>1</VALUE>
                      </POST-BUILD-VARIANT-CRITERION-VALUE>
                    </POST-BUILD-VARIANT-CRITERION-VALUES>
                  </POST-BUILD-VARIANT-CRITERION-VALUE-SET>

                  <PREDEFINED-VARIANT><SHORT-NAME>PV_Base</SHORT-NAME>
                    <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                      <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF DEST="POST-BUILD-VARIANT-CRITERION-VALUE-SET">/PbVariants/VS_Base</POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF>
                    </POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                  </PREDEFINED-VARIANT>

                  <PREDEFINED-VARIANT><SHORT-NAME>{pv_low_name}</SHORT-NAME>
                    <INCLUDED-VARIANT-REFS>
                      <INCLUDED-VARIANT-REF DEST="PREDEFINED-VARIANT">/PbVariants/PV_Base</INCLUDED-VARIANT-REF>
                    </INCLUDED-VARIANT-REFS>
                    <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                      <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF DEST="POST-BUILD-VARIANT-CRITERION-VALUE-SET">/PbVariants/VS_Low</POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF>
                    </POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                  </PREDEFINED-VARIANT>

                  <PREDEFINED-VARIANT><SHORT-NAME>{pv_high_name}</SHORT-NAME>
                    <INCLUDED-VARIANT-REFS>
                      <INCLUDED-VARIANT-REF DEST="PREDEFINED-VARIANT">/PbVariants/PV_Base</INCLUDED-VARIANT-REF>
                    </INCLUDED-VARIANT-REFS>
                    <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                      <POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF DEST="POST-BUILD-VARIANT-CRITERION-VALUE-SET">/PbVariants/VS_High</POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF>
                    </POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS>
                  </PREDEFINED-VARIANT>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>PbIfs</SHORT-NAME><ELEMENTS>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_PbU16</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Val</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <CLIENT-SERVER-INTERFACE><SHORT-NAME>If_PbSrv</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
                    <OPERATIONS>
                      <CLIENT-SERVER-OPERATION><SHORT-NAME>Calc</SHORT-NAME>
                        <ARGUMENTS>
                          <ARGUMENT-DATA-PROTOTYPE><SHORT-NAME>inVal</SHORT-NAME><DIRECTION>IN</DIRECTION>
                            <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          </ARGUMENT-DATA-PROTOTYPE>
                          <ARGUMENT-DATA-PROTOTYPE><SHORT-NAME>outVal</SHORT-NAME><DIRECTION>OUT</DIRECTION>
                            <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          </ARGUMENT-DATA-PROTOTYPE>
                        </ARGUMENTS>
                        <POSSIBLE-ERROR-REFS>
                          <POSSIBLE-ERROR-REF DEST="APPLICATION-ERROR">/PbIfs/If_PbSrv/E_FAIL</POSSIBLE-ERROR-REF>
                        </POSSIBLE-ERROR-REFS>
                      </CLIENT-SERVER-OPERATION>
                    </OPERATIONS>
                    <POSSIBLE-ERRORS>
                      <APPLICATION-ERROR><SHORT-NAME>E_FAIL</SHORT-NAME><ERROR-CODE>1</ERROR-CODE></APPLICATION-ERROR>
                    </POSSIBLE-ERRORS>
                  </CLIENT-SERVER-INTERFACE>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>PbSwcs</SHORT-NAME><ELEMENTS>
                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>ServerA</SHORT-NAME>
                    <PORTS><P-PORT-PROTOTYPE><SHORT-NAME>PpSrv</SHORT-NAME>
                      <PROVIDED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/PbIfs/If_PbSrv</PROVIDED-INTERFACE-TREF>
                    </P-PORT-PROTOTYPE></PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>ServerA_IB</SHORT-NAME>
                      <EVENTS>
                        <OPERATION-INVOKED-EVENT><SHORT-NAME>Oie_ServerA_Calc</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/ServerA/ServerA_IB/ServerA_Calc</START-ON-EVENT-REF>
                          <OPERATION-IREF>
                            <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/ServerA/PpSrv</CONTEXT-P-PORT-REF>
                            <TARGET-PROVIDED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/PbIfs/If_PbSrv/Calc</TARGET-PROVIDED-OPERATION-REF>
                          </OPERATION-IREF>
                        </OPERATION-INVOKED-EVENT>
                      </EVENTS>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>ServerA_Calc</SHORT-NAME><SYMBOL>ServerA_Calc</SYMBOL></RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>ServerB</SHORT-NAME>
                    <PORTS><P-PORT-PROTOTYPE><SHORT-NAME>PpSrv</SHORT-NAME>
                      <PROVIDED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/PbIfs/If_PbSrv</PROVIDED-INTERFACE-TREF>
                    </P-PORT-PROTOTYPE></PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>ServerB_IB</SHORT-NAME>
                      <EVENTS>
                        <OPERATION-INVOKED-EVENT><SHORT-NAME>Oie_ServerB_Calc</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/ServerB/ServerB_IB/ServerB_Calc</START-ON-EVENT-REF>
                          <OPERATION-IREF>
                            <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/ServerB/PpSrv</CONTEXT-P-PORT-REF>
                            <TARGET-PROVIDED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/PbIfs/If_PbSrv/Calc</TARGET-PROVIDED-OPERATION-REF>
                          </OPERATION-IREF>
                        </OPERATION-INVOKED-EVENT>
                      </EVENTS>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>ServerB_Calc</SHORT-NAME><SYMBOL>ServerB_Calc</SYMBOL></RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>CtrlSwc</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpTx</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PbIfs/If_PbU16</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpRx</SHORT-NAME>
                        <REQUIRED-COM-SPECS><NONQUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</DATA-ELEMENT-REF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>77</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </NONQUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PbIfs/If_PbU16</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpSrv</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/PbIfs/If_PbSrv</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>CtrlSwc_IB</SHORT-NAME>
                      <PER-INSTANCE-PARAMETERS>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>Threshold</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          <INIT-VALUE>
                            <VARIATION-POINT><SHORT-LABEL>VP_ThLow</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                              <POST-BUILD-VARIANT-CONDITION>
                                <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                                <VALUE>0</VALUE>
                              </POST-BUILD-VARIANT-CONDITION>
                            </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                            <NUMERICAL-VALUE-SPECIFICATION><VALUE>10</VALUE></NUMERICAL-VALUE-SPECIFICATION>
                          </INIT-VALUE>
                          <INIT-VALUE>
                            <VARIATION-POINT><SHORT-LABEL>VP_ThHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                              <POST-BUILD-VARIANT-CONDITION>
                                <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                                <VALUE>1</VALUE>
                              </POST-BUILD-VARIANT-CONDITION>
                            </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                            <NUMERICAL-VALUE-SPECIFICATION><VALUE>50</VALUE></NUMERICAL-VALUE-SPECIFICATION>
                          </INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>HighTrimOnly</SHORT-NAME>
                          <VARIATION-POINT><SHORT-LABEL>VP_ParamOnlyHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                            <POST-BUILD-VARIANT-CONDITION>
                              <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</MATCHING-CRITERION-REF>
                              <VALUE>1</VALUE>
                            </POST-BUILD-VARIANT-CONDITION>
                          </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>333</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                      </PER-INSTANCE-PARAMETERS>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_CtrlSwc_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/CtrlSwc/CtrlSwc_IB/CtrlSwc_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                        <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_CtrlSwc_Rx</SHORT-NAME>
                          <VARIATION-POINT><SHORT-LABEL>VP_DreHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                            <POST-BUILD-VARIANT-CONDITION>
                              <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</MATCHING-CRITERION-REF>
                              <VALUE>1</VALUE>
                            </POST-BUILD-VARIANT-CONDITION>
                          </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/CtrlSwc/CtrlSwc_IB/CtrlSwc_OnRx</START-ON-EVENT-REF>
                          <DATA-IREF>
                            <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpRx</CONTEXT-R-PORT-REF>
                            <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-ELEMENT-REF>
                          </DATA-IREF>
                        </DATA-RECEIVED-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>CtrlSwc_10ms</SHORT-NAME><SYMBOL>CtrlSwc_10ms</SYMBOL>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Rx</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpRx</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                          <DATA-SEND-POINTS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_Tx</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/PpTx</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-SEND-POINTS>
                          <SERVER-CALL-POINTS>
                            <SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>Call_Srv</SHORT-NAME>
                              <OPERATION-IREF>
                                <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpSrv</CONTEXT-R-PORT-REF>
                                <TARGET-REQUIRED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/PbIfs/If_PbSrv/Calc</TARGET-REQUIRED-OPERATION-REF>
                              </OPERATION-IREF>
                            </SYNCHRONOUS-SERVER-CALL-POINT>
                          </SERVER-CALL-POINTS>
                        </RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>CtrlSwc_OnRx</SHORT-NAME><SYMBOL>CtrlSwc_OnRx</SYMBOL></RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>WindowCtrl</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpWinTx</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PbIfs/If_PbU16</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>WindowCtrl_IB</SHORT-NAME>
                      <SUPPORTS-MULTIPLE-INSTANTIATION>true</SUPPORTS-MULTIPLE-INSTANTIATION>
                      <PER-INSTANCE-PARAMETERS>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>Gain</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>5</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                      </PER-INSTANCE-PARAMETERS>
                      <SHARED-PARAMETERS>
                        <PARAMETER-DATA-PROTOTYPE><SHORT-NAME>MaxLimit</SHORT-NAME>
                          <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                          <INIT-VALUE>
                            <VARIATION-POINT><SHORT-LABEL>VP_MaxLow</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                              <POST-BUILD-VARIANT-CONDITION>
                                <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                                <VALUE>0</VALUE>
                              </POST-BUILD-VARIANT-CONDITION>
                            </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                            <NUMERICAL-VALUE-SPECIFICATION><VALUE>100</VALUE></NUMERICAL-VALUE-SPECIFICATION>
                          </INIT-VALUE>
                          <INIT-VALUE>
                            <VARIATION-POINT><SHORT-LABEL>VP_MaxHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                              <POST-BUILD-VARIANT-CONDITION>
                                <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                                <VALUE>1</VALUE>
                              </POST-BUILD-VARIANT-CONDITION>
                            </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                            <NUMERICAL-VALUE-SPECIFICATION><VALUE>200</VALUE></NUMERICAL-VALUE-SPECIFICATION>
                          </INIT-VALUE>
                        </PARAMETER-DATA-PROTOTYPE>
                      </SHARED-PARAMETERS>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_WindowCtrl_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/WindowCtrl/WindowCtrl_IB/WindowCtrl_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>WindowCtrl_10ms</SHORT-NAME><SYMBOL>WindowCtrl_10ms</SYMBOL>
                          <DATA-SEND-POINTS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_WinTx</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/WindowCtrl/PpWinTx</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-SEND-POINTS>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>HighOnlySwc</SHORT-NAME>
                    <PORTS>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpWinFromFL</SHORT-NAME>
                        <REQUIRED-COM-SPECS><NONQUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</DATA-ELEMENT-REF>
                          <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>0</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                        </NONQUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PbIfs/If_PbU16</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>HighOnlySwc_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_HighOnly_10ms</SHORT-NAME>
                          <VARIATION-POINT><SHORT-LABEL>VP_TeHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                            <POST-BUILD-VARIANT-CONDITION>
                              <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</MATCHING-CRITERION-REF>
                              <VALUE>1</VALUE>
                            </POST-BUILD-VARIANT-CONDITION>
                          </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/PbSwcs/HighOnlySwc/HighOnlySwc_IB/HighOnlySwc_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>HighOnlySwc_10ms</SHORT-NAME><SYMBOL>HighOnlySwc_10ms</SYMBOL>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_WinFL</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/HighOnlySwc/RpWinFromFL</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>PbSignals</SHORT-NAME><ELEMENTS>
                  <SYSTEM-SIGNAL><SHORT-NAME>SysSig_OutLow</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>SysSig_OutHigh</SHORT-NAME></SYSTEM-SIGNAL>
                  <SYSTEM-SIGNAL><SHORT-NAME>SysSig_RxHigh</SHORT-NAME></SYSTEM-SIGNAL>
                </ELEMENTS></AR-PACKAGE>

                <AR-PACKAGE><SHORT-NAME>PbComp</SHORT-NAME><ELEMENTS>
                  <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>PbRoot</SHORT-NAME>
                    <COMPONENTS>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>CtrlSwc</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/CtrlSwc</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>ServerA</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/ServerA</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>ServerB</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/ServerB</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Window_FL</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/WindowCtrl</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Window_FR</SHORT-NAME>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/WindowCtrl</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>HighOnlySwc</SHORT-NAME>
                        <VARIATION-POINT><SHORT-LABEL>VP_CompHighOnly</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Feature</MATCHING-CRITERION-REF>
                            <VALUE>1</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/PbSwcs/HighOnlySwc</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                    </COMPONENTS>
                    <CONNECTORS>
                      <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Ctrl_SrvA</SHORT-NAME>
                        <VARIATION-POINT><SHORT-LABEL>VP_SrvLow</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                            <VALUE>0</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/ServerA</CONTEXT-COMPONENT-REF>
                          <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/ServerA/PpSrv</TARGET-P-PORT-REF>
                        </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                        <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/CtrlSwc</CONTEXT-COMPONENT-REF>
                          <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpSrv</TARGET-R-PORT-REF>
                        </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                      </ASSEMBLY-SW-CONNECTOR>
                      <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Ctrl_SrvB</SHORT-NAME>
                        <VARIATION-POINT><SHORT-LABEL>VP_SrvHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                            <VALUE>1</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/ServerB</CONTEXT-COMPONENT-REF>
                          <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/ServerB/PpSrv</TARGET-P-PORT-REF>
                        </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                        <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/CtrlSwc</CONTEXT-COMPONENT-REF>
                          <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpSrv</TARGET-R-PORT-REF>
                        </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                      </ASSEMBLY-SW-CONNECTOR>
                      <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_WinFL_HighOnly</SHORT-NAME>
                        <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/Window_FL</CONTEXT-COMPONENT-REF>
                          <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/WindowCtrl/PpWinTx</TARGET-P-PORT-REF>
                        </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                        <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/HighOnlySwc</CONTEXT-COMPONENT-REF>
                          <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/HighOnlySwc/RpWinFromFL</TARGET-R-PORT-REF>
                        </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                      </ASSEMBLY-SW-CONNECTOR>
                    </CONNECTORS>
                  </COMPOSITION-SW-COMPONENT-TYPE>

                  <SYSTEM><SHORT-NAME>PbSystem</SHORT-NAME><MAPPINGS><SYSTEM-MAPPING><SHORT-NAME>PbMappings</SHORT-NAME>
                    <DATA-MAPPINGS>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                        <VARIATION-POINT><SHORT-LABEL>VP_MapLow</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                            <VALUE>0</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/CtrlSwc</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/PpTx</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/PbSignals/SysSig_OutLow</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                        <VARIATION-POINT><SHORT-LABEL>VP_MapHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                            <VALUE>1</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/CtrlSwc</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/PpTx</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/PbSignals/SysSig_OutHigh</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                      <SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                        <VARIATION-POINT><SHORT-LABEL>VP_MapRxHigh</SHORT-LABEL><POST-BUILD-VARIANT-CONDITIONS>
                          <POST-BUILD-VARIANT-CONDITION>
                            <MATCHING-CRITERION-REF DEST="POST-BUILD-VARIANT-CRITERION">/PbVariants/Crit_Trim</MATCHING-CRITERION-REF>
                            <VALUE>1</VALUE>
                          </POST-BUILD-VARIANT-CONDITION>
                        </POST-BUILD-VARIANT-CONDITIONS></VARIATION-POINT>
                        <DATA-ELEMENT-IREF>
                          <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/PbComp/PbRoot/CtrlSwc</CONTEXT-COMPONENT-REF>
                          <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/PbSwcs/CtrlSwc/RpRx</CONTEXT-PORT-REF>
                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PbIfs/If_PbU16/Val</TARGET-DATA-PROTOTYPE-REF>
                        </DATA-ELEMENT-IREF>
                        <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/PbSignals/SysSig_RxHigh</SYSTEM-SIGNAL-REF>
                      </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                    </DATA-MAPPINGS>
                  </SYSTEM-MAPPING></MAPPINGS></SYSTEM>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )


def _wire_pb_ecuc(proj):
    """Wire Com signals, Os extended task, and Rte SWC instances for the PB-S fixture."""
    com_cfg = proj.module_managers["Com"].configuration
    com_cc = next(c for c in com_cfg.containers if c.short_name == "ComConfig")
    for sig_name, sys_sig_path in (
        ("SigLow", "/PbSignals/SysSig_OutLow"),
        ("SigHigh", "/PbSignals/SysSig_OutHigh"),
        ("SigRxHigh", "/PbSignals/SysSig_RxHigh"),
    ):
        sc = _c(com_cc, sig_name, "/MICROSAR/Com/ComConfig/ComSignal")
        _r(
            sc,
            "ComSystemTemplateSystemSignalRef",
            sys_sig_path,
            dt="ECUC-FOREIGN-REFERENCE-DEF",
            vdest="SYSTEM-SIGNAL",
        )
    ipdu_tx = _c(com_cc, "PbOut_PDU", "/MICROSAR/Com/ComConfig/ComIPdu")
    _p(ipdu_tx, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _mr(ipdu_tx, "ComIPduSignalRef", ["/ActiveEcuC/Com/ComConfig/SigLow", "/ActiveEcuC/Com/ComConfig/SigHigh"])
    ipdu_rx = _c(com_cc, "PbIn_PDU", "/MICROSAR/Com/ComConfig/ComIPdu")
    _p(ipdu_rx, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _r(ipdu_rx, "ComIPduSignalRef", "/ActiveEcuC/Com/ComConfig/SigRxHigh")

    os_cfg = proj.module_managers["Os"].configuration
    t_ext = _c(os_cfg, "OsTask_Ext_Core0", "/MICROSAR/Os/OsTask")
    _p(t_ext, "OsTaskPriority", 30, "ECUC-INTEGER-PARAM-DEF")
    _p(t_ext, "OsTaskType", "BASIC", "ECUC-ENUMERATION-PARAM-DEF")
    app0 = next(c for c in os_cfg.containers if c.short_name == "SystemApplication_OsCore0")
    existing_tasks = [r.value_ref for r in app0.multi_reference_values.get("OsAppTaskRef", [])]
    if not existing_tasks and "OsAppTaskRef" in app0.reference_values:
        existing_tasks = [app0.reference_values["OsAppTaskRef"].value_ref]
    app0.reference_values.pop("OsAppTaskRef", None)
    app0.multi_reference_values.pop("OsAppTaskRef", None)
    _mr(app0, "OsAppTaskRef", existing_tasks + ["/ActiveEcuC/Os/OsTask_Ext_Core0"])

    rte_cfg = proj.module_managers["Rte"].configuration
    rgen = next(c for c in rte_cfg.containers if c.short_name == "RteGeneration")
    _p(rgen, "RteDevErrorDetect", True)
    _p(rgen, "RteEnforceIoc", True)

    def _add_swc(name: str, proto_path: str, mappings=()):
        ic = _c(rte_cfg, f"{name}_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
        _r(
            ic,
            "RteSoftwareComponentInstanceRef",
            proto_path,
            dt="ECUC-FOREIGN-REFERENCE-DEF",
            vdest="SW-COMPONENT-PROTOTYPE",
        )
        for m_idx, (ev_ref, ev_dest, task_name, pos) in enumerate(mappings):
            mc = _c(ic, f"Map_{name}_{m_idx}", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
            _r(mc, "RteEventRef", ev_ref, dt="ECUC-FOREIGN-REFERENCE-DEF", vdest=ev_dest)
            _r(mc, "RteMappedToTaskRef", f"/ActiveEcuC/Os/{task_name}")
            _p(mc, "RtePositionInTask", pos, "ECUC-INTEGER-PARAM-DEF")
        return ic

    _add_swc(
        "CtrlSwc",
        "/PbComp/PbRoot/CtrlSwc",
        [
            ("/PbSwcs/CtrlSwc/CtrlSwc_IB/Te_CtrlSwc_10ms", "TIMING-EVENT", "OsTask_10ms_Core0", 10),
            ("/PbSwcs/CtrlSwc/CtrlSwc_IB/Dre_CtrlSwc_Rx", "DATA-RECEIVED-EVENT", "OsTask_Ext_Core0", 1),
        ],
    )
    _add_swc("ServerA", "/PbComp/PbRoot/ServerA")
    _add_swc("ServerB", "/PbComp/PbRoot/ServerB")
    _add_swc(
        "Window_FL",
        "/PbComp/PbRoot/Window_FL",
        [("/PbSwcs/WindowCtrl/WindowCtrl_IB/Te_WindowCtrl_10ms", "TIMING-EVENT", "OsTask_10ms_Core0", 11)],
    )
    _add_swc(
        "Window_FR",
        "/PbComp/PbRoot/Window_FR",
        [("/PbSwcs/WindowCtrl/WindowCtrl_IB/Te_WindowCtrl_10ms", "TIMING-EVENT", "OsTask_10ms_Core1", 5)],
    )
    _add_swc(
        "HighOnlySwc",
        "/PbComp/PbRoot/HighOnlySwc",
        [("/PbSwcs/HighOnlySwc/HighOnlySwc_IB/Te_HighOnly_10ms", "TIMING-EVENT", "OsTask_10ms_Core1", 6)],
    )


def test_pb_arxml_parsing_extraction_diagnostics_and_precompile_isolation(tmp_path):
    # 1. Verify ARXML parsing of PB-S criteria, value sets, recursive INCLUDED-VARIANT-REF, and direct-child VP
    proj, proj_dir, _ = build_phase23_project(tmp_path / "pb_arxml")
    sys_dir = proj_dir / "system"
    _write_pb_arxml_fixture(sys_dir, use_var_names=False)
    idx = SwcSystemIndex.load_directory(sys_dir)

    assert "/PbVariants/Crit_Trim" in idx.pb_criteria_by_path
    assert isinstance(idx.pb_criteria_by_path["/PbVariants/Crit_Trim"], PostBuildCriterionData)
    assert isinstance(idx.pb_value_sets_by_path["/PbVariants/VS_High"], PostBuildCriterionValueSetData)

    pv_low = idx.predefined_variants_by_name["PV_Low"]
    pv_high = idx.predefined_variants_by_name["PV_High"]
    assert isinstance(pv_low, PredefinedVariantData)
    assert pv_low.resolved_criteria_by_name == {"Crit_Feature": 0, "Crit_Trim": 0}
    assert pv_high.resolved_criteria_by_name == {"Crit_Feature": 1, "Crit_Trim": 1}

    ctrl_swc = idx.swc_types_by_name["CtrlSwc"]
    th_param = next(cp for cp in ctrl_swc.cal_params if cp.short_name == "Threshold")
    # <VALUE> inside <VARIATION-POINT> must NEVER leak into <INIT-VALUE>; values come from <NUMERICAL-VALUE-SPECIFICATION>
    assert th_param.init_value == "10"
    assert len(th_param.variant_init_values) == 2
    assert sorted(v for _conds, v in th_param.variant_init_values) == ["10", "50"]

    high_param = next(cp for cp in ctrl_swc.cal_params if cp.short_name == "HighTrimOnly")
    assert high_param.pb_conditions == [("/PbVariants/Crit_Feature", 1)]

    high_proto = idx.prototypes_by_name["HighOnlySwc"]
    assert high_proto.pb_conditions == [("/PbVariants/Crit_Feature", 1)]
    dre_ev = next(ev for ev in ctrl_swc.events if ev.short_name == "Dre_CtrlSwc_Rx")
    assert dre_ev.pb_conditions == [("/PbVariants/Crit_Feature", 1)]

    _wire_pb_ecuc(proj)
    rte_cfg = proj.module_managers["Rte"].configuration

    # 2. Pre-Compile isolation: empty RtePostBuildVariantConfiguration under VARIANT-PRE-COMPILE stays Pre-Compile
    _c(rte_cfg, "RtePostBuildVariantConfiguration", "/MICROSAR/Rte/RtePostBuildVariantConfiguration")
    rte_cfg.implementation_config_variant = "VARIANT-PRE-COMPILE"
    m_pre, rep_pre = RteModelExtractor.extract(proj)
    assert rep_pre.ok
    assert m_pre.is_postbuild_selectable is False
    out_pre = tmp_path / "gen_pre"
    rep_gen_pre = RteSchMGenerator(proj, include_phase2_3=True).generate(out_pre, flat=True)
    assert rep_gen_pre.ok
    assert not (out_pre / "include/Rte_PBcfg.h").exists()
    assert not (out_pre / "src/Rte_PBcfg.c").exists()
    assert "RTE_POSTBUILD_VARIANT_SUPPORT" not in (out_pre / "include/Rte_Cfg.h").read_text(encoding="utf-8")
    assert "FUNC(void, RTE_CODE) SchM_Init(void);" in (out_pre / "include/Rte_Main.h").read_text(encoding="utf-8")

    # 3. PB-S diagnostics routing
    # 3a. VARIANT-POST-BUILD-SELECTABLE with no variants and no ARXML PREDEFINED-VARIANTs -> RTE_PB_NO_VARIANTS_CONFIGURED
    proj_empty, _, _ = build_phase23_project(tmp_path / "pb_empty")
    proj_empty.module_managers["Rte"].configuration.implementation_config_variant = "VARIANT-POST-BUILD-SELECTABLE"
    diags_empty = RteWorkbenchService(proj_empty).collect_diagnostics()
    no_var_diag = next(d for d in diags_empty if d.code == "RTE_PB_NO_VARIANTS_CONFIGURED")
    assert no_var_diag.severity == "error" and no_var_diag.workbench_tab == 4

    # 3b. Unresolved RtePostBuildUsedPredefinedVariant -> RTE_PB_VARIANT_UNRESOLVED + RTE_PB_SINGLE_VARIANT_WARN
    pb_c = next(c for c in rte_cfg.containers if c.short_name == "RtePostBuildVariantConfiguration")
    rte_cfg.implementation_config_variant = "VARIANT-POST-BUILD-SELECTABLE"
    _r(
        pb_c,
        "RtePostBuildUsedPredefinedVariant",
        "/PbVariants/NonExistentVariant",
        dt="ECUC-FOREIGN-REFERENCE-DEF",
        vdest="PREDEFINED-VARIANT",
    )
    diags_unres = RteWorkbenchService(proj).collect_diagnostics()
    assert any(d.code == "RTE_PB_VARIANT_UNRESOLVED" and d.severity == "warning" and d.workbench_tab == 4 for d in diags_unres)
    assert any(d.code == "RTE_PB_SINGLE_VARIANT_WARN" and d.severity == "warning" and d.workbench_tab == 4 for d in diags_unres)

    # 4. Dual-variant extraction produces unified PB-S model & RtePbVariantModel entries
    pb_c.reference_values.pop("RtePostBuildUsedPredefinedVariant", None)
    _mr(pb_c, "RtePostBuildUsedPredefinedVariant", ["/PbVariants/PV_Low", "/PbVariants/PV_High"])
    m_pb, rep_pb = RteModelExtractor.extract(proj)
    assert rep_pb.ok
    assert m_pb.is_postbuild_selectable is True
    assert len(m_pb.pb_variants) == 2
    assert all(isinstance(v, RtePbVariantModel) and v.resolved for v in m_pb.pb_variants)
    assert [v.name for v in m_pb.pb_variants] == ["PV_Low", "PV_High"]

    pb_h_txt = render_rte_pbcfg_h(m_pb)
    pb_c_txt = render_rte_pbcfg_c(m_pb)
    assert "Rte_Config_PV_Low" in pb_h_txt and "Rte_Config_PV_High" in pb_h_txt
    assert "Rte_Calprm_PV_Low_CtrlSwc_Threshold" in pb_c_txt
    assert "Rte_Calprm_PV_High_CtrlSwc_Threshold" in pb_c_txt


def test_pb_workbench_dpa_roundtrip_preview_and_undo(tmp_path):
    proj, proj_dir, _ = build_phase23_project(tmp_path / "pb_wb")
    _write_pb_arxml_fixture(proj_dir / "system", use_var_names=False)
    _wire_pb_ecuc(proj)
    rte_cfg = proj.module_managers["Rte"].configuration

    svc = RteWorkbenchService(proj)
    svc.reload_swc_index()
    snap = svc.capture_snapshot()
    assert snap is not None

    # Enable PB-S + add variant overrides + variant-scoped overlays
    svc.set_postbuild_selectable(True, ["PV_Low", "PV_High"])
    svc.add_pb_variant("PV_Low", criteria={"Crit_Trim": 0, "Crit_Feature": 0})
    svc.add_pb_variant("PV_High", criteria={"Crit_Trim": 1, "Crit_Feature": 1})

    svc.set_data_mapping("MotorCtrl", "SigPP_Proto_TrqMeas", "SigLow", direction="TX", variant="PV_Low")
    svc.set_data_mapping("MotorCtrl", "SigPP_Proto_TrqMeas", "SigHigh", direction="TX", variant="PV_High")
    svc.connect_ports("CtrlSwc", "RpSrv", "ServerA", "PpSrv", variant="PV_Low")
    svc.connect_ports("CtrlSwc", "RpSrv", "ServerB", "PpSrv", variant="PV_High")
    svc.set_instance_param_value("Window_FL", "Gain", "12", variant="PV_Low")
    svc.set_instance_param_value("Window_FL", "Gain", "24", variant="PV_High")

    listed = svc.list_pb_variants()
    assert [v["name"] for v in listed] == ["PV_Low", "PV_High"]

    diff = svc.get_pb_variant_diff()
    assert diff["is_postbuild_selectable"] is True
    assert diff["variants"] == ["PV_Low", "PV_High"]
    assert any(ep["component"] == "MotorCtrl" and ep["port"] == "SigPP_Proto_TrqMeas" for ep in diff["endpoints"])
    assert any(c["component"] == "CtrlSwc" and c["port"] == "RpSrv" for c in diff["calls"])
    assert any(cp["component"] == "Window_FL" and cp["parameter"] == "Gain" for cp in diff["cal_params"])
    assert any(tc["symbol"] == "HighOnlySwc_10ms" and tc["active_variants"] == ["PV_High"] for tc in diff["task_calls"])
    assert any(cbk["signal"] == "SigRxHigh" and cbk["active_variants"] == ["PV_High"] for cbk in diff["com_callbacks"])

    # Live preview includes Rte_PBcfg.h and Rte_PBcfg.c
    previews, prev_rep = svc.preview_generation(output_dir=proj_dir / "gen_prev", flat=True)
    assert prev_rep.ok
    prev_names = {p.filename for p in previews}
    assert "Rte_PBcfg.h" in prev_names and "Rte_PBcfg.c" in prev_names

    # .dpa v8 save/reload round-trip preserves rte_pb_variants, multi-ref RtePostBuildUsedPredefinedVariant, and overlays
    ws_save = WorkspaceManager()
    ws_save.current_project = proj
    ws_save.save_project()

    ws_reload = WorkspaceManager()
    reloaded, _ = ws_reload.load_project(proj_dir / "Phase23Test.dpa")
    rel_rte = reloaded.module_managers["Rte"].configuration
    assert rel_rte.implementation_config_variant == "VARIANT-POST-BUILD-SELECTABLE"
    assert [v["name"] for v in reloaded.rte_pb_variants] == ["PV_Low", "PV_High"]

    rel_pb_c = next(c for c in rel_rte.containers if c.short_name == "RtePostBuildVariantConfiguration")
    assert "RtePostBuildUsedPredefinedVariant" not in rel_pb_c.reference_values
    multi_refs = [r.value_ref for r in rel_pb_c.multi_reference_values.get("RtePostBuildUsedPredefinedVariant", [])]
    assert multi_refs == ["/PbVariants/PV_Low", "/PbVariants/PV_High"]

    svc_rel = RteWorkbenchService(reloaded)
    eff_low_p = RteModelExtractor.resolve_effective_instance_params(reloaded, pb_variant_name="PV_Low")
    eff_high_p = RteModelExtractor.resolve_effective_instance_params(reloaded, pb_variant_name="PV_High")
    assert eff_low_p[("Window_FL", "Gain")] == "12"
    assert eff_high_p[("Window_FL", "Gain")] == "24"

    # remove_pb_variant("PV_High") cleans variant record, ECUC ref (dropping back to single ref), and PV_High overlays
    assert svc_rel.remove_pb_variant("PV_High") is True
    assert [v["name"] for v in reloaded.rte_pb_variants] == ["PV_Low"]
    assert rel_pb_c.reference_values["RtePostBuildUsedPredefinedVariant"].value_ref == "/PbVariants/PV_Low"
    assert "RtePostBuildUsedPredefinedVariant" not in rel_pb_c.multi_reference_values
    assert not any(x.get("variant") == "PV_High" for x in reloaded.rte_data_mappings)
    assert not any(x.get("variant") == "PV_High" for x in reloaded.rte_service_connectors)
    assert not any(x.get("variant") == "PV_High" for x in reloaded.rte_instance_params)
    assert any(x.get("variant") == "PV_Low" for x in reloaded.rte_instance_params)

    rel_diags = svc_rel.collect_diagnostics()
    assert any(d.code == "RTE_PB_SINGLE_VARIANT_WARN" and d.workbench_tab == 4 for d in rel_diags)

    # Atomic snapshot undo rollback restores Pre-Compile state
    svc.restore_snapshot(snap)
    assert rte_cfg.implementation_config_variant == "VARIANT-PRE-COMPILE"
    assert proj.rte_pb_variants == []
    m_restored, _ = RteModelExtractor.extract(proj)
    assert m_restored.is_postbuild_selectable is False


def test_pb_clang_c99_compile_and_dual_variant_runtime_execution(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not available")

    proj, proj_dir, _ = build_phase23_project(tmp_path / "pb_c99")
    _write_pb_arxml_fixture(proj_dir / "system", use_var_names=True)
    _wire_pb_ecuc(proj)

    svc = RteWorkbenchService(proj)
    svc.reload_swc_index()
    svc.set_postbuild_selectable(True, ["Variant_Low", "Variant_High"])
    # Variant-specific Gain values on multi-instantiated WindowCtrl instances
    svc.set_instance_param_value("Window_FL", "Gain", "10", variant="Variant_Low")
    svc.set_instance_param_value("Window_FL", "Gain", "25", variant="Variant_High")
    svc.set_instance_param_value("Window_FR", "Gain", "15", variant="Variant_Low")
    svc.set_instance_param_value("Window_FR", "Gain", "30", variant="Variant_High")
    svc.sync_ioc_channels_to_os()

    out = proj_dir / "gen_pb"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected PB-S generation errors: {rep.errors}"

    inc = out / "Rte/include"
    comp_inc = inc / "Components"
    src = out / "Rte/src"
    assert (inc / "Rte_PBcfg.h").is_file()
    assert (src / "Rte_PBcfg.c").is_file()

    stubs = tmp_path / "stubs"
    rte_mm_host = render_module_memmap_h("Rte", compiler="host", extra_sections=_rte_partition_sections(proj))
    _write_autosar_stubs(
        stubs,
        com_signals=("TrqMeas_Tx", "VcuCmd_Rx", "SigLow", "SigHigh", "SigRxHigh"),
        rte_memmap_text=rte_mm_host,
    )
    std_types = (stubs / "Std_Types.h").read_text(encoding="utf-8")
    std_types = std_types.replace(
        "#endif",
        "#ifndef STD_ON\n# define STD_ON (1U)\n#endif\n#ifndef STD_OFF\n# define STD_OFF (0U)\n#endif\n#endif",
    )
    (stubs / "Std_Types.h").write_text(std_types, encoding="utf-8")
    (stubs / "Det.h").write_text(
        dedent("""\
            #ifndef DET_H
            #define DET_H
            #include "Std_Types.h"
            Std_ReturnType Det_ReportError(uint16 ModuleId, uint8 InstanceId, uint8 ApiId, uint8 ErrorId);
            #endif
        """),
        encoding="utf-8",
    )
    (stubs / "ComM_MemMap.h").write_text(render_module_memmap_h("ComM", compiler="host"), encoding="utf-8")
    ioc_text = render_ioc_h(proj)
    assert ioc_text, "Expected Ioc.h for cross-core Window_FL -> HighOnlySwc link"
    (stubs / "Ioc.h").write_text(ioc_text, encoding="utf-8")

    # Separate C99 translation units per SWC
    ctrl_c = tmp_path / "swc_ctrl.c"
    ctrl_c.write_text(
        dedent("""\
            #include "Components/Rte_CtrlSwc.h"

            int g_ctrl_onrx_calls = 0;

            FUNC(void, CtrlSwc_CODE) CtrlSwc_10ms(void) {}
            FUNC(void, CtrlSwc_CODE) CtrlSwc_OnRx(void) { g_ctrl_onrx_calls++; }

            uint16 ctrl_get_threshold(void) { return Rte_CData_Threshold(); }
            Std_ReturnType ctrl_write_tx(uint16 v) { return Rte_Write_PpTx_Val(v); }
            Std_ReturnType ctrl_read_rx(uint16 *v) { return Rte_Read_RpRx_Val(v); }
            Std_ReturnType ctrl_call_srv(uint16 inv, uint16 *outv) { return Rte_Call_RpSrv_Calc(inv, outv); }
        """),
        encoding="utf-8",
    )

    srva_c = tmp_path / "swc_srva.c"
    srva_c.write_text(
        dedent("""\
            #include "Components/Rte_ServerA.h"
            int g_srva_calls = 0;
            FUNC(Std_ReturnType, ServerA_CODE) ServerA_Calc(uint16 inVal, P2VAR(uint16, AUTOMATIC, RTE_SERVERA_APPL_VAR) outVal) {
                g_srva_calls++;
                *outVal = (uint16)(inVal + 1000U);
                return RTE_E_OK;
            }
        """),
        encoding="utf-8",
    )

    srvb_c = tmp_path / "swc_srvb.c"
    srvb_c.write_text(
        dedent("""\
            #include "Components/Rte_ServerB.h"
            int g_srvb_calls = 0;
            FUNC(Std_ReturnType, ServerB_CODE) ServerB_Calc(uint16 inVal, P2VAR(uint16, AUTOMATIC, RTE_SERVERB_APPL_VAR) outVal) {
                g_srvb_calls++;
                *outVal = (uint16)(inVal + 2000U);
                return RTE_E_OK;
            }
        """),
        encoding="utf-8",
    )

    win_c = tmp_path / "swc_win.c"
    win_c.write_text(
        dedent("""\
            #include "Components/Rte_WindowCtrl.h"
            int g_win_calls = 0;
            FUNC(void, WindowCtrl_CODE) WindowCtrl_10ms(Rte_Instance self) {
                g_win_calls++;
                (void)self;
            }
            uint16 win_get_max_limit(Rte_Instance self) { return Rte_CData_MaxLimit(self); }
            uint16 win_get_gain(Rte_Instance self) { return Rte_CData_Gain(self); }
            Std_ReturnType win_write_tx(Rte_Instance self, uint16 v) { return Rte_Write_PpWinTx_Val(self, v); }
        """),
        encoding="utf-8",
    )

    high_c = tmp_path / "swc_highonly.c"
    high_c.write_text(
        dedent("""\
            #include "Components/Rte_HighOnlySwc.h"
            int g_highonly_calls = 0;
            FUNC(void, HighOnlySwc_CODE) HighOnlySwc_10ms(void) { g_highonly_calls++; }
            Std_ReturnType highonly_read_fl(uint16 *v) { return Rte_Read_RpWinFromFL_Val(v); }
        """),
        encoding="utf-8",
    )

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
            #include "Det.h"
            #include "Rte.h"
            #include "Rte_Main.h"
            #include "Rte_Cbk.h"
            #include "Rte_Type.h"

            struct Rte_CDS_WindowCtrl;
            extern const struct Rte_CDS_WindowCtrl * const Rte_Inst_Window_FL;
            extern const struct Rte_CDS_WindowCtrl * const Rte_Inst_Window_FR;

            extern uint16 ctrl_get_threshold(void);
            extern Std_ReturnType ctrl_write_tx(uint16 v);
            extern Std_ReturnType ctrl_read_rx(uint16 *v);
            extern Std_ReturnType ctrl_call_srv(uint16 inv, uint16 *outv);
            extern int g_ctrl_onrx_calls;
            extern int g_srva_calls;
            extern int g_srvb_calls;

            extern uint16 win_get_max_limit(const struct Rte_CDS_WindowCtrl * const self);
            extern uint16 win_get_gain(const struct Rte_CDS_WindowCtrl * const self);
            extern Std_ReturnType win_write_tx(const struct Rte_CDS_WindowCtrl * const self, uint16 v);
            extern int g_win_calls;

            extern Std_ReturnType highonly_read_fl(uint16 *v);
            extern int g_highonly_calls;

            extern void OsTaskFn_OsTask_10ms_Core0(void);
            extern void OsTaskFn_OsTask_10ms_Core1(void);
            extern void OsTaskFn_OsTask_Ext_Core0(void);

            /* OS, DET, COM, IOC runtime stubs */
            static uint32 g_core_id = 0U;
            static int g_det_count = 0;
            static uint8 g_last_det_api = 0U;
            static uint8 g_last_det_err = 0U;
            static int g_task_act[8] = {0};
            static uint16 g_com_tx_last_sig = 0xFFFFU;
            static uint16 g_com_tx_vals[16] = {0};
            static uint16 g_com_rx_vals[16] = {0};
            static uint16 g_ioc_win_fl = 0U;
            static FsmState_Type g_ioc_fsm = 0U;

            uint32 GetCoreID(void) { return g_core_id; }
            void SuspendAllInterrupts(void) {}
            void ResumeAllInterrupts(void) {}
            void SuspendOSInterrupts(void) {}
            void ResumeOSInterrupts(void) {}
            void DisableAllInterrupts(void) {}
            void EnableAllInterrupts(void) {}
            Std_ReturnType ActivateTask(TaskType t) {
                if (t < 8U) { g_task_act[t]++; }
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
            void GetResource(uint8 res) { (void)res; }
            void ReleaseResource(uint8 res) { (void)res; }
            void GetSpinlock(uint8 lock) { (void)lock; }
            void ReleaseSpinlock(uint8 lock) { (void)lock; }

            Std_ReturnType Det_ReportError(uint16 ModuleId, uint8 InstanceId, uint8 ApiId, uint8 ErrorId) {
                (void)ModuleId;
                (void)InstanceId;
                g_det_count++;
                g_last_det_api = ApiId;
                g_last_det_err = ErrorId;
                return E_OK;
            }

            Std_ReturnType Com_SendSignal(Com_SignalIdType SignalId, const void *SignalDataPtr) {
                g_com_tx_last_sig = SignalId;
                if (SignalId < 16U) {
                    memcpy(&g_com_tx_vals[SignalId], SignalDataPtr, sizeof(uint16));
                }
                return E_OK;
            }
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType SignalId, void *SignalDataPtr) {
                uint16 val = (SignalId < 16U) ? g_com_rx_vals[SignalId] : 0U;
                memcpy(SignalDataPtr, &val, sizeof(uint16));
                return E_OK;
            }
            FUNC(Std_ReturnType, RTE_CODE) ComM_RequestComMode(uint8 p, uint8 m) { (void)p; (void)m; return RTE_E_OK; }

            Std_ReturnType IocWrite_Rte_Ioc_HighOnlySwc_RpWinFromFL_Val(uint16 data) {
                g_ioc_win_fl = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_HighOnlySwc_RpWinFromFL_Val(uint16 *data) {
                *data = g_ioc_win_fl;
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

            int main(void) {
                Rte_ConfigType bad_cfg;
                uint16 val = 0U;
                uint16 outv = 0U;

                /* 1. Negative DET checks prior to valid initialization */
                g_core_id = 0U;
                Rte_InitMemory();
                g_core_id = 1U;
                Rte_InitMemory();
                g_core_id = 0U;

                assert(Rte_Init(NULL_PTR) == RTE_E_INVALID);
                assert(g_det_count == 1 && g_last_det_api == RTE_INIT_SERVICE_ID && g_last_det_err == RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);

                SchM_Init(NULL_PTR);
                assert(g_det_count == 2 && g_last_det_api == SCHM_INIT_SERVICE_ID && g_last_det_err == RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);

                assert(Rte_Start() == RTE_E_INVALID);
                assert(g_det_count == 3 && g_last_det_api == RTE_START_SERVICE_ID && g_last_det_err == RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);

                bad_cfg = Rte_Config_Variant_Low;
                bad_cfg.ConfigMagic = 0xDEADBEEFUL;
                assert(Rte_Init(&bad_cfg) == RTE_E_INVALID);
                assert(g_det_count == 4 && g_last_det_err == RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);

                bad_cfg = Rte_Config_Variant_Low;
                bad_cfg.VariantIndex = (uint8)RTE_NUM_POSTBUILD_VARIANTS;
                assert(Rte_Init(&bad_cfg) == RTE_E_INVALID);
                assert(g_det_count == 5 && g_last_det_err == RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE);

                /* 2. Boot with Variant_Low across both cores */
                g_core_id = 0U;
                Rte_InitMemory();
                g_core_id = 1U;
                Rte_InitMemory();
                g_core_id = 0U;
                SchM_Start();
                SchM_Init(&Rte_Config_Variant_Low);
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 1U;
                SchM_Start();
                SchM_Init(&Rte_Config_Variant_Low);
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 0U;
                assert(g_det_count == 5);

                /* Single-inst & multi-inst CData in Variant_Low */
                assert(ctrl_get_threshold() == 10U);
                assert(win_get_max_limit(Rte_Inst_Window_FL) == 100U);
                assert(win_get_max_limit(Rte_Inst_Window_FR) == 100U);
                assert(win_get_gain(Rte_Inst_Window_FL) == 10U);
                assert(win_get_gain(Rte_Inst_Window_FR) == 15U);

                /* COM TX routes to SigLow; RX is UNCONNECTED; C/S invokes ServerA */
                assert(ctrl_write_tx(111U) == RTE_E_OK);
                assert(g_com_tx_last_sig == ComConf_ComSignal_SigLow && g_com_tx_vals[ComConf_ComSignal_SigLow] == 111U);
                val = 0U;
                assert(ctrl_read_rx(&val) == RTE_E_UNCONNECTED && val == 77U);
                assert(ctrl_call_srv(20U, &outv) == RTE_E_OK && outv == 1020U);
                assert(g_srva_calls == 1 && g_srvb_calls == 0);

                /* Window_FL TX is UNCONNECTED in Low */
                assert(win_write_tx(Rte_Inst_Window_FL, 444U) == RTE_E_OK);
                assert(g_ioc_win_fl == 0U);

                /* HighOnlySwc task call and Rte_COMCbk_SigRxHigh are gated OFF in Low */
                OsTaskFn_OsTask_10ms_Core1();
                assert(g_win_calls == 1 && g_highonly_calls == 0);
                Rte_COMCbk_SigRxHigh();
                assert(g_task_act[OsTask_Ext_Core0] == 0);
                OsTaskFn_OsTask_Ext_Core0();
                assert(g_ctrl_onrx_calls == 0);

                /* 3. Stop & re-initialize into Variant_High */
                g_core_id = 0U;
                assert(Rte_Stop() == RTE_E_OK);
                g_core_id = 1U;
                assert(Rte_Stop() == RTE_E_OK);
                g_core_id = 0U;
                Rte_InitMemory();
                g_core_id = 1U;
                Rte_InitMemory();
                g_core_id = 0U;
                assert(Rte_Init(&Rte_Config_Variant_High) == RTE_E_OK);
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 1U;
                assert(Rte_Start() == RTE_E_OK);
                g_core_id = 0U;

                /* Single-inst & multi-inst CData in Variant_High */
                assert(ctrl_get_threshold() == 50U);
                assert(win_get_max_limit(Rte_Inst_Window_FL) == 200U);
                assert(win_get_max_limit(Rte_Inst_Window_FR) == 200U);
                assert(win_get_gain(Rte_Inst_Window_FL) == 25U);
                assert(win_get_gain(Rte_Inst_Window_FR) == 30U);

                /* COM TX routes to SigHigh; RX reads SigRxHigh; C/S invokes ServerB */
                assert(ctrl_write_tx(222U) == RTE_E_OK);
                assert(g_com_tx_last_sig == ComConf_ComSignal_SigHigh && g_com_tx_vals[ComConf_ComSignal_SigHigh] == 222U);
                g_com_rx_vals[ComConf_ComSignal_SigRxHigh] = 0x1234U;
                assert(ctrl_read_rx(&val) == RTE_E_OK && val == 0x1234U);
                assert(ctrl_call_srv(20U, &outv) == RTE_E_OK && outv == 2020U);
                assert(g_srva_calls == 1 && g_srvb_calls == 1);

                /* Window_FL TX uses cross-core IOC received by HighOnlySwc */
                assert(win_write_tx(Rte_Inst_Window_FL, 888U) == RTE_E_OK);
                assert(g_ioc_win_fl == 888U);
                assert(highonly_read_fl(&val) == RTE_E_OK && val == 888U);

                /* HighOnlySwc task call and Rte_COMCbk_SigRxHigh are gated ON in High */
                OsTaskFn_OsTask_10ms_Core1();
                assert(g_win_calls == 2 && g_highonly_calls == 1);
                Rte_COMCbk_SigRxHigh();
                assert(g_task_act[OsTask_Ext_Core0] == 1);
                OsTaskFn_OsTask_Ext_Core0();
                assert(g_ctrl_onrx_calls == 1);

                return 0;
            }
        """),
        encoding="utf-8",
    )

    c_files = [
        str(src / "Rte.c"),
        str(src / "Rte_PBcfg.c"),
        str(src / "Rte_SystemApplication_OsCore0.c"),
        str(src / "Rte_SystemApplication_OsCore1.c"),
        str(ctrl_c),
        str(srva_c),
        str(srvb_c),
        str(win_c),
        str(high_c),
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

    exe_path = tmp_path / "rte_pb_runner"
    res_build = subprocess.run(
        [clang, "-std=c99", "-Wall", "-Wextra", "-Werror", *inc_flags, *c_files, "-o", str(exe_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res_build.returncode == 0, f"clang link failed:\n{res_build.stderr}"

    res_run = subprocess.run([str(exe_path)], capture_output=True, text=True, check=False)
    assert res_run.returncode == 0, f"runtime execution failed:\n{res_run.stderr}"
