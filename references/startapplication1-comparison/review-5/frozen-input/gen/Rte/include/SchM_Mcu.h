#ifndef SCHM_MCU_H
# define SCHM_MCU_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Mcu_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Mcu_ClearColdResetStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_ClearColdResetStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_DistributePllClock(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_DistributePllClock(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_InitClock(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_InitClock(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_InitRamSection(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_InitRamSection(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Interrupt_Control_Protection(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Interrupt_Control_Protection(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_PerformReset(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_PerformReset(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Ram_Data_Protection(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Ram_Data_Protection(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Ram_Init_Protection(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Ram_Init_Protection(void);
FUNC(void, RTE_CODE) SchM_Enter_Mcu_SetMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Mcu_SetMode(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_MCU_H */
