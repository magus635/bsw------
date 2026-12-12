[!SELECT "as:modconf('DoIP')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: DoIP_Cfg.h
 *            Module: DoIP
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DOIP_CFG_H)
# define DOIP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DOIP_CFG_MAJOR_VERSION                    (17u)
# define DOIP_CFG_MINOR_VERSION                    (6u)

# define DOIP_USER_DATA_SIZE_ON_START_OF_RECEPTION        [!IF "node:exists(DoIPGeneral/DoIPUserDataSizeOnStartOfReception)"!](([!"DoIPGeneral/DoIPUserDataSizeOnStartOfReception"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_SUPPORT_SHUTDOWN                            [!IF "node:exists(DoIPGeneral/DoIPSupportShutdown)"!][!IF "DoIPGeneral/DoIPSupportShutdown = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_ENTITY_STATUS_MAX_BYTE_FIELD_USE            [!IF "node:exists(DoIPGeneral/DoIPEntityStatusMaxByteFieldUse)"!][!IF "DoIPGeneral/DoIPEntityStatusMaxByteFieldUse = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_SUPPORT_PDU_SIZE_ROUTING                    [!IF "node:exists(DoIPGeneral/DoIPSupportPduSizeRouting)"!][!IF "DoIPGeneral/DoIPSupportPduSizeRouting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_VERSION_INFO_API                            [!IF "node:exists(DoIPGeneral/DoIPVersionInfoApi)"!][!IF "DoIPGeneral/DoIPVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_USE_EID_AS_GID                              [!IF "node:exists(DoIPGeneral/DoIPUseEIDasGID)"!][!IF "DoIPGeneral/DoIPUseEIDasGID = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_VIN_GID_MASTER                              [!IF "node:exists(DoIPGeneral/DoIPVinGidMaster)"!][!IF "DoIPGeneral/DoIPVinGidMaster = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_SUPPORT_GRACEFUL_CLOSE                      [!IF "node:exists(DoIPGeneral/DoIPSupportGracefulClose)"!][!IF "DoIPGeneral/DoIPSupportGracefulClose = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DOIP_NODE_TYPE                                   [!IF "node:exists(DoIPGeneral/DoIPNodeType)"!][!"DoIPGeneral/DoIPNodeType"!][!ELSE!]DOIP_GATEWAY[!ENDIF!]
# define DOIP_PROTOCOL_VERSION                            [!IF "node:exists(DoIPGeneral/DoIPProtocolVersion)"!](([!"DoIPGeneral/DoIPProtocolVersion"!]u))[!ELSE!](3u)[!ENDIF!]
# define DOIP_PROTOCOL_VERSION_DEFAULT                    0xFFu
# define DOIP_INVERSE_PROTOCOL_VERSION_DEFAULT            0x00u
# define DOIP_MAX_REQUEST_BYTES                           [!IF "node:exists(DoIPGeneral/DoIPMaxRequestBytes)"!](([!"DoIPGeneral/DoIPMaxRequestBytes"!]u))[!ELSE!](4099u)[!ENDIF!]
# define DOIP_VERIFY_RX_PDU_MAX_DATA_LENGTH               [!IF "node:exists(DoIPGeneral/DoIPVerifyRxPduCallback/DoIPVerifyRxPduMaxDataLength)"!](([!"DoIPGeneral/DoIPVerifyRxPduCallback/DoIPVerifyRxPduMaxDataLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define DOIP_EID                                         [!IF "node:exists(DoIPConfigSet/DoIPEid)"!](([!"DoIPConfigSet/DoIPEid"!]u))[!ELSE!](1103823438081u)[!ENDIF!]
# define DOIP_GID                                         [!IF "node:exists(DoIPConfigSet/DoIPGid)"!](([!"DoIPConfigSet/DoIPGid"!]u))[!ELSE!](1103823438081u)[!ENDIF!]
# define DOIP_LOGICAL_ADDRESS                             [!IF "node:exists(DoIPConfigSet/DoIPLogicalAddress)"!](([!"DoIPConfigSet/DoIPLogicalAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define DOIP_DEVELOPMENT_ERROR_DETECT                    [!IF "node:exists(DoIPGeneral/DoIPDevelopmentErrorDetect)"!][!IF "DoIPGeneral/DoIPDevelopmentErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DOIP_DHCP_OPTION_VIN_USE                         [!IF "node:exists(DoIPGeneral/DoIPDhcpOptionVinUse)"!][!IF "DoIPGeneral/DoIPDhcpOptionVinUse = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_GID_INVALIDITY_PATTERN                      [!IF "node:exists(DoIPGeneral/DoIPGIDInvalidityPattern)"!](([!"DoIPGeneral/DoIPGIDInvalidityPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define DOIP_MAIN_FUNCTION_PERIOD                        [!IF "node:exists(DoIPGeneral/DoIPMainFunctionPeriod)"!](([!"DoIPGeneral/DoIPMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define DOIP_MAX_UDP_REQUEST_PER_MESSAGE                 [!IF "node:exists(DoIPGeneral/DoIPMaxUDPRequestPerMessage)"!](([!"DoIPGeneral/DoIPMaxUDPRequestPerMessage"!]u))[!ELSE!](1u)[!ENDIF!]
# define DOIP_GET_AND_RESET_MEASUREMENT_DATA_API          [!IF "node:exists(DoIPGeneral/DoIPGetAndResetMeasurementDataApi)"!][!IF "DoIPGeneral/DoIPGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_VIN_INVALIDITY_PATTERN                      [!IF "node:exists(DoIPGeneral/DoIPVinInvalidityPattern)"!](([!"DoIPGeneral/DoIPVinInvalidityPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define DOIP_SUPPORT_ENTITY_STATE                        [!IF "node:exists(DoIPGeneral/DoIPSupportEntityState)"!][!IF "DoIPGeneral/DoIPSupportEntityState = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_SUPPORT_VID_WITH_E_ID                       [!IF "node:exists(DoIPGeneral/DoIPSupportVidWithEId)"!][!IF "DoIPGeneral/DoIPSupportVidWithEId = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_TCP_TX_MGT_QUEUE_SIZE                       [!IF "node:exists(DoIPGeneral/DoIPTcpTxMgtQueueSize)"!](([!"DoIPGeneral/DoIPTcpTxMgtQueueSize"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_UDP_TX_MGT_LIST_SIZE                        [!IF "node:exists(DoIPGeneral/DoIPUdpTxMgtListSize)"!](([!"DoIPGeneral/DoIPUdpTxMgtListSize"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_SAFE_BSW_CHECKS                             [!IF "node:exists(DoIPGeneral/DoIPSafeBswChecks)"!][!IF "DoIPGeneral/DoIPSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DOIP_TCP_RX_MULTI_MESSAGE                        [!IF "node:exists(DoIPGeneral/DoIPTcpRxMultiMessage)"!][!IF "DoIPGeneral/DoIPTcpRxMultiMessage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_TCP_TX_MGT_QUEUE_PROCESS_LIMIT              [!IF "node:exists(DoIPGeneral/DoIPTcpTxMgtQueueProcessLimit)"!](([!"DoIPGeneral/DoIPTcpTxMgtQueueProcessLimit"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_DHCP_OPTION_VENDOR_ENT_NUM3210_USE          [!IF "node:exists(DoIPGeneral/DoIPDhcpOptionVendorEntNum3210Use)"!][!IF "DoIPGeneral/DoIPDhcpOptionVendorEntNum3210Use = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_OVERWRITE_LOGICAL_TARGET_ADDRESS_API        [!IF "node:exists(DoIPGeneral/DoIPOverwriteLogicalTargetAddressApi)"!][!IF "DoIPGeneral/DoIPOverwriteLogicalTargetAddressApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_IF_PAYLOAD_TYPE                             [!IF "node:exists(DoIPGeneral/DoIPIfPayloadType)"!](([!"DoIPGeneral/DoIPIfPayloadType"!]u))[!ELSE!](32769u)[!ENDIF!]
# define DOIP_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY     [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsWriteProtectionStrategy)"!][!"DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define DOIP_OUT_OF_BOUNDS_WRITE_SANITIZER               [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsWriteSanitizer)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_OUT_OF_BOUNDS_READ_SANITIZER                [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsReadSanitizer)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_REDUCE_CONSTANT_DATA2_DEFINE                [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceConstantData2Define)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY       [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPBoolDataInArrayOfStructStrategy)"!][!"DoIPGeneral/DoIPGeneration/DoIPBoolDataInArrayOfStructStrategy"!][!ELSE!]BITMASKING[!ENDIF!]
# define DOIP_DEDUPLICATE_INDIRECTED_DATA                 [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPDeduplicateIndirectedData)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DOIP_DATA_DEDUPLICATION_STRATEGY                 [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPDataDeduplicationStrategy)"!][!"DoIPGeneral/DoIPGeneration/DoIPDataDeduplicationStrategy"!][!ELSE!]DEDUPLICATE_CONST_DATA_WITH_CAST[!ENDIF!]
# define DOIP_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD      [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNegationThreshold)"!](([!"DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNegationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalComparisonThreshold)"!](([!"DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalRelationThreshold)"!](([!"DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalOperandStrategy)"!][!"DoIPGeneral/DoIPGeneration/DoIPReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]DEDUPLICATE_DATA_WITH_ANY_VALUE[!ENDIF!]
# define DOIP_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD   [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceNumericalDataByOffsetThreshold)"!](([!"DoIPGeneral/DoIPGeneration/DoIPReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReduceNumericalDataByArraySubtractionThreshold)"!](([!"DoIPGeneral/DoIPGeneration/DoIPReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define DOIP_SHORT_SYMBOLS                               [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPShortSymbols)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_INTERFACES_FOR_DEACTIVATED_DATA             [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPInterfacesForDeactivatedData)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_REFERRING_KEYS_IN_COMMENTS                  [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPReferringKeysInComments)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_ENABLE_ADDITIONAL_RAM_DEBUG_DATA            [!IF "node:exists(DoIPGeneral/DoIPGeneration/DoIPEnableAdditionalRAMDebugData)"!][!IF "DoIPGeneral/DoIPGeneration/DoIPEnableAdditionalRAMDebugData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DOIP_NUM_OF_INTERFACE                            ([!"num:i(count(DoIPConfigSet/DoIPInterface/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(DoIPConfigSet/DoIPInterface)"!][!//
[!LOOP "DoIPConfigSet/DoIPInterface/*"!][!//
[!IF "node:exists(DoIPInterfaceId)"!][!//
# define DoIPConf_DoIPInterface_[!"@name"!] ([!"DoIPInterfaceId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* DOIP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: DoIP_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
