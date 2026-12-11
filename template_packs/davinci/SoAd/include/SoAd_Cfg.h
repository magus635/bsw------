[!SELECT "as:modconf('SoAd')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: SoAd_Cfg.h
 *            Module: SoAd
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SOAD_CFG_H)
# define SOAD_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SOAD_CFG_MAJOR_VERSION                    (23u)
# define SOAD_CFG_MINOR_VERSION                    (4u)

# define SOAD_VERSION_INFO_API                            [!IF "node:exists(SoAdGeneral/SoAdVersionInfoApi)"!][!IF "SoAdGeneral/SoAdVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_DEV_ERROR_REPORT                            [!IF "node:exists(SoAdGeneral/SoAdDevErrorDetect)"!][!IF "SoAdGeneral/SoAdDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_DEV_ERROR_DETECT                            [!IF "node:exists(SoAdGeneral/SoAdDevErrorDetect)"!][!IF "SoAdGeneral/SoAdDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_RUNTIME_ERROR_REPORT                        [!IF "node:exists(SoAdGeneral/SoAdRuntimeErrorReport)"!][!IF "SoAdGeneral/SoAdRuntimeErrorReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_SECURITY_EVENT_REPORTING                    STD_OFF
# define SOAD_BMC_USAGE_ENABLED                           [!IF "node:exists(SoAdGeneral/SoAdBmcUsageEnabled)"!][!IF "SoAdGeneral/SoAdBmcUsageEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_MODE_CHG_QUEUE_ENABLED                      STD_OFF
# define SOAD_I_PV6_ADDRESS_ENABLED                       [!IF "node:exists(SoAdGeneral/SoAdIPv6AddressEnabled)"!][!IF "SoAdGeneral/SoAdIPv6AddressEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_MAIN_FUNCTION_PERIOD                        [!IF "node:exists(SoAdGeneral/SoAdMainFunctionPeriod)"!](([!"SoAdGeneral/SoAdMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define SOAD_ROUTING_GROUP_MAX                           [!IF "node:exists(SoAdGeneral/SoAdRoutingGroupMax)"!](([!"SoAdGeneral/SoAdRoutingGroupMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_SO_CON_MAX                                  [!IF "node:exists(SoAdGeneral/SoAdSoConMax)"!](([!"SoAdGeneral/SoAdSoConMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_SHUTDOWN_FINISHED_WAIT_TIME                 [!IF "node:exists(SoAdGeneral/SoAdShutdownFinishedWaitTime)"!](([!"SoAdGeneral/SoAdShutdownFinishedWaitTime"!]))[!ELSE!](2.0)[!ENDIF!]
# define SOAD_TX_DYNAMIC_LENGTH_ENABLED                   [!IF "node:exists(SoAdGeneral/SoAdTxDynamicLengthEnabled)"!][!IF "SoAdGeneral/SoAdTxDynamicLengthEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_MAIN_FUNCTION_SPLIT_ENABLED                 [!IF "node:exists(SoAdGeneral/SoAdMainFunctionSplitEnabled)"!][!IF "SoAdGeneral/SoAdMainFunctionSplitEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_SAFE_BSW_CHECKS                             [!IF "node:exists(SoAdGeneral/SoAdSafeBswChecks)"!][!IF "SoAdGeneral/SoAdSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_GET_AND_RESET_MEASUREMENT_DATA_API          [!IF "node:exists(SoAdGeneral/SoAdGetAndResetMeasurementDataApi)"!][!IF "SoAdGeneral/SoAdGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_GET_AND_RESET_MEASUREMENT_DATA_SOME_IP_SD   [!IF "node:exists(SoAdGeneral/SoAdGetAndResetMeasurementDataSomeIpSd)"!][!IF "SoAdGeneral/SoAdGetAndResetMeasurementDataSomeIpSd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_RX_TCP_BUFFER_SEGMENTS_MAX                  [!IF "node:exists(SoAdGeneral/SoAdRxTcpBufferSegmentsMax)"!](([!"SoAdGeneral/SoAdRxTcpBufferSegmentsMax"!]u))[!ELSE!](2u)[!ENDIF!]
# define SOAD_ENABLE_SECURITY_EVENT_REPORTING             [!IF "node:exists(SoAdGeneral/SoAdEnableSecurityEventReporting)"!][!IF "SoAdGeneral/SoAdEnableSecurityEventReporting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_SO_CON_MODE_CHG_QUEUE_SIZE                  [!IF "node:exists(SoAdGeneral/SoAdSoConModeChgQueueSize)"!](([!"SoAdGeneral/SoAdSoConModeChgQueueSize"!]u))[!ELSE!](2u)[!ENDIF!]
# define SOAD_RESET_FOR_FORCE_RELEASE_ENABLED             [!IF "node:exists(SoAdGeneral/SoAdResetForForceReleaseEnabled)"!][!IF "SoAdGeneral/SoAdResetForForceReleaseEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOAD_VERIFY_RX_PDU_MAX_DATA_LENGTH               [!IF "node:exists(SoAdGeneral/SoAdVerifyRxPduCallback/SoAdVerifyRxPduMaxDataLength)"!](([!"SoAdGeneral/SoAdVerifyRxPduCallback/SoAdVerifyRxPduMaxDataLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY     [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsWriteProtectionStrategy)"!][!"SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SOAD_OUT_OF_BOUNDS_WRITE_SANITIZER               [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsWriteSanitizer)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_OUT_OF_BOUNDS_READ_SANITIZER                [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsReadSanitizer)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_REDUCE_CONSTANT_DATA2_DEFINE                [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceConstantData2Define)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY       [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdBoolDataInArrayOfStructStrategy)"!][!"SoAdGeneral/SoAdGeneration/SoAdBoolDataInArrayOfStructStrategy"!][!ELSE!]BOOLEAN[!ENDIF!]
# define SOAD_DEDUPLICATE_INDIRECTED_DATA                 [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdDeduplicateIndirectedData)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_DATA_DEDUPLICATION_STRATEGY                 [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdDataDeduplicationStrategy)"!][!"SoAdGeneral/SoAdGeneration/SoAdDataDeduplicationStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SOAD_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD      [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNegationThreshold)"!](([!"SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNegationThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalComparisonThreshold)"!](([!"SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalRelationThreshold)"!](([!"SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalOperandStrategy)"!][!"SoAdGeneral/SoAdGeneration/SoAdReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]NONE[!ENDIF!]
# define SOAD_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD   [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceNumericalDataByOffsetThreshold)"!](([!"SoAdGeneral/SoAdGeneration/SoAdReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReduceNumericalDataByArraySubtractionThreshold)"!](([!"SoAdGeneral/SoAdGeneration/SoAdReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define SOAD_SHORT_SYMBOLS                               [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdShortSymbols)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_INTERFACES_FOR_DEACTIVATED_DATA             [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdInterfacesForDeactivatedData)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_REFERRING_KEYS_IN_COMMENTS                  [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdReferringKeysInComments)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_ENABLE_ADDITIONAL_RAM_DEBUG_DATA            [!IF "node:exists(SoAdGeneral/SoAdGeneration/SoAdEnableAdditionalRAMDebugData)"!][!IF "SoAdGeneral/SoAdGeneration/SoAdEnableAdditionalRAMDebugData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_V_BSD_AD_USED                               [!IF "node:exists(SoAdGeneral/SoAdSocketApi/SoAdVBsdAdUsed)"!][!IF "SoAdGeneral/SoAdSocketApi/SoAdVBsdAdUsed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOAD_NUM_OF_BSW_MODULES                          ([!"num:i(count(SoAdBswModules/*))"!]u)
# define SOAD_NUM_OF_PDU_ROUTE                            ([!"num:i(count(SoAdConfig/SoAdPduRoute/*))"!]u)
# define SOAD_NUM_OF_ROUTING_GROUP                        ([!"num:i(count(SoAdConfig/SoAdRoutingGroup/*))"!]u)
# define SOAD_NUM_OF_SOCKET_CONNECTION_GROUP              ([!"num:i(count(SoAdConfig/SoAdSocketConnectionGroup/*))"!]u)
# define SOAD_NUM_OF_SOCKET_ROUTE                         ([!"num:i(count(SoAdConfig/SoAdSocketRoute/*))"!]u)
# define SOAD_NUM_OF_INSTANCE                             ([!"num:i(count(SoAdConfig/SoAdInstance/*))"!]u)
# define SOAD_NUM_OF_ADDITIONAL_LOCAL_IP_ADDR_ASSIGNMENT_CHG_CALLBACK ([!"num:i(count(SoAdGeneral/SoAdAdditionalLocalIpAddrAssignmentChgCallback/*))"!]u)
# define SOAD_NUM_OF_ADDITIONAL_SO_CON_MODE_CHG_CALLBACK  ([!"num:i(count(SoAdGeneral/SoAdAdditionalSoConModeChgCallback/*))"!]u)
# define SOAD_NUM_OF_SHUTDOWN_FINISHED_CALLBACK           ([!"num:i(count(SoAdGeneral/SoAdShutdownFinishedCallback/*))"!]u)
# define SOAD_NUM_OF_DHCP_EVENT_CALLBACK                  ([!"num:i(count(SoAdGeneral/SoAdDhcpEventCallback/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(SoAdConfig/SoAdPduRoute)"!][!//
[!LOOP "SoAdConfig/SoAdPduRoute/*"!][!//
[!IF "node:exists(SoAdTxPduId)"!][!//
# define SoAdConf_SoAdPduRoute_[!"@name"!] ([!"SoAdTxPduId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SoAdConfig/SoAdRoutingGroup)"!][!//
[!LOOP "SoAdConfig/SoAdRoutingGroup/*"!][!//
[!IF "node:exists(SoAdRoutingGroupId)"!][!//
# define SoAdConf_SoAdRoutingGroup_[!"@name"!] ([!"SoAdRoutingGroupId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SoAdConfig/SoAdSocketRoute)"!][!//
[!LOOP "SoAdConfig/SoAdSocketRoute/*"!][!//
[!IF "node:exists(SoAdRxPduHeaderId)"!][!//
# define SoAdConf_SoAdSocketRoute_[!"@name"!] ([!"SoAdRxPduHeaderId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* SOAD_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: SoAd_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
