/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cbk.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CBK_H)
# define COM_CBK_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
#include "Com_Cot.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/

#define ComConf_ComIPdu_VCU_Control2_0x131_oMotorDomain_cf473da7_Rx 0u
#define ComConf_ComIPdu_VCU_Control_0x185_oMotorDomain_94877bfd_Rx 1u
#define ComConf_ComIPdu_VCU_Sts_0x123_oMotorDomain_3eed397c_Rx 2u
#define ComConf_ComIPdu_VCU_WhlTq_0x107_oMotorDomain_b4f497ef_Rx 3u
#define ComConf_ComIPdu_MCU_Fault_0x698_oMotorDomain_cd89a728_Tx 0u
#define ComConf_ComIPdu_MCU_Output_0x225_oMotorDomain_a44623e4_Tx 1u
#define ComConf_ComIPdu_MCU_Power_0x226_oMotorDomain_3ea9da5d_Tx 2u
#define ComConf_ComIPdu_MCU_Sts_0x224_oMotorDomain_7fc4bc72_Tx 3u
#define ComConf_ComIPdu_MCU_Temp_0x227_oMotorDomain_6bf380d4_Tx 4u
#define ComConf_ComIPdu_MCU_Test_0x697_oMotorDomain_b7f09fa8_Tx 5u

/**********************************************************************************************************************
 *  GLOBAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/
#define COM_START_SEC_CODE
#include "Com_MemMap.h"    /* PRQA S 5087 1 */ /*MD_MSR_MemMap */

FUNC(void, COM_CODE) Com_RxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, COM_APPL_DATA) PduInfoPtr);

FUNC(void, COM_CODE) Com_TxConfirmation(PduIdType TxPduId);

FUNC(Std_ReturnType, COM_CODE) Com_TriggerTransmit(PduIdType TxPduId, P2VAR(PduInfoType, AUTOMATIC, COM_APPL_VAR) PduInfoPtr);

FUNC(void, COM_CODE) Com_TpTxConfirmation( PduIdType PduId, Std_ReturnType Result );

FUNC(BufReq_ReturnType, COM_CODE) Com_CopyTxData(PduIdType PduId, P2VAR(PduInfoType, AUTOMATIC, COM_APPL_VAR) PduInfoPtr, P2VAR(RetryInfoType, AUTOMATIC, COM_APPL_VAR) RetryInfoPtr, P2VAR(PduLengthType, AUTOMATIC, COM_APPL_VAR) TxDataCntPtr);

FUNC(void, COM_CODE) Com_TpRxIndication( PduIdType PduId, Std_ReturnType Result );

FUNC(BufReq_ReturnType, COM_CODE) Com_StartOfReception(PduIdType ComRxPduId, P2VAR(PduInfoType, AUTOMATIC, COM_APPL_VAR) PduInfoPtr, PduLengthType TpSduLength, P2VAR(PduLengthType, AUTOMATIC, COM_APPL_VAR) RxBufferSizePtr);

FUNC(BufReq_ReturnType, COM_CODE) Com_CopyRxData(PduIdType PduId, CONSTP2VAR(PduInfoType, AUTOMATIC, COM_APPL_DATA) PduInfoPtr, P2VAR(PduLengthType, AUTOMATIC, COM_APPL_VAR) RxBufferSizePtr);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"    /* PRQA S 5087 1 */ /*MD_MSR_MemMap */

#endif  /* COM_CBK_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cbk.h
**********************************************************************************************************************/
