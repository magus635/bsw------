#ifndef RTE_MCUIOCCORE0COMPONENT_H
# define RTE_MCUIOCCORE0COMPONENT_H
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
# include "Rte_McuIocCore0Component_Type.h"
# include "Rte_DataHandleType.h"

# ifndef RTE_CORE
#  define RTE_START_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED
#  include "Rte_MemMap.h"
extern VAR(uint32, RTE_VAR_INIT) Rte_ASW_IOC_C0_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode;
extern VAR(uint8, RTE_VAR_INIT) Rte_ASW_IOC_C0_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1;
extern VAR(uint32, RTE_VAR_INIT) Rte_ASW_IOC_C0_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode;
extern VAR(uint16, RTE_VAR_INIT) Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut;
extern VAR(uint16, RTE_VAR_INIT) Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut;
extern VAR(uint16, RTE_VAR_INIT) Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut;
extern VAR(uint8, RTE_VAR_INIT) Rte_ASW_FSM_C0_PP_SysFsmState_C0_VarData_SysFsmState_C0;
#  define RTE_STOP_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED
#  include "Rte_MemMap.h"
# endif
# ifndef RTE_CORE
#  define Rte_InitValue_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode (0U)
#  define Rte_InitValue_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1 (0U)
#  define Rte_InitValue_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode (0U)
#  define Rte_InitValue_RP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut (0U)
#  define Rte_InitValue_RP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut (0U)
#  define Rte_InitValue_RP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut (0U)
#  define Rte_InitValue_RP_GetSysFsmState_C0_VarData_SysFsmState_C0 (0U)
# endif

# define RTE_START_SEC_SYSTEMAPPLICATION_OSCORE0_CODE
# include "Rte_MemMap.h"
FUNC(Std_ReturnType, RTE_CODE) Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_OptCmdInfo_McuOptCmd(P2VAR(AswOptCapability_OptCmdType, AUTOMATIC, RTE_MCUIOCCORE0COMPONENT_APPL_VAR) data);
FUNC(Std_ReturnType, RTE_CODE) Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_MotorData_MotorData(P2CONST(AswIoc_MotorStatusType, AUTOMATIC, RTE_MCUIOCCORE0COMPONENT_APPL_DATA) data);
# define RTE_STOP_SEC_SYSTEMAPPLICATION_OSCORE0_CODE
# include "Rte_MemMap.h"

# ifndef RTE_CORE
#  define Rte_Read_RP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut
#  define Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut(data) (*(data) = Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_AimSpeedOut_AimSpeedOut, ((Std_ReturnType)RTE_E_OK))
#  define Rte_Read_RP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut
#  define Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut(data) (*(data) = Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_TSpeedMaxOut_SpeedMaxOut, ((Std_ReturnType)RTE_E_OK))
#  define Rte_Read_RP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut
#  define Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut(data) (*(data) = Rte_ASW_OutputCapabilityCalculation_PP_ASW_OptCapabilityCal_Occ_TTorqueOut_TorqueOut, ((Std_ReturnType)RTE_E_OK))
#  define Rte_Read_RP_ASW_OptCapabilityCal_OptCmdInfo_McuOptCmd Rte_Read_McuIocCore0Component_RP_ASW_OptCapabilityCal_OptCmdInfo_McuOptCmd
#  define Rte_Read_RP_GetSysFsmState_C0_VarData_SysFsmState_C0 Rte_Read_McuIocCore0Component_RP_GetSysFsmState_C0_VarData_SysFsmState_C0
#  define Rte_Read_McuIocCore0Component_RP_GetSysFsmState_C0_VarData_SysFsmState_C0(data) (*(data) = Rte_ASW_FSM_C0_PP_SysFsmState_C0_VarData_SysFsmState_C0, ((Std_ReturnType)RTE_E_OK))
#  define Rte_Write_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode
#  define Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode(data) (Rte_ASW_IOC_C0_PP_ASW_IOC_C0_Core1ErrorCode_ErrorCode = (data), ((Std_ReturnType)RTE_E_OK))
#  define Rte_Write_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1 Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1
#  define Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1(data) (Rte_ASW_IOC_C0_PP_ASW_IOC_C0_FsmStateCore1_SysStateC1 = (data), ((Std_ReturnType)RTE_E_OK))
#  define Rte_Write_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode
#  define Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode(data) (Rte_ASW_IOC_C0_PP_ASW_IOC_C0_Ioc0ErrorCode_ErrorCode = (data), ((Std_ReturnType)RTE_E_OK))
#  define Rte_Write_PP_ASW_IOC_C0_MotorData_MotorData Rte_Write_McuIocCore0Component_PP_ASW_IOC_C0_MotorData_MotorData
# endif /* !RTE_CORE */

# define McuIocCore0Component_START_SEC_CODE
# include "McuIocCore0Component_MemMap.h"
# ifndef RTE_CORE
#  define RTE_RUNNABLE_AswIocInit_Core0 AswIocInit_Core0
#  define RTE_RUNNABLE_AswIocMainfunction_Core0 AswIocMainfunction_Core0
# endif
FUNC(void, McuIocCore0Component_CODE) AswIocInit_Core0(void);
FUNC(void, McuIocCore0Component_CODE) AswIocMainfunction_Core0(void);
# define McuIocCore0Component_STOP_SEC_CODE
# include "McuIocCore0Component_MemMap.h"
# ifdef __cplusplus
}
# endif
#endif /* RTE_MCUIOCCORE0COMPONENT_H */
