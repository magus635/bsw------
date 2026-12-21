#ifndef OS_PERIPHERAL_LCFG_H
# define OS_PERIPHERAL_LCFG_H
# include "Std_Types.h"
# include "Os_Peripheral_Types.h"
# include "Os_Lcfg.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_PeripheralConfigType, OS_CONST, OS_CONST) OsCfg_PeripheralRefs[OS_PERIPHERALID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_PERIPHERAL_LCFG_H */
