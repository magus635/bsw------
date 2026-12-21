#ifndef OS_HAL_KERNEL_LCFG_H
# define OS_HAL_KERNEL_LCFG_H
# include "Std_Types.h"
# include "Os_Core_Cfg.h"
# include "Os_Core_Types.h"
# include "Os_Hal_Context_Types.h"
# include "Os_Hal_Lcfg.h"
typedef enum
{
  OS_COREASRCOREIDX_0 = 0,
  OS_COREASRCOREIDX_1 = 1,
  OS_COREASRCOREIDX_COUNT = 2
} Os_CoreAsrCoreIdx;
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_CoreConfigType, OS_CONST, OS_CONST) OsCfg_CoreRefs[OS_COREID_COUNT + 1];
extern CONSTP2CONST(Os_CoreConfigType, OS_CONST, OS_CONST) OsCfg_CorePhysicalRefs[OS_CFG_COREPHYSICALID_COUNT + 1u];
extern CONSTP2CONST(Os_Hal_ContextStackConfigType, OS_CONST, OS_CONST) OsCfg_Stack_KernelStacks[OS_CFG_COREPHYSICALID_COUNT + 1u];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_HAL_KERNEL_LCFG_H */
