[!SELECT "as:modconf('Dem')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Dem_Cfg.h
 *            Module: Dem
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DEM_CFG_H)
# define DEM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DEM_CFG_MAJOR_VERSION                    (27u)
# define DEM_CFG_MINOR_VERSION                    (6u)

# define DEM_AGING_CYCLE_COUNTER_PROCESSING               [!IF "node:exists(DemGeneral/DemAgingCycleCounterProcessing)"!][!"DemGeneral/DemAgingCycleCounterProcessing"!][!ELSE!]DEM_PROCESS_AGINGCTR_INTERN[!ENDIF!]
# define DEM_AGING_REQUIERES_TESTED_CYCLE                 [!IF "node:exists(DemGeneral/DemAgingRequieresTestedCycle)"!][!IF "DemGeneral/DemAgingRequieresTestedCycle = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_AVAILABILITY_SUPPORT                         [!IF "node:exists(DemGeneral/DemAvailabilitySupport)"!][!"DemGeneral/DemAvailabilitySupport"!][!ELSE!]DEM_NO_AVAILABILITY[!ENDIF!]
# define DEM_AVAILABILITY_STORAGE                         [!IF "node:exists(DemGeneral/DemAvailabilityStorage)"!][!IF "DemGeneral/DemAvailabilityStorage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_BSW_ERROR_BUFFER_SIZE                        [!IF "node:exists(DemGeneral/DemBswErrorBufferSize)"!](([!"DemGeneral/DemBswErrorBufferSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_CLEAR_DTC_BEHAVIOR                           [!IF "node:exists(DemGeneral/DemClearDTCBehavior)"!][!"DemGeneral/DemClearDTCBehavior"!][!ELSE!]DEM_CLRRESP_VOLATILE[!ENDIF!]
# define DEM_CLEAR_DTC_LIMITATION                         [!IF "node:exists(DemGeneral/DemClearDTCLimitation)"!][!"DemGeneral/DemClearDTCLimitation"!][!ELSE!]DEM_ALL_SUPPORTED_DTCS[!ENDIF!]
# define DEM_DATA_ELEMENT_DEFAULT_ENDIANNESS              [!IF "node:exists(DemGeneral/DemDataElementDefaultEndianness)"!][!"DemGeneral/DemDataElementDefaultEndianness"!][!ELSE!]LITTLE_ENDIAN[!ENDIF!]
# define DEM_DEBOUNCE_COUNTER_BASED_SUPPORT               [!IF "node:exists(DemGeneral/DemDebounceCounterBasedSupport)"!][!IF "DemGeneral/DemDebounceCounterBasedSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_DEBOUNCE_TIME_BASED_SUPPORT                  [!IF "node:exists(DemGeneral/DemDebounceTimeBasedSupport)"!][!IF "DemGeneral/DemDebounceTimeBasedSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_DEV_ERROR_DETECT                             [!IF "node:exists(DemGeneral/DemDevErrorDetect)"!][!IF "DemGeneral/DemDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_DTC_STATUS_AVAILABILITY_MASK                 [!IF "node:exists(DemGeneral/DemDtcStatusAvailabilityMask)"!](([!"DemGeneral/DemDtcStatusAvailabilityMask"!]u))[!ELSE!](255u)[!ENDIF!]
# define DEM_ENABLE_CONDITION_SUPPORT                     [!IF "node:exists(DemGeneral/DemEnableConditionSupport)"!][!IF "DemGeneral/DemEnableConditionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_EVENT_COMBINATION_SUPPORT                    [!IF "node:exists(DemGeneral/DemEventCombinationSupport)"!][!"DemGeneral/DemEventCombinationSupport"!][!ELSE!]DEM_EVCOMB_DISABLED[!ENDIF!]
# define DEM_EVENT_DISPLACEMENT_STRATEGY                  [!IF "node:exists(DemGeneral/DemEventDisplacementStrategy)"!][!"DemGeneral/DemEventDisplacementStrategy"!][!ELSE!]DEM_DISPLACEMENT_LEGACY_403[!ENDIF!]
# define DEM_EXTENDED_DATA_CAPTURE                        [!IF "node:exists(DemGeneral/DemExtendedDataCapture)"!][!"DemGeneral/DemExtendedDataCapture"!][!ELSE!]DEM_TRIGGER_EVENT_MEMORY_STORAGE[!ENDIF!]
# define DEM_EXTENDED_DATA_VISIBILITY                     [!IF "node:exists(DemGeneral/DemExtendedDataVisibility)"!][!"DemGeneral/DemExtendedDataVisibility"!][!ELSE!]DEM_VISIBILITY_ALL_DTC[!ENDIF!]
# define DEM_FREEZE_FRAME_CAPTURE                         [!IF "node:exists(DemGeneral/DemFreezeFrameCapture)"!][!"DemGeneral/DemFreezeFrameCapture"!][!ELSE!]DEM_TRIGGER_EVENT_MEMORY_STORAGE[!ENDIF!]
# define DEM_GENERAL_INTERFACE_SUPPORT                    [!IF "node:exists(DemGeneral/DemGeneralInterfaceSupport)"!][!IF "DemGeneral/DemGeneralInterfaceSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_IMMEDIATE_NV_STORAGE_LIMIT                   [!IF "node:exists(DemGeneral/DemImmediateNvStorageLimit)"!](([!"DemGeneral/DemImmediateNvStorageLimit"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_EVENT_ENTRY_MIRROR                [!IF "node:exists(DemGeneral/DemMaxNumberEventEntryMirror)"!](([!"DemGeneral/DemMaxNumberEventEntryMirror"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_EVENT_ENTRY_OBD_FREEZE_FRAME      [!IF "node:exists(DemGeneral/DemMaxNumberEventEntryOBDFreezeFrame)"!](([!"DemGeneral/DemMaxNumberEventEntryOBDFreezeFrame"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_EVENT_ENTRY_PERMANENT             [!IF "node:exists(DemGeneral/DemMaxNumberEventEntryPermanent)"!](([!"DemGeneral/DemMaxNumberEventEntryPermanent"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_PRESTORED_FF                      [!IF "node:exists(DemGeneral/DemMaxNumberPrestoredFF)"!](([!"DemGeneral/DemMaxNumberPrestoredFF"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_OBD_SUPPORT                                  [!IF "node:exists(DemGeneral/DemOBDSupport)"!][!"DemGeneral/DemOBDSupport"!][!ELSE!]DEM_OBD_NO_OBD_SUPPORT[!ENDIF!]
# define DEM_OCCURRENCE_COUNTER_PROCESSING                [!IF "node:exists(DemGeneral/DemOccurrenceCounterProcessing)"!][!"DemGeneral/DemOccurrenceCounterProcessing"!][!ELSE!]DEM_PROCESS_OCCCTR_TF[!ENDIF!]
# define DEM_OPERATION_CYCLE_PROCESSING                   [!IF "node:exists(DemGeneral/DemOperationCycleProcessing)"!][!"DemGeneral/DemOperationCycleProcessing"!][!ELSE!]DEM_PROCESS_OPCYC_STATE[!ENDIF!]
# define DEM_OPERATION_CYCLE_STATUS_STORAGE               [!IF "node:exists(DemGeneral/DemOperationCycleStatusStorage)"!][!IF "DemGeneral/DemOperationCycleStatusStorage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_PTO_SUPPORT                                  [!IF "node:exists(DemGeneral/DemPTOSupport)"!][!IF "DemGeneral/DemPTOSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_RESET_CONFIRMED_BIT_ON_OVERFLOW              [!IF "node:exists(DemGeneral/DemResetConfirmedBitOnOverflow)"!][!IF "DemGeneral/DemResetConfirmedBitOnOverflow = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_STATUS_BIT_HANDLING_TEST_FAILED_SINCE_LAST_CLEAR [!IF "node:exists(DemGeneral/DemStatusBitHandlingTestFailedSinceLastClear)"!][!"DemGeneral/DemStatusBitHandlingTestFailedSinceLastClear"!][!ELSE!]DEM_STATUS_BIT_NORMAL[!ENDIF!]
# define DEM_STATUS_BIT_STORAGE_TEST_FAILED               [!IF "node:exists(DemGeneral/DemStatusBitStorageTestFailed)"!][!IF "DemGeneral/DemStatusBitStorageTestFailed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_STORAGE_CONDITION_SUPPORT                    [!IF "node:exists(DemGeneral/DemStorageConditionSupport)"!][!IF "DemGeneral/DemStorageConditionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPRESSION_SUPPORT                          [!IF "node:exists(DemGeneral/DemSuppressionSupport)"!][!"DemGeneral/DemSuppressionSupport"!][!ELSE!]DEM_NO_SUPPRESSION[!ENDIF!]
# define DEM_TASK_TIME                                    [!IF "node:exists(DemGeneral/DemTaskTime)"!](([!"DemGeneral/DemTaskTime"!]))[!ELSE!](0.01)[!ENDIF!]
# define DEM_TRIGGER_DCM_REPORTS                          [!IF "node:exists(DemGeneral/DemTriggerDcmReports)"!][!IF "DemGeneral/DemTriggerDcmReports = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_DLT_REPORTS                          [!IF "node:exists(DemGeneral/DemTriggerDltReports)"!][!IF "DemGeneral/DemTriggerDltReports = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_FI_M_REPORTS                         [!IF "node:exists(DemGeneral/DemTriggerFiMReports)"!][!IF "DemGeneral/DemTriggerFiMReports = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_FI_M_REPORTS_EXTENDED                [!IF "node:exists(DemGeneral/DemTriggerFiMReportsExtended)"!][!IF "DemGeneral/DemTriggerFiMReportsExtended = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_MONITOR_INIT_BEFORE_CLEAR_OK         [!IF "node:exists(DemGeneral/DemTriggerMonitorInitBeforeClearOk)"!][!IF "DemGeneral/DemTriggerMonitorInitBeforeClearOk = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_TRIGGER_MONITOR_INIT_FOR_ENABLE_CONDITIONS   [!IF "node:exists(DemGeneral/DemTriggerMonitorInitForEnableConditions)"!][!IF "DemGeneral/DemTriggerMonitorInitForEnableConditions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TYPE_OF_DTC_SUPPORTED                        [!IF "node:exists(DemGeneral/DemTypeOfDTCSupported)"!][!"DemGeneral/DemTypeOfDTCSupported"!][!ELSE!]DEM_DTC_TRANSLATION_ISO14229_1[!ENDIF!]
# define DEM_VERSION_INFO_API                             [!IF "node:exists(DemGeneral/DemVersionInfoApi)"!][!IF "DemGeneral/DemVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_BSW_API_VERSION                              [!IF "node:exists(DemGeneral/DemBswApiVersion)"!][!"DemGeneral/DemBswApiVersion"!][!ELSE!]DEM_BSW_API_4_XX_XX[!ENDIF!]
# define DEM_BSW_API_VERSION_NV_M                         [!IF "node:exists(DemGeneral/DemBswApiVersionNvM)"!][!"DemGeneral/DemBswApiVersionNvM"!][!ELSE!]DEM_BSW_API_4_XX_XX[!ENDIF!]
# define DEM_BSW_API_VERSION_FI_M                         [!IF "node:exists(DemGeneral/DemBswApiVersionFiM)"!][!"DemGeneral/DemBswApiVersionFiM"!][!ELSE!]DEM_BSW_API_4_XX_XX[!ENDIF!]
# define DEM_AGING_AFTER_HEALING                          [!IF "node:exists(DemGeneral/DemAgingAfterHealing)"!][!"DemGeneral/DemAgingAfterHealing"!][!ELSE!]DEM_AGING_WHILE_HEALING[!ENDIF!]
# define DEM_AGING_BEHAVIOR                               [!IF "node:exists(DemGeneral/DemAgingBehavior)"!][!"DemGeneral/DemAgingBehavior"!][!ELSE!]DEM_AGING_TYPE_1[!ENDIF!]
# define DEM_AGING_COUNTER_BEHAVIOR                       [!IF "node:exists(DemGeneral/DemAgingCounterBehavior)"!][!"DemGeneral/DemAgingCounterBehavior"!][!ELSE!]DEM_AGING_COUNT_ALWAYS[!ENDIF!]
# define DEM_AGING_COUNTER_REPORTING                      [!IF "node:exists(DemGeneral/DemAgingCounterReporting)"!][!"DemGeneral/DemAgingCounterReporting"!][!ELSE!]DEM_AGING_NORMAL_REPORTING[!ENDIF!]
# define DEM_AGING_RETAIN_ENVIRONMENTAL_DATA              [!IF "node:exists(DemGeneral/DemAgingRetainEnvironmentalData)"!][!IF "DemGeneral/DemAgingRetainEnvironmentalData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CLEAR_DTC_RUNTIME_LIMIT                      [!IF "node:exists(DemGeneral/DemClearDTCRuntimeLimit)"!](([!"DemGeneral/DemClearDTCRuntimeLimit"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_COMPILED_CONFIG_ID                           [!IF "node:exists(DemGeneral/DemCompiledConfigId)"!](([!"DemGeneral/DemCompiledConfigId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_COMPILED_POSTBUILD_CRC                       [!IF "node:exists(DemGeneral/DemCompiledPostbuildCrc)"!](([!"DemGeneral/DemCompiledPostbuildCrc"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_COMPILED_POSTBUILD_CRC_MODE                  [!IF "node:exists(DemGeneral/DemCompiledPostbuildCrcMode)"!][!"DemGeneral/DemCompiledPostbuildCrcMode"!][!ELSE!]DEM_POSTBUILD_CRC_AUTOMATIC[!ENDIF!]
# define DEM_DCM_SUPPORT                                  [!IF "node:exists(DemGeneral/DemDcmSupport)"!][!IF "DemGeneral/DemDcmSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_DEBOUNCE_TIME_LOW_RES_THRESHOLD              [!IF "node:exists(DemGeneral/DemDebounceTimeLowResThreshold)"!](([!"DemGeneral/DemDebounceTimeLowResThreshold"!]))[!ELSE!](5.0)[!ENDIF!]
# define DEM_EV_MEM_OVERFLOW_INDICATION_SUPPORT           [!IF "node:exists(DemGeneral/DemEvMemOverflowIndicationSupport)"!][!IF "DemGeneral/DemEvMemOverflowIndicationSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_EVENT_DISPLACEMENT_FALLBACK_STRATEGY         [!IF "node:exists(DemGeneral/DemEventDisplacementFallbackStrategy)"!][!"DemGeneral/DemEventDisplacementFallbackStrategy"!][!ELSE!]DEM_FALLBACK_DISCARD_NEW_EVENT[!ENDIF!]
# define DEM_GENERAL_DIAGNOSTIC_INFO_SUPPORT              [!IF "node:exists(DemGeneral/DemGeneralDiagnosticInfoSupport)"!][!IF "DemGeneral/DemGeneralDiagnosticInfoSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_IMMEDIATE_NV_STORAGE_SUPPORT                 [!IF "node:exists(DemGeneral/DemImmediateNvStorageSupport)"!][!IF "DemGeneral/DemImmediateNvStorageSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_SUPPORT                                [!IF "node:exists(DemGeneral/DemJ1939Support)"!][!IF "DemGeneral/DemJ1939Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_MEMORY_BLOCK_DISTRIBUTION                    [!IF "node:exists(DemGeneral/DemMemoryBlockDistribution)"!](([!"DemGeneral/DemMemoryBlockDistribution"!]u))[!ELSE!](1u)[!ENDIF!]
# define DEM_MULTIPLE_TRIP_SUPPORT                        [!IF "node:exists(DemGeneral/DemMultipleTripSupport)"!][!IF "DemGeneral/DemMultipleTripSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_NV_SYNCHRONIZE_SUPPORT                       [!IF "node:exists(DemGeneral/DemNvSynchronizeSupport)"!][!IF "DemGeneral/DemNvSynchronizeSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_PENDING_DTC_PROCESSING                       [!IF "node:exists(DemGeneral/DemPendingDtcProcessing)"!][!"DemGeneral/DemPendingDtcProcessing"!][!ELSE!]DEM_PROCESS_PDTC_STOREDONLY[!ENDIF!]
# define DEM_RESET_DEBOUNCE_BEHAVIOR                      [!IF "node:exists(DemGeneral/DemResetDebounceBehavior)"!][!"DemGeneral/DemResetDebounceBehavior"!][!ELSE!]DEM_RESET_DEBOUNCE_ON_DISABLE_ENABLE_CONDITIONS[!ENDIF!]
# define DEM_RESET_TEST_FAILED_ON_OPERATION_CYCLE_START   [!IF "node:exists(DemGeneral/DemResetTestFailedOnOperationCycleStart)"!][!IF "DemGeneral/DemResetTestFailedOnOperationCycleStart = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_RETRY_STORAGE_SUPPORT                        [!IF "node:exists(DemGeneral/DemRetryStorageSupport)"!][!IF "DemGeneral/DemRetryStorageSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SAFE_BSW_CHECKS                              [!IF "node:exists(DemGeneral/DemSafeBswChecks)"!][!IF "DemGeneral/DemSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_TRIGGER_CONTROL_DTC_SETTING                  [!IF "node:exists(DemGeneral/DemTriggerControlDTCSetting)"!][!IF "DemGeneral/DemTriggerControlDTCSetting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_DTC_STATUS_CHANGED_CALLBACK          [!IF "node:exists(DemGeneral/DemTriggerDtcStatusChangedCallback)"!][!IF "DemGeneral/DemTriggerDtcStatusChangedCallback = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_TRIGGER_EVENT_DATA_CHANGED_CALLBACK          [!IF "node:exists(DemGeneral/DemTriggerEventDataChangedCallback)"!][!IF "DemGeneral/DemTriggerEventDataChangedCallback = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_TRIGGER_EVENT_STATUS_CHANGED_CALLBACK        [!IF "node:exists(DemGeneral/DemTriggerEventStatusChangedCallback)"!][!IF "DemGeneral/DemTriggerEventStatusChangedCallback = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_TRIGGER_GLOBAL_EVENT_DATA_CHANGED_CALLBACK   [!IF "node:exists(DemGeneral/DemTriggerGlobalEventDataChangedCallback)"!][!IF "DemGeneral/DemTriggerGlobalEventDataChangedCallback = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_GLOBAL_EVENT_STATUS_CHANGED_CALLBACK [!IF "node:exists(DemGeneral/DemTriggerGlobalEventStatusChangedCallback)"!][!IF "DemGeneral/DemTriggerGlobalEventStatusChangedCallback = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_USE_MEMCOPY_MACROS                           [!IF "node:exists(DemGeneral/DemUseMemcopyMacros)"!][!IF "DemGeneral/DemUseMemcopyMacros = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_USE_NVM                                      [!IF "node:exists(DemGeneral/DemUseNvm)"!][!IF "DemGeneral/DemUseNvm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_USE_RTE                                      [!IF "node:exists(DemGeneral/DemUseRte)"!][!IF "DemGeneral/DemUseRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_USER_CONTROLLED_WIR_BEHAVIOR                 [!IF "node:exists(DemGeneral/DemUserControlledWirBehavior)"!][!"DemGeneral/DemUserControlledWirBehavior"!][!ELSE!]DEM_ENABLED_DURING_CONTROLDTCSETTING[!ENDIF!]
# define DEM_USER_DEFINED_COMPARE_AND_SWAP                [!IF "node:exists(DemGeneral/DemUserDefinedCompareAndSwap)"!][!IF "DemGeneral/DemUserDefinedCompareAndSwap = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_USER_CONTROLLED_WIR_SUPPORT                  [!IF "node:exists(DemGeneral/DemUserControlledWirSupport)"!][!IF "DemGeneral/DemUserControlledWirSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_WARNING_INDICATOR_REQUESTED_PROCESSING       [!IF "node:exists(DemGeneral/DemWarningIndicatorRequestedProcessing)"!][!"DemGeneral/DemWarningIndicatorRequestedProcessing"!][!ELSE!]DEM_PROCESS_WIR_STOREDONLY[!ENDIF!]
# define DEM_USE_MULTI_PARTITION_FI_M                     [!IF "node:exists(DemGeneral/DemUseMultiPartitionFiM)"!][!IF "DemGeneral/DemUseMultiPartitionFiM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_REPORT_SUPPRESSED_DT_CS_IN_SERVICE19X0_A     [!IF "node:exists(DemGeneral/DemReportSuppressedDTCsInService19x0A)"!][!IF "DemGeneral/DemReportSuppressedDTCsInService19x0A = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_AGING_FOR_ALL_DT_CS                  [!IF "node:exists(DemGeneral/DemSupportAgingForAllDTCs)"!][!IF "DemGeneral/DemSupportAgingForAllDTCs = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_STORAGE_INDEPENDENT_CYCLE_COUNTERS   [!IF "node:exists(DemGeneral/DemSupportStorageIndependentCycleCounters)"!][!IF "DemGeneral/DemSupportStorageIndependentCycleCounters = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_LATCH_TEST_FAILED_BEHAVIOR                   [!IF "node:exists(DemGeneral/DemLatchTestFailedBehavior)"!][!"DemGeneral/DemLatchTestFailedBehavior"!][!ELSE!]DEM_LATCH_TF_CONFIRMED_AND_THIS_CYCLE[!ENDIF!]
# define DEM_SUPPORT_SERVICE19X16                         [!IF "node:exists(DemGeneral/DemSupportService19x16)"!][!IF "DemGeneral/DemSupportService19x16 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_SERVICE19X56                         [!IF "node:exists(DemGeneral/DemSupportService19x56)"!][!IF "DemGeneral/DemSupportService19x56 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_SERVICE19X1_A                        [!IF "node:exists(DemGeneral/DemSupportService19x1A)"!][!IF "DemGeneral/DemSupportService19x1A = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_SERVICE19X04_DID_LENGTH              [!IF "node:exists(DemGeneral/DemSupportService19x04DIDLength)"!][!IF "DemGeneral/DemSupportService19x04DIDLength = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CALIBRATION_SUPPORT                          [!IF "node:exists(DemGeneral/DemCalibrationSupport)"!][!IF "DemGeneral/DemCalibrationSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_STORAGE_INDEPENDENT_MAX_FDC_SINCE_LAST_CLEAR [!IF "node:exists(DemGeneral/DemSupportStorageIndependentMaxFDCSinceLastClear)"!][!IF "DemGeneral/DemSupportStorageIndependentMaxFDCSinceLastClear = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_MAX_NUMBER_EVENT_ENTRY_PRIMARY               [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberEventEntryPrimary)"!](([!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberEventEntryPrimary"!]u))[!ELSE!](8u)[!ENDIF!]
# define DEM_TYPE_OF_FREEZE_FRAME_RECORD_NUMERATION       [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTypeOfFreezeFrameRecordNumeration)"!][!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTypeOfFreezeFrameRecordNumeration"!][!ELSE!]DEM_FF_RECNUM_CALCULATED[!ENDIF!]
# define DEM_EVENT_MEMORY_ENTRY_STORAGE_TRIGGER           [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemEventMemoryEntryStorageTrigger)"!][!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemEventMemoryEntryStorageTrigger"!][!ELSE!]DEM_STORAGE_ON_TEST_FAILED[!ENDIF!]
# define DEM_MAX_NUMBER_TIME_SERIES_SNAPSHOTS             [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberTimeSeriesSnapshots)"!](([!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberTimeSeriesSnapshots"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_TIME_SERIES_SNAPSHOT_SETS         [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberTimeSeriesSnapshotSets)"!](([!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberTimeSeriesSnapshotSets"!]u))[!ELSE!](1u)[!ENDIF!]
# define DEM_TIME_SERIES_SNAPSHOT_FIFO_SUPPORT            [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTimeSeriesSnapshotFifoSupport)"!][!IF "DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTimeSeriesSnapshotFifoSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TIME_SERIES_SNAPSHOT_RECORD_NUMBER_OFFSET    [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTimeSeriesSnapshotRecordNumberOffset)"!](([!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemTimeSeriesSnapshotRecordNumberOffset"!]u))[!ELSE!](8u)[!ENDIF!]
# define DEM_MAX_NUMBER_CUSTOM_TRIGGERED_SNAPSHOTS        [!IF "node:exists(DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberCustomTriggeredSnapshots)"!](([!"DemGeneral/DemEventMemorySet/DemPrimaryMemory/DemMaxNumberCustomTriggeredSnapshots"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_J1939_CLEAR_DTC_SUPPORT                      [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939ClearDtcSupport)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939ClearDtcSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_DM31_SUPPORT                           [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939Dm31Support)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939Dm31Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_EXPANDED_FREEZE_FRAME_SUPPORT          [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939ExpandedFreezeFrameSupport)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939ExpandedFreezeFrameSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_FREEZE_FRAME_SUPPORT                   [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939FreezeFrameSupport)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939FreezeFrameSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_RATIO_SUPPORT                          [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939RatioSupport)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939RatioSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_READINESS1_SUPPORT                     [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939Readiness1Support)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939Readiness1Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_READINESS2_SUPPORT                     [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939Readiness2Support)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939Readiness2Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_READINESS3_SUPPORT                     [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939Readiness3Support)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939Readiness3Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_READING_DTC_SUPPORT                    [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939ReadingDtcSupport)"!][!IF "DemGeneral/DemGeneralJ1939/DemJ1939ReadingDtcSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_TRIGGER_J1939_DCM_REPORTS                    [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemTriggerJ1939DcmReports)"!][!IF "DemGeneral/DemGeneralJ1939/DemTriggerJ1939DcmReports = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_J1939_READING_DTC_RUNTIME_LIMIT              [!IF "node:exists(DemGeneral/DemGeneralJ1939/DemJ1939ReadingDTCRuntimeLimit)"!](([!"DemGeneral/DemGeneralJ1939/DemJ1939ReadingDTCRuntimeLimit"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_OBD_CENTRALIZED_PID21_HANDLING               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDCentralizedPID21Handling)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDCentralizedPID21Handling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_CENTRALIZED_PID31_HANDLING               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDCentralizedPID31Handling)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDCentralizedPID31Handling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_COMPLIANCY                               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDCompliancy)"!](([!"DemGeneral/DemGeneralOBD/DemOBDCompliancy"!]u))[!ELSE!](1u)[!ENDIF!]
# define DEM_OBD_ENGINE_TYPE                              [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDEngineType)"!][!"DemGeneral/DemGeneralOBD/DemOBDEngineType"!][!ELSE!]DEM_IGNITION_COMPRESSION[!ENDIF!]
# define DEM_OBD_DESTINATION_OF_EVENTS                    [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDDestinationOfEvents)"!][!"DemGeneral/DemGeneralOBD/DemOBDDestinationOfEvents"!][!ELSE!]DEM_DTC_ORIGIN_PRIMARY_MEMORY[!ENDIF!]
# define DEM_OBD_EVENT_DISPLACEMENT                       [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDEventDisplacement)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDEventDisplacement = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_DELAY_WARM_UP_CYCLE_TO_DCY_END               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemDelayWarmUpCycleToDcyEnd)"!][!IF "DemGeneral/DemGeneralOBD/DemDelayWarmUpCycleToDcyEnd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_ENGINE_RUNTIME_POLLING                       [!IF "node:exists(DemGeneral/DemGeneralOBD/DemEngineRuntimePolling)"!](([!"DemGeneral/DemGeneralOBD/DemEngineRuntimePolling"!]))[!ELSE!](60.0)[!ENDIF!]
# define DEM_OBD_FREEZE_FRAME_BEHAVIOR                    [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDFreezeFrameBehavior)"!][!"DemGeneral/DemGeneralOBD/DemOBDFreezeFrameBehavior"!][!ELSE!]DEM_OBDII_FREEZE_FRAME_BEHAVIOR_TYPE1[!ENDIF!]
# define DEM_OBD_FREEZE_FRAME_IN_SERVICE19                [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDFreezeFrameInService19)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDFreezeFrameInService19 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_HIDE_OCCURRENCES                         [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDHideOccurrences)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDHideOccurrences = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_LEGISLATION                              [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDLegislation)"!][!"DemGeneral/DemGeneralOBD/DemOBDLegislation"!][!ELSE!]DEM_OBD_LEGISLATION_OBDII[!ENDIF!]
# define DEM_OBD_PERMANENT_DTC_ACTIVATION_DISTANCE        [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentDtcActivationDistance)"!](([!"DemGeneral/DemGeneralOBD/DemOBDPermanentDtcActivationDistance"!]u))[!ELSE!](1u)[!ENDIF!]
# define DEM_OBD_PERMANENT_ERASE_CONDITION_DCY            [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentEraseConditionDcy)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDPermanentEraseConditionDcy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_PERMANENT_MANDATORY_PFC_AFTER_CLEAR      [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentMandatoryPfcAfterClear)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDPermanentMandatoryPfcAfterClear = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_RESTART_DCY_ON_CLEAR_DTC                 [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDRestartDcyOnClearDTC)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDRestartDcyOnClearDTC = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CLEAR_PERMANENT_DTC_BEHAVIOR                 [!IF "node:exists(DemGeneral/DemGeneralOBD/DemClearPermanentDtcBehavior)"!][!"DemGeneral/DemGeneralOBD/DemClearPermanentDtcBehavior"!][!ELSE!]DEM_CLR_PERM_DTC_TYPE_1[!ENDIF!]
# define DEM_OBD_SIMILAR_CONDITIONS_SUPPORT               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDSimilarConditionsSupport)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDSimilarConditionsSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_RDY_THIS_DCY_COMPREHENSIVE_COMPONENTS_ALWAYS_COMPLETE [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDRdyThisDcyComprehensiveComponentsAlwaysComplete)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDRdyThisDcyComprehensiveComponentsAlwaysComplete = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_SUPPORT_MAJOR_MONITORS                   [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDSupportMajorMonitors)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDSupportMajorMonitors = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_REPORT_BLINKING_MIL_AS_ACTIVE                [!IF "node:exists(DemGeneral/DemGeneralOBD/DemReportBlinkingMilAsActive)"!][!IF "DemGeneral/DemGeneralOBD/DemReportBlinkingMilAsActive = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_OBD_PERMANENT_CHRONOLOGY_MAX_NUMBER_EVENTS   [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentChronologyMaxNumberEvents)"!](([!"DemGeneral/DemGeneralOBD/DemOBDPermanentChronologyMaxNumberEvents"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_OBD_FUEL_SYSTEM_ALWAYS_COMPLETE              [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDFuelSystemAlwaysComplete)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDFuelSystemAlwaysComplete = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_COMPRESSION_MISFIRE_ALWAYS_COMPLETE      [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDCompressionMisfireAlwaysComplete)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDCompressionMisfireAlwaysComplete = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_PERMANENT_DTC_IMMEDIATE_REPORT           [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentDtcImmediateReport)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDPermanentDtcImmediateReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBD_PERMANENT_FOR_WWHOBD                     [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPermanentForWWHOBD)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDPermanentForWWHOBD = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_OBDPIDF501_COMPREHENSIVE_COMPONENTS_ALWAYS_COMPLETE [!IF "node:exists(DemGeneral/DemGeneralOBD/DemOBDPIDF501ComprehensiveComponentsAlwaysComplete)"!][!IF "DemGeneral/DemGeneralOBD/DemOBDPIDF501ComprehensiveComponentsAlwaysComplete = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_ENGINE_RUNTIME_SECONDS_POLLING               [!IF "node:exists(DemGeneral/DemGeneralOBD/DemEngineRuntimeSecondsPolling)"!](([!"DemGeneral/DemGeneralOBD/DemEngineRuntimeSecondsPolling"!]))[!ELSE!](60.0)[!ENDIF!]
# define DEM_SUPPORTED_OBD_UDS_DTC_SEPARATION             [!IF "node:exists(DemGeneral/DemGeneralOBD/DemSupportedObdUdsDtcSeparation)"!][!IF "DemGeneral/DemGeneralOBD/DemSupportedObdUdsDtcSeparation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_DISABLE_EVENT_MONITORING_IN_CURRENT_DCY      [!IF "node:exists(DemGeneral/DemGeneralOBD/DemDisableEventMonitoringInCurrentDcy)"!][!IF "DemGeneral/DemGeneralOBD/DemDisableEventMonitoringInCurrentDcy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_FREEZE_MAN_WHEN_GENERAL_DENOMINATOR_INHIBITED [!IF "node:exists(DemGeneral/DemGeneralOBD/DemFreezeMANWhenGeneralDenominatorInhibited)"!][!IF "DemGeneral/DemGeneralOBD/DemFreezeMANWhenGeneralDenominatorInhibited = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_IUMPR_DEN_GROUP                              [!IF "node:exists(DemGeneral/DemRatio/DemIUMPRDenGroup)"!][!"DemGeneral/DemRatio/DemIUMPRDenGroup"!][!ELSE!]DEM_IUMPR_DEN_500MILL[!ENDIF!]
# define DEM_IUMPR_GROUP                                  [!IF "node:exists(DemGeneral/DemRatio/DemIUMPRGroup)"!][!"DemGeneral/DemRatio/DemIUMPRGroup"!][!ELSE!]DEM_IUMPR_BOOSTPRS[!ENDIF!]
# define DEM_RATIO_ID                                     [!IF "node:exists(DemGeneral/DemRatio/DemRatioId)"!](([!"DemGeneral/DemRatio/DemRatioId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_RATIO_KIND                                   [!IF "node:exists(DemGeneral/DemRatio/DemRatioKind)"!][!"DemGeneral/DemRatio/DemRatioKind"!][!ELSE!]DEM_RATIO_API[!ENDIF!]
# define DEM_SUPPORT_PID01                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid01)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid01 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_SUPPORT_PID1_C                               [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid1C)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid1C = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_SUPPORT_PID21                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid21)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid21 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_PID30                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid30)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid30 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_SUPPORT_PID31                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid31)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid31 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_PID41                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid41)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid41 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_SUPPORT_PID4_D                               [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid4D)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid4D = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_PID4_E                               [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid4E)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid4E = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_PID91                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportPid91)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportPid91 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_VID08                                [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportVid08)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportVid08 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_SUPPORT_VID0_B                               [!IF "node:exists(DemGeneral/DemPidConfiguration/DemSupportVid0B)"!][!IF "DemGeneral/DemPidConfiguration/DemSupportVid0B = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_EVENT_AVAILABLE_DEFAULT_SUPPORT              [!IF "node:exists(DemGeneral/DemPostbuild/DemEventAvailableDefaultSupport)"!][!IF "DemGeneral/DemPostbuild/DemEventAvailableDefaultSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_MAX_SIZE_FREEZE_FRAME                        [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxSizeFreezeFrame)"!](([!"DemGeneral/DemPostbuild/DemMaxSizeFreezeFrame"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_DTR                               [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxNumberDtr)"!](([!"DemGeneral/DemPostbuild/DemMaxNumberDtr"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_SIZE_GLOBAL_FREEZE_FRAME                 [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxSizeGlobalFreezeFrame)"!](([!"DemGeneral/DemPostbuild/DemMaxSizeGlobalFreezeFrame"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_SIZE_OB_DON_UDS_FREEZE_FRAME             [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxSizeOBDonUDSFreezeFrame)"!](([!"DemGeneral/DemPostbuild/DemMaxSizeOBDonUDSFreezeFrame"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_EVENTS_WITH_MONITOR_ACTIVITY_DATA [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxNumberEventsWithMonitorActivityData)"!](([!"DemGeneral/DemPostbuild/DemMaxNumberEventsWithMonitorActivityData"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_MAX_NUMBER_EVENTS_PTO_TIMER                  [!IF "node:exists(DemGeneral/DemPostbuild/DemMaxNumberEventsPtoTimer)"!](([!"DemGeneral/DemPostbuild/DemMaxNumberEventsPtoTimer"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_GLOBAL_FREEZE_FRAME_RECORD_NUMBER            [!IF "node:exists(DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordNumber)"!](([!"DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordNumber"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_GLOBAL_FREEZE_FRAME_RECORD_UPDATE            [!IF "node:exists(DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordUpdate)"!][!"DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordUpdate"!][!ELSE!]DEM_UPDATE_RECORD_NO[!ENDIF!]
# define DEM_GLOBAL_FREEZE_FRAME_RECORD_TRIGGER           [!IF "node:exists(DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordTrigger)"!][!"DemGeneral/DemGlobalFreezeFrame/DemGlobalFreezeFrameRecordTrigger"!][!ELSE!]DEM_TRIGGER_ON_CONFIRMED[!ENDIF!]
# define DEM_CALIBRATION_COUNTER_BASED_DEBOUNCING_SUPPORT [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationCounterBasedDebouncingSupport)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationCounterBasedDebouncingSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CALIBRATION_ADDITIONAL_COUNTER_BASED_DEBOUNCING_CLASSES [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationAdditionalCounterBasedDebouncingClasses)"!](([!"DemGeneral/DemGeneralCalibration/DemCalibrationAdditionalCounterBasedDebouncingClasses"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_CALIBRATION_OBD_RELEVANCE_SUPPORT            [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevanceSupport)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevanceSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CALIBRATION_OF_INDICATOR_SUPPORT             [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOfIndicatorSupport)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOfIndicatorSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CALIBRATION_MAX_INDICATOR_ATTRIBUTES         [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationMaxIndicatorAttributes)"!](([!"DemGeneral/DemGeneralCalibration/DemCalibrationMaxIndicatorAttributes"!]u))[!ELSE!](8u)[!ENDIF!]
# define DEM_CALIBRATION_OF_READINESS_GROUPS_SUPPORT      [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOfReadinessGroupsSupport)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOfReadinessGroupsSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DEM_CALIBRATION_OBD_AGING_CYCLE_COUNTER_THRESHOLD [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDAgingCycleCounterThreshold)"!](([!"DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDAgingCycleCounterThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define DEM_CALIBRATION_OBD_AGING_ALLOWED                [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDAgingAllowed)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDAgingAllowed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_CALIBRATION_OBD_IMMEDIATE_NV_STORAGE         [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDImmediateNvStorage)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDImmediateNvStorage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_CALIBRATION_OBD_READINESS_GROUP              [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDReadinessGroup)"!][!"DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationOBDReadinessGroup"!][!ELSE!]DEM_OBD_RDY_CMPRCMPT[!ENDIF!]
# define DEM_CALIBRATION_USE_EXTENDED_DATA_RECORD0X93     [!IF "node:exists(DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationUseExtendedDataRecord0x93)"!][!IF "DemGeneral/DemGeneralCalibration/DemCalibrationOBDRelevantDTCClass/DemCalibrationUseExtendedDataRecord0x93 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DEM_NUM_OF_DTC_CLASS                             ([!"num:i(count(DemConfigSet/DemDTCClass/*))"!]u)
# define DEM_NUM_OF_DTR                                   ([!"num:i(count(DemConfigSet/DemDtrs/DemDtr/*))"!]u)
# define DEM_NUM_OF_EVENT_PARAMETER                       ([!"num:i(count(DemConfigSet/DemEventParameter/*))"!]u)
# define DEM_NUM_OF_J1939_NODE_ADDRESS                    ([!"num:i(count(DemConfigSet/DemJ1939NodeAddress/*))"!]u)
# define DEM_NUM_OF_PID_CLASS                             ([!"num:i(count(DemConfigSet/DemPidClass/*))"!]u)
# define DEM_NUM_OF_DTC_ATTRIBUTES                        ([!"num:i(count(DemConfigSet/DemDTCAttributes/*))"!]u)
# define DEM_NUM_OF_MULTI_EVENT_TRIGGERING                ([!"num:i(count(DemConfigSet/DemMultiEventTriggering/*))"!]u)
# define DEM_NUM_OF_DEBOUNCE_COUNTER_BASED_CLASS          ([!"num:i(count(DemConfigSet/DemDebounceCounterBasedClass/*))"!]u)
# define DEM_NUM_OF_DEBOUNCE_TIME_BASED_CLASS             ([!"num:i(count(DemConfigSet/DemDebounceTimeBasedClass/*))"!]u)
# define DEM_NUM_OF_CALLBACK_DTC_STATUS_CHANGED           ([!"num:i(count(DemGeneral/DemCallbackDTCStatusChanged/*))"!]u)
# define DEM_NUM_OF_CLIENT                                ([!"num:i(count(DemGeneral/DemClient/*))"!]u)
# define DEM_NUM_OF_DATA_CLASS                            ([!"num:i(count(DemGeneral/DemDataClass/*))"!]u)
# define DEM_NUM_OF_DID_CLASS                             ([!"num:i(count(DemGeneral/DemDidClass/*))"!]u)
# define DEM_NUM_OF_ENABLE_CONDITION                      ([!"num:i(count(DemGeneral/DemEnableCondition/*))"!]u)
# define DEM_NUM_OF_ENABLE_CONDITION_GROUP                ([!"num:i(count(DemGeneral/DemEnableConditionGroup/*))"!]u)
# define DEM_NUM_OF_CLEAR_DTC_NOTIFICATION                ([!"num:i(count(DemGeneral/DemEventMemorySet/DemClearDTCNotification/*))"!]u)
# define DEM_NUM_OF_USER_DEFINED_MEMORY                   ([!"num:i(count(DemGeneral/DemEventMemorySet/DemUserDefinedMemory/*))"!]u)
# define DEM_NUM_OF_EXTENDED_DATA_CLASS                   ([!"num:i(count(DemGeneral/DemExtendedDataClass/*))"!]u)
# define DEM_NUM_OF_EXTENDED_DATA_RECORD_CLASS            ([!"num:i(count(DemGeneral/DemExtendedDataRecordClass/*))"!]u)
# define DEM_NUM_OF_FREEZE_FRAME_CLASS                    ([!"num:i(count(DemGeneral/DemFreezeFrameClass/*))"!]u)
# define DEM_NUM_OF_FREEZE_FRAME_REC_NUM_CLASS            ([!"num:i(count(DemGeneral/DemFreezeFrameRecNumClass/*))"!]u)
# define DEM_NUM_OF_FREEZE_FRAME_RECORD_CLASS             ([!"num:i(count(DemGeneral/DemFreezeFrameRecordClass/*))"!]u)
# define DEM_NUM_OF_CALLBACK_J1939_DTC_STATUS_CHANGED     ([!"num:i(count(DemGeneral/DemGeneralJ1939/DemCallbackJ1939DTCStatusChanged/*))"!]u)
# define DEM_NUM_OF_J1939_FREEZE_FRAME_CLASS              ([!"num:i(count(DemGeneral/DemGeneralJ1939/DemJ1939FreezeFrameClass/*))"!]u)
# define DEM_NUM_OF_SPN_CLASS                             ([!"num:i(count(DemGeneral/DemGeneralJ1939/DemSPNClass/*))"!]u)
# define DEM_NUM_OF_J1939_RATIO_CLASS                     ([!"num:i(count(DemGeneral/DemGeneralJ1939/DemJ1939RatioClass/*))"!]u)
# define DEM_NUM_OF_GROUP_OF_DTC                          ([!"num:i(count(DemGeneral/DemGroupOfDTC/*))"!]u)
# define DEM_NUM_OF_INDICATOR                             ([!"num:i(count(DemGeneral/DemIndicator/*))"!]u)
# define DEM_NUM_OF_NV_RAM_BLOCK_ID                       ([!"num:i(count(DemGeneral/DemNvRamBlockId/*))"!]u)
# define DEM_NUM_OF_OPERATION_CYCLE                       ([!"num:i(count(DemGeneral/DemOperationCycle/*))"!]u)
# define DEM_NUM_OF_RATIO_ID                              ([!"num:i(count(DemGeneral/DemRatioId/*))"!]u)
# define DEM_NUM_OF_STORAGE_CONDITION                     ([!"num:i(count(DemGeneral/DemStorageCondition/*))"!]u)
# define DEM_NUM_OF_STORAGE_CONDITION_GROUP               ([!"num:i(count(DemGeneral/DemStorageConditionGroup/*))"!]u)
# define DEM_NUM_OF_MIL_GROUP                             ([!"num:i(count(DemGeneral/DemMILGroup/*))"!]u)
# define DEM_NUM_OF_TIME_SERIES_SNAPSHOT_CLASS            ([!"num:i(count(DemGeneral/DemTimeSeriesSnapshotClass/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(DemConfigSet/DemDTCClass)"!][!//
[!LOOP "DemConfigSet/DemDTCClass/*"!][!//
[!IF "node:exists(DemFunctionalGroupIdentifier)"!][!//
# define DemConf_DemDTCClass_[!"@name"!] ([!"DemFunctionalGroupIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemConfigSet/DemDtrs/DemDtr)"!][!//
[!LOOP "DemConfigSet/DemDtrs/DemDtr/*"!][!//
[!IF "node:exists(DemDtrId)"!][!//
# define DemConf_DemDtr_[!"@name"!] ([!"DemDtrId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemConfigSet/DemEventParameter)"!][!//
[!LOOP "DemConfigSet/DemEventParameter/*"!][!//
[!IF "node:exists(DemEventId)"!][!//
# define DemConf_DemEventParameter_[!"@name"!] ([!"DemEventId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemConfigSet/DemPidClass)"!][!//
[!LOOP "DemConfigSet/DemPidClass/*"!][!//
[!IF "node:exists(DemPidIdentifier)"!][!//
# define DemConf_DemPidClass_[!"@name"!] ([!"DemPidIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemClient)"!][!//
[!LOOP "DemGeneral/DemClient/*"!][!//
[!IF "node:exists(DemClientId)"!][!//
# define DemConf_DemClient_[!"@name"!] ([!"DemClientId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemDidClass)"!][!//
[!LOOP "DemGeneral/DemDidClass/*"!][!//
[!IF "node:exists(DemDidIdentifier)"!][!//
# define DemConf_DemDidClass_[!"@name"!] ([!"DemDidIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemEnableCondition)"!][!//
[!LOOP "DemGeneral/DemEnableCondition/*"!][!//
[!IF "node:exists(DemEnableConditionId)"!][!//
# define DemConf_DemEnableCondition_[!"@name"!] ([!"DemEnableConditionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemEventMemorySet/DemUserDefinedMemory)"!][!//
[!LOOP "DemGeneral/DemEventMemorySet/DemUserDefinedMemory/*"!][!//
[!IF "node:exists(DemUserDefinedMemoryIdentifier)"!][!//
# define DemConf_DemUserDefinedMemory_[!"@name"!] ([!"DemUserDefinedMemoryIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemGeneralJ1939/DemSPNClass)"!][!//
[!LOOP "DemGeneral/DemGeneralJ1939/DemSPNClass/*"!][!//
[!IF "node:exists(DemSPNId)"!][!//
# define DemConf_DemSPNClass_[!"@name"!] ([!"DemSPNId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DemGeneral/DemStorageCondition)"!][!//
[!LOOP "DemGeneral/DemStorageCondition/*"!][!//
[!IF "node:exists(DemStorageConditionId)"!][!//
# define DemConf_DemStorageCondition_[!"@name"!] ([!"DemStorageConditionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* DEM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Dem_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
