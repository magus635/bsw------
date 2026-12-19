#ifndef SCHM_CANSM_H
# define SCHM_CANSM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_CanSM_Type.h"
# include "Os.h"

# define CANSM_START_SEC_CODE
# include "CanSM_MemMap.h"
FUNC(void, CANSM_CODE) CanSM_MainFunction(void);
# define CANSM_STOP_SEC_CODE
# include "CanSM_MemMap.h"
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_1() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_1() ResumeAllInterrupts()
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_2() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_2() ResumeAllInterrupts()
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_3() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_3() ResumeAllInterrupts()
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_4() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_4() ResumeAllInterrupts()
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_5() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_5() ResumeAllInterrupts()
# define SchM_Enter_CanSM_CANSM_EXCLUSIVE_AREA_6() SuspendAllInterrupts()
# define SchM_Exit_CanSM_CANSM_EXCLUSIVE_AREA_6() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_CANSM_H */
