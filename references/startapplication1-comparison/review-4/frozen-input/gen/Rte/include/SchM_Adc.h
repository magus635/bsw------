#ifndef SCHM_ADC_H
# define SCHM_ADC_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Adc_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Adc_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_DisableGroupNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_DisableGroupNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_DisableHwTrig(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_DisableHwTrig(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_EnableGroupNotification(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_EnableGroupNotification(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_EnableHwTrig(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_EnableHwTrig(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_Endinit(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_Endinit(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_GetGrpStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_GetGrpStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_GetStreamLastPtr(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_GetStreamLastPtr(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_PopQueue(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_PopQueue(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_PushQueue(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_PushQueue(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_ReadGroup(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_ReadGroup(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_ResultHandling(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_ResultHandling(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleNext(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleNext(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleStart(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleStart(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleStop(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleStop(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_StartGroup(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_StartGroup(void);
FUNC(void, RTE_CODE) SchM_Enter_Adc_StopGroup(void);
FUNC(void, RTE_CODE) SchM_Exit_Adc_StopGroup(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_ADC_H */
