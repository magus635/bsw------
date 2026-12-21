#define OS_SPINLOCK_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Spinlock_Lcfg.h"
#include "Os_Spinlock.h"
#include "Os_Application_Lcfg.h"
#include "Os_Scheduler_Types.h"
#include "Os_Trace_Lcfg.h"

#define OS_START_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SpinlockType, OS_VAR_NOINIT) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave_Dyn;
#define OS_STOP_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SpinlockType, OS_VAR_NOINIT) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster_Dyn;
#define OS_STOP_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"

#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_SpinlockConfigType, OS_CONST) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave =
{
  {
    OS_SPINLOCK_CASTDYN_SPINLOCK_2_LOCK(OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave_Dyn),
    (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
    OS_LOCKTYPE_SPINLOCK
  },
  OS_SPINLOCKMETHOD_NOTHING,
  (Os_TaskPrioType)0u,
  OS_SPINLOCKMODE_USER,
  OS_SPINLOCKTYPE_OPTIMIZED,
  (Os_SpinlockOrderType)0u,
  NULL_PTR
};
CONST(Os_SpinlockConfigType, OS_CONST) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster =
{
  {
    OS_SPINLOCK_CASTDYN_SPINLOCK_2_LOCK(OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster_Dyn),
    (OS_APPID2MASK(SystemApplication_OsCore0) | OS_APPID2MASK(SystemApplication_OsCore1)),
    OS_LOCKTYPE_SPINLOCK
  },
  OS_SPINLOCKMETHOD_NOTHING,
  (Os_TaskPrioType)0u,
  OS_SPINLOCKMODE_USER,
  OS_SPINLOCKTYPE_OPTIMIZED,
  (Os_SpinlockOrderType)0u,
  NULL_PTR
};
CONSTP2CONST(Os_SpinlockConfigType, OS_CONST, OS_CONST) OsCfg_SpinlockRefs[OS_SPINLOCKID_COUNT + 1] =
{
  NULL_PTR
};
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
