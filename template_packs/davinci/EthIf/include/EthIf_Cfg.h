[!SELECT "as:modconf('EthIf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EthIf_Cfg.h
 *            Module: EthIf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ETHIF_CFG_H)
# define ETHIF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ETHIF_CFG_MAJOR_VERSION                    (18u)
# define ETHIF_CFG_MINOR_VERSION                    (7u)

# define ETHIF_AR_4_1_1                                   (0u)
# define ETHIF_AR_4_3_0                                   (1u)
# define ETHIF_AR_23_11                                   (2u)
# define ETHIF_DEV_ERROR_DETECT                           [!IF "node:exists(EthIfGeneral/EthIfDevErrorDetect)"!][!IF "EthIfGeneral/EthIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_DEV_ERROR_REPORT                           [!IF "node:exists(EthIfGeneral/EthIfDevErrorDetect)"!][!IF "EthIfGeneral/EthIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_ENABLE_RX_INTERRUPT                        [!IF "node:exists(EthIfGeneral/EthIfEnableRxInterrupt)"!][!IF "EthIfGeneral/EthIfEnableRxInterrupt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_ENABLE_TX_INTERRUPT                        [!IF "node:exists(EthIfGeneral/EthIfEnableTxInterrupt)"!][!IF "EthIfGeneral/EthIfEnableTxInterrupt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_VERSION_INFO_API                           [!IF "node:exists(EthIfGeneral/EthIfVersionInfoApi)"!][!IF "EthIfGeneral/EthIfVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_ENABLE_MAIN_FUNCTION_STATE                 [!IF "node:exists(EthIfGeneral/EthIfEnableMainFunctionState)"!][!IF "EthIfGeneral/EthIfEnableMainFunctionState = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_ENABLE_SIGNAL_QUALITY_API                  [!IF "node:exists(EthIfGeneral/EthIfEnableSignalQualityApi)"!][!IF "EthIfGeneral/EthIfEnableSignalQualityApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_ENABLE_ZERO_COPY_EXTENSIONS                [!IF "node:exists(EthIfGeneral/EthIfEnableZeroCopyExtensions)"!][!IF "EthIfGeneral/EthIfEnableZeroCopyExtensions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_ENABLE_HEADER_ACCESS_API                   [!IF "node:exists(EthIfGeneral/EthIfEnableHeaderAccessApi)"!][!IF "EthIfGeneral/EthIfEnableHeaderAccessApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_GLOBAL_TIME_SUPPORT                        [!IF "node:exists(EthIfGeneral/EthIfGlobalTimeSupport)"!][!IF "EthIfGeneral/EthIfGlobalTimeSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_WAKEUP_SUPPORT                             [!IF "node:exists(EthIfGeneral/EthIfWakeupSupport)"!][!IF "EthIfGeneral/EthIfWakeupSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_ENABLE_SECURITY_EVENT_REPORTING            [!IF "node:exists(EthIfGeneral/EthIfEnableSecurityEventReporting)"!][!IF "EthIfGeneral/EthIfEnableSecurityEventReporting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_AUTOSAR_CALLBACK_SIGNATURE_VERSION         [!IF "node:exists(EthIfGeneral/EthIfAutosarCallbackSignatureVersion)"!][!"EthIfGeneral/EthIfAutosarCallbackSignatureVersion"!][!ELSE!]AR_4_1_1[!ENDIF!]
# define ETHIF_PHC_SUPPORT                                [!IF "node:exists(EthIfGeneral/EthIfPhcSupport)"!][!IF "EthIfGeneral/EthIfPhcSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_SEV_INVALID                                (0xFFFFu)
# define ETHIF_MAX_TRCVS_TOTAL                            [!IF "node:exists(EthIfGeneral/EthIfMaxTrcvsTotal)"!](([!"EthIfGeneral/EthIfMaxTrcvsTotal"!]u))[!ELSE!](1u)[!ENDIF!]
# define ETHIF_MAX_TX_BUFS_TOTAL                          [!IF "node:exists(EthIfGeneral/EthIfMaxTxBufsTotal)"!](([!"EthIfGeneral/EthIfMaxTxBufsTotal"!]u))[!ELSE!](10u)[!ENDIF!]
# define ETHIF_TRCV_LINK_STATE_CHG_MAIN_RELOAD            [!IF "node:exists(EthIfGeneral/EthIfTrcvLinkStateChgMainReload)"!](([!"EthIfGeneral/EthIfTrcvLinkStateChgMainReload"!]u))[!ELSE!](5u)[!ENDIF!]
# define ETHIF_MAIN_FUNCTION_PERIOD                       [!IF "node:exists(EthIfGeneral/EthIfMainFunctionPeriod)"!](([!"EthIfGeneral/EthIfMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define ETHIF_MAIN_FUNCTION_RX_TIMEOUT                   [!IF "node:exists(EthIfGeneral/EthIfMainFunctionRxTimeout)"!](([!"EthIfGeneral/EthIfMainFunctionRxTimeout"!]))[!ELSE!](0.005)[!ENDIF!]
# define ETHIF_RX_INDICATION_ITERATIONS                   [!IF "node:exists(EthIfGeneral/EthIfRxIndicationIterations)"!](([!"EthIfGeneral/EthIfRxIndicationIterations"!]u))[!ELSE!](5u)[!ENDIF!]
# define ETHIF_UPDATE_PHYS_ADDR_FILTER                    [!IF "node:exists(EthIfGeneral/EthIfUpdatePhysAddrFilter)"!][!IF "EthIfGeneral/EthIfUpdatePhysAddrFilter = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_MAX_EXT_TX_BUFS_TOTAL                      [!IF "node:exists(EthIfGeneral/EthIfMaxExtTxBufsTotal)"!](([!"EthIfGeneral/EthIfMaxExtTxBufsTotal"!]u))[!ELSE!](0u)[!ENDIF!]
# define ETHIF_GET_TRANSCEIVER_WAKEUP_MODE_API            [!IF "node:exists(EthIfGeneral/EthIfGetTransceiverWakeupModeApi)"!][!IF "EthIfGeneral/EthIfGetTransceiverWakeupModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_SWITCH_MANAGEMENT_SUPPORT                  [!IF "node:exists(EthIfGeneral/EthIfSwitchManagementSupport)"!][!IF "EthIfGeneral/EthIfSwitchManagementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_SAFE_BSW_CHECKS                            [!IF "node:exists(EthIfGeneral/EthIfSafeBswChecks)"!][!IF "EthIfGeneral/EthIfSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHIF_SIGNAL_QUALITY_CHECK_PERIOD                [!IF "node:exists(EthIfGeneral/EthIfSignalQualityCheckPeriod)"!](([!"EthIfGeneral/EthIfSignalQualityCheckPeriod"!]))[!ELSE!](0.25)[!ENDIF!]
# define ETHIF_GET_AND_RESET_MEASUREMENT_DATA_API         [!IF "node:exists(EthIfGeneral/EthIfGetAndResetMeasurementDataApi)"!][!IF "EthIfGeneral/EthIfGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHIF_PORT_STARTUP_ACTIVE_TIME                   [!IF "node:exists(EthIfGeneral/EthIfPortStartupActiveTime)"!](([!"EthIfGeneral/EthIfPortStartupActiveTime"!]))[!ELSE!](0.5)[!ENDIF!]
# define ETHIF_SET_CONTROLLER_MODE_TIMEOUT                [!IF "node:exists(EthIfGeneral/EthIfSetControllerModeTimeout)"!](([!"EthIfGeneral/EthIfSetControllerModeTimeout"!]u))[!ELSE!](1000u)[!ENDIF!]
# define ETHIF_NUM_OF_FRAME_OWNER_CONFIG                  ([!"num:i(count(EthIfConfigSet/EthIfFrameOwnerConfig/*))"!]u)
# define ETHIF_NUM_OF_RX_INDICATION_CONFIG                ([!"num:i(count(EthIfConfigSet/EthIfRxIndicationConfig/*))"!]u)
# define ETHIF_NUM_OF_TRCV_LINK_STATE_CHG_CONFIG          ([!"num:i(count(EthIfConfigSet/EthIfTrcvLinkStateChgConfig/*))"!]u)
# define ETHIF_NUM_OF_TX_CONFIRMATION_CONFIG              ([!"num:i(count(EthIfConfigSet/EthIfTxConfirmationConfig/*))"!]u)
# define ETHIF_NUM_OF_CONTROLLER                          ([!"num:i(count(EthIfConfigSet/EthIfController/*))"!]u)
# define ETHIF_NUM_OF_VLAN_FILTER_CONFIG                  ([!"num:i(count(EthIfConfigSet/EthIfBufFilterConfig/EthIfVlanFilterConfig/*))"!]u)
# define ETHIF_NUM_OF_ETH_TYPE_FILTER_CONFIG              ([!"num:i(count(EthIfConfigSet/EthIfBufFilterConfig/EthIfEthTypeFilterConfig/*))"!]u)
# define ETHIF_NUM_OF_SWITCH                              ([!"num:i(count(EthIfConfigSet/EthIfSwitch/*))"!]u)
# define ETHIF_NUM_OF_WAKEUP_MAP                          ([!"num:i(count(EthIfConfigSet/EthIfWakeupMap/*))"!]u)
# define ETHIF_NUM_OF_SWITCH_PORT_GROUP                   ([!"num:i(count(EthIfConfigSet/EthIfSwitchPortGroup/*))"!]u)
# define ETHIF_NUM_OF_PHYS_CONTROLLER                     ([!"num:i(count(EthIfConfigSet/EthIfPhysController/*))"!]u)
# define ETHIF_NUM_OF_FRAME_CONFIG                        ([!"num:i(count(EthIfConfigSet/EthIfFrameConfig/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(EthIfConfigSet/EthIfController)"!][!//
[!LOOP "EthIfConfigSet/EthIfController/*"!][!//
[!IF "node:exists(EthIfVlanId)"!][!//
# define EthIfConf_EthIfController_[!"@name"!] ([!"EthIfVlanId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* ETHIF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: EthIf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
