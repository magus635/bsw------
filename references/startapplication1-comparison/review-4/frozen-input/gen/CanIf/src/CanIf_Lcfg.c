/**********************************************************************************************************************
 *  COPYRIGHT
 *  -------------------------------------------------------------------------------------------------------------------
 *  \verbatim
 *                 Copyright (c) 2026 by AUTOSAR Configurator.
 *                 All rights reserved.
 *  \endverbatim
 *  -------------------------------------------------------------------------------------------------------------------
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanIf_Lcfg.c
 *   Generation Time: 2026-12-19 18:37:50
 *            Module: CanIf
 *         Generator: AUTOSAR Configurator EB Template Engine
 *
 *********************************************************************************************************************/

#define CANIF_LCFG_SOURCE

/**********************************************************************************************************************
  \file  Includes
**********************************************************************************************************************/
/** 
  \brief  Required external files.
*/ 

#include "CanIf_Cfg.h"

 /*  CanTp Header Files  */ 
#include "CanTp_Cfg.h"
#include "CanTp_Cbk.h"
 /*  PduR Header Files  */ 
#include "PduR_Cfg.h"
#include "PduR_CanIf.h"
 /*  CanSM Header Files  */ 
#include "CanSM_Cbk.h"

#define CANIF_START_SEC_APPL_CODE

#include "CanIf_MemMap.h" /* PRQA S 5087 */  /* MD_MSR_MemMap */

/**********************************************************************************************************************
  \var  Prototypes of callback functions
**********************************************************************************************************************/

/** 
  \brief  Tx confirmation functions.
*/



/** 
  \brief  Rx indication functions.
*/





#define CANIF_STOP_SEC_APPL_CODE

#include "CanIf_MemMap.h" /* PRQA S 5087 */  /* MD_MSR_MemMap */

/**********************************************************************************************************************
  ComStackLib
**********************************************************************************************************************/
/**********************************************************************************************************************
  LOCAL DATA PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA PROTOTYPES
**********************************************************************************************************************/


/**********************************************************************************************************************
  LOCAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CanIf_BusOffNotificationFctPtr
**********************************************************************************************************************/
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_BusOffNotificationFctType, CANIF_CONST) CanIf_BusOffNotificationFctPtr = CanSM_ControllerBusOff;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_CanIfCtrlId2MappedTxBuffersConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_CanIfCtrlId2MappedTxBuffersConfig
  \brief  CAN controller configuration - mapped Tx-buffer(s).
  \details
  Element                          Description
  MappedTxBuffersConfigEndIdx      the end index of the 1:n relation pointing to CanIf_MappedTxBuffersConfig
  MappedTxBuffersConfigStartIdx    the start index of the 1:n relation pointing to CanIf_MappedTxBuffersConfig
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_CanIfCtrlId2MappedTxBuffersConfigType, CANIF_CONST) CanIf_CanIfCtrlId2MappedTxBuffersConfig[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    MappedTxBuffersConfigEndIdx  MappedTxBuffersConfigStartIdx  Referable Keys */
  { /* 0 */ 1u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */ }  /* [/ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_CtrlModeIndicationFctPtr
**********************************************************************************************************************/
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_CtrlModeIndicationFctType, CANIF_CONST) CanIf_CtrlModeIndicationFctPtr = CanSM_ControllerModeIndication;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_MailBoxConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_MailBoxConfig
  \brief  Mailbox table.
  \details
  Element                 Description
  CtrlStatesIdx           the index of the 1:1 relation pointing to CanIf_CtrlStates
  PduIdFirst              "First" PDU mapped to mailbox.
  PduIdLast               "Last" PDU mapped to mailbox.
  TxBufferCfg         
  TxBufferCfgIdx          the index of the 0:1 relation pointing to CanIf_TxBufferPrioByCanIdConfig
  TxBufferHandlingType
  MailBoxType             Type of mailbox: Rx-/Tx- BasicCAN/FullCAN/unused.
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_MailBoxConfigType, CANIF_CONST) CanIf_MailBoxConfig[2] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CtrlStatesIdx  PduIdFirst  PduIdLast  TxBufferCfg  TxBufferCfgIdx  TxBufferHandlingType  MailBoxType  Referable Keys */
  { /* 0 */ 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* Unused, TxPduId 0 */, 0u  /* Unused, TxPduId 6 */, CANIF_TXBUFFERPRIOBYCANIDCONFIG_TXBUFFERCFGOFMAILBOXCONFIG, 0u  /* /ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb */, CANIF_TXBUFFER_HANDLINGTYPE_PRIOBYCANID, CANIF_TxBasicCANMailbox },  /* [/ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx] */
  { /* 1 */ 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* RxPduId */, 5u  /* RxPduId */, CANIF_NO_TXBUFFERCFGOFMAILBOXCONFIG, CANIF_NO_TXBUFFERCFGIDXOFMAILBOXCONFIG  /* unusedIndex0 */, CANIF_TXBUFFER_HANDLINGTYPE_NONE, CANIF_RxBasicCANMailbox }  /* [] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_MappedTxBuffersConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_MappedTxBuffersConfig
  \brief  Mapped Tx-buffer(s)
  \details
  Element             Description
  MailBoxConfigIdx    the index of the 1:1 relation pointing to CanIf_MailBoxConfig
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_MappedTxBuffersConfigType, CANIF_CONST) CanIf_MappedTxBuffersConfig[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    MailBoxConfigIdx  Referable Keys */
  { /* 0 */ 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */ }  /* [/ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_RxIndicationFctList
**********************************************************************************************************************/
/** 
  \var    CanIf_RxIndicationFctList
  \brief  Rx indication functions table.
  \details
  Element               Description
  RxIndicationFct       Rx indication function.
  RxIndicationLayout    Layout of Rx indication function.
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_RxIndicationFctListType, CANIF_CONST) CanIf_RxIndicationFctList[3] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RxIndicationFct  RxIndicationLayout  Referable Keys */
  { /* 0 */ { (CanIf_SimpleRxIndicationFctType)NULL_PTR }, CanIf_SimpleRxIndicationLayout  /* PRQA S 0313 */ /* MD_CanIf_Rule11.1 */ },  /* [NULL_PTR] */
  { /* 1 */ { (CanIf_SimpleRxIndicationFctType)CanTp_RxIndication }, CanIf_AdvancedRxIndicationLayout  /* PRQA S 0313 */ /* MD_CanIf_Rule11.1 */ },  /* [CanTp_RxIndication] */
  { /* 2 */ { (CanIf_SimpleRxIndicationFctType)PduR_CanIfRxIndication }, CanIf_AdvancedRxIndicationLayout  /* PRQA S 0313 */ /* MD_CanIf_Rule11.1 */ }  /* [PduR_CanIfRxIndication] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_RxPduConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_RxPduConfig
  \brief  Rx-PDU configuration table.
  \details
  Element                   Description
  RxPduMask                 Rx-PDU: CAN identifier mask.
  RxPduCanId                Rx-PDU: CAN identifier.
  UpperPduId                PDU ID defined by upper layer.
  RxIndicationFctListIdx    the index of the 1:1 relation pointing to CanIf_RxIndicationFctList
  RxPduDlc                  Rx-PDU length (DLC).
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_RxPduConfigType, CANIF_CONST) CanIf_RxPduConfig[6] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RxPduMask  RxPduCanId  UpperPduId  RxIndicationFctListIdx  RxPduDlc  Comment  Referable Keys */
  { /* 0 */ 0x400007FFu  /* Tester_DiagFuncReq_0x7EC_Tp_oMotorDomain_6ec16750_Rx */, 0x07ECu  /* Rx PDU: Tester_DiagFuncReq_0x7EC_Tp_oMotorDomain_6ec16750_Rx, CAN 2.0 or CAN FD */, CanTpConf_CanTpRxNPdu_CanTpRxNPdu_dd82906e, 1u  /* CanTp_RxIndication */, 8u  /* DLC-Check is enabled */ },  /* [Rx PDU: Tester_DiagFuncReq_0x7EC_Tp_oMotorDomain_6ec16750_Rx, CAN ID: 0x7ec] */  /* [CanIfConf_CanIfRxPduCfg_Tester_DiagFuncReq_0x7EC_Tp_oMotorDomain_6ec16750_Rx] */
  { /* 1 */ 0x000007FFu  /* Tester_DiagPhysReqToMcu_0x7E4_Tp_oMotorDomain_10577a35_Rx */, 0x07E4u  /* Rx PDU: Tester_DiagPhysReqToMcu_0x7E4_Tp_oMotorDomain_10577a35_Rx, CAN 2.0 or CAN FD */, CanTpConf_CanTpRxNPdu_CanTpRxNPdu_cb0b76e5, 1u  /* CanTp_RxIndication */, 8u  /* DLC-Check is enabled */ },  /* [Rx PDU: Tester_DiagPhysReqToMcu_0x7E4_Tp_oMotorDomain_10577a35_Rx, CAN ID: 0x7e4] */  /* [CanIfConf_CanIfRxPduCfg_Tester_DiagPhysReqToMcu_0x7E4_Tp_oMotorDomain_10577a35_Rx] */
  { /* 2 */ 0x000007FFu  /* VCU_Control_0x185_oMotorDomain_15d20f98_Rx */, 0x0185u  /* Rx PDU: VCU_Control_0x185_oMotorDomain_15d20f98_Rx, CAN 2.0 or CAN FD */, PduRConf_PduRSrcPdu_PduRSrcPdu_26cc9e7f, 2u  /* PduR_CanIfRxIndication */, 8u  /* DLC-Check is enabled */ },  /* [Rx PDU: VCU_Control_0x185_oMotorDomain_15d20f98_Rx, CAN ID: 0x185] */  /* [CanIfConf_CanIfRxPduCfg_VCU_Control_0x185_oMotorDomain_15d20f98_Rx] */
  { /* 3 */ 0x000007FFu  /* VCU_Control2_0x131_oMotorDomain_5925537a_Rx */, 0x0131u  /* Rx PDU: VCU_Control2_0x131_oMotorDomain_5925537a_Rx, CAN 2.0 or CAN FD */, PduRConf_PduRSrcPdu_PduRSrcPdu_00a7d08e, 2u  /* PduR_CanIfRxIndication */, 8u  /* DLC-Check is enabled */ },  /* [Rx PDU: VCU_Control2_0x131_oMotorDomain_5925537a_Rx, CAN ID: 0x131] */  /* [CanIfConf_CanIfRxPduCfg_VCU_Control2_0x131_oMotorDomain_5925537a_Rx] */
  { /* 4 */ 0x000007FFu  /* VCU_Sts_0x123_oMotorDomain_1bbe900d_Rx */, 0x0123u  /* Rx PDU: VCU_Sts_0x123_oMotorDomain_1bbe900d_Rx, CAN 2.0 or CAN FD */, PduRConf_PduRSrcPdu_PduRSrcPdu_489d643a, 2u  /* PduR_CanIfRxIndication */, 8u  /* DLC-Check is enabled */ },  /* [Rx PDU: VCU_Sts_0x123_oMotorDomain_1bbe900d_Rx, CAN ID: 0x123] */  /* [CanIfConf_CanIfRxPduCfg_VCU_Sts_0x123_oMotorDomain_1bbe900d_Rx] */
  { /* 5 */ 0x000007FFu  /* VCU_WhlTq_0x107_oMotorDomain_addd49c3_Rx */, 0x0107u  /* Rx PDU: VCU_WhlTq_0x107_oMotorDomain_addd49c3_Rx, CAN 2.0 or CAN FD */, PduRConf_PduRSrcPdu_PduRSrcPdu_36e0b2a9, 2u  /* PduR_CanIfRxIndication */, 8u  /* DLC-Check is enabled */ }  /* [Rx PDU: VCU_WhlTq_0x107_oMotorDomain_addd49c3_Rx, CAN ID: 0x107] */  /* [CanIfConf_CanIfRxPduCfg_VCU_WhlTq_0x107_oMotorDomain_addd49c3_Rx] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TrcvModeIndicationFctPtr
**********************************************************************************************************************/
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TrcvModeIndicationFctType, CANIF_CONST) CanIf_TrcvModeIndicationFctPtr = CanSM_TransceiverModeIndication;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TrcvToCtrlMap
**********************************************************************************************************************/
/** 
  \var    CanIf_TrcvToCtrlMap
  \brief  Indirection table: CAN transceiver driver independent transceiver handle-Id (TransceiverId) to CAN driver independent CAN controller handle-Id (ControllerId).
*/ 
#define CANIF_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TrcvToCtrlMapType, CANIF_CONST) CanIf_TrcvToCtrlMap[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     TrcvToCtrlMap                      */
  /* 0 */ 0u  /* ControllerId */
};
#define CANIF_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxBufferPrioByCanIdConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_TxBufferPrioByCanIdConfig
  \brief  Tx-buffer: PRIO_BY_CANID
  \details
  Element                       Description
  BitPos2TxPduIdOffset      
  TxBufferPrioByCanIdBaseIdx    the index of the 1:1 relation pointing to CanIf_TxBufferPrioByCanIdBase
  TxQueueFlagsEndIdx            the end index of the 1:n relation pointing to CanIf_TxQueueFlags
  TxQueueFlagsStartIdx          the start index of the 1:n relation pointing to CanIf_TxQueueFlags
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TxBufferPrioByCanIdConfigType, CANIF_CONST) CanIf_TxBufferPrioByCanIdConfig[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    BitPos2TxPduIdOffset  TxBufferPrioByCanIdBaseIdx  TxQueueFlagsEndIdx  TxQueueFlagsStartIdx  Referable Keys */
  { /* 0 */ 0u, 0u  /* /ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb */, 1u  /* /ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb */, 0u  /* /ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb */ }  /* [/ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxConfirmationFctList
**********************************************************************************************************************/
/** 
  \var    CanIf_TxConfirmationFctList
  \brief  Tx confirmation functions table.
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TxConfirmationFctType, CANIF_CONST) CanIf_TxConfirmationFctList[3] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     TxConfirmationFctList                      Referable Keys */
  /* 0 */ (CanIf_TxConfirmationFctType)NULL_PTR,  /* [NULL_PTR] */
  /* 1 */ CanTp_TxConfirmation,  /* [CanTp_TxConfirmation] */
  /* 2 */ PduR_CanIfTxConfirmation  /* [PduR_CanIfTxConfirmation] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxPduConfig
**********************************************************************************************************************/
/** 
  \var    CanIf_TxPduConfig
  \brief  Tx PDUs - configuration.
  \details
  Element                     Description
  CanId                       CAN identifier (16bit / 32bit).
  UpperLayerTxPduId           Upper layer handle-Id (8bit / 16bit).
  IsTxPduTruncation           TRUE: Truncation of Tx PDU is enabled, FALSE: Truncation of Tx PDU is disabled
  CtrlStatesIdx               the index of the 1:1 relation pointing to CanIf_CtrlStates
  MailBoxConfigIdx            the index of the 1:1 relation pointing to CanIf_MailBoxConfig
  TxConfirmationFctListIdx    the index of the 1:1 relation pointing to CanIf_TxConfirmationFctList
  TxPduLength                 Tx PDU length.
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TxPduConfigType, CANIF_CONST) CanIf_TxPduConfig[7] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanId  UpperLayerTxPduId  IsTxPduTruncation  CtrlStatesIdx  MailBoxConfigIdx  TxConfirmationFctListIdx  TxPduLength  Comment  Referable Keys */
  { /* 0 */ 0x07DFu, CanTpConf_CanTpTxFcNPdu_CanTpTxFcNPdu_cb0b76e5, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 1u  /* CanTp_TxConfirmation */, 8u },  /* [Tx PDU: MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx] */
  { /* 1 */ 0x0698u, PduRConf_PduRDestPdu_MCU_Fault_0x698_oMotorDomain_e114ce4a_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u },  /* [Tx PDU: MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx] */
  { /* 2 */ 0x0697u, PduRConf_PduRDestPdu_MCU_Test_0x697_oMotorDomain_c9261359_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u },  /* [Tx PDU: MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx] */
  { /* 3 */ 0x0227u, PduRConf_PduRDestPdu_MCU_Temp_0x227_oMotorDomain_cf538a0f_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u },  /* [Tx PDU: MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx] */
  { /* 4 */ 0x0226u, PduRConf_PduRDestPdu_MCU_Power_0x226_oMotorDomain_9668b780_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u },  /* [Tx PDU: MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx] */
  { /* 5 */ 0x0225u, PduRConf_PduRDestPdu_MCU_Output_0x225_oMotorDomain_be1fcaab_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u },  /* [Tx PDU: MCU_Output_0x225_oMotorDomain_30e745c0_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Output_0x225_oMotorDomain_30e745c0_Tx] */
  { /* 6 */ 0x0224u, PduRConf_PduRDestPdu_MCU_Sts_0x224_oMotorDomain_efeabc3c_Tx, TRUE, 0u  /* /ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca */, 0u  /* /ActiveEcuC/Can/CanConfigSet/CN_CAN3_90a9bc3b_Tx */, 2u  /* PduR_CanIfTxConfirmation */, 8u }  /* [Tx PDU: MCU_Sts_0x224_oMotorDomain_a30f148b_Tx] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Sts_0x224_oMotorDomain_a30f148b_Tx] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxPduQueueIndex
**********************************************************************************************************************/
/** 
  \var    CanIf_TxPduQueueIndex
  \brief  Indirection table: Tx PDU ID to corresponding Tx buffer of type PrioByCanId handle-ID. NOTE: Only Basic-CAN Tx PDUs which are mapped to a Tx buffer of type PrioByCanId have a valid indirection.
  \details
  Element       Description
  TxQueueIdx    the index of the 0:1 relation pointing to CanIf_TxQueue
*/ 
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TxPduQueueIndexType, CANIF_CONST) CanIf_TxPduQueueIndex[7] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    TxQueueIdx  Comment  Referable Keys */
  { /* 0 */ 0u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx */ },  /* [MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx] */
  { /* 1 */ 1u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx */ },  /* [MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx] */
  { /* 2 */ 2u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx */ },  /* [MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx] */
  { /* 3 */ 3u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx */ },  /* [MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx] */
  { /* 4 */ 4u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx */ },  /* [MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx] */
  { /* 5 */ 5u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Output_0x225_oMotorDomain_30e745c0_Tx */ },  /* [MCU_Output_0x225_oMotorDomain_30e745c0_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Output_0x225_oMotorDomain_30e745c0_Tx] */
  { /* 6 */ 6u  /* /ActiveEcuC/CanIf/CanIfInitCfg/MCU_Sts_0x224_oMotorDomain_a30f148b_Tx */ }  /* [MCU_Sts_0x224_oMotorDomain_a30f148b_Tx, Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Sts_0x224_oMotorDomain_a30f148b_Tx] */
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_CtrlStates
**********************************************************************************************************************/
/** 
  \var    CanIf_CtrlStates
  \details
  Element     Description
  CtrlMode    Controller mode.
  PduMode     PDU mode state.
*/ 
#define CANIF_START_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(CanIf_CtrlStatesUType, CANIF_VAR_NOINIT) CanIf_CtrlStates;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
  /* 0 */  /* [/ActiveEcuC/CanIf/CanIfCtrlDrvCfg_7d254554/CT_MotorDomain_f3e5a0ca] */

#define CANIF_STOP_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxBufferPrioByCanIdBase
**********************************************************************************************************************/
/** 
  \var    CanIf_TxBufferPrioByCanIdBase
  \brief  Variable declaration - Tx buffer: PRIO_BY_CANID. Stores the current number of buffered PDUs per Tx Buffer.
*/ 
#define CANIF_START_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(CanIf_TxBufferPrioByCanIdBaseUType, CANIF_VAR_NOINIT) CanIf_TxBufferPrioByCanIdBase;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
  /* 0 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb] */

#define CANIF_STOP_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxQueue
**********************************************************************************************************************/
/** 
  \var    CanIf_TxQueue
  \brief  Variable declaration - Tx buffer: PRIO_BY_CANID. Stores the CAN ID, SDU length and SDU of a buffered PDU.
*/ 
#define CANIF_START_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(CanIf_TxQueueUType, CANIF_VAR_NOINIT) CanIf_TxQueue;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
  /* 0 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx] */
  /* 1 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Fault_0x698_oMotorDomain_a4ade6be_Tx] */
  /* 2 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Test_0x697_oMotorDomain_bbea7a3e_Tx] */
  /* 3 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Temp_0x227_oMotorDomain_42a7c85e_Tx] */
  /* 4 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Power_0x226_oMotorDomain_1f21f5a2_Tx] */
  /* 5 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Output_0x225_oMotorDomain_30e745c0_Tx] */
  /* 6 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/MCU_Sts_0x224_oMotorDomain_a30f148b_Tx] */

#define CANIF_STOP_SEC_VAR_NOINIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanIf_TxQueueFlags
**********************************************************************************************************************/
/** 
  \var    CanIf_TxQueueFlags
  \brief  Variable declaration - Tx buffer: PRIO_BY_CANID. Stores the flags indicating whether the corresponding PDU is buffered or not.
*/ 
#define CANIF_START_SEC_VAR_NOINIT_32BIT
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(CanIf_TxQueueFlagsUType, CANIF_VAR_NOINIT) CanIf_TxQueueFlags;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
  /* 0 */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/CHNL_9c2050fb] */

#define CANIF_STOP_SEC_VAR_NOINIT_32BIT
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
