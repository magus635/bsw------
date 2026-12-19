#define OS_CORE_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Core_Cfg.h"
#include "Os_Core_Lcfg.h"
#include "Os_Core.h"
#include "Os_Application_Lcfg.h"
#include "Os_Barrier_Lcfg.h"
#include "Os_Common.h"
#include "Os_Hook.h"
#include "Os_Ioc_Lcfg.h"
#include "Os_Isr_Lcfg.h"
#include "Os_MemoryProtection_Lcfg.h"
#include "Os_Resource_Lcfg.h"
#include "Os_Scheduler_Lcfg.h"
#include "Os_Spinlock_Lcfg.h"
#include "Os_Stack_Lcfg.h"
#include "Os_Task_Lcfg.h"
#include "Os_TimingProtection_Lcfg.h"
#include "Os_Trace_Lcfg.h"
#include "Os.h"
#include "Os_Hal_Core_Cfg.h"
#include "Os_Hal_Core_Lcfg.h"
#include "Os_Hal_Kernel_Lcfg.h"

#define OS_START_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_CoreAsrStatusType, OS_VAR_NOINIT) OsCfg_Core_OsCore0_Status_Dyn;
#define OS_STOP_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_ThreadClassType, OS_VAR_NOINIT) OsCfg_Core_OsCore0_ThreadClass;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_CoreAsrStatusType, OS_VAR_NOINIT) OsCfg_Core_OsCore1_Status_Dyn;
#define OS_STOP_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_ThreadClassType, OS_VAR_NOINIT) OsCfg_Core_OsCore1_ThreadClass;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_CoreBootBarrierType, OS_VAR_NOINIT) OsCfg_Core_OsCore0_BootBarrier_Dyn;
OS_LOCAL VAR(Os_CoreBootBarrierType, OS_VAR_NOINIT) OsCfg_Core_OsCore1_BootBarrier_Dyn;
#define OS_STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
VAR(Os_CoreAsrType, OS_VAR_NOINIT) OsCfg_Core_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
VAR(Os_CoreAsrType, OS_VAR_NOINIT) OsCfg_Core_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_HookConfigRefType, OS_CONST) OsCfg_Core_OsCore0_HookRefs[OS_CFG_NUM_CORE_OSCORE0_HOOKS + 1u] =
{
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_Os_CoreInitHook_OsCore0),
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_ErrorHook_OsCore0),
  NULL_PTR
};
OS_LOCAL CONST(Os_AppConfigRefType, OS_CONST) OsCfg_Core_OsCore0_AppRefs[OS_CFG_NUM_CORE_OSCORE0_APPS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_IocConfigRefType, OS_CONST) OsCfg_Core_OsCore0_IocRefs[OS_CFG_NUM_CORE_OSCORE0_IOCS + 1u] =
{
  OS_IOC_CASTCONFIG_IOCREAD_2_IOC(OsCfg_IocRecv_OsIocCommunication_SlaveToMaster),
  OS_IOC_CASTCONFIG_IOCWRITE_2_IOC(OsCfg_IocSend_OsIocCommunication_MasterToSlave),
  NULL_PTR
};
OS_LOCAL CONST(Os_BarrierBaseConfigRefType, OS_CONST) OsCfg_Core_OsCore0_BarrierRefs[OS_CFG_NUM_BARRIERS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_ResourceConfigRefType, OS_CONST) OsCfg_Core_OsCore0_ResourceRefs[OS_CFG_NUM_CORE_OSCORE0_RESOURCES + 1u] =
{
  OS_RESOURCE_CASTCONFIG_RESOURCE_2_RESOURCE(OsCfg_Resource_OsResource),
  NULL_PTR
};
OS_LOCAL CONST(Os_StackConfigRefType, OS_CONST) OsCfg_Core_OsCore0_StackRefs[OS_CFG_NUM_CORE_OSCORE0_STACKS + 1u] =
{
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Error,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Init,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Isr_Core,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Kernel,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_NonPreemptiveBasic,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio39,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio40,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio41,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio4294967295,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio45,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore0_Task_Prio50,
  NULL_PTR
};
OS_LOCAL CONST(Os_IsrConfigRefType, OS_CONST) OsCfg_Core_OsCore0_IsrRefs[OS_CFG_NUM_CORE_OSCORE0_ISRS + 1u] =
{
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_RXFIFO_ISR),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_RX_ISR),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_TX_ISR),
  OS_TIMER_CASTCONFIG_TIMERISR_2_ISR(OsCfg_Isr_CounterIsr_SystemTimer_core0),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM0_INT0),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM0_INT2),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM0_INT4),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM1_INT0),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM1_INT1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM1_INT3),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM1_INT4),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM1_INT6),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM2_INT1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM2_INT3),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM2_INT4),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TIM2_INT5),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU0),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU2),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_SAC_IntcRequest0),
  OS_XSIGNAL_CASTCONFIG_XSIGNALISR_2_ISR(OsCfg_Isr_XSignalIsr_OsCore0),
  NULL_PTR
};
CONST(Os_CoreAsrConfigType, OS_CONST) OsCfg_Core_OsCore0 =
{
  {
    OS_CORE_CASTSTATUS_COREASRSTATUS_2_CORESTATUS(OsCfg_Core_OsCore0_Status_Dyn),
    &OsCfg_Hal_Core_OsCore0,
    OsCfg_Hal_Core_OsCore0_InterruptSourceRefs,
    (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_INTERRUPTSOURCEREFS,
    OS_CORE_ID_0,
    NULL_PTR,
    TRUE,
    TRUE,
    FALSE,
    TRUE
  },
  &OsCfg_Core_OsCore0_Dyn,
  &OsCfg_Scheduler_OsCore0,
  &OsCfg_Task_IdleTask_OsCore0,
  &OsCfg_App_SystemApplication_OsCore0,
  &OsCfg_Stack_OsCore0_Kernel,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  &OsCfg_Hook_ErrorHook_OsCore0,
  NULL_PTR,
  &OsCfg_Hook_Os_CoreInitHook_OsCore0,
  OsCfg_Core_OsCore0_HookRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_HOOKS,
  OsCfg_Core_OsCore0_AppRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_APPS,
  OsCfg_Core_OsCore0_ResourceRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_RESOURCES,
  &OsCfg_Hal_CoreAsr_OsCore0,
  NULL_PTR,
  NULL_PTR,
  OsCfg_Core_OsCore0_StackRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_STACKS,
  OS_COREASRCOREIDX_0,
  &OsCfg_XSig_OsCore0,
  OsCfg_Core_OsCore0_IocRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_IOCS,
  &OsCfg_Barrier_OsCore0,
  OsCfg_Core_OsCore0_BarrierRefs,
  (Os_ObjIdxType)OS_CFG_NUM_BARRIERS,
  &OsCfg_Core_OsCore0_ThreadClass,
  OsCfg_Core_OsCore0_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE0_ISRS
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_HookConfigRefType, OS_CONST) OsCfg_Core_OsCore1_HookRefs[OS_CFG_NUM_CORE_OSCORE1_HOOKS + 1u] =
{
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_Os_CoreInitHook_OsCore1),
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_ErrorHook_OsCore1),
  NULL_PTR
};
OS_LOCAL CONST(Os_AppConfigRefType, OS_CONST) OsCfg_Core_OsCore1_AppRefs[OS_CFG_NUM_CORE_OSCORE1_APPS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_IocConfigRefType, OS_CONST) OsCfg_Core_OsCore1_IocRefs[OS_CFG_NUM_CORE_OSCORE1_IOCS + 1u] =
{
  OS_IOC_CASTCONFIG_IOCREAD_2_IOC(OsCfg_IocRecv_OsIocCommunication_MasterToSlave),
  OS_IOC_CASTCONFIG_IOCWRITE_2_IOC(OsCfg_IocSend_OsIocCommunication_SlaveToMaster),
  NULL_PTR
};
OS_LOCAL CONST(Os_BarrierBaseConfigRefType, OS_CONST) OsCfg_Core_OsCore1_BarrierRefs[OS_CFG_NUM_BARRIERS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_ResourceConfigRefType, OS_CONST) OsCfg_Core_OsCore1_ResourceRefs[OS_CFG_NUM_CORE_OSCORE1_RESOURCES + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_StackConfigRefType, OS_CONST) OsCfg_Core_OsCore1_StackRefs[OS_CFG_NUM_CORE_OSCORE1_STACKS + 1u] =
{
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Error,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Init,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Isr_Core,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Kernel,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Task_NonPreemptiveBasic,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Task_Prio40,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Task_Prio4294967295,
  (Os_StackConfigRefType) &OsCfg_Stack_OsCore1_Task_Prio50,
  NULL_PTR
};
OS_LOCAL CONST(Os_IsrConfigRefType, OS_CONST) OsCfg_Core_OsCore1_IsrRefs[OS_CFG_NUM_CORE_OSCORE1_ISRS + 1u] =
{
  OS_TIMER_CASTCONFIG_TIMERISR_2_ISR(OsCfg_Isr_CounterIsr_SystemTimer_core1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT3),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT7),
  OS_XSIGNAL_CASTCONFIG_XSIGNALISR_2_ISR(OsCfg_Isr_XSignalIsr_OsCore1),
  NULL_PTR
};
CONST(Os_CoreAsrConfigType, OS_CONST) OsCfg_Core_OsCore1 =
{
  {
    OS_CORE_CASTSTATUS_COREASRSTATUS_2_CORESTATUS(OsCfg_Core_OsCore1_Status_Dyn),
    &OsCfg_Hal_Core_OsCore1,
    OsCfg_Hal_Core_OsCore1_InterruptSourceRefs,
    (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_INTERRUPTSOURCEREFS,
    OS_CORE_ID_1,
    NULL_PTR,
    TRUE,
    TRUE,
    FALSE,
    FALSE
  },
  &OsCfg_Core_OsCore1_Dyn,
  &OsCfg_Scheduler_OsCore1,
  &OsCfg_Task_IdleTask_OsCore1,
  &OsCfg_App_SystemApplication_OsCore1,
  &OsCfg_Stack_OsCore1_Kernel,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  &OsCfg_Hook_ErrorHook_OsCore1,
  NULL_PTR,
  &OsCfg_Hook_Os_CoreInitHook_OsCore1,
  OsCfg_Core_OsCore1_HookRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_HOOKS,
  OsCfg_Core_OsCore1_AppRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_APPS,
  OsCfg_Core_OsCore1_ResourceRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_RESOURCES,
  &OsCfg_Hal_CoreAsr_OsCore1,
  NULL_PTR,
  NULL_PTR,
  OsCfg_Core_OsCore1_StackRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_STACKS,
  OS_COREASRCOREIDX_1,
  &OsCfg_XSig_OsCore1,
  OsCfg_Core_OsCore1_IocRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_IOCS,
  &OsCfg_Barrier_OsCore1,
  OsCfg_Core_OsCore1_BarrierRefs,
  (Os_ObjIdxType)OS_CFG_NUM_BARRIERS,
  &OsCfg_Core_OsCore1_ThreadClass,
  OsCfg_Core_OsCore1_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_CORE_OSCORE1_ISRS
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_SpinlockConfigRefType, OS_CONST) OsCfg_SystemSpinlockRefs[OS_CFG_NUM_SYSTEM_SPINLOCKS + 1u] =
{
  &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave,
  &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster,
  NULL_PTR
};
CONSTP2VAR(Os_CoreBootBarrierType, AUTOMATIC, OS_CONST) OsCfg_CoreBootBarrierRefs[OS_COREID_COUNT + 1u] =
{
  &OsCfg_Core_OsCore0_BootBarrier_Dyn,
  &OsCfg_Core_OsCore1_BootBarrier_Dyn,
  NULL_PTR
};
CONST(Os_SystemConfigType, OS_CONST) OsCfg_System =
{
  {
    OS_VENDOR_ID,
    OS_MODULE_ID,
    OS_SW_MAJOR_VERSION,
    OS_SW_MINOR_VERSION,
    OS_SW_PATCH_VERSION
  },
  OS_COREASRCOREIDX_COUNT,
  OsCfg_SystemSpinlockRefs,
  (Os_ObjIdxType)OS_CFG_NUM_SYSTEM_SPINLOCKS,
  &OsCfg_Hal_System,
  NULL_PTR,
  OsCfg_Hal_System_InterruptSourceRefs,
  (Os_ObjIdxType)OS_CFG_NUM_SYSTEM_INTERRUPTSOURCEREFS,
  &OsCfg_Hal_Core2Thread
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
