#ifndef SCHM_BSWM_H
# define SCHM_BSWM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_BswM_Type.h"
# include "Os.h"

# define BSWM_START_SEC_CODE
# include "BswM_MemMap.h"
FUNC(void, BSWM_CODE) BswM_MainFunction(void);
# define BSWM_STOP_SEC_CODE
# include "BswM_MemMap.h"
# define SchM_Enter_BswM_BSWM_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_BswM_BSWM_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_BSWM_H */
