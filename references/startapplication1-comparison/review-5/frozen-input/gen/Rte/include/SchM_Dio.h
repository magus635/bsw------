#ifndef SCHM_DIO_H
# define SCHM_DIO_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Dio_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Dio_FilpPin(void);
FUNC(void, RTE_CODE) SchM_Exit_Dio_FilpPin(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_DIO_H */
