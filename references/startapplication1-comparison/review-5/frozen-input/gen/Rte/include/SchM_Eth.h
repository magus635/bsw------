#ifndef SCHM_ETH_H
# define SCHM_ETH_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Eth_Type.h"

# define ETH_START_SEC_CODE
# include "MemMap.h"
FUNC(void, ETH_CODE) Eth_MainFunction(void);
# define ETH_STOP_SEC_CODE
# include "MemMap.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Eth_ETH_RAM_DATA_PROTECTION(void);
FUNC(void, RTE_CODE) SchM_Exit_Eth_ETH_RAM_DATA_PROTECTION(void);
FUNC(void, RTE_CODE) SchM_Enter_Eth_GetEgressTimeStamp(void);
FUNC(void, RTE_CODE) SchM_Exit_Eth_GetEgressTimeStamp(void);
FUNC(void, RTE_CODE) SchM_Enter_Eth_GetIngressTimeStamp(void);
FUNC(void, RTE_CODE) SchM_Exit_Eth_GetIngressTimeStamp(void);
FUNC(void, RTE_CODE) SchM_Enter_Eth_ProvideTxBuffer(void);
FUNC(void, RTE_CODE) SchM_Exit_Eth_ProvideTxBuffer(void);
FUNC(void, RTE_CODE) SchM_Enter_Eth_SetControllerMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Eth_SetControllerMode(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_ETH_H */
