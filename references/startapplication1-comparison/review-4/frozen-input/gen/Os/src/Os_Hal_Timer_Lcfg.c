#define OS_HAL_TIMER_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hal_Timer_Lcfg.h"
#include "Os_Hal_Timer.h"

#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_TimerFrtConfigType, OS_CONST) OsCfg_Hal_TimerFrt_SystemTimer_core0 =
{
  &Os_Hal_TimerFrtInit_Physical,
  &Os_Hal_TimerFrtGetCounterValue_Physical,
  &Os_Hal_TimerFrtSetCompareValue_Physical,
  &Os_Hal_TimerFrtGetCompareValue_Physical,
  30u,
  80u
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_Hal_TimerFrtConfigType, OS_CONST) OsCfg_Hal_TimerFrt_SystemTimer_core1 =
{
  &Os_Hal_TimerFrtInit_Physical,
  &Os_Hal_TimerFrtGetCounterValue_Physical,
  &Os_Hal_TimerFrtSetCompareValue_Physical,
  &Os_Hal_TimerFrtGetCompareValue_Physical,
  30u,
  80u
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
