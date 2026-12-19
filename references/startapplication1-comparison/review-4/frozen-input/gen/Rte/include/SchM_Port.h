#ifndef SCHM_PORT_H
# define SCHM_PORT_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Port_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Port_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Port_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Port_RefreshPortDirection(void);
FUNC(void, RTE_CODE) SchM_Exit_Port_RefreshPortDirection(void);
FUNC(void, RTE_CODE) SchM_Enter_Port_SetPinDirection(void);
FUNC(void, RTE_CODE) SchM_Exit_Port_SetPinDirection(void);
FUNC(void, RTE_CODE) SchM_Enter_Port_SetPinMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Port_SetPinMode(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_PORT_H */
