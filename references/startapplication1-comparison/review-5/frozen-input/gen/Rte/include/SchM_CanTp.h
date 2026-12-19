#ifndef SCHM_CANTP_H
# define SCHM_CANTP_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_CanTp_Type.h"
# include "Os.h"

# define CANTP_START_SEC_CODE
# include "CanTp_MemMap.h"
FUNC(void, CANTP_CODE) CanTp_MainFunction(void);
# define CANTP_STOP_SEC_CODE
# include "CanTp_MemMap.h"
# define SchM_Enter_CanTp_CANTP_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_CanTp_CANTP_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_CANTP_H */
