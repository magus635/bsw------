#ifndef SCHM_CANTRCV_30_TLE9255_H
# define SCHM_CANTRCV_30_TLE9255_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_CanTrcv_30_Tle9255_Type.h"
# include "Os.h"

# define CANTRCV_30_TLE9255_START_SEC_CODE
# include "MemMap.h"
FUNC(void, CANTRCV_30_TLE9255_CODE) CanTrcv_30_Tle9255_MainFunction(void);
# define CANTRCV_30_TLE9255_STOP_SEC_CODE
# include "MemMap.h"
# define SchM_Enter_CanTrcv_30_Tle9255_CANTRCV_30_TLE9255_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_CanTrcv_30_Tle9255_CANTRCV_30_TLE9255_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_CANTRCV_30_TLE9255_H */
