#ifndef IOC_H
# define IOC_H
# include "Std_Types.h"
# include "vstdlib.h"
# include "Rte.h"
# include "UserFunctions.h"
# define IOC_E_OK (RTE_E_OK)
# define IOC_E_NOK ((Std_ReturnType)1)
# define IOC_E_NO_DATA (RTE_E_NO_DATA)
# define IOC_E_LOST_DATA (RTE_E_LOST_DATA)
# define IOC_E_LIMIT (RTE_E_LIMIT)
# define IOC_E_CHANNEL (IOC_E_NOK)
# define OS_START_SEC_CODE
# include "Os_MemMap_OsCode.h"
Std_ReturnType IocRead_OsIocCommunication_MasterToSlave
(
  AswIoc_CmdGroupType *Arg0
);
Std_ReturnType IocWrite_OsIocCommunication_MasterToSlave
(
  const AswIoc_CmdGroupType *Arg0
);
Std_ReturnType IocRead_OsIocCommunication_SlaveToMaster
(
  AswIoc_StatusGroupType *Arg0
);
Std_ReturnType IocWrite_OsIocCommunication_SlaveToMaster
(
  const AswIoc_StatusGroupType *Arg0
);
# define OS_STOP_SEC_CODE
# include "Os_MemMap_OsCode.h"
#endif /* IOC_H */
