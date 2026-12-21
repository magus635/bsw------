#ifndef OS_COUNTER_LCFG_H
# define OS_COUNTER_LCFG_H
# include "Std_Types.h"
# include "Os_Counter_Types.h"
# include "Os_Timer_Types.h"
# include "Os_PriorityQueue_Types.h"
# include "Os_ArrayList_Types.h"
# include "Os_Lcfg.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_PriorityQueueConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core0_PriorityQueue;
extern CONST(Os_TimerPfrtConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_PriorityQueueConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core1_PriorityQueue;
extern CONST(Os_TimerPfrtConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_CounterConfigType, OS_CONST, OS_CONST) OsCfg_CounterRefs[OS_COUNTERID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_COUNTER_LCFG_H */
