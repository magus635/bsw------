[!SELECT "as:modconf('VTTWdg')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTWdg_Cfg.h
 *            Module: VTTWdg
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTWDG_CFG_H)
# define VTTWDG_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTWDG_CFG_MAJOR_VERSION                    (3u)
# define VTTWDG_CFG_MINOR_VERSION                    (4u)

# define VTTWDG_WDG_DEV_ERROR_DETECT                      [!IF "node:exists(WdgGeneral/WdgDevErrorDetect)"!][!IF "WdgGeneral/WdgDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTWDG_WDG_DISABLE_ALLOWED                       [!IF "node:exists(WdgGeneral/WdgDisableAllowed)"!][!IF "WdgGeneral/WdgDisableAllowed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTWDG_WDG_INDEX                                 [!IF "node:exists(WdgGeneral/WdgIndex)"!](([!"WdgGeneral/WdgIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTWDG_WDG_INITIAL_TIMEOUT                       [!IF "node:exists(WdgGeneral/WdgInitialTimeout)"!](([!"WdgGeneral/WdgInitialTimeout"!]))[!ELSE!](1.0)[!ENDIF!]
# define VTTWDG_WDG_MAX_TIMEOUT                           [!IF "node:exists(WdgGeneral/WdgMaxTimeout)"!](([!"WdgGeneral/WdgMaxTimeout"!]))[!ELSE!](0.0)[!ENDIF!]
# define VTTWDG_WDG_RUN_AREA                              [!IF "node:exists(WdgGeneral/WdgRunArea)"!][!"WdgGeneral/WdgRunArea"!][!ELSE!]RAM[!ENDIF!]
# define VTTWDG_WDG_VERSION_INFO_API                      [!IF "node:exists(WdgGeneral/WdgVersionInfoApi)"!][!IF "WdgGeneral/WdgVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTWDG_WDG_SAFE_BSW_CHECKS                       [!IF "node:exists(WdgGeneral/WdgSafeBswChecks)"!][!IF "WdgGeneral/WdgSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTWDG_WDG_TRIGGER_MODE                          [!IF "node:exists(WdgPublishedInformation/WdgTriggerMode)"!][!"WdgPublishedInformation/WdgTriggerMode"!][!ELSE!]WDG_BOTH[!ENDIF!]
# define VTTWDG_WDG_DEFAULT_MODE                          [!IF "node:exists(WdgSettingsConfig/WdgDefaultMode)"!][!"WdgSettingsConfig/WdgDefaultMode"!][!ELSE!]WDGIF_SLOW_MODE[!ENDIF!]
# define VTTWDG_WDG_TIMERRATE_FAST                        [!IF "node:exists(WdgSettingsConfig/WdgSettingsFast/WdgTimerrateFast)"!](([!"WdgSettingsConfig/WdgSettingsFast/WdgTimerrateFast"!]u))[!ELSE!](50000u)[!ENDIF!]
# define VTTWDG_WDG_TIMERRATE_SLOW                        [!IF "node:exists(WdgSettingsConfig/WdgSettingsSlow/WdgTimerrateSlow)"!](([!"WdgSettingsConfig/WdgSettingsSlow/WdgTimerrateSlow"!]u))[!ELSE!](100000u)[!ENDIF!]

#endif /* VTTWDG_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTWdg_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
