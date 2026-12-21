#define OS_IOC_LCFG_SOURCE
#include "Std_Types.h"
#include "vstdlib.h"
#include "Os_Ioc_Cfg.h"
#include "Os_Ioc_Lcfg.h"
#include "Os_Ioc_Types.h"
#include "Os_Ioc.h"
#include "Ioc.h"
#include "Os_Fifo08.h"
#include "Os_Fifo16.h"
#include "Os_Fifo32.h"
#include "Os_Hook.h"
#include "Os_Spinlock_Lcfg.h"
#include "OsInt.h"

# include "Rte.h"
# include "UserFunctions.h"

#define OS_START_SEC_CODE
#include "Os_MemMap_OsCode.h"
OS_LOCAL FUNC(void, OS_CODE) Os_IocCopy_OsIocCommunication_MasterToSlave
(
  P2CONST(void, AUTOMATIC, OS_APPL_DATA) Source,
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Target
);
OS_LOCAL FUNC(void, OS_CODE) Os_IocInit_OsIocCommunication_MasterToSlave
(
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Data
);
OS_LOCAL FUNC(void, OS_CODE) Os_IocCopy_OsIocCommunication_SlaveToMaster
(
  P2CONST(void, AUTOMATIC, OS_APPL_DATA) Source,
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Target
);
OS_LOCAL FUNC(void, OS_CODE) Os_IocInit_OsIocCommunication_SlaveToMaster
(
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Data
);
#define OS_STOP_SEC_CODE
#include "Os_MemMap_OsCode.h"

#define OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
OS_LOCAL VAR(Os_IocReadType, OS_VAR_NOINIT) OsCfg_IocRecv_OsIocCommunication_MasterToSlave_Dyn;
#define OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
#define OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
OS_LOCAL VAR(Os_IocWriteType, OS_VAR_NOINIT) OsCfg_IocSend_OsIocCommunication_MasterToSlave_Dyn;
OS_LOCAL VAR(AswIoc_CmdGroupType, OS_APPL_DATA) OsCfg_Ioc_OsIocCommunication_MasterToSlave_Buffer_Dyn;
#define OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
#define OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
OS_LOCAL VAR(Os_IocReadType, OS_VAR_NOINIT) OsCfg_IocRecv_OsIocCommunication_SlaveToMaster_Dyn;
#define OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
#define OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"
OS_LOCAL VAR(Os_IocWriteType, OS_VAR_NOINIT) OsCfg_IocSend_OsIocCommunication_SlaveToMaster_Dyn;
OS_LOCAL VAR(AswIoc_StatusGroupType, OS_APPL_DATA) OsCfg_Ioc_OsIocCommunication_SlaveToMaster_Buffer_Dyn;
#define OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
#include "Os_MemMap.h"

#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IocReadConfigType, OS_CONST) OsCfg_IocRecv_OsIocCommunication_MasterToSlave =
{
  {
    &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave,
    OS_IOCLOCKMODE_SPINLOCKS,
    OS_IOC_CASTDYN_IOCREAD_2_IOC(OsCfg_IocRecv_OsIocCommunication_MasterToSlave_Dyn),
    IocRead,
    OS_APPID2MASK(SystemApplication_OsCore1)
  },
  &OsCfg_Ioc_OsIocCommunication_MasterToSlave_Buffer_Dyn,
  Os_IocCopy_OsIocCommunication_MasterToSlave
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IocWriteConfigType, OS_CONST) OsCfg_IocSend_OsIocCommunication_MasterToSlave =
{
  {
    &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_MasterToSlave,
    OS_IOCLOCKMODE_SPINLOCKS,
    OS_IOC_CASTDYN_IOCWRITE_2_IOC(OsCfg_IocSend_OsIocCommunication_MasterToSlave_Dyn),
    IocWrite,
    OS_APPID2MASK(SystemApplication_OsCore0)
  },
  (P2VAR(void, AUTOMATIC, OS_APPL_DATA)) &OsCfg_Ioc_OsIocCommunication_MasterToSlave_Buffer_Dyn,
  {
    NULL_PTR,
    OS_CFG_NUM_IOC_OSIOCCOMMUNICATION_MASTERTOSLAVE_CALLBACKS
  },
  Os_IocCopy_OsIocCommunication_MasterToSlave,
  Os_IocInit_OsIocCommunication_MasterToSlave
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IocReadConfigType, OS_CONST) OsCfg_IocRecv_OsIocCommunication_SlaveToMaster =
{
  {
    &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster,
    OS_IOCLOCKMODE_SPINLOCKS,
    OS_IOC_CASTDYN_IOCREAD_2_IOC(OsCfg_IocRecv_OsIocCommunication_SlaveToMaster_Dyn),
    IocRead,
    OS_APPID2MASK(SystemApplication_OsCore0)
  },
  &OsCfg_Ioc_OsIocCommunication_SlaveToMaster_Buffer_Dyn,
  Os_IocCopy_OsIocCommunication_SlaveToMaster
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
CONST(Os_IocWriteConfigType, OS_CONST) OsCfg_IocSend_OsIocCommunication_SlaveToMaster =
{
  {
    &OsCfg_Spinlock_IocSpinlock_OsIocCommunication_SlaveToMaster,
    OS_IOCLOCKMODE_SPINLOCKS,
    OS_IOC_CASTDYN_IOCWRITE_2_IOC(OsCfg_IocSend_OsIocCommunication_SlaveToMaster_Dyn),
    IocWrite,
    OS_APPID2MASK(SystemApplication_OsCore1)
  },
  (P2VAR(void, AUTOMATIC, OS_APPL_DATA)) &OsCfg_Ioc_OsIocCommunication_SlaveToMaster_Buffer_Dyn,
  {
    NULL_PTR,
    OS_CFG_NUM_IOC_OSIOCCOMMUNICATION_SLAVETOMASTER_CALLBACKS
  },
  Os_IocCopy_OsIocCommunication_SlaveToMaster,
  Os_IocInit_OsIocCommunication_SlaveToMaster
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"

#define OS_START_SEC_CODE
#include "Os_MemMap_OsCode.h"
Std_ReturnType IocRead_OsIocCommunication_MasterToSlave(AswIoc_CmdGroupType *Arg0)
{
  Std_ReturnType status;
  AswIoc_CmdGroupType localVar;
  status = Os_TrapIocRead(FALSE, &OsCfg_IocRecv_OsIocCommunication_MasterToSlave, (P2VAR(void, AUTOMATIC, OS_APPL_DATA)) &localVar);
  VStdLib_MemCpy(Arg0, &localVar, (VStdLib_CntType) sizeof(AswIoc_CmdGroupType));
  return status;
}

Std_ReturnType IocWrite_OsIocCommunication_MasterToSlave(const AswIoc_CmdGroupType *Arg0)
{
  return Os_TrapIocWrite(FALSE, &OsCfg_IocSend_OsIocCommunication_MasterToSlave, (P2CONST(void, AUTOMATIC, OS_APPL_DATA)) Arg0);
}

OS_LOCAL FUNC(void, OS_CODE) Os_IocCopy_OsIocCommunication_MasterToSlave
(
  P2CONST(void, AUTOMATIC, OS_APPL_DATA) Source,
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Target
)
{
  VStdLib_MemCpy(Target, Source, (VStdLib_CntType) sizeof(AswIoc_CmdGroupType));
}
OS_LOCAL FUNC(void, OS_CODE) Os_IocInit_OsIocCommunication_MasterToSlave
(
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Data
)
{
  VStdLib_MemCpy(Data, &AswIoc_CmdZeroInitValue, (VStdLib_CntType) sizeof(AswIoc_CmdGroupType));
}
Std_ReturnType IocRead_OsIocCommunication_SlaveToMaster(AswIoc_StatusGroupType *Arg0)
{
  Std_ReturnType status;
  AswIoc_StatusGroupType localVar;
  status = Os_TrapIocRead(FALSE, &OsCfg_IocRecv_OsIocCommunication_SlaveToMaster, (P2VAR(void, AUTOMATIC, OS_APPL_DATA)) &localVar);
  VStdLib_MemCpy(Arg0, &localVar, (VStdLib_CntType) sizeof(AswIoc_StatusGroupType));
  return status;
}

Std_ReturnType IocWrite_OsIocCommunication_SlaveToMaster(const AswIoc_StatusGroupType *Arg0)
{
  return Os_TrapIocWrite(FALSE, &OsCfg_IocSend_OsIocCommunication_SlaveToMaster, (P2CONST(void, AUTOMATIC, OS_APPL_DATA)) Arg0);
}

OS_LOCAL FUNC(void, OS_CODE) Os_IocCopy_OsIocCommunication_SlaveToMaster
(
  P2CONST(void, AUTOMATIC, OS_APPL_DATA) Source,
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Target
)
{
  VStdLib_MemCpy(Target, Source, (VStdLib_CntType) sizeof(AswIoc_StatusGroupType));
}
OS_LOCAL FUNC(void, OS_CODE) Os_IocInit_OsIocCommunication_SlaveToMaster
(
  P2VAR(void, AUTOMATIC, OS_APPL_DATA) Data
)
{
  VStdLib_MemCpy(Data, &AswIoc_StatusZeroInit, (VStdLib_CntType) sizeof(AswIoc_StatusGroupType));
}
#define OS_STOP_SEC_CODE
#include "Os_MemMap_OsCode.h"
