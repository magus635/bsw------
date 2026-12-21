#ifndef RTE_MCUIOCCORE1COMPONENT_H
# define RTE_MCUIOCCORE1COMPONENT_H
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
# include "Rte_McuIocCore1Component_Type.h"
# include "Rte_DataHandleType.h"
# include "Rte_Hook.h"

# ifndef RTE_CORE
#  define Rte_InitValue_SysFsmState_C1_SysFsmStateCore1 (0U)
# endif


# ifndef RTE_CORE
#  define Rte_Read_SysFsmState_C1_SysFsmStateCore1 Rte_Read_McuIocCore1Component_SysFsmState_C1_SysFsmStateCore1
#  define Rte_Read_McuIocCore1Component_SysFsmState_C1_SysFsmStateCore1(data) (*(data) = 0U, ((Std_ReturnType)RTE_E_UNCONNECTED))
#  define Rte_Enter_MotorCtrlCmdWriteExclusiveArea() SuspendAllInterrupts()
#  define Rte_Exit_MotorCtrlCmdWriteExclusiveArea() ResumeAllInterrupts()
#  define Rte_Enter_MotorCtrlDataCopyExclusiveArea() SuspendOSInterrupts()
#  define Rte_Exit_MotorCtrlDataCopyExclusiveArea() ResumeOSInterrupts()
# endif /* !RTE_CORE */

# define McuIocCore1Component_START_SEC_CODE
# include "McuIocCore1Component_MemMap.h"
# ifndef RTE_CORE
#  define RTE_RUNNABLE_AswIocInit_Core1 AswIocInit_Core1
#  define RTE_RUNNABLE_AswIocMainfunction_Core1 AswIocMainfunction_Core1
# endif
FUNC(void, McuIocCore1Component_CODE) AswIocInit_Core1(void);
FUNC(void, McuIocCore1Component_CODE) AswIocMainfunction_Core1(void);
# define McuIocCore1Component_STOP_SEC_CODE
# include "McuIocCore1Component_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* RTE_MCUIOCCORE1COMPONENT_H */
