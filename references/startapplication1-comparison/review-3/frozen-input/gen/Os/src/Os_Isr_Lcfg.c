#define OS_ISR_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Isr_Lcfg.h"
#include "Os_Isr.h"
#include "Os_AccessCheck_Lcfg.h"
#include "Os_Application_Lcfg.h"
#include "Os_Common.h"
#include "Os_Core_Lcfg.h"
#include "Os_Counter_Lcfg.h"
#include "Os_MemoryProtection_Lcfg.h"
#include "Os_Stack_Lcfg.h"
#include "Os_Thread.h"
#include "Os_Timer.h"
#include "Os_TimingProtection_Lcfg.h"
#include "Os_Trace_Lcfg.h"
#include "Os_XSignal_Lcfg.h"
#include "Os_XSignal.h"
#include "Os_Hal_Context_Lcfg.h"
#include "Os_Hal_Interrupt_Lcfg.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_CAN_02_RXFIFO_ISR_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_CAN_02_RX_ISR_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_CAN_02_TX_ISR_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_CounterIsr_SystemTimer_core0_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM0_INT0_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM0_INT2_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM0_INT4_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM1_INT0_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM1_INT1_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM1_INT3_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM1_INT4_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM1_INT6_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM2_INT1_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM2_INT3_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM2_INT4_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TIM2_INT5_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_OGU0_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_OGU1_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_OGU2_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_SAC_IntcRequest0_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_XSignalIsr_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_CounterIsr_SystemTimer_core1_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TOM0_INT3_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_GTM_TOM0_INT7_Dyn;
OS_LOCAL VAR(Os_IsrType, OS_VAR_NOINIT) OsCfg_Isr_XSignalIsr_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_RXFIFO_ISR_HwConfig =
{
  &OsCfg_Hal_IntIsr_CAN_02_RXFIFO_ISR,
  &OsCfg_Hal_IntIsrMap_CAN_02_RXFIFO_ISR,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_RXFIFO_ISR =
{
    {
      &OsCfg_Hal_Context_CAN_02_RXFIFO_ISR,
      &OsCfg_Hal_Context_OsCore0_Isr_Level18_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_CAN_02_RXFIFO_ISR_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_CAN_02_RXFIFO_ISR_HwConfig,
    CAN_02_RXFIFO_ISR,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_RX_ISR_HwConfig =
{
  &OsCfg_Hal_IntIsr_CAN_02_RX_ISR,
  &OsCfg_Hal_IntIsrMap_CAN_02_RX_ISR,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_RX_ISR =
{
    {
      &OsCfg_Hal_Context_CAN_02_RX_ISR,
      &OsCfg_Hal_Context_OsCore0_Isr_Level18_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_CAN_02_RX_ISR_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_CAN_02_RX_ISR_HwConfig,
    CAN_02_RX_ISR,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CAN_02_TX_ISR_HwConfig =
{
  &OsCfg_Hal_IntIsr_CAN_02_TX_ISR,
  &OsCfg_Hal_IntIsrMap_CAN_02_TX_ISR,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_CAN_02_TX_ISR =
{
    {
      &OsCfg_Hal_Context_CAN_02_TX_ISR,
      &OsCfg_Hal_Context_OsCore0_Isr_Level18_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_CAN_02_TX_ISR_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_CAN_02_TX_ISR_HwConfig,
    CAN_02_TX_ISR,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core0_HwConfig =
{
  &OsCfg_Hal_IntIsr_CounterIsr_SystemTimer_core0,
  &OsCfg_Hal_IntIsrMap_CounterIsr_SystemTimer_core0,
  FALSE,
  FALSE
};
CONST(Os_TimerIsrConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core0 =
{
  {
    {
      &OsCfg_Hal_Context_CounterIsr_SystemTimer_core0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level17_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_CounterIsr_SystemTimer_core0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_CounterIsr_SystemTimer_core0_HwConfig,
    CounterIsr_SystemTimer_core0,
    FALSE
  },
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core0)
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT0_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM0_INT0,
  &OsCfg_Hal_IntIsrMap_GTM_TIM0_INT0,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT0 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM0_INT0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level16_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM0_INT0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM0_INT0_HwConfig,
    GTM_TIM0_INT0,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT2_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM0_INT2,
  &OsCfg_Hal_IntIsrMap_GTM_TIM0_INT2,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT2 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM0_INT2,
      &OsCfg_Hal_Context_OsCore0_Isr_Level11_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM0_INT2_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM0_INT2_HwConfig,
    GTM_TIM0_INT2,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT4_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM0_INT4,
  &OsCfg_Hal_IntIsrMap_GTM_TIM0_INT4,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM0_INT4 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM0_INT4,
      &OsCfg_Hal_Context_OsCore0_Isr_Level10_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM0_INT4_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM0_INT4_HwConfig,
    GTM_TIM0_INT4,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT0_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM1_INT0,
  &OsCfg_Hal_IntIsrMap_GTM_TIM1_INT0,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT0 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM1_INT0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level9_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM1_INT0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM1_INT0_HwConfig,
    GTM_TIM1_INT0,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT1_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM1_INT1,
  &OsCfg_Hal_IntIsrMap_GTM_TIM1_INT1,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT1 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM1_INT1,
      &OsCfg_Hal_Context_OsCore0_Isr_Level8_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM1_INT1_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM1_INT1_HwConfig,
    GTM_TIM1_INT1,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT3_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM1_INT3,
  &OsCfg_Hal_IntIsrMap_GTM_TIM1_INT3,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT3 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM1_INT3,
      &OsCfg_Hal_Context_OsCore0_Isr_Level12_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM1_INT3_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM1_INT3_HwConfig,
    GTM_TIM1_INT3,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT4_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM1_INT4,
  &OsCfg_Hal_IntIsrMap_GTM_TIM1_INT4,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT4 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM1_INT4,
      &OsCfg_Hal_Context_OsCore0_Isr_Level14_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM1_INT4_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM1_INT4_HwConfig,
    GTM_TIM1_INT4,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT6_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM1_INT6,
  &OsCfg_Hal_IntIsrMap_GTM_TIM1_INT6,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM1_INT6 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM1_INT6,
      &OsCfg_Hal_Context_OsCore0_Isr_Level5_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM1_INT6_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM1_INT6_HwConfig,
    GTM_TIM1_INT6,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT1_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM2_INT1,
  &OsCfg_Hal_IntIsrMap_GTM_TIM2_INT1,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT1 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM2_INT1,
      &OsCfg_Hal_Context_OsCore0_Isr_Level15_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM2_INT1_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM2_INT1_HwConfig,
    GTM_TIM2_INT1,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT3_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM2_INT3,
  &OsCfg_Hal_IntIsrMap_GTM_TIM2_INT3,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT3 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM2_INT3,
      &OsCfg_Hal_Context_OsCore0_Isr_Level13_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM2_INT3_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM2_INT3_HwConfig,
    GTM_TIM2_INT3,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT4_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM2_INT4,
  &OsCfg_Hal_IntIsrMap_GTM_TIM2_INT4,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT4 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM2_INT4,
      &OsCfg_Hal_Context_OsCore0_Isr_Level6_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM2_INT4_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM2_INT4_HwConfig,
    GTM_TIM2_INT4,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT5_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TIM2_INT5,
  &OsCfg_Hal_IntIsrMap_GTM_TIM2_INT5,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TIM2_INT5 =
{
    {
      &OsCfg_Hal_Context_GTM_TIM2_INT5,
      &OsCfg_Hal_Context_OsCore0_Isr_Level7_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TIM2_INT5_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TIM2_INT5_HwConfig,
    GTM_TIM2_INT5,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU0_HwConfig =
{
  &OsCfg_Hal_IntIsr_OGU0,
  &OsCfg_Hal_IntIsrMap_OGU0,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU0 =
{
    {
      &OsCfg_Hal_Context_OGU0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level4_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_OGU0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_OGU0_HwConfig,
    OGU0,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU1_HwConfig =
{
  &OsCfg_Hal_IntIsr_OGU1,
  &OsCfg_Hal_IntIsrMap_OGU1,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU1 =
{
    {
      &OsCfg_Hal_Context_OGU1,
      &OsCfg_Hal_Context_OsCore0_Isr_Level3_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_OGU1_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_OGU1_HwConfig,
    OGU1,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_OGU2_HwConfig =
{
  &OsCfg_Hal_IntIsr_OGU2,
  &OsCfg_Hal_IntIsrMap_OGU2,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_OGU2 =
{
    {
      &OsCfg_Hal_Context_OGU2,
      &OsCfg_Hal_Context_OsCore0_Isr_Level2_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_OGU2_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_OGU2_HwConfig,
    OGU2,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_SAC_IntcRequest0_HwConfig =
{
  &OsCfg_Hal_IntIsr_SAC_IntcRequest0,
  &OsCfg_Hal_IntIsrMap_SAC_IntcRequest0,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_SAC_IntcRequest0 =
{
    {
      &OsCfg_Hal_Context_SAC_IntcRequest0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level1_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_SAC_IntcRequest0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_SAC_IntcRequest0_HwConfig,
    SAC_IntcRequest0,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0_HwConfig =
{
  &OsCfg_Hal_IntIsr_XSignalIsr_OsCore0,
  &OsCfg_Hal_IntIsrMap_XSignalIsr_OsCore0,
  FALSE,
  FALSE
};
CONST(Os_XSigIsrConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore0 =
{
  {
    {
      &OsCfg_Hal_Context_XSignalIsr_OsCore0,
      &OsCfg_Hal_Context_OsCore0_Isr_Level19_Dyn,
      &OsCfg_Stack_OsCore0_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_XSignalIsr_OsCore0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_XSignalIsr_OsCore0_HwConfig,
    XSignalIsr_OsCore0,
    FALSE
  },
  &OsCfg_Isr_XSignalIsr_OsCore0_FuncTable,
  OsCfg_Isr_XSignalIsr_OsCore0_PortRefs,
  (Os_ObjIdxType)OS_CFG_NUM_ISR_XSIGNALISR_OSCORE0_PORTS,
  &OsCfg_Hal_XSig_XSignalIsr_OsCore0
};

#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core1_HwConfig =
{
  &OsCfg_Hal_IntIsr_CounterIsr_SystemTimer_core1,
  &OsCfg_Hal_IntIsrMap_CounterIsr_SystemTimer_core1,
  FALSE,
  FALSE
};
CONST(Os_TimerIsrConfigType, OS_CONST) OsCfg_Isr_CounterIsr_SystemTimer_core1 =
{
  {
    {
      &OsCfg_Hal_Context_CounterIsr_SystemTimer_core1,
      &OsCfg_Hal_Context_OsCore1_Isr_Level2_Dyn,
      &OsCfg_Stack_OsCore1_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_CounterIsr_SystemTimer_core1_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_CounterIsr_SystemTimer_core1_HwConfig,
    CounterIsr_SystemTimer_core1,
    FALSE
  },
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core1)
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT3_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TOM0_INT3,
  &OsCfg_Hal_IntIsrMap_GTM_TOM0_INT3,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT3 =
{
    {
      &OsCfg_Hal_Context_GTM_TOM0_INT3,
      &OsCfg_Hal_Context_OsCore1_Isr_Level2_Dyn,
      &OsCfg_Stack_OsCore1_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TOM0_INT3_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TOM0_INT3_HwConfig,
    GTM_TOM0_INT3,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT7_HwConfig =
{
  &OsCfg_Hal_IntIsr_GTM_TOM0_INT7,
  &OsCfg_Hal_IntIsrMap_GTM_TOM0_INT7,
  FALSE,
  FALSE
};
CONST(Os_IsrConfigType, OS_CONST) OsCfg_Isr_GTM_TOM0_INT7 =
{
    {
      &OsCfg_Hal_Context_GTM_TOM0_INT7,
      &OsCfg_Hal_Context_OsCore1_Isr_Level1_Dyn,
      &OsCfg_Stack_OsCore1_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_GTM_TOM0_INT7_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_GTM_TOM0_INT7_HwConfig,
    GTM_TOM0_INT7,
    TRUE
};

CONST(Os_IsrHwConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1_HwConfig =
{
  &OsCfg_Hal_IntIsr_XSignalIsr_OsCore1,
  &OsCfg_Hal_IntIsrMap_XSignalIsr_OsCore1,
  FALSE,
  FALSE
};
CONST(Os_XSigIsrConfigType, OS_CONST) OsCfg_Isr_XSignalIsr_OsCore1 =
{
  {
    {
      &OsCfg_Hal_Context_XSignalIsr_OsCore1,
      &OsCfg_Hal_Context_OsCore1_Isr_Level3_Dyn,
      &OsCfg_Stack_OsCore1_Isr_Core,
      OS_ISR_CASTDYN_ISR_2_THREAD(OsCfg_Isr_XSignalIsr_OsCore1_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ISR2,
      NULL_PTR,
      FALSE,
      FALSE
    },
    &OsCfg_Isr_XSignalIsr_OsCore1_HwConfig,
    XSignalIsr_OsCore1,
    FALSE
  },
  &OsCfg_Isr_XSignalIsr_OsCore1_FuncTable,
  OsCfg_Isr_XSignalIsr_OsCore1_PortRefs,
  (Os_ObjIdxType)OS_CFG_NUM_ISR_XSIGNALISR_OSCORE1_PORTS,
  &OsCfg_Hal_XSig_XSignalIsr_OsCore1
};

#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_IsrConfigType, OS_CONST, OS_CONST) OsCfg_IsrRefs[OS_ISRID_COUNT + 1] =
{
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_RXFIFO_ISR),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_RX_ISR),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_CAN_02_TX_ISR),
  OS_TIMER_CASTCONFIG_TIMERISR_2_ISR(OsCfg_Isr_CounterIsr_SystemTimer_core0),
  OS_TIMER_CASTCONFIG_TIMERISR_2_ISR(OsCfg_Isr_CounterIsr_SystemTimer_core1),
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
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT3),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT7),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU0),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_OGU2),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_SAC_IntcRequest0),
  OS_XSIGNAL_CASTCONFIG_XSIGNALISR_2_ISR(OsCfg_Isr_XSignalIsr_OsCore0),
  OS_XSIGNAL_CASTCONFIG_XSIGNALISR_2_ISR(OsCfg_Isr_XSignalIsr_OsCore1),
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
