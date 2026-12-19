#define OS_APPLICATION_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Application_Cfg.h"
#include "Os_Application_Lcfg.h"
#include "Os_Application.h"
#include "Os_Alarm_Lcfg.h"
#include "Os_Alarm.h"
#include "Os_Common.h"
#include "Os_Core_Lcfg.h"
#include "Os_Counter_Lcfg.h"
#include "Os_Counter.h"
#include "Os_Hook_Lcfg.h"
#include "Os_Isr_Lcfg.h"
#include "Os_ScheduleTable_Lcfg.h"
#include "Os_ScheduleTable.h"
#include "Os_ServiceFunction_Lcfg.h"
#include "Os_Task_Lcfg.h"
#include "Os_Timer.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_AppType, OS_VAR_NOINIT) OsCfg_App_SystemApplication_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_AppType, OS_VAR_NOINIT) OsCfg_App_SystemApplication_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_AlarmConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_AlarmRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_ALARMS + 1u] =
{
  OS_ALARM_CASTCONFIG_ALARMACTIVATETASK_2_ALARM(OsCfg_Alarm_Rte_Al_TE_ASW_FSM_C0_FlipLedChannel),
  OS_ALARM_CASTCONFIG_ALARMACTIVATETASK_2_ALARM(OsCfg_Alarm_Rte_Al_TE_CanTp_CanTp_MainFunction),
  OS_ALARM_CASTCONFIG_ALARMACTIVATETASK_2_ALARM(OsCfg_Alarm_Rte_Al_TE_OsTask_100ms_Core0_0_100ms),
  NULL_PTR
};
OS_LOCAL CONST(Os_CounterConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_CounterRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_COUNTERS + 1u] =
{
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core0),
  NULL_PTR
};
OS_LOCAL CONST(Os_HookConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_HookRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_HOOKS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_IsrConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_IsrRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_ISRS + 1u] =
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
OS_LOCAL CONST(Os_IsrCat1ConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_Cat1IsrRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_CAT1ISRS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_SchTConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_SchTRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_SCHTS + 1u] =
{
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0),
  NULL_PTR
};
OS_LOCAL CONST(Os_TaskConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_TaskRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_TASKS + 1u] =
{
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Trusted),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_IdleTask_OsCore0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_1000ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_100ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_10ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_5ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_ApplicationInit_Core0),
  NULL_PTR
};
OS_LOCAL CONST(Os_ServiceConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore0_ServiceRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_SERVICES + 1u] =
{
  NULL_PTR
};
CONST(Os_AppConfigType, OS_CONST) OsCfg_App_SystemApplication_OsCore0 =
{
  &OsCfg_App_SystemApplication_OsCore0_Dyn,
  &OsCfg_Core_OsCore0,
  OS_APPID2MASK(SystemApplication_OsCore0),
  OsCfg_App_SystemApplication_OsCore0_TaskRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_TASKS,
  OsCfg_App_SystemApplication_OsCore0_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_ISRS,
  OsCfg_App_SystemApplication_OsCore0_Cat1IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_CAT1ISRS,
  OsCfg_App_SystemApplication_OsCore0_CounterRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_COUNTERS,
  OsCfg_App_SystemApplication_OsCore0_AlarmRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_ALARMS,
  OsCfg_App_SystemApplication_OsCore0_SchTRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_SCHTS,
  OsCfg_App_SystemApplication_OsCore0_ServiceRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_SERVICES,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  OsCfg_App_SystemApplication_OsCore0_HookRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE0_HOOKS,
  NULL_PTR,
  NULL_PTR,
  TRUE,
  TRUE,
  FALSE,
  SystemApplication_OsCore0
};

#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_AlarmConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_AlarmRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_ALARMS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_CounterConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_CounterRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_COUNTERS + 1u] =
{
  OS_COUNTER_CASTCONFIG_TIMERPFRT_2_COUNTER(OsCfg_Counter_SystemTimer_core1),
  NULL_PTR
};
OS_LOCAL CONST(Os_HookConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_HookRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_HOOKS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_IsrConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_IsrRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_ISRS + 1u] =
{
  OS_TIMER_CASTCONFIG_TIMERISR_2_ISR(OsCfg_Isr_CounterIsr_SystemTimer_core1),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT3),
  OS_ISR_CASTCONFIG_ISR_2_ISR(OsCfg_Isr_GTM_TOM0_INT7),
  OS_XSIGNAL_CASTCONFIG_XSIGNALISR_2_ISR(OsCfg_Isr_XSignalIsr_OsCore1),
  NULL_PTR
};
OS_LOCAL CONST(Os_IsrCat1ConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_Cat1IsrRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_CAT1ISRS + 1u] =
{
  NULL_PTR
};
OS_LOCAL CONST(Os_SchTConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_SchTRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_SCHTS + 1u] =
{
  OS_SCHT_CASTCONFIG_SCHT_2_SCHT(OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1),
  NULL_PTR
};
OS_LOCAL CONST(Os_TaskConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_TaskRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_TASKS + 1u] =
{
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Core1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Core1_Trusted),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_IdleTask_OsCore1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_10ms_Core1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_ApplicationInit_Core1),
  NULL_PTR
};
OS_LOCAL CONST(Os_ServiceConfigRefType, OS_CONST) OsCfg_App_SystemApplication_OsCore1_ServiceRefs[OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_SERVICES + 1u] =
{
  NULL_PTR
};
CONST(Os_AppConfigType, OS_CONST) OsCfg_App_SystemApplication_OsCore1 =
{
  &OsCfg_App_SystemApplication_OsCore1_Dyn,
  &OsCfg_Core_OsCore1,
  OS_APPID2MASK(SystemApplication_OsCore1),
  OsCfg_App_SystemApplication_OsCore1_TaskRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_TASKS,
  OsCfg_App_SystemApplication_OsCore1_IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_ISRS,
  OsCfg_App_SystemApplication_OsCore1_Cat1IsrRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_CAT1ISRS,
  OsCfg_App_SystemApplication_OsCore1_CounterRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_COUNTERS,
  OsCfg_App_SystemApplication_OsCore1_AlarmRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_ALARMS,
  OsCfg_App_SystemApplication_OsCore1_SchTRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_SCHTS,
  OsCfg_App_SystemApplication_OsCore1_ServiceRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_SERVICES,
  NULL_PTR,
  NULL_PTR,
  NULL_PTR,
  OsCfg_App_SystemApplication_OsCore1_HookRefs,
  (Os_ObjIdxType)OS_CFG_NUM_APP_SYSTEMAPPLICATION_OSCORE1_HOOKS,
  NULL_PTR,
  NULL_PTR,
  TRUE,
  TRUE,
  FALSE,
  SystemApplication_OsCore1
};

#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_AppConfigType, OS_CONST, OS_CONST) OsCfg_AppRefs[OS_APPID_COUNT + 1] =
{
  &OsCfg_App_SystemApplication_OsCore0,
  &OsCfg_App_SystemApplication_OsCore1,
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
