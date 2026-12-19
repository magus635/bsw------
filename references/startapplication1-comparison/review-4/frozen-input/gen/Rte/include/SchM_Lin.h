#ifndef SCHM_LIN_H
# define SCHM_LIN_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Lin_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Lin_ErrorHandle(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_ErrorHandle(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_GoToSleep(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_GoToSleep(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_GoToSleepInternal(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_GoToSleepInternal(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_SendFrame(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_SendFrame(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_Status(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_Status(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_WakeUp(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_WakeUp(void);
FUNC(void, RTE_CODE) SchM_Enter_Lin_WakeUpInternal(void);
FUNC(void, RTE_CODE) SchM_Exit_Lin_WakeUpInternal(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_LIN_H */
