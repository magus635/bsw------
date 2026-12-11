[!SELECT "as:modconf('FiM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: FiM_Cfg.h
 *            Module: FiM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (FIM_CFG_H)
# define FIM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define FIM_CFG_MAJOR_VERSION                    (11u)
# define FIM_CFG_MINOR_VERSION                    (1u)

# define FIM_DATA_FIXED                                   STD_OFF
# define FIM_CYCLIC_EVENT_EVALUATION                      STD_OFF
# define FIM_VERSION_INFO_API                             [!IF "node:exists(FiMGeneral/FiMVersionInfoApi)"!][!IF "FiMGeneral/FiMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_SUPPORT_CALIBRATION                          [!IF "node:exists(FiMGeneral/FiMCalibrationSupport)"!][!IF "FiMGeneral/FiMCalibrationSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_CYCLIC_FID_CALCULATION                       [!IF "node:exists(FiMGeneral/FiMCyclicFidCalculation)"!][!IF "FiMGeneral/FiMCyclicFidCalculation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_AFFECTED_FIDS_IDENTIFICATION                 [!IF "node:exists(FiMGeneral/FiMAffectedFIDsIdentification)"!][!IF "FiMGeneral/FiMAffectedFIDsIdentification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_AVAILABILITY_SUPPORT                         [!IF "node:exists(FiMGeneral/FiMAvailabilitySupport)"!][!IF "FiMGeneral/FiMAvailabilitySupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_DEV_ERROR_DETECT                             [!IF "node:exists(FiMGeneral/FiMDevErrorDetect)"!][!IF "FiMGeneral/FiMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FIM_EVENT_UPDATE_TRIGGERED_BY_DEM                [!IF "node:exists(FiMGeneral/FiMEventUpdateTriggeredByDem)"!][!IF "FiMGeneral/FiMEventUpdateTriggeredByDem = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FIM_MAIN_FUNCTION_PERIOD                         [!IF "node:exists(FiMGeneral/FiMMainFunctionPeriod)"!](([!"FiMGeneral/FiMMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define FIM_MAX_EVENTS_PER_FID_INHIBITION_CONFIGURATION  [!IF "node:exists(FiMGeneral/FiMMaxEventsPerFidInhibitionConfiguration)"!](([!"FiMGeneral/FiMMaxEventsPerFidInhibitionConfiguration"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_MAX_FI_M_INHIBITION_CONFIGURATIONS           [!IF "node:exists(FiMGeneral/FiMMaxFiMInhibitionConfigurations)"!](([!"FiMGeneral/FiMMaxFiMInhibitionConfigurations"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_MAX_INPUT_EVENTS_PER_SUMMARY_EVENTS          [!IF "node:exists(FiMGeneral/FiMMaxInputEventsPerSummaryEvents)"!](([!"FiMGeneral/FiMMaxInputEventsPerSummaryEvents"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_MAX_SUM_EVENTS_PER_FID_INHIBITION_CONFIGURATION [!IF "node:exists(FiMGeneral/FiMMaxSumEventsPerFidInhibitionConfiguration)"!](([!"FiMGeneral/FiMMaxSumEventsPerFidInhibitionConfiguration"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_MAX_SUMMARY_EVENTS                           [!IF "node:exists(FiMGeneral/FiMMaxSummaryEvents)"!](([!"FiMGeneral/FiMMaxSummaryEvents"!]u))[!ELSE!](0u)[!ENDIF!]
# define FIM_OBD_SUPPORT                                  [!IF "node:exists(FiMGeneral/FiMOBDSupport)"!][!IF "FiMGeneral/FiMOBDSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_USE_RTE                                      [!IF "node:exists(FiMGeneral/FiMUseRte)"!][!IF "FiMGeneral/FiMUseRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FIM_OPTIMIZATION_FOR_INHIBITION_MASKS            [!IF "node:exists(FiMGeneral/FiMOptimizationForInhibitionMasks)"!][!IF "FiMGeneral/FiMOptimizationForInhibitionMasks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_SAFE_BSW_CHECKS                              [!IF "node:exists(FiMGeneral/FiMSafeBswChecks)"!][!IF "FiMGeneral/FiMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define FIM_USER_DEFINED_COMPARE_AND_SWAP                [!IF "node:exists(FiMGeneral/FiMUserDefinedCompareAndSwap)"!][!IF "FiMGeneral/FiMUserDefinedCompareAndSwap = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_MAX_HANDLED_FIDS_PER_CYCLE                   [!IF "node:exists(FiMGeneral/FiMMaxHandledFidsPerCycle)"!](([!"FiMGeneral/FiMMaxHandledFidsPerCycle"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_CALIBRATION_SUPPORT                          [!IF "node:exists(FiMGeneral/FiMCalibrationSupport)"!][!IF "FiMGeneral/FiMCalibrationSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_CALIBRATION_MAX_PENDING_FIDS_PER_EVENT       [!IF "node:exists(FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxPendingFidsPerEvent)"!](([!"FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxPendingFidsPerEvent"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_CALIBRATION_MAX_PENDING_EVENTS               [!IF "node:exists(FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxPendingEvents)"!](([!"FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxPendingEvents"!]u))[!ELSE!](1u)[!ENDIF!]
# define FIM_CALIBRATION_OF_PENDING_CONFIG_SUPPORT        [!IF "node:exists(FiMGeneral/FiMGeneralCalibration/FiMCalibrationOfPendingConfigSupport)"!][!IF "FiMGeneral/FiMGeneralCalibration/FiMCalibrationOfPendingConfigSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define FIM_CALIBRATION_MAX_AFFECTED_FID_EVENT_LINKS     [!IF "node:exists(FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxAffectedFIDEventLinks)"!](([!"FiMGeneral/FiMGeneralCalibration/FiMCalibrationMaxAffectedFIDEventLinks"!]u))[!ELSE!](0u)[!ENDIF!]
# define FIM_NUM_OF_FID                                   ([!"num:i(count(FiMConfigSet/FiMFID/*))"!]u)
# define FIM_NUM_OF_INHIBITION_CONFIGURATION              ([!"num:i(count(FiMConfigSet/FiMInhibitionConfiguration/*))"!]u)
# define FIM_NUM_OF_SUMMARY_EVENT                         ([!"num:i(count(FiMConfigSet/FiMSummaryEvent/*))"!]u)
# define FIM_NUM_OF_SATELLITE                             ([!"num:i(count(FiMConfigSet/FiMSatellite/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(FiMConfigSet/FiMFID)"!][!//
[!LOOP "FiMConfigSet/FiMFID/*"!][!//
[!IF "node:exists(FiMFunctionId)"!][!//
# define FiMConf_FiMFID_[!"@name"!] ([!"FiMFunctionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* FIM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: FiM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
