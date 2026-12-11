[!SELECT "as:modconf('EthTSyn')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EthTSyn_Cfg.h
 *            Module: EthTSyn
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ETHTSYN_CFG_H)
# define ETHTSYN_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ETHTSYN_CFG_MAJOR_VERSION                    (18u)
# define ETHTSYN_CFG_MINOR_VERSION                    (0u)

# define ETHTSYN_DEV_ERROR_DETECT                         [!IF "node:exists(EthTSynGeneral/EthTSynDevErrorDetect)"!][!IF "EthTSynGeneral/EthTSynDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTSYN_DEV_ERROR_REPORT                         [!IF "node:exists(EthTSynGeneral/EthTSynDevErrorDetect)"!][!IF "EthTSynGeneral/EthTSynDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTSYN_VERSION_INFO_API                         [!IF "node:exists(EthTSynGeneral/EthTSynVersionInfoApi)"!][!IF "EthTSynGeneral/EthTSynVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_MASTER_SLAVE_CONFLICT_DETECTION          [!IF "node:exists(EthTSynGeneral/EthTSynMasterSlaveConflictDetection)"!][!IF "EthTSynGeneral/EthTSynMasterSlaveConflictDetection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_MESSAGE_COMPLIANCE                       [!IF "node:exists(EthTSynGeneral/EthTSynMessageCompliance)"!][!IF "EthTSynGeneral/EthTSynMessageCompliance = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_GLOBAL_TIME_RX_TO_UPLINK_SWITCH_RESIDENCE_TIME [!IF "node:exists(EthTSynGeneral/EthTSynGlobalTimeRxToUplinkSwitchResidenceTime)"!](([!"EthTSynGeneral/EthTSynGlobalTimeRxToUplinkSwitchResidenceTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define ETHTSYN_GLOBAL_TIME_UPLINK_TO_TX_SWITCH_RESIDENCE_TIME [!IF "node:exists(EthTSynGeneral/EthTSynGlobalTimeUplinkToTxSwitchResidenceTime)"!](([!"EthTSynGeneral/EthTSynGlobalTimeUplinkToTxSwitchResidenceTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define ETHTSYN_HARDWARE_TIMESTAMP_SUPPORT               [!IF "node:exists(EthTSynGeneral/EthTSynHardwareTimestampSupport)"!][!IF "EthTSynGeneral/EthTSynHardwareTimestampSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_MAIN_FUNCTION_PERIOD                     [!IF "node:exists(EthTSynGeneral/EthTSynMainFunctionPeriod)"!](([!"EthTSynGeneral/EthTSynMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_RX_MESSAGE_BUFFER_COUNT      [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtRxMessageBufferCount)"!](([!"EthTSynGeneral/EthTSynSwitchMgmtRxMessageBufferCount"!]u))[!ELSE!](10u)[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_RX_MESSAGE_BUFFER_PAYLOAD_SIZE [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtRxMessageBufferPayloadSize)"!](([!"EthTSynGeneral/EthTSynSwitchMgmtRxMessageBufferPayloadSize"!]u))[!ELSE!](42u)[!ENDIF!]
# define ETHTSYN_ENABLE_SWITCH_MGMT                       [!IF "node:exists(EthTSynGeneral/EthTSynEnableSwitchMgmt)"!][!IF "EthTSynGeneral/EthTSynEnableSwitchMgmt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_SAFE_BSW_CHECKS                          [!IF "node:exists(EthTSynGeneral/EthTSynSafeBswChecks)"!][!IF "EthTSynGeneral/EthTSynSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_MAIN_FUNCTION_PERIOD         [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtMainFunctionPeriod)"!](([!"EthTSynGeneral/EthTSynSwitchMgmtMainFunctionPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_TX_MGMT_OBJ_QUEUE_SIZE       [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtTxMgmtObjQueueSize)"!](([!"EthTSynGeneral/EthTSynSwitchMgmtTxMgmtObjQueueSize"!]u))[!ELSE!](10u)[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_BRIDGE_MODE                  [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtBridgeMode)"!][!"EthTSynGeneral/EthTSynSwitchMgmtBridgeMode"!][!ELSE!]TRANSPARENT_CLOCK[!ENDIF!]
# define ETHTSYN_SWITCH_MGMT_SWITCH_AND_HOST_AS_ONE_TIME_AWARE_SYSTEM [!IF "node:exists(EthTSynGeneral/EthTSynSwitchMgmtSwitchAndHostAsOneTimeAwareSystem)"!][!IF "EthTSynGeneral/EthTSynSwitchMgmtSwitchAndHostAsOneTimeAwareSystem = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_ASYM_TRANSPARENT_CLOCK_EGR_TS_BUF_SIZE   [!IF "node:exists(EthTSynGeneral/EthTSynAsymTransparentClockEgrTsBufSize)"!](([!"EthTSynGeneral/EthTSynAsymTransparentClockEgrTsBufSize"!]u))[!ELSE!](10u)[!ENDIF!]
# define ETHTSYN_ENABLE_PORT_PARAMETER_STATISTICS         [!IF "node:exists(EthTSynGeneral/EthTSynEnablePortParameterStatistics)"!][!IF "EthTSynGeneral/EthTSynEnablePortParameterStatistics = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHTSYN_NUM_OF_GLOBAL_TIME_DOMAIN                ([!"num:i(count(EthTSynGlobalTimeDomain/*))"!]u)
# define ETHTSYN_NUM_OF_SWITCH_TIME_SYNC_CONFIG           ([!"num:i(count(EthTSynSwitchTimeSyncConfig/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(EthTSynGlobalTimeDomain)"!][!//
[!LOOP "EthTSynGlobalTimeDomain/*"!][!//
[!IF "node:exists(EthTSynGlobalTimeDomainId)"!][!//
# define EthTSynConf_EthTSynGlobalTimeDomain_[!"@name"!] ([!"EthTSynGlobalTimeDomainId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* ETHTSYN_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: EthTSyn_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
