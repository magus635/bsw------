#ifndef OS_IOC_LCFG_H
# define OS_IOC_LCFG_H
# include "Std_Types.h"
# include "Os_Ioc_Types.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_IocReadConfigType, OS_CONST) OsCfg_IocRecv_OsIocCommunication_SlaveToMaster;
extern CONST(Os_IocWriteConfigType, OS_CONST) OsCfg_IocSend_OsIocCommunication_MasterToSlave;
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_IocReadConfigType, OS_CONST) OsCfg_IocRecv_OsIocCommunication_MasterToSlave;
extern CONST(Os_IocWriteConfigType, OS_CONST) OsCfg_IocSend_OsIocCommunication_SlaveToMaster;
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_IOC_LCFG_H */
