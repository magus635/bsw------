#ifndef SCHM_CAN_H
# define SCHM_CAN_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Can_Type.h"

# define CAN_START_SEC_CODE
# include "Can_MemMap.h"
FUNC(void, CAN_CODE) Can_MainFunction_BusOff(void);
FUNC(void, CAN_CODE) Can_MainFunction_Mode(void);
FUNC(void, CAN_CODE) Can_MainFunction_NoAck(void);
FUNC(void, CAN_CODE) Can_MainFunction_Read(void);
FUNC(void, CAN_CODE) Can_MainFunction_Wakeup(void);
FUNC(void, CAN_CODE) Can_MainFunction_Write(void);
# define CAN_STOP_SEC_CODE
# include "Can_MemMap.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Can_DisableControllerInterrupts(void);
FUNC(void, RTE_CODE) SchM_Exit_Can_DisableControllerInterrupts(void);
FUNC(void, RTE_CODE) SchM_Enter_Can_EnableControllerInterrupts(void);
FUNC(void, RTE_CODE) SchM_Exit_Can_EnableControllerInterrupts(void);
FUNC(void, RTE_CODE) SchM_Enter_Can_TxProcessing(void);
FUNC(void, RTE_CODE) SchM_Exit_Can_TxProcessing(void);
FUNC(void, RTE_CODE) SchM_Enter_Can_WriteMsgObj(void);
FUNC(void, RTE_CODE) SchM_Exit_Can_WriteMsgObj(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_CAN_H */
