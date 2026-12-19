#ifndef RTE_OS_OSCORE1_SWC_H
# define RTE_OS_OSCORE1_SWC_H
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
# include "Os.h"
# include "Rte_Os_OsCore1_swc_Type.h"
# include "Rte_DataHandleType.h"




# define Os_OsCore1_swc_START_SEC_CODE
# include "Os_OsCore1_swc_MemMap.h"
# ifndef RTE_CORE
#  define RTE_RUNNABLE_GetCounterValue GetCounterValue
#  define RTE_RUNNABLE_GetElapsedValue GetElapsedValue
# endif
FUNC(Std_ReturnType, Os_OsCore1_swc_CODE) GetCounterValue(CounterType parg0, P2VAR(TimeInMicrosecondsType, AUTOMATIC, RTE_OS_OSCORE1_SWC_APPL_VAR) Value);
FUNC(Std_ReturnType, Os_OsCore1_swc_CODE) GetElapsedValue(CounterType parg0, P2VAR(TimeInMicrosecondsType, AUTOMATIC, RTE_OS_OSCORE1_SWC_APPL_VAR) Value, P2VAR(TimeInMicrosecondsType, AUTOMATIC, RTE_OS_OSCORE1_SWC_APPL_VAR) ElapsedValue);
# define Os_OsCore1_swc_STOP_SEC_CODE
# include "Os_OsCore1_swc_MemMap.h"
# ifndef RTE_CORE
#  define RTE_E_Os_Service_E_OK (0U)
#  define RTE_E_Os_Service_E_OS_ID (3U)
#  define RTE_E_Os_Service_E_OS_VALUE (8U)
# endif
# ifdef __cplusplus
}
# endif
#endif /* RTE_OS_OSCORE1_SWC_H */
