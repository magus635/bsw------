#ifndef SCHM_ICU_H
# define SCHM_ICU_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Icu_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Icu_DisableEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_DisableEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_DisableEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_DisableEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableMultiEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableMultiEdgeDetection(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetDutyCycleValues(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetDutyCycleValues(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetInputState(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetInputState(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetTimeElapsed(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetTimeElapsed(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetTimestampIndex(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetTimestampIndex(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_Ram_Data_Protection(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_Ram_Data_Protection(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_ResetEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_ResetEdgeCount(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_StartSignalMeasurement(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_StartSignalMeasurement(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_StartTimestamp(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_StartTimestamp(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_StopSignalMeasurement(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_StopSignalMeasurement(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_StopTimestamp(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_StopTimestamp(void);
FUNC(void, RTE_CODE) SchM_Enter_Icu_Tim_ISRHandler(void);
FUNC(void, RTE_CODE) SchM_Exit_Icu_Tim_ISRHandler(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_ICU_H */
