[!SELECT "as:modconf('VTTIcu')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTIcu_Cfg.h
 *            Module: VTTIcu
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTICU_CFG_H)
# define VTTICU_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTICU_CFG_MAJOR_VERSION                    (2u)
# define VTTICU_CFG_MINOR_VERSION                    (6u)

# define VTTICU_ICU_MAX_CHANNEL                           [!IF "node:exists(IcuConfigSet/IcuMaxChannel)"!](([!"IcuConfigSet/IcuMaxChannel"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTICU_ICU_DEV_ERROR_DETECT                      [!IF "node:exists(IcuGeneral/IcuDevErrorDetect)"!][!IF "IcuGeneral/IcuDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_INDEX                                 [!IF "node:exists(IcuGeneral/IcuIndex)"!](([!"IcuGeneral/IcuIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTICU_ICU_REPORT_WAKEUP_SOURCE                  [!IF "node:exists(IcuGeneral/IcuReportWakeupSource)"!][!IF "IcuGeneral/IcuReportWakeupSource = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTICU_ICU_SAFE_BSW_CHECKS                       [!IF "node:exists(IcuGeneral/IcuSafeBswChecks)"!][!IF "IcuGeneral/IcuSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTICU_ICU_DE_INIT_API                           [!IF "node:exists(IcuOptionalApis/IcuDeInitApi)"!][!IF "IcuOptionalApis/IcuDeInitApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_DISABLE_WAKEUP_API                    [!IF "node:exists(IcuOptionalApis/IcuDisableWakeupApi)"!][!IF "IcuOptionalApis/IcuDisableWakeupApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_EDGE_COUNT_API                        [!IF "node:exists(IcuOptionalApis/IcuEdgeCountApi)"!][!IF "IcuOptionalApis/IcuEdgeCountApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_EDGE_DETECT_API                       [!IF "node:exists(IcuOptionalApis/IcuEdgeDetectApi)"!][!IF "IcuOptionalApis/IcuEdgeDetectApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_ENABLE_WAKEUP_API                     [!IF "node:exists(IcuOptionalApis/IcuEnableWakeupApi)"!][!IF "IcuOptionalApis/IcuEnableWakeupApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_GET_DUTY_CYCLE_VALUES_API             [!IF "node:exists(IcuOptionalApis/IcuGetDutyCycleValuesApi)"!][!IF "IcuOptionalApis/IcuGetDutyCycleValuesApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_GET_INPUT_STATE_API                   [!IF "node:exists(IcuOptionalApis/IcuGetInputStateApi)"!][!IF "IcuOptionalApis/IcuGetInputStateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_GET_TIME_ELAPSED_API                  [!IF "node:exists(IcuOptionalApis/IcuGetTimeElapsedApi)"!][!IF "IcuOptionalApis/IcuGetTimeElapsedApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_GET_VERSION_INFO_API                  [!IF "node:exists(IcuOptionalApis/IcuGetVersionInfoApi)"!][!IF "IcuOptionalApis/IcuGetVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTICU_ICU_SET_MODE_API                          [!IF "node:exists(IcuOptionalApis/IcuSetModeApi)"!][!IF "IcuOptionalApis/IcuSetModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_SIGNAL_MEASUREMENT_API                [!IF "node:exists(IcuOptionalApis/IcuSignalMeasurementApi)"!][!IF "IcuOptionalApis/IcuSignalMeasurementApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_TIMESTAMP_API                         [!IF "node:exists(IcuOptionalApis/IcuTimestampApi)"!][!IF "IcuOptionalApis/IcuTimestampApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTICU_ICU_WAKEUP_FUNCTIONALITY_API              [!IF "node:exists(IcuOptionalApis/IcuWakeupFunctionalityApi)"!][!IF "IcuOptionalApis/IcuWakeupFunctionalityApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTICU_NUM_OF_ICU_CHANNEL                        ([!"num:i(count(IcuConfigSet/IcuChannel/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(IcuConfigSet/IcuChannel)"!][!//
[!LOOP "IcuConfigSet/IcuChannel/*"!][!//
[!IF "node:exists(IcuChannelId)"!][!//
# define VTTIcuConf_IcuChannel_[!"@name"!] ([!"IcuChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTICU_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTIcu_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
