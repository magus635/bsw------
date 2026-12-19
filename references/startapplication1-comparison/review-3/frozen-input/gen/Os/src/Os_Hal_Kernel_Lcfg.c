#define OS_HAL_KERNEL_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hal_Kernel_Lcfg.h"
#include "Os_Common.h"
#include "Os_Core.h"
#include "Os_Spinlock_Lcfg.h"
#include "Os_Hal_Context_Lcfg.h"
#include "Os_Hal_Core_Lcfg.h"

#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_CoreConfigType, OS_CONST, OS_CONST) OsCfg_CoreRefs[OS_COREID_COUNT + 1u] =
{
  OS_CORE_CASTCONFIG_COREASR_2_CORE(OsCfg_Core_OsCore0),
  OS_CORE_CASTCONFIG_COREASR_2_CORE(OsCfg_Core_OsCore1),
  NULL_PTR
};
CONSTP2CONST(Os_CoreConfigType, OS_CONST, OS_CONST) OsCfg_CorePhysicalRefs[OS_CFG_COREPHYSICALID_COUNT + 1u] =
{
  OS_CORE_CASTCONFIG_COREASR_2_CORE(OsCfg_Core_OsCore0),
  OS_CORE_CASTCONFIG_COREASR_2_CORE(OsCfg_Core_OsCore1),
  NULL_PTR
};
CONSTP2CONST(Os_Hal_ContextStackConfigType, OS_CONST, OS_CONST) OsCfg_Stack_KernelStacks[OS_CFG_COREPHYSICALID_COUNT + 1u] =
{
  &OsCfg_Hal_Stack_OsCore0_Kernel,
  &OsCfg_Hal_Stack_OsCore1_Kernel,
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
