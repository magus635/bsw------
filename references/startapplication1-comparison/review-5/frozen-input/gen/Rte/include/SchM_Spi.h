#ifndef SCHM_SPI_H
# define SCHM_SPI_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Spi_Type.h"

# define SPI_START_SEC_CODE
# include "Spi_MemMap.h"
FUNC(void, SPI_CODE) Spi_MainFunction_Handling(void);
# define SPI_STOP_SEC_CODE
# include "Spi_MemMap.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Spi_AsyncTransmit(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_AsyncTransmit(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_ClrEventStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_ClrEventStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_GetStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_GetStatus(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_IsrError(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_IsrError(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_MainFunction_Handling(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_MainFunction_Handling(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_ReadIB(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_ReadIB(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_SetAsyncMode(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_SetAsyncMode(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_SetupEB(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_SetupEB(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_SyncTransmit(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_SyncTransmit(void);
FUNC(void, RTE_CODE) SchM_Enter_Spi_WriteIB(void);
FUNC(void, RTE_CODE) SchM_Exit_Spi_WriteIB(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_SPI_H */
