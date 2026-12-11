[!SELECT "as:modconf('Sd')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Sd_Cfg.h
 *            Module: Sd
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SD_CFG_H)
# define SD_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SD_CFG_MAJOR_VERSION                    (17u)
# define SD_CFG_MINOR_VERSION                    (0u)

# define SD_VERSION_INFO_API                              [!IF "node:exists(SdGeneral/SdVersionInfoApi)"!][!IF "SdGeneral/SdVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_DEV_ERROR_REPORT                              [!IF "node:exists(SdGeneral/SdDevErrorDetect)"!][!IF "SdGeneral/SdDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SD_DEV_ERROR_DETECT                              [!IF "node:exists(SdGeneral/SdDevErrorDetect)"!][!IF "SdGeneral/SdDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SD_RUNTIME_ERROR_REPORT                          [!IF "node:exists(SdGeneral/SdRuntimeErrorReport)"!][!IF "SdGeneral/SdRuntimeErrorReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SD_SET_REM_ADDR_OF_CLIENT_RX_MULTICAST_SOCON     [!IF "node:exists(SdGeneral/SdSetRemAddrOfClientRxMulticastSoCon)"!][!IF "SdGeneral/SdSetRemAddrOfClientRxMulticastSoCon = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SD_RUNTIME_MEASUREMENT_SUPPORT                   [!IF "node:exists(SdGeneral/SdRuntimeMeasurementSupport)"!][!IF "SdGeneral/SdRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_MAIN_FUNCTION_CYCLE_TIME                      [!IF "node:exists(SdGeneral/SdMainFunctionCycleTime)"!](([!"SdGeneral/SdMainFunctionCycleTime"!]))[!ELSE!](0.005)[!ENDIF!]
# define SD_MAX_NR_OPTIONS_PER_MSG                        [!IF "node:exists(SdGeneral/SdMaxNrOptionsPerMsg)"!](([!"SdGeneral/SdMaxNrOptionsPerMsg"!]u))[!ELSE!](10u)[!ENDIF!]
# define SD_TX_BUFFER_SIZE                                [!IF "node:exists(SdGeneral/SdTxBufferSize)"!](([!"SdGeneral/SdTxBufferSize"!]u))[!ELSE!](1464u)[!ENDIF!]
# define SD_SAFE_BSW_CHECKS                               [!IF "node:exists(SdGeneral/SdSafeBswChecks)"!][!IF "SdGeneral/SdSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SD_SUBSCRIBE_EVENTGROUP_RETRY_ENABLE             [!IF "node:exists(SdGeneral/SdSubscribeEventgroupRetryEnable)"!][!IF "SdGeneral/SdSubscribeEventgroupRetryEnable = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_GET_AND_RESET_MEASUREMENT_DATA_API            [!IF "node:exists(SdGeneral/SdGetAndResetMeasurementDataApi)"!][!IF "SdGeneral/SdGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_FAST_SUBSCRIPTION_RECOVERY_AFTER_REBOOT       [!IF "node:exists(SdGeneral/SdFastSubscriptionRecoveryAfterReboot)"!][!IF "SdGeneral/SdFastSubscriptionRecoveryAfterReboot = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY       [!IF "node:exists(SdGeneral/SdGeneration/SdOutOfBoundsWriteProtectionStrategy)"!][!"SdGeneral/SdGeneration/SdOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SD_OUT_OF_BOUNDS_WRITE_SANITIZER                 [!IF "node:exists(SdGeneral/SdGeneration/SdOutOfBoundsWriteSanitizer)"!][!IF "SdGeneral/SdGeneration/SdOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_OUT_OF_BOUNDS_READ_SANITIZER                  [!IF "node:exists(SdGeneral/SdGeneration/SdOutOfBoundsReadSanitizer)"!][!IF "SdGeneral/SdGeneration/SdOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_REDUCE_CONSTANT_DATA2_DEFINE                  [!IF "node:exists(SdGeneral/SdGeneration/SdReduceConstantData2Define)"!][!IF "SdGeneral/SdGeneration/SdReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY         [!IF "node:exists(SdGeneral/SdGeneration/SdBoolDataInArrayOfStructStrategy)"!][!"SdGeneral/SdGeneration/SdBoolDataInArrayOfStructStrategy"!][!ELSE!]BOOLEAN[!ENDIF!]
# define SD_DEDUPLICATE_INDIRECTED_DATA                   [!IF "node:exists(SdGeneral/SdGeneration/SdDeduplicateIndirectedData)"!][!IF "SdGeneral/SdGeneration/SdDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_DATA_DEDUPLICATION_STRATEGY                   [!IF "node:exists(SdGeneral/SdGeneration/SdDataDeduplicationStrategy)"!][!"SdGeneral/SdGeneration/SdDataDeduplicationStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SD_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD        [!IF "node:exists(SdGeneral/SdGeneration/SdReduceBoolDataByNegationThreshold)"!](([!"SdGeneral/SdGeneration/SdReduceBoolDataByNegationThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SD_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(SdGeneral/SdGeneration/SdReduceBoolDataByNumericalComparisonThreshold)"!](([!"SdGeneral/SdGeneration/SdReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SD_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(SdGeneral/SdGeneration/SdReduceBoolDataByNumericalRelationThreshold)"!](([!"SdGeneral/SdGeneration/SdReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SD_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(SdGeneral/SdGeneration/SdReduceBoolDataByNumericalOperandStrategy)"!][!"SdGeneral/SdGeneration/SdReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SD_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD     [!IF "node:exists(SdGeneral/SdGeneration/SdReduceNumericalDataByOffsetThreshold)"!](([!"SdGeneral/SdGeneration/SdReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SD_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(SdGeneral/SdGeneration/SdReduceNumericalDataByArraySubtractionThreshold)"!](([!"SdGeneral/SdGeneration/SdReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SD_SHORT_SYMBOLS                                 [!IF "node:exists(SdGeneral/SdGeneration/SdShortSymbols)"!][!IF "SdGeneral/SdGeneration/SdShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_INTERFACES_FOR_DEACTIVATED_DATA               [!IF "node:exists(SdGeneral/SdGeneration/SdInterfacesForDeactivatedData)"!][!IF "SdGeneral/SdGeneration/SdInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_REFERRING_KEYS_IN_COMMENTS                    [!IF "node:exists(SdGeneral/SdGeneration/SdReferringKeysInComments)"!][!IF "SdGeneral/SdGeneration/SdReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_ENABLE_ADDITIONAL_RAM_DEBUG_DATA              [!IF "node:exists(SdGeneral/SdGeneration/SdEnableAdditionalRAMDebugData)"!][!IF "SdGeneral/SdGeneration/SdEnableAdditionalRAMDebugData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SD_NUM_OF_INSTANCE                               ([!"num:i(count(SdConfig/SdInstance/*))"!]u)
# define SD_NUM_OF_CAPABILITY_RECORD_MATCH_CALLOUT        ([!"num:i(count(SdConfig/SdCapabilityRecordMatchCallout/*))"!]u)
# define SD_NUM_OF_SERVICE_GROUP                          ([!"num:i(count(SdConfig/SdServiceGroup/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(SdConfig/SdServiceGroup)"!][!//
[!LOOP "SdConfig/SdServiceGroup/*"!][!//
[!IF "node:exists(SdServiceGroupHandleId)"!][!//
# define SdConf_SdServiceGroup_[!"@name"!] ([!"SdServiceGroupHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* SD_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Sd_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
