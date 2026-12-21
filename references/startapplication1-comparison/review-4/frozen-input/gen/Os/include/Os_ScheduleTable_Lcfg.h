#ifndef OS_SCHEDULETABLE_LCFG_H
# define OS_SCHEDULETABLE_LCFG_H
# include "Std_Types.h"
# include "Os_ScheduleTable_Types.h"
# include "Os_Lcfg.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_SchTConfigType, OS_CONST) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_SchTConfigType, OS_CONST) OsCfg_SchT_MainScheduleTable_OsTask_10ms_Core1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_SchTConfigType, OS_CONST, OS_CONST) OsCfg_SchTRefs[OS_SCHTID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_SCHEDULETABLE_LCFG_H */
