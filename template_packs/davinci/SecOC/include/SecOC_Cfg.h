[!SELECT "as:modconf('SecOC')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: SecOC_Cfg.h
 *            Module: SecOC
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SECOC_LOCAL_INLINE)
# define SECOC_LOCAL_INLINE

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "SecOC_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SECOC_CFG_MAJOR_VERSION                    (18u)
# define SECOC_CFG_MINOR_VERSION                    (3u)

# define SECOC_VERSION_INFO_API                           [!IF "node:exists(SecOCGeneral/SecOCVersionInfoApi)"!][!IF "SecOCGeneral/SecOCVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_DEV_ERROR_DETECT                           [!IF "node:exists(SecOCGeneral/SecOCDevErrorDetect)"!][!IF "SecOCGeneral/SecOCDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SECOC_DEV_ERROR_REPORT                           [!IF "node:exists(SecOCGeneral/SecOCDevErrorDetect)"!][!IF "SecOCGeneral/SecOCDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SECOC_NONE                                       0
# define SECOC_CFUNC                                      1
# define SECOC_RTE                                        2
# define SECOC_TRUNC_FRESHNESS_SIZE_RXPDUS                8
# define SECOC_TRUNC_FRESHNESS_SIZE_TXPDUS                8
# define SECOC_FRESHNESS_SIZE_RXPDUS                      8
# define SECOC_FRESHNESS_SIZE_TXPDUS                      8
# define SECOC_DEFAULT_AUTHENTICATION_INFORMATION_PATTERN [!IF "node:exists(SecOCGeneral/SecOCDefaultAuthenticationInformationPattern)"!](([!"SecOCGeneral/SecOCDefaultAuthenticationInformationPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define SECOC_ENABLE_FORCED_PASS_OVERRIDE                [!IF "node:exists(SecOCGeneral/SecOCEnableForcedPassOverride)"!][!IF "SecOCGeneral/SecOCEnableForcedPassOverride = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_IGNORE_VERIFICATION_RESULT                 [!IF "node:exists(SecOCGeneral/SecOcIgnoreVerificationResult)"!][!IF "SecOCGeneral/SecOcIgnoreVerificationResult = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_QUERY_FRESHNESS_VALUE                      [!IF "node:exists(SecOCGeneral/SecOCQueryFreshnessValue)"!][!"SecOCGeneral/SecOCQueryFreshnessValue"!][!ELSE!]CFUNC[!ENDIF!]
# define SECOC_MAX_MESSAGE_LINKER_SIZE_OF_RX_PDUS         [!IF "node:exists(SecOCGeneral/SecOCMaxMessageLinkerSizeOfRxPdus)"!](([!"SecOCGeneral/SecOCMaxMessageLinkerSizeOfRxPdus"!]u))[!ELSE!](0u)[!ENDIF!]
# define SECOC_SAFE_BSW_CHECKS                            [!IF "node:exists(SecOCGeneral/SecOCSafeBswChecks)"!][!IF "SecOCGeneral/SecOCSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_PROPAGATE_ONLY_FINAL_VERIFICATION_STATUS   [!IF "node:exists(SecOCGeneral/SecOCPropagateOnlyFinalVerificationStatus)"!][!IF "SecOCGeneral/SecOCPropagateOnlyFinalVerificationStatus = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_ENABLE_DEVELOPMENT_MODE                    [!IF "node:exists(SecOCGeneral/SecOCEnableDevelopmentMode)"!][!IF "SecOCGeneral/SecOCEnableDevelopmentMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_USE_GET_RX_FRESHNESS                       [!IF "node:exists(SecOCGeneral/SecOCUseGetRxFreshness)"!][!IF "SecOCGeneral/SecOCUseGetRxFreshness = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_USE_GET_RX_FRESHNESS_AUTH_DATA             [!IF "node:exists(SecOCGeneral/SecOCUseGetRxFreshnessAuthData)"!][!IF "SecOCGeneral/SecOCUseGetRxFreshnessAuthData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_USE_GET_TX_FRESHNESS                       [!IF "node:exists(SecOCGeneral/SecOCUseGetTxFreshness)"!][!IF "SecOCGeneral/SecOCUseGetTxFreshness = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_USE_GET_TX_FRESHNESS_TRUNC_DATA            [!IF "node:exists(SecOCGeneral/SecOCUseGetTxFreshnessTruncData)"!][!IF "SecOCGeneral/SecOCUseGetTxFreshnessTruncData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_USE_S_PDU_TX_CONFIRMATION                  [!IF "node:exists(SecOCGeneral/SecOCUseSPduTxConfirmation)"!][!IF "SecOCGeneral/SecOCUseSPduTxConfirmation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_ENABLE_CUSTOM_AUTHENTICATION_API           [!IF "node:exists(SecOCGeneral/SecOCEnableCustomAuthenticationAPI)"!][!IF "SecOCGeneral/SecOCEnableCustomAuthenticationAPI = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_CAN_FD_PADDING                             [!IF "node:exists(SecOCGeneral/SecOCCanFdPadding)"!][!IF "SecOCGeneral/SecOCCanFdPadding = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_RETRY_FAILED_TRANSMIT_REQUEST              [!IF "node:exists(SecOCGeneral/SecOCRetryFailedTransmitRequest)"!][!IF "SecOCGeneral/SecOCRetryFailedTransmitRequest = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SECOC_USE_MSB_ALIGNED_TRUNCATED_FRESHNESS_VALUE_IN_FV_M [!IF "node:exists(SecOCGeneral/SecOCUseMSBAlignedTruncatedFreshnessValueInFvM)"!][!IF "SecOCGeneral/SecOCUseMSBAlignedTruncatedFreshnessValueInFvM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY    [!IF "node:exists(SecOCGeneration/SecOCOutOfBoundsWriteProtectionStrategy)"!][!"SecOCGeneration/SecOCOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SECOC_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(SecOCGeneration/SecOCOutOfBoundsWriteSanitizer)"!][!IF "SecOCGeneration/SecOCOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(SecOCGeneration/SecOCOutOfBoundsReadSanitizer)"!][!IF "SecOCGeneration/SecOCOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_SHORT_SYMBOLS                              [!IF "node:exists(SecOCGeneration/SecOCShortSymbols)"!][!IF "SecOCGeneration/SecOCShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_INTERFACES_FOR_DEACTIVATED_DATA            [!IF "node:exists(SecOCGeneration/SecOCInterfacesForDeactivatedData)"!][!IF "SecOCGeneration/SecOCInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_REFERRING_KEYS_IN_COMMENTS                 [!IF "node:exists(SecOCGeneration/SecOCReferringKeysInComments)"!][!IF "SecOCGeneration/SecOCReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_REDUCE_CONSTANT_DATA2_DEFINE               [!IF "node:exists(SecOCGeneration/SecOCReduceConstantData2Define)"!][!IF "SecOCGeneration/SecOCReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SECOC_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY      [!IF "node:exists(SecOCGeneration/SecOCBoolDataInArrayOfStructStrategy)"!][!"SecOCGeneration/SecOCBoolDataInArrayOfStructStrategy"!][!ELSE!]BOOLEAN[!ENDIF!]
# define SECOC_DEDUPLICATE_INDIRECTED_DATA                [!IF "node:exists(SecOCGeneration/SecOCDeduplicateIndirectedData)"!][!IF "SecOCGeneration/SecOCDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SECOC_DATA_DEDUPLICATION_STRATEGY                [!IF "node:exists(SecOCGeneration/SecOCDataDeduplicationStrategy)"!][!"SecOCGeneration/SecOCDataDeduplicationStrategy"!][!ELSE!]WITH_CAST[!ENDIF!]
# define SECOC_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD     [!IF "node:exists(SecOCGeneration/SecOCReduceBoolDataByNegationThreshold)"!](([!"SecOCGeneration/SecOCReduceBoolDataByNegationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define SECOC_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(SecOCGeneration/SecOCReduceBoolDataByNumericalComparisonThreshold)"!](([!"SecOCGeneration/SecOCReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define SECOC_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(SecOCGeneration/SecOCReduceBoolDataByNumericalRelationThreshold)"!](([!"SecOCGeneration/SecOCReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define SECOC_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(SecOCGeneration/SecOCReduceBoolDataByNumericalOperandStrategy)"!][!"SecOCGeneration/SecOCReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]WITH_ANY_VALUE[!ENDIF!]
# define SECOC_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD  [!IF "node:exists(SecOCGeneration/SecOCReduceNumericalDataByOffsetThreshold)"!](([!"SecOCGeneration/SecOCReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define SECOC_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(SecOCGeneration/SecOCReduceNumericalDataByArraySubtractionThreshold)"!](([!"SecOCGeneration/SecOCReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define SECOC_REDUCE_DATA_BY_STREAMING                   [!IF "node:exists(SecOCGeneration/SecOCReduceDataByStreaming)"!][!IF "SecOCGeneration/SecOCReduceDataByStreaming = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SECOC_BUFFER_LENGTH                              [!IF "node:exists(SecOCSameBufferPduCollection/SecOCBufferLength)"!](([!"SecOCSameBufferPduCollection/SecOCBufferLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define SECOC_NUM_OF_RX_PDU_PROCESSING                   ([!"num:i(count(SecOCRxPduProcessing/*))"!]u)
# define SECOC_NUM_OF_TX_PDU_PROCESSING                   ([!"num:i(count(SecOCTxPduProcessing/*))"!]u)
# define SECOC_NUM_OF_MAIN_FUNCTION_RX                    ([!"num:i(count(SecOCMainFunctionRx/*))"!]u)
# define SECOC_NUM_OF_MAIN_FUNCTION_TX                    ([!"num:i(count(SecOCMainFunctionTx/*))"!]u)
# define SECOC_NUM_OF_FV_M_MODULE                         ([!"num:i(count(SecOCFvMModule/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(SecOCRxPduProcessing)"!][!//
[!LOOP "SecOCRxPduProcessing/*"!][!//
[!IF "node:exists(SecOCDataId)"!][!//
# define SecOCConf_SecOCRxPduProcessing_[!"@name"!] ([!"SecOCDataId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SecOCTxPduProcessing)"!][!//
[!LOOP "SecOCTxPduProcessing/*"!][!//
[!IF "node:exists(SecOCDataId)"!][!//
# define SecOCConf_SecOCTxPduProcessing_[!"@name"!] ([!"SecOCDataId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SecOCMainFunctionRx)"!][!//
[!LOOP "SecOCMainFunctionRx/*"!][!//
[!IF "node:exists(SecOCMainFunctionRxHandleId)"!][!//
# define SecOCConf_SecOCMainFunctionRx_[!"@name"!] ([!"SecOCMainFunctionRxHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SecOCMainFunctionTx)"!][!//
[!LOOP "SecOCMainFunctionTx/*"!][!//
[!IF "node:exists(SecOCMainFunctionTxHandleId)"!][!//
# define SecOCConf_SecOCMainFunctionTx_[!"@name"!] ([!"SecOCMainFunctionTxHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* SECOC_LOCAL_INLINE */

/**********************************************************************************************************************
 *  END OF FILE: SecOC_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
