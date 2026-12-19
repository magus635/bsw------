#ifndef SCHM_DSADC_H
# define SCHM_DSADC_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Dsadc_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_GetChannelStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_GetChannelStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_GetStreamLastPointer(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_GetStreamLastPointer(void);
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_ResultHandling(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_ResultHandling(void);
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_StartConversion(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_StartConversion(void);
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_StopConversion(void);
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_StopConversion(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_DSADC_H */
