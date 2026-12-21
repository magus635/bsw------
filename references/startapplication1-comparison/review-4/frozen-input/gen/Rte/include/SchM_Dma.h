#ifndef SCHM_DMA_H
# define SCHM_DMA_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Dma_Type.h"

# define RTE_START_SEC_CODE
# include "Rte_MemMap.h"
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelCancel(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelCancel(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelResume(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelResume(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelShadowingUpdate(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelShadowingUpdate(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelStart(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelStart(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelSuspend(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelSuspend(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelUpdate(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelUpdate(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_DeInit(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_DeInit(void);
FUNC(void, RTE_CODE) SchM_Enter_Dma_GetChannelStatus(void);
FUNC(void, RTE_CODE) SchM_Exit_Dma_GetChannelStatus(void);
# define RTE_STOP_SEC_CODE
# include "Rte_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* SCHM_DMA_H */
