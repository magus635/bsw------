#define OS_HAL_INTERRUPT_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hal_Interrupt_Lcfg.h"
#include "Os_Hal_Interrupt.h"
#include "Os_Hal_Core.h"

#define OS_START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_CAN_02_RXFIFO_ISR_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_CAN_02_RX_ISR_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_CAN_02_TX_ISR_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_CounterIsr_SystemTimer_core0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_CounterIsr_SystemTimer_core1_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM0_INT0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM0_INT2_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM0_INT4_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM1_INT0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM1_INT1_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM1_INT3_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM1_INT4_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM1_INT6_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM2_INT1_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM2_INT3_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM2_INT4_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TIM2_INT5_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TOM0_INT3_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_GTM_TOM0_INT7_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_OGU0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_OGU1_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_OGU2_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_SAC_IntcRequest0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_XSignalIsr_OsCore0_SenderID_Dyn;
OS_LOCAL VAR(Os_Hal_IntIsrSenderCoreID, OS_VAR_NOINIT) OsCfg_Hal_Isr_XSignalIsr_OsCore1_SenderID_Dyn;
#define OS_STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_CAN_02_RXFIFO_ISR =
{
  70u,
  272u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_CAN_02_RXFIFO_ISR_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_CAN_02_RXFIFO_ISR =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_CAN_02_RX_ISR =
{
  70u,
  269u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_CAN_02_RX_ISR_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_CAN_02_RX_ISR =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_CAN_02_TX_ISR =
{
  70u,
  270u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_CAN_02_TX_ISR_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_CAN_02_TX_ISR =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_CounterIsr_SystemTimer_core0 =
{
  80u,
  30u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_CounterIsr_SystemTimer_core0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_CounterIsr_SystemTimer_core0 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM0_INT0 =
{
  82u,
  748u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM0_INT0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM0_INT0 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM0_INT2 =
{
  87u,
  750u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM0_INT2_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM0_INT2 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM0_INT4 =
{
  88u,
  752u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM0_INT4_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM0_INT4 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM1_INT0 =
{
  89u,
  756u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM1_INT0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM1_INT0 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM1_INT1 =
{
  90u,
  757u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM1_INT1_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM1_INT1 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM1_INT3 =
{
  86u,
  759u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM1_INT3_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM1_INT3 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM1_INT4 =
{
  84u,
  760u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM1_INT4_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM1_INT4 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM1_INT6 =
{
  93u,
  762u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM1_INT6_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM1_INT6 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM2_INT1 =
{
  83u,
  765u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM2_INT1_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM2_INT1 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM2_INT3 =
{
  85u,
  767u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM2_INT3_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM2_INT3 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM2_INT4 =
{
  92u,
  768u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM2_INT4_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM2_INT4 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TIM2_INT5 =
{
  91u,
  769u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TIM2_INT5_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TIM2_INT5 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_OGU0 =
{
  94u,
  671u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_OGU0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_OGU0 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_OGU1 =
{
  95u,
  672u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_OGU1_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_OGU1 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_OGU2 =
{
  96u,
  673u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_OGU2_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_OGU2 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_SAC_IntcRequest0 =
{
  100u,
  62u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_SAC_IntcRequest0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_SAC_IntcRequest0 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_XSignalIsr_OsCore0 =
{
  20u,
  32u,
  0u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_XSignalIsr_OsCore0_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_XSignalIsr_OsCore0 =
{
  (uint32)0
};
CONST(Os_Hal_XSigInterruptConfigType, OS_CONST) OsCfg_Hal_XSig_XSignalIsr_OsCore0 =
{
  32u, 0u
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_CounterIsr_SystemTimer_core1 =
{
  80u,
  30u,
  1u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_CounterIsr_SystemTimer_core1_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_CounterIsr_SystemTimer_core1 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TOM0_INT3 =
{
  80u,
  773u,
  1u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TOM0_INT3_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TOM0_INT3 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_GTM_TOM0_INT7 =
{
  81u,
  775u,
  1u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_GTM_TOM0_INT7_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_GTM_TOM0_INT7 =
{
  (uint32)0
};
CONST(Os_Hal_IntIsrConfigType, OS_CONST) OsCfg_Hal_IntIsr_XSignalIsr_OsCore1 =
{
  20u,
  34u,
  1u,
  OS_HAL_ISR_INTC_ROOT,
  OS_HAL_ISR_TYPE_IRQ,
  &OsCfg_Hal_Isr_XSignalIsr_OsCore1_SenderID_Dyn,
  OS_HAL_ISR_TRIGGER_TYPE_LEVEL
};
CONST(Os_Hal_IntIsrMapConfigType, OS_CONST) OsCfg_Hal_IntIsrMap_XSignalIsr_OsCore1 =
{
  (uint32)0
};
CONST(Os_Hal_XSigInterruptConfigType, OS_CONST) OsCfg_Hal_XSig_XSignalIsr_OsCore1 =
{
  34u, 1u
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
