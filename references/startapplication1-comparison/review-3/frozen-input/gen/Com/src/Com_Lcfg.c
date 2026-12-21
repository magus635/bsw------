/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Lcfg.c
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#define V_IL_ASRCOMCFG5_LCFG_SOURCE

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "Com.h"
#include "Com_Timer.h"
#include "Com_TxModeHdlr.h"
#include "Com_MainFunctions.h"
#include "Appl_Cbk.h"
#include "Com_Cbk.h"
#include "SchM_Com.h"

/**********************************************************************************************************************
  GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  Com_DeserializerInfo
**********************************************************************************************************************/
/**
  \var    Com_DeserializerInfo

  \brief  Contains all relevant information for the Deserializer Unit.

  \details
  ElementDescription


BitLengthConfigured bit size of the signal or group signal.


ConfiguredBitPositionConfigured bit position of the signal or group signal within the I-PDU (for BE to MSB, for LE to LSB).

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_DeserializerInfoType, COM_CONST) Com_DeserializerInfo[6] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 3u, 42u },
  { 16u, 23u },
  { 16u, 7u },
  { 4u, 2u },
  { 4u, 51u },
  { 8u, 63u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_IPduGroupInfo
**********************************************************************************************************************/
/**
  \var    Com_IPduGroupInfo

  \brief  Contains all I-Pdu Group relevant information

  \details
  ElementDescription


RxPduInfoIndEndIdxthe end index of the 0:n relation pointing to Com_RxPduInfoInd


RxPduInfoIndStartIdxthe start index of the 0:n relation pointing to Com_RxPduInfoInd


TxPduInfoIndEndIdxthe end index of the 0:n relation pointing to Com_TxPduInfoInd


TxPduInfoIndStartIdxthe start index of the 0:n relation pointing to Com_TxPduInfoInd

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_IPduGroupInfoType, COM_CONST) Com_IPduGroupInfo[2] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 4u, 0u, COM_NO_TXPDUINFOINDENDIDXOFIPDUGROUPINFO, COM_NO_TXPDUINFOINDSTARTIDXOFIPDUGROUPINFO },
  { COM_NO_RXPDUINFOINDENDIDXOFIPDUGROUPINFO, COM_NO_RXPDUINFOINDSTARTIDXOFIPDUGROUPINFO, 6u, 0u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_ISRThresholdInfo
**********************************************************************************************************************/
/**
  \var    Com_ISRThresholdInfo

  \details
  ElementDescription

ISRLockType

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_ISRThresholdInfoType, COM_CONST) Com_ISRThresholdInfo[4] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COM_RX_ISRLOCKTYPEOFISRTHRESHOLDINFO },
  { COM_TX_ISRLOCKTYPEOFISRTHRESHOLDINFO },
  { COM_RX_ISRLOCKTYPEOFISRTHRESHOLDINFO },
  { COM_TX_ISRLOCKTYPEOFISRTHRESHOLDINFO }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_Notifications
**********************************************************************************************************************/
/**
  \var    Com_Notifications

  \brief  Function Pointer of all configured notifications. This includes ErrorNotifications, InvalidNotifications, ConfirmationNotifications/IndicationNotifications and TimeoutNotifications.
*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(ComNotificationType, COM_CONST) Com_Notifications[4] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  ComCbkTout_MinIndicatedTorqWhl_0x107_VCU,
  ComCbkTout_MinIndicatedTorqWhl_0x185_VCU,
  ComCbkTout_MinIndicatedTorqWhl_0x131_VCU,
  ComCbkTout_MinIndicatedTorqWhl_0x123_VCU
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_Reporting
**********************************************************************************************************************/
/**
  \var    Com_Reporting

  \details
  ElementDescription


MultiIndirection2FuncPtrthe enum value of the according target of the 1:1 relation pointing to one of Com_Notifications,Com_TxIPduCallouts,Com_RxIPduCallouts


MultiIndirection2FuncPtrIdxthe index of the 1:1 relation pointing to one of Com_Notifications,Com_TxIPduCallouts,Com_RxIPduCallouts

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_ReportingType, COM_CONST) Com_Reporting[14] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COM_TXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_TXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_TXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_RXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_RXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 1u },
  { COM_RXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 2u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 2u },
  { COM_RXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u },
  { COM_NOTIFICATIONS_MULTIINDIRECTION2FUNCPTROFREPORTING, 3u },
  { COM_TXIPDUCALLOUTS_MULTIINDIRECTION2FUNCPTROFREPORTING, 0u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_ReportingRxTimeoutNotificationInd
**********************************************************************************************************************/
/**
  \var    Com_ReportingRxTimeoutNotificationInd

  \brief  the indexes of the 1:1 sorted relation pointing to Com_Reporting
*/

#define COM_START_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_ReportingRxTimeoutNotificationIndType, COM_CONST) Com_ReportingRxTimeoutNotificationInd[6] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  9u,
  10u,
  7u,
  12u,
  4u,
  5u
};
#define COM_STOP_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxAccessInfo
**********************************************************************************************************************/
/**
  \var    Com_RxAccessInfo

  \brief  Contains all signal layout information necessary for signal access within an I-PDU.

  \details
  ElementDescription


ApplTypeApplication data type.


DeserializerInfoIdxthe index of the 0:1 relation pointing to Com_DeserializerInfo


RxPduInfoIdxthe index of the 1:1 relation pointing to Com_RxPduInfo


RxTOutInfoIdxthe index of the 0:1 relation pointing to Com_RxTOutInfo


SignalLengthInByteThe length of the datatype of the Signal/GroupSignal in Byte


StartByteInPduPositionStart Byte position of the signal or group signal within the I-PDU.

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxAccessInfoType, COM_CONST) Com_RxAccessInfo[14] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 5u, 3u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 7u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 5u, 2u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 7u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 5u, 0u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 7u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 5u, 1u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 7u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 4u, 3u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 6u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 4u, 2u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 6u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 4u, 0u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 6u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 4u, 1u, COM_NO_RXTOUTINFOIDXOFRXACCESSINFO, 1u, 6u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 3u, 2u, 2u, 1u, 0u },
  { COM_UINT16_APPLTYPEOFRXACCESSINFO, 2u, 3u, 3u, 2u, 0u },
  { COM_UINT16_APPLTYPEOFRXACCESSINFO, 1u, 3u, 3u, 2u, 2u },
  { COM_UINT8_APPLTYPEOFRXACCESSINFO, 0u, 1u, 1u, 1u, 5u },
  { COM_UINT16_APPLTYPEOFRXACCESSINFO, 2u, 0u, 0u, 2u, 0u },
  { COM_UINT16_APPLTYPEOFRXACCESSINFO, 1u, 0u, 0u, 2u, 2u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxAccessInfoInd
**********************************************************************************************************************/
/**
  \var    Com_RxAccessInfoInd

  \brief  the indexes of the 1:1 sorted relation pointing to Com_RxAccessInfo
*/

#define COM_START_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxAccessInfoIndType, COM_CONST) Com_RxAccessInfoInd[14] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  2u,
  6u,
  12u,
  13u,
  3u,
  7u,
  11u,
  1u,
  5u,
  8u,
  0u,
  4u,
  9u,
  10u
};
#define COM_STOP_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxBufferInfo
**********************************************************************************************************************/
/**
  \var    Com_RxBufferInfo

  \brief  Contains all relevant information for Rx Sig Buffer.

  \details
  ElementDescription


RxSigBufferthe enum value of the according target of the 1:n relation pointing to one of Com_RxSigBufferUInt8,Com_RxSigBufferUInt16,Com_RxSigBufferUInt32,Com_RxSigBufferUInt64,Com_RxSigBufferSInt8,Com_RxSigBufferSInt16,Com_RxSigBufferSInt32,Com_RxSigBufferSInt64,Com_RxSigBufferFloat32,Com_RxSigBufferFloat64,Com_RxSigBufferArrayBased,Com_RxSigArrayAccessSigGrpBuffer


RxSigBufferStartIdxthe start index of the 1:n relation pointing to one of Com_RxSigBufferUInt8,Com_RxSigBufferUInt16,Com_RxSigBufferUInt32,Com_RxSigBufferUInt64,Com_RxSigBufferSInt8,Com_RxSigBufferSInt16,Com_RxSigBufferSInt32,Com_RxSigBufferSInt64,Com_RxSigBufferFloat32,Com_RxSigBufferFloat64,Com_RxSigBufferArrayBased,Com_RxSigArrayAccessSigGrpBuffer

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxBufferInfoType, COM_CONST) Com_RxBufferInfo[14] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 0u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 1u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 2u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 3u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 4u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 5u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 6u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 7u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 8u },
  { COM_RXSIGBUFFERUINT16_RXSIGBUFFEROFRXBUFFERINFO, 0u },
  { COM_RXSIGBUFFERUINT16_RXSIGBUFFEROFRXBUFFERINFO, 1u },
  { COM_RXSIGBUFFERUINT8_RXSIGBUFFEROFRXBUFFERINFO, 9u },
  { COM_RXSIGBUFFERUINT16_RXSIGBUFFEROFRXBUFFERINFO, 2u },
  { COM_RXSIGBUFFERUINT16_RXSIGBUFFEROFRXBUFFERINFO, 3u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxIPduCallouts
**********************************************************************************************************************/
/**
  \var    Com_RxIPduCallouts

  \brief  Function Pointer of all configured RxIPduCallouts. This includes RxIPduCallout.
*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(ComRxIPduCalloutType, COM_CONST) Com_RxIPduCallouts[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  IPDU_E2ECheckCallout
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxPduInfo
**********************************************************************************************************************/
/**
  \var    Com_RxPduInfo

  \brief  Contains all relevant common information for Rx I-PDUs.

  \details
  ElementDescription


ReportingRxIPduCalloutIdxthe index of the 0:1 relation pointing to Com_Reporting


RxDefPduBufferStartIdxthe start index of the 0:n relation pointing to Com_RxDefPduBuffer


RxSigInfoEndIdxthe end index of the 0:n relation pointing to Com_RxSigInfo


RxSigInfoStartIdxthe start index of the 0:n relation pointing to Com_RxSigInfo

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxPduInfoType, COM_CONST) Com_RxPduInfo[4] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 8u, 0u, 4u, 0u },
  { 6u, 8u, 7u, 4u },
  { 11u, 16u, 10u, 7u },
  { 3u, 24u, 14u, 10u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxSigBufferSubValuesUInt16
**********************************************************************************************************************/
/**
  \var    Com_RxSigBufferSubValuesUInt16

  \brief  Init and Timeout Substitution Values. (UINT16)
*/

#define COM_START_SEC_CONST_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxSigBufferSubValuesUInt16Type, COM_CONST) Com_RxSigBufferSubValuesUInt16[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  0x0000u
};
#define COM_STOP_SEC_CONST_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxSigBufferSubValuesUInt8
**********************************************************************************************************************/
/**
  \var    Com_RxSigBufferSubValuesUInt8

  \brief  Init and Timeout Substitution Values. (BOOLEAN, UINT8)
*/

#define COM_START_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxSigBufferSubValuesUInt8Type, COM_CONST) Com_RxSigBufferSubValuesUInt8[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  0x00u
};
#define COM_STOP_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxSigInfo
**********************************************************************************************************************/
/**
  \var    Com_RxSigInfo

  \brief  Contains all relevant information for Rx signals.

  \details
  ElementDescription


RxAccessInfoIdxthe index of the 1:1 relation pointing to Com_RxAccessInfo


RxTOutInfoIdxthe index of the 0:1 relation pointing to Com_RxTOutInfo


ValidDlcMinimum length of PDU required to completely receive the signal or signal group.

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxSigInfoType, COM_CONST) Com_RxSigInfo[14] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 2u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 8u },
  { 6u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 7u },
  { 12u, 0u, 2u },
  { 13u, 0u, 4u },
  { 3u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 8u },
  { 7u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 7u },
  { 11u, 1u, 6u },
  { 1u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 8u },
  { 5u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 7u },
  { 8u, 2u, 2u },
  { 0u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 8u },
  { 4u, COM_NO_RXTOUTINFOIDXOFRXSIGINFO, 7u },
  { 9u, 3u, 2u },
  { 10u, 3u, 4u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxTOutInfo
**********************************************************************************************************************/
/**
  \var    Com_RxTOutInfo

  \brief  Contains all relevant information for signal based and I-PDu based Rx deadline monitoring.

  \details
  ElementDescription


ReportingRxTimeoutNotificationIndEndIdxthe end index of the 0:n relation pointing to Com_ReportingRxTimeoutNotificationInd


ReportingRxTimeoutNotificationIndStartIdxthe start index of the 0:n relation pointing to Com_ReportingRxTimeoutNotificationInd

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_RxTOutInfoType, COM_CONST) Com_RxTOutInfo[4] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 2u, 0u },
  { 3u, 2u },
  { 4u, 3u },
  { 6u, 4u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_SerializerInfo
**********************************************************************************************************************/
/**
  \var    Com_SerializerInfo

  \brief  Contains all relevant information for the Serializer Unit.

  \details
  ElementDescription


BitLengthConfigured bit size of the signal or group signal.


ConfiguredBitPositionConfigured bit position of the signal or group signal within the I-PDU (for BE to MSB, for LE to LSB).

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_SerializerInfoType, COM_CONST) Com_SerializerInfo[37] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 8u, 63u },
  { 8u, 63u },
  { 8u, 63u },
  { 8u, 63u },
  { 14u, 39u },
  { 4u, 55u },
  { 16u, 23u },
  { 1u, 52u },
  { 3u, 5u },
  { 8u, 47u },
  { 8u, 7u },
  { 8u, 15u },
  { 8u, 23u },
  { 8u, 31u },
  { 8u, 39u },
  { 8u, 47u },
  { 8u, 55u },
  { 8u, 63u },
  { 8u, 23u },
  { 12u, 27u },
  { 12u, 23u },
  { 12u, 19u },
  { 4u, 11u },
  { 1u, 53u },
  { 1u, 0u },
  { 2u, 47u },
  { 8u, 15u },
  { 16u, 23u },
  { 8u, 7u },
  { 2u, 7u },
  { 8u, 31u },
  { 16u, 7u },
  { 3u, 45u },
  { 4u, 51u },
  { 4u, 51u },
  { 4u, 51u },
  { 4u, 51u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxBufferInfo
**********************************************************************************************************************/
/**
  \var    Com_TxBufferInfo

  \brief  Contains all relevant information for Tx I-PDU Buffer.

  \details
  ElementDescription


TxBufferEndIdxthe end index of the 1:n relation pointing to Com_TxBuffer


TxBufferStartIdxthe start index of the 1:n relation pointing to Com_TxBuffer


TxPduInitValueEndIdxthe end index of the 0:n relation pointing to Com_TxPduInitValue


TxPduInitValueStartIdxthe start index of the 0:n relation pointing to Com_TxPduInitValue

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxBufferInfoType, COM_CONST) Com_TxBufferInfo[43] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 8u, 0u, 8u, 0u },
  { 16u, 8u, 8u, 0u },
  { 24u, 16u, 8u, 0u },
  { 32u, 24u, 8u, 0u },
  { 40u, 32u, 8u, 0u },
  { 48u, 40u, 8u, 0u },
  { 32u, 31u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 16u, 15u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 24u, 23u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 40u, 39u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 14u, 12u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 15u, 14u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 20u, 18u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 23u, 22u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 17u, 16u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 22u, 21u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 1u, 0u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 2u, 1u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 3u, 2u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 4u, 3u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 5u, 4u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 6u, 5u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 7u, 6u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 8u, 7u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 35u, 34u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 29u, 27u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 28u, 26u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 44u, 42u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 42u, 41u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 23u, 22u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 17u, 16u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 30u, 29u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 34u, 33u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 12u, 10u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 33u, 32u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 17u, 16u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 36u, 35u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 10u, 8u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 30u, 29u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 31u, 30u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 15u, 14u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 23u, 22u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO },
  { 39u, 38u, COM_NO_TXPDUINITVALUEENDIDXOFTXBUFFERINFO, COM_NO_TXPDUINITVALUESTARTIDXOFTXBUFFERINFO }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxIPduCallouts
**********************************************************************************************************************/
/**
  \var    Com_TxIPduCallouts

  \brief  Function Pointer of all configured TxIPduCallouts. This includes TxIPduCallout, IPduTriggerTransmitCallout.
*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(ComTxIPduCalloutType, COM_CONST) Com_TxIPduCallouts[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  IPDU_E2EProtectCallout
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxModeFalse
**********************************************************************************************************************/
/**
  \var    Com_TxModeFalse

  \brief  Contains all relevant information for transmission mode false.

  \details
  ElementDescription


TimePeriodCycle time factor.

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxModeFalseType, COM_CONST) Com_TxModeFalse[3] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 10u },
  { 1u },
  { 100u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxModeTrue
**********************************************************************************************************************/
/**
  \var    Com_TxModeTrue

  \brief  Contains all relevant information for transmission mode true.

  \details
  ElementDescription


TimePeriodCycle time factor.

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxModeTrueType, COM_CONST) Com_TxModeTrue[3] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 10u },
  { 1u },
  { 100u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxPduInfo
**********************************************************************************************************************/
/**
  \var    Com_TxPduInfo

  \brief  Contains all relevant information for Tx I-PDUs.

  \details
  ElementDescription


ReportingTxIPduCalloutIdxthe index of the 0:1 relation pointing to Com_Reporting


TxModeTrueIdxthe index of the 1:1 relation pointing to Com_TxModeTrue

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxPduInfoType, COM_CONST) Com_TxPduInfo[6] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COM_NO_REPORTINGTXIPDUCALLOUTIDXOFTXPDUINFO, 2u },
  { 1u, 1u },
  { 13u, 0u },
  { 2u, 1u },
  { 0u, 0u },
  { COM_NO_REPORTINGTXIPDUCALLOUTIDXOFTXPDUINFO, 2u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxPduInitValue
**********************************************************************************************************************/
/**
  \var    Com_TxPduInitValue

  \brief  Initial values used for Tx I-PDU buffer initialization.
*/

#define COM_START_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxPduInitValueType, COM_CONST) Com_TxPduInitValue[8] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  0x00u,
  0x00u,
  0x00u,
  0x00u,
  0x00u,
  0x00u,
  0x00u,
  0x00u
};
#define COM_STOP_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxSigInfo
**********************************************************************************************************************/
/**
  \var    Com_TxSigInfo

  \brief  Contains all relevant information for Tx signals signals.

  \details
  ElementDescription


ByteLengthByte length of the signal or group signal (BitSize in Byte).


StartByteInPduPositionStart Byte position of the signal or group signal within the I-PDU.


TxPduInfoIdxthe index of the 1:1 relation pointing to Com_TxPduInfo

*/

#define COM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(Com_TxSigInfoType, COM_CONST) Com_TxSigInfo[37] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { 1u, 7u, 3u },
  { 1u, 7u, 1u },
  { 1u, 7u, 2u },
  { 1u, 7u, 4u },
  { 2u, 4u, 1u },
  { 1u, 6u, 1u },
  { 2u, 2u, 2u },
  { 1u, 6u, 2u },
  { 1u, 0u, 2u },
  { 1u, 5u, 2u },
  { 1u, 0u, 0u },
  { 1u, 1u, 0u },
  { 1u, 2u, 0u },
  { 1u, 3u, 0u },
  { 1u, 4u, 0u },
  { 1u, 5u, 0u },
  { 1u, 6u, 0u },
  { 1u, 7u, 0u },
  { 1u, 2u, 4u },
  { 2u, 3u, 3u },
  { 2u, 2u, 3u },
  { 2u, 2u, 5u },
  { 1u, 1u, 5u },
  { 1u, 6u, 2u },
  { 1u, 0u, 2u },
  { 1u, 5u, 3u },
  { 1u, 1u, 4u },
  { 2u, 2u, 1u },
  { 1u, 0u, 4u },
  { 1u, 0u, 2u },
  { 1u, 3u, 4u },
  { 2u, 0u, 1u },
  { 1u, 5u, 3u },
  { 1u, 6u, 3u },
  { 1u, 6u, 1u },
  { 1u, 6u, 2u },
  { 1u, 6u, 4u }
};
#define COM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_ActiveOfRxPduInfo
**********************************************************************************************************************/
/**
  \var    Com_ActiveOfRxPduInfo

  \brief  Rx I-PDU based state (started/stopped) of the corresponding I-PDU-Group.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_ActiveOfRxPduInfoType, COM_VAR_NO_INIT) Com_ActiveOfRxPduInfo[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_ActiveOfTxPduInfo
**********************************************************************************************************************/
/**
  \var    Com_ActiveOfTxPduInfo

  \brief  Tx I-PDU based state (started/stopped) of the corresponding I-PDU-Group.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_ActiveOfTxPduInfoType, COM_VAR_NO_INIT) Com_ActiveOfTxPduInfo[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_CurrentTxMode
**********************************************************************************************************************/
/**
  \var    Com_CurrentTxMode

  \brief  Current transmission mode state of all Tx I-PDUs.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_CurrentTxModeType, COM_VAR_NO_INIT) Com_CurrentTxMode[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_CycleTimeCnt
**********************************************************************************************************************/
/**
  \var    Com_CycleTimeCnt

  \brief  Current counter value of cyclic transmission.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_CycleTimeCntType, COM_VAR_NO_INIT) Com_CycleTimeCnt[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_CyclicSendRequest
**********************************************************************************************************************/
/**
  \var    Com_CyclicSendRequest

  \brief  Cyclic send request flag used to indicate cyclic transmission mode for all Tx I-PDU.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_CyclicSendRequestType, COM_VAR_NO_INIT) Com_CyclicSendRequest[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_HandleRxPduDeferred
**********************************************************************************************************************/
/**
  \var    Com_HandleRxPduDeferred

  \brief  Array indicating received Rx I-PDUs to be processed deferred within the next call of Com_MainfunctionRx().
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_HandleRxPduDeferredType, COM_VAR_NO_INIT) Com_HandleRxPduDeferred[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_Initialized
**********************************************************************************************************************/
/**
  \var    Com_Initialized

  \brief  Initialization state of Com. TRUE, if Com_Init() has been called, else FALSE.
*/

#define COM_START_SEC_VAR_CLEARED_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_InitializedType, COM_VAR_CLEARED) Com_Initialized;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_CLEARED_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxDefPduBuffer
**********************************************************************************************************************/
/**
  \var    Com_RxDefPduBuffer

  \brief  Rx I-PDU buffer for deferred signal processing.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_RxDefPduBufferType, COM_VAR_NO_INIT) Com_RxDefPduBuffer[32];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxPduDmState
**********************************************************************************************************************/
/**
  \var    Com_RxPduDmState

  \brief  Rx I-PDU based deadline monitoring state (started/stopped) of the corresponding I-PDU-Group.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_RxPduDmStateType, COM_VAR_NO_INIT) Com_RxPduDmState[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxSigBufferUInt16
**********************************************************************************************************************/
/**
  \var    Com_RxSigBufferUInt16

  \brief  Rx Signal and Group Signal Buffer. (UINT16)
*/

#define COM_START_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_RxSigBufferUInt16Type, COM_VAR_NO_INIT) Com_RxSigBufferUInt16[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_RxSigBufferUInt8
**********************************************************************************************************************/
/**
  \var    Com_RxSigBufferUInt8

  \brief  Rx Signal and Group Signal Buffer. (BOOLEAN, UINT8)
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_RxSigBufferUInt8Type, COM_VAR_NO_INIT) Com_RxSigBufferUInt8[10];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_StateOfIPduGroupInfo
**********************************************************************************************************************/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_StateOfIPduGroupInfoType, COM_VAR_NO_INIT) Com_StateOfIPduGroupInfo[2];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_ThresholdCounter
**********************************************************************************************************************/

#define COM_START_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_ThresholdCounterType, COM_VAR_NO_INIT) Com_ThresholdCounter[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TimerCounterValue
**********************************************************************************************************************/

#define COM_START_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TimerCounterValueType, COM_VAR_NO_INIT) Com_TimerCounterValue[4];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TmpRxSigBufferUInt16
**********************************************************************************************************************/
/**
  \var    Com_TmpRxSigBufferUInt16

  \brief  Temporary Rx Signal Buffer. (UINT16)
*/

#define COM_START_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TmpRxSigBufferUInt16Type, COM_VAR_NO_INIT) Com_TmpRxSigBufferUInt16[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TmpRxSigBufferUInt8
**********************************************************************************************************************/
/**
  \var    Com_TmpRxSigBufferUInt8

  \brief  Temporary Rx Signal Buffer. (BOOLEAN, UINT8)
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TmpRxSigBufferUInt8Type, COM_VAR_NO_INIT) Com_TmpRxSigBufferUInt8[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TransmitRequest
**********************************************************************************************************************/
/**
  \var    Com_TransmitRequest

  \brief  Transmit request flag used for decoupled Tx I-PDU tranmission.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TransmitRequestType, COM_VAR_NO_INIT) Com_TransmitRequest[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxBuffer
**********************************************************************************************************************/
/**
  \var    Com_TxBuffer

  \brief  Shared uint8 buffer for Tx I-PDUs and ComSignalGroup shadow buffer.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TxBufferType, COM_VAR_NO_INIT) Com_TxBuffer[48];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  Com_TxSduLength
**********************************************************************************************************************/
/**
  \var    Com_TxSduLength

  \brief  This var Array contains the Com Ipdu Length.
*/

#define COM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(Com_TxSduLengthType, COM_VAR_NO_INIT) Com_TxSduLength[6];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "Com_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */


/**********************************************************************************************************************
 *  CONFIGURATION POINTER
 **********************************************************************************************************************/
#if(COM_USE_INIT_POINTER == STD_ON)
# define COM_START_SEC_VAR_CLEARED_UNSPECIFIED
# include "Com_MemMap.h"
P2CONST(Com_ConfigType, COM_VAR_CLEARED, COM_PBCFG) Com_ConfigDataPtr = NULL_PTR;       /* PRQA S 1504 */ /* MD_MSR_Rule8.7 */
# define COM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# include "Com_MemMap.h"
#endif

/**********************************************************************************************************************
 *  DUMMY CACHE
 **********************************************************************************************************************/
#define COM_START_SEC_VAR_CLEARED_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "Com_MemMap.h"

ComCacheType dummyCache = {NULL_PTR, 0u, 0u, 0u, FALSE};

#define COM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "Com_MemMap.h"

/**********************************************************************************************************************
  END OF FILE: Com_Lcfg.c
**********************************************************************************************************************/
