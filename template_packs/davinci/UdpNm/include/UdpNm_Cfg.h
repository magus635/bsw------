[!SELECT "as:modconf('UdpNm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: UdpNm_Cfg.h
 *            Module: UdpNm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (UDPNM_CFG_H)
# define UDPNM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"
# include "NmStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define UDPNM_CFG_MAJOR_VERSION                    (7u)
# define UDPNM_CFG_MINOR_VERSION                    (0u)

# define UDPNM_USER_DATA_ENABLED                          [!IF "node:exists(UdpNmGlobalConfig/UdpNmUserDataEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmUserDataEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_PASSIVE_MODE_ENABLED                       [!IF "node:exists(UdpNmGlobalConfig/UdpNmPassiveModeEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmPassiveModeEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_VERSION_INFO_API                           [!IF "node:exists(UdpNmGlobalConfig/UdpNmVersionInfoApi)"!][!IF "UdpNmGlobalConfig/UdpNmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_PDU_RX_INDICATION_ENABLED                  [!IF "node:exists(UdpNmGlobalConfig/UdpNmPduRxIndicationEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmPduRxIndicationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_STATE_CHANGE_IND_ENABLED                   [!IF "node:exists(UdpNmGlobalConfig/UdpNmStateChangeIndEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmStateChangeIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_REMOTE_SLEEP_IND_ENABLED                   [!IF "node:exists(UdpNmGlobalConfig/UdpNmRemoteSleepIndEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmRemoteSleepIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_BUS_SYNCHRONIZATION_ENABLED                [!IF "node:exists(UdpNmGlobalConfig/UdpNmBusSynchronizationEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmBusSynchronizationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_COM_USER_DATA_SUPPORT                      [!IF "node:exists(UdpNmGlobalConfig/UdpNmComUserDataSupport)"!][!IF "UdpNmGlobalConfig/UdpNmComUserDataSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_COORDINATOR_SYNC_SUPPORT                   [!IF "node:exists(UdpNmGlobalConfig/UdpNmCoordinatorSyncSupport)"!][!IF "UdpNmGlobalConfig/UdpNmCoordinatorSyncSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_RUNTIME_MEASUREMENT_SUPPORT                [!IF "node:exists(UdpNmGlobalConfig/UdpNmRuntimeMeasurementSupport)"!][!IF "UdpNmGlobalConfig/UdpNmRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_RUNTIME_ERROR_REPORT                       [!IF "node:exists(UdpNmGlobalConfig/UdpNmRuntimeErrorReport)"!][!IF "UdpNmGlobalConfig/UdpNmRuntimeErrorReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define UDPNM_INVALID_CHANNEL                            0xFFu
# define UDPNM_PDU_OFF                                    0xFFu
# define UDPNM_PDU_BYTE_0                                 0x00u
# define UDPNM_PDU_BYTE_1                                 0x01u
# define UDPNM_COM_CONTROL_ENABLED                        [!IF "node:exists(UdpNmGlobalConfig/UdpNmComControlEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmComControlEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_DEV_ERROR_DETECT                           [!IF "node:exists(UdpNmGlobalConfig/UdpNmDevErrorDetect)"!][!IF "UdpNmGlobalConfig/UdpNmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define UDPNM_IMMEDIATE_RESTART_ENABLED                  [!IF "node:exists(UdpNmGlobalConfig/UdpNmImmediateRestartEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmImmediateRestartEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_NODE_DETECTION_ENABLED                     [!IF "node:exists(UdpNmGlobalConfig/UdpNmNodeDetectionEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmNodeDetectionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_NODE_ID_ENABLED                            [!IF "node:exists(UdpNmGlobalConfig/UdpNmNodeIdEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmNodeIdEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_NUMBER_OF_CHANNELS                         [!IF "node:exists(UdpNmGlobalConfig/UdpNmNumberOfChannels)"!](([!"UdpNmGlobalConfig/UdpNmNumberOfChannels"!]u))[!ELSE!](1u)[!ENDIF!]
# define UDPNM_PN_EIRA_CALC_ENABLED                       [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnEiraCalcEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmPnEiraCalcEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_PN_RESET_TIME                              [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnResetTime)"!](([!"UdpNmGlobalConfig/UdpNmPnResetTime"!]))[!ELSE!](1.0)[!ENDIF!]
# define UDPNM_REPEAT_MSG_IND_ENABLED                     [!IF "node:exists(UdpNmGlobalConfig/UdpNmRepeatMsgIndEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmRepeatMsgIndEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_SAFE_BSW_CHECKS                            [!IF "node:exists(UdpNmGlobalConfig/UdpNmSafeBswChecks)"!][!IF "UdpNmGlobalConfig/UdpNmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define UDPNM_COORDINATOR_ENABLED                        [!IF "node:exists(UdpNmGlobalConfig/UdpNmCoordinatorEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmCoordinatorEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_COORDINATOR_ID                             [!IF "node:exists(UdpNmGlobalConfig/UdpNmCoordinatorId)"!](([!"UdpNmGlobalConfig/UdpNmCoordinatorId"!]u))[!ELSE!](0u)[!ENDIF!]
# define UDPNM_PN_SHUTDOWN_MESSAGE_RETRANSMISSION_DURATION [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnShutdownMessageRetransmissionDuration)"!](([!"UdpNmGlobalConfig/UdpNmPnShutdownMessageRetransmissionDuration"!]))[!ELSE!](0.0)[!ENDIF!]
# define UDPNM_PN_SYNC_SHUTDOWN_ERROR_REACTION_ENABLED    [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnSyncShutdownErrorReactionEnabled)"!][!IF "UdpNmGlobalConfig/UdpNmPnSyncShutdownErrorReactionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_PN_SHUTDOWN_MESSAGE_TIMEOUT_TIME           [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnShutdownMessageTimeoutTime)"!](([!"UdpNmGlobalConfig/UdpNmPnShutdownMessageTimeoutTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define UDPNM_PN_INFO_LENGTH                             [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnInfo/UdpNmPnInfoLength)"!](([!"UdpNmGlobalConfig/UdpNmPnInfo/UdpNmPnInfoLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define UDPNM_PN_INFO_OFFSET                             [!IF "node:exists(UdpNmGlobalConfig/UdpNmPnInfo/UdpNmPnInfoOffset)"!](([!"UdpNmGlobalConfig/UdpNmPnInfo/UdpNmPnInfoOffset"!]u))[!ELSE!](1u)[!ENDIF!]
# define UDPNM_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(UdpNmGlobalConfig/UdpNmGeneration/UdpNmOutOfBoundsWriteSanitizer)"!][!IF "UdpNmGlobalConfig/UdpNmGeneration/UdpNmOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(UdpNmGlobalConfig/UdpNmGeneration/UdpNmOutOfBoundsReadSanitizer)"!][!IF "UdpNmGlobalConfig/UdpNmGeneration/UdpNmOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_INTERFACES_FOR_DEACTIVATED_DATA            [!IF "node:exists(UdpNmGlobalConfig/UdpNmGeneration/UdpNmInterfacesForDeactivatedData)"!][!IF "UdpNmGlobalConfig/UdpNmGeneration/UdpNmInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define UDPNM_NUM_OF_CHANNEL_CONFIG                      ([!"num:i(count(UdpNmGlobalConfig/UdpNmChannelConfig/*))"!]u)
# define UDPNM_NUM_OF_PN_FILTER_MASK_BYTE                 ([!"num:i(count(UdpNmGlobalConfig/UdpNmPnInfo/UdpNmPnFilterMaskByte/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(UdpNmGlobalConfig/UdpNmChannelConfig)"!][!//
[!LOOP "UdpNmGlobalConfig/UdpNmChannelConfig/*"!][!//
[!IF "node:exists(UdpNmNodeId)"!][!//
# define UdpNmConf_UdpNmChannelConfig_[!"@name"!] ([!"UdpNmNodeId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* UDPNM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: UdpNm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
