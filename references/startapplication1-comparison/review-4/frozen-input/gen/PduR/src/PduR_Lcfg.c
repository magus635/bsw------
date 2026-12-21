/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: PduR_Lcfg.c
 *   Generation Time: 2026-12-19 18:38:25
 *            Module: PduR
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#define PDUR_LCFG_SOURCE

/**********************************************************************************************************************
 * INCLUDES
 *********************************************************************************************************************/
#include "PduR.h"
#include "SchM_PduR.h"
#if(PDUR_DEV_ERROR_REPORT == STD_ON)
# include "Det.h"
#endif
# include "PduR_Lcfg.h"

/**********************************************************************************************************************
 * LOCAL CONSTANT MACROS
 *********************************************************************************************************************/
#define CommonSharedMemory  0u /* Dummy symbolic name value for the shared memory memory section */

/**********************************************************************************************************************
 * LOCAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/
#define PDUR_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "PduR_MemMap.h"

/* Exclusive Area Wrapper functions */
static FUNC(void, PDUR_CODE) PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_0(void);
static FUNC(void, PDUR_CODE) PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_0(void);

/* Upper Layer Interface API declarations */
FUNC(Std_ReturnType, PDUR_CODE) PduR_ComTransmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);
FUNC(Std_ReturnType, PDUR_CODE) PduR_DcmTransmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);

/* Communication Interface API declarations */
FUNC(void, PDUR_CODE) PduR_CanIfRxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);
FUNC(void, PDUR_CODE) PduR_CanIfTxConfirmation(PduIdType TxPduId);

/* Trigger Transmit API declarations */

/* Transport Protocol API declarations */
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpStartOfReception(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, PduLengthType TpSduLength, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr);
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpCopyRxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr);
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpCopyTxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(RetryInfoType, AUTOMATIC, PDUR_APPL_DATA) retry, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) availableDataPtr);
FUNC(void, PDUR_CODE) PduR_CanTpRxIndication(PduIdType id, Std_ReturnType result);
FUNC(void, PDUR_CODE) PduR_CanTpTxConfirmation(PduIdType id, Std_ReturnType result);

/* Cancel Receive API declarations */

/* Change Parameter API declarations */

/* Cancel Transmit API declarations */
FUNC(Std_ReturnType, PDUR_CODE) PduR_DcmCancelTransmit(PduIdType id);

#define PDUR_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "PduR_MemMap.h"

/**********************************************************************************************************************
 * GLOBAL DATA
 *********************************************************************************************************************/
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_ExclusiveAreaRomType, PDUR_CONST) PduR_ExclusiveAreaRom[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    Lock                                        Unlock */
  { /*     0 */ PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_0, PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_0 }
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_MmRomType, PDUR_CONST) PduR_MmRom[4] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    LoIf   LoTp   UpIf   UpTp   LoTpCancelReceiveFctPtr  LoIfCancelTransmitFctPtr  LoTpCancelTransmitFctPtr  LoTpChangeParameterFctPtr  UpTpCopyRxDataFctPtr  UpTpCopyTxDataFctPtr  UpIfRxIndicationFctPtr  UpIfTxConfirmationFctPtr  UpTpStartOfReceptionFctPtr  UpTpTpRxIndicationFctPtr  UpTpTpTxConfirmationFctPtr  LoIfTransmitFctPtr  LoTpTransmitFctPtr  UpIfTriggerTransmitFctPtr */
  { /* 0 */  TRUE, FALSE, FALSE, FALSE, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, CanIf_Transmit, NULL_PTR, NULL_PTR },  /* [/ActiveEcuC/PduR/CanIf] */
  { /* 1 */ FALSE,  TRUE, FALSE, FALSE, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, CanTp_Transmit, NULL_PTR },  /* [/ActiveEcuC/PduR/CanTp] */
  { /* 2 */ FALSE, FALSE,  TRUE, FALSE, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, Com_RxIndication, Com_TxConfirmation, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR },  /* [/ActiveEcuC/PduR/Com] */
  { /* 3 */ FALSE, FALSE, FALSE,  TRUE, NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, Dcm_CopyRxData, Dcm_CopyTxData, NULL_PTR, NULL_PTR, Dcm_StartOfReception, Dcm_TpRxIndication, Dcm_TpTxConfirmation, NULL_PTR, NULL_PTR, NULL_PTR }  /* [/ActiveEcuC/PduR/Dcm] */
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_PartitionIdentifiersType, PDUR_CONST) PduR_PartitionIdentifiers[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    PartitionSNV */
  { /*     0 */ CommonSharedMemory }
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RmDestRomType, PDUR_CONST) PduR_RmDestRom[13] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    PduLengthHandlingStrategy  RmGDestRomIdx  RmSrcRomIdx  RoutingType */
  { /* 0 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 9u, 0u, PDUR_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: VCU_Control2_0x131_oMotorDomain_0520de9d_Rx_00a7d08e_Rx] */
  { /* 1 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 10u, 1u, PDUR_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: VCU_Control_0x185_oMotorDomain_7428df26_Rx_26cc9e7f_Rx] */
  { /* 2 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 12u, 3u, PDUR_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: VCU_WhlTq_0x107_oMotorDomain_ca15dec2_Rx_36e0b2a9_Rx] */
  { /* 3 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 11u, 2u, PDUR_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: VCU_Sts_0x123_oMotorDomain_d1460df7_Rx_489d643a_Rx] */
  { /* 4 */ PDUR_UNUSED_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 8u, 5u, PDUR_TP_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: Tester_DiagPhysReqToMcu_0x7E4_oMotorDomain_841d19e3_Rx_4a3b138c_Rx] */
  { /* 5 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 6u, 11u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_Test_0x697_oMotorDomain_c9261359_Tx] */
  { /* 6 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 1u, 6u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_Fault_0x698_oMotorDomain_e114ce4a_Tx] */
  { /* 7 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 2u, 7u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_Output_0x225_oMotorDomain_be1fcaab_Tx] */
  { /* 8 */ PDUR_UNUSED_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 0u, 12u, PDUR_TP_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_DiagResp_0x7DF_oMotorDomain_61d714eb_Tx] */
  { /* 9 */ PDUR_UNUSED_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 7u, 4u, PDUR_TP_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: Tester_DiagFuncReq_0x7EC_oMotorDomain_8b212295_Rx_6e369fe9_Rx] */
  { /* 10 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 5u, 10u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_Temp_0x227_oMotorDomain_cf538a0f_Tx] */
  { /* 11 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 3u, 8u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM },  /* [PduRDestPdu: MCU_Power_0x226_oMotorDomain_9668b780_Tx] */
  { /* 12 */ PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM, 4u, 9u, PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM }  /* [PduRDestPdu: MCU_Sts_0x224_oMotorDomain_efeabc3c_Tx] */
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RmGDestRomType, PDUR_CONST) PduR_RmGDestRom[13] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    DestHnd  Direction  MmRomIdx  PduLength  RmDestRomIdx  TxIf2UpIdx */
  { /* 0 */ CanTpConf_CanTpTxNSdu_CanTpTxNSdu_df01acb2, PDUR_TX_DIRECTIONOFRMGDESTROM, 1u, 8u, 8u, 0u },  /* [Global PduRDestPdu: MCU_DiagResp_0x7DF_oMotorDomain_61d714eb_Tx] */
  { /* 1 */ CanIfConf_CanIfTxPduCfg_MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 6u, 0u },  /* [Global PduRDestPdu: MCU_Fault_0x698_oMotorDomain_e114ce4a_Tx] */
  { /* 2 */ CanIfConf_CanIfTxPduCfg_MCU_Output_0x225_oMotorDomain_30e745c0_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 7u, 1u },  /* [Global PduRDestPdu: MCU_Output_0x225_oMotorDomain_be1fcaab_Tx] */
  { /* 3 */ CanIfConf_CanIfTxPduCfg_MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 11u, 2u },  /* [Global PduRDestPdu: MCU_Power_0x226_oMotorDomain_9668b780_Tx] */
  { /* 4 */ CanIfConf_CanIfTxPduCfg_MCU_Sts_0x224_oMotorDomain_a30f148b_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 12u, 3u },  /* [Global PduRDestPdu: MCU_Sts_0x224_oMotorDomain_efeabc3c_Tx] */
  { /* 5 */ CanIfConf_CanIfTxPduCfg_MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 10u, 4u },  /* [Global PduRDestPdu: MCU_Temp_0x227_oMotorDomain_cf538a0f_Tx] */
  { /* 6 */ CanIfConf_CanIfTxPduCfg_MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx, PDUR_TX_DIRECTIONOFRMGDESTROM, 0u, 8u, 5u, 5u },  /* [Global PduRDestPdu: MCU_Test_0x697_oMotorDomain_c9261359_Tx] */
  { /* 7 */ DcmConf_DcmDslProtocolRx_Tester_DiagFuncReq_0x7EC_oMotorDomain_0e0a2374_Rx_6f375cc9, PDUR_RX_DIRECTIONOFRMGDESTROM, 3u, 7u, 9u, 0u },  /* [Global PduRDestPdu: Tester_DiagFuncReq_0x7EC_oMotorDomain_0e0a2374_Rx] */
  { /* 8 */ DcmConf_DcmDslProtocolRx_Tester_DiagPhysReqToMcu_0x7E4_oMotorDomain_e1197a88_Rx_30be3004, PDUR_RX_DIRECTIONOFRMGDESTROM, 3u, 8u, 4u, 1u },  /* [Global PduRDestPdu: Tester_DiagPhysReqToMcu_0x7E4_oMotorDomain_e1197a88_Rx] */
  { /* 9 */ ComConf_ComIPdu_VCU_Control2_0x131_oMotorDomain_cf473da7_Rx, PDUR_RX_DIRECTIONOFRMGDESTROM, 2u, 8u, 0u, 0u },  /* [Global PduRDestPdu: VCU_Control2_0x131_oMotorDomain_cf473da7_Rx] */
  { /* 10 */ ComConf_ComIPdu_VCU_Control_0x185_oMotorDomain_94877bfd_Rx, PDUR_RX_DIRECTIONOFRMGDESTROM, 2u, 8u, 1u, 1u },  /* [Global PduRDestPdu: VCU_Control_0x185_oMotorDomain_94877bfd_Rx] */
  { /* 11 */ ComConf_ComIPdu_VCU_Sts_0x123_oMotorDomain_3eed397c_Rx, PDUR_RX_DIRECTIONOFRMGDESTROM, 2u, 8u, 3u, 2u },  /* [Global PduRDestPdu: VCU_Sts_0x123_oMotorDomain_3eed397c_Rx] */
  { /* 12 */ ComConf_ComIPdu_VCU_WhlTq_0x107_oMotorDomain_b4f497ef_Rx, PDUR_RX_DIRECTIONOFRMGDESTROM, 2u, 8u, 2u, 3u }  /* [Global PduRDestPdu: VCU_WhlTq_0x107_oMotorDomain_b4f497ef_Rx] */
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RmSrcRomType, PDUR_CONST) PduR_RmSrcRom[13] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    Tp  [TriggerTransmitSupported] [TxConfirmationSupported] Direction  MmRomIdx  RmDestRomStartIdx  SrcHnd */
  { /* 0 */ FALSE, PDUR_RX_DIRECTIONOFRMSRCROM, 0u, 0u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_00a7d08e] */
  { /* 1 */ FALSE, PDUR_RX_DIRECTIONOFRMSRCROM, 0u, 1u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_26cc9e7f] */
  { /* 2 */ FALSE, PDUR_RX_DIRECTIONOFRMSRCROM, 0u, 3u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_489d643a] */
  { /* 3 */ FALSE, PDUR_RX_DIRECTIONOFRMSRCROM, 0u, 2u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_36e0b2a9] */
  { /* 4 */  TRUE, PDUR_RX_DIRECTIONOFRMSRCROM, 1u, 9u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_6e369fe9] */
  { /* 5 */  TRUE, PDUR_RX_DIRECTIONOFRMSRCROM, 1u, 4u, 0u },  /* [PduRSrcPdu: PduRSrcPdu_4a3b138c] */
  { /* 6 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 6u, ComConf_ComIPdu_MCU_Fault_0x698_oMotorDomain_cd89a728_Tx },  /* [PduRSrcPdu: PduRSrcPdu_57cefc1e] */
  { /* 7 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 7u, ComConf_ComIPdu_MCU_Output_0x225_oMotorDomain_a44623e4_Tx },  /* [PduRSrcPdu: PduRSrcPdu_62609003] */
  { /* 8 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 11u, ComConf_ComIPdu_MCU_Power_0x226_oMotorDomain_3ea9da5d_Tx },  /* [PduRSrcPdu: PduRSrcPdu_cc2e00f1] */
  { /* 9 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 12u, ComConf_ComIPdu_MCU_Sts_0x224_oMotorDomain_7fc4bc72_Tx },  /* [PduRSrcPdu: PduRSrcPdu_fe816598] */
  { /* 10 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 10u, ComConf_ComIPdu_MCU_Temp_0x227_oMotorDomain_6bf380d4_Tx },  /* [PduRSrcPdu: PduRSrcPdu_b608d40c] */
  { /* 11 */ FALSE, PDUR_TX_DIRECTIONOFRMSRCROM, 2u, 5u, ComConf_ComIPdu_MCU_Test_0x697_oMotorDomain_b7f09fa8_Tx },  /* [PduRSrcPdu: PduRSrcPdu_54011585] */
  { /* 12 */  TRUE, PDUR_TX_DIRECTIONOFRMSRCROM, 3u, 8u, DcmConf_DcmDslProtocolTx_MCU_DiagResp_0x7DF_oMotorDomain_4154e0e6_Tx_60da2e6b }  /* [PduRSrcPdu: PduRSrcPdu_64340fc5] */
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RxTp2SrcType, PDUR_CONST) PduR_RxTp2Src[2] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RmDestRomIdx */
  { /* 0 */ 9u },
  { /* 1 */ 4u }
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(PduR_InitializedRamType, PDUR_VAR_NO_INIT) PduR_InitializedRam[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define PDUR_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_VAR_CLEARED_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */
#if(PDUR_USE_INIT_POINTER == STD_ON)
P2CONST(PduR_PBConfigType, PDUR_VAR_CLEARED, PDUR_PBCFG) PduR_ConfigDataPtr = (const PduR_PBConfigType *) NULL_PTR;
#endif
#define PDUR_STOP_SEC_VAR_CLEARED_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

#define PDUR_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */
VAR(boolean, PDUR_VAR_NO_INIT) PduR_PreInitialized;
#define PDUR_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

/**********************************************************************************************************************
  GLOBAL FUNCTIONS
**********************************************************************************************************************/
#define PDUR_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "PduR_MemMap.h"

/* Exclusive Area Wrapper functions */
static FUNC(void, PDUR_CODE) PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_0(void)
{
  SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_0();
}

static FUNC(void, PDUR_CODE) PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_0(void)
{
  SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_0();
}

/* Upper Layer Interface APIs */
FUNC(Std_ReturnType, PDUR_CODE) PduR_ComTransmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_UpTransmit(id, info);
}

FUNC(Std_ReturnType, PDUR_CODE) PduR_DcmTransmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_UpTransmit(id, info);
}


/* Communication Interface APIs */
FUNC(void, PDUR_CODE) PduR_CanIfRxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoIfRxIndication(RxPduId, info);
}

FUNC(void, PDUR_CODE) PduR_CanIfTxConfirmation(PduIdType TxPduId) /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoIfTxConfirmation(TxPduId);
}


/* Trigger Transmit APIs */

/* Transport Protocol APIs */
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpStartOfReception(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, PduLengthType TpSduLength, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpStartOfReception(id, info, TpSduLength, bufferSizePtr);
}

FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpCopyRxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpCopyRxData(id, info, bufferSizePtr);
}

FUNC(BufReq_ReturnType, PDUR_CODE) PduR_CanTpCopyTxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(RetryInfoType, AUTOMATIC, PDUR_APPL_DATA) retry, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) availableDataPtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpCopyTxData(id, info, retry, availableDataPtr);
}

FUNC(void, PDUR_CODE) PduR_CanTpRxIndication(PduIdType id, Std_ReturnType result)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoTpRxIndication(id, result);
}

FUNC(void, PDUR_CODE) PduR_CanTpTxConfirmation(PduIdType id, Std_ReturnType result)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoTpTxConfirmation(id, result);
}


/* Cancel Receive API */

/* Change Parameter API */

/* Cancel Transmit API */
FUNC(Std_ReturnType, PDUR_CODE) PduR_DcmCancelTransmit(PduIdType id)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_CancelTransmit(id);
}


#define PDUR_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "PduR_MemMap.h"

/**********************************************************************************************************************
 * END OF FILE: PduR_Lcfg.c
 *********************************************************************************************************************/
