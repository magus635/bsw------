#ifndef SCHM_PWM_H
# define SCHM_PWM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Pwm_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Pwm_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_DisableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_EnableNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_Init(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_Init(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetDutyCycle(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetDutyCycle(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetOutputToIdle(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetOutputToIdle(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetPeriodAndDuty(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetPeriodAndDuty(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetDutyCycle(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetDutyCycle(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetOutputToIdle(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetOutputToIdle(void);
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetPeriodAndDuty(void);
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetPeriodAndDuty(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_PWM_H */
