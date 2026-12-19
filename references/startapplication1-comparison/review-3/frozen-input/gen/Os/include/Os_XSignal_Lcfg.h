#ifndef OS_XSIGNAL_LCFG_H
# define OS_XSIGNAL_LCFG_H
# include "Std_Types.h"
# include "Os_XSignal_Types.h"
# include "Os_Error_Types.h"
# include "OsInt.h"
typedef enum
{
  XSigFunctionIdx_ActivateTask = 0,
  XSigFunctionIdx_CancelAlarm = 1,
  XSigFunctionIdx_ControlIdle = 2,
  XSigFunctionIdx_GetAlarm = 3,
  XSigFunctionIdx_GetApplicationState = 4,
  XSigFunctionIdx_GetCounterValue = 5,
  XSigFunctionIdx_GetErrorHookStackUsage = 6,
  XSigFunctionIdx_GetEvent = 7,
  XSigFunctionIdx_GetISRStackUsage = 8,
  XSigFunctionIdx_GetInitHookStackUsage = 9,
  XSigFunctionIdx_GetKernelStackUsage = 10,
  XSigFunctionIdx_GetNonTrustedFunctionStackUsage = 11,
  XSigFunctionIdx_GetProtectionHookStackUsage = 12,
  XSigFunctionIdx_GetScheduleTableStatus = 13,
  XSigFunctionIdx_GetShutdownHookStackUsage = 14,
  XSigFunctionIdx_GetStartupHookStackUsage = 15,
  XSigFunctionIdx_GetTaskStackUsage = 16,
  XSigFunctionIdx_GetTaskState = 17,
  XSigFunctionIdx_HookCallCallback = 18,
  XSigFunctionIdx_NextScheduleTable = 19,
  XSigFunctionIdx_SetAbsAlarm = 20,
  XSigFunctionIdx_SetEvent = 21,
  XSigFunctionIdx_SetRelAlarm = 22,
  XSigFunctionIdx_ShutdownAllCores = 23,
  XSigFunctionIdx_StartScheduleTableAbs = 24,
  XSigFunctionIdx_StartScheduleTableRel = 25,
  XSigFunctionIdx_StopScheduleTable = 26,
  XSigFunctionIdx_TerminateApplication = 27,
  OS_XSIGFUNCTIONIDX_USEDCOUNT = 28,
  OS_XSIGFUNCTIONIDX_COUNT = 28
} Os_XSigFunctionIdx;
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_XSigFunctionTableConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_FuncTable;
extern CONST(Os_XSigRecvPortConfigRefType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_PortRefs[OS_CFG_NUM_ISR_XSIGNALISR_OSCORE0_PORTS + 1u];
extern CONST(Os_XSigConfigType, OS_CONST) OsCfg_XSig_OsCore0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_XSigFunctionTableConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_FuncTable;
extern CONST(Os_XSigRecvPortConfigRefType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_PortRefs[OS_CFG_NUM_ISR_XSIGNALISR_OSCORE1_PORTS + 1u];
extern CONST(Os_XSigConfigType, OS_CONST) OsCfg_XSig_OsCore1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(OSServiceIdType, OS_CONST) OsCfg_XSig_ServiceMap[OS_XSIGFUNCTIONIDX_COUNT + 1u];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_XSIGNAL_LCFG_H */
