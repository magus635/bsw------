#define OS_BARRIER_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Barrier_Lcfg.h"
#include "Os_Barrier.h"
#include "Os_Common.h"
#include "Os_Hal_Kernel_Lcfg.h"

#define OS_START_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_BarrierBaseType, OS_VAR_NOINIT) OsCfg_Barrier_OsCore0_Dyn;
#define OS_STOP_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_BarrierBaseType, OS_VAR_NOINIT) OsCfg_Barrier_OsCore1_Dyn;
#define OS_STOP_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_BarrierAttendeeRefType, OS_CONST) OsCfg_Barrier_AttendeeRefs[OS_COREASRCOREIDX_COUNT] =
{
  &OsCfg_Barrier_OsCore0,
  &OsCfg_Barrier_OsCore1
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_BarrierBaseConfigType, OS_CONST) OsCfg_Barrier_OsCore0 =
{
  &OsCfg_Barrier_OsCore0_Dyn,
  OsCfg_Barrier_AttendeeRefs,
  (Os_BarrierAttendeeIdxType)OS_COREASRCOREIDX_COUNT,
  NULL_PTR
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_BarrierBaseConfigType, OS_CONST) OsCfg_Barrier_OsCore1 =
{
  &OsCfg_Barrier_OsCore1_Dyn,
  OsCfg_Barrier_AttendeeRefs,
  (Os_BarrierAttendeeIdxType)OS_COREASRCOREIDX_COUNT,
  NULL_PTR
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
