#ifndef OS_TASK_LCFG_H
# define OS_TASK_LCFG_H
# include "Std_Types.h"
# include "Os_Task_Types.h"
# include "Os_Ioc_Types.h"
# include "Os_Lcfg.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Trusted;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_IdleTask_OsCore0;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_1000ms_Core0;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_100ms_Core0;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_10ms_Core0;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_5ms_Core0;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_ApplicationInit_Core0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Core1;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_Default_Init_Task_Core1_Trusted;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_IdleTask_OsCore1;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_10ms_Core1;
extern CONST(Os_TaskConfigType, OS_CONST) OsCfg_Task_OsTask_ApplicationInit_Core1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_TaskConfigType, OS_CONST, OS_CONST) OsCfg_TaskRefs[OS_TASKID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_TASK_LCFG_H */
