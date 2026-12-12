[!SELECT "as:modconf('Cdd')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Cdd.h
 *            Module: Cdd
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with Cdd_AsrCddCfg5.jar)
 *********************************************************************************************************************/

#if !defined (CDD_H)
# define CDD_H

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
# include "ComStack_Types.h"

/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
# define CDD_LOWERLAYERCOMIF_TX                     [!IF "node:exists(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerTxPdu) and (count(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerTxPdu/*) > 0)"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CDD_LOWERLAYERCOMIF_CANCELTX               STD_OFF
# define CDD_LOWERLAYERCOMTP_TX                     STD_OFF
# define CDD_LOWERLAYERCOMTP_CANCELTX               STD_OFF
# define CDD_LOWERLAYERCOMTP_RX                     [!IF "node:exists(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerRxPdu) and (count(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerRxPdu/*) > 0)"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CDD_LOWERLAYERCOMTP_CANCELRX               STD_OFF
# define CDD_LOWERLAYERCOMTP_CHANGERX               STD_OFF

/* Symbolic Name Values */
[!IF "node:exists(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerRxPdu)"!][!//
[!LOOP "CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerRxPdu/*"!][!//
# define CddConf_CddComIfUpperLayerRxPdu_[!"@name"!] ([!"CddComIfHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerTxPdu)"!][!//
[!LOOP "CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerTxPdu/*"!][!//
# define CddConf_CddComIfUpperLayerTxPdu_[!"@name"!] ([!"CddComIfHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerRxPdu)"!][!//
[!LOOP "CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerRxPdu/*"!][!//
# define CddConf_CddPduRLowerLayerRxPdu_[!"@name"!] ([!"CddPduRLowerLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerTxPdu)"!][!//
[!LOOP "CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerTxPdu/*"!][!//
# define CddConf_CddPduRLowerLayerTxPdu_[!"@name"!] ([!"CddPduRLowerLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerRxPdu)"!][!//
[!LOOP "CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerRxPdu/*"!][!//
# define CddConf_CddPduRUpperLayerRxPdu_[!"@name"!] ([!"CddPduRUpperLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerTxPdu)"!][!//
[!LOOP "CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerTxPdu/*"!][!//
# define CddConf_CddPduRUpperLayerTxPdu_[!"@name"!] ([!"CddPduRUpperLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddSoAdUpperLayerContribution/CddSoAdUpperLayerRxPdu)"!][!//
[!LOOP "CddComStackContribution/CddSoAdUpperLayerContribution/CddSoAdUpperLayerRxPdu/*"!][!//
# define CddConf_CddSoAdUpperLayerRxPdu_[!"@name"!] ([!"CddSoAdUpperLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CddComStackContribution/CddSoAdUpperLayerContribution/CddSoAdUpperLayerTxPdu)"!][!//
[!LOOP "CddComStackContribution/CddSoAdUpperLayerContribution/CddSoAdUpperLayerTxPdu/*"!][!//
# define CddConf_CddSoAdUpperLayerTxPdu_[!"@name"!] ([!"CddSoAdUpperLayerHandleId"!]u)
[!ENDLOOP!][!//
[!ENDIF!][!//

/**********************************************************************************************************************
  GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/
# define CDD_START_SEC_CODE
# include "Cdd_MemMap.h"    /* PRQA S 5087 */       /* MD_MSR_MemMap */

# if (CDD_LOWERLAYERCOMIF_TX == STD_ON)
FUNC(Std_ReturnType, CDD_CODE) Cdd_Transmit(PduIdType TxPduId, P2CONST(PduInfoType, AUTOMATIC, CDD_APPL_DATA) PduInfoPtr);
# endif

# if (CDD_LOWERLAYERCOMIF_CANCELTX == STD_ON)
FUNC(Std_ReturnType, CDD_CODE) Cdd_CancelTransmit(PduIdType id);
# endif

# if (CDD_LOWERLAYERCOMTP_CANCELRX == STD_ON)
FUNC(Std_ReturnType, CDD_CODE) Cdd_CancelReceive(PduIdType id);
# endif

# if (CDD_LOWERLAYERCOMTP_CHANGERX == STD_ON)
FUNC(Std_ReturnType, CDD_CODE) Cdd_ChangeParameter(PduIdType id, TPParameterType parameter, uint16 value);
# endif

# define CDD_STOP_SEC_CODE
# include "Cdd_MemMap.h"    /* PRQA S 5087 */       /* MD_MSR_MemMap */

#endif /* CDD_H */

/**********************************************************************************************************************
 *  END OF FILE: Cdd.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
