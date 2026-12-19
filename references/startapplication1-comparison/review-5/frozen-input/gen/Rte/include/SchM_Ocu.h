#ifndef SCHM_OCU_H
# define SCHM_OCU_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Ocu_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Ocu_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetAbsoluteThreshold(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetAbsoluteThreshold(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetPinAction(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetPinAction(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetRelativeThreshold(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetRelativeThreshold(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_StartChannel(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_StartChannel(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_StopChannel(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_StopChannel(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetAbsoluteThreshold(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetAbsoluteThreshold(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetPinAction(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetPinAction(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetRelativeThreshold(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetRelativeThreshold(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_StartChannel(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_StartChannel(void);
FUNC(void, RTE_CODE) SchM_Enter_Ocu_StopChannel(void);
FUNC(void, RTE_CODE) SchM_Exit_Ocu_StopChannel(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_OCU_H */
