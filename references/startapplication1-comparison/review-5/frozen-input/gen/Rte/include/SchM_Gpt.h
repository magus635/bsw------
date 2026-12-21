#ifndef SCHM_GPT_H
# define SCHM_GPT_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Gpt_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Gpt_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_GetPredefTimerValue(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_GetPredefTimerValue(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_StartTimer(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_StartTimer(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_StopTimer(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_StopTimer(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_ISRHandler(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_ISRHandler(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_SetMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_SetMode(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_StartTimer(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_StartTimer(void);
FUNC(void, RTE_CODE) SchM_Enter_Gpt_StopTimer(void);
FUNC(void, RTE_CODE) SchM_Exit_Gpt_StopTimer(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_GPT_H */
