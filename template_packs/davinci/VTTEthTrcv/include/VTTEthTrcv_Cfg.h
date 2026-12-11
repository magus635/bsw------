[!SELECT "as:modconf('VTTEthTrcv')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTEthTrcv_Cfg.h
 *            Module: VTTEthTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTETHTRCV_CFG_H)
# define VTTETHTRCV_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTETHTRCV_CFG_MAJOR_VERSION                    (9u)
# define VTTETHTRCV_CFG_MINOR_VERSION                    (0u)

# define VTTETHTRCV_ETH_TRCV_DEV_ERROR_DETECT             [!IF "node:exists(EthTrcvGeneral/EthTrcvDevErrorDetect)"!][!IF "EthTrcvGeneral/EthTrcvDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_GET_BAUD_RATE_API            [!IF "node:exists(EthTrcvGeneral/EthTrcvGetBaudRateApi)"!][!IF "EthTrcvGeneral/EthTrcvGetBaudRateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_GET_DUPLEX_MODE_API          [!IF "node:exists(EthTrcvGeneral/EthTrcvGetDuplexModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetDuplexModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_GET_LINK_STATE_API           [!IF "node:exists(EthTrcvGeneral/EthTrcvGetLinkStateApi)"!][!IF "EthTrcvGeneral/EthTrcvGetLinkStateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_GET_TRANSCEIVER_MODE_API     [!IF "node:exists(EthTrcvGeneral/EthTrcvGetTransceiverModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetTransceiverModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_MAX_TRCVS_SUPPORTED          [!IF "node:exists(EthTrcvGeneral/EthTrcvMaxTrcvsSupported)"!](([!"EthTrcvGeneral/EthTrcvMaxTrcvsSupported"!]u))[!ELSE!](1u)[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_SET_TRANSCEIVER_MODE_API     [!IF "node:exists(EthTrcvGeneral/EthTrcvSetTransceiverModeApi)"!][!IF "EthTrcvGeneral/EthTrcvSetTransceiverModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_START_AUTO_NEGOTIATION_API   [!IF "node:exists(EthTrcvGeneral/EthTrcvStartAutoNegotiationApi)"!][!IF "EthTrcvGeneral/EthTrcvStartAutoNegotiationApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_VERSION_INFO_API             [!IF "node:exists(EthTrcvGeneral/EthTrcvVersionInfoApi)"!][!IF "EthTrcvGeneral/EthTrcvVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_ENABLE_API_OPTIMIZATION      [!IF "node:exists(EthTrcvGeneral/EthTrcvEnableApiOptimization)"!][!IF "EthTrcvGeneral/EthTrcvEnableApiOptimization = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_VERSION_INFO_API_MACRO       [!IF "node:exists(EthTrcvGeneral/EthTrcvVersionInfoApiMacro)"!][!IF "EthTrcvGeneral/EthTrcvVersionInfoApiMacro = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_INDEX                        [!IF "node:exists(EthTrcvGeneral/EthTrcvIndex)"!](([!"EthTrcvGeneral/EthTrcvIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_RUNTIME_MEASUREMENT_SUPPORT  [!IF "node:exists(EthTrcvGeneral/EthTrcvRuntimeMeasurementSupport)"!][!IF "EthTrcvGeneral/EthTrcvRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_GET_TRANSCEIVER_WAKEUP_MODE_API [!IF "node:exists(EthTrcvGeneral/EthTrcvGetTransceiverWakeupModeApi)"!][!IF "EthTrcvGeneral/EthTrcvGetTransceiverWakeupModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_MAIN_FUNCTION_PERIOD         [!IF "node:exists(EthTrcvGeneral/EthTrcvMainFunctionPeriod)"!](([!"EthTrcvGeneral/EthTrcvMainFunctionPeriod"!]))[!ELSE!](0.02)[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_WAKE_UP_SUPPORT              [!IF "node:exists(EthTrcvGeneral/EthTrcvWakeUpSupport)"!][!"EthTrcvGeneral/EthTrcvWakeUpSupport"!][!ELSE!]ETHTRCV_WAKEUP_NOT_SUPPORTED[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_MAC_SEC_API                  [!IF "node:exists(EthTrcvGeneral/EthTrcvMacSecApi)"!][!IF "EthTrcvGeneral/EthTrcvMacSecApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETHTRCV_ETH_TRCV_RUN_CABLE_DIAGNOSTIC_API     [!IF "node:exists(EthTrcvGeneral/EthTrcvRunCableDiagnosticApi)"!][!IF "EthTrcvGeneral/EthTrcvRunCableDiagnosticApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETHTRCV_NUM_OF_ETH_TRCV_CONFIG                ([!"num:i(count(EthTrcvConfigSet/EthTrcvConfig/*))"!]u)

#endif /* VTTETHTRCV_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTEthTrcv_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
