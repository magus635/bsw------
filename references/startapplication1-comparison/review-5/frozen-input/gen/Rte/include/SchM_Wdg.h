#ifndef SCHM_WDG_H
# define SCHM_WDG_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Wdg_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Wdg_ISRHandler(void);
FUNC(void, RTE_CODE) SchM_Exit_Wdg_ISRHandler(void);
FUNC(void, RTE_CODE) SchM_Enter_Wdg_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Wdg_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Wdg_SetMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Wdg_SetMode(void);
FUNC(void, RTE_CODE) SchM_Enter_Wdg_SetTriggerCondition(void);
FUNC(void, RTE_CODE) SchM_Exit_Wdg_SetTriggerCondition(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_WDG_H */
