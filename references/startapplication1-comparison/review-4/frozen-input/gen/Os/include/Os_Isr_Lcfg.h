#ifndef OS_ISR_LCFG_H
# define OS_ISR_LCFG_H
# include "Std_Types.h"
# include "Os_Isr_Types.h"
# include "Os_Lcfg.h"
# include "Os_Timer_Types.h"
# include "Os_XSignal_Types.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_RXFIFO_ISR_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_RXFIFO_ISR;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_RX_ISR_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_RX_ISR;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_TX_ISR_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_TX_ISR;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core0_HwConfig;
extern CONST(Os_TimerIsrConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core0;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT0_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT0;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT2_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT2;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT4_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT4;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT0_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT0;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT1_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT1;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT3_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT3;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT4_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT4;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT6_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT6;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT1_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT1;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT3_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT3;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT4_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT4;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT5_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT5;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU0_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU0;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU1_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU1;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU2_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU2;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_SAC_IntcRequest0_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_SAC_IntcRequest0;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_HwConfig;
extern CONST(Os_XSigIsrConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core1_HwConfig;
extern CONST(Os_TimerIsrConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core1;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT3_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT3;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT7_HwConfig;
extern CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT7;
extern CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_HwConfig;
extern CONST(Os_XSigIsrConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_IsrConfigType, OS_CONST, OS_CONST) OsCfg_IsrRefs[OS_ISRID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_ISR_LCFG_H */
