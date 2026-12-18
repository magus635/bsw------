"""Tests for add-rte-core-api-parity: SWC parser extensions, PIM, IRV, Queued S/R, Event Dispatch, and StartApplication parity."""

import os
from pathlib import Path
import re
import shutil
import subprocess
from textwrap import dedent
from typing import Optional

import pytest

from autosar_configurator.core.davinci_importer import DaVinciProjectImporter
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator.platform_gen import (
    _rte_partition_sections,
    generate_platform_artifacts,
    render_module_memmap_h,
)
from autosar_configurator.generator.rte import RteModelExtractor, RteSchMGenerator, SwcSystemIndex
from autosar_configurator.generator.rte.renderers_phase23 import render_rte_type_h_full
from autosar_configurator.generator.rte.workbench_service import RteWorkbenchService
from tests.generator.test_rte_phase2_phase3 import (
    _c,
    _minimal_module_def_arxml,
    _mr,
    _p,
    _r,
    build_phase23_project,
)


SA_ROOT = Path("/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication")


def _inject_before(path: Path, anchor: str, snippet: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert anchor in text, f"Anchor {anchor!r} not found in {path}"
    path.write_text(text.replace(anchor, snippet + "\n" + anchor, 1), encoding="utf-8")


def _write_autosar_stubs(stub_dir: Path, *, com_signals=(), rte_memmap_text: Optional[str] = None):
    stub_dir.mkdir(parents=True, exist_ok=True)
    (stub_dir / "Platform_Types.h").write_text(
        dedent("""\
            #ifndef PLATFORM_TYPES_H
            #define PLATFORM_TYPES_H
            typedef unsigned char boolean;
            typedef unsigned char uint8;
            typedef unsigned short uint16;
            typedef unsigned int uint32;
            typedef unsigned long long uint64;
            typedef signed char sint8;
            typedef signed short sint16;
            typedef signed int sint32;
            typedef signed long long sint64;
            typedef float float32;
            typedef double float64;
            #ifndef TRUE
            # define TRUE ((boolean)1U)
            #endif
            #ifndef FALSE
            # define FALSE ((boolean)0U)
            #endif
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "Compiler.h").write_text(
        dedent("""\
            #ifndef COMPILER_H
            #define COMPILER_H
            #define AUTOMATIC
            #define STATIC static
            #define FUNC(rettype, memclass) rettype
            #define VAR(vartype, memclass) vartype
            #define P2VAR(ptrtype, memclass, ptrclass) ptrtype *
            #define P2CONST(ptrtype, memclass, ptrclass) const ptrtype *
            #define CONST(ctype, memclass) const ctype
            #define CONSTP2CONST(ptrtype, memclass, ptrclass) const ptrtype * const
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "Std_Types.h").write_text(
        dedent("""\
            #ifndef STD_TYPES_H
            #define STD_TYPES_H
            #include "Platform_Types.h"
            #include "Compiler.h"
            typedef uint8 Std_ReturnType;
            #ifndef E_OK
            # define E_OK ((Std_ReturnType)0U)
            #endif
            #ifndef E_NOT_OK
            # define E_NOT_OK ((Std_ReturnType)1U)
            #endif
            #ifndef NULL_PTR
            # define NULL_PTR ((void *)0)
            #endif
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "MemMap.h").write_text("/* stub MemMap */\n", encoding="utf-8")
    (stub_dir / "Rte_MemMap.h").write_text(
        rte_memmap_text
        if rte_memmap_text is not None
        else dedent("""\
            /* stub Rte_MemMap */
            #undef RTE_START_SEC_CODE
            #undef RTE_STOP_SEC_CODE
            #undef RTE_START_SEC_VAR_INIT_UNSPECIFIED
            #undef RTE_STOP_SEC_VAR_INIT_UNSPECIFIED
            #undef RTE_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
            #undef RTE_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
            #undef RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED
            #undef RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED
        """),
        encoding="utf-8",
    )
    (stub_dir / "Os.h").write_text(
        dedent("""\
            #ifndef OS_H
            #define OS_H
            #include "Std_Types.h"
            typedef uint32 TickType;
            typedef TickType *TickRefType;
            typedef uint32 EventMaskType;
            typedef uint8 TaskType;
            typedef uint8 AlarmType;
            #define TASK(name) void OsTaskFn_##name(void)
            #define OsCore0 (0U)
            #define OsCore1 (1U)
            #define OsTask_ApplicationInit_Core0 ((TaskType)0U)
            #define OsTask_10ms_Core0 ((TaskType)1U)
            #define OsTask_10ms_Core1 ((TaskType)2U)
            #define OsTask_Ext_Core0 ((TaskType)3U)
            #define OsAlarm_10ms_Core0 ((AlarmType)0U)
            #define Ev_VcuCmd ((EventMaskType)0x01U)
            #define Ev_Fast ((EventMaskType)0x02U)
            #define Ev_Slow ((EventMaskType)0x04U)
            uint32 GetCoreID(void);
            void SuspendAllInterrupts(void);
            void ResumeAllInterrupts(void);
            void SuspendOSInterrupts(void);
            void ResumeOSInterrupts(void);
            void DisableAllInterrupts(void);
            void EnableAllInterrupts(void);
            Std_ReturnType ActivateTask(TaskType task_id);
            Std_ReturnType SetEvent(TaskType task_id, EventMaskType mask);
            Std_ReturnType WaitEvent(EventMaskType mask);
            Std_ReturnType GetEvent(TaskType task_id, EventMaskType *mask);
            Std_ReturnType ClearEvent(EventMaskType mask);
            Std_ReturnType TerminateTask(void);
            Std_ReturnType SetRelAlarm(AlarmType alarm_id, TickType inc, TickType cycle);
            Std_ReturnType CancelAlarm(AlarmType alarm_id);
            Std_ReturnType StartScheduleTableRel(uint32 schtbl_id, TickType offset);
            Std_ReturnType StopScheduleTable(uint32 schtbl_id);
            void GetResource(uint8 res);
            void ReleaseResource(uint8 res);
            void GetSpinlock(uint8 lock);
            void ReleaseSpinlock(uint8 lock);
            #endif
        """),
        encoding="utf-8",
    )
    com_defs = "\n".join(
        f"#define ComConf_ComSignal_{name} ((Com_SignalIdType){idx}U)"
        for idx, name in enumerate(com_signals)
    )
    (stub_dir / "Com.h").write_text(
        dedent(f"""\
            #ifndef COM_H
            #define COM_H
            #include "Std_Types.h"
            typedef uint16 Com_SignalIdType;
            {com_defs}
            Std_ReturnType Com_SendSignal(Com_SignalIdType SignalId, const void *SignalDataPtr);
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType SignalId, void *SignalDataPtr);
            #endif
        """),
        encoding="utf-8",
    )


def _setup_core_parity_project(
    tmp_path: Path,
    *,
    qlen_scalar: int = 3,
    include_invalid_dre_task: bool = False,
):
    project, proj_dir, ws = build_phase23_project(tmp_path)
    sys_dir = proj_dir / "system"

    # Additional data types for array/composite tests already exist in DataTypes.arxml:
    # DiagBytes8_Type, MotorInfo_Struct, SigTrq_Type, FsmState_Type.
    pi_file = sys_dir / "Developer/PortInterfaces.arxml"
    _inject_before(
        pi_file,
        "</ELEMENTS>",
        dedent("""\
          <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_Speed</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
            <DATA-ELEMENTS><VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Val</SHORT-NAME>
              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
            </VARIABLE-DATA-PROTOTYPE></DATA-ELEMENTS>
          </SENDER-RECEIVER-INTERFACE>
          <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_QScalar</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
            <DATA-ELEMENTS><VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Val</SHORT-NAME>
              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                <SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>
              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
            </VARIABLE-DATA-PROTOTYPE></DATA-ELEMENTS>
          </SENDER-RECEIVER-INTERFACE>
          <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_QStruct</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
            <DATA-ELEMENTS><VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Info</SHORT-NAME>
              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                <SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>
              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
            </VARIABLE-DATA-PROTOTYPE></DATA-ELEMENTS>
          </SENDER-RECEIVER-INTERFACE>
          <SENDER-RECEIVER-INTERFACE><SHORT-NAME>If_QArray</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
            <DATA-ELEMENTS><VARIABLE-DATA-PROTOTYPE><SHORT-NAME>Buf</SHORT-NAME>
              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
            </VARIABLE-DATA-PROTOTYPE></DATA-ELEMENTS>
          </SENDER-RECEIVER-INTERFACE>
          <MODE-DECLARATION-GROUP><SHORT-NAME>SysModeGroup</SHORT-NAME>
            <INITIAL-MODE-REF DEST="MODE-DECLARATION">/PortInterfaces/SysModeGroup/INIT</INITIAL-MODE-REF>
            <MODE-DECLARATIONS>
              <MODE-DECLARATION><SHORT-NAME>INIT</SHORT-NAME></MODE-DECLARATION>
              <MODE-DECLARATION><SHORT-NAME>RUN</SHORT-NAME></MODE-DECLARATION>
              <MODE-DECLARATION><SHORT-NAME>SLEEP</SHORT-NAME></MODE-DECLARATION>
            </MODE-DECLARATIONS>
          </MODE-DECLARATION-GROUP>
          <MODE-SWITCH-INTERFACE><SHORT-NAME>If_SysMode</SHORT-NAME><IS-SERVICE>false</IS-SERVICE>
            <MODE-GROUP><SHORT-NAME>SysMode</SHORT-NAME>
              <TYPE-TREF DEST="MODE-DECLARATION-GROUP">/PortInterfaces/SysModeGroup</TYPE-TREF>
            </MODE-GROUP>
          </MODE-SWITCH-INTERFACE>
        """),
    )

    mc_file = sys_dir / "Developer/ComponentTypes/MotorCtrl.arxml"
    _inject_before(
        mc_file,
        "</PORTS>",
        dedent("""\
          <R-PORT-PROTOTYPE><SHORT-NAME>SigRP_Speed</SHORT-NAME>
            <REQUIRED-COM-SPECS><NONQUEUED-RECEIVER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Speed/Val</DATA-ELEMENT-REF>
              <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>0</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
            </NONQUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
            <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_Speed</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          <P-PORT-PROTOTYPE><SHORT-NAME>PpQScalar</SHORT-NAME>
            <PROVIDED-COM-SPECS><QUEUED-SENDER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</DATA-ELEMENT-REF>
            </QUEUED-SENDER-COM-SPEC></PROVIDED-COM-SPECS>
            <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QScalar</PROVIDED-INTERFACE-TREF>
          </P-PORT-PROTOTYPE>
          <P-PORT-PROTOTYPE><SHORT-NAME>PpQStruct</SHORT-NAME>
            <!-- Intentionally omit QUEUED-SENDER-COM-SPEC to verify SW-IMPL-POLICY=QUEUED propagation -->
            <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QStruct</PROVIDED-INTERFACE-TREF>
          </P-PORT-PROTOTYPE>
          <P-PORT-PROTOTYPE><SHORT-NAME>PpQArray</SHORT-NAME>
            <PROVIDED-COM-SPECS><QUEUED-SENDER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QArray/Buf</DATA-ELEMENT-REF>
            </QUEUED-SENDER-COM-SPEC></PROVIDED-COM-SPECS>
            <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QArray</PROVIDED-INTERFACE-TREF>
          </P-PORT-PROTOTYPE>
          <P-PORT-PROTOTYPE><SHORT-NAME>PpQUnconn</SHORT-NAME>
            <PROVIDED-COM-SPECS><QUEUED-SENDER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</DATA-ELEMENT-REF>
            </QUEUED-SENDER-COM-SPEC></PROVIDED-COM-SPECS>
            <PROVIDED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QScalar</PROVIDED-INTERFACE-TREF>
          </P-PORT-PROTOTYPE>
          <P-PORT-PROTOTYPE><SHORT-NAME>PpMode</SHORT-NAME>
            <PROVIDED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/PortInterfaces/If_SysMode</PROVIDED-INTERFACE-TREF>
          </P-PORT-PROTOTYPE>
        """),
    )

    extra_dre = ""
    if include_invalid_dre_task:
        extra_dre = dedent("""\
          <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_BrokenTask</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/MotorCtrl/MotorCtrl_IB/MotorCtrl_OnVcuCmd</START-ON-EVENT-REF>
            <DATA-IREF>
              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Proto_VcuCmd</CONTEXT-R-PORT-REF>
              <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_VcuCmd/Cmd</TARGET-DATA-ELEMENT-REF>
            </DATA-IREF>
          </DATA-RECEIVED-EVENT>
        """)

    mc_text = mc_file.read_text(encoding="utf-8")
    mc_text = mc_text.replace(
        "<SWC-INTERNAL-BEHAVIOR><SHORT-NAME>MotorCtrl_IB</SHORT-NAME>",
        dedent("""\
          <SWC-INTERNAL-BEHAVIOR><SHORT-NAME>MotorCtrl_IB</SHORT-NAME>
            <SUPPORTS-MULTIPLE-INSTANTIATION>true</SUPPORTS-MULTIPLE-INSTANTIATION>
            <AR-TYPED-PER-INSTANCE-MEMORYS>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>CounterPim</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/SigTrq_Type</TYPE-TREF>
                <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>42</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
              </VARIABLE-DATA-PROTOTYPE>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>StateStructPim</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
              </VARIABLE-DATA-PROTOTYPE>
            </AR-TYPED-PER-INSTANCE-MEMORYS>
            <PER-INSTANCE-MEMORYS>
              <PER-INSTANCE-MEMORY><SHORT-NAME>LegacyFlagPim</SHORT-NAME>
                <TYPE-DEFINITION>boolean</TYPE-DEFINITION>
              </PER-INSTANCE-MEMORY>
            </PER-INSTANCE-MEMORYS>
            <EXPLICIT-INTER-RUNNABLE-VARIABLES>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>ScalarIrv</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</TYPE-TREF>
                <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>7</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
              </VARIABLE-DATA-PROTOTYPE>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>StructIrv</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
              </VARIABLE-DATA-PROTOTYPE>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>ArrayIrv</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/DiagBytes8_Type</TYPE-TREF>
              </VARIABLE-DATA-PROTOTYPE>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>WriterOnlyStructIrv</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/MotorInfo_Struct</TYPE-TREF>
              </VARIABLE-DATA-PROTOTYPE>
            </EXPLICIT-INTER-RUNNABLE-VARIABLES>
            <IMPLICIT-INTER-RUNNABLE-VARIABLES>
              <VARIABLE-DATA-PROTOTYPE><SHORT-NAME>ImplCounterIrv</SHORT-NAME>
                <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</TYPE-TREF>
                <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>3</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
              </VARIABLE-DATA-PROTOTYPE>
            </IMPLICIT-INTER-RUNNABLE-VARIABLES>
        """),
        1,
    )
    mc_text = mc_text.replace(
        "</EVENTS>",
        dedent(f"""\
          <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_VcuCmd</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/MotorCtrl/MotorCtrl_IB/MotorCtrl_OnVcuCmd</START-ON-EVENT-REF>
            <DATA-IREF>
              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Proto_VcuCmd</CONTEXT-R-PORT-REF>
              <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_VcuCmd/Cmd</TARGET-DATA-ELEMENT-REF>
            </DATA-IREF>
          </DATA-RECEIVED-EVENT>
          <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_Speed</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/MotorCtrl/MotorCtrl_IB/MotorCtrl_OnSpeed</START-ON-EVENT-REF>
            <DATA-IREF>
              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Speed</CONTEXT-R-PORT-REF>
              <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Speed/Val</TARGET-DATA-ELEMENT-REF>
            </DATA-IREF>
          </DATA-RECEIVED-EVENT>
          {extra_dre}
          </EVENTS>
        """),
        1,
    )
    mc_text = mc_text.replace(
        "<RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_Init</SHORT-NAME><SYMBOL>MotorCtrl_Init</SYMBOL></RUNNABLE-ENTITY>",
        dedent("""\
          <RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_Init</SHORT-NAME><SYMBOL>MotorCtrl_Init</SYMBOL>
            <CAN-ENTER-EXCLUSIVE-AREA-REFS>
              <CAN-ENTER-EXCLUSIVE-AREA-REF DEST="EXCLUSIVE-AREA">/ComponentTypes/MotorCtrl/MotorCtrl_IB/EA_OnlyViaRef</CAN-ENTER-EXCLUSIVE-AREA-REF>
            </CAN-ENTER-EXCLUSIVE-AREA-REFS>
            <WRITTEN-LOCAL-VARIABLES>
              <VARIABLE-ACCESS><SHORT-NAME>WL_Scalar</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ScalarIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>WL_Struct</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/StructIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>WL_Array</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ArrayIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>WL_WriterOnly</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/WriterOnlyStructIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </WRITTEN-LOCAL-VARIABLES>
          </RUNNABLE-ENTITY>
        """),
        1,
    )
    mc_text = mc_text.replace(
        "<RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_10ms</SHORT-NAME><SYMBOL>MotorCtrl_10ms</SYMBOL></RUNNABLE-ENTITY>",
        dedent("""\
          <RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_10ms</SHORT-NAME><SYMBOL>MotorCtrl_10ms</SYMBOL>
            <DATA-READ-ACCESSS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ImpRead</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Proto_VcuCmd</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_VcuCmd/Cmd</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </DATA-READ-ACCESSS>
            <DATA-RECEIVE-POINT-BY-ARGUMENTS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpReadArg</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Speed</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Speed/Val</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </DATA-RECEIVE-POINT-BY-ARGUMENTS>
            <DATA-RECEIVE-POINT-BY-VALUES>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpReadVal</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigRP_Proto_VcuCmd</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_VcuCmd/Cmd</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </DATA-RECEIVE-POINT-BY-VALUES>
            <DATA-SEND-POINTS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpWrite</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQScalar</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpWriteFsm</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpInterFsm</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_FsmState/State</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpWriteQStruct</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQStruct</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QStruct/Info</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpWriteQArray</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQArray</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QArray/Buf</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ExpWriteQUnconn</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQUnconn</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </DATA-SEND-POINTS>
            <DATA-WRITE-ACCESSS>
              <VARIABLE-ACCESS><SHORT-NAME>DA_ImpWrite</SHORT-NAME><ACCESSED-VARIABLE><AUTOSAR-VARIABLE-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/SigPP_Proto_TrqMeas</PORT-PROTOTYPE-REF>
                <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_TrqMeas/Val</TARGET-DATA-PROTOTYPE-REF>
              </AUTOSAR-VARIABLE-IREF></ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </DATA-WRITE-ACCESSS>
            <MODE-SWITCH-POINTS>
              <MODE-SWITCH-POINT><SHORT-NAME>MS_Mode</SHORT-NAME>
                <MODE-GROUP-IREF>
                  <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpMode</CONTEXT-P-PORT-REF>
                  <MODE-GROUP-DECLARATION-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/PortInterfaces/If_SysMode/SysMode</MODE-GROUP-DECLARATION-REF>
                </MODE-GROUP-IREF>
              </MODE-SWITCH-POINT>
            </MODE-SWITCH-POINTS>
            <READ-LOCAL-VARIABLES>
              <VARIABLE-ACCESS><SHORT-NAME>RL_Scalar</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ScalarIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>RL_Struct</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/StructIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>RL_Array</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ArrayIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>RL_Impl</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ImplCounterIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </READ-LOCAL-VARIABLES>
            <WRITTEN-LOCAL-VARIABLES>
              <VARIABLE-ACCESS><SHORT-NAME>WL_Scalar_10ms</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ScalarIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
              <VARIABLE-ACCESS><SHORT-NAME>WL_Impl_10ms</SHORT-NAME><ACCESSED-VARIABLE>
                <LOCAL-VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/ComponentTypes/MotorCtrl/MotorCtrl_IB/ImplCounterIrv</LOCAL-VARIABLE-REF>
              </ACCESSED-VARIABLE></VARIABLE-ACCESS>
            </WRITTEN-LOCAL-VARIABLES>
          </RUNNABLE-ENTITY>
          <RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_OnVcuCmd</SHORT-NAME><SYMBOL>MotorCtrl_OnVcuCmd</SYMBOL></RUNNABLE-ENTITY>
          <RUNNABLE-ENTITY><SHORT-NAME>MotorCtrl_OnSpeed</SHORT-NAME><SYMBOL>MotorCtrl_OnSpeed</SYMBOL></RUNNABLE-ENTITY>
        """),
        1,
    )
    mc_file.write_text(mc_text, encoding="utf-8")

    c1_file = sys_dir / "Developer/ComponentTypes/Core1DiagSwc.arxml"
    c1_text = c1_file.read_text(encoding="utf-8")
    c1_text = c1_text.replace(
        "</PORTS>",
        dedent(f"""\
          <R-PORT-PROTOTYPE><SHORT-NAME>RpQScalar</SHORT-NAME>
            <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</DATA-ELEMENT-REF>
              <QUEUE-LENGTH>{qlen_scalar}</QUEUE-LENGTH>
            </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
            <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QScalar</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          <R-PORT-PROTOTYPE><SHORT-NAME>RpQStruct</SHORT-NAME>
            <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QStruct/Info</DATA-ELEMENT-REF>
              <QUEUE-LENGTH>2</QUEUE-LENGTH>
            </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
            <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QStruct</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          <R-PORT-PROTOTYPE><SHORT-NAME>RpQArray</SHORT-NAME>
            <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QArray/Buf</DATA-ELEMENT-REF>
              <QUEUE-LENGTH>2</QUEUE-LENGTH>
            </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
            <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QArray</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          <R-PORT-PROTOTYPE><SHORT-NAME>RpQUnconn</SHORT-NAME>
            <REQUIRED-COM-SPECS><QUEUED-RECEIVER-COM-SPEC>
              <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</DATA-ELEMENT-REF>
              <QUEUE-LENGTH>2</QUEUE-LENGTH>
            </QUEUED-RECEIVER-COM-SPEC></REQUIRED-COM-SPECS>
            <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_QScalar</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          <R-PORT-PROTOTYPE><SHORT-NAME>RpMode</SHORT-NAME>
            <REQUIRED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/PortInterfaces/If_SysMode</REQUIRED-INTERFACE-TREF>
          </R-PORT-PROTOTYPE>
          </PORTS>
        """),
        1,
    )
    c1_text = c1_text.replace(
        "</EVENTS>",
        dedent("""\
          <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_InterFsm</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/Core1DiagSwc/Core1DiagSwc_IB/Core1Diag_OnFsm</START-ON-EVENT-REF>
            <DATA-IREF>
              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpInterFsm</CONTEXT-R-PORT-REF>
              <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_FsmState/State</TARGET-DATA-ELEMENT-REF>
            </DATA-IREF>
          </DATA-RECEIVED-EVENT>
          <DATA-RECEIVED-EVENT><SHORT-NAME>Dre_QScalar</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/Core1DiagSwc/Core1DiagSwc_IB/Core1Diag_OnQScalar</START-ON-EVENT-REF>
            <DATA-IREF>
              <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpQScalar</CONTEXT-R-PORT-REF>
              <TARGET-DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_QScalar/Val</TARGET-DATA-ELEMENT-REF>
            </DATA-IREF>
          </DATA-RECEIVED-EVENT>
          <SWC-MODE-SWITCH-EVENT><SHORT-NAME>Mse_SysMode</SHORT-NAME>
            <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/ComponentTypes/Core1DiagSwc/Core1DiagSwc_IB/Core1Diag_OnMode</START-ON-EVENT-REF>
            <ACTIVATION>ON-ENTRY</ACTIVATION>
            <MODE-IREF>
              <CONTEXT-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpMode</CONTEXT-PORT-REF>
              <CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/PortInterfaces/If_SysMode/SysMode</CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF>
              <TARGET-MODE-DECLARATION-REF DEST="MODE-DECLARATION">/PortInterfaces/SysModeGroup/RUN</TARGET-MODE-DECLARATION-REF>
            </MODE-IREF>
          </SWC-MODE-SWITCH-EVENT>
          </EVENTS>
        """),
        1,
    )
    c1_text = c1_text.replace(
        "</RUNNABLES>",
        dedent("""\
          <RUNNABLE-ENTITY><SHORT-NAME>Core1Diag_OnFsm</SHORT-NAME><SYMBOL>Core1Diag_OnFsm</SYMBOL></RUNNABLE-ENTITY>
          <RUNNABLE-ENTITY><SHORT-NAME>Core1Diag_OnQScalar</SHORT-NAME><SYMBOL>Core1Diag_OnQScalar</SYMBOL></RUNNABLE-ENTITY>
          <RUNNABLE-ENTITY><SHORT-NAME>Core1Diag_OnMode</SHORT-NAME><SYMBOL>Core1Diag_OnMode</SYMBOL></RUNNABLE-ENTITY>
          </RUNNABLES>
        """),
        1,
    )
    c1_file.write_text(c1_text, encoding="utf-8")

    # Assembly connectors for queued & mode ports in FlatExtract.arxml
    flat_file = sys_dir / "System/FlatExtract.arxml"
    _inject_before(
        flat_file,
        "</CONNECTORS>",
        dedent("""\
          <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>MC_QScalar_C1</SHORT-NAME>
            <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/MotorCtrl</CONTEXT-COMPONENT-REF>
              <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQScalar</TARGET-P-PORT-REF>
            </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
            <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/Core1DiagSwc</CONTEXT-COMPONENT-REF>
              <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpQScalar</TARGET-R-PORT-REF>
            </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
          </ASSEMBLY-SW-CONNECTOR>
          <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>MC_QStruct_C1</SHORT-NAME>
            <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/MotorCtrl</CONTEXT-COMPONENT-REF>
              <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQStruct</TARGET-P-PORT-REF>
            </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
            <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/Core1DiagSwc</CONTEXT-COMPONENT-REF>
              <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpQStruct</TARGET-R-PORT-REF>
            </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
          </ASSEMBLY-SW-CONNECTOR>
          <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>MC_QArray_C1</SHORT-NAME>
            <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/MotorCtrl</CONTEXT-COMPONENT-REF>
              <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpQArray</TARGET-P-PORT-REF>
            </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
            <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/Core1DiagSwc</CONTEXT-COMPONENT-REF>
              <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpQArray</TARGET-R-PORT-REF>
            </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
          </ASSEMBLY-SW-CONNECTOR>
          <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>MC_Mode_C1</SHORT-NAME>
            <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/MotorCtrl</CONTEXT-COMPONENT-REF>
              <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/ComponentTypes/MotorCtrl/PpMode</TARGET-P-PORT-REF>
            </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
            <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
              <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/COM/COMPOSITIONTYPE/Core1DiagSwc</CONTEXT-COMPONENT-REF>
              <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/Core1DiagSwc/RpMode</TARGET-R-PORT-REF>
            </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
          </ASSEMBLY-SW-CONNECTOR>
        """),
    )

    # Extend Os with EXTENDED task + Speed ComSignal, and bind DRE / ModeSwitch events in Rte ECUC
    os_cfg = project.module_managers["Os"].configuration
    t_ext = _c(os_cfg, "OsTask_Ext_Core0", "/MICROSAR/Os/OsTask")
    _p(t_ext, "OsTaskPriority", 30, "ECUC-INTEGER-PARAM-DEF")
    _p(t_ext, "OsTaskType", "EXTENDED", "ECUC-ENUMERATION-PARAM-DEF")
    _mr(t_ext, "OsTaskEventRef", ["/ActiveEcuC/Os/Ev_VcuCmd"])
    app0 = next(c for c in os_cfg.containers if c.short_name == "SystemApplication_OsCore0")
    app0.add_multi_reference_value("OsAppTaskRef", "/ActiveEcuC/Os/OsTask_Ext_Core0", "/MICROSAR/Os/OsApplication/OsAppTaskRef", 2)

    com_cfg = project.module_managers["Com"].configuration
    com_sub = next(c for c in com_cfg.containers if c.short_name == "ComConfig")
    sig_spd = _c(com_sub, "Speed_Rx", "/MICROSAR/Com/ComConfig/ComSignal")
    _p(sig_spd, "ComSignalDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")

    rte_cfg = project.module_managers["Rte"].configuration
    mc_ecuc = next(c for c in rte_cfg.containers if c.short_name == "MotorCtrl_EcuSwComposition")

    # Map Init_MotorCtrl -> OsTask_ApplicationInit_Core0, DREs -> tasks
    m_init = _c(mc_ecuc, "Init_MotorCtrl", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_init, "RteEventRef", "/ComponentTypes/MotorCtrl/MotorCtrl_IB/Init_MotorCtrl", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="INIT-EVENT")
    _r(m_init, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_ApplicationInit_Core0")

    m_vcu = _c(mc_ecuc, "Dre_VcuCmd", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_vcu, "RteEventRef", "/ComponentTypes/MotorCtrl/MotorCtrl_IB/Dre_VcuCmd", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="DATA-RECEIVED-EVENT")
    _r(m_vcu, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_Ext_Core0")
    _r(m_vcu, "RteUsedOsEventRef", "/ActiveEcuC/Os/Ev_VcuCmd")

    m_spd = _c(mc_ecuc, "Dre_Speed", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
    _r(m_spd, "RteEventRef", "/ComponentTypes/MotorCtrl/MotorCtrl_IB/Dre_Speed", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="DATA-RECEIVED-EVENT")
    _r(m_spd, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core0")

    if include_invalid_dre_task:
        m_bad = _c(mc_ecuc, "Dre_BrokenTask", "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
        _r(m_bad, "RteEventRef", "/ComponentTypes/MotorCtrl/MotorCtrl_IB/Dre_BrokenTask", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="DATA-RECEIVED-EVENT")
        _r(m_bad, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_NonExistent")

    c1_ecuc = next(c for c in rte_cfg.containers if c.short_name == "Core1DiagSwc_EcuSwComposition")
    for ev_name in ("Dre_InterFsm", "Dre_QScalar", "Mse_SysMode"):
        dest_t = "SWC-MODE-SWITCH-EVENT" if ev_name.startswith("Mse_") else "DATA-RECEIVED-EVENT"
        mp_c = _c(c1_ecuc, ev_name, "/MICROSAR/Rte/RteSwComponentInstance/RteEventToTaskMapping")
        _r(mp_c, "RteEventRef", f"/ComponentTypes/Core1DiagSwc/Core1DiagSwc_IB/{ev_name}", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest=dest_t)
        _r(mp_c, "RteMappedToTaskRef", "/ActiveEcuC/Os/OsTask_10ms_Core1")

    svc = RteWorkbenchService(project)
    svc.auto_match_data_mappings()
    svc.set_data_mapping("MotorCtrl", "SigRP_Proto_VcuCmd", "VcuCmd_Rx", direction="RX")
    svc.set_data_mapping("MotorCtrl", "SigRP_Speed", "Speed_Rx", direction="RX")
    svc.auto_connect_service_ports()
    ws.save_project()
    return project, proj_dir, ws


def test_parser_explicit_implicit_queued_pim_irv_and_events(tmp_path):
    project, proj_dir, _ = _setup_core_parity_project(tmp_path)
    idx = SwcSystemIndex.load_directory(proj_dir / "system")

    mc = idx.swc_types_by_name["MotorCtrl"]
    assert mc.supports_multiple_instantiation is True

    # Explicit vs Implicit separation & helper properties
    mc_10ms = next(r for r in mc.runnables if r.short_name == "MotorCtrl_10ms")
    read_kinds = {a.port_ref.split("/")[-1]: a for a in mc_10ms.reads}
    write_kinds = {a.port_ref.split("/")[-1]: a for a in mc_10ms.writes}
    assert read_kinds["SigRP_Speed"].access_kind == "READ_EXPLICIT"
    assert read_kinds["SigRP_Speed"].is_explicit is True and read_kinds["SigRP_Speed"].is_implicit is False
    assert any(a.access_kind == "READ_IMPLICIT" and a.is_implicit for a in mc_10ms.reads)
    assert any(a.access_kind == "READ_EXPLICIT" and a.is_explicit for a in mc_10ms.reads if a.port_ref.endswith("/SigRP_Proto_VcuCmd"))
    assert write_kinds["PpQScalar"].access_kind == "WRITE_EXPLICIT"
    assert write_kinds["PpQScalar"].is_explicit is True
    assert write_kinds["SigPP_Proto_TrqMeas"].access_kind == "WRITE_IMPLICIT"
    assert write_kinds["SigPP_Proto_TrqMeas"].is_implicit is True

    # Queued port parsing via both ComSpec and SW-IMPL-POLICY=QUEUED
    assert mc.ports["PpQScalar"].is_queued is True
    assert mc.ports["PpQStruct"].is_queued is True  # SW-IMPL-POLICY=QUEUED without ComSpec
    assert mc.ports["PpQArray"].is_queued is True
    c1 = idx.swc_types_by_name["Core1DiagSwc"]
    assert c1.ports["RpQScalar"].is_queued is True
    assert c1.ports["RpQScalar"].queue_length_by_de["Val"] == 3

    # PIMs (AR-typed + legacy) and IRVs (explicit + implicit)
    pims = {p.short_name: p for p in mc.pims}
    assert set(pims) == {"CounterPim", "StateStructPim", "LegacyFlagPim"}
    assert pims["CounterPim"].is_ar_typed is True and pims["CounterPim"].init_value == "42"
    assert pims["LegacyFlagPim"].is_ar_typed is False and pims["LegacyFlagPim"].type_decl == "boolean"

    irvs = {i.short_name: i for i in mc.irvs}
    assert irvs["ScalarIrv"].is_implicit is False and irvs["ScalarIrv"].init_value == "7"
    assert irvs["ImplCounterIrv"].is_implicit is True and irvs["ImplCounterIrv"].init_value == "3"
    mc_init = next(r for r in mc.runnables if r.short_name == "MotorCtrl_Init")
    assert set(mc_init.irv_writes) >= {"ScalarIrv", "StructIrv", "ArrayIrv", "WriterOnlyStructIrv"}
    assert set(mc_10ms.irv_reads) >= {"ScalarIrv", "StructIrv", "ArrayIrv", "ImplCounterIrv"}

    # CAN-ENTER-EXCLUSIVE-AREA-REFS + Events
    assert "/ComponentTypes/MotorCtrl/MotorCtrl_IB/EA_OnlyViaRef" in mc_init.exclusive_area_refs
    dre_vcu = next(e for e in mc.events if e.short_name == "Dre_VcuCmd")
    assert dre_vcu.event_kind == "DATA-RECEIVED-EVENT"
    assert dre_vcu.port_ref.endswith("/SigRP_Proto_VcuCmd")
    assert dre_vcu.data_elem_ref.endswith("/Cmd")
    mse = next(e for e in c1.events if e.short_name == "Mse_SysMode")
    assert mse.event_kind == "SWC-MODE-SWITCH-EVENT"
    assert mse.port_ref.endswith("/RpMode")
    assert mse.mode_group_ref.endswith("/SysMode")
    assert mse.mode_decl_ref.endswith("/RUN")

    # Extractor must expose EA_OnlyViaRef on SwcComponentModel even without an IB <EXCLUSIVE-AREA> block
    model, _ = RteModelExtractor.extract(project)
    mc_model = next(s for s in model.swc_components if s.swc_type_name == "MotorCtrl")
    assert any(ea.short_name == "EA_OnlyViaRef" for ea in mc_model.exclusive_areas)


def test_pim_and_irv_generation(tmp_path):
    project, proj_dir, _ = _setup_core_parity_project(tmp_path)
    out = proj_dir / "gen_pim_irv"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out, flat=False)
    assert report.ok, f"Unexpected errors: {report.errors}"

    inc = out / "Rte/include"
    src = out / "Rte/src"

    cfg_h = (inc / "Rte_Compiler_Cfg.h").read_text(encoding="utf-8")
    assert "# define RTE_VAR_DEFAULT_RTE_PIM_GROUP" in cfg_h

    mc_h = (inc / "Components/Rte_MotorCtrl.h").read_text(encoding="utf-8")
    # PIM declarations, MemMap section guards, and pointer macros
    assert "# ifndef RTE_MICROSAR_PIM_EXPORT" in mc_h
    assert "#  define RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED" in mc_h
    assert "#  define RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED" in mc_h
    assert "extern VAR(SigTrq_Type, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_MotorCtrl_CounterPim;" in mc_h
    assert "extern VAR(MotorInfo_Struct, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_MotorCtrl_StateStructPim;" in mc_h
    assert "extern VAR(boolean, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_MotorCtrl_LegacyFlagPim;" in mc_h
    assert "#  define Rte_Pim_CounterPim() (&Rte_MotorCtrl_CounterPim)" in mc_h
    assert "#  define Rte_Pim_StateStructPim() (&Rte_MotorCtrl_StateStructPim)" in mc_h
    assert "#  define Rte_Pim_LegacyFlagPim() (&Rte_MotorCtrl_LegacyFlagPim)" in mc_h

    # Scalar + Composite + Writer-only IRV declarations and accessors
    assert "extern VAR(uint16, RTE_VAR_INIT) Rte_Irv_MotorCtrl_ScalarIrv;" in mc_h
    assert "#  define Rte_IrvRead_MotorCtrl_10ms_ScalarIrv() Rte_Irv_MotorCtrl_ScalarIrv" in mc_h
    assert "#  define Rte_IrvWrite_MotorCtrl_Init_ScalarIrv(data) (Rte_Irv_MotorCtrl_ScalarIrv = (data))" in mc_h
    assert "FUNC(MotorInfo_Struct, RTE_CODE) Rte_IrvRead_MotorCtrl_MotorCtrl_10ms_StructIrv(void);" in mc_h
    assert "#  define Rte_IrvRead_MotorCtrl_10ms_StructIrv Rte_IrvRead_MotorCtrl_MotorCtrl_10ms_StructIrv" in mc_h
    assert (
        "FUNC(void, RTE_CODE) Rte_IrvWrite_MotorCtrl_MotorCtrl_Init_StructIrv("
        "P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_MOTORCTRL_APPL_DATA) data);"
    ) in mc_h
    assert "#  define Rte_IrvWrite_MotorCtrl_Init_StructIrv Rte_IrvWrite_MotorCtrl_MotorCtrl_Init_StructIrv" in mc_h
    assert "#  define Rte_IrvWrite_MotorCtrl_Init_WriterOnlyStructIrv Rte_IrvWrite_MotorCtrl_MotorCtrl_Init_WriterOnlyStructIrv" in mc_h
    assert "FUNC(void, RTE_CODE) Rte_IrvRead_MotorCtrl_MotorCtrl_10ms_ArrayIrv(DiagBytes8_Type data);" in mc_h
    assert "FUNC(void, RTE_CODE) Rte_IrvWrite_MotorCtrl_MotorCtrl_Init_ArrayIrv(DiagBytes8_Type data);" in mc_h
    assert "#  define Rte_Enter_EA_OnlyViaRef() SuspendAllInterrupts()" in mc_h

    core0_c = (src / "Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    assert "#define RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED" in core0_c
    assert "VAR(SigTrq_Type, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_MotorCtrl_CounterPim = 42U;" in core0_c
    assert "VAR(boolean, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_MotorCtrl_LegacyFlagPim;" in core0_c
    assert "VAR(uint16, RTE_VAR_INIT) Rte_Irv_MotorCtrl_ScalarIrv = 7U;" in core0_c
    assert "Rte_Irv_MotorCtrl_ScalarIrv = 7U;" in core0_c
    assert "SuspendAllInterrupts();" in core0_c and "ResumeAllInterrupts();" in core0_c

    rte_c = (src / "Rte.c").read_text(encoding="utf-8")
    assert "Rte_InitMemory_SystemApplication_OsCore0();" in rte_c
    assert "Rte_InitState = RTE_STATE_UNINIT;" in rte_c


def test_queued_sr_generation_and_invalid_queue_length_diagnostic(tmp_path):
    # 1. Valid queued S/R generation
    project, proj_dir, _ = _setup_core_parity_project(tmp_path / "valid", qlen_scalar=3)
    out = proj_dir / "gen_queued"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out, flat=False)
    assert report.ok, f"Unexpected errors: {report.errors}"

    inc = out / "Rte/include"
    src = out / "Rte/src"
    rte_type_h = (inc / "Rte_Type.h").read_text(encoding="utf-8")
    assert "# ifdef RTE_CORE" in rte_type_h
    assert "SigTrq_Type buf[3];" in rte_type_h
    assert "MotorInfo_Struct buf[2];" in rte_type_h
    assert "DiagBytes8_Type buf[2];" in rte_type_h

    mc_h = (inc / "Components/Rte_MotorCtrl.h").read_text(encoding="utf-8")
    c1_h = (inc / "Components/Rte_Core1DiagSwc.h").read_text(encoding="utf-8")
    assert "FUNC(Std_ReturnType, RTE_CODE) Rte_Send_MotorCtrl_PpQScalar_Val(SigTrq_Type data);" in mc_h
    assert "FUNC(Std_ReturnType, RTE_CODE) Rte_Send_MotorCtrl_PpQStruct_Info(P2CONST(MotorInfo_Struct, AUTOMATIC, RTE_MOTORCTRL_APPL_DATA) data);" in mc_h
    assert "#  define Rte_Send_PpQScalar_Val Rte_Send_MotorCtrl_PpQScalar_Val" in mc_h
    assert "#  define Rte_Send_MotorCtrl_PpQUnconn_Val(data) ((void)(data), (Std_ReturnType)RTE_E_OK)" in mc_h
    assert "FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_Core1DiagSwc_RpQScalar_Val(P2VAR(SigTrq_Type, AUTOMATIC, RTE_CORE1DIAGSWC_APPL_VAR) data);" in c1_h
    assert "#  define Rte_Receive_RpQScalar_Val Rte_Receive_Core1DiagSwc_RpQScalar_Val" in c1_h
    assert "#  define Rte_Receive_Core1DiagSwc_RpQUnconn_Val(data) (*(data) = (0U), ((Std_ReturnType)RTE_E_UNCONNECTED))" in c1_h

    core0_c = (src / "Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    core1_c = (src / "Rte_SystemApplication_OsCore1.c").read_text(encoding="utf-8")
    assert "ret = RTE_E_LIMIT;" in core0_c
    assert "Rte_Q_MotorCtrl_PpQScalar_Val.overflow = FALSE;" in core0_c
    assert "ret = RTE_E_NO_DATA;" in core1_c
    assert "ret = RTE_E_LOST_DATA;" in core1_c

    rte_c = (src / "Rte.c").read_text(encoding="utf-8")
    assert "Rte_InitMemory_SystemApplication_OsCore0();" in rte_c

    # 2. Invalid QUEUE-LENGTH <= 0 -> diagnostic error and no zero-length array
    bad_proj, bad_dir, _ = _setup_core_parity_project(tmp_path / "invalid_qlen", qlen_scalar=0)
    bad_out = bad_dir / "gen_bad"
    bad_report = RteSchMGenerator(bad_proj, include_phase2_3=True).generate(bad_out, flat=False)
    assert not bad_report.ok
    assert any("QUEUE-LENGTH=0" in e for e in bad_report.errors)
    assert not (bad_out / "Rte/include/Rte_Type.h").exists()
    bad_model, _ = RteModelExtractor.extract(bad_proj)
    assert bad_model is not None
    assert not any(qb.queue_length <= 0 for qb in bad_model.queue_buffers)
    assert "buf[0]" not in render_rte_type_h_full(bad_model)

    diags = RteWorkbenchService(bad_proj).collect_diagnostics()
    assert any(
        d.code == "QUEUED_SR_INVALID_LENGTH" and d.severity == "error" and d.workbench_tab == 3
        for d in diags
    )


def test_event_driven_dispatch_com_callback_and_diagnostics(tmp_path):
    # 1. Baseline build_phase23_project has NO mapped COM DRE -> minimal Rte_Cbk.h
    base_proj, base_dir, _ = build_phase23_project(tmp_path / "base")
    base_out = base_dir / "gen_base"
    base_rep = RteSchMGenerator(base_proj, include_phase2_3=True).generate(base_out, flat=False)
    assert base_rep.ok
    base_cbk = (base_out / "Rte/include/Rte_Cbk.h").read_text(encoding="utf-8")
    assert "Rte_COMCbk_" not in base_cbk

    # 2. Full event-driven project (COM DRE + Intra-ECU DRE + ModeSwitch + invalid DRE task warning)
    proj, proj_dir, _ = _setup_core_parity_project(tmp_path / "events", include_invalid_dre_task=True)
    out = proj_dir / "gen_events"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected errors: {rep.errors}"

    cbk_h = (out / "Rte/include/Rte_Cbk.h").read_text(encoding="utf-8")
    assert "FUNC(void, RTE_CODE) Rte_COMCbk_VcuCmd_Rx(void);" in cbk_h
    assert "FUNC(void, RTE_CODE) Rte_COMCbk_Speed_Rx(void);" in cbk_h

    rte_c = (out / "Rte/src/Rte.c").read_text(encoding="utf-8")
    assert "FUNC(void, RTE_CODE) Rte_COMCbk_VcuCmd_Rx(void)" in rte_c
    assert "(void)SetEvent(OsTask_Ext_Core0, Ev_VcuCmd);" in rte_c
    assert "FUNC(void, RTE_CODE) Rte_COMCbk_Speed_Rx(void)" in rte_c
    assert "(void)ActivateTask(OsTask_10ms_Core0);" in rte_c

    core0_c = (out / "Rte/src/Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    assert "Rte_Write_MotorCtrl_PpInterFsm_State" in core0_c
    assert "(void)ActivateTask(OsTask_10ms_Core1);" in core0_c
    assert "Rte_Switch_MotorCtrl_PpMode_SysMode" in core0_c
    assert "Rte_GetInternalModeIndex_Rte_ModeType_SysModeGroup" in rte_c
    ext_body = core0_c.split("TASK(OsTask_Ext_Core0)")[1].split("TASK(")[0]
    assert "(void)WaitEvent(Ev_VcuCmd);" in ext_body
    assert "if ((ev & Ev_VcuCmd) != 0U)" in ext_body and "MotorCtrl_OnVcuCmd();" in ext_body

    core1_c = (out / "Rte/src/Rte_SystemApplication_OsCore1.c").read_text(encoding="utf-8")
    t10_body = core1_c.split("TASK(OsTask_10ms_Core1)")[1]
    for sym in ("Core1Diag_OnFsm();", "Core1Diag_OnQScalar();", "Core1Diag_OnMode();"):
        assert sym in t10_body

    diags = RteWorkbenchService(proj).collect_diagnostics()
    assert any(
        d.code == "DRE_INVALID_TASK"
        and d.severity == "warning"
        and d.workbench_tab == 2
        and d.parameter_name == "RteMappedToTaskRef"
        for d in diags
    )


def test_full_e2e_clang_strict_syntax_and_runtime_behavior(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not available")

    proj, proj_dir, _ = _setup_core_parity_project(tmp_path, qlen_scalar=3)
    out = proj_dir / "gen_e2e"
    rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rep.ok, f"Unexpected errors: {rep.errors}"

    inc = out / "Rte/include"
    comp_inc = inc / "Components"
    src = out / "Rte/src"
    stubs = tmp_path / "stubs"
    rte_mm_host = render_module_memmap_h("Rte", compiler="host", extra_sections=_rte_partition_sections(proj))
    _write_autosar_stubs(stubs, com_signals=("TrqMeas_Tx", "VcuCmd_Rx", "Speed_Rx"), rte_memmap_text=rte_mm_host)
    (stubs / "ComM_MemMap.h").write_text(render_module_memmap_h("ComM", compiler="host"), encoding="utf-8")

    mc_c = tmp_path / "swc_motorctrl.c"
    mc_c.write_text(
        dedent("""\
            #include <assert.h>
            #include "Components/Rte_MotorCtrl.h"

            FUNC(void, MotorCtrl_CODE) MotorCtrl_Init(void) {}
            FUNC(void, MotorCtrl_CODE) MotorCtrl_10ms(void) {}
            FUNC(void, MotorCtrl_CODE) MotorCtrl_OnVcuCmd(void) {}
            FUNC(void, MotorCtrl_CODE) MotorCtrl_OnSpeed(void) {}

            void swc_mc_verify_pim_irv(void) {
                Rte_Enter_EA_OnlyViaRef();
                Rte_Exit_EA_OnlyViaRef();

                assert(*Rte_Pim_CounterPim() == 42U);
                *Rte_Pim_CounterPim() = 99U;
                assert(*Rte_Pim_CounterPim() == 99U);
                Rte_Pim_StateStructPim()->Torque = 777U;
                assert(Rte_Pim_StateStructPim()->Torque == 777U);

                assert(Rte_IrvRead_MotorCtrl_10ms_ScalarIrv() == 7U);
                Rte_IrvWrite_MotorCtrl_Init_ScalarIrv(123U);
                assert(Rte_IrvRead_MotorCtrl_10ms_ScalarIrv() == 123U);

                MotorInfo_Struct ms = { 555U, 2U };
                MotorInfo_Struct ms_out;
                Rte_IrvWrite_MotorCtrl_Init_StructIrv(&ms);
                ms_out = Rte_IrvRead_MotorCtrl_10ms_StructIrv();
                assert(ms_out.Torque == 555U && ms_out.State == 2U);

                DiagBytes8_Type arr_in = {1U, 2U, 3U, 4U, 5U, 6U, 7U, 8U};
                DiagBytes8_Type arr_out = {0};
                Rte_IrvWrite_MotorCtrl_Init_ArrayIrv(arr_in);
                Rte_IrvRead_MotorCtrl_10ms_ArrayIrv(arr_out);
                assert(arr_out[0] == 1U && arr_out[7] == 8U);
            }

            Std_ReturnType swc_mc_send_scalar(SigTrq_Type v) { return Rte_Send_PpQScalar_Val(v); }
            Std_ReturnType swc_mc_send_struct(const MotorInfo_Struct *p) { return Rte_Send_PpQStruct_Info(p); }
            Std_ReturnType swc_mc_send_array(DiagBytes8_Type a) { return Rte_Send_PpQArray_Buf(a); }
            Std_ReturnType swc_mc_write_fsm(FsmState_Type s) { return Rte_Write_PpInterFsm_State(s); }
            Std_ReturnType swc_mc_switch_mode(void) { return Rte_Switch_PpMode_SysMode(RTE_MODE_SysModeGroup_RUN); }
            Std_ReturnType swc_mc_switch_mode_val(uint8 m) { return Rte_Switch_PpMode_SysMode(m); }
        """),
        encoding="utf-8",
    )

    c1_c = tmp_path / "swc_core1diag.c"
    c1_c.write_text(
        dedent("""\
            #include "Components/Rte_Core1DiagSwc.h"

            FUNC(void, Core1DiagSwc_CODE) Core1Diag_10ms(void) {}
            FUNC(void, Core1DiagSwc_CODE) Core1Diag_OnFsm(void) {}
            FUNC(void, Core1DiagSwc_CODE) Core1Diag_OnQScalar(void) {}
            FUNC(void, Core1DiagSwc_CODE) Core1Diag_OnMode(void) {}

            Std_ReturnType swc_c1_recv_scalar(SigTrq_Type *p) { return Rte_Receive_RpQScalar_Val(p); }
            Std_ReturnType swc_c1_recv_struct(MotorInfo_Struct *p) { return Rte_Receive_RpQStruct_Info(p); }
            Std_ReturnType swc_c1_recv_array(DiagBytes8_Type a) { return Rte_Receive_RpQArray_Buf(a); }
        """),
        encoding="utf-8",
    )

    app_c = tmp_path / "app_runtime_test.c"
    app_c.write_text(
        dedent("""\
            #include <assert.h>
            #include <string.h>
            #include "Os.h"
            #include "Com.h"
            #include "Rte.h"
            #include "Rte_Main.h"
            #include "Rte_Cbk.h"
            #include "Rte_Type.h"

            extern void swc_mc_verify_pim_irv(void);
            extern Std_ReturnType swc_mc_send_scalar(SigTrq_Type v);
            extern Std_ReturnType swc_mc_send_struct(const MotorInfo_Struct *p);
            extern Std_ReturnType swc_mc_send_array(DiagBytes8_Type a);
            extern Std_ReturnType swc_mc_write_fsm(FsmState_Type s);
            extern Std_ReturnType swc_mc_switch_mode(void);
            extern Std_ReturnType swc_mc_switch_mode_val(uint8 m);
            extern Std_ReturnType swc_c1_recv_scalar(SigTrq_Type *p);
            extern Std_ReturnType swc_c1_recv_struct(MotorInfo_Struct *p);
            extern Std_ReturnType swc_c1_recv_array(DiagBytes8_Type a);

            static int g_activate_task_count[8] = {0};
            static int g_set_event_count = 0;
            static TaskType g_last_task = 0U;
            static EventMaskType g_last_event = 0U;
            static int g_irq_depth = 0;

            uint32 GetCoreID(void) { return 0U; }
            void SuspendAllInterrupts(void) { g_irq_depth++; }
            void ResumeAllInterrupts(void) { g_irq_depth--; }
            void SuspendOSInterrupts(void) { g_irq_depth++; }
            void ResumeOSInterrupts(void) { g_irq_depth--; }
            void DisableAllInterrupts(void) { g_irq_depth++; }
            void EnableAllInterrupts(void) { g_irq_depth--; }
            Std_ReturnType StartScheduleTableRel(uint32 schtbl_id, TickType offset) {
                (void)schtbl_id; (void)offset; return E_OK;
            }
            Std_ReturnType StopScheduleTable(uint32 schtbl_id) {
                (void)schtbl_id; return E_OK;
            }
            Std_ReturnType ActivateTask(TaskType task_id) {
                if (task_id < 8U) { g_activate_task_count[task_id]++; }
                g_last_task = task_id;
                return E_OK;
            }
            Std_ReturnType SetEvent(TaskType task_id, EventMaskType mask) {
                g_set_event_count++;
                g_last_task = task_id;
                g_last_event = mask;
                return E_OK;
            }
            Std_ReturnType WaitEvent(EventMaskType mask) { (void)mask; return E_OK; }
            Std_ReturnType GetEvent(TaskType task_id, EventMaskType *mask) {
                (void)task_id;
                *mask = Ev_VcuCmd;
                return E_OK;
            }
            Std_ReturnType ClearEvent(EventMaskType mask) { (void)mask; return E_OK; }
            Std_ReturnType TerminateTask(void) { return E_OK; }
            Std_ReturnType SetRelAlarm(AlarmType alarm_id, TickType inc, TickType cycle) {
                (void)alarm_id; (void)inc; (void)cycle; return E_OK;
            }
            Std_ReturnType CancelAlarm(AlarmType alarm_id) { (void)alarm_id; return E_OK; }
            void GetResource(uint8 res) { (void)res; }
            void ReleaseResource(uint8 res) { (void)res; }
            void GetSpinlock(uint8 lock) { (void)lock; }
            void ReleaseSpinlock(uint8 lock) { (void)lock; }

            Std_ReturnType Com_SendSignal(Com_SignalIdType SignalId, const void *SignalDataPtr) {
                (void)SignalId; (void)SignalDataPtr; return E_OK;
            }
            Std_ReturnType Com_ReceiveSignal(Com_SignalIdType SignalId, void *SignalDataPtr) {
                (void)SignalId; memset(SignalDataPtr, 0, 2U); return E_OK;
            }
            FUNC(Std_ReturnType, RTE_CODE) ComM_RequestComMode(uint8 parg0, uint8 ComMode) {
                (void)parg0; (void)ComMode; return RTE_E_OK;
            }

            static void test_queued_sr_and_events(void) {
                SigTrq_Type val = 0U;
                assert(swc_c1_recv_scalar(&val) == RTE_E_NO_DATA);

                g_activate_task_count[OsTask_10ms_Core1] = 0;
                assert(swc_mc_send_scalar(10U) == RTE_E_OK);
                assert(swc_mc_send_scalar(20U) == RTE_E_OK);
                assert(swc_mc_send_scalar(30U) == RTE_E_OK);
                assert(g_activate_task_count[OsTask_10ms_Core1] == 3);

                /* Overflow: must return RTE_E_LIMIT and NOT fire trigger */
                assert(swc_mc_send_scalar(40U) == RTE_E_LIMIT);
                assert(g_activate_task_count[OsTask_10ms_Core1] == 3);

                /* First receive after overflow returns RTE_E_LOST_DATA once */
                assert(swc_c1_recv_scalar(&val) == RTE_E_LOST_DATA);
                assert(val == 10U);
                assert(swc_c1_recv_scalar(&val) == RTE_E_OK);
                assert(val == 20U);
                assert(swc_c1_recv_scalar(&val) == RTE_E_OK);
                assert(val == 30U);
                assert(swc_c1_recv_scalar(&val) == RTE_E_NO_DATA);

                /* Struct & array queued send/receive */
                MotorInfo_Struct qs_in = { 321U, 4U };
                MotorInfo_Struct qs_out = { 0U, 0U };
                assert(swc_mc_send_struct(&qs_in) == RTE_E_OK);
                assert(swc_c1_recv_struct(&qs_out) == RTE_E_OK);
                assert(qs_out.Torque == 321U && qs_out.State == 4U);

                DiagBytes8_Type qa_in = {9U, 8U, 7U, 6U, 5U, 4U, 3U, 2U};
                DiagBytes8_Type qa_out = {0};
                assert(swc_mc_send_array(qa_in) == RTE_E_OK);
                assert(swc_c1_recv_array(qa_out) == RTE_E_OK);
                assert(qa_out[0] == 9U && qa_out[7] == 2U);

                /* COM Rx indication and intra-ECU write/mode-switch triggers */
                Rte_COMCbk_VcuCmd_Rx();
                assert(g_set_event_count == 1 && g_last_task == OsTask_Ext_Core0 && g_last_event == Ev_VcuCmd);

                int before_c1 = g_activate_task_count[OsTask_10ms_Core1];
                assert(swc_mc_write_fsm(1U) == RTE_E_OK);
                assert(g_activate_task_count[OsTask_10ms_Core1] == before_c1 + 1);
                assert(swc_mc_switch_mode() == RTE_E_OK);
                assert(g_activate_task_count[OsTask_10ms_Core1] == before_c1 + 2);
                /* Invalid mode value must return RTE_E_LIMIT without firing triggers */
                assert(swc_mc_switch_mode_val(99U) == RTE_E_LIMIT);
                assert(g_activate_task_count[OsTask_10ms_Core1] == before_c1 + 2);
                assert(g_irq_depth == 0);

                /* Lifecycle state machine verification */
                assert(Rte_InitState == RTE_STATE_UNINIT);
                SchM_Start();
                assert(Rte_InitState == RTE_STATE_SCHM_START);
                SchM_Init();
                assert(Rte_InitState == RTE_STATE_SCHM_INIT);
                assert(Rte_Start() == RTE_E_OK);
                assert(Rte_InitState == RTE_STATE_INIT);
                assert(Rte_Stop() == RTE_E_OK);
                assert(Rte_InitState == RTE_STATE_SCHM_INIT);
                SchM_Deinit();
                assert(Rte_InitState == RTE_STATE_UNINIT);
            }

            int main(void) {
                Rte_InitMemory();
                swc_mc_verify_pim_irv();
                test_queued_sr_and_events();
                return 0;
            }
        """),
        encoding="utf-8",
    )

    c_files = [
        str(src / "Rte.c"),
        str(src / "Rte_SystemApplication_OsCore0.c"),
        str(src / "Rte_SystemApplication_OsCore1.c"),
        str(mc_c),
        str(c1_c),
        str(app_c),
    ]
    inc_flags = ["-I", str(inc), "-I", str(comp_inc), "-I", str(stubs)]

    # Strict syntax check on all C sources
    res_syntax = subprocess.run(
        [clang, "-fsyntax-only", "-std=c99", "-Wall", "-Wextra", "-Werror", *inc_flags, *c_files],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res_syntax.returncode == 0, f"clang syntax failed:\n{res_syntax.stderr}"

    # Link and execute live runtime verification
    exe_path = tmp_path / "rte_parity_runner"
    res_build = subprocess.run(
        [clang, "-std=c99", "-Wall", "-Wextra", "-Werror", *inc_flags, *c_files, "-o", str(exe_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res_build.returncode == 0, f"clang build failed:\n{res_build.stderr}"

    res_run = subprocess.run([str(exe_path)], capture_output=True, text=True, check=False)
    assert res_run.returncode == 0, f"runtime test failed:\n{res_run.stderr}"


@pytest.mark.skipif(not SA_ROOT.is_dir(), reason="External StartApplication SIP fixture not present")
def test_real_startapplication_parity_readonly(tmp_path):
    proj_dir = tmp_path / "sa_parity_proj"
    sys_dir = proj_dir / "system"
    sys_dir.mkdir(parents=True, exist_ok=True)
    for sub in ("Developer", "ServiceComponents", "System"):
        os.symlink(SA_ROOT / "Config" / sub, sys_dir / sub)

    # Local read-only overlay composition connecting StartApplication <-> StartApplicationEth queued ports
    (sys_dir / "EthernetParityOverlay.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>SA_Parity</SHORT-NAME><ELEMENTS>
                <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>ParityComp</SHORT-NAME>
                  <COMPONENTS>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>StartApplication</SHORT-NAME>
                      <TYPE-TREF DEST="SERVICE-SW-COMPONENT-TYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplication</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                    <SW-COMPONENT-PROTOTYPE><SHORT-NAME>StartApplicationEth</SHORT-NAME>
                      <TYPE-TREF DEST="COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplicationEth</TYPE-TREF>
                    </SW-COMPONENT-PROTOTYPE>
                  </COMPONENTS>
                  <CONNECTORS>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>Eth_Rx_To_SA</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/SA_Parity/ParityComp/StartApplicationEth</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplicationEth/PpRxEthernetCommunication</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/SA_Parity/ParityComp/StartApplication</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplication/PpRxEthernetCommunication</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                    <ASSEMBLY-SW-CONNECTOR><SHORT-NAME>SA_Tx_To_Eth</SHORT-NAME>
                      <PROVIDER-IREF><P-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/SA_Parity/ParityComp/StartApplication</CONTEXT-COMPONENT-REF>
                        <TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplication/PpTxEthernetCommunication</TARGET-P-PORT-REF>
                      </P-PORT-IN-COMPOSITION-INSTANCE-REF></PROVIDER-IREF>
                      <REQUESTER-IREF><R-PORT-IN-COMPOSITION-INSTANCE-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/SA_Parity/ParityComp/StartApplicationEth</CONTEXT-COMPONENT-REF>
                        <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/StartApplication/StartApplication_swc/ComponentTypes/StartApplicationEth/PpTxEthernetCommunication</TARGET-R-PORT-REF>
                      </R-PORT-IN-COMPOSITION-INSTANCE-REF></REQUESTER-IREF>
                    </ASSEMBLY-SW-CONNECTOR>
                  </CONNECTORS>
                </COMPOSITION-SW-COMPONENT-TYPE>
              </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    ws = WorkspaceManager()
    project = ws.create_project("SA_Parity", proj_dir / "SA_Parity.dpa", format_version=8)
    bsw = tmp_path / "bsw"
    bsw.mkdir()
    for mod in ("Os", "Rte"):
        p = bsw / f"{mod}.arxml"
        p.write_bytes(_minimal_module_def_arxml(mod, pkg_prefix="MICROSAR"))
        project.add_custom_module_from_file(p)

    rte_cfg = project.module_managers["Rte"].configuration
    sa_ecuc = _c(rte_cfg, "StartApplication_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(sa_ecuc, "RteSoftwareComponentInstanceRef", "/SA_Parity/ParityComp/StartApplication")
    eth_ecuc = _c(rte_cfg, "StartApplicationEth_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(eth_ecuc, "RteSoftwareComponentInstanceRef", "/SA_Parity/ParityComp/StartApplicationEth")

    out = tmp_path / "sa_parity_out"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out, flat=False)
    assert report.ok, f"Unexpected errors: {report.errors}"

    gen_sa_h = (out / "Rte/include/Components/Rte_StartApplication.h").read_text(encoding="utf-8")
    gen_eth_h = (out / "Rte/include/Components/Rte_StartApplicationEth.h").read_text(encoding="utf-8")
    ref_sa_h = (SA_ROOT / "Appl/GenData/Components/Rte_StartApplication.h").read_text(encoding="utf-8")
    ref_eth_h = (SA_ROOT / "Appl/GenData/Components/Rte_StartApplicationEth.h").read_text(encoding="utf-8")

    # 1. All 16 StartApplication PIM macros + StartApplicationEth PIM match reference
    expected_pims = (
        "Uptime",
        "TxCtrlSigValue",
        "TxDataSigValue",
        "BasicTestCounter",
        "BasicTestLastRxData",
        "ActiveComponent",
        "COM_RxSigValue0",
        "COM_TxSigValue0",
        "COM_RxSigValue1",
        "COM_TxSigValue1",
        "MEM_ActiveBlock",
        "MEM_DataBuffer1",
        "MEM_DataBuffer2",
        "MEM_BlockState1",
        "MEM_BlockState2",
        "DIAG_LastRxData",
    )
    for pim_name in expected_pims:
        assert f"#  define Rte_Pim_{pim_name}()" in ref_sa_h
        assert f"#  define Rte_Pim_{pim_name}() (&Rte_StartApplication_{pim_name})" in gen_sa_h
    assert "RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_StartApplication_Uptime;" in gen_sa_h
    assert "RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_StartApplicationEth_PimRxEthernetCommunicationInfo;" in ref_eth_h
    assert "RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_StartApplicationEth_PimRxEthernetCommunicationInfo;" in gen_eth_h
    assert "#  define Rte_Pim_PimRxEthernetCommunicationInfo() (&Rte_StartApplicationEth_PimRxEthernetCommunicationInfo)" in gen_eth_h

    # 2. All StartApplication IRV extern and 6 runnable-scoped macros match reference
    assert "extern VAR(uint16, RTE_VAR_INIT) Rte_Irv_StartApplication_IrvOccuranceCounterDid;" in ref_sa_h
    assert "extern VAR(uint16, RTE_VAR_INIT) Rte_Irv_StartApplication_IrvOccuranceCounterDid;" in gen_sa_h
    for irv_macro in (
        "Rte_IrvRead_StartApplication_Cyclic250ms_IrvOccuranceCounterDid()",
        "Rte_IrvRead_StartApplication_DIAG_DcmReadData_IrvOccuranceCounterDid()",
        "Rte_IrvRead_StartApplication_DIAG_DemReadData_IrvOccuranceCounterDid()",
        "Rte_IrvRead_StartApplication_OnDataRec_RxData_IrvOccuranceCounterDid()",
        "Rte_IrvWrite_StartApplication_DIAG_DcmWriteData_IrvOccuranceCounterDid(data)",
        "Rte_IrvWrite_StartApplication_OnDataRec_RxData_IrvOccuranceCounterDid(data)",
    ):
        assert irv_macro in ref_sa_h
        assert irv_macro in gen_sa_h

    # 3. Queued Ethernet Rte_Send / Rte_Receive prototypes and short macros match reference
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_StartApplication_PpRxEthernetCommunication_DeEthernetCommunication("
        "P2VAR(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATION_APPL_VAR) data);"
    ) in ref_sa_h
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_StartApplication_PpRxEthernetCommunication_DeEthernetCommunication("
        "P2VAR(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATION_APPL_VAR) data);"
    ) in gen_sa_h
    assert "#  define Rte_Receive_PpRxEthernetCommunication_DeEthernetCommunication Rte_Receive_StartApplication_PpRxEthernetCommunication_DeEthernetCommunication" in gen_sa_h

    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_StartApplicationEth_PpTxEthernetCommunication_DeEthernetCommunication("
        "P2VAR(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATIONETH_APPL_VAR) data);"
    ) in ref_eth_h
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_StartApplicationEth_PpTxEthernetCommunication_DeEthernetCommunication("
        "P2VAR(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATIONETH_APPL_VAR) data);"
    ) in gen_eth_h
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Send_StartApplicationEth_PpRxEthernetCommunication_DeEthernetCommunication("
        "P2CONST(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATIONETH_APPL_DATA) data);"
    ) in ref_eth_h
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Send_StartApplicationEth_PpRxEthernetCommunication_DeEthernetCommunication("
        "P2CONST(DtEthernetCommunicationDataElementType, AUTOMATIC, RTE_STARTAPPLICATIONETH_APPL_DATA) data);"
    ) in gen_eth_h
    assert "#  define Rte_Receive_PpTxEthernetCommunication_DeEthernetCommunication Rte_Receive_StartApplicationEth_PpTxEthernetCommunication_DeEthernetCommunication" in gen_eth_h
    assert "#  define Rte_Send_PpRxEthernetCommunication_DeEthernetCommunication Rte_Send_StartApplicationEth_PpRxEthernetCommunication_DeEthernetCommunication" in gen_eth_h


@pytest.mark.skipif(not SA_ROOT.is_dir(), reason="External StartApplication SIP fixture not present")
def test_real_startapplication_davinci_full_parity(tmp_path):
    """Full golden comparison against DaVinci Configurator Classic GenData for StartApplication.dpa."""
    sa_dpa = SA_ROOT / "StartApplication.dpa"
    ref_dir = SA_ROOT / "Appl/GenData"
    if not sa_dpa.is_file() or not ref_dir.is_dir():
        pytest.skip("StartApplication.dpa or Appl/GenData fixture not available")

    imported_dir = tmp_path / "sa_imported"
    proj, imp_report = DaVinciProjectImporter.import_project(
        WorkspaceManager(), sa_dpa, target_dir=imported_dir
    )
    assert not getattr(imp_report, "failed_modules", []), f"Import failed: {imp_report}"
    assert "Rte" in proj.module_managers

    out = tmp_path / "sa_gen_out"
    rte_rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert rte_rep.ok, f"RTE generation errors: {rte_rep.errors}"
    plat_rep = generate_platform_artifacts(
        proj, out, flat=False, include_comstack=False, include_vbrs=False
    )
    assert (out / "MemMap/include/Rte_MemMap.h") in (plat_rep.generated_files + plat_rep.unchanged_files)

    def _funcs(txt: str):
        return set(re.findall(r"FUNC\([^)]+\)\s+([A-Za-z0-9_]+)\s*\(", txt))

    def _tasks(txt: str):
        return set(re.findall(r"TASK\(([A-Za-z0-9_]+)\)", txt))

    def _macros(txt: str, prefix: str):
        return set(re.findall(rf"#\s*define\s+({prefix}[A-Za-z0-9_]+)", txt))

    # 1. Exact function and task parity in Rte_SystemApplication_OsCore0.c & OsCore1.c
    for fname in ("Rte_SystemApplication_OsCore0.c", "Rte_SystemApplication_OsCore1.c"):
        gen_txt = (out / "Rte/src" / fname).read_text(encoding="utf-8")
        ref_txt = (ref_dir / fname).read_text(encoding="utf-8")
        assert _funcs(gen_txt) == _funcs(ref_txt), (
            f"{fname} func diff: missing={sorted(_funcs(ref_txt) - _funcs(gen_txt))}, "
            f"extra={sorted(_funcs(gen_txt) - _funcs(ref_txt))}"
        )
        assert _tasks(gen_txt) == _tasks(ref_txt), (
            f"{fname} task diff: missing={sorted(_tasks(ref_txt) - _tasks(gen_txt))}, "
            f"extra={sorted(_tasks(gen_txt) - _tasks(ref_txt))}"
        )

    core0_txt = (out / "Rte/src/Rte_SystemApplication_OsCore0.c").read_text(encoding="utf-8")
    core1_txt = (out / "Rte/src/Rte_SystemApplication_OsCore1.c").read_text(encoding="utf-8")
    # Mixed BSW+SWC tasks gate ASW calls on Rte_InitState == RTE_STATE_INIT; pure SWC tasks do not
    t10_0 = core0_txt.split("TASK(OsTask_10ms_Core0)")[1].split("TASK(")[0]
    assert "if (Rte_InitState == RTE_STATE_INIT)" in t10_0
    assert "Det_ReportError()" not in t10_0
    assert t10_0.count("BswM_MainFunction();") == 1
    assert t10_0.count("EcuM_MainFunction();") == 1
    assert t10_0.count("ComM_MainFunction_0();") == 1
    assert t10_0.count("Dcm_MainFunction();") == 1
    t100_0 = core0_txt.split("TASK(OsTask_100ms_Core0)")[1].split("TASK(")[0]
    assert "Rte_InitState" not in t100_0
    t1000_0 = core0_txt.split("TASK(OsTask_1000ms_Core0)")[1].split("TASK(")[0]
    assert "Rte_InitState" not in t1000_0
    t10_1 = core1_txt.split("TASK(OsTask_10ms_Core1)")[1].split("TASK(")[0]
    assert "EcuM_MainFunction();" in t10_1
    assert "if (Rte_InitState == RTE_STATE_INIT)" in t10_1 and "AswIocMainfunction_Core1();" in t10_1

    # 2. Rte.c lifecycle, timer macros, schedule tables, and non-SchM_Enter/Exit functions
    gen_rte_c = (out / "Rte/src/Rte.c").read_text(encoding="utf-8")
    ref_rte_c = (ref_dir / "Rte.c").read_text(encoding="utf-8")
    gen_rte_fns = {f for f in _funcs(gen_rte_c) if not f.startswith(("SchM_Enter_", "SchM_Exit_"))}
    ref_rte_fns = {f for f in _funcs(ref_rte_c) if not f.startswith(("SchM_Enter_", "SchM_Exit_"))}
    assert gen_rte_fns == ref_rte_fns
    for tok in (
        "OS_CORE_ID_0",
        "OS_CORE_ID_1",
        "Rte_InitState = RTE_STATE_UNINIT;",
        "Rte_StartTiming_InitState = RTE_STATE_UNINIT;",
        "Rte_InitState_1 = RTE_STATE_UNINIT;",
        "Rte_C_AswIoc_MotorStatusType_Default",
        "Rte_C_AswOptCapability_OptCmdType_Default",
        "RTE_MSEC_SystemTimer_core0",
        "RTE_SEC_SystemTimer_core0",
        "StartScheduleTableRel(MainScheduleTable_OsTask_10ms_Core0, (TickType)1U);",
        "StartScheduleTableRel(MainScheduleTable_OsTask_10ms_Core1, (TickType)1U);",
        "StopScheduleTable(MainScheduleTable_OsTask_10ms_Core0);",
        "StopScheduleTable(MainScheduleTable_OsTask_10ms_Core1);",
        "SetRelAlarm(Rte_Al_TE_CanTp_CanTp_MainFunction, RTE_MSEC_SystemTimer_core0(0U) + (TickType)1U, RTE_MSEC_SystemTimer_core0(5U));",
        "SetRelAlarm(Rte_Al_TE_ASW_FSM_C0_FlipLedChannel, RTE_SEC_SystemTimer_core0(0U) + (TickType)1U, RTE_SEC_SystemTimer_core0(1U));",
        "SetRelAlarm(Rte_Al_TE_OsTask_100ms_Core0_0_100ms, RTE_MSEC_SystemTimer_core0(0U) + (TickType)1U, RTE_MSEC_SystemTimer_core0(100U));",
        "ret = 3U;",
        "ret = 2U;",
    ):
        assert tok in gen_rte_c, f"Missing {tok!r} in generated Rte.c"
    mode_fn_m = re.search(
        r"FUNC\(uint8, RTE_CODE\) Rte_GetInternalModeIndex_BswM_ESH_Mode\(BswM_ESH_Mode mode\)\s*\n\{.*?\n\}",
        gen_rte_c,
        re.S,
    )
    assert mode_fn_m is not None
    assert re.search(r"if\s*\(mode\s*==\s*0U\)\s*\{\s*ret\s*=\s*3U;", mode_fn_m.group(0))
    assert re.search(r"if\s*\(mode\s*==\s*2U\)\s*\{\s*ret\s*=\s*0U;", mode_fn_m.group(0))
    assert re.search(r"if\s*\(mode\s*==\s*4U\)\s*\{\s*ret\s*=\s*2U;", mode_fn_m.group(0))

    # 3. Component headers & type headers exact API/mode macro parity
    for ch_name in (
        "Rte_BswM.h",
        "Rte_McuFsmComponent.h",
        "Rte_McuFaultDetectionComponent.h",
        "Rte_Dcm.h",
        "Rte_McuIocCore0Component.h",
        "Rte_McuSampleProcessingComponent.h",
    ):
        g_h = (out / "Rte/include/Components" / ch_name).read_text(encoding="utf-8")
        r_h = (ref_dir / "Components" / ch_name).read_text(encoding="utf-8")
        pfx = r"Rte_(?:Read|Write|Call|Switch|Mode|InitValue)_"
        assert _macros(g_h, pfx) == _macros(r_h, pfx), (
            f"{ch_name} macro diff: missing={sorted(_macros(r_h, pfx) - _macros(g_h, pfx))}, "
            f"extra={sorted(_macros(g_h, pfx) - _macros(r_h, pfx))}"
        )

    g_bswm_h = (out / "Rte/include/Components/Rte_BswM.h").read_text(encoding="utf-8")
    assert "#  define Rte_InitValue_Request_ESH_RunRequest_0_requestedMode (0U)" in g_bswm_h
    g_fsm_h = (out / "Rte/include/Components/Rte_McuFsmComponent.h").read_text(encoding="utf-8")
    assert "#  define Rte_InitValue_SigPP_Proto_MCU_InvTemp_MEAS_Sig_VarDataProto_MCU_InvTemp_MEAS (40U)" in g_fsm_h
    assert "#  define Rte_InitValue_SigPP_Proto_MCU_MinTrq_EST_Sig_VarDataProto_MCU_MinTrq_EST (2000U)" in g_fsm_h
    assert "#  define Rte_InitValue_SigPP_Proto_MCU_Trq_MEAS_Sig_VarDataProto_MCU_Trq_MEAS (20000U)" in g_fsm_h

    g_bswm_t = (out / "Rte/include/Components/Rte_BswM_Type.h").read_text(encoding="utf-8")
    r_bswm_t = (ref_dir / "Components/Rte_BswM_Type.h").read_text(encoding="utf-8")
    mpfx = r"(?:RTE_MODE_|RTE_TRANSITION_|RTE_MODETYPE_)"
    assert _macros(g_bswm_t, mpfx) == _macros(r_bswm_t, mpfx)

    # 4. Rte_Type.h contains dtRef_*, state flags, shared buffers, mode machines, and no leaked component enums
    rte_type_txt = (out / "Rte/include/Rte_Type.h").read_text(encoding="utf-8")
    for tok in (
        "dtRef_VOID",
        "dtRef_const_VOID",
        "Rte_BitType",
        "RTE_STATE_INIT",
        "Rte_InitState",
        "Rte_InitState_1",
        "Rte_ModeMachine_BswM_Switch_ESH_ModeSwitch_BswM_MDGP_ESH_Mode",
        "Rte_C_AswIoc_MotorStatusType_Default",
        "Rte_C_AswOptCapability_OptCmdType_Default",
    ):
        assert tok in rte_type_txt
    assert "COMM_NO_COMMUNICATION" not in rte_type_txt
    assert "STARTUP" not in rte_type_txt

    # 5. Generated Rte_MemMap.h covers 100% of sections used across all generated C/H files
    mm_txt = (out / "MemMap/include/Rte_MemMap.h").read_text(encoding="utf-8")
    mm_secs = set(
        re.findall(r"#\s*(?:if\s+defined|elif\s+defined|ifdef)\s+(RTE_(?:START|STOP)_SEC_[A-Za-z0-9_]+)", mm_txt)
    )
    used_secs = set()
    for p in list((out / "Rte/src").glob("*.c")) + list((out / "Rte/include").rglob("*.h")):
        used_secs |= set(re.findall(r"#\s*define\s+(RTE_(?:START|STOP)_SEC_[A-Za-z0-9_]+)", p.read_text(encoding="utf-8")))
    assert used_secs <= mm_secs, f"Unhandled Rte_MemMap sections: {sorted(used_secs - mm_secs)}"

    # 6. Component MemMap ownership & inactive autoload BSW filtering match DaVinci Rte.html
    comp_dir = out / "Rte/include/Components"
    for bsw_mm in (
        "BswM_MemMap.h",
        "ComM_MemMap.h",
        "Dcm_MemMap.h",
        "Det_MemMap.h",
        "EcuM_MemMap.h",
    ):
        assert not (comp_dir / bsw_mm).exists(), f"Unexpected BSW Service MemMap under Components/: {bsw_mm}"

    for rte_mm in (
        "Os_OsCore0_swc_MemMap.h",
        "Os_OsCore1_swc_MemMap.h",
        "McuComplexDrvComponent_MemMap.h",
        "McuFaultDetectionComponent_MemMap.h",
        "McuFsmComponent_MemMap.h",
        "McuIocCore0Component_MemMap.h",
        "McuIocCore1Component_MemMap.h",
        "McuOptCapabilityComponent_MemMap.h",
        "McuSafetyCheckComponent_MemMap.h",
        "McuSampleProcessingComponent_MemMap.h",
    ):
        assert (comp_dir / rte_mm).is_file(), f"Missing RTE-owned MemMap under Components/: {rte_mm}"

    assert not (out / "Rte/include/SchM_CanNm.h").exists()
    assert not (out / "Rte/include/SchM_CanNm_Type.h").exists()
    assert "CanNm" in [m for m, _ in rte_rep.skipped_modules]

    # Reloading the saved v8 project preserves autoload provenance and still skips CanNm
    reloaded_proj, failed = WorkspaceManager().load_project(proj.path)
    assert not failed
    assert reloaded_proj.module_provenance["CanNm"]["origin"] == "davinci-import-autoload"
    reloaded_out = tmp_path / "sa_reloaded_gen_out"
    reloaded_rep = RteSchMGenerator(reloaded_proj, include_phase2_3=True).generate(reloaded_out, flat=False)
    assert reloaded_rep.ok
    assert not (reloaded_out / "Rte/include/SchM_CanNm.h").exists()
    assert not (reloaded_out / "Rte/include/SchM_CanNm_Type.h").exists()
    assert "CanNm" in [m for m, _ in reloaded_rep.skipped_modules]


def test_rte_sw_component_type_metadata_and_memmap_ownership(tmp_path):
    """RteSwComponentType provides type-level metadata without instantiating uninstantiated SWCs."""
    proj, proj_dir, _mods = build_phase23_project(tmp_path)
    rte_cfg = proj.module_managers["Rte"].configuration

    # Add an extra Os_OsCore0_swc service component without a loaded BSW module -> RTE owns its MemMap
    sys_dir = proj_dir / "system"
    (sys_dir / "OsSwc.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><AR-PACKAGES>
                  <AR-PACKAGE><SHORT-NAME>Os_swc</SHORT-NAME><AR-PACKAGES>
                    <AR-PACKAGE><SHORT-NAME>ComponentTypes</SHORT-NAME><ELEMENTS>
                      <SERVICE-SW-COMPONENT-TYPE><SHORT-NAME>Os_OsCore0_swc</SHORT-NAME>
                        <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>Os_OsCore0_swc_IB</SHORT-NAME>
                          <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>GetCounterValue</SHORT-NAME><SYMBOL>Os_GetCounterValue</SYMBOL></RUNNABLE-ENTITY></RUNNABLES>
                        </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                      </SERVICE-SW-COMPONENT-TYPE>
                    </ELEMENTS></AR-PACKAGE>
                  </AR-PACKAGES></AR-PACKAGE>
                </AR-PACKAGES></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>COM</SHORT-NAME><AR-PACKAGES>
                  <AR-PACKAGE><SHORT-NAME>COMPOSITIONTYPE</SHORT-NAME><ELEMENTS>
                    <COMPOSITION-SW-COMPONENT-TYPE><SHORT-NAME>CompOs</SHORT-NAME><COMPONENTS>
                      <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Os_OsCore0_swc</SHORT-NAME>
                        <TYPE-TREF DEST="SERVICE-SW-COMPONENT-TYPE">/MICROSAR/Os_swc/ComponentTypes/Os_OsCore0_swc</TYPE-TREF>
                      </SW-COMPONENT-PROTOTYPE>
                    </COMPONENTS></COMPOSITION-SW-COMPONENT-TYPE>
                  </ELEMENTS></AR-PACKAGE>
                </AR-PACKAGES></AR-PACKAGE>
                <AR-PACKAGE><SHORT-NAME>Uninstantiated</SHORT-NAME><ELEMENTS>
                  <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>GhostSwc</SHORT-NAME>
                    <INTERNAL-BEHAVIORS><SWC-INTERNAL-BEHAVIOR><SHORT-NAME>GhostSwc_IB</SHORT-NAME>
                      <RUNNABLES><RUNNABLE-ENTITY><SHORT-NAME>Ghost_Run</SHORT-NAME><SYMBOL>Ghost_Run</SYMBOL></RUNNABLE-ENTITY></RUNNABLES>
                    </SWC-INTERNAL-BEHAVIOR></INTERNAL-BEHAVIORS>
                  </APPLICATION-SW-COMPONENT-TYPE>
                </ELEMENTS></AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )

    os_swc_inst = _c(rte_cfg, "Os_OsCore0_swc_Inst", "/MICROSAR/Rte/RteSwComponentInstance")
    _r(os_swc_inst, "RteSoftwareComponentInstanceRef", "/COM/COMPOSITIONTYPE/CompOs/Os_OsCore0_swc", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")

    # 1. RteSwComponentType for GhostSwc (no RteSwComponentInstance) MUST NOT instantiate GhostSwc
    ghost_type = _c(rte_cfg, "GhostSwcType", "/MICROSAR/Rte/RteSwComponentType")
    _r(ghost_type, "RteComponentTypeRef", "/Uninstantiated/GhostSwc", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="APPLICATION-SW-COMPONENT-TYPE")
    _r(ghost_type, "RteImplementationRef", "/Uninstantiated/GhostSwc_Impl", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SWC-IMPLEMENTATION")

    # 2. RteSwComponentType with container short_name != type name attaches metadata and RteSwcMemMapGeneration=False
    mc_type = _c(rte_cfg, "TestAliasContainerName", "/MICROSAR/Rte/RteSwComponentType")
    _r(mc_type, "RteComponentTypeRef", "/ComponentTypes/MotorCtrl", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="APPLICATION-SW-COMPONENT-TYPE")
    _r(mc_type, "RteImplementationRef", "/ComponentTypes/MotorCtrl_Implementation", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SWC-IMPLEMENTATION")
    _p(mc_type, "RteSwcMemMapGeneration", False, "ECUC-BOOLEAN-PARAM-DEF")
    mc_cal = _c(mc_type, "RteComponentTypeCalibration", "/MICROSAR/Rte/RteSwComponentType/RteComponentTypeCalibration")
    _p(mc_cal, "RteCalibrationSupportEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")

    # 3. MemMap module allocating SWC_Core1DiagSwc causes Core1DiagSwc_MemMap.h to be skipped by default
    from autosar_configurator.core.config_manager import ConfigurationManager
    from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
    from autosar_configurator.core.model.definition_model import EcucModuleDef

    mm_cfg = EcucModuleConfiguration(short_name="MemMap", definition_ref="/MICROSAR/MemMap")
    _c(mm_cfg, "SWC_Core1DiagSwc", "/MICROSAR/MemMap/MemMapAllocation")
    mm_mgr = ConfigurationManager(EcucModuleDef(short_name="MemMap", definition_ref="/MICROSAR/MemMap"))
    mm_mgr.configuration = mm_cfg
    proj.module_managers["MemMap"] = mm_mgr

    # 4. RteSwcMemMapGeneration=True overrides Service+BSW ownership for ComM
    comm_type = _c(rte_cfg, "ComM", "/MICROSAR/Rte/RteSwComponentType")
    _r(comm_type, "RteComponentTypeRef", "/MICROSAR/ComM_swc/ComponentTypes/ComM", dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SERVICE-SW-COMPONENT-TYPE")
    _p(comm_type, "RteSwcMemMapGeneration", True, "ECUC-BOOLEAN-PARAM-DEF")

    model, rep = RteModelExtractor.extract(proj)
    assert rep.ok
    by_type = {s.swc_type_name: s for s in model.swc_components}
    assert "GhostSwc" not in by_type
    assert by_type["MotorCtrl"].implementation_ref == "/ComponentTypes/MotorCtrl_Implementation"
    assert by_type["MotorCtrl"].calibration_support_enabled is True
    assert by_type["MotorCtrl"].generate_memmap_file is False
    assert by_type["Core1DiagSwc"].generate_memmap_file is False
    assert by_type["Os_OsCore0_swc"].generate_memmap_file is True
    assert by_type["ComM"].generate_memmap_file is True

    out = tmp_path / "meta_out"
    gen_rep = RteSchMGenerator(proj, include_phase2_3=True).generate(out, flat=False)
    assert gen_rep.ok
    comp_dir = out / "Rte/include/Components"
    assert not (comp_dir / "Rte_GhostSwc.h").exists()
    assert not (comp_dir / "GhostSwc_MemMap.h").exists()
    assert not (comp_dir / "MotorCtrl_MemMap.h").exists()
    assert not (comp_dir / "Core1DiagSwc_MemMap.h").exists()
    assert (comp_dir / "Os_OsCore0_swc_MemMap.h").is_file()
    assert (comp_dir / "ComM_MemMap.h").is_file()
    assert '# include "MotorCtrl_MemMap.h"' in (comp_dir / "Rte_MotorCtrl.h").read_text(encoding="utf-8")

    # Remove ComM RteSwComponentType override -> Service SWC with loaded BSW ComM defaults to skipped MemMap
    rte_cfg.containers.remove(comm_type)
    out2 = tmp_path / "meta_out_default"
    gen_rep2 = RteSchMGenerator(proj, include_phase2_3=True).generate(out2, flat=False)
    assert gen_rep2.ok
    assert not (out2 / "Rte/include/Components/ComM_MemMap.h").exists()


def test_inactive_autoload_bsw_placeholder_skipped_until_activated(tmp_path):
    """Unmodified davinci-import-autoload BSW modules without RTE sub-containers do not emit SchM_*.h."""
    proj, _proj_dir, _mods = build_phase23_project(tmp_path)
    rte_cfg = proj.module_managers["Rte"].configuration

    from autosar_configurator.core.config_manager import ConfigurationManager
    from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
    from autosar_configurator.core.model.definition_model import EcucModuleDef

    cannm_cfg = EcucModuleConfiguration(short_name="CanNm", definition_ref="/MICROSAR/CanNm")
    cannm_mgr = ConfigurationManager(EcucModuleDef(short_name="CanNm", definition_ref="/MICROSAR/CanNm"))
    cannm_mgr.configuration = cannm_cfg
    proj.module_managers["CanNm"] = cannm_mgr
    proj.module_provenance = {"CanNm": {"origin": "davinci-import-autoload", "source_epc": None, "imported_at": None}}

    cannm_inst = _c(rte_cfg, "CanNm", "/MICROSAR/Rte/RteBswModuleInstance")
    _r(cannm_inst, "RteBswModuleConfigurationRef", "/ActiveEcuC/CanNm", dt="ECUC-FOREIGN-REFERENCE-DEF")

    # Native empty module (ComM) must still generate SchM_ComM.h
    out1 = tmp_path / "autoload_skip"
    rep1 = RteSchMGenerator(proj, include_phase2_3=False).generate(out1, flat=False)
    assert rep1.ok
    assert (out1 / "Rte/include/SchM_ComM.h").is_file()
    assert not (out1 / "Rte/include/SchM_CanNm.h").exists()
    assert not (out1 / "Rte/include/SchM_CanNm_Type.h").exists()
    assert "CanNm" in [m for m, _ in rep1.skipped_modules]

    # Marking configuration modified activates SchM_CanNm.h generation
    cannm_cfg.is_modified = True
    out2 = tmp_path / "autoload_modified"
    rep2 = RteSchMGenerator(proj, include_phase2_3=False).generate(out2, flat=False)
    assert rep2.ok
    assert (out2 / "Rte/include/SchM_CanNm.h").is_file()
    assert (out2 / "Rte/include/SchM_CanNm_Type.h").is_file()

    # Or adding an RteBswExclusiveAreaImpl sub-container activates SchM_CanNm.h generation even if unmodified
    cannm_cfg.is_modified = False
    _c(cannm_inst, "CANNM_EXCLUSIVE_AREA_0", "/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaImpl")
    out3 = tmp_path / "autoload_subcontainer"
    rep3 = RteSchMGenerator(proj, include_phase2_3=False).generate(out3, flat=False)
    assert rep3.ok
    assert (out3 / "Rte/include/SchM_CanNm.h").is_file()
