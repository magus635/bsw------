[!SELECT "as:modconf('VTTGpt')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTGpt_Cfg.h
 *            Module: VTTGpt
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTGPT_CFG_H)
# define VTTGPT_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTGPT_CFG_MAJOR_VERSION                    (2u)
# define VTTGPT_CFG_MINOR_VERSION                    (7u)

# define VTTGPT_GPT_DEINIT_API                            [!IF "node:exists(GptConfigurationOfOptApiServices/GptDeinitApi)"!][!IF "GptConfigurationOfOptApiServices/GptDeinitApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_ENABLE_DISABLE_NOTIFICATION_API       [!IF "node:exists(GptConfigurationOfOptApiServices/GptEnableDisableNotificationApi)"!][!IF "GptConfigurationOfOptApiServices/GptEnableDisableNotificationApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_TIME_ELAPSED_API                      [!IF "node:exists(GptConfigurationOfOptApiServices/GptTimeElapsedApi)"!][!IF "GptConfigurationOfOptApiServices/GptTimeElapsedApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_TIME_REMAINING_API                    [!IF "node:exists(GptConfigurationOfOptApiServices/GptTimeRemainingApi)"!][!IF "GptConfigurationOfOptApiServices/GptTimeRemainingApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_VERSION_INFO_API                      [!IF "node:exists(GptConfigurationOfOptApiServices/GptVersionInfoApi)"!][!IF "GptConfigurationOfOptApiServices/GptVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTGPT_GPT_WAKEUP_FUNCTIONALITY_API              [!IF "node:exists(GptConfigurationOfOptApiServices/GptWakeupFunctionalityApi)"!][!IF "GptConfigurationOfOptApiServices/GptWakeupFunctionalityApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_DEV_ERROR_DETECT                      [!IF "node:exists(GptDriverConfiguration/GptDevErrorDetect)"!][!IF "GptDriverConfiguration/GptDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTGPT_GPT_REPORT_WAKEUP_SOURCE                  [!IF "node:exists(GptDriverConfiguration/GptReportWakeupSource)"!][!IF "GptDriverConfiguration/GptReportWakeupSource = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTGPT_GPT_SAFE_BSW_CHECKS                       [!IF "node:exists(GptDriverConfiguration/GptSafeBswChecks)"!][!IF "GptDriverConfiguration/GptSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTGPT_NUM_OF_GPT_CHANNEL_CONFIGURATION          ([!"num:i(count(GptChannelConfigSet/GptChannelConfiguration/*))"!]u)
# define VTTGPT_NUM_OF_GPT_CLOCK_REFERENCE_POINT          ([!"num:i(count(GptDriverConfiguration/GptClockReferencePoint/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(GptChannelConfigSet/GptChannelConfiguration)"!][!//
[!LOOP "GptChannelConfigSet/GptChannelConfiguration/*"!][!//
[!IF "node:exists(GptChannelId)"!][!//
# define VTTGptConf_GptChannelConfiguration_[!"@name"!] ([!"GptChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTGPT_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTGpt_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
