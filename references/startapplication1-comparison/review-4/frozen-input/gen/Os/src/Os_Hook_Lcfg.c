#define OS_HOOK_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Hook_Lcfg.h"
#include "Os_Hook.h"
#include "Os_AccessCheck_Lcfg.h"
#include "Os_Application_Lcfg.h"
#include "Os_Common.h"
#include "Os_Core_Lcfg.h"
#include "Os_Core.h"
#include "Os_Lcfg.h"
#include "Os_MemoryProtection_Lcfg.h"
#include "Os_Stack_Lcfg.h"
#include "Os_Thread.h"
#include "Os_TimingProtection_Lcfg.h"
#include "Os_Trace_Lcfg.h"
#include "OsInt.h"
#include "Os_Hal_Context_Lcfg.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_HookType, OS_VAR_NOINIT) OsCfg_Hook_Os_CoreInitHook_OsCore0_Dyn;
OS_LOCAL VAR(Os_HookType, OS_VAR_NOINIT) OsCfg_Hook_ErrorHook_OsCore0_Dyn;
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_HookType, OS_VAR_NOINIT) OsCfg_Hook_Os_CoreInitHook_OsCore1_Dyn;
OS_LOCAL VAR(Os_HookType, OS_VAR_NOINIT) OsCfg_Hook_ErrorHook_OsCore1_Dyn;
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_HookInitHookConfigType, OS_CONST) OsCfg_Hook_Os_CoreInitHook_OsCore0 =
{
  {
    {
      &OsCfg_Hal_Context_Os_CoreInitHook_OsCore0,
      &OsCfg_Hal_Context_Os_CoreInitHook_OsCore0_Dyn,
      &OsCfg_Stack_OsCore0_Init,
      OS_HOOK_CASTDYN_HOOK_2_THREAD(OsCfg_Hook_Os_CoreInitHook_OsCore0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_INITHOOK,
      NULL_PTR,
      TRUE,
      FALSE
    },
    OS_HOOKFLAG_INITHOOK,
    OS_HOOKNESTINGMASK_INITHOOK,
    (Os_HookIdType)0,
    Os_HookTaskReturn_BeginScheduling
  },
  &Os_CoreInitHook
};
CONST(Os_HookStatusHookConfigType, OS_CONST) OsCfg_Hook_ErrorHook_OsCore0 =
{
  {
    {
      &OsCfg_Hal_Context_ErrorHook_OsCore0,
      &OsCfg_Hal_Context_ErrorHook_OsCore0_Dyn,
      &OsCfg_Stack_OsCore0_Error,
      OS_HOOK_CASTDYN_HOOK_2_THREAD(OsCfg_Hook_ErrorHook_OsCore0_Dyn),
      &OsCfg_App_SystemApplication_OsCore0,
      &OsCfg_Core_OsCore0,
      &OsCfg_Core_OsCore0_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ERRORHOOK,
      NULL_PTR,
      FALSE,
      FALSE
    },
    OS_HOOKFLAG_ERRORHOOK,
    OS_HOOKNESTINGMASK_ERRORHOOK,
    (Os_HookIdType)1,
    Os_HookTaskReturn_WithSchedule
  },
  &ErrorHook
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_HookInitHookConfigType, OS_CONST) OsCfg_Hook_Os_CoreInitHook_OsCore1 =
{
  {
    {
      &OsCfg_Hal_Context_Os_CoreInitHook_OsCore1,
      &OsCfg_Hal_Context_Os_CoreInitHook_OsCore1_Dyn,
      &OsCfg_Stack_OsCore1_Init,
      OS_HOOK_CASTDYN_HOOK_2_THREAD(OsCfg_Hook_Os_CoreInitHook_OsCore1_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_INITHOOK,
      NULL_PTR,
      TRUE,
      FALSE
    },
    OS_HOOKFLAG_INITHOOK,
    OS_HOOKNESTINGMASK_INITHOOK,
    (Os_HookIdType)2,
    Os_HookTaskReturn_BeginScheduling
  },
  &Os_CoreInitHook
};
CONST(Os_HookStatusHookConfigType, OS_CONST) OsCfg_Hook_ErrorHook_OsCore1 =
{
  {
    {
      &OsCfg_Hal_Context_ErrorHook_OsCore1,
      &OsCfg_Hal_Context_ErrorHook_OsCore1_Dyn,
      &OsCfg_Stack_OsCore1_Error,
      OS_HOOK_CASTDYN_HOOK_2_THREAD(OsCfg_Hook_ErrorHook_OsCore1_Dyn),
      &OsCfg_App_SystemApplication_OsCore1,
      &OsCfg_Core_OsCore1,
      &OsCfg_Core_OsCore1_Dyn.IntApiState,
      NULL_PTR,
      NULL_PTR,
      &OsCfg_AccessCheck_NoAccess,
      NULL_PTR,
      NULL_PTR,
      OS_CALLCONTEXT_ERRORHOOK,
      NULL_PTR,
      FALSE,
      FALSE
    },
    OS_HOOKFLAG_ERRORHOOK,
    OS_HOOKNESTINGMASK_ERRORHOOK,
    (Os_HookIdType)3,
    Os_HookTaskReturn_WithSchedule
  },
  &ErrorHook
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONSTP2CONST(Os_HookConfigType, OS_CONST, OS_CONST) OsCfg_HookRefs[OS_CFG_NUM_HOOKS + 1u] =
{
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_Os_CoreInitHook_OsCore0),
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_ErrorHook_OsCore0),
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_Os_CoreInitHook_OsCore1),
  OS_HOOK_CASTCONFIG_STATUSHOOK_2_HOOK(OsCfg_Hook_ErrorHook_OsCore1),
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
