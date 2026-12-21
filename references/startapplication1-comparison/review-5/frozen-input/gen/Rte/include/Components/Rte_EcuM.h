#ifndef RTE_ECUM_H
# define RTE_ECUM_H
# ifndef RTE_CORE
#  ifdef RTE_APPLICATION_HEADER_FILE
#   error Multiple application header files included.
#  endif
#  define RTE_APPLICATION_HEADER_FILE
#  ifndef RTE_PTR2ARRAYBASETYPE_PASSING
#   define RTE_PTR2ARRAYBASETYPE_PASSING
#  endif
# endif
# ifdef __cplusplus
extern "C"
{
# endif
# include "Rte_EcuM_Type.h"
# include "Rte_DataHandleType.h"




# define EcuM_START_SEC_CODE
# include "EcuM_MemMap.h"
# ifndef RTE_CORE
#  define RTE_RUNNABLE_EcuM_MainFunction EcuM_MainFunction
#  define RTE_RUNNABLE_GetBootTarget EcuM_GetBootTarget
#  define RTE_RUNNABLE_GetLastShutdownTarget EcuM_GetLastShutdownTarget
#  define RTE_RUNNABLE_GetShutdownCause EcuM_GetShutdownCause
#  define RTE_RUNNABLE_GetShutdownTarget EcuM_GetShutdownTarget
#  define RTE_RUNNABLE_SelectBootTarget EcuM_SelectBootTarget
#  define RTE_RUNNABLE_SelectShutdownCause EcuM_SelectShutdownCause
#  define RTE_RUNNABLE_SelectShutdownTarget EcuM_SelectShutdownTarget
# endif
FUNC(void, EcuM_CODE) EcuM_MainFunction(void);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_GetBootTarget(P2VAR(EcuM_BootTargetType, AUTOMATIC, RTE_ECUM_APPL_VAR) BootTarget);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_GetLastShutdownTarget(P2VAR(EcuM_StateType, AUTOMATIC, RTE_ECUM_APPL_VAR) target, P2VAR(EcuM_ModeType, AUTOMATIC, RTE_ECUM_APPL_VAR) resetSleepMode);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_GetShutdownCause(P2VAR(EcuM_ShutdownCauseType, AUTOMATIC, RTE_ECUM_APPL_VAR) shutdownCause);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_GetShutdownTarget(P2VAR(EcuM_StateType, AUTOMATIC, RTE_ECUM_APPL_VAR) target, P2VAR(EcuM_ModeType, AUTOMATIC, RTE_ECUM_APPL_VAR) resetSleepMode);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_SelectBootTarget(EcuM_BootTargetType BootTarget);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_SelectShutdownCause(EcuM_ShutdownCauseType shutdownCause);
FUNC(Std_ReturnType, EcuM_CODE) EcuM_SelectShutdownTarget(EcuM_StateType targetState, EcuM_ModeType resetSleepMode);
# define EcuM_STOP_SEC_CODE
# include "EcuM_MemMap.h"
# ifndef RTE_CORE
#  define RTE_E_EcuM_BootTarget_E_NOT_OK (1U)
#  define RTE_E_EcuM_ShutdownTarget_E_NOT_OK (1U)
# endif
# ifdef __cplusplus
}
# endif
#endif /* RTE_ECUM_H */
