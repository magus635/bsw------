#ifndef SCHM_COMM_H
# define SCHM_COMM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_ComM_Type.h"
# include "Os.h"

# define COMM_START_SEC_CODE
# include "ComM_MemMap.h"
FUNC(void, COMM_CODE) ComM_MainFunction_0(void);
# define COMM_STOP_SEC_CODE
# include "ComM_MemMap.h"
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_1() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_1() ResumeAllInterrupts()
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_2() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_2() ResumeAllInterrupts()
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_3() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_3() ResumeAllInterrupts()
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_4() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_4() ResumeAllInterrupts()
# define SchM_Enter_ComM_COMM_EXCLUSIVE_AREA_5() SuspendAllInterrupts()
# define SchM_Exit_ComM_COMM_EXCLUSIVE_AREA_5() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_COMM_H */
