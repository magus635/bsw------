#ifndef RTE_MCUSAFETYCHECKCOMPONENT_H
# define RTE_MCUSAFETYCHECKCOMPONENT_H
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
# include "Rte_McuSafetyCheckComponent_Type.h"
# include "Rte_DataHandleType.h"

# ifndef RTE_CORE
#  define Rte_InitValue_PP_ASW_SafetyCheck_C0_SafetyFaultData_SafetyFaultData (0U)
# endif


# ifndef RTE_CORE
#  define Rte_Write_PP_ASW_SafetyCheck_C0_SafetyFaultData_SafetyFaultData Rte_Write_McuSafetyCheckComponent_PP_ASW_SafetyCheck_C0_SafetyFaultData_SafetyFaultData
#  define Rte_Write_McuSafetyCheckComponent_PP_ASW_SafetyCheck_C0_SafetyFaultData_SafetyFaultData(data) (RTE_E_OK)
# endif /* !RTE_CORE */

# define McuSafetyCheckComponent_START_SEC_CODE
# include "McuSafetyCheckComponent_MemMap.h"
# ifndef RTE_CORE
#  define RTE_RUNNABLE_AswSafetyCheckMainFunction_Core0 AswSafetyCheckMainFunction_Core0
# endif
FUNC(void, McuSafetyCheckComponent_CODE) AswSafetyCheckMainFunction_Core0(void);
# define McuSafetyCheckComponent_STOP_SEC_CODE
# include "McuSafetyCheckComponent_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* RTE_MCUSAFETYCHECKCOMPONENT_H */
