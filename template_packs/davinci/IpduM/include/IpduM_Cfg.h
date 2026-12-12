[!SELECT "as:modconf('IpduM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: IpduM_Cfg.h
 *            Module: IpduM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (IPDUM_CFG_H)
# define IPDUM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "Platform_Types.h"
# include "ComStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define IPDUM_CFG_MAJOR_VERSION                    (14u)
# define IPDUM_CFG_MINOR_VERSION                    (1u)

# define IPDUM_DEV_ERROR_DETECT                           [!IF "node:exists(IpduMGeneral/IpduMDevErrorDetect)"!][!IF "IpduMGeneral/IpduMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_DEV_ERROR_REPORT                           [!IF "node:exists(IpduMGeneral/IpduMDevErrorDetect)"!][!IF "IpduMGeneral/IpduMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_LITTLE_ENDIAN                              0
# define IPDUM_BIG_ENDIAN                                 1
# define IPDUM_HEADER_BYTE_ORDER                          [!IF "node:exists(IpduMGeneral/IpduMHeaderByteOrder)"!][!"IpduMGeneral/IpduMHeaderByteOrder"!][!ELSE!]IPDUM_BIG_ENDIAN[!ENDIF!]
# define IPDUM_VERSION_INFO_API                           [!IF "node:exists(IpduMGeneral/IpduMVersionInfoApi)"!][!IF "IpduMGeneral/IpduMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_CONTAINED_TX_PDU_PRIORITY_HANDLING         [!IF "node:exists(IpduMGeneral/IpduMContainedTxPduPriorityHandling)"!][!IF "IpduMGeneral/IpduMContainedTxPduPriorityHandling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_CONFIGURATION_TIME_BASE                    [!IF "node:exists(IpduMGeneral/IpduMConfigurationTimeBase)"!](([!"IpduMGeneral/IpduMConfigurationTimeBase"!]))[!ELSE!](0.01)[!ENDIF!]
# define IPDUM_RX_TIME_BASE                               [!IF "node:exists(IpduMGeneral/IpduMRxTimeBase)"!](([!"IpduMGeneral/IpduMRxTimeBase"!]))[!ELSE!](0.01)[!ENDIF!]
# define IPDUM_TX_TIME_BASE                               [!IF "node:exists(IpduMGeneral/IpduMTxTimeBase)"!](([!"IpduMGeneral/IpduMTxTimeBase"!]))[!ELSE!](0.01)[!ENDIF!]
# define IPDUM_META_DATA_SUPPORT                          [!IF "node:exists(IpduMGeneral/IpduMMetaDataSupport)"!][!IF "IpduMGeneral/IpduMMetaDataSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_STATIC_PART_EXISTS                         [!IF "node:exists(IpduMGeneral/IpduMStaticPartExists)"!][!IF "IpduMGeneral/IpduMStaticPartExists = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_SAFE_BSW_CHECKS                            [!IF "node:exists(IpduMGeneral/IpduMSafeBswChecks)"!][!IF "IpduMGeneral/IpduMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY    [!IF "node:exists(IpduMGeneration/IpduMOutOfBoundsWriteProtectionStrategy)"!][!"IpduMGeneration/IpduMOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define IPDUM_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(IpduMGeneration/IpduMOutOfBoundsWriteSanitizer)"!][!IF "IpduMGeneration/IpduMOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(IpduMGeneration/IpduMOutOfBoundsReadSanitizer)"!][!IF "IpduMGeneration/IpduMOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_REDUCE_CONSTANT_DATA2_DEFINE               [!IF "node:exists(IpduMGeneration/IpduMReduceConstantData2Define)"!][!IF "IpduMGeneration/IpduMReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY      [!IF "node:exists(IpduMGeneration/IpduMBoolDataInArrayOfStructStrategy)"!][!"IpduMGeneration/IpduMBoolDataInArrayOfStructStrategy"!][!ELSE!]BITMASKING[!ENDIF!]
# define IPDUM_DEDUPLICATE_INDIRECTED_DATA                [!IF "node:exists(IpduMGeneration/IpduMDeduplicateIndirectedData)"!][!IF "IpduMGeneration/IpduMDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_DATA_DEDUPLICATION_STRATEGY                [!IF "node:exists(IpduMGeneration/IpduMDataDeduplicationStrategy)"!][!"IpduMGeneration/IpduMDataDeduplicationStrategy"!][!ELSE!]WITH_CAST[!ENDIF!]
# define IPDUM_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD     [!IF "node:exists(IpduMGeneration/IpduMReduceBoolDataByNegationThreshold)"!](([!"IpduMGeneration/IpduMReduceBoolDataByNegationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define IPDUM_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(IpduMGeneration/IpduMReduceBoolDataByNumericalComparisonThreshold)"!](([!"IpduMGeneration/IpduMReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define IPDUM_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(IpduMGeneration/IpduMReduceBoolDataByNumericalRelationThreshold)"!](([!"IpduMGeneration/IpduMReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define IPDUM_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(IpduMGeneration/IpduMReduceBoolDataByNumericalOperandStrategy)"!][!"IpduMGeneration/IpduMReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]WITH_ANY_VALUE[!ENDIF!]
# define IPDUM_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD  [!IF "node:exists(IpduMGeneration/IpduMReduceNumericalDataByOffsetThreshold)"!](([!"IpduMGeneration/IpduMReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define IPDUM_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(IpduMGeneration/IpduMReduceNumericalDataByArraySubtractionThreshold)"!](([!"IpduMGeneration/IpduMReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define IPDUM_REDUCE_DATA_BY_STREAMING                   [!IF "node:exists(IpduMGeneration/IpduMReduceDataByStreaming)"!][!IF "IpduMGeneration/IpduMReduceDataByStreaming = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_SHORT_SYMBOLS                              [!IF "node:exists(IpduMGeneration/IpduMShortSymbols)"!][!IF "IpduMGeneration/IpduMShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_INTERFACES_FOR_DEACTIVATED_DATA            [!IF "node:exists(IpduMGeneration/IpduMInterfacesForDeactivatedData)"!][!IF "IpduMGeneration/IpduMInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_REFERRING_KEYS_IN_COMMENTS                 [!IF "node:exists(IpduMGeneration/IpduMReferringKeysInComments)"!][!IF "IpduMGeneration/IpduMReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPDUM_RX_DIRECT_COM_INVOCATION                   [!IF "node:exists(IpduMPublishedInformation/IpduMRxDirectComInvocation)"!][!IF "IpduMPublishedInformation/IpduMRxDirectComInvocation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPDUM_NUM_OF_CONTAINED_RX_PDU                    ([!"num:i(count(IpduMConfig/IpduMContainedRxPdu/*))"!]u)
# define IPDUM_NUM_OF_CONTAINED_TX_PDU                    ([!"num:i(count(IpduMConfig/IpduMContainedTxPdu/*))"!]u)
# define IPDUM_NUM_OF_CONTAINER_RX_PDU                    ([!"num:i(count(IpduMConfig/IpduMContainerRxPdu/*))"!]u)
# define IPDUM_NUM_OF_CONTAINER_TX_PDU                    ([!"num:i(count(IpduMConfig/IpduMContainerTxPdu/*))"!]u)
# define IPDUM_NUM_OF_RX_PATHWAY                          ([!"num:i(count(IpduMConfig/IpduMRxPathway/*))"!]u)
# define IPDUM_NUM_OF_TX_PATHWAY                          ([!"num:i(count(IpduMConfig/IpduMTxPathway/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(IpduMConfig/IpduMContainedRxPdu)"!][!//
[!LOOP "IpduMConfig/IpduMContainedRxPdu/*"!][!//
[!IF "node:exists(IpduMContainedPduHeaderId)"!][!//
# define IpduMConf_IpduMContainedRxPdu_[!"@name"!] ([!"IpduMContainedPduHeaderId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(IpduMConfig/IpduMContainedTxPdu)"!][!//
[!LOOP "IpduMConfig/IpduMContainedTxPdu/*"!][!//
[!IF "node:exists(IpduMContainedPduHeaderId)"!][!//
# define IpduMConf_IpduMContainedTxPdu_[!"@name"!] ([!"IpduMContainedPduHeaderId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(IpduMConfig/IpduMContainerRxPdu)"!][!//
[!LOOP "IpduMConfig/IpduMContainerRxPdu/*"!][!//
[!IF "node:exists(IpduMContainerRxHandleId)"!][!//
# define IpduMConf_IpduMContainerRxPdu_[!"@name"!] ([!"IpduMContainerRxHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(IpduMConfig/IpduMContainerTxPdu)"!][!//
[!LOOP "IpduMConfig/IpduMContainerTxPdu/*"!][!//
[!IF "node:exists(IpduMContainerTxHandleId)"!][!//
# define IpduMConf_IpduMContainerTxPdu_[!"@name"!] ([!"IpduMContainerTxHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* IPDUM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: IpduM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
