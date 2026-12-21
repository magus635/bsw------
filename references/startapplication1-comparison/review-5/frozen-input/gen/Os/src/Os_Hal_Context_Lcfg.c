#define OS_HAL_CONTEXT_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hal_Context_Lcfg.h"
#include "Os_Hal_Context.h"
#include "OsInt.h"
#include "Os_Core.h"
#include "Os_Hook_Lcfg.h"
#include "Os_Hook.h"
#include "Os_Ioc_Lcfg.h"
#include "Os_Isr_Lcfg.h"
#include "Os_Lcfg.h"
#include "Os_Stack_Lcfg.h"
#include "Os_Task_Lcfg.h"
#include "Os_Task.h"
#include "Os_Hal_Core.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Os_CoreInitHook_OsCore0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_ErrorHook_OsCore0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level2_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level3_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level4_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level5_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level6_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level7_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level8_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level9_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level10_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level11_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level12_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level13_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level14_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level15_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level16_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level17_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level18_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_Isr_Level19_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Default_Init_Task_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Default_Init_Task_Trusted_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_IdleTask_OsCore0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_1000ms_Core0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_100ms_Core0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_10ms_Core0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_5ms_Core0_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_ApplicationInit_Core0_Dyn;
VAR(Os_ExceptionContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore0_ExceptionContext;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Os_CoreInitHook_OsCore1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_ErrorHook_OsCore1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore1_Isr_Level1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore1_Isr_Level2_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore1_Isr_Level3_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Default_Init_Task_Core1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_Default_Init_Task_Core1_Trusted_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_IdleTask_OsCore1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_10ms_Core1_Dyn;
VAR(Os_Hal_ContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsTask_ApplicationInit_Core1_Dyn;
VAR(Os_ExceptionContextType, OS_VAR_NOINIT) OsCfg_Hal_Context_OsCore1_ExceptionContext;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Os_CoreInitHook_OsCore0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Init_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_HookWrapperOs_CoreInitHook,
  (uint32)&Os_TrapHookReturn,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_ErrorHook_OsCore0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Error_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_HookWrapperStatusHook,
  (uint32)&Os_TrapHookReturn,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_CAN_02_RXFIFO_ISR =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_CAN_CONTROLLER_02_RXFIFO_ISR,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_CAN_02_RX_ISR =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_CAN_CONTROLLER_02_RX_ISR,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_CAN_02_TX_ISR =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_CAN_CONTROLLER_02_TX_ISR,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_CounterIsr_SystemTimer_core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_Os_TimerPfrtIsr,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM0_INT0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_HvDcSerious_OVP,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM0_INT2 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_V_PhaseUpBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM0_INT4 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_V_PhaseDownBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM1_INT0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_W_PhaseUpBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM1_INT1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_W_PhaseDownBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM1_INT3 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_U_PhaseDownBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM1_INT4 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_ThreePhaseTotal_OCP,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM1_INT6 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_AoutUlPwm,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM2_INT1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_HvDc_OVP,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM2_INT3 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_U_PhaseUpBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM2_INT4 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_TotalDownBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TIM2_INT5 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_TotalUpBrgFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OGU0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_TotalE_REQ,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OGU1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_SbcInterTotalFault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OGU2 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_E_Req1Fault,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_SAC_IntcRequest0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_SacRequest0,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_XSignalIsr_OsCore0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_Os_XSigRecvIsrHandler,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Default_Init_Task =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_NonPreemptiveBasic_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Default_Init_Task,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Default_Init_Task_Trusted =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_NonPreemptiveBasic_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Default_Init_Task_Trusted,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_IdleTask_OsCore0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio4294967295_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Os_IdleTask,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_1000ms_Core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio41_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_1000ms_Core0,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_100ms_Core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio39_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_100ms_Core0,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_10ms_Core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio40_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_10ms_Core0,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_5ms_Core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio45_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_5ms_Core0,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_ApplicationInit_Core0 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Task_Prio50_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_ApplicationInit_Core0,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextStackConfigType, OS_CONST) OsCfg_Hal_Stack_OsCore0_Kernel =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore0_Kernel_Dyn)),
  (uint32)0uL,
  0uL,
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Os_CoreInitHook_OsCore1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Init_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_HookWrapperOs_CoreInitHook,
  (uint32)&Os_TrapHookReturn,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_ErrorHook_OsCore1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Error_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_HookWrapperStatusHook,
  (uint32)&Os_TrapHookReturn,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_CounterIsr_SystemTimer_core1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_Os_TimerPfrtIsr,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TOM0_INT3 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_SlowInterrupt,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_GTM_TOM0_INT7 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_FastInterrupt,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_XSignalIsr_OsCore1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Isr_Core_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)20u,
  (uint32)&Os_Isr_Os_XSigRecvIsrHandler,
  (uint32)&Os_TrapIsrEpilogue,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Default_Init_Task_Core1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Task_NonPreemptiveBasic_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Default_Init_Task_Core1,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_Default_Init_Task_Core1_Trusted =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Task_NonPreemptiveBasic_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Default_Init_Task_Core1_Trusted,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_IdleTask_OsCore1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Task_Prio4294967295_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_Os_IdleTask,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_10ms_Core1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Task_Prio40_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_10ms_Core1,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextConfigType, OS_CONST) OsCfg_Hal_Context_OsTask_ApplicationInit_Core1 =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Task_Prio50_Dyn)),
  (uint32)Os_Hal_ProcessorMode_System,
  (uint32)OS_HAL_TASK_LEVEL,
  (uint32)&Os_Task_OsTask_ApplicationInit_Core1,
  (uint32)&Os_TrapTaskMissingTerminateTask,
  (uint32)0uL,
  0uL,
};
CONST(Os_Hal_ContextStackConfigType, OS_CONST) OsCfg_Hal_Stack_OsCore1_Kernel =
{
  (uint32)(OS_STACK_GETLIMIT(OsCfg_Stack_OsCore1_Kernel_Dyn)),
  (uint32)0uL,
  0uL,
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2VAR(Os_ExceptionContextType, AUTOMATIC, OS_CONST) OsCfg_Hal_Context_ExceptionContextRef[OS_CFG_COREPHYSICALID_COUNT + 1u] =
{
  &OsCfg_Hal_Context_OsCore0_ExceptionContext,
  &OsCfg_Hal_Context_OsCore1_ExceptionContext,
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
