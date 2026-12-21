#ifndef SCHM_DET_H
# define SCHM_DET_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_Det_Type.h"
# include "Os.h"
# define SchM_Enter_Det_DET_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_Det_DET_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_DET_H */
