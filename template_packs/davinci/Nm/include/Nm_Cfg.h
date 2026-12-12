[!SELECT "as:modconf('Nm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Nm_Cfg.h
 *            Module: Nm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (NM_CFG_H)
# define NM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"
# include "NmStack_Types.h"
# include "CanNm.h"
# include "FrNm.h"
# include "LinNm.h"
# include "UdpNm.h"
# include "J1939Nm.h"
# include "Com.h"
# include "Os.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define NM_CFG_MAJOR_VERSION                    (19u)
# define NM_CFG_MINOR_VERSION                    (0u)

# define NM_MASTER_PARTITION_IDX                          0u
# define NM_VERSION_INFO_API                              [!IF "node:exists(NmGlobalConfig/NmGlobalProperties/NmVersionInfoApi)"!][!IF "NmGlobalConfig/NmGlobalProperties/NmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_MACRO_LAYER_ENABLED                           [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmMacroLayerEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmMacroLayerEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_PASSIVE_MODE_ENABLED                          [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmPassiveModeEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmPassiveModeEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_COM_CONTROL_ENABLED                           [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmComControlEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmComControlEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_COM_USER_DATA_SUPPORT                         [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmComUserDataSupport)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmComUserDataSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_NODE_DETECTION_ENABLED                        [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmNodeDetectionEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmNodeDetectionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_NODE_ID_ENABLED                               [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmNodeIdEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmNodeIdEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_USER_DATA_ENABLED                             [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmUserDataEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmUserDataEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_RUNTIME_MEASUREMENT_SUPPORT                   [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmRuntimeMeasurementSupport)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_SYNCHRONIZED_PNC_SHUTDOWN_ENABLED             [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmSynchronizedPncShutdownEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmSynchronizedPncShutdownEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_COORDINATOR_SUPPORT_ENABLED                   [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmCoordinatorSupportEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmCoordinatorSupportEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_BUS_SYNCHRONIZATION_ENABLED                   [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmBusSynchronizationEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmBusSynchronizationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_COORDINATOR_SYNC_SUPPORT                      [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmCoordinatorSyncSupport)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmCoordinatorSyncSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_SYNCHRONIZATION_TIMEOUT_TIME                  [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmSynchronizationTimeoutTime)"!](([!"NmGlobalConfig/NmGlobalFeatures/NmSynchronizationTimeoutTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define NM_COORDINATOR_REQUEST_CHANNELS_IN_BUS_SLEEP     [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmCoordinatorRequestChannelsInBusSleep)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmCoordinatorRequestChannelsInBusSleep = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_PDU_RX_INDICATION_ENABLED                     [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmPduRxIndicationEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmPduRxIndicationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_BUSNM_SPECIFIC_PDU_RX_INDICATION_ENABLED      [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmBusNmSpecificPduRxIndicationEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmBusNmSpecificPduRxIndicationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_REMOTE_SLEEP_IND_ENABLED                      [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmRemoteSleepIndEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmRemoteSleepIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_REPEAT_MSG_IND_ENABLED                        [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmRepeatMsgIndEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmRepeatMsgIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_STATE_CHANGE_IND_ENABLED                      [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmStateChangeIndEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmStateChangeIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_CAR_WAKE_UP_RX_ENABLED                        [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmCarWakeUpRxEnabled)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmCarWakeUpRxEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_OPTIMIZE_NO_PASSIVE_COORD_ON_SATELLITE_PARTITION STD_ON
# define NM_NUMBER_OF_CHANNEL_MODES                       3u
# define NM_SINGLE_PARTITION                              0u
# define NM_NUMBER_OF_CHANNELS                            [!IF "node:exists(NmGlobalConfig/NmGlobalConstants/NmNumberOfChannels)"!](([!"NmGlobalConfig/NmGlobalConstants/NmNumberOfChannels"!]u))[!ELSE!](1u)[!ENDIF!]
# define NM_GLOBAL_COORDINATOR_TIME                       [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmGlobalCoordinatorTime)"!](([!"NmGlobalConfig/NmGlobalFeatures/NmGlobalCoordinatorTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define NM_COORDINATOR_PASSIVE_START_UP_FORWARDING       [!IF "node:exists(NmGlobalConfig/NmGlobalFeatures/NmCoordinatorPassiveStartUpForwarding)"!][!IF "NmGlobalConfig/NmGlobalFeatures/NmCoordinatorPassiveStartUpForwarding = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_CYCLETIME_MAIN_FUNCTION                       [!IF "node:exists(NmGlobalConfig/NmGlobalProperties/NmCycletimeMainFunction)"!](([!"NmGlobalConfig/NmGlobalProperties/NmCycletimeMainFunction"!]))[!ELSE!](0.01)[!ENDIF!]
# define NM_DEV_ERROR_DETECT                              [!IF "node:exists(NmGlobalConfig/NmGlobalProperties/NmDevErrorDetect)"!][!IF "NmGlobalConfig/NmGlobalProperties/NmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NM_SAFE_BSW_CHECKS                               [!IF "node:exists(NmGlobalConfig/NmGlobalProperties/NmSafeBswChecks)"!][!IF "NmGlobalConfig/NmGlobalProperties/NmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NM_OUT_OF_BOUNDS_WRITE_SANITIZER                 [!IF "node:exists(NmGlobalConfig/NmGeneration/NmOutOfBoundsWriteSanitizer)"!][!IF "NmGlobalConfig/NmGeneration/NmOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_OUT_OF_BOUNDS_READ_SANITIZER                  [!IF "node:exists(NmGlobalConfig/NmGeneration/NmOutOfBoundsReadSanitizer)"!][!IF "NmGlobalConfig/NmGeneration/NmOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_SHORT_SYMBOLS                                 [!IF "node:exists(NmGlobalConfig/NmGeneration/NmShortSymbols)"!][!IF "NmGlobalConfig/NmGeneration/NmShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_INTERFACES_FOR_DEACTIVATED_DATA               [!IF "node:exists(NmGlobalConfig/NmGeneration/NmInterfacesForDeactivatedData)"!][!IF "NmGlobalConfig/NmGeneration/NmInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_REFERRING_KEYS_IN_COMMENTS                    [!IF "node:exists(NmGlobalConfig/NmGeneration/NmReferringKeysInComments)"!][!IF "NmGlobalConfig/NmGeneration/NmReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NM_NUM_OF_CHANNEL_CONFIG                         ([!"num:i(count(NmChannelConfig/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(NmChannelConfig)"!][!//
[!LOOP "NmChannelConfig/*"!][!//
[!IF "node:exists(NmChannelId)"!][!//
# define NmConf_NmChannelConfig_[!"@name"!] ([!"NmChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* NM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Nm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
