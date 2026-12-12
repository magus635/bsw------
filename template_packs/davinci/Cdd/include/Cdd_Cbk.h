[!SELECT "as:modconf('Cdd')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Cdd_Cbk.h
 *            Module: Cdd
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with Cdd_AsrCddCfg5.jar)
 *********************************************************************************************************************/

#if !defined (CDD_CBK_H)
# define CDD_CBK_H

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
# include "ComStack_Types.h"
[!IF "node:exists(CddComStackContribution/CddJ1939RmContribution) and ((CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestIndication = 'true') or (CddComStackContribution/CddJ1939RmContribution/CddJ1939RmAckIndication = 'true') or (CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestTimeoutIndication = 'true'))"!][!//
# include "J1939Rm_Types.h"
[!ENDIF!][!//

/**********************************************************************************************************************
  GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/
# define CDD_START_SEC_CODE
# include "Cdd_MemMap.h"    /* PRQA S 5087 */       /* MD_MSR_MemMap */

[!IF "(node:exists(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerRxPdu) and (count(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerRxPdu/*) > 0)) or (node:exists(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerRxPdu) and (count(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerRxPdu/*) > 0))"!][!//
FUNC(void, CDD_CODE) Cdd_RxIndication(PduIdType RxPduId, P2CONST(PduInfoType, AUTOMATIC, CDD_APPL_DATA) PduInfoPtr);
[!ENDIF!][!//
[!IF "(node:exists(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerTxPdu) and (count(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerTxPdu/*) > 0)) or (node:exists(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerTxPdu) and (count(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerTxPdu/*) > 0))"!][!//
FUNC(void, CDD_CODE) Cdd_TxConfirmation(PduIdType TxPduId);
[!ENDIF!][!//

[!IF "node:exists(CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestIndication) and (CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestIndication = 'true')"!][!//
FUNC(void, CDD_CODE) Cdd_RequestIndication(uint8 node, NetworkHandleType channel, uint32 requestedPgn, P2CONST(J1939Rm_ExtIdInfoType, AUTOMATIC, CDD_APPL_DATA) extIdInfo, uint8 sourceAddress, uint8 destAddress, uint8 priority);
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddJ1939RmContribution/CddJ1939RmAckIndication) and (CddComStackContribution/CddJ1939RmContribution/CddJ1939RmAckIndication = 'true')"!][!//
FUNC(void, CDD_CODE) Cdd_AckIndication(uint8 node, NetworkHandleType channel, uint32 ackPgn, P2CONST(J1939Rm_ExtIdInfoType, AUTOMATIC, CDD_APPL_DATA) extIdInfo, J1939Rm_AckCode ackCode, uint8 ackAddress, uint8 sourceAddress, uint8 priority);
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestTimeoutIndication) and (CddComStackContribution/CddJ1939RmContribution/CddJ1939RmRequestTimeoutIndication = 'true')"!][!//
FUNC(void, CDD_CODE) Cdd_RequestTimeoutIndication(uint8 node, NetworkHandleType channel, uint32 requestedPgn, P2CONST(J1939Rm_ExtIdInfoType, AUTOMATIC, CDD_APPL_DATA) extIdInfo, uint8 destAddress);
[!ENDIF!][!//

# define CDD_STOP_SEC_CODE
# include "Cdd_MemMap.h"    /* PRQA S 5087 */       /* MD_MSR_MemMap */

#endif /* CDD_CBK_H */

/**********************************************************************************************************************
 *  END OF FILE: Cdd_Cbk.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
