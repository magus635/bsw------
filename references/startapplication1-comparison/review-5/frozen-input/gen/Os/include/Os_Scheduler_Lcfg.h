#ifndef OS_SCHEDULER_LCFG_H
# define OS_SCHEDULER_LCFG_H
# include "Std_Types.h"
# include "Os_Scheduler_Types.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_SchedulerConfigType, OS_CONST) OsCfg_Scheduler_OsCore0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_SchedulerConfigType, OS_CONST) OsCfg_Scheduler_OsCore1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_SCHEDULER_LCFG_H */
