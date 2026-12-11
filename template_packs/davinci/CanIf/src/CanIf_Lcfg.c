[!INCLUDE "CanIf_Common.m"!][!CALL "CanIf_InitModel"!][!//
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
 *   Generation Time: [!"$g_GenTime"!]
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

[!IF "$g_HasCanNm = 'true'"!][!//
 /*  CanNm Header Files  */ 
#include "CanNm_Cfg.h"
#include "CanNm_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasCanTp = 'true'"!][!//
 /*  CanTp Header Files  */ 
#include "CanTp_Cfg.h"
#include "CanTp_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasPduR = 'true'"!][!//
 /*  PduR Header Files  */ 
#include "PduR_Cfg.h"
#include "PduR_CanIf.h"
[!ENDIF!][!//
[!IF "$g_HasXcp = 'true'"!][!//
 /*  Xcp Header Files  */ 
#include "Xcp_Cfg.h"
#include "Xcp_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasJ1939Tp = 'true'"!][!//
 /*  J1939Tp Header Files  */ 
#include "J1939Tp_Cfg.h"
#include "J1939Tp_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasJ1939Nm = 'true'"!][!//
 /*  J1939Nm Header Files  */ 
#include "J1939Nm_Cfg.h"
#include "J1939Nm_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasCanTSyn = 'true'"!][!//
 /*  CanTSyn Header Files  */ 
#include "CanTSyn_Cfg.h"
#include "CanTSyn_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasCcp = 'true'"!][!//
 /*  Ccp Header Files  */ 
#include "Ccp_Cfg.h"
#include "Ccp_Cbk.h"
[!ENDIF!][!//
[!IF "$g_HasCanSM = 'true'"!][!//
 /*  CanSM Header Files  */ 
#include "CanSM_Cbk.h"
[!ENDIF!][!//

#define CANIF_START_SEC_APPL_CODE

#include "CanIf_MemMap.h" /* PRQA S 5087 */  /* MD_MSR_MemMap */

/**********************************************************************************************************************
  \var  Prototypes of callback functions
**********************************************************************************************************************/

/** 
  \brief  Tx confirmation functions.
*/
[!LOOP "text:split($g_CddTxProtos, '~')"!][!//
extern FUNC(void, CANIF_APPL_CODE) [!"."!](PduIdType CanTxPduId);
[!ENDLOOP!][!//



/** 
  \brief  Rx indication functions.
*/
[!LOOP "text:split($g_CddRxProtos, '~')"!][!//
extern FUNC(void, CANIF_APPL_CODE) [!"."!](PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, CANIF_APPL_VAR) PduInfoPtr);
[!ENDLOOP!][!//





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
CONST(CanIf_BusOffNotificationFctType, CANIF_CONST) CanIf_BusOffNotificationFctPtr = [!"$g_BusOffFct"!];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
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
CONST(CanIf_CanIfCtrlId2MappedTxBuffersConfigType, CANIF_CONST) CanIf_CanIfCtrlId2MappedTxBuffersConfig[[!"$g_CtrlCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    MappedTxBuffersConfigEndIdx  MappedTxBuffersConfigStartIdx  Referable Keys */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_Ctrl2MappedTxBufsList, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]u  /* [!"$_f4"!] */, [!"$_f3"!]u  /* [!"$_f4"!] */ }[!IF "num:i($_i + 1) < $g_CtrlCount"!],[!ENDIF!]  /* [[!"$_f4"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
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
CONST(CanIf_CtrlModeIndicationFctType, CANIF_CONST) CanIf_CtrlModeIndicationFctPtr = [!"$g_CtrlModeIndFct"!];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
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
CONST(CanIf_MailBoxConfigType, CANIF_CONST) CanIf_MailBoxConfig[[!"$g_EffMailBoxSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CtrlStatesIdx  PduIdFirst  PduIdLast  TxBufferCfg  TxBufferCfgIdx  TxBufferHandlingType  MailBoxType  Referable Keys */
[!IF "$g_MailBoxCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_MailBoxesSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
[!VAR "_f5" = "text:split($_rec, '|')[5]"!][!//
[!VAR "_f6" = "text:split($_rec, '|')[6]"!][!//
[!VAR "_f7" = "text:split($_rec, '|')[7]"!][!//
[!VAR "_f8" = "text:split($_rec, '|')[8]"!][!//
[!VAR "_f9" = "text:split($_rec, '|')[9]"!][!//
[!VAR "_f10" = "text:split($_rec, '|')[10]"!][!//
[!VAR "_f11" = "text:split($_rec, '|')[11]"!][!//
[!VAR "_f12" = "text:split($_rec, '|')[12]"!][!//
[!VAR "_f13" = "text:split($_rec, '|')[13]"!][!//
[!VAR "_f14" = "text:split($_rec, '|')[14]"!][!//
[!IF "$_f12 = 'TX'"!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]u  /* [!"$_f3"!] */, [!"$_f4"!]u  /* Unused, TxPduId 0 */, [!"$_f5"!]u  /* Unused, TxPduId [!"$_f13"!] */, [!"$_f6"!], [!IF "$_f7 = '255'"!]CANIF_NO_TXBUFFERCFGIDXOFMAILBOXCONFIG  /* unusedIndex[!"$_f14"!] */[!ELSE!][!"$_f7"!]u  /* [!"$_f8"!] */[!ENDIF!], [!"$_f9"!], [!"$_f10"!] }[!IF "num:i($_i + 1) < $g_MailBoxCount"!],[!ENDIF!]  /* [[!"$_f11"!]] */
[!ELSE!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]u  /* [!"$_f3"!] */, [!"$_f4"!]u  /* RxPduId */, [!"$_f5"!]u  /* RxPduId */, [!"$_f6"!], CANIF_NO_TXBUFFERCFGIDXOFMAILBOXCONFIG  /* unusedIndex[!"$_f14"!] */, [!"$_f9"!], [!"$_f10"!] }[!IF "num:i($_i + 1) < $g_MailBoxCount"!],[!ENDIF!]  /* [[!"$_f11]"!]] */
[!ENDIF!][!//
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ 0u, 0u, 0u, CANIF_NO_TXBUFFERCFGOFMAILBOXCONFIG, CANIF_NO_TXBUFFERCFGIDXOFMAILBOXCONFIG, CANIF_TXBUFFER_HANDLINGTYPE_NONE, CANIF_UnusedMailBox }
[!ENDIF!][!//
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
CONST(CanIf_MappedTxBuffersConfigType, CANIF_CONST) CanIf_MappedTxBuffersConfig[[!"$g_EffMappedTxBufSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    MailBoxConfigIdx  Referable Keys */
[!IF "$g_MappedTxBufCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_MappedTxBufsList, '~')"!][!//
[!VAR "_rec" = "."!][!//
  { /* [!"text:split($_rec, '|')[1]"!] */ [!"text:split($_rec, '|')[2]"!]u  /* [!"text:split($_rec, '|')[3]"!] */ }[!IF "num:i($_i + 1) < $g_MappedTxBufCount"!],[!ENDIF!]  /* [[!"text:split($_rec, '|')[4]"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ 0u }
[!ENDIF!][!//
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
CONST(CanIf_RxIndicationFctListType, CANIF_CONST) CanIf_RxIndicationFctList[[!"$g_RxIndFctCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RxIndicationFct  RxIndicationLayout  Referable Keys */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RxIndFctList, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
  { /* [!"$_f1"!] */ { (CanIf_SimpleRxIndicationFctType)[!"$_f2"!] }, [!"$_f3"!]  /* PRQA S 0313 */ /* MD_CanIf_Rule11.1 */ }[!IF "num:i($_i + 1) < $g_RxIndFctCount"!],[!ENDIF!]  /* [[!"$_f2"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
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
CONST(CanIf_RxPduConfigType, CANIF_CONST) CanIf_RxPduConfig[[!"$g_EffRxPduSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RxPduMask  RxPduCanId  UpperPduId  RxIndicationFctListIdx  RxPduDlc  Comment  Referable Keys */
[!IF "$g_RxPduCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RxPdusSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
[!VAR "_f5" = "text:split($_rec, '|')[5]"!][!//
[!VAR "_f6" = "text:split($_rec, '|')[6]"!][!//
[!VAR "_f7" = "text:split($_rec, '|')[7]"!][!//
[!VAR "_f8" = "text:split($_rec, '|')[8]"!][!//
[!VAR "_f9" = "text:split($_rec, '|')[9]"!][!//
[!VAR "_f10" = "text:split($_rec, '|')[10]"!][!//
[!VAR "_f11" = "text:split($_rec, '|')[11]"!][!//
[!IF "$_f9 = 'true'"!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]  /* Upper CAN ID of range: [!"$_f10"!] */, [!"$_f3"!]  /* Rx PDU: Lower CAN ID of range, [!"$_f10"!], CAN 2.0 or CAN FD */, [!"$_f4"!], [!"$_f5"!]u  /* [!"$_f6"!] */, [!"$_f7"!]u  /* [!IF "$_f8 = 'true'"!]DLC-Check is enabled[!ELSE!]DLC-Check is disabled[!ENDIF!] */ }[!IF "num:i($_i + 1) < $g_RxPduCount"!],[!ENDIF!]  /* [Rx PDU: [!"$_f10"!], Lower CAN ID of range: [!"$_f11"!]] */  /* [CanIfConf_CanIfRxPduCfg_[!"$_f10"!]] */
[!ELSE!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]  /* [!"$_f10"!] */, [!"$_f3"!]  /* Rx PDU: [!"$_f10"!], CAN 2.0 or CAN FD */, [!"$_f4"!], [!"$_f5"!]u  /* [!"$_f6"!] */, [!"$_f7"!]u  /* [!IF "$_f8 = 'true'"!]DLC-Check is enabled[!ELSE!]DLC-Check is disabled[!ENDIF!] */ }[!IF "num:i($_i + 1) < $g_RxPduCount"!],[!ENDIF!]  /* [Rx PDU: [!"$_f10"!], CAN ID: [!"$_f11"!]] */  /* [CanIfConf_CanIfRxPduCfg_[!"$_f10"!]] */
[!ENDIF!][!//
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ 0x00000000u, 0x0000u, 0u, 0u, 0u }
[!ENDIF!][!//
};
#define CANIF_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$g_TrcvHandling = 'true'"!][!//
/**********************************************************************************************************************
  CanIf_TrcvModeIndicationFctPtr
**********************************************************************************************************************/
#define CANIF_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanIf_TrcvModeIndicationFctType, CANIF_CONST) CanIf_TrcvModeIndicationFctPtr = [!"$g_TrcvModeIndFct"!];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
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
CONST(CanIf_TrcvToCtrlMapType, CANIF_CONST) CanIf_TrcvToCtrlMap[[!"$g_EffTrcvSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     TrcvToCtrlMap                      */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TrcvsSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
[!IF "$_f4 = '255'"!][!//
  /* [!"$_f1"!] */ 0xFFu[!IF "num:i($_i + 1) < $g_TrcvCount"!],[!ENDIF!]  /* Unused */
[!ELSE!][!//
  /* [!"$_f1"!] */ [!"$_f4"!]u[!IF "num:i($_i + 1) < $g_TrcvCount"!],[!ENDIF!]  /* ControllerId */
[!ENDIF!][!//
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANIF_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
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
CONST(CanIf_TxBufferPrioByCanIdConfigType, CANIF_CONST) CanIf_TxBufferPrioByCanIdConfig[[!"$g_EffPrioBufSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    BitPos2TxPduIdOffset  TxBufferPrioByCanIdBaseIdx  TxQueueFlagsEndIdx  TxQueueFlagsStartIdx  Referable Keys */
[!IF "$g_PrioBufCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxBufferConfigs, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
[!VAR "_f5" = "text:split($_rec, '|')[5]"!][!//
[!VAR "_f6" = "text:split($_rec, '|')[6]"!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!]u, [!"$_f3"!]u  /* [!"$_f6"!] */, [!"$_f4"!]u  /* [!"$_f6"!] */, [!"$_f5"!]u  /* [!"$_f6"!] */ }[!IF "num:i($_i + 1) < $g_PrioBufCount"!],[!ENDIF!]  /* [[!"$_f6"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ 0u, 0u, 1u, 0u }
[!ENDIF!][!//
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
CONST(CanIf_TxConfirmationFctType, CANIF_CONST) CanIf_TxConfirmationFctList[[!"$g_TxConfFctCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     TxConfirmationFctList                      Referable Keys */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxConfFctList, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!IF "$_f2 = 'NULL_PTR'"!][!//
  /* [!"$_f1"!] */ (CanIf_TxConfirmationFctType)NULL_PTR[!IF "num:i($_i + 1) < $g_TxConfFctCount"!],[!ENDIF!]  /* [NULL_PTR] */
[!ELSE!][!//
  /* [!"$_f1"!] */ [!"$_f2"!][!IF "num:i($_i + 1) < $g_TxConfFctCount"!],[!ENDIF!]  /* [[!"$_f2"!]] */
[!ENDIF!][!//
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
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
CONST(CanIf_TxPduConfigType, CANIF_CONST) CanIf_TxPduConfig[[!"$g_EffTxPduSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanId  UpperLayerTxPduId  IsTxPduTruncation  CtrlStatesIdx  MailBoxConfigIdx  TxConfirmationFctListIdx  TxPduLength  Comment  Referable Keys */
[!IF "$g_TxPduCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxPdusSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f2" = "text:split($_rec, '|')[2]"!][!//
[!VAR "_f3" = "text:split($_rec, '|')[3]"!][!//
[!VAR "_f4" = "text:split($_rec, '|')[4]"!][!//
[!VAR "_f5" = "text:split($_rec, '|')[5]"!][!//
[!VAR "_f6" = "text:split($_rec, '|')[6]"!][!//
[!VAR "_f7" = "text:split($_rec, '|')[7]"!][!//
[!VAR "_f8" = "text:split($_rec, '|')[8]"!][!//
[!VAR "_f9" = "text:split($_rec, '|')[9]"!][!//
[!VAR "_f10" = "text:split($_rec, '|')[10]"!][!//
[!VAR "_f11" = "text:split($_rec, '|')[11]"!][!//
[!VAR "_f13" = "text:split($_rec, '|')[13]"!][!//
  { /* [!"$_f1"!] */ [!"$_f2"!], [!"$_f3"!], [!"$_f4"!], [!"$_f5"!]u  /* [!"$_f6"!] */, [!"$_f7"!]u  /* [!"$_f8"!] */, [!"$_f9"!]u  /* [!"$_f10"!] */, [!"$_f11"!]u }[!IF "num:i($_i + 1) < $g_TxPduCount"!],[!ENDIF!]  /* [Tx PDU: [!"$_f13"!]] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/[!"$_f13"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ 0x0000u, 0u, TRUE, 0u, 0u, 0u, 0u }
[!ENDIF!][!//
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
CONST(CanIf_TxPduQueueIndexType, CANIF_CONST) CanIf_TxPduQueueIndex[[!"$g_EffTxPduSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    TxQueueIdx  Comment  Referable Keys */
[!IF "$g_TxPduCount > 0"!][!//
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxPdusSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!VAR "_f1" = "text:split($_rec, '|')[1]"!][!//
[!VAR "_f12" = "text:split($_rec, '|')[12]"!][!//
[!VAR "_f13" = "text:split($_rec, '|')[13]"!][!//
[!IF "$_f12 = '255'"!][!//
  { /* [!"$_f1"!] */ CANIF_NO_TXQUEUEIDXOFTXPDUQUEUEINDEX }[!IF "num:i($_i + 1) < $g_TxPduCount"!],[!ENDIF!]  /* [[!"$_f13"!]] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/[!"$_f13"!]] */
[!ELSE!][!//
  { /* [!"$_f1"!] */ [!"$_f12"!]u  /* /ActiveEcuC/CanIf/CanIfInitCfg/[!"$_f13"!] */ }[!IF "num:i($_i + 1) < $g_TxPduCount"!],[!ENDIF!]  /* [[!"$_f13"!], Basic-CAN Tx PDU with Tx buffer type PrioByCanId] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/[!"$_f13"!]] */
[!ENDIF!][!//
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
  { /* 0 */ CANIF_NO_TXQUEUEIDXOFTXPDUQUEUEINDEX }
[!ENDIF!][!//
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
[!LOOP "text:split($g_CtrlsSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
  /* [!"text:split($_rec, '|')[1]"!] */  /* [[!"text:split($_rec, '|')[5]"!]] */
[!ENDLOOP!][!//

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
[!IF "$g_PrioBufCount > 0"!][!//
[!LOOP "text:split($g_PrioBufsList, '~')"!][!//
[!VAR "_rec" = "."!][!//
  /* [!"text:split($_rec, '|')[1]"!] */  /* [[!"text:split($_rec, '|')[3]"!]] */
[!ENDLOOP!][!//
[!ENDIF!][!//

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
[!IF "$g_TxQueueCount > 0"!][!//
[!LOOP "text:split($g_TxPdusSorted, '~')"!][!//
[!VAR "_rec" = "."!][!//
[!IF "text:split($_rec, '|')[12] != '255'"!][!//
  /* [!"text:split($_rec, '|')[12]"!] */  /* [/ActiveEcuC/CanIf/CanIfInitCfg/[!"text:split($_rec, '|')[13]"!]] */
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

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
#define CANIF_START_SEC_VAR_NOINIT_[!"$g_TxQueueFlagsMemSec"!]
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(CanIf_TxQueueFlagsUType, CANIF_VAR_NOINIT) CanIf_TxQueueFlags;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!IF "$g_PrioBufCount > 0"!][!//
[!LOOP "text:split($g_PrioBufsList, '~')"!][!//
[!VAR "_rec" = "."!][!//
  /* [!"text:split($_rec, '|')[1]"!] */  /* [[!"text:split($_rec, '|')[3]"!]] */
[!ENDLOOP!][!//
[!ENDIF!][!//

#define CANIF_STOP_SEC_VAR_NOINIT_[!"$g_TxQueueFlagsMemSec"!]
/*lint -save -esym(961, 19.1) */
#include "CanIf_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
