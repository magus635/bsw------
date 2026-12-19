#ifndef OS_ACCESSCHECK_LCFG_H
# define OS_ACCESSCHECK_LCFG_H
# include "Std_Types.h"
# include "Os_AccessCheck_Types.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"

#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"

#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_AccessCheckConfigType, OS_CONST) OsCfg_AccessCheck_NoAccess;
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_ACCESSCHECK_LCFG_H */
