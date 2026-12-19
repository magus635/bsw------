#ifndef OS_APPLICATION_LCFG_H
# define OS_APPLICATION_LCFG_H
# include "Std_Types.h"
# include "Os_Application_Types.h"
# include "Os_Lcfg.h"
# define OS_APPMASK_BITWIDTH (32u)
# define OS_APPMASK_INDEXBITWIDTH (5u)
typedef uint32 Os_AppMaskType;
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_AppConfigType, OS_CONST) OsCfg_App_SystemApplication_OsCore0;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_AppConfigType, OS_CONST) OsCfg_App_SystemApplication_OsCore1;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_AppConfigType, OS_CONST, OS_CONST) OsCfg_AppRefs[OS_APPID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_APPLICATION_LCFG_H */
