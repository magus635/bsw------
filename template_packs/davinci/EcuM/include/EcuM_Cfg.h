[!SELECT "as:modconf('EcuM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EcuM_Cfg.h
 *            Module: EcuM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ECUM_CFG_H)
# define ECUM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ECUM_CFG_MAJOR_VERSION                    (15u)
# define ECUM_CFG_MINOR_VERSION                    (0u)

# define ECUM_SLAVE_CORE_HANDLING                         [!IF "node:exists(EcuMGeneral/EcuMSlaveCoreHandling)"!][!IF "EcuMGeneral/EcuMSlaveCoreHandling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_RESETMODECOUNT                              0
# define ECUM_SCHM_START_INITIALIZATION                   [!IF "node:exists(EcuMGeneral/EcuMSchMStartInitialization)"!][!IF "EcuMGeneral/EcuMSchMStartInitialization = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_DEFERRED_BSWM_NOTIFICATION                  [!IF "node:exists(EcuMGeneral/EcuMDeferredBswMNotification)"!][!IF "EcuMGeneral/EcuMDeferredBswMNotification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_VERSION_INFO_API                            [!IF "node:exists(EcuMGeneral/EcuMVersionInfoApi)"!][!IF "EcuMGeneral/EcuMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_RESET_LOOP_DETECTION                        [!IF "node:exists(EcuMFlexGeneral/EcuMResetLoopDetection)"!][!IF "EcuMFlexGeneral/EcuMResetLoopDetection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_ALARM_CLOCK_PRESENT                         [!IF "node:exists(EcuMFlexGeneral/EcuMAlarmClockPresent)"!][!IF "EcuMFlexGeneral/EcuMAlarmClockPresent = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_MODE_HANDLING                               [!IF "node:exists(EcuMFlexGeneral/EcuMModeHandling)"!][!IF "EcuMFlexGeneral/EcuMModeHandling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_INCLUDE_NVRAM_MGR                           [!IF "node:exists(EcuMFixedGeneral/EcuMIncludeNvramMgr)"!][!IF "EcuMFixedGeneral/EcuMIncludeNvramMgr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_SHUTDOWNCAUSECOUNT                          0
# define ECUM_CONFIG_CONSISTENCY_HASH                     [!IF "node:exists(EcuMConfiguration/EcuMCommonConfiguration/EcuMConfigConsistencyHash)"!](([!"EcuMConfiguration/EcuMCommonConfiguration/EcuMConfigConsistencyHash"!]u))[!ELSE!](0u)[!ENDIF!]
# define ECUM_DEFAULT_STATE                               [!IF "node:exists(EcuMConfiguration/EcuMCommonConfiguration/EcuMDefaultShutdownTarget/EcuMDefaultState)"!][!"EcuMConfiguration/EcuMCommonConfiguration/EcuMDefaultShutdownTarget/EcuMDefaultState"!][!ELSE!]EcuMStateOff[!ENDIF!]
# define ECUM_NVRAM_READALL_TIMEOUT                       [!IF "node:exists(EcuMConfiguration/EcuMFixedConfiguration/EcuMNvramReadallTimeout)"!](([!"EcuMConfiguration/EcuMFixedConfiguration/EcuMNvramReadallTimeout"!]))[!ELSE!](60.0)[!ENDIF!]
# define ECUM_NVRAM_WRITEALL_TIMEOUT                      [!IF "node:exists(EcuMConfiguration/EcuMFixedConfiguration/EcuMNvramWriteallTimeout)"!](([!"EcuMConfiguration/EcuMFixedConfiguration/EcuMNvramWriteallTimeout"!]))[!ELSE!](60.0)[!ENDIF!]
# define ECUM_RUN_MINIMUM_DURATION                        [!IF "node:exists(EcuMConfiguration/EcuMFixedConfiguration/EcuMRunMinimumDuration)"!](([!"EcuMConfiguration/EcuMFixedConfiguration/EcuMRunMinimumDuration"!]))[!ELSE!](5.0)[!ENDIF!]
# define ECUM_NVM_CANCEL_WRITE_ALL_TIMEOUT                [!IF "node:exists(EcuMConfiguration/EcuMFixedConfiguration/EcuMNvmCancelWriteAllTimeout)"!](([!"EcuMConfiguration/EcuMFixedConfiguration/EcuMNvmCancelWriteAllTimeout"!]))[!ELSE!](60.0)[!ENDIF!]
# define ECUM_INCLUDE_COM_M                               [!IF "node:exists(EcuMFixedGeneral/EcuMIncludeComM)"!][!IF "EcuMFixedGeneral/EcuMIncludeComM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_INCLUDE_NV_M                                [!IF "node:exists(EcuMFixedGeneral/EcuMIncludeNvM)"!][!IF "EcuMFixedGeneral/EcuMIncludeNvM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_TTII_ENABLED                                [!IF "node:exists(EcuMFixedGeneral/EcuMTTIIEnabled)"!][!IF "EcuMFixedGeneral/EcuMTTIIEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_INCLUDE_RTE                                 [!IF "node:exists(EcuMFixedGeneral/EcuMIncludeRte)"!][!IF "EcuMFixedGeneral/EcuMIncludeRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_GEN_MODE_SWITCH_PORT                        [!IF "node:exists(EcuMFixedGeneral/EcuMGenModeSwitchPort)"!][!IF "EcuMFixedGeneral/EcuMGenModeSwitchPort = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_MODE_SWITCH_RTE_ACK                         [!IF "node:exists(EcuMFixedGeneral/EcuMModeSwitchRteAck)"!][!IF "EcuMFixedGeneral/EcuMModeSwitchRteAck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_INCLUDE_DEM                                 [!IF "node:exists(EcuMFixedGeneral/EcuMIncludeDem)"!][!IF "EcuMFixedGeneral/EcuMIncludeDem = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_ENABLE_DEF_BEHAVIOUR                        [!IF "node:exists(EcuMFlexGeneral/EcuMEnableDefBehaviour)"!][!IF "EcuMFlexGeneral/EcuMEnableDefBehaviour = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_DEV_ERROR_DETECT                            [!IF "node:exists(EcuMGeneral/EcuMDevErrorDetect)"!][!IF "EcuMGeneral/EcuMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ECUM_INCLUDE_DET                                 [!IF "node:exists(EcuMGeneral/EcuMIncludeDet)"!][!IF "EcuMGeneral/EcuMIncludeDet = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_MAIN_FUNCTION_PERIOD                        [!IF "node:exists(EcuMGeneral/EcuMMainFunctionPeriod)"!](([!"EcuMGeneral/EcuMMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define ECUM_ENABLE_FIX_BEHAVIOR                         [!IF "node:exists(EcuMGeneral/EcuMEnableFixBehavior)"!][!IF "EcuMGeneral/EcuMEnableFixBehavior = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_BSW_CORE_ID                                 [!IF "node:exists(EcuMGeneral/EcuMBswCoreId)"!](([!"EcuMGeneral/EcuMBswCoreId"!]u))[!ELSE!](0u)[!ENDIF!]
# define ECUM_NON_CHANNEL_WAKEUP_IN_RUN                   [!IF "node:exists(EcuMGeneral/EcuMNonChannelWakeupInRun)"!][!IF "EcuMGeneral/EcuMNonChannelWakeupInRun = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_SAFE_BSW_CHECKS                             [!IF "node:exists(EcuMGeneral/EcuMSafeBswChecks)"!][!IF "EcuMGeneral/EcuMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_OUT_OF_BOUNDS_WRITE_SANITIZER               [!IF "node:exists(EcuMGeneral/EcuMGeneration/EcuMOutOfBoundsWriteSanitizer)"!][!IF "EcuMGeneral/EcuMGeneration/EcuMOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_OUT_OF_BOUNDS_READ_SANITIZER                [!IF "node:exists(EcuMGeneral/EcuMGeneration/EcuMOutOfBoundsReadSanitizer)"!][!IF "EcuMGeneral/EcuMGeneration/EcuMOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_INTERFACES_FOR_DEACTIVATED_DATA             [!IF "node:exists(EcuMGeneral/EcuMGeneration/EcuMInterfacesForDeactivatedData)"!][!IF "EcuMGeneral/EcuMGeneration/EcuMInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ECUM_NUM_OF_DRIVER_INIT_ITEM                     ([!"num:i(count(EcuMConfiguration/EcuMCommonConfiguration/EcuMDriverInitListOne/EcuMDriverInitItem/*))"!]u)
# define ECUM_NUM_OF_SLEEP_MODE                           ([!"num:i(count(EcuMConfiguration/EcuMCommonConfiguration/EcuMSleepMode/*))"!]u)
# define ECUM_NUM_OF_WAKEUP_SOURCE                        ([!"num:i(count(EcuMConfiguration/EcuMCommonConfiguration/EcuMWakeupSource/*))"!]u)
# define ECUM_NUM_OF_FIXED_USER_CONFIG                    ([!"num:i(count(EcuMConfiguration/EcuMFixedConfiguration/EcuMFixedUserConfig/*))"!]u)
# define ECUM_NUM_OF_TTII                                 ([!"num:i(count(EcuMConfiguration/EcuMFixedConfiguration/EcuMTTII/*))"!]u)
# define ECUM_NUM_OF_ALARM_CLOCK                          ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMAlarmClock/*))"!]u)
# define ECUM_NUM_OF_FLEX_USER_CONFIG                     ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMFlexUserConfig/*))"!]u)
# define ECUM_NUM_OF_RESET_MODE                           ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMResetMode/*))"!]u)
# define ECUM_NUM_OF_SHUTDOWN_CAUSE                       ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownCause/*))"!]u)
# define ECUM_NUM_OF_SHUTDOWN_TARGET                      ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownTarget/*))"!]u)
# define ECUM_NUM_OF_DRIVER_INIT_LIST_BSW_M               ([!"num:i(count(EcuMConfiguration/EcuMFlexConfiguration/EcuMDriverInitListBswM/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(EcuMConfiguration/EcuMCommonConfiguration/EcuMSleepMode)"!][!//
[!LOOP "EcuMConfiguration/EcuMCommonConfiguration/EcuMSleepMode/*"!][!//
[!IF "node:exists(EcuMSleepModeId)"!][!//
# define EcuMConf_EcuMSleepMode_[!"@name"!] ([!"EcuMSleepModeId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(EcuMConfiguration/EcuMCommonConfiguration/EcuMWakeupSource)"!][!//
[!LOOP "EcuMConfiguration/EcuMCommonConfiguration/EcuMWakeupSource/*"!][!//
[!IF "node:exists(EcuMWakeupSourceId)"!][!//
# define EcuMConf_EcuMWakeupSource_[!"@name"!] ([!"EcuMWakeupSourceId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(EcuMConfiguration/EcuMFlexConfiguration/EcuMAlarmClock)"!][!//
[!LOOP "EcuMConfiguration/EcuMFlexConfiguration/EcuMAlarmClock/*"!][!//
[!IF "node:exists(EcuMAlarmClockId)"!][!//
# define EcuMConf_EcuMAlarmClock_[!"@name"!] ([!"EcuMAlarmClockId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(EcuMConfiguration/EcuMFlexConfiguration/EcuMResetMode)"!][!//
[!LOOP "EcuMConfiguration/EcuMFlexConfiguration/EcuMResetMode/*"!][!//
[!IF "node:exists(EcuMResetModeId)"!][!//
# define EcuMConf_EcuMResetMode_[!"@name"!] ([!"EcuMResetModeId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownCause)"!][!//
[!LOOP "EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownCause/*"!][!//
[!IF "node:exists(EcuMShutdownCauseId)"!][!//
# define EcuMConf_EcuMShutdownCause_[!"@name"!] ([!"EcuMShutdownCauseId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownTarget)"!][!//
[!LOOP "EcuMConfiguration/EcuMFlexConfiguration/EcuMShutdownTarget/*"!][!//
[!IF "node:exists(EcuMShutdownTargetId)"!][!//
# define EcuMConf_EcuMShutdownTarget_[!"@name"!] ([!"EcuMShutdownTargetId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* ECUM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: EcuM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
