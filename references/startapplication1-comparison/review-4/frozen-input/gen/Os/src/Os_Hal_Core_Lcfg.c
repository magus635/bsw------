#define OS_HAL_CORE_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hal_Core_Lcfg.h"
#include "Os_Hal_Core.h"
#include "Os_Hal_Context_Lcfg.h"
#include "Os_Hal_Entry_Lcfg.h"
#include "Os_Hal_Interrupt_Lcfg.h"
#include "Os_Hal_Kernel_Lcfg.h"

#define OS_START_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_Hal_ExcEntryRegSaveType, OS_VAR_NOINIT_FAST) OsCfg_Hal_ExcEntryRegSaveVar_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_Hal_ExcEntryRegSaveType, OS_VAR_NOINIT_FAST) OsCfg_Hal_ExcEntryRegSaveVar_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_Hal_Core2ThreadType, OS_VAR_NOINIT_FAST) OsCfg_Hal_Core2Thread_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_Hal_Core2ThreadType, OS_VAR_NOINIT_FAST) OsCfg_Hal_Core2Thread_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_IsrHwConfigType, OS_CONST, OS_CONST)
  OsCfg_Hal_Core_OsCore0_InterruptSourceRefs[OS_CFG_NUM_CORE_OSCORE0_INTERRUPTSOURCEREFS + 1u] =
{
  &OsCfg_Isr_CounterIsr_SystemTimer_core0_HwConfig,
  NULL_PTR
};
CONST(Os_Hal_CoreConfigType, OS_CONST) OsCfg_Hal_Core_OsCore0 =
{
  0,
  (uint32)(&_start)
};
CONST(Os_Hal_CoreAsrConfigType, OS_CONST) OsCfg_Hal_CoreAsr_OsCore0 =
{
  &OsCfg_Hal_ExcEntryRegSaveVar_OsCore0_Dyn,
  (Os_Hal_ExceptionTableType)OsCfg_Hal_Core_OsCore0_ExceptionTable,
  {NULL_PTR},
  NULL_PTR,
  (Os_AddressOfConstType)(NULL_PTR),
  (Os_AddressOfConstType)(NULL_PTR)
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_IsrHwConfigType, OS_CONST, OS_CONST)
  OsCfg_Hal_Core_OsCore1_InterruptSourceRefs[OS_CFG_NUM_CORE_OSCORE1_INTERRUPTSOURCEREFS + 1u] =
{
  &OsCfg_Isr_CounterIsr_SystemTimer_core1_HwConfig,
  NULL_PTR
};
CONST(Os_Hal_CoreConfigType, OS_CONST) OsCfg_Hal_Core_OsCore1 =
{
  1,
  (uint32)(&_start)
};
CONST(Os_Hal_CoreAsrConfigType, OS_CONST) OsCfg_Hal_CoreAsr_OsCore1 =
{
  &OsCfg_Hal_ExcEntryRegSaveVar_OsCore1_Dyn,
  (Os_Hal_ExceptionTableType)OsCfg_Hal_Core_OsCore1_ExceptionTable,
  {NULL_PTR},
  NULL_PTR,
  (Os_AddressOfConstType)(NULL_PTR),
  (Os_AddressOfConstType)(NULL_PTR)
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_Core2ThreadConfigType, OS_CONST) OsCfg_Hal_Core2Thread =
{
  {
    &OsCfg_Hal_Core2Thread_OsCore0_Dyn,
    &OsCfg_Hal_Core2Thread_OsCore1_Dyn,
  }
};
CONST(Os_Hal_SystemConfigType, OS_CONST) OsCfg_Hal_System =
{
  0,
};
CONSTP2CONST(Os_IsrHwConfigType, OS_CONST, OS_CONST)
  OsCfg_Hal_System_InterruptSourceRefs[OS_CFG_NUM_SYSTEM_INTERRUPTSOURCEREFS + 1u] =
{
  &OsCfg_Isr_CAN_02_RXFIFO_ISR_HwConfig,
  &OsCfg_Isr_CAN_02_RX_ISR_HwConfig,
  &OsCfg_Isr_CAN_02_TX_ISR_HwConfig,
  &OsCfg_Isr_GTM_TIM0_INT0_HwConfig,
  &OsCfg_Isr_GTM_TIM0_INT2_HwConfig,
  &OsCfg_Isr_GTM_TIM0_INT4_HwConfig,
  &OsCfg_Isr_GTM_TIM1_INT0_HwConfig,
  &OsCfg_Isr_GTM_TIM1_INT1_HwConfig,
  &OsCfg_Isr_GTM_TIM1_INT3_HwConfig,
  &OsCfg_Isr_GTM_TIM1_INT4_HwConfig,
  &OsCfg_Isr_GTM_TIM1_INT6_HwConfig,
  &OsCfg_Isr_GTM_TIM2_INT1_HwConfig,
  &OsCfg_Isr_GTM_TIM2_INT3_HwConfig,
  &OsCfg_Isr_GTM_TIM2_INT4_HwConfig,
  &OsCfg_Isr_GTM_TIM2_INT5_HwConfig,
  &OsCfg_Isr_GTM_TOM0_INT3_HwConfig,
  &OsCfg_Isr_GTM_TOM0_INT7_HwConfig,
  &OsCfg_Isr_OGU0_HwConfig,
  &OsCfg_Isr_OGU1_HwConfig,
  &OsCfg_Isr_OGU2_HwConfig,
  &OsCfg_Isr_SAC_IntcRequest0_HwConfig,
  &OsCfg_Isr_XSignalIsr_OsCore0_HwConfig,
  &OsCfg_Isr_XSignalIsr_OsCore1_HwConfig,
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
