/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_H)
# define COM_CFG_H

/**********************************************************************************************************************
 * MISRA JUSTIFICATION
 *********************************************************************************************************************/

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
# include "Com_Types.h"

/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/

#ifndef COM_USE_DUMMY_STATEMENT
#define COM_USE_DUMMY_STATEMENT STD_ON /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef COM_DUMMY_STATEMENT
#define COM_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef COM_DUMMY_STATEMENT_CONST
#define COM_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef COM_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define COM_ATOMIC_BIT_ACCESS_IN_BITFIELD STD_OFF /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef COM_ATOMIC_VARIABLE_ACCESS
#define COM_ATOMIC_VARIABLE_ACCESS 32u /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef COM_PROCESSOR_TONGXIN_THA6206
#define COM_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef COM_COMP_LLVMHIGHTEC
#define COM_COMP_LLVMHIGHTEC
#endif
#ifndef COM_GEN_GENERATOR_MSR
#define COM_GEN_GENERATOR_MSR
#endif
#ifndef COM_CPUTYPE_BITORDER_LSB2MSB
#define COM_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
#ifndef COM_CONFIGURATION_VARIANT_PRECOMPILE
#define COM_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef COM_CONFIGURATION_VARIANT_LINKTIME
#define COM_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef COM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define COM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef COM_CONFIGURATION_VARIANT
#define COM_CONFIGURATION_VARIANT COM_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef COM_POSTBUILD_VARIANT_SUPPORT
#define COM_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif

/* General */
#define COM_DEV_ERROR_DETECT                 STD_ON  /**< /ActiveEcuC/Com/ComGeneral[0:ComSafeBswChecks] || /ActiveEcuC/Com/ComGeneral[0:ComConfigurationUseDet] */
#define COM_DEV_ERROR_REPORT                 STD_ON  /**< /ActiveEcuC/Com/ComGeneral[0:ComConfigurationUseDet] */
#define COM_RETRY_FAILED_TRANSMIT_REQUESTS   STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComRetryFailedTransmitRequests] */

/* API */
#define COM_COMMUNICATION_INTERFACE          STD_ON  /**< /ActiveEcuC/PduR/Com[0:PduRCommunicationInterface] */
#define COM_TRANSPORT_PROTOCOL               STD_OFF  /**< /ActiveEcuC/PduR/Com[0:PduRTransportProtocol] */

#define COM_CANCEL_TRANSMIT_API              STD_OFF  /**< /ActiveEcuC/PduR/Com[0:PduRCancelTransmit] */
#define COM_TRIGGER_TRANSMIT_API             STD_OFF  /**< /ActiveEcuC/PduR/Com[0:PduRTriggertransmit] */
#define COM_TX_CONFIRMATION_API              STD_ON  /**< /ActiveEcuC/PduR/Com[0:PduRTxConfirmation] */
#define COM_TRIGGER_IPDU_SEND_WITH_META_DATA_API    STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComMetaDataSupport] */
#define COM_MAIN_FUNCTION_ROUTE_SIGNALS_API  STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComSignalGateway] || /ActiveEcuC/Com/ComGeneral[0:ComDescriptionGateway] */
#define COM_ENABLE_SIGNAL_GROUP_ARRAY_API    STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComEnableSignalGroupArrayApi] */

#define COM_VERSION_INFO_API                 STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComVersionInfoApi] */

#define COM_RXIMMEDIATEFCTPTRCACHESIZE       0u
#define COM_RXIMMEDIATEFCTPTRCACHEARRAYSIZE  1u

#define COM_RXDEFERREDFCTPTRCACHESIZE        0u
#define COM_RXDEFERREDFCTPTRCACHEARRAYSIZE   1u

#define COM_STRICT_REPETITION_PERIOD         STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComStrictRepetitionPeriod] */
#define COM_MIXEDMODEPERIODICSUPPRESSION     STD_OFF  /**< /ActiveEcuC/Com/ComGeneral[0:ComMixedModePeriodicSuppression] */

/**
  \brief  Constants to compare floating-point values according to ISO C-99 standard.
  \details  -
    \{
*/
#define COM_FLT_EPSILON                      1E-5f
#define COM_DBL_EPSILON                      1E-9
/**
  \}
*/

/**
 * \defgroup ComHandleIdsComRxSig Handle IDs of handle space ComRxSig.
 * \brief Rx Signals
 * \{
 */
#define ComConf_ComSignal_Checksum_0x107_oVCU_WhlTq_0x107_oMotorDomain_d293a39a_Rx 0u
#define ComConf_ComSignal_Checksum_0x123_oVCU_Sts_0x123_oMotorDomain_75029463_Rx 1u
#define ComConf_ComSignal_Checksum_0x131_oVCU_Control2_0x131_oMotorDomain_a55f48db_Rx 2u
#define ComConf_ComSignal_Checksum_0x185_oVCU_Control_0x185_oMotorDomain_75fdca8b_Rx 3u
#define ComConf_ComSignal_Rolling_Counter_0x107_oVCU_WhlTq_0x107_oMotorDomain_ca5ec9e6_Rx 4u
#define ComConf_ComSignal_Rolling_Counter_0x123_oVCU_Sts_0x123_oMotorDomain_3253ebe8_Rx 5u
#define ComConf_ComSignal_Rolling_Counter_0x131_oVCU_Control2_0x131_oMotorDomain_8273e4d7_Rx 6u
#define ComConf_ComSignal_Rolling_Counter_0x185_oVCU_Control_0x185_oMotorDomain_5b106cfa_Rx 7u
#define ComConf_ComSignal_VCU_GearSelectorReq_oVCU_Sts_0x123_oMotorDomain_582bd49e_Rx 8u
#define ComConf_ComSignal_VCU_MaxIndicatedTorqWhl_oVCU_WhlTq_0x107_oMotorDomain_8d7d2a43_Rx 9u
#define ComConf_ComSignal_VCU_MinIndicatedTorqWhl_oVCU_WhlTq_0x107_oMotorDomain_36c1dee8_Rx 10u
#define ComConf_ComSignal_VCU_Motor_CtrMode_REQ_oVCU_Control_0x185_oMotorDomain_f246e0d3_Rx 11u
#define ComConf_ComSignal_VCU_Motor_Spd_REQ_oVCU_Control2_0x131_oMotorDomain_a53439af_Rx 12u
#define ComConf_ComSignal_VCU_Motor_Trq_REQ_oVCU_Control2_0x131_oMotorDomain_a1912e6e_Rx 13u
/**\} */
/**
 * \defgroup ComHandleIdsComTxSig Handle IDs of handle space ComTxSig.
 * \brief Tx Signals
 * \{
 */
#define ComConf_ComSignal_Checksum_0x224_oMCU_Sts_0x224_oMotorDomain_d56521a3_Tx 0u
#define ComConf_ComSignal_Checksum_0x225_oMCU_Output_0x225_oMotorDomain_bce91eca_Tx 1u
#define ComConf_ComSignal_Checksum_0x226_oMCU_Power_0x226_oMotorDomain_35fbbaf9_Tx 2u
#define ComConf_ComSignal_Checksum_0x227_oMCU_Temp_0x227_oMotorDomain_de2ce613_Tx 3u
#define ComConf_ComSignal_MCU_AcCurrent_MEAS_oMCU_Output_0x225_oMotorDomain_3ddccbc5_Tx 4u
#define ComConf_ComSignal_MCU_CtrMode_STS_oMCU_Output_0x225_oMotorDomain_c0ce26fc_Tx 5u
#define ComConf_ComSignal_MCU_DcVoltage_MEAS_oMCU_Power_0x226_oMotorDomain_dc48c21d_Tx 6u
#define ComConf_ComSignal_MCU_DriveSystem_Err_oMCU_Power_0x226_oMotorDomain_3d3d00df_Tx 7u
#define ComConf_ComSignal_MCU_ErrGrade_STS_oMCU_Power_0x226_oMotorDomain_051bd97a_Tx 8u
#define ComConf_ComSignal_MCU_ErrNum_EST_oMCU_Power_0x226_oMotorDomain_2bda806a_Tx 9u
#define ComConf_ComSignal_MCU_FailCode1_oMCU_Fault_0x698_oMotorDomain_c74c6c9e_Tx 10u
#define ComConf_ComSignal_MCU_FailCode2_oMCU_Fault_0x698_oMotorDomain_d46455ed_Tx 11u
#define ComConf_ComSignal_MCU_FailCode3_oMCU_Fault_0x698_oMotorDomain_da83bd3c_Tx 12u
#define ComConf_ComSignal_MCU_FailCode4_oMCU_Fault_0x698_oMotorDomain_f234270b_Tx 13u
#define ComConf_ComSignal_MCU_FailCode5_oMCU_Fault_0x698_oMotorDomain_fcd3cfda_Tx 14u
#define ComConf_ComSignal_MCU_FailCode6_oMCU_Fault_0x698_oMotorDomain_effbf6a9_Tx 15u
#define ComConf_ComSignal_MCU_FailCode7_oMCU_Fault_0x698_oMotorDomain_e11c1e78_Tx 16u
#define ComConf_ComSignal_MCU_FailCode8_oMCU_Fault_0x698_oMotorDomain_be94c2c7_Tx 17u
#define ComConf_ComSignal_MCU_InvTemp_MEAS_oMCU_Temp_0x227_oMotorDomain_f113f682_Tx 18u
#define ComConf_ComSignal_MCU_MaxTrq_EST_oMCU_Sts_0x224_oMotorDomain_ea818f2a_Tx 19u
#define ComConf_ComSignal_MCU_MinTrq_EST_oMCU_Sts_0x224_oMotorDomain_1ea6b7f4_Tx 20u
#define ComConf_ComSignal_MCU_OffSetAngle_oMCU_Test_0x697_oMotorDomain_d984a04b_Tx 21u
#define ComConf_ComSignal_MCU_OffSetStatus_oMCU_Test_0x697_oMotorDomain_9c1c922b_Tx 22u
#define ComConf_ComSignal_MCU_OverTem_oMCU_Power_0x226_oMotorDomain_ffefffcd_Tx 23u
#define ComConf_ComSignal_MCU_Overspeed_oMCU_Power_0x226_oMotorDomain_3db81f7e_Tx 24u
#define ComConf_ComSignal_MCU_PwrLimitIndicator_oMCU_Sts_0x224_oMotorDomain_88cbc08d_Tx 25u
#define ComConf_ComSignal_MCU_RotorTemp_MEAS_oMCU_Temp_0x227_oMotorDomain_8e608be5_Tx 26u
#define ComConf_ComSignal_MCU_Spd_MEAS_oMCU_Output_0x225_oMotorDomain_b347d1be_Tx 27u
#define ComConf_ComSignal_MCU_StatorTemp_MEAS_oMCU_Temp_0x227_oMotorDomain_72fe580d_Tx 28u
#define ComConf_ComSignal_MCU_Sys_STS_oMCU_Power_0x226_oMotorDomain_6ceebcc0_Tx 29u
#define ComConf_ComSignal_MCU_TempCurrCoolant_oMCU_Temp_0x227_oMotorDomain_395b5d67_Tx 30u
#define ComConf_ComSignal_MCU_Trq_MEAS_oMCU_Output_0x225_oMotorDomain_cd760538_Tx 31u
#define ComConf_ComSignal_MCU_Work_STS_oMCU_Sts_0x224_oMotorDomain_5e0ab687_Tx 32u
#define ComConf_ComSignal_Rolling_Counter_0x224_oMCU_Sts_0x224_oMotorDomain_92345e28_Tx 33u
#define ComConf_ComSignal_Rolling_Counter_0x225_oMCU_Output_0x225_oMotorDomain_e542eeb7_Tx 34u
#define ComConf_ComSignal_Rolling_Counter_0x226_oMCU_Power_0x226_oMotorDomain_2d36d085_Tx 35u
#define ComConf_ComSignal_Rolling_Counter_0x227_oMCU_Temp_0x227_oMotorDomain_a401edc4_Tx 36u
/**\} */
/**
 * \defgroup ComHandleIds Handle IDs.
 * \{
 */
#define ComConf_ComIPduGroup_MCU_oMotorDomain_Rx_05b40753 0u
#define ComConf_ComIPduGroup_MCU_oMotorDomain_Tx_53eea0d5 1u
/**\} */
/**
 * \defgroup ComHandleIds Handle IDs.
 * \{
 */
#define ComConf_ComMainFunctionRx_ComMainFunctionRx 0u
/**\} */
/**
 * \defgroup ComHandleIds Handle IDs.
 * \{
 */
#define ComConf_ComMainFunctionTx_ComMainFunctionTx 0u
/**\} */

/**********************************************************************************************************************
  GLOBAL FUNCTION MACROS
**********************************************************************************************************************/

/**********************************************************************************************************************
  GLOBAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/

/**********************************************************************************************************************
  GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/

#endif  /* COM_CFG_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg.h
**********************************************************************************************************************/
