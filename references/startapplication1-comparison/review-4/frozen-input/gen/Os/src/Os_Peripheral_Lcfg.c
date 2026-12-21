#define OS_PERIPHERAL_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Peripheral_Lcfg.h"
#include "Os_Peripheral.h"

#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_PeripheralConfigType, OS_CONST, OS_CONST) OsCfg_PeripheralRefs[OS_PERIPHERALID_COUNT + 1] =
{
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
