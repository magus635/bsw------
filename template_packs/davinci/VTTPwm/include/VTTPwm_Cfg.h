[!SELECT "as:modconf('VTTPwm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTPwm_Cfg.h
 *            Module: VTTPwm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTPWM_CFG_H)
# define VTTPWM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTPWM_CFG_MAJOR_VERSION                    (2u)
# define VTTPWM_CFG_MINOR_VERSION                    (7u)

# define VTTPWM_PWM_DE_INIT_API                           [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmDeInitApi)"!][!IF "PwmConfigurationOfOptApiServices/PwmDeInitApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_GET_OUTPUT_STATE                      [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmGetOutputState)"!][!IF "PwmConfigurationOfOptApiServices/PwmGetOutputState = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_SET_DUTY_CYCLE                        [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmSetDutyCycle)"!][!IF "PwmConfigurationOfOptApiServices/PwmSetDutyCycle = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_SET_OUTPUT_TO_IDLE                    [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmSetOutputToIdle)"!][!IF "PwmConfigurationOfOptApiServices/PwmSetOutputToIdle = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_SET_PERIOD_AND_DUTY                   [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmSetPeriodAndDuty)"!][!IF "PwmConfigurationOfOptApiServices/PwmSetPeriodAndDuty = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_VERSION_INFO_API                      [!IF "node:exists(PwmConfigurationOfOptApiServices/PwmVersionInfoApi)"!][!IF "PwmConfigurationOfOptApiServices/PwmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTPWM_PWM_DEV_EROR_DETECT                       [!IF "node:exists(PwmGeneral/PwmDevErorDetect)"!][!IF "PwmGeneral/PwmDevErorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_DUTYCYCLE_UPDATED_ENDPERIOD           [!IF "node:exists(PwmGeneral/PwmDutycycleUpdatedEndperiod)"!][!IF "PwmGeneral/PwmDutycycleUpdatedEndperiod = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_INDEX                                 [!IF "node:exists(PwmGeneral/PwmIndex)"!](([!"PwmGeneral/PwmIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTPWM_PWM_NOTIFICATION_SUPPORTED                [!IF "node:exists(PwmGeneral/PwmNotificationSupported)"!][!IF "PwmGeneral/PwmNotificationSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_PERIOD_UPDATED_ENDPERIOD              [!IF "node:exists(PwmGeneral/PwmPeriodUpdatedEndperiod)"!][!IF "PwmGeneral/PwmPeriodUpdatedEndperiod = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPWM_PWM_SAFE_BSW_CHECKS                       [!IF "node:exists(PwmGeneral/PwmSafeBswChecks)"!][!IF "PwmGeneral/PwmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTPWM_NUM_OF_PWM_CHANNEL                        ([!"num:i(count(PwmChannelConfigSet/PwmChannel/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(PwmChannelConfigSet/PwmChannel)"!][!//
[!LOOP "PwmChannelConfigSet/PwmChannel/*"!][!//
[!IF "node:exists(PwmChannelId)"!][!//
# define VTTPwmConf_PwmChannel_[!"@name"!] ([!"PwmChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTPWM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTPwm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
