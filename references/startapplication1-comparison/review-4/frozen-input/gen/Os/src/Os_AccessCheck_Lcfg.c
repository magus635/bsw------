#define OS_ACCESSCHECK_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_AccessCheck_Cfg.h"
#include "Os_AccessCheck_Lcfg.h"
#include "Os_AccessCheck.h"
#include "Os_Common.h"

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
CONST(Os_AccessCheckConfigType, OS_CONST) OsCfg_AccessCheck_NoAccess =
{
  NULL_PTR,
  OS_CFG_NUM_ACCESSCHECK_NOACCESS_REGIONS
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
