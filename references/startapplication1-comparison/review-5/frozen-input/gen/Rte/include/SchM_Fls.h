#ifndef SCHM_FLS_H
# define SCHM_FLS_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Fls_Type.h"

# define FLS_START_SEC_CODE
# include "Fls_MemMap.h"
FUNC(void, FLS_CODE) Fls_MainFunction(void);
# define FLS_STOP_SEC_CODE
# include "Fls_MemMap.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Fls_BlankCheck(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_BlankCheck(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_BlankCheckSync(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_BlankCheckSync(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_CancelProtection(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_CancelProtection(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_Compare(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_Compare(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_CompareWordsSync(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_CompareWordsSync(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_Erase(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_Erase(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_EraseProtection(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_EraseProtection(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_Read(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_Read(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_ReadWordsSync(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_ReadWordsSync(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_StateProtection(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_StateProtection(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_Write(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_Write(void);
FUNC(void, RTE_CODE) SchM_Enter_Fls_WriteProtection(void);
FUNC(void, RTE_CODE) SchM_Exit_Fls_WriteProtection(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_FLS_H */
