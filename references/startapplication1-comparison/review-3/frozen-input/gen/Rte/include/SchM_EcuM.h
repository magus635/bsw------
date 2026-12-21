#ifndef SCHM_ECUM_H
# define SCHM_ECUM_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_EcuM_Type.h"
# include "Os.h"

# define ECUM_START_SEC_CODE
# include "EcuM_MemMap.h"
FUNC(void, ECUM_CODE) EcuM_MainFunction(void);
# define ECUM_STOP_SEC_CODE
# include "EcuM_MemMap.h"
# define SchM_Enter_EcuM_ECUM_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_EcuM_ECUM_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# define SchM_Enter_EcuM_ECUM_EXCLUSIVE_AREA_1() SuspendAllInterrupts()
# define SchM_Exit_EcuM_ECUM_EXCLUSIVE_AREA_1() ResumeAllInterrupts()
# define SchM_Enter_EcuM_ECUM_EXCLUSIVE_AREA_2() SuspendAllInterrupts()
# define SchM_Exit_EcuM_ECUM_EXCLUSIVE_AREA_2() ResumeAllInterrupts()
# define SchM_Enter_EcuM_ECUM_EXCLUSIVE_AREA_3() SuspendAllInterrupts()
# define SchM_Exit_EcuM_ECUM_EXCLUSIVE_AREA_3() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_ECUM_H */
