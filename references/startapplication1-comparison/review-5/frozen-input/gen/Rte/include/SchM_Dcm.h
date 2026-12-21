#ifndef SCHM_DCM_H
# define SCHM_DCM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Dcm_Type.h"
# include "Os.h"

# define DCM_START_SEC_CODE
# include "Dcm_MemMap.h"
FUNC(void, DCM_CODE) Dcm_MainFunction(void);
# define DCM_STOP_SEC_CODE
# include "Dcm_MemMap.h"
# define SchM_Enter_Dcm_DCM_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_Dcm_DCM_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_DCM_H */
