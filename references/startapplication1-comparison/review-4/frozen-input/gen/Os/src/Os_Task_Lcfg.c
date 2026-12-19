#define OS_TASK_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Task_Lcfg.h"
#include "Os_Task.h"
#include "Os_AccessCheck_Lcfg.h"
#include "Os_Application_Lcfg.h"
#include "Os_Common.h"
#include "Os_Core_Lcfg.h"
#include "Os_Core.h"
#include "Os_Error.h"
#include "Os_Ioc.h"
#include "Os_Lcfg.h"
#include "Os_MemoryProtection_Lcfg.h"
#include "Os_Scheduler_Types.h"
#include "Os_Stack_Lcfg.h"
#include "Os_TaskInt.h"
#include "Os_Thread.h"
#include "Os_TimingProtection_Lcfg.h"
#include "Os_Trace_Lcfg.h"
#include "Os_Hal_Context_Lcfg.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_Default_Init_Task_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_Default_Init_Task_Trusted_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_IdleTask_OsCore0_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_1000ms_Core0_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_100ms_Core0_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_10ms_Core0_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_5ms_Core0_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_ApplicationInit_Core0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_Default_Init_Task_Core1_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_Default_Init_Task_Core1_Trusted_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_IdleTask_OsCore1_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_10ms_Core1_Dyn;
OS_LOCAL VAR(Os_TaskType, OS_VAR_NOINIT) OsCfg_Task_OsTask_ApplicationInit_Core1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task =
{
  {
    &OsCfg_Hal_Context_Default_Init_Task,
    &OsCfg_Hal_Context_Default_Init_Task_Dyn,
    &OsCfg_Stack_OsCore0_Task_NonPreemptiveBasic,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_Default_Init_Task_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)0u,
  Default_Init_Task,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_ANY,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_PROHIBITED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Trusted =
{
  {
    &OsCfg_Hal_Context_Default_Init_Task_Trusted,
    &OsCfg_Hal_Context_Default_Init_Task_Trusted_Dyn,
    &OsCfg_Stack_OsCore0_Task_NonPreemptiveBasic,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_Default_Init_Task_Trusted_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)1u,
  Default_Init_Task_Trusted,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OSDEFAULTAPPMODE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_PROHIBITED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_IdleTask_OsCore0 =
{
  {
    &OsCfg_Hal_Context_IdleTask_OsCore0,
    &OsCfg_Hal_Context_IdleTask_OsCore0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio4294967295,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_IdleTask_OsCore0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)6u,
  IdleTask_OsCore0,
  (Os_TaskPrioType)6u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_ANY,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_1000ms_Core0 =
{
  {
    &OsCfg_Hal_Context_OsTask_1000ms_Core0,
    &OsCfg_Hal_Context_OsTask_1000ms_Core0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio41,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_1000ms_Core0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)3u,
  OsTask_1000ms_Core0,
  (Os_TaskPrioType)3u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_100ms_Core0 =
{
  {
    &OsCfg_Hal_Context_OsTask_100ms_Core0,
    &OsCfg_Hal_Context_OsTask_100ms_Core0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio39,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_100ms_Core0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)5u,
  OsTask_100ms_Core0,
  (Os_TaskPrioType)5u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_10ms_Core0 =
{
  {
    &OsCfg_Hal_Context_OsTask_10ms_Core0,
    &OsCfg_Hal_Context_OsTask_10ms_Core0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio40,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_10ms_Core0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)4u,
  OsTask_10ms_Core0,
  (Os_TaskPrioType)4u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_5ms_Core0 =
{
  {
    &OsCfg_Hal_Context_OsTask_5ms_Core0,
    &OsCfg_Hal_Context_OsTask_5ms_Core0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio45,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_5ms_Core0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)2u,
  OsTask_5ms_Core0,
  (Os_TaskPrioType)2u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_ApplicationInit_Core0 =
{
  {
    &OsCfg_Hal_Context_OsTask_ApplicationInit_Core0,
    &OsCfg_Hal_Context_OsTask_ApplicationInit_Core0_Dyn,
    &OsCfg_Stack_OsCore0_Task_Prio50,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_ApplicationInit_Core0_Dyn),
    &OsCfg_App_SystemApplication_OsCore0,
    &OsCfg_Core_OsCore0,
    &OsCfg_Core_OsCore0_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)0u,
  OsTask_ApplicationInit_Core0,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Core1 =
{
  {
    &OsCfg_Hal_Context_Default_Init_Task_Core1,
    &OsCfg_Hal_Context_Default_Init_Task_Core1_Dyn,
    &OsCfg_Stack_OsCore1_Task_NonPreemptiveBasic,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_Default_Init_Task_Core1_Dyn),
    &OsCfg_App_SystemApplication_OsCore1,
    &OsCfg_Core_OsCore1,
    &OsCfg_Core_OsCore1_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)0u,
  Default_Init_Task_Core1,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_ANY,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_PROHIBITED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Core1_Trusted =
{
  {
    &OsCfg_Hal_Context_Default_Init_Task_Core1_Trusted,
    &OsCfg_Hal_Context_Default_Init_Task_Core1_Trusted_Dyn,
    &OsCfg_Stack_OsCore1_Task_NonPreemptiveBasic,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_Default_Init_Task_Core1_Trusted_Dyn),
    &OsCfg_App_SystemApplication_OsCore1,
    &OsCfg_Core_OsCore1,
    &OsCfg_Core_OsCore1_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)1u,
  Default_Init_Task_Core1_Trusted,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OSDEFAULTAPPMODE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_PROHIBITED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_IdleTask_OsCore1 =
{
  {
    &OsCfg_Hal_Context_IdleTask_OsCore1,
    &OsCfg_Hal_Context_IdleTask_OsCore1_Dyn,
    &OsCfg_Stack_OsCore1_Task_Prio4294967295,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_IdleTask_OsCore1_Dyn),
    &OsCfg_App_SystemApplication_OsCore1,
    &OsCfg_Core_OsCore1,
    &OsCfg_Core_OsCore1_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)6u,
  IdleTask_OsCore1,
  (Os_TaskPrioType)6u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_ANY,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_10ms_Core1 =
{
  {
    &OsCfg_Hal_Context_OsTask_10ms_Core1,
    &OsCfg_Hal_Context_OsTask_10ms_Core1_Dyn,
    &OsCfg_Stack_OsCore1_Task_Prio40,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_10ms_Core1_Dyn),
    &OsCfg_App_SystemApplication_OsCore1,
    &OsCfg_Core_OsCore1,
    &OsCfg_Core_OsCore1_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)4u,
  OsTask_10ms_Core1,
  (Os_TaskPrioType)4u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_ApplicationInit_Core1 =
{
  {
    &OsCfg_Hal_Context_OsTask_ApplicationInit_Core1,
    &OsCfg_Hal_Context_OsTask_ApplicationInit_Core1_Dyn,
    &OsCfg_Stack_OsCore1_Task_Prio50,
    OS_TASK_CASTDYN_TASK_2_THREAD(OsCfg_Task_OsTask_ApplicationInit_Core1_Dyn),
    &OsCfg_App_SystemApplication_OsCore1,
    &OsCfg_Core_OsCore1,
    &OsCfg_Core_OsCore1_Dyn.IntApiState,
    NULL_PTR,
    NULL_PTR,
    &OsCfg_AccessCheck_NoAccess,
    NULL_PTR,
    NULL_PTR,
    OS_CALLCONTEXT_TASK,
    &Os_TaskCallPreTaskHook,
    TRUE,
    FALSE
  },
  (Os_TaskPrioType)0u,
  OsTask_ApplicationInit_Core1,
  (Os_TaskPrioType)0u,
  (Os_ActivationCntType)1u,
  OS_APPMODE_NONE,
  (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
  0u,
  FALSE,
  (boolean)FALSE,
  OS_TASKSCHEDULE_ALLOWED
};

#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_TaskConfigType, OS_CONST, OS_CONST) OsCfg_TaskRefs[OS_TASKID_COUNT + 1] =
{
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Core1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Core1_Trusted),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_Default_Init_Task_Trusted),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_IdleTask_OsCore0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_IdleTask_OsCore1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_1000ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_100ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_10ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_10ms_Core1),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_5ms_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_ApplicationInit_Core0),
  OS_TASK_CASTCONFIG_TASK_2_TASK(OsCfg_Task_OsTask_ApplicationInit_Core1),
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
