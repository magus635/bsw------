[!SELECT "as:modconf('EthTrcv')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EthTrcv_Cfg.h
 *            Module: EthTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ETHTRCV_CFG_H)
# define ETHTRCV_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ETHTRCV_CFG_MAJOR_VERSION                    (5u)
# define ETHTRCV_CFG_MINOR_VERSION                    (0u)

# define ETHTRCV_DEV_ERROR_DETECT                         [!IF "node:exists(EthTrcvGeneral/EthTrcvDevErrorDetect)"!][!IF "EthTrcvGeneral/EthTrcvDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_GET_BAUD_RATE_API                        [!IF "node:exists(EthTrcvGeneral/EthTrcvGetBaudRateApi)"!][!IF "EthTrcvGeneral/EthTrcvGetBaudRateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_GET_DUPLEX_MODE_API                      [!IF "node:exists(EthTrcvGeneral/EthTrcvGetDuplexModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetDuplexModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_GET_LINK_STATE_API                       [!IF "node:exists(EthTrcvGeneral/EthTrcvGetLinkStateApi)"!][!IF "EthTrcvGeneral/EthTrcvGetLinkStateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_GET_TRANSCEIVER_MODE_API                 [!IF "node:exists(EthTrcvGeneral/EthTrcvGetTransceiverModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetTransceiverModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_MAX_TRCVS_SUPPORTED                      [!IF "node:exists(EthTrcvGeneral/EthTrcvMaxTrcvsSupported)"!](([!"EthTrcvGeneral/EthTrcvMaxTrcvsSupported"!]u))[!ELSE!](1u)[!ENDIF!]
# define ETHTRCV_SET_TRANSCEIVER_MODE_API                 [!IF "node:exists(EthTrcvGeneral/EthTrcvSetTransceiverModeApi)"!][!IF "EthTrcvGeneral/EthTrcvSetTransceiverModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_START_AUTO_NEGOTIATION_API               [!IF "node:exists(EthTrcvGeneral/EthTrcvStartAutoNegotiationApi)"!][!IF "EthTrcvGeneral/EthTrcvStartAutoNegotiationApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_VERSION_INFO_API                         [!IF "node:exists(EthTrcvGeneral/EthTrcvVersionInfoApi)"!][!IF "EthTrcvGeneral/EthTrcvVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTRCV_VERSION_INFO_API_MACRO                   [!IF "node:exists(EthTrcvGeneral/EthTrcvVersionInfoApiMacro)"!][!IF "EthTrcvGeneral/EthTrcvVersionInfoApiMacro = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTRCV_INDEX                                    [!IF "node:exists(EthTrcvGeneral/EthTrcvIndex)"!](([!"EthTrcvGeneral/EthTrcvIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define ETHTRCV_RUNTIME_MEASUREMENT_SUPPORT              [!IF "node:exists(EthTrcvGeneral/EthTrcvRuntimeMeasurementSupport)"!][!IF "EthTrcvGeneral/EthTrcvRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTRCV_WAKE_UP_SUPPORT                          [!IF "node:exists(EthTrcvGeneral/EthTrcvWakeUpSupport)"!][!"EthTrcvGeneral/EthTrcvWakeUpSupport"!][!ELSE!]ETHTRCV_WAKEUP_NOT_SUPPORTED[!ENDIF!]
# define ETHTRCV_GET_TRANSCEIVER_WAKEUP_MODE_API          [!IF "node:exists(EthTrcvGeneral/EthTrcvGetTransceiverWakeupModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetTransceiverWakeupModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTRCV_HW_ACCESS_LOOP_COUNT                     [!IF "node:exists(EthTrcvGeneral/EthTrcvHwAccessLoopCount)"!](([!"EthTrcvGeneral/EthTrcvHwAccessLoopCount"!]u))[!ELSE!](0u)[!ENDIF!]
# define ETHTRCV_SAFE_BSW_CHECKS                          [!IF "node:exists(EthTrcvGeneral/EthTrcvSafeBswChecks)"!][!IF "EthTrcvGeneral/EthTrcvSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTRCV_CABLE_DIAG_LOOP_COUNT                    [!IF "node:exists(EthTrcvGeneral/EthTrcvCableDiagLoopCount)"!](([!"EthTrcvGeneral/EthTrcvCableDiagLoopCount"!]u))[!ELSE!](10000u)[!ENDIF!]
# define ETHTRCV_MAIN_FUNCTION_PERIOD                     [!IF "node:exists(EthTrcvGeneral/EthTrcvMainFunctionPeriod)"!](([!"EthTrcvGeneral/EthTrcvMainFunctionPeriod"!]))[!ELSE!](0.02)[!ENDIF!]
# define ETHTRCV_MAIN_FUNCTION_LINK_HANDLING_PERIOD       [!IF "node:exists(EthTrcvGeneral/EthTrcvMainFunctionLinkHandlingPeriod)"!](([!"EthTrcvGeneral/EthTrcvMainFunctionLinkHandlingPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define ETHTRCV_HW_ACCESS_MONITOR_PERIOD                 [!IF "node:exists(EthTrcvGeneral/EthTrcvHwAccessMonitorPeriod)"!](([!"EthTrcvGeneral/EthTrcvHwAccessMonitorPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define ETHTRCV_WAKE_UP_REASON_PERIOD                    [!IF "node:exists(EthTrcvGeneral/EthTrcvWakeUpReasonPeriod)"!](([!"EthTrcvGeneral/EthTrcvWakeUpReasonPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define ETHTRCV_HW_ACCESS_MONITOR_FAILURE_DEBOUNCE_VALUE [!IF "node:exists(EthTrcvGeneral/EthTrcvHwAccessMonitorFailureDebounceValue)"!](([!"EthTrcvGeneral/EthTrcvHwAccessMonitorFailureDebounceValue"!]u))[!ELSE!](0u)[!ENDIF!]
# define ETHTRCV_HW_ACCESS_MONITOR_RECOVERY_DEBOUNCE_VALUE [!IF "node:exists(EthTrcvGeneral/EthTrcvHwAccessMonitorRecoveryDebounceValue)"!](([!"EthTrcvGeneral/EthTrcvHwAccessMonitorRecoveryDebounceValue"!]u))[!ELSE!](0u)[!ENDIF!]
# define ETHTRCV_NUM_OF_CONFIG                            ([!"num:i(count(EthTrcvConfigSet/EthTrcvConfig/*))"!]u)

#endif /* ETHTRCV_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: EthTrcv_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
