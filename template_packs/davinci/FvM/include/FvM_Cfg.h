[!SELECT "as:modconf('FvM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: FvM_Cfg.h
 *            Module: FvM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (FVM_CFG_H)
# define FVM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "FvM_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define FVM_CFG_MAJOR_VERSION                    (11u)
# define FVM_CFG_MINOR_VERSION                    (4u)

# define FVM_DEV_ERROR_DETECT                             [!IF "node:exists(FvMGeneral/FvMDevErrorDetect)"!][!IF "FvMGeneral/FvMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FVM_DEV_ERROR_REPORT                             [!IF "node:exists(FvMGeneral/FvMDevErrorDetect)"!][!IF "FvMGeneral/FvMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FVM_VERSION_INFO_API                             [!IF "node:exists(FvMGeneral/FvMVersionInfoApi)"!][!IF "FvMGeneral/FvMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_TX_USE_DEFAULT_FRESHNESS_VALUE_DURING_START_UP [!IF "node:exists(FvMJasparGeneral/FvMTxUseDefaultFreshnessValueDuringStartUp)"!][!IF "FvMJasparGeneral/FvMTxUseDefaultFreshnessValueDuringStartUp = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_RETURN_VALUE_FOR_SAME_TRIP_RESET_COUNTER_SYNC_MESSAGE [!IF "node:exists(FvMJasparGeneral/FvMReturnValueForSameTripResetCounterSyncMessage)"!][!"FvMJasparGeneral/FvMReturnValueForSameTripResetCounterSyncMessage"!][!ELSE!]E_OK[!ENDIF!]
# define FVM_SET_CNT_VALUES_TO_FAILURE_DETECTION_STATE    [!IF "node:exists(FvMJasparGeneral/FvMSyncTimeout/FvMSetCntValuesToFailureDetectionState)"!][!IF "FvMJasparGeneral/FvMSyncTimeout/FvMSetCntValuesToFailureDetectionState = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_START_UP_ACCEPTANCE_TIME                     [!IF "node:exists(FvMGeneral/FvMStartUpAcceptanceTime)"!](([!"FvMGeneral/FvMStartUpAcceptanceTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define FVM_MAIN_FUNCTION_PERIOD                         [!IF "node:exists(FvMGeneral/FvMMainFunctionPeriod)"!](([!"FvMGeneral/FvMMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define FVM_SAFE_BSW_CHECKS                              [!IF "node:exists(FvMGeneral/FvMSafeBswChecks)"!][!IF "FvMGeneral/FvMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FVM_TRIP_COUNTER_BIT_SIZE                        [!IF "node:exists(FvMJasparGeneral/FvMTripCounterBitSize)"!](([!"FvMJasparGeneral/FvMTripCounterBitSize"!]u))[!ELSE!](16u)[!ENDIF!]
# define FVM_RESET_COUNTER_BIT_SIZE                       [!IF "node:exists(FvMJasparGeneral/FvMResetCounterBitSize)"!](([!"FvMJasparGeneral/FvMResetCounterBitSize"!]u))[!ELSE!](20u)[!ENDIF!]
# define FVM_CLEAR_ACCEPTANCE_WINDOW                      [!IF "node:exists(FvMJasparGeneral/FvMClearAcceptanceWindow)"!](([!"FvMJasparGeneral/FvMClearAcceptanceWindow"!]u))[!ELSE!](0u)[!ENDIF!]
# define FVM_ENABLE_DEVELOPMENT_MODE                      [!IF "node:exists(FvMJasparGeneral/FvMEnableDevelopmentMode)"!][!IF "FvMJasparGeneral/FvMEnableDevelopmentMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_USE_DEFAULT_VALUES_IF_OUT_OF_SYNC_AFTER_START_UP_TIME [!IF "node:exists(FvMJasparGeneral/FvMUseDefaultValuesIfOutOfSyncAfterStartUpTime)"!][!IF "FvMJasparGeneral/FvMUseDefaultValuesIfOutOfSyncAfterStartUpTime = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_RECEPTION_TIMEOUT_FOR_TRANSMISSION           [!IF "node:exists(FvMJasparGeneral/FvMReceptionTimeoutForTransmission)"!](([!"FvMJasparGeneral/FvMReceptionTimeoutForTransmission"!]))[!ELSE!](1.0)[!ENDIF!]
# define FVM_MASTER_RESET_COUNTER_CYCLE_TIME              [!IF "node:exists(FvMJasparGeneral/FvMMasterResetCounterCycleTime)"!](([!"FvMJasparGeneral/FvMMasterResetCounterCycleTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define FVM_RETURN_VALUE_FOR_SAME_TRIP_COUNTER_SYNC_MESSAGE [!IF "node:exists(FvMJasparGeneral/FvMReturnValueForSameTripCounterSyncMessage)"!][!"FvMJasparGeneral/FvMReturnValueForSameTripCounterSyncMessage"!][!ELSE!]E_OK[!ENDIF!]
# define FVM_COMPARE_LESSER_CANDIDATE_FIRST               [!IF "node:exists(FvMJasparGeneral/FvMCompareLesserCandidateFirst)"!][!IF "FvMJasparGeneral/FvMCompareLesserCandidateFirst = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FVM_RESET_TIMER_BEFORE_VERIFICATION              [!IF "node:exists(FvMJasparGeneral/FvMResetTimerBeforeVerification)"!][!IF "FvMJasparGeneral/FvMResetTimerBeforeVerification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_SYNC_MESSAGE_RECEPTION_TIMEOUT               [!IF "node:exists(FvMJasparGeneral/FvMSyncTimeout/FvMSyncMessageReceptionTimeout)"!](([!"FvMJasparGeneral/FvMSyncTimeout/FvMSyncMessageReceptionTimeout"!]))[!ELSE!](0.0)[!ENDIF!]
# define FVM_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY      [!IF "node:exists(FvMGeneration/FvMOutOfBoundsWriteProtectionStrategy)"!][!"FvMGeneration/FvMOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define FVM_OUT_OF_BOUNDS_WRITE_SANITIZER                [!IF "node:exists(FvMGeneration/FvMOutOfBoundsWriteSanitizer)"!][!IF "FvMGeneration/FvMOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_OUT_OF_BOUNDS_READ_SANITIZER                 [!IF "node:exists(FvMGeneration/FvMOutOfBoundsReadSanitizer)"!][!IF "FvMGeneration/FvMOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_SHORT_SYMBOLS                                [!IF "node:exists(FvMGeneration/FvMShortSymbols)"!][!IF "FvMGeneration/FvMShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_INTERFACES_FOR_DEACTIVATED_DATA              [!IF "node:exists(FvMGeneration/FvMInterfacesForDeactivatedData)"!][!IF "FvMGeneration/FvMInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_REFERRING_KEYS_IN_COMMENTS                   [!IF "node:exists(FvMGeneration/FvMReferringKeysInComments)"!][!IF "FvMGeneration/FvMReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FVM_NUM_OF_FRESHNESS_VALUE_RX_PROCESSING         ([!"num:i(count(FvMFreshnessValueRxProcessing/*))"!]u)
# define FVM_NUM_OF_FRESHNESS_VALUE_TX_PROCESSING         ([!"num:i(count(FvMFreshnessValueTxProcessing/*))"!]u)

#endif /* FVM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: FvM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
