#ifndef OS_BARRIER_LCFG_H
# define OS_BARRIER_LCFG_H
# include "Std_Types.h"
# include "Os_Barrier_Cfg.h"
# include "Os_Barrier_Types.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_BarrierBaseConfigType, OS_CONST) OsCfg_Barrier_OsCore0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_BarrierBaseConfigType, OS_CONST) OsCfg_Barrier_OsCore1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_BARRIER_LCFG_H */
