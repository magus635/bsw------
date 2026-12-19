#ifndef SCHM_UART_H
# define SCHM_UART_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Uart_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Uart_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Uart_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Uart_GetStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Uart_GetStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Uart_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Uart_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Uart_Read(void);
FUNC(void, RTE_CODE) SchM_Exit_Uart_Read(void);
FUNC(void, RTE_CODE) SchM_Enter_Uart_Write(void);
FUNC(void, RTE_CODE) SchM_Exit_Uart_Write(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_UART_H */
