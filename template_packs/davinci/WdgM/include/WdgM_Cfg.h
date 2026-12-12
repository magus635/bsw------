[!SELECT "as:modconf('WdgM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: WdgM_Cfg.h
 *            Module: WdgM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (WDGM_CFG_H)
# define WDGM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "WdgM_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define WDGM_CFG_MAJOR_VERSION                    (6u)
# define WDGM_CFG_MINOR_VERSION                    (1u)

# define WDGM_EXPIRED_SUPERVISION_CYCLE_TOL               [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMExpiredSupervisionCycleTol)"!](([!"WdgMConfigSet/WdgMMode/WdgMExpiredSupervisionCycleTol"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_MODE_ID                                     [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMModeId)"!](([!"WdgMConfigSet/WdgMMode/WdgMModeId"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_SUPERVISION_CYCLE                           [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMSupervisionCycle)"!](([!"WdgMConfigSet/WdgMMode/WdgMSupervisionCycle"!]))[!ELSE!](0.0)[!ENDIF!]
# define WDGM_INITIAL_TRIGGER_MODE_ID                     [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMInitialTriggerModeId)"!](([!"WdgMConfigSet/WdgMMode/WdgMInitialTriggerModeId"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_MODE_CORE_ASSIGNMENT                        [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMModeCoreAssignment)"!](([!"WdgMConfigSet/WdgMMode/WdgMModeCoreAssignment"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_TICKS_PER_SECOND                            [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMTicksPerSecond)"!](([!"WdgMConfigSet/WdgMMode/WdgMTicksPerSecond"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_REPORT_STATUS_VIA_RTE                       [!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMReportStatusViaRte)"!][!IF "WdgMConfigSet/WdgMMode/WdgMReportStatusViaRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_DEV_ERROR_DETECT                            [!IF "node:exists(WdgMGeneral/WdgMDevErrorDetect)"!][!IF "WdgMGeneral/WdgMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_DEM_REPORT                                  [!IF "node:exists(WdgMGeneral/WdgMDemReport)"!][!IF "WdgMGeneral/WdgMDemReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_IMMEDIATE_RESET                             [!IF "node:exists(WdgMGeneral/WdgMImmediateReset)"!][!IF "WdgMGeneral/WdgMImmediateReset = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_OFF_MODE_ENABLED                            [!IF "node:exists(WdgMGeneral/WdgMOffModeEnabled)"!][!IF "WdgMGeneral/WdgMOffModeEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_VERSION_INFO_API                            [!IF "node:exists(WdgMGeneral/WdgMVersionInfoApi)"!][!IF "WdgMGeneral/WdgMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_DEFENSIVE_BEHAVIOR                          [!IF "node:exists(WdgMGeneral/WdgMDefensiveBehavior)"!][!IF "WdgMGeneral/WdgMDefensiveBehavior = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_USE_RTE                                     [!IF "node:exists(WdgMGeneral/WdgMUseRte)"!][!IF "WdgMGeneral/WdgMUseRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_DEM_SUPERVISION_REPORT                      [!IF "node:exists(WdgMGeneral/WdgMDemSupervisionReport)"!][!IF "WdgMGeneral/WdgMDemSupervisionReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_FIRST_CYCLE_ALIVE_COUNTER_RESET             [!IF "node:exists(WdgMGeneral/WdgMFirstCycleAliveCounterReset)"!][!IF "WdgMGeneral/WdgMFirstCycleAliveCounterReset = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_AUTOSAR_DEBUGGING                           [!IF "node:exists(WdgMGeneral/WdgMAutosarDebugging)"!][!IF "WdgMGeneral/WdgMAutosarDebugging = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_USE_OS_SUSPEND_INTERRUPT                    [!IF "node:exists(WdgMGeneral/WdgMUseOsSuspendInterrupt)"!][!IF "WdgMGeneral/WdgMUseOsSuspendInterrupt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_TIMEBASE_SOURCE                             [!IF "node:exists(WdgMGeneral/WdgMTimebaseSource)"!][!"WdgMGeneral/WdgMTimebaseSource"!][!ELSE!]WDGM_INTERNAL_SOFTWARE_TICK[!ENDIF!]
# define WDGM_SECOND_RESET_PATH                           [!IF "node:exists(WdgMGeneral/WdgMSecondResetPath)"!][!IF "WdgMGeneral/WdgMSecondResetPath = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_TICK_OVERRUN_CORRECTION                     [!IF "node:exists(WdgMGeneral/WdgMTickOverrunCorrection)"!][!IF "WdgMGeneral/WdgMTickOverrunCorrection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_ENTITY_DEACTIVATION_ENABLED                 [!IF "node:exists(WdgMGeneral/WdgMEntityDeactivationEnabled)"!][!IF "WdgMGeneral/WdgMEntityDeactivationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_USE_OS_CORE_IDENTIFICATION                  [!IF "node:exists(WdgMGeneral/WdgMUseOsCoreIdentification)"!][!IF "WdgMGeneral/WdgMUseOsCoreIdentification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGM_GENERATE_CP_ID_AS_PORT_DEFINED_ARGUMENT     [!IF "node:exists(WdgMGeneral/WdgMGenerateCPIdAsPortDefinedArgument)"!][!IF "WdgMGeneral/WdgMGenerateCPIdAsPortDefinedArgument = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_STATUS_REPORTING_MECHANISM                  [!IF "node:exists(WdgMGeneral/WdgMStatusReportingMechanism)"!][!"WdgMGeneral/WdgMStatusReportingMechanism"!][!ELSE!]WDGM_USE_MODE_SWITCH_PORTS[!ENDIF!]
# define WDGM_NOTIFY_DETECTED_VIOLATIONS                  [!IF "node:exists(WdgMGeneral/WdgMNotifyDetectedViolations)"!][!IF "WdgMGeneral/WdgMNotifyDetectedViolations = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGM_CALLER_ID                                   [!IF "node:exists(WdgMGeneral/WdgMCallerIds/WdgMCallerId)"!](([!"WdgMGeneral/WdgMCallerIds/WdgMCallerId"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGM_NUM_OF_ALIVE_SUPERVISION                    ([!"num:i(count(WdgMConfigSet/WdgMMode/WdgMAliveSupervision/*))"!]u)
# define WDGM_NUM_OF_DEADLINE_SUPERVISION                 ([!"num:i(count(WdgMConfigSet/WdgMMode/WdgMDeadlineSupervision/*))"!]u)
# define WDGM_NUM_OF_EXTERNAL_TRANSITION                  ([!"num:i(count(WdgMConfigSet/WdgMMode/WdgMExternalLogicalSupervision/WdgMExternalTransition/*))"!]u)
# define WDGM_NUM_OF_TRIGGER                              ([!"num:i(count(WdgMConfigSet/WdgMMode/WdgMTrigger/*))"!]u)
# define WDGM_NUM_OF_LOCAL_STATUS_PARAMS                  ([!"num:i(count(WdgMConfigSet/WdgMMode/WdgMLocalStatusParams/*))"!]u)
# define WDGM_NUM_OF_SUPERVISED_ENTITY                    ([!"num:i(count(WdgMGeneral/WdgMSupervisedEntity/*))"!]u)
# define WDGM_NUM_OF_WATCHDOG                             ([!"num:i(count(WdgMGeneral/WdgMWatchdog/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(WdgMConfigSet/WdgMMode/WdgMTrigger)"!][!//
[!LOOP "WdgMConfigSet/WdgMMode/WdgMTrigger/*"!][!//
[!IF "node:exists(WdgMTriggerModeId)"!][!//
# define WdgMConf_WdgMTrigger_[!"@name"!] ([!"WdgMTriggerModeId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(WdgMGeneral/WdgMSupervisedEntity)"!][!//
[!LOOP "WdgMGeneral/WdgMSupervisedEntity/*"!][!//
[!IF "node:exists(WdgMSupervisedEntityId)"!][!//
# define WdgMConf_WdgMSupervisedEntity_[!"@name"!] ([!"WdgMSupervisedEntityId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* WDGM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: WdgM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
