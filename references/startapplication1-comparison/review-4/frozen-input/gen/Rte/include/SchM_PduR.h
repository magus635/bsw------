#ifndef SCHM_PDUR_H
# define SCHM_PDUR_H
# ifdef __cplusplus
extern "C" {
# endif
# include "SchM_PduR_Type.h"
# include "Os.h"
# define SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_0() SuspendAllInterrupts()
# define SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_0() ResumeAllInterrupts()
# ifdef __cplusplus
}
# endif
#endif /* SCHM_PDUR_H */
