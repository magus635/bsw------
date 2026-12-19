#define OS_XSIGNAL_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_XSignal_Lcfg.h"
#include "Os_XSignal.h"
#include "Os_Common.h"
#include "Os_Isr_Lcfg.h"
#include "Os_Lcfg.h"

#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_XSigSendPortConfigType, OS_CONST) OsCfg_XSig_OsCore0_Send0;
OS_LOCAL CONST(Os_XSigRecvPortConfigType, OS_CONST) OsCfg_XSig_XSignalIsr_OsCore0_Recv0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_XSigSendPortConfigType, OS_CONST) OsCfg_XSig_OsCore1_Send0;
OS_LOCAL CONST(Os_XSigRecvPortConfigType, OS_CONST) OsCfg_XSig_XSignalIsr_OsCore1_Recv0;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_XSigChannelSendType, OS_VAR_NOINIT) OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Send_Dyn;
OS_LOCAL VAR(Os_XSigSendDataType, OS_VAR_NOINIT)
  OsCore0_Send0_Data[OS_CFG_SIZE_OSCORE0_SEND0_XSIGNALISR_OSCORE1_RECV0_BUFFER];
OS_LOCAL VAR(Os_XSigChannelRecvType, OS_VAR_NOINIT) OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Recv_Dyn;
OS_LOCAL VAR(Os_XSigRecvDataType, OS_VAR_NOINIT)
  XSignalIsr_OsCore0_Recv0_Data[OS_CFG_SIZE_OSCORE1_SEND0_XSIGNALISR_OSCORE0_RECV0_BUFFER];
#define OS_STOP_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_XSigChannelSendType, OS_VAR_NOINIT) OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Send_Dyn;
OS_LOCAL VAR(Os_XSigSendDataType, OS_VAR_NOINIT)
  OsCore1_Send0_Data[OS_CFG_SIZE_OSCORE1_SEND0_XSIGNALISR_OSCORE0_RECV0_BUFFER];
OS_LOCAL VAR(Os_XSigChannelRecvType, OS_VAR_NOINIT) OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Recv_Dyn;
OS_LOCAL VAR(Os_XSigRecvDataType, OS_VAR_NOINIT)
  XSignalIsr_OsCore1_Recv0_Data[OS_CFG_SIZE_OSCORE0_SEND0_XSIGNALISR_OSCORE1_RECV0_BUFFER];
#define OS_STOP_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(OSServiceIdType, OS_CONST) OsCfg_XSig_ServiceMap[OS_XSIGFUNCTIONIDX_COUNT + 1] =
{
  OSServiceId_ActivateTask,
  OSServiceId_CancelAlarm,
  OSServiceId_ControlIdle,
  OSServiceId_GetAlarm,
  OSServiceId_GetApplicationState,
  OSServiceId_GetCounterValue,
  OSServiceId_GetErrorHookStackUsage,
  OSServiceId_GetEvent,
  OSServiceId_GetISRStackUsage,
  OSServiceId_GetInitHookStackUsage,
  OSServiceId_GetKernelStackUsage,
  OSServiceId_GetNonTrustedFunctionStackUsage,
  OSServiceId_GetProtectionHookStackUsage,
  OSServiceId_GetScheduleTableStatus,
  OSServiceId_GetShutdownHookStackUsage,
  OSServiceId_GetStartupHookStackUsage,
  OSServiceId_GetTaskStackUsage,
  OSServiceId_GetTaskState,
  OSServiceId_HookCallCallback,
  OSServiceId_NextScheduleTable,
  OSServiceId_SetAbsAlarm,
  OSServiceId_SetEvent,
  OSServiceId_SetRelAlarm,
  OSServiceId_ShutdownAllCores,
  OSServiceId_StartScheduleTableAbs,
  OSServiceId_StartScheduleTableRel,
  OSServiceId_StopScheduleTable,
  OSServiceId_TerminateApplication,
  OSSERVICEID_COUNT
};
OS_LOCAL CONST(Os_XSigComDataConfigType, OS_CONST) OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Buffer_Dyn[OS_CFG_SIZE_OSCORE0_SEND0_XSIGNALISR_OSCORE1_RECV0_BUFFER] =
{
  {
    &(OsCore0_Send0_Data[0]),
    &(XSignalIsr_OsCore1_Recv0_Data[0]),
    0
  },
  {
    &(OsCore0_Send0_Data[1]),
    &(XSignalIsr_OsCore1_Recv0_Data[1]),
    1
  }
};
OS_LOCAL CONST(Os_XSigComDataConfigType, OS_CONST) OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Buffer_Dyn[OS_CFG_SIZE_OSCORE1_SEND0_XSIGNALISR_OSCORE0_RECV0_BUFFER] =
{
  {
    &(OsCore1_Send0_Data[0]),
    &(XSignalIsr_OsCore0_Recv0_Data[0]),
    0
  },
  {
    &(OsCore1_Send0_Data[1]),
    &(XSignalIsr_OsCore0_Recv0_Data[1]),
    1
  }
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_XSigSendPortConfigType, OS_CONST) OsCfg_XSig_OsCore0_Send0 =
{
  {
    &OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Send_Dyn,
    &OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Recv_Dyn,
    OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Buffer_Dyn,
    (Os_XSigBufferIdxType)OS_CFG_SIZE_OSCORE0_SEND0_XSIGNALISR_OSCORE1_RECV0_BUFFER
  },
  &OsCfg_Isr_XSignalIsr_OsCore1,
  &OsCfg_XSig_XSignalIsr_OsCore1_Recv0,
  &OsCfg_Core_OsCore0
};
OS_LOCAL CONST(Os_XSigRecvPortConfigType, OS_CONST) OsCfg_XSig_XSignalIsr_OsCore0_Recv0 =
{
  {
    &OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Recv_Dyn,
    &OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Send_Dyn,
    OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Buffer_Dyn,
    (Os_XSigBufferIdxType)OS_CFG_SIZE_OSCORE1_SEND0_XSIGNALISR_OSCORE0_RECV0_BUFFER
  },
  &OsCfg_XSig_OsCore1_Send0
};
CONST(Os_XSigFunctionTableConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_FuncTable =
{
  {
    { Os_XSigRecv_ActivateTask },
    { Os_XSigRecv_CancelAlarm },
    { Os_XSigRecv_ControlIdle },
    { Os_XSigRecv_GetAlarm },
    { Os_XSigRecv_GetApplicationState },
    { Os_XSigRecv_GetCounterValue },
    { Os_XSigRecv_GetErrorHookStackUsage },
    { Os_XSigRecv_GetEvent },
    { Os_XSigRecv_GetISRStackUsage },
    { Os_XSigRecv_GetInitHookStackUsage },
    { Os_XSigRecv_GetKernelStackUsage },
    { Os_XSigRecv_GetNonTrustedFunctionStackUsage },
    { Os_XSigRecv_GetProtectionHookStackUsage },
    { Os_XSigRecv_GetScheduleTableStatus },
    { Os_XSigRecv_GetShutdownHookStackUsage },
    { Os_XSigRecv_GetStartupHookStackUsage },
    { Os_XSigRecv_GetTaskStackUsage },
    { Os_XSigRecv_GetTaskState },
    { Os_XSigRecv_HookCallCallback },
    { Os_XSigRecv_NextScheduleTable },
    { Os_XSigRecv_SetAbsAlarm },
    { Os_XSigRecv_SetEvent },
    { Os_XSigRecv_SetRelAlarm },
    { Os_XSigRecv_ShutdownAllCores },
    { Os_XSigRecv_StartScheduleTableAbs },
    { Os_XSigRecv_StartScheduleTableRel },
    { Os_XSigRecv_StopScheduleTable },
    { Os_XSigRecv_TerminateApplication },
    { NULL_PTR }
  }
};
CONST(Os_XSigRecvPortConfigRefType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_PortRefs[OS_CFG_NUM_ISR_XSIGNALISR_OSCORE0_PORTS + 1u] =
{
  &OsCfg_XSig_XSignalIsr_OsCore0_Recv0,
  NULL_PTR
};
OS_LOCAL CONST(Os_XSigIsrConfigRefType, OS_CONST) OsCfg_XSig_OsCore0_IsrRefs[OS_CFG_NUM_XSIG_OSCORE0_ISRS + 1u] =
{
  &OsCfg_Isr_XSignalIsr_OsCore0,
  NULL_PTR
};
CONST(Os_XSigConfigType, OS_CONST) OsCfg_XSig_OsCore0 =
{
  {
    NULL_PTR,
    &OsCfg_XSig_OsCore0_Send0
  },
  OsCfg_XSig_OsCore0_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_XSIG_OSCORE0_ISRS
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_XSigSendPortConfigType, OS_CONST) OsCfg_XSig_OsCore1_Send0 =
{
  {
    &OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Send_Dyn,
    &OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Recv_Dyn,
    OsCfg_XSig_OsCore1_Send0_XSignalIsr_OsCore0_Recv0_Buffer_Dyn,
    (Os_XSigBufferIdxType)OS_CFG_SIZE_OSCORE1_SEND0_XSIGNALISR_OSCORE0_RECV0_BUFFER
  },
  &OsCfg_Isr_XSignalIsr_OsCore0,
  &OsCfg_XSig_XSignalIsr_OsCore0_Recv0,
  &OsCfg_Core_OsCore1
};
OS_LOCAL CONST(Os_XSigRecvPortConfigType, OS_CONST) OsCfg_XSig_XSignalIsr_OsCore1_Recv0 =
{
  {
    &OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Recv_Dyn,
    &OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Send_Dyn,
    OsCfg_XSig_OsCore0_Send0_XSignalIsr_OsCore1_Recv0_Buffer_Dyn,
    (Os_XSigBufferIdxType)OS_CFG_SIZE_OSCORE0_SEND0_XSIGNALISR_OSCORE1_RECV0_BUFFER
  },
  &OsCfg_XSig_OsCore0_Send0
};
CONST(Os_XSigFunctionTableConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_FuncTable =
{
  {
    { Os_XSigRecv_ActivateTask },
    { Os_XSigRecv_CancelAlarm },
    { Os_XSigRecv_ControlIdle },
    { Os_XSigRecv_GetAlarm },
    { Os_XSigRecv_GetApplicationState },
    { Os_XSigRecv_GetCounterValue },
    { Os_XSigRecv_GetErrorHookStackUsage },
    { Os_XSigRecv_GetEvent },
    { Os_XSigRecv_GetISRStackUsage },
    { Os_XSigRecv_GetInitHookStackUsage },
    { Os_XSigRecv_GetKernelStackUsage },
    { Os_XSigRecv_GetNonTrustedFunctionStackUsage },
    { Os_XSigRecv_GetProtectionHookStackUsage },
    { Os_XSigRecv_GetScheduleTableStatus },
    { Os_XSigRecv_GetShutdownHookStackUsage },
    { Os_XSigRecv_GetStartupHookStackUsage },
    { Os_XSigRecv_GetTaskStackUsage },
    { Os_XSigRecv_GetTaskState },
    { Os_XSigRecv_HookCallCallback },
    { Os_XSigRecv_NextScheduleTable },
    { Os_XSigRecv_SetAbsAlarm },
    { Os_XSigRecv_SetEvent },
    { Os_XSigRecv_SetRelAlarm },
    { Os_XSigRecv_ShutdownAllCores },
    { Os_XSigRecv_StartScheduleTableAbs },
    { Os_XSigRecv_StartScheduleTableRel },
    { Os_XSigRecv_StopScheduleTable },
    { Os_XSigRecv_TerminateApplication },
    { NULL_PTR }
  }
};
CONST(Os_XSigRecvPortConfigRefType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_PortRefs[OS_CFG_NUM_ISR_XSIGNALISR_OSCORE1_PORTS + 1u] =
{
  &OsCfg_XSig_XSignalIsr_OsCore1_Recv0,
  NULL_PTR
};
OS_LOCAL CONST(Os_XSigIsrConfigRefType, OS_CONST) OsCfg_XSig_OsCore1_IsrRefs[OS_CFG_NUM_XSIG_OSCORE1_ISRS + 1u] =
{
  &OsCfg_Isr_XSignalIsr_OsCore1,
  NULL_PTR
};
CONST(Os_XSigConfigType, OS_CONST) OsCfg_XSig_OsCore1 =
{
  {
    &OsCfg_XSig_OsCore1_Send0,
    NULL_PTR
  },
  OsCfg_XSig_OsCore1_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_XSIG_OSCORE1_ISRS
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
