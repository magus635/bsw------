#define OS_COUNTER_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Counter_Cfg.h"
#include "Os_Counter_Lcfg.h"
#include "Os_Counter.h"
#include "Os_Application_Lcfg.h"
#include "Os_Cfg.h"
#include "Os_Common.h"
#include "Os_Core_Lcfg.h"
#include "Os_CollectionInt.h"
#include "Os_PriorityQueue.h"
#include "Os_ArrayList.h"
#include "Os_Timer.h"
#include "Os_Hal_Cfg.h"
#include "Os_Hal_Timer_Lcfg.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_CollectionNodeType, OS_VAR_NOINIT)
  OsCfg_Counter_SystemTimer_core0_PriorityQueue_Collection_Nodes_Dyn[OS_CFG_NUM_COUNTER_SYSTEMTIMER_CORE0_JOBS + 1u];
OS_LOCAL VAR(Os_CollectionType, OS_VAR_NOINIT) OsCfg_Counter_SystemTimer_core0_PriorityQueue_Collection_Dyn;
OS_LOCAL VAR(Os_TimerPfrtType, OS_VAR_NOINIT) OsCfg_Counter_SystemTimer_core0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_CollectionNodeType, OS_VAR_NOINIT)
  OsCfg_Counter_SystemTimer_core1_PriorityQueue_Collection_Nodes_Dyn[OS_CFG_NUM_COUNTER_SYSTEMTIMER_CORE1_JOBS + 1u];
OS_LOCAL VAR(Os_CollectionType, OS_VAR_NOINIT) OsCfg_Counter_SystemTimer_core1_PriorityQueue_Collection_Dyn;
OS_LOCAL VAR(Os_TimerPfrtType, OS_VAR_NOINIT) OsCfg_Counter_SystemTimer_core1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_PriorityQueueConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core0_PriorityQueue =
{
  OsCfg_Counter_SystemTimer_core0_PriorityQueue_Collection_Nodes_Dyn,
  &OsCfg_Counter_SystemTimer_core0_PriorityQueue_Collection_Dyn,
  (Os_CollectionNodeIdxType)OS_CFG_NUM_COUNTER_SYSTEMTIMER_CORE0_JOBS
};
CONST(Os_TimerPfrtConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core0 =
{
  {
    {
      {
        OSMAXALLOWEDVALUE_SystemTimer_core0,
        OS_TIMERPFRT_GETMAXCOUNTINGVALUE(OSMAXALLOWEDVALUE_SystemTimer_core0),
        OS_TIMERPFRT_GETMAXDIFFERENTIALVALUE(OSMAXALLOWEDVALUE_SystemTimer_core0),
        OSMINCYCLE_SystemTimer_core0,
        OSTICKSPERBASE_SystemTimer_core0
      },
      OS_COUNTER_CASTCONFIG_PRIORITYQUEUE_2_COLLECTION(OsCfg_Counter_SystemTimer_core0_PriorityQueue),
      OS_COLLECTIONTYPE_PRIORITYQUEUE,
      OS_TIMERTYPE_PERIODIC_FREE_RUNNING_TIMER,
      &OsCfg_Core_OsCore0,
      &OsCfg_App_SystemApplication_OsCore0,
      (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1))
    },
    OS_ISR_CASTDYN_TIMERSW_2_TIMERPFRT(OsCfg_Counter_SystemTimer_core0_Dyn)
  },
  25000UL,
  OS_TIMERPFRT_HARDWAREGETMAXDIFFERENTIALVALUE(1073741823UL),
  OS_TIMERPFRT_HARDWAREGETMAXCOUNTINGVALUE(1073741823UL),
  &OsCfg_Hal_TimerFrt_SystemTimer_core0
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_PriorityQueueConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core1_PriorityQueue =
{
  OsCfg_Counter_SystemTimer_core1_PriorityQueue_Collection_Nodes_Dyn,
  &OsCfg_Counter_SystemTimer_core1_PriorityQueue_Collection_Dyn,
  (Os_CollectionNodeIdxType)OS_CFG_NUM_COUNTER_SYSTEMTIMER_CORE1_JOBS
};
CONST(Os_TimerPfrtConfigType, OS_CONST) OsCfg_Counter_SystemTimer_core1 =
{
  {
    {
      {
        OSMAXALLOWEDVALUE_SystemTimer_core1,
        OS_TIMERPFRT_GETMAXCOUNTINGVALUE(OSMAXALLOWEDVALUE_SystemTimer_core1),
        OS_TIMERPFRT_GETMAXDIFFERENTIALVALUE(OSMAXALLOWEDVALUE_SystemTimer_core1),
        OSMINCYCLE_SystemTimer_core1,
        OSTICKSPERBASE_SystemTimer_core1
      },
      OS_COUNTER_CASTCONFIG_PRIORITYQUEUE_2_COLLECTION(OsCfg_Counter_SystemTimer_core1_PriorityQueue),
      OS_COLLECTIONTYPE_PRIORITYQUEUE,
      OS_TIMERTYPE_PERIODIC_FREE_RUNNING_TIMER,
      &OsCfg_Core_OsCore1,
      &OsCfg_App_SystemApplication_OsCore1,
      (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1))
    },
    OS_ISR_CASTDYN_TIMERSW_2_TIMERPFRT(OsCfg_Counter_SystemTimer_core1_Dyn)
  },
  25000UL,
  OS_TIMERPFRT_HARDWAREGETMAXDIFFERENTIALVALUE(1073741823UL),
  OS_TIMERPFRT_HARDWAREGETMAXCOUNTINGVALUE(1073741823UL),
  &OsCfg_Hal_TimerFrt_SystemTimer_core1
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_CounterConfigType, OS_CONST, OS_CONST) OsCfg_CounterRefs[OS_COUNTERID_COUNT + 1u] =
{
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core0),
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core1),
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
