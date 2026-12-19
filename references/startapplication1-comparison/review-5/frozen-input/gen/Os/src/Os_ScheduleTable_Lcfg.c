#define OS_SCHEDULETABLE_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_ScheduleTable_Cfg.h"
#include "Os_ScheduleTable_Lcfg.h"
#include "Os_ScheduleTable.h"
#include "Os_Application_Lcfg.h"
#include "Os_Cfg.h"
#include "Os_Common.h"
#include "Os_Task_Lcfg.h"
#include "Os_Hal_Cfg.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SchTType, OS_VAR_NOINIT) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_1;
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_DummyLast;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SchTType, OS_VAR_NOINIT) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_1;
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_DummyLast;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"

#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_SchTExPoActionTaskConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_1_Tasks[OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE0_1_TASKS] =
{
  { &OsCfg_Task_OsTask_10ms_Core0 }
};
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_1 =
{
  OS_SCHT_CASTCONFIG_SCHTEXPO_2_SCHTEXPO(OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_DummyLast),
  OS_SCHT_EXPO_KIND_EXECUTE,
  OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_1_Tasks,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE0_1_TASKS,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE0_1_EVENTS,
  ((Os_TickType)10)
};
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_DummyLast =
{
  NULL_PTR,
  OS_SCHT_EXPO_KIND_EXECUTE_CYCLIC,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE0_DUMMYLAST_TASKS,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE0_DUMMYLAST_EVENTS,
  ((Os_TickType)0)
};
CONST(Os_SchTConfigType, OS_CONST) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0 =
{
  {
    OS_SCHT_CASTDYN_SCHT_2_JOB(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0_Dyn),
    OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core0),
    &Os_SchTWorkScheduleTable
  },
  {
    0u,
    OS_SCHT_AUTOSTART_NON,
    OS_APPMODE_NONE
  },
  OS_SCHT_SYNC_KIND_NON,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  &OsCfg_App_SystemApplication_OsCore0,
  OS_SCHT_CASTCONFIG_SCHTEXPO_2_SCHTEXPO(OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core0_1),
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0)
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_SchTExPoActionTaskConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_1_Tasks[OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE1_1_TASKS] =
{
  { &OsCfg_Task_OsTask_10ms_Core1 }
};
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_1 =
{
  OS_SCHT_CASTCONFIG_SCHTEXPO_2_SCHTEXPO(OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_DummyLast),
  OS_SCHT_EXPO_KIND_EXECUTE,
  OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_1_Tasks,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE1_1_TASKS,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE1_1_EVENTS,
  ((Os_TickType)10)
};
OS_LOCAL CONST(Os_SchTExPoConfigType, OS_CONST) OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_DummyLast =
{
  NULL_PTR,
  OS_SCHT_EXPO_KIND_EXECUTE_CYCLIC,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE1_DUMMYLAST_TASKS,
  NULL_PTR,
  OS_CFG_NUM_EXPO_MAINSCHEDULETABLE_OSTASK_10MS_CORE1_DUMMYLAST_EVENTS,
  ((Os_TickType)0)
};
CONST(Os_SchTConfigType, OS_CONST) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1 =
{
  {
    OS_SCHT_CASTDYN_SCHT_2_JOB(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1_Dyn),
    OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core1),
    &Os_SchTWorkScheduleTable
  },
  {
    0u,
    OS_SCHT_AUTOSTART_NON,
    OS_APPMODE_NONE
  },
  OS_SCHT_SYNC_KIND_NON,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  &OsCfg_App_SystemApplication_OsCore1,
  OS_SCHT_CASTCONFIG_SCHTEXPO_2_SCHTEXPO(OsCfg_ExPo_MainScheduleTable_OsTask_10ms_Core1_1),
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1)
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_SchTConfigType, OS_CONST, OS_CONST) OsCfg_SchTRefs[OS_SCHTID_COUNT + 1] =
{
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0),
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1),
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
