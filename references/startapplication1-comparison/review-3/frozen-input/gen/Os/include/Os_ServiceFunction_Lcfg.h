#ifndef OS_SERVICEFUNCTION_LCFG_H
# define OS_SERVICEFUNCTION_LCFG_H
# include "Std_Types.h"
# include "Os_ServiceFunction_Types.h"
# include "Os_Lcfg.h"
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
extern CONSTP2CONST(Os_ServiceTfConfigType, OS_CONST, OS_CONST) OsCfg_TrustedFunctionRefs[OS_TRUSTEDFUNCTIONID_COUNT + 1];
extern CONSTP2CONST(Os_ServiceNtfConfigType, OS_CONST, OS_CONST) OsCfg_NonTrustedFunctionRefs[OS_NONTRUSTEDFUNCTIONID_COUNT + 1];
extern CONSTP2CONST(Os_ServiceFtfConfigType, OS_CONST, OS_CONST) OsCfg_FastTrustedFunctionRefs[OS_FASTTRUSTEDFUNCTIONID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_SERVICEFUNCTION_LCFG_H */
