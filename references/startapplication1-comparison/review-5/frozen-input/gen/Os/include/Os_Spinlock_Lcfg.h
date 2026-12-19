#ifndef OS_SPINLOCK_LCFG_H
# define OS_SPINLOCK_LCFG_H
# include "Std_Types.h"
# include "Os_Spinlock_Types.h"
# include "Os_Lcfg.h"
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_SpinlockConfigType, OS_CONST) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave;
extern CONST(Os_SpinlockConfigType, OS_CONST) OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster;
extern CONSTP2CONST(Os_SpinlockConfigType, OS_CONST, OS_CONST) OsCfg_SpinlockRefs[OS_SPINLOCKID_COUNT + 1];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_SPINLOCK_LCFG_H */
