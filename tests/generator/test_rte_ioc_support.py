"""Tests for Stage 1 cross-partition Sender-Receiver IOC support (add-rte-ioc-support)."""

from pathlib import Path
import shutil
import subprocess
from textwrap import dedent

import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue
from autosar_configurator.generator.platform_gen import (
    _rte_partition_sections,
    generate_platform_artifacts,
    render_ioc_h,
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
from tests.generator.test_rte_phase2_phase3 import _c, _p, _r, build_phase23_project


def _build_ioc_test_project(
    tmp_path: Path,
    *,
    enforce_ioc: bool = False,
    enforce_queued_ioc: bool = False,
    enable_mp: bool = False,
    core1_trusted: bool = True,
    core1_with_prot: bool = False,
    ioc_return_value: str = "RTE_IOC",
    add_n_to_1: bool = False,
    add_fanout_local: bool = False,
    add_queued_cross: bool = True,
    add_unrelated_os_ioc: bool = True,
):
    """Build a dual-core AUTOSAR project tailored for testing S/R IOC routing & C99 runtime."""
    proj, proj_dir, _ws = build_phase23_project(tmp_path)
    sys_dir = proj_dir / "system"

    # Extra interfaces & SWCs for scalar, struct, array, queued, N:1, and 1:N fan-out
    (sys_dir / "IocExtraSwcs.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>IocIfs</SHORT-NAME><ELEMENTS>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_MotorInfo</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Info</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_Bytes8</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Buf</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_QueuedCmd</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Cmd</SHORT-NAME>
                        <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                          <SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>
                        </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                  <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_Nto1Val</SHORT-NAME>
                    <DATA-ELEMENTS>
                      <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Val</SHORT-NAME>
                        <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                      </VARIABLE-DATA-PROTOTYPE>
                    </DATA-ELEMENTS>
                  </SENDER-RECEIVER-INTERFACE>
                </ELEMENTS></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>IocSwcs</SHORT-NAME><ELEMENTS>
                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Core0Bridge</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpInfo</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_MotorInfo</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpBytes</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Bytes8</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpQCmd</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_QueuedCmd</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpNto1A</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Nto1Val</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpLocalFsm</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_FsmState</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Core0Bridge_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Core0Bridge_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/IocSwcs/Core0Bridge/Core0Bridge_IB/Core0Bridge_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>Core0Bridge_10ms</SHORT-NAME><SYMBOL>Core0Bridge_10ms</SYMBOL>
                        <DATA-SEND-POINTS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_Info</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpInfo</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_Bytes</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpBytes</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Bytes8/Buf</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_QCmd</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpQCmd</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_QueuedCmd/Cmd</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          <VARIABLE-ACCESS><SHORT-NAME>W_N1A</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpNto1A</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Nto1Val/Val</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                        </DATA-SEND-POINTS>
                        <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                          <VARIABLE-ACCESS><SHORT-NAME>R_LocalFsm</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/RpLocalFsm</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_FsmState/State</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                        </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                      </RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Core1Sink</SHORT-NAME>
                    <PORTS>
                      <P-PORT-PROTOTYPE><SHORT-NAME>PpNto1B</SHORT-NAME>
                        <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Nto1Val</PROVIDED-INTERFACE-TREF>
                      </P-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpInfo</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_MotorInfo</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpBytes</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Bytes8</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpQCmd</SHORT-NAME>
                        <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
                          <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_QueuedCmd/Cmd</DATA-ELEMENT-REF>
                          <QUEUE-LENGTH>2</QUEUE-LENGTH>
                        </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_QueuedCmd</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpNto1</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Nto1Val</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Core1Sink_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Core1Sink_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/IocSwcs/Core1Sink/Core1Sink_IB/Core1Sink_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                        <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_QCmd</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/IocSwcs/Core1Sink/Core1Sink_IB/Core1Sink_OnQCmd</START-ON-EVENT-REF>
                          <DATA-IREF>
                            <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpQCmd</CONTEXT-R-PORT-REF>
                            <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_QueuedCmd/Cmd</TARGET-DATA-ELEMENT-REF>
                          </DATA-IREF>
                        </DATA-RECEIVED-EVENT>
                      </EVENTS>
                      <RUNNABLES>
                        <RUNNABLE-ENTITY><SHORT-NAME>Core1Sink_10ms</SHORT-NAME><SYMBOL>Core1Sink_10ms</SYMBOL>
                          <DATA-SEND-POINTS>
                            <VARIABLE-ACCESS><SHORT-NAME>W_N1B</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core1Sink/PpNto1B</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Nto1Val/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-SEND-POINTS>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Info</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpInfo</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_MotorInfo/Info</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_Bytes</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpBytes</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Bytes8/Buf</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_N1</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpNto1</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Nto1Val/Val</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                        </RUNNABLE-ENTITY>
                        <RUNNABLE-ENTITY><SHORT-NAME>Core1Sink_OnQCmd</SHORT-NAME><SYMBOL>Core1Sink_OnQCmd</SYMBOL>
                          <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                            <VARIABLE-ACCESS><SHORT-NAME>R_QCmd</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                              <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpQCmd</PORT-PROTOTYPE-REF>
                              <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_QueuedCmd/Cmd</TARGET-DATA-PROTOTYPE-REF>
                            </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                          </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                        </RUNNABLE-ENTITY>
                      </RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>

                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Core0Receiver</SHORT-NAME>
                    <PORTS>
                      <R-PORT-PROTOTYPE><SHORT-NAME>RpNto1</SHORT-NAME>
                        <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/IocIfs/If_Nto1Val</REQUIRED-INTERFACE-TREF>
                      </R-PORT-PROTOTYPE>
                    </PORTS>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Core0Receiver_IB</SHORT-NAME>
                      <EVENTS>
                        <TIMING-EVENT><SHORT-NAME>Te_Core0Receiver_10ms</SHORT-NAME>
                          <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/IocSwcs/Core0Receiver/Core0Receiver_IB/Core0Receiver_10ms</START-ON-EVENT-REF>
                          <PERIOD>0.01</PERIOD>
                        </TIMING-EVENT>
                      </EVENTS>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>Core0Receiver_10ms</SHORT-NAME><SYMBOL>Core0Receiver_10ms</SYMBOL>
                        <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                          <VARIABLE-ACCESS><SHORT-NAME>R_N1_0</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                            <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core0Receiver/RpNto1</PORT-PROTOTYPE-REF>
                            <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/IocIfs/If_Nto1Val/Val</TARGET-DATA-PROTOTYPE-REF>
                          </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
                        </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                      </RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    extra_conns = [
        """
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Info</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Bridge</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpInfo</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core1Sink</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpInfo</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Bytes</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Bridge</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpBytes</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core1Sink</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpBytes</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        """
    ]
    if add_queued_cross:
        extra_conns.append("""
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_QCmd</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Bridge</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpQCmd</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core1Sink</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core1Sink/RpQCmd</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        """)
    if add_n_to_1:
        extra_conns.append("""
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Nto1_A</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Bridge</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/PpNto1A</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Receiver</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core0Receiver/RpNto1</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Nto1_B</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core1Sink</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/IocSwcs/Core1Sink/PpNto1B</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Receiver</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core0Receiver/RpNto1</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        """)
    if add_fanout_local:
        extra_conns.append("""
        <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Conn_Fanout_Local</SHORT-NAME>
          <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/MotorCtrl</CONTEXT-COMPONENT-REF>
            <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpInterFsm</TARGET-P-PORT-REF>
          </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
          <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
            <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/IocComp/Comp/Core0Bridge</CONTEXT-COMPONENT-REF>
            <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/IocSwcs/Core0Bridge/RpLocalFsm</TARGET-R-PORT-REF>
          </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
        </ASSEMBLY-SW-CONNECTOR>
        """)

    conn_xml = "\n".join(dedent(block).strip() for block in extra_conns)
    (sys_dir / "IocComposition.arxml").write_text(
        dedent(f"""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>IocComp</SHORT-NAME><ELEMENTS>
                <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>Comp</SHORT-NAME>
                  <COMPONENTS>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Core0Bridge</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/IocSwcs/Core0Bridge</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Core1Sink</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/IocSwcs/Core1Sink</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Core0Receiver</SHORT-NAME>
                      <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/IocSwcs/Core0Receiver</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                  </COMPONENTS>
                  <CONNECTORS>
{conn_xml}
                  </CONNECTORS>
                </COMPOSITION-SW-COMPONENT-TYPE>
              </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
            </AUTOSAR>
        """).lstrip(),
        encoding="utf-8",
    )

    os_cfg = proj.module_managers["Os"].configuration
    app0 = next(c for c in os_cfg.containers if c.short_name == "SystemApplication_OsCore0")
    app1 = next(c for c in os_cfg.containers if c.short_name == "SystemApplication_OsCore1")
    _p(app0, "OsTrusted", True)
    _p(app0, "OsTrustedApplicationWithProtection", False)
    _p(app1, "OsTrusted", core1_trusted)
    _p(app1, "OsTrustedApplicationWithProtection", core1_with_prot)

    # Extra task for Core1 QUEUED DRE trigger
    t_q = _c(os_cfg, "OsTask_QCmd_Core1", "/MICROSAR/Os/OsTask")
    _p(t_q, "OsTaskPriority", 25, "ECUC-INTEGER-PARAM-DEF")
    app1.add_multi_reference_value("OsAppTaskRef", "/ActiveEcuC/Os/OsTask_QCmd_Core1", "/MICROSAR/Os/OsApplication/OsAppTaskRef", 1)

    if add_unrelated_os_ioc:
        os_ioc = _c(os_cfg, "OsIoc", "/MICROSAR/Os/OsIoc")
        app_direct = _c(os_ioc, "OsIocCommunication_AppDirect", "/MICROSAR/Os/OsIoc/OsIocCommunication")
        _p(app_direct, "OsIocBufferLength", 0, "ECUC-INTEGER-PARAM-DEF")
        dp = _c(app_direct, "OsIocDataProperties_0", "/MICROSAR/Os/OsIoc/OsIocCommunication/OsIocDataProperties")
        _p(dp, "OsIocDataType", "uint8", "ECUC-STRING-PARAM-DEF")
        sp = _c(app_direct, "OsIocSenderProperties", "/MICROSAR/Os/OsIoc/OsIocCommunication/OsIocSenderProperties")
        _r(sp, "OsIocSendingOsApplicationRef", "/ActiveEcuC/Os/SystemApplication_OsCore0")
        rp = _c(app_direct, "OsIocReceiverProperties", "/MICROSAR/Os/OsIoc/OsIocCommunication/OsIocReceiverProperties")
        _r(rp, "OsIocReceivingOsApplicationRef", "/ActiveEcuC/Os/SystemApplication_OsCore1")

    rte_cfg = proj.module_managers["Rte"].configuration
    rgen = next(c for c in rte_cfg.containers if c.short_name == "RteGeneration")
    _p(rgen, "RteEnableMemoryProtection", enable_mp)
    _p(rgen, "RteEnforceIoc", enforce_ioc)
    _p(rgen, "RteEnforceQueuedIoc", enforce_queued_ioc)
    _p(rgen, "RteIocInteractionReturnValue", ioc_return_value, "ECUC-ENUMERATION-PARAM-DEF")

    # Instantiate Core0Bridge (Core0), Core0Receiver (Core0), Core1Sink (Core1)
    c0b = _c(rte_cfg, "Core0Bridge_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(c0b, "RteSoftwareComponentInstanceRef", "/IocComp/Comp/Core0Bridge", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")
    m_b = _c(c0b, "Map_Core0Bridge", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_b, "RteEventRef", "/IocSwcs/Core0Bridge/Core0Bridge_IB/Te_Core0Bridge_10ms", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
    _r(m_b, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core0")

    if add_n_to_1:
        c0r = _c(rte_cfg, "Core0Receiver_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
        _r(c0r, "RteSoftwareComponentInstanceRef", "/IocComp/Comp/Core0Receiver", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")
        m_r = _c(c0r, "Map_Core0Receiver", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
        _r(m_r, "RteEventRef", "/IocSwcs/Core0Receiver/Core0Receiver_IB/Te_Core0Receiver_10ms", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
        _r(m_r, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core0")

    c1s = _c(rte_cfg, "Core1Sink_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(c1s, "RteSoftwareComponentInstanceRef", "/IocComp/Comp/Core1Sink", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")
    m_s = _c(c1s, "Map_Core1Sink", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_s, "RteEventRef", "/IocSwcs/Core1Sink/Core1Sink_IB/Te_Core1Sink_10ms", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="TIMING-EVENT")
    _r(m_s, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core1")
    m_dre = _c(c1s, "Map_Core1Sink_DreQCmd", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_dre, "RteEventRef", "/IocSwcs/Core1Sink/Core1Sink_IB/Dre_QCmd", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="DATA-RECEIVED-EVENT")
    _r(m_dre, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_QCmd_Core1")

    return proj, proj_dir


def test_ioc_trigger_matrix_and_isolation(tmp_path):
    # 1. Default trusted 1:1 with enforce flags False -> NO IOC upgrade, unrelated OS IOC preserved
    proj_def, _ = _build_ioc_test_project(tmp_path / "def")
    m_def, rep_def = RteModelExtractor.extract(proj_def)
    assert rep_def.ok
    assert m_def.ioc_channels == []
    assert rep_def.swc_input_warnings == []
    mc_def = next(s for s in m_def.swc_components if s.swc_type_name == "MotorCtrl")
    ep_fsm = next(w for w in mc_def.writes if w.port_name == "PpInterFsm")
    assert ep_fsm.binding_kind == "INTER_SWC"

    # 2. RteEnforceQueuedIoc=True only -> only queued cross-partition upgrades to IOC
    proj_q, _ = _build_ioc_test_project(tmp_path / "queued_only", enforce_queued_ioc=True)
    m_q, _ = RteModelExtractor.extract(proj_q)
    assert [c.channel_name for c in m_q.ioc_channels] == ["Rte_Ioc_Core1Sink_RpQCmd_Cmd"]
    assert m_q.ioc_channels[0].is_queued is True
    assert m_q.ioc_channels[0].queue_length == 2
    assert any(b.var_name == "Rte_Core0Bridge_PpInfo_Info" for b in m_q.shared_buffers)

    # 3. RteEnforceIoc=True -> unqueued and queued cross-partition upgrade to IOC; unrelated OsIoc untouched
    proj_enf, _ = _build_ioc_test_project(tmp_path / "enforce_all", enforce_ioc=True)
    m_enf, _ = RteModelExtractor.extract(proj_enf)
    ch_names = {c.channel_name for c in m_enf.ioc_channels}
    assert ch_names == {
        "Rte_Ioc_Core1Sink_RpInfo_Info",
        "Rte_Ioc_Core1Sink_RpBytes_Buf",
        "Rte_Ioc_Core1Sink_RpQCmd_Cmd",
        "Rte_Ioc_Core1DiagSwc_RpInterFsm_State",
    }
    assert not any(c.matched_os_ioc_name == "OsIocCommunication_AppDirect" for c in m_enf.ioc_channels)
    assert not any(b.var_name == "Rte_Core0Bridge_PpInfo_Info" for b in m_enf.shared_buffers)

    # 4. RteEnableMemoryProtection=True + OsTrusted=False on Core1 -> upgrades cross-partition to IOC
    proj_mp, _ = _build_ioc_test_project(tmp_path / "mp_untrusted", enable_mp=True, core1_trusted=False)
    m_mp, _ = RteModelExtractor.extract(proj_mp)
    assert len(m_mp.ioc_channels) == 4

    # 5. Cross-partition N:1 + 1:N mixed local/remote fan-out even with flags False and trusted=True
    proj_n1, _ = _build_ioc_test_project(
        tmp_path / "n1_fanout",
        add_n_to_1=True,
        add_fanout_local=True,
        add_queued_cross=False,
        enforce_ioc=False,
        enforce_queued_ioc=False,
    )
    m_n1, _ = RteModelExtractor.extract(proj_n1)
    assert [c.channel_name for c in m_n1.ioc_channels] == ["Rte_Ioc_Core0Receiver_RpNto1_Val"]
    n1_ch = m_n1.ioc_channels[0]
    assert n1_ch.is_n_to_1 is True
    assert [(s[0], s[3]) for s in n1_ch.sender_endpoints] == [("Core0Bridge", 0), ("Core1Sink", 1)]

    # With enforce_ioc=True + add_fanout_local=True: MotorCtrl.PpInterFsm hits local Core0Bridge AND remote Core1DiagSwc
    proj_mix, _ = _build_ioc_test_project(
        tmp_path / "mix_fanout",
        enforce_ioc=True,
        add_fanout_local=True,
        add_queued_cross=False,
    )
    m_mix, _ = RteModelExtractor.extract(proj_mix)
    mc_mix = next(s for s in m_mix.swc_components if s.swc_type_name == "MotorCtrl")
    ep_mix = next(w for w in mc_mix.writes if w.port_name == "PpInterFsm")
    assert ep_mix.binding_kind == "INTER_SWC"
    assert ep_mix.shared_var_name == "Rte_MotorCtrl_PpInterFsm_State"
    assert ep_mix.ioc_targets == [("Rte_Ioc_Core1DiagSwc_RpInterFsm_State", None)]


def test_ioc_os_matching_diagnostics_and_sync(tmp_path):
    proj, _ = _build_ioc_test_project(tmp_path, enforce_ioc=True, add_n_to_1=True)
    svc = RteWorkbenchService(proj)

    # Settings round-trip
    settings = svc.read_rte_generation_settings()
    assert settings.enforce_ioc is True
    assert settings.ioc_return_value == "RTE_IOC"
    settings.ioc_return_value = "RTE_COM"
    svc.update_rte_generation_settings(settings)
    assert svc.read_rte_generation_settings().ioc_return_value == "RTE_COM"

    # Missing channels in Os/OsIoc trigger diagnostics
    diags = svc.collect_diagnostics()
    missing_diags = [d for d in diags if d.code == "RTE_IOC_CHANNEL_MISSING_IN_OS"]
    assert len(missing_diags) == 5
    assert all(d.solving_action_id == "sync_ioc_to_os" for d in missing_diags)

    # Snapshot + sync_ioc_to_os -> diagnostics become clean, OsIoc gets created, snapshot undo restores cleanly
    snap = snapshot_rte_config(proj.module_managers["Rte"].configuration, project=proj)
    mutated, msg = svc.apply_solving_action("sync_ioc_to_os")
    assert mutated is True and "5" in msg
    diags_after = svc.collect_diagnostics()
    assert not any(d.code.startswith("RTE_IOC_") for d in diags_after)

    os_cfg = proj.module_managers["Os"].configuration
    os_ioc = next(c for c in os_cfg.containers if c.short_name == "OsIoc")
    n1_comm = next(s for s in os_ioc.sub_containers if s.short_name == "Rte_Ioc_Core0Receiver_RpNto1_Val")
    snd_props = [s for s in n1_comm.sub_containers if s.definition_ref.endswith("/OsIocSenderProperties")]
    assert [int(s.parameter_values["OsIocSenderId"].value) for s in snd_props] == [0, 1]

    # Introduce app mismatch & queue length mismatch and verify diagnostics + repair
    q_comm = next(s for s in os_ioc.sub_containers if s.short_name == "Rte_Ioc_Core1Sink_RpQCmd_Cmd")
    _p(q_comm, "OsIocBufferLength", 99, "ECUC-INTEGER-PARAM-DEF")
    q_rcv = next(s for s in q_comm.sub_containers if s.definition_ref.endswith("/OsIocReceiverProperties"))
    _r(q_rcv, "OsIocReceivingOsApplicationRef", "/ActiveEcuC/Os/SystemApplication_OsCore0")
    mismatch_codes = {d.code for d in svc.collect_diagnostics()}
    assert {"RTE_IOC_APP_MISMATCH", "RTE_IOC_QUEUE_LENGTH_MISMATCH"} <= mismatch_codes
    assert svc.sync_ioc_channels_to_os(update_existing=True) == 1
    assert not any(d.code.startswith("RTE_IOC_") for d in svc.collect_diagnostics())

    # Undo restores original OsIoc state (no synced Rte_Ioc_* channels)
    restore_rte_config(proj.module_managers["Rte"].configuration, snap, project=proj)
    assert not any(
        s.short_name.startswith("Rte_Ioc_")
        for s in next(c for c in os_cfg.containers if c.short_name == "OsIoc").sub_containers
    )


def test_platform_gen_optional_ioc_h(tmp_path):
    proj, _ = _build_ioc_test_project(tmp_path, enforce_ioc=True, add_n_to_1=True)
    svc = RteWorkbenchService(proj)
    svc.sync_ioc_channels_to_os()

    out_default = tmp_path / "plat_def"
    rep_def = generate_platform_artifacts(proj, out_default, flat=False, include_comstack=False, include_vbrs=False)
    assert not (out_default / "Os/include/Ioc.h").exists()
    assert rep_def.generated_files

    out_ioc = tmp_path / "plat_ioc"
    rep_ioc = generate_platform_artifacts(
        proj,
        out_ioc,
        flat=False,
        include_comstack=False,
        include_vbrs=False,
        include_ioc=True,
    )
    ioc_h_path = out_ioc / "Os/include/Ioc.h"
    assert ioc_h_path in rep_ioc.generated_files
    ioc_txt = ioc_h_path.read_text(encoding="utf-8")
    assert "Std_ReturnType IocWrite_Rte_Ioc_Core1Sink_RpInfo_Info(const MotorInfo_Struct *data);" in ioc_txt
    assert "Std_ReturnType IocRead_Rte_Ioc_Core1Sink_RpInfo_Info(MotorInfo_Struct *data);" in ioc_txt
    assert "Std_ReturnType IocWrite_Rte_Ioc_Core1Sink_RpBytes_Buf(const DiagBytes8_Type data);" in ioc_txt
    assert "Std_ReturnType IocRead_Rte_Ioc_Core1Sink_RpBytes_Buf(DiagBytes8_Type data);" in ioc_txt
    assert "Std_ReturnType IocEmptyQueue_Rte_Ioc_Core1Sink_RpQCmd_Cmd(void);" in ioc_txt
    assert "Std_ReturnType IocSend_Rte_Ioc_Core1Sink_RpQCmd_Cmd(SigTrq_Type data);" in ioc_txt
    assert "Std_ReturnType IocReceive_Rte_Ioc_Core1Sink_RpQCmd_Cmd(SigTrq_Type *data);" in ioc_txt
    assert "Std_ReturnType IocWrite_Rte_Ioc_Core0Receiver_RpNto1_Val_0(SigTrq_Type data);" in ioc_txt
    assert "Std_ReturnType IocWrite_Rte_Ioc_Core0Receiver_RpNto1_Val_1(SigTrq_Type data);" in ioc_txt

    # render_ioc_h returns None when no OS or RTE IOC channels exist
    proj_plain, _, _ = build_phase23_project(tmp_path / "plain")
    assert render_ioc_h(proj_plain) is None


def test_ioc_clang_compile_and_runtime_execution(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not available")

    proj, proj_dir = _build_ioc_test_project(
        tmp_path,
        enforce_ioc=True,
        add_n_to_1=True,
        add_fanout_local=True,
        ioc_return_value="RTE_IOC",
    )
    svc = RteWorkbenchService(proj)
    svc.sync_ioc_channels_to_os()

    out = proj_dir / "gen_ioc"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected RTE errors: {rep.errors}"

    plat_rep = generate_platform_artifacts(
        proj,
        out,
        flat=False,
        include_comstack=False,
        include_vbrs=False,
        include_ioc=True,
    )
    assert (out / "Os/include/Ioc.h") in plat_rep.generated_files

    inc = out / "Rte/include"
    comp_inc = inc / "Components"
    src = out / "Rte/src"
    os_inc = out / "Os/include"
    stubs = tmp_path / "stubs"
    rte_mm_host = render_module_memmap_h("Rte", compiler="host", extra_sections=_rte_partition_sections(proj))
    _write_autosar_stubs(stubs, com_signals=("TrqMeas_Tx", "VcuCmd_Rx"), rte_memmap_text=rte_mm_host)
    (stubs / "ComM_MemMap.h").write_text(render_module_memmap_h("ComM", compiler="host"), encoding="utf-8")

    # Extend Os.h stub with OsTask_QCmd_Core1
    os_h = stubs / "Os.h"
    os_h.write_text(os_h.read_text(encoding="utf-8") + "\n#define OsTask_QCmd_Core1 ((TaskType)4U)\n", encoding="utf-8")

    # Verify generated C/H references Ioc.h and IocEmptyQueue
    c0_txt = (src / "Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    c1_txt = (src / "Rte_SystemApplication_OsCore1.c").read_text(encoding="utf-8")
    assert '#include "Ioc.h"' in c0_txt
    assert '#include "Ioc.h"' in c1_txt
    assert "(void)IocEmptyQueue_Rte_Ioc_Core1Sink_RpQCmd_Cmd();" in c1_txt

    # Also generate a second variant with RTE_COM return value to confirm RTE_E_COM_STOPPED mapping
    proj_com, proj_com_dir = _build_ioc_test_project(tmp_path / "com_ret", enforce_ioc=True, ioc_return_value="RTE_COM")
    out_com = proj_com_dir / "gen_com"
    RteSchMGenerator(proj_com, include_phase2_3=True).generate(out_com, flat=False)
    c0_com_txt = (out_com / "Rte/src/Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    assert "RTE_E_COM_STOPPED" in c0_com_txt

    ioc_impl_c = tmp_path / "ioc_runtime_stub.c"
    ioc_impl_c.write_text(
        dedent("""\
            #include <string.h>
            #include "Ioc.h"

            static MotorInfo_Struct g_ioc_info = {0U, 0U};
            static DiagBytes8_Type g_ioc_bytes = {0U};
            static FsmState_Type g_ioc_fsm = 0U;
            static SigTrq_Type g_ioc_nto1 = 0U;
            int g_ioc_nto1_last_sid = -1;

            static SigTrq_Type g_ioc_q[2] = {0U, 0U};
            static uint8 g_q_head = 0U, g_q_tail = 0U, g_q_count = 0U;
            static boolean g_q_lost = FALSE;
            int g_empty_queue_calls = 0;
            Std_ReturnType g_force_ioc_err = IOC_E_OK;

            Std_ReturnType IocWrite_Rte_Ioc_Core1Sink_RpInfo_Info(const MotorInfo_Struct *data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                g_ioc_info = *data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Core1Sink_RpInfo_Info(MotorInfo_Struct *data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                *data = g_ioc_info;
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Core1Sink_RpBytes_Buf(const DiagBytes8_Type data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                memcpy(g_ioc_bytes, data, sizeof(DiagBytes8_Type));
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Core1Sink_RpBytes_Buf(DiagBytes8_Type data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                memcpy(data, g_ioc_bytes, sizeof(DiagBytes8_Type));
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Core1DiagSwc_RpInterFsm_State(FsmState_Type data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                g_ioc_fsm = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Core1DiagSwc_RpInterFsm_State(FsmState_Type *data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                *data = g_ioc_fsm;
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Core0Receiver_RpNto1_Val_0(SigTrq_Type data) {
                g_ioc_nto1_last_sid = 0;
                g_ioc_nto1 = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocWrite_Rte_Ioc_Core0Receiver_RpNto1_Val_1(SigTrq_Type data) {
                g_ioc_nto1_last_sid = 1;
                g_ioc_nto1 = data;
                return IOC_E_OK;
            }
            Std_ReturnType IocRead_Rte_Ioc_Core0Receiver_RpNto1_Val(SigTrq_Type *data) {
                *data = g_ioc_nto1;
                return IOC_E_OK;
            }
            Std_ReturnType IocEmptyQueue_Rte_Ioc_Core1Sink_RpQCmd_Cmd(void) {
                g_empty_queue_calls++;
                g_q_head = 0U; g_q_tail = 0U; g_q_count = 0U; g_q_lost = FALSE;
                return IOC_E_OK;
            }
            Std_ReturnType IocSend_Rte_Ioc_Core1Sink_RpQCmd_Cmd(SigTrq_Type data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                if (g_q_count >= 2U) {
                    g_q_lost = TRUE;
                    return IOC_E_LIMIT;
                }
                g_ioc_q[g_q_tail] = data;
                g_q_tail = (uint8)((g_q_tail + 1U) % 2U);
                g_q_count++;
                return IOC_E_OK;
            }
            Std_ReturnType IocReceive_Rte_Ioc_Core1Sink_RpQCmd_Cmd(SigTrq_Type *data) {
                if (g_force_ioc_err != IOC_E_OK) { return g_force_ioc_err; }
                if (g_q_count == 0U) { return IOC_E_NO_DATA; }
                *data = g_ioc_q[g_q_head];
                g_q_head = (uint8)((g_q_head + 1U) % 2U);
                g_q_count--;
                if (g_q_lost != FALSE) {
                    g_q_lost = FALSE;
                    return IOC_E_LOST_DATA;
                }
                return IOC_E_OK;
            }
        """),
        encoding="utf-8",
    )

    swc_mc_c = tmp_path / "swc_motorctrl.c"
    swc_mc_c.write_text(
        dedent("""\
            #include "Components/Rte_MotorCtrl.h"

            FUNC(void, MotorCtrl_CODE) MotorCtrl_10ms(void) {}
            Std_ReturnType call_mc_write_fsm(FsmState_Type s) { return Rte_Write_PpInterFsm_State(s); }
        """),
        encoding="utf-8",
    )
    swc_c1d_c = tmp_path / "swc_core1diag.c"
    swc_c1d_c.write_text(
        dedent("""\
            #include "Components/Rte_Core1DiagSwc.h"

            FUNC(void, Core1DiagSwc_CODE) Core1Diag_10ms(void) {}
            Std_ReturnType call_c1d_read_fsm(FsmState_Type *s) { return Rte_Read_RpInterFsm_State(s); }
        """),
        encoding="utf-8",
    )
    swc_c0b_c = tmp_path / "swc_core0bridge.c"
    swc_c0b_c.write_text(
        dedent("""\
            #include "Components/Rte_Core0Bridge.h"

            FUNC(void, Core0Bridge_CODE) Core0Bridge_10ms(void) {}
            Std_ReturnType call_c0b_read_local_fsm(FsmState_Type *s) { return Rte_Read_RpLocalFsm_State(s); }
        """),
        encoding="utf-8",
    )
    swc_c1s_c = tmp_path / "swc_core1sink.c"
    swc_c1s_c.write_text(
        dedent("""\
            #include "Components/Rte_Core1Sink.h"

            FUNC(void, Core1Sink_CODE) Core1Sink_10ms(void) {}
            FUNC(void, Core1Sink_CODE) Core1Sink_OnQCmd(void) {}
        """),
        encoding="utf-8",
    )
    swc_c0r_c = tmp_path / "swc_core0receiver.c"
    swc_c0r_c.write_text(
        dedent("""\
            #include "Components/Rte_Core0Receiver.h"

            FUNC(void, Core0Receiver_CODE) Core0Receiver_10ms(void) {}
        """),
        encoding="utf-8",
    )

    driver_c = tmp_path / "ioc_driver.c"
    driver_c.write_text(
        dedent("""\
            #include <assert.h>
            #include <string.h>
            #include "Os.h"
            #include "Com.h"
            #include "Rte.h"
            #include "Rte_Main.h"
            #include "Rte_Type.h"
            #include "Ioc.h"

            extern Std_ReturnType Rte_Write_Core0Bridge_PpInfo_Info(P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_CORE0BRIDGE_APPL_DATA) data);
            extern Std_ReturnType Rte_Read_Core1Sink_RpInfo_Info(P2VAR(MotorInfo_Struct, AUTOMATIC, RTE_CORE1SINK_APPL_VAR) data);
            extern Std_ReturnType Rte_Write_Core0Bridge_PpBytes_Buf(DiagBytes8_Type data);
            extern Std_ReturnType Rte_Read_Core1Sink_RpBytes_Buf(DiagBytes8_Type data);
            extern Std_ReturnType Rte_Send_Core0Bridge_PpQCmd_Cmd(SigTrq_Type data);
            extern Std_ReturnType Rte_Receive_Core1Sink_RpQCmd_Cmd(P2VAR(SigTrq_Type, AUTOMATIC, RTE_CORE1SINK_APPL_VAR) data);
            extern Std_ReturnType Rte_Write_Core0Bridge_PpNto1A_Val(SigTrq_Type data);
            extern Std_ReturnType Rte_Write_Core1Sink_PpNto1B_Val(SigTrq_Type data);
            extern Std_ReturnType Rte_Read_Core0Receiver_RpNto1_Val(P2VAR(SigTrq_Type, AUTOMATIC, RTE_CORE0RECEIVER_APPL_VAR) data);

            extern Std_ReturnType call_mc_write_fsm(FsmState_Type s);
            extern Std_ReturnType call_c0b_read_local_fsm(FsmState_Type *s);
            extern Std_ReturnType call_c1d_read_fsm(FsmState_Type *s);

            extern int g_ioc_nto1_last_sid;
            extern int g_empty_queue_calls;
            extern Std_ReturnType g_force_ioc_err;

            static uint32 g_core_id = 0U;
            static int g_qcmd_activations = 0;

            uint32 GetCoreID(void) { return g_core_id; }
            void SuspendAllInterrupts(void) {}
            void ResumeAllInterrupts(void) {}
            void SuspendOSInterrupts(void) {}
            void ResumeOSInterrupts(void) {}
            void DisableAllInterrupts(void) {}
            void EnableAllInterrupts(void) {}
            Std_ReturnType ActivateTask(TaskType task_id) {
                if (task_id == OsTask_QCmd_Core1) { g_qcmd_activations++; }
                return E_OK;
            }
            Std_ReturnType SetEvent(TaskType task_id, EventMaskType mask) { (void)task_id; (void)mask; return E_OK; }
            Std_ReturnType WaitEvent(EventMaskType mask) { (void)mask; return E_OK; }
            Std_ReturnType GetEvent(TaskType task_id, EventMaskType *mask) { (void)task_id; *mask = 0U; return E_OK; }
            Std_ReturnType ClearEvent(EventMaskType mask) { (void)mask; return E_OK; }
            Std_ReturnType TerminateTask(void) { return E_OK; }
            Std_ReturnType SetRelAlarm(AlarmType a, TickType i, TickType c) { (void)a; (void)i; (void)c; return E_OK; }
            Std_ReturnType CancelAlarm(AlarmType a) { (void)a; return E_OK; }
            Std_ReturnType StartScheduleTableRel(uint32 s, TickType o) { (void)s; (void)o; return E_OK; }
            Std_ReturnType StopScheduleTable(uint32 s) { (void)s; return E_OK; }
            void GetResource(uint8 res) { (void)res; }
            void ReleaseResource(uint8 res) { (void)res; }
            void GetSpinlock(uint8 lock) { (void)lock; }
            void ReleaseSpinlock(uint8 lock) { (void)lock; }
            Std_ReturnType Com_SendSignal(Com_SignalIdType s, const void *d) { (void)s; (void)d; return E_OK; }
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType s, void *d) { (void)s; memset(d, 0, 2U); return E_OK; }
            FUNC(Std_ReturnType, RTE_CODE) ComM_RequestComMode(uint8 p, uint8 m) { (void)p; (void)m; return RTE_E_OK; }

            int main(void) {
                /* InitMemory on Core1 triggers IocEmptyQueue */
                g_core_id = 1U;
                Rte_InitMemory();
                assert(g_empty_queue_calls == 1);
                g_core_id = 0U;
                Rte_InitMemory();

                /* 1. Unqueued struct & array over IOC */
                MotorInfo_Struct in_info = { 888U, 5U };
                MotorInfo_Struct out_info = { 0U, 0U };
                assert(Rte_Write_Core0Bridge_PpInfo_Info(&in_info) == RTE_E_OK);
                assert(Rte_Read_Core1Sink_RpInfo_Info(&out_info) == RTE_E_OK);
                assert(out_info.Torque == 888U && out_info.State == 5U);

                DiagBytes8_Type in_bytes = {10U, 20U, 30U, 40U, 50U, 60U, 70U, 80U};
                DiagBytes8_Type out_bytes = {0U};
                assert(Rte_Write_Core0Bridge_PpBytes_Buf(in_bytes) == RTE_E_OK);
                assert(Rte_Read_Core1Sink_RpBytes_Buf(out_bytes) == RTE_E_OK);
                assert(out_bytes[0] == 10U && out_bytes[7] == 80U);

                /* 2. Mixed 1:N fan-out: local Core0 shared var + remote Core1 IOC */
                FsmState_Type local_fsm = 0U, remote_fsm = 0U;
                assert(call_mc_write_fsm(7U) == RTE_E_OK);
                assert(call_c0b_read_local_fsm(&local_fsm) == RTE_E_OK && local_fsm == 7U);
                assert(call_c1d_read_fsm(&remote_fsm) == RTE_E_OK && remote_fsm == 7U);

                /* 3. Unqueued N:1 IOC sender IDs */
                SigTrq_Type n1_val = 0U;
                assert(Rte_Write_Core0Bridge_PpNto1A_Val(111U) == RTE_E_OK);
                assert(g_ioc_nto1_last_sid == 0);
                assert(Rte_Read_Core0Receiver_RpNto1_Val(&n1_val) == RTE_E_OK && n1_val == 111U);
                assert(Rte_Write_Core1Sink_PpNto1B_Val(222U) == RTE_E_OK);
                assert(g_ioc_nto1_last_sid == 1);
                assert(Rte_Read_Core0Receiver_RpNto1_Val(&n1_val) == RTE_E_OK && n1_val == 222U);

                /* 4. Queued IOC + DATA-RECEIVED-EVENT + overflow/lost/no-data + error fallback */
                SigTrq_Type qv = 0U;
                assert(Rte_Receive_Core1Sink_RpQCmd_Cmd(&qv) == RTE_E_NO_DATA);
                assert(Rte_Send_Core0Bridge_PpQCmd_Cmd(11U) == RTE_E_OK);
                assert(Rte_Send_Core0Bridge_PpQCmd_Cmd(22U) == RTE_E_OK);
                assert(g_qcmd_activations == 2);
                assert(Rte_Send_Core0Bridge_PpQCmd_Cmd(33U) == RTE_E_LIMIT);
                assert(g_qcmd_activations == 2);

                assert(Rte_Receive_Core1Sink_RpQCmd_Cmd(&qv) == RTE_E_LOST_DATA && qv == 11U);
                assert(Rte_Receive_Core1Sink_RpQCmd_Cmd(&qv) == RTE_E_OK && qv == 22U);
                assert(Rte_Receive_Core1Sink_RpQCmd_Cmd(&qv) == RTE_E_NO_DATA);

                g_force_ioc_err = IOC_E_NOK;
                assert(Rte_Send_Core0Bridge_PpQCmd_Cmd(44U) == E_NOT_OK);
                assert(g_qcmd_activations == 2);
                assert(Rte_Read_Core1Sink_RpInfo_Info(&out_info) == E_NOT_OK);
                return 0;
            }
        """),
        encoding="utf-8",
    )

    exe = tmp_path / "ioc_runtime_bin"
    c_files = [
        str(src / "Rte.c"),
        str(src / "Rte_SystemApplication_OsCore0.c"),
        str(src / "Rte_SystemApplication_OsCore1.c"),
        str(ioc_impl_c),
        str(swc_mc_c),
        str(swc_c1d_c),
        str(swc_c0b_c),
        str(swc_c1s_c),
        str(swc_c0r_c),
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
            str(os_inc),
            "-I",
            str(stubs),
            *c_files,
            "-o",
            str(exe),
        ],
        capture_output=True,
        text=True,
    )
    assert comp.returncode == 0, f"clang IOC compile failed:\n{comp.stderr}"
    run_proc = subprocess.run([str(exe)], capture_output=True, text=True)
    assert run_proc.returncode == 0, f"IOC runtime binary failed:\n{run_proc.stderr}"
