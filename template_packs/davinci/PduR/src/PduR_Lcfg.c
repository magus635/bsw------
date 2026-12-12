[!INCLUDE "../PduR_Common.m"!][!//
[!CALL "PduR_InitModel"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: PduR_Lcfg.c
 *   Generation Time: [!"$g_GenTime"!]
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
static FUNC(void, PDUR_CODE) PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!](void);
static FUNC(void, PDUR_CODE) PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!](void);

/* Upper Layer Interface API declarations */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[2] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]Transmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);
[!ENDIF!][!//
[!ENDLOOP!][!//

/* Communication Interface API declarations */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[8] = 'true'"!][!//
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]RxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);
[!IF "text:split($g_Ret, '|')[6] = 'true'"!][!//
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]TxConfirmation(PduIdType TxPduId);
[!ENDIF!][!//
[!ENDIF!][!//
[!ENDLOOP!][!//

/* Trigger Transmit API declarations */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[8] = 'true' and text:split($g_Ret, '|')[5] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]TriggerTransmit(PduIdType TxPduId, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info);
[!ENDIF!][!//
[!ENDLOOP!][!//

/* Transport Protocol API declarations */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[9] = 'true'"!][!//
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]StartOfReception(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, PduLengthType TpSduLength, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr);
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CopyRxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr);
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CopyTxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(RetryInfoType, AUTOMATIC, PDUR_APPL_DATA) retry, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) availableDataPtr);
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]RxIndication(PduIdType id, Std_ReturnType result);
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]TxConfirmation(PduIdType id, Std_ReturnType result);
[!ENDIF!][!//
[!ENDLOOP!][!//

/* Cancel Receive API declarations */

/* Change Parameter API declarations */

/* Cancel Transmit API declarations */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[2] = 'true' and text:split($g_Ret, '|')[7] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CancelTransmit(PduIdType id);
[!ENDIF!][!//
[!ENDLOOP!][!//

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
  { /*     0 */ PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!], PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!] }
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_MmRomType, PDUR_CONST) PduR_MmRom[[!"$g_MmRomCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    LoIf   LoTp   UpIf   UpTp   LoTpCancelReceiveFctPtr  LoIfCancelTransmitFctPtr  LoTpCancelTransmitFctPtr  LoTpChangeParameterFctPtr  UpTpCopyRxDataFctPtr  UpTpCopyTxDataFctPtr  UpIfRxIndicationFctPtr  UpIfTxConfirmationFctPtr  UpTpStartOfReceptionFctPtr  UpTpTpRxIndicationFctPtr  UpTpTpTxConfirmationFctPtr  LoIfTransmitFctPtr  LoTpTransmitFctPtr  UpIfTriggerTransmitFctPtr */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_MmRomRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!], [!"text:split(., '|')[3]"!], [!"text:split(., '|')[4]"!], [!"text:split(., '|')[5]"!], NULL_PTR, NULL_PTR, NULL_PTR, NULL_PTR, [!"text:split(., '|')[6]"!], [!"text:split(., '|')[7]"!], [!"text:split(., '|')[8]"!], [!"text:split(., '|')[9]"!], [!"text:split(., '|')[10]"!], [!"text:split(., '|')[11]"!], [!"text:split(., '|')[12]"!], [!"text:split(., '|')[13]"!], [!"text:split(., '|')[14]"!], [!"text:split(., '|')[15]"!] }[!IF "num:i($_i + 1) < num:i($g_MmRomCount)"!],[!ENDIF!]  /* [[!"text:split(., '|')[16]"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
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
CONST(PduR_RmDestRomType, PDUR_CONST) PduR_RmDestRom[[!"$g_RmDestCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    PduLengthHandlingStrategy  RmGDestRomIdx  RmSrcRomIdx  RoutingType */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RmDestRomRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!], [!"text:split(., '|')[3]"!]u, [!"text:split(., '|')[4]"!]u, [!"text:split(., '|')[5]"!] }[!IF "num:i($_i + 1) < num:i($g_RmDestCount)"!],[!ENDIF!]  /* [PduRDestPdu: [!"text:split(., '|')[6]"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RmGDestRomType, PDUR_CONST) PduR_RmGDestRom[[!"$g_RmGDestCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    DestHnd  Direction  MmRomIdx  PduLength  RmDestRomIdx  TxIf2UpIdx */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RmGDestRomRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!], [!"text:split(., '|')[3]"!], [!"text:split(., '|')[4]"!]u, [!"text:split(., '|')[5]"!]u, [!"text:split(., '|')[6]"!]u, [!"text:split(., '|')[7]"!]u }[!IF "num:i($_i + 1) < num:i($g_RmGDestCount)"!],[!ENDIF!]  /* [Global PduRDestPdu: [!"text:split(., '|')[8]"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RmSrcRomType, PDUR_CONST) PduR_RmSrcRom[[!"$g_RmSrcCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    Tp  [TriggerTransmitSupported] [TxConfirmationSupported] Direction  MmRomIdx  RmDestRomStartIdx  SrcHnd */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RmSrcRomRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!],[!IF "$g_RmSrcHasTriggerField = 'true'"!] [!"text:split(., '|')[3]"!],[!ENDIF!][!IF "$g_RmSrcHasTxConfField = 'true'"!] [!"text:split(., '|')[4]"!],[!ENDIF!] [!"text:split(., '|')[5]"!], [!"text:split(., '|')[6]"!]u, [!"text:split(., '|')[7]"!]u, [!"text:split(., '|')[8]"!] }[!IF "num:i($_i + 1) < num:i($g_RmSrcCount)"!],[!ENDIF!]  /* [PduRSrcPdu: [!"text:split(., '|')[9]"!]] */
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "num:i($g_RxTp2SrcCount) > 0"!][!//
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_RxTp2SrcType, PDUR_CONST) PduR_RxTp2Src[[!"$g_RxTp2SrcCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RmDestRomIdx */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_RxTp2SrcRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!]u }[!IF "num:i($_i + 1) < num:i($g_RxTp2SrcCount)"!],[!ENDIF!]
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
[!IF "$g_TxIf2UpMode = 'TABLE'"!][!//
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_TxIf2UpType, PDUR_CONST) PduR_TxIf2Up[[!"$g_TxIf2UpCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RmGDestRomIdx */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxIf2UpRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!]u }[!IF "num:i($_i + 1) < num:i($g_TxIf2UpCount)"!],[!ENDIF!]
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
[!IF "$g_TxTp2SrcMode = 'TABLE'"!][!//
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(PduR_TxTp2SrcType, PDUR_CONST) PduR_TxTp2Src[[!"$g_TxTp2SrcCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RmGDestRomIdx */
[!VAR "_i" = "num:i(0)"!][!//
[!LOOP "text:split($g_TxTp2SrcRows, '~')"!][!//
  { /* [!"$_i"!] */ [!"text:split(., '|')[2]"!]u }[!IF "num:i($_i + 1) < num:i($g_TxTp2SrcCount)"!],[!ENDIF!]
[!VAR "_i" = "num:i($_i + 1)"!][!//
[!ENDLOOP!][!//
};
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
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
static FUNC(void, PDUR_CODE) PduR_SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!](void)
{
  SchM_Enter_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!]();
}

static FUNC(void, PDUR_CODE) PduR_SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!](void)
{
  SchM_Exit_PduR_PDUR_EXCLUSIVE_AREA_[!"$g_AreaId"!]();
}

/* Upper Layer Interface APIs */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[2] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]Transmit(PduIdType id, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_UpTransmit(id, info);
}

[!ENDIF!][!//
[!ENDLOOP!][!//

/* Communication Interface APIs */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[8] = 'true'"!][!//
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]RxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoIfRxIndication(RxPduId, info);
}

[!IF "text:split($g_Ret, '|')[6] = 'true'"!][!//
FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]TxConfirmation(PduIdType TxPduId) /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoIfTxConfirmation(TxPduId);
}

[!ENDIF!][!//
[!ENDIF!][!//
[!ENDLOOP!][!//

/* Trigger Transmit APIs */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[8] = 'true' and text:split($g_Ret, '|')[5] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]TriggerTransmit(PduIdType TxPduId, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoIfTriggerTransmit(TxPduId, info);
}

[!ENDIF!][!//
[!ENDLOOP!][!//

/* Transport Protocol APIs */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[9] = 'true'"!][!//
FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]StartOfReception(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, PduLengthType TpSduLength, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpStartOfReception(id, info, TpSduLength, bufferSizePtr);
}

FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CopyRxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) bufferSizePtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpCopyRxData(id, info, bufferSizePtr);
}

FUNC(BufReq_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CopyTxData(PduIdType id, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA) info, P2VAR(RetryInfoType, AUTOMATIC, PDUR_APPL_DATA) retry, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA) availableDataPtr)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_LoTpCopyTxData(id, info, retry, availableDataPtr);
}

FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]RxIndication(PduIdType id, Std_ReturnType result)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoTpRxIndication(id, result);
}

FUNC(void, PDUR_CODE) PduR_[!"$_mn"!]TxConfirmation(PduIdType id, Std_ReturnType result)  /* VCA_PDUR_GLUE_FUNCTION */
{
  PduR_LoTpTxConfirmation(id, result);
}

[!ENDIF!][!//
[!ENDLOOP!][!//

/* Cancel Receive API */

/* Change Parameter API */

/* Cancel Transmit API */
[!LOOP "text:split($g_ModsEcucOrder, '~')"!][!//
[!VAR "_mn" = "."!][!//
[!CALL "PduR_MapGet", "mapStr" = "$g_ModMetaMap", "key" = "$_mn", "defaultVal" = "''"!][!//
[!IF "text:split($g_Ret, '|')[2] = 'true' and text:split($g_Ret, '|')[7] = 'true'"!][!//
FUNC(Std_ReturnType, PDUR_CODE) PduR_[!"$_mn"!]CancelTransmit(PduIdType id)  /* VCA_PDUR_GLUE_FUNCTION */
{
  return PduR_CancelTransmit(id);
}

[!ENDIF!][!//
[!ENDLOOP!][!//

#define PDUR_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "PduR_MemMap.h"

/**********************************************************************************************************************
 * END OF FILE: PduR_Lcfg.c
 *********************************************************************************************************************/
