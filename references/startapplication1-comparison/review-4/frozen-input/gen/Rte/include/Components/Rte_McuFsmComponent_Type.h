#ifndef RTE_MCUFSMCOMPONENT_TYPE_H
# define RTE_MCUFSMCOMPONENT_TYPE_H
# ifdef __cplusplus
extern "C"
{
# endif
# include "Rte_Type.h"

# ifndef RTE_CORE
#  define Sig_AppDataType_MCU_AcCurrent_MEAS_adt_LowerLimit (2000U)
#  define Sig_AppDataType_MCU_AcCurrent_MEAS_adt_UpperLimit (10000U)
#  define Sig_AppDataType_MCU_DcVoltage_MEAS_adt_LowerLimit (0U)
#  define Sig_AppDataType_MCU_DcVoltage_MEAS_adt_UpperLimit (65535U)
#  define Sig_AppDataType_MCU_InvTemp_MEAS_adt_LowerLimit (40U)
#  define Sig_AppDataType_MCU_InvTemp_MEAS_adt_UpperLimit (255U)
#  define Sig_AppDataType_MCU_MinTrq_EST_adt_LowerLimit (2000U)
#  define Sig_AppDataType_MCU_MinTrq_EST_adt_UpperLimit (4000U)
#  define Sig_AppDataType_MCU_OffSetAngle_adt_LowerLimit (0U)
#  define Sig_AppDataType_MCU_OffSetAngle_adt_UpperLimit (4095U)
#  define Sig_AppDataType_MCU_RotorTemp_MEAS_adt_LowerLimit (40U)
#  define Sig_AppDataType_MCU_RotorTemp_MEAS_adt_UpperLimit (255U)
#  define Sig_AppDataType_MCU_Spd_MEAS_adt_LowerLimit (20000U)
#  define Sig_AppDataType_MCU_Spd_MEAS_adt_UpperLimit (60000U)
#  define Sig_AppDataType_MCU_StatorTemp_MEAS_adt_LowerLimit (40U)
#  define Sig_AppDataType_MCU_StatorTemp_MEAS_adt_UpperLimit (255U)
#  define Sig_AppDataType_MCU_TempCurrCoolant_adt_LowerLimit (40U)
#  define Sig_AppDataType_MCU_TempCurrCoolant_adt_UpperLimit (255U)
#  define Sig_AppDataType_MCU_Trq_MEAS_adt_LowerLimit (20000U)
#  define Sig_AppDataType_MCU_Trq_MEAS_adt_UpperLimit (65535U)
#  define Sig_AppDataType_VCU_MaxIndicatedTorqWhl_adt_LowerLimit (30000U)
#  define Sig_AppDataType_VCU_MaxIndicatedTorqWhl_adt_UpperLimit (65535U)
#  define Sig_AppDataType_VCU_MinIndicatedTorqWhl_adt_LowerLimit (30000U)
#  define Sig_AppDataType_VCU_MinIndicatedTorqWhl_adt_UpperLimit (65535U)
# endif /* !RTE_CORE */

# ifdef __cplusplus
}
# endif
#endif /* RTE_MCUFSMCOMPONENT_TYPE_H */
