[!SELECT "as:modconf('CanNm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanNm_Cfg.h
 *            Module: CanNm
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with Nm_Asr4NmCan.jar)
 *********************************************************************************************************************/

#if !defined (CANNM_CFG_H)
# define CANNM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"
# include "NmStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define CANNM_CFG_MAJOR_VERSION                       (12u)
# define CANNM_CFG_MINOR_VERSION                       (0u)

# define CANNM_INVALID_CHANNEL                         (0xFFu)
# define CANNM_PDU_OFF                                 (0xFFu)
# define CANNM_PDU_BYTE_0                              (0x00u)
# define CANNM_PDU_BYTE_1                              (0x01u)

# define CANNM_NUMBER_OF_CANNM_CHANNELS                ([!"num:i(count(CanNmGlobalConfig/CanNmChannelConfig/*))"!]u)
# define CANNM_NUMBER_OF_CHANNELS                      [!IF "node:exists(CanNmGlobalConfig/CanNmNumberOfChannels)"!](([!"CanNmGlobalConfig/CanNmNumberOfChannels"!]u))[!ELSE!](1u)[!ENDIF!]

# define CANNM_DEV_ERROR_DETECT                        [!IF "(not(node:exists(CanNmGlobalConfig/CanNmDevErrorDetect)) or (CanNmGlobalConfig/CanNmDevErrorDetect = 'true')) or (node:exists(CanNmGlobalConfig/CanNmSafeBswChecks) and (CanNmGlobalConfig/CanNmSafeBswChecks = 'true'))"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_DEV_ERROR_REPORT                        [!IF "not(node:exists(CanNmGlobalConfig/CanNmDevErrorDetect)) or (CanNmGlobalConfig/CanNmDevErrorDetect = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_SAFE_BSW_CHECKS                         [!IF "node:exists(CanNmGlobalConfig/CanNmSafeBswChecks) and (CanNmGlobalConfig/CanNmSafeBswChecks = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_RUNTIME_ERROR_REPORT                    [!IF "not(node:exists(CanNmGlobalConfig/CanNmRuntimeErrorReport)) or (CanNmGlobalConfig/CanNmRuntimeErrorReport = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]

# define CANNM_BUS_LOAD_REDUCTION_ENABLED              [!IF "node:exists(CanNmGlobalConfig/CanNmBusLoadReductionEnabled) and (CanNmGlobalConfig/CanNmBusLoadReductionEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_IMMEDIATE_TXCONF_ENABLED                [!IF "node:exists(CanNmGlobalConfig/CanNmImmediateTxconfEnabled) and (CanNmGlobalConfig/CanNmImmediateTxconfEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_USER_DATA_ENABLED                       [!IF "node:exists(CanNmGlobalConfig/CanNmUserDataEnabled) and (CanNmGlobalConfig/CanNmUserDataEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_PASSIVE_MODE_ENABLED                    [!IF "node:exists(CanNmGlobalConfig/CanNmPassiveModeEnabled) and (CanNmGlobalConfig/CanNmPassiveModeEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_VERSION_INFO_API                        [!IF "node:exists(CanNmGlobalConfig/CanNmVersionInfoApi) and (CanNmGlobalConfig/CanNmVersionInfoApi = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_DISABLE_TX_ERR_REPORT                   [!IF "node:exists(CanNmGlobalConfig/CanNmDisableTxErrReport) and (CanNmGlobalConfig/CanNmDisableTxErrReport = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_PDU_RX_INDICATION_ENABLED               [!IF "node:exists(CanNmGlobalConfig/CanNmPduRxIndicationEnabled) and (CanNmGlobalConfig/CanNmPduRxIndicationEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_STATE_CHANGE_IND_ENABLED                [!IF "node:exists(CanNmGlobalConfig/CanNmStateChangeIndEnabled) and (CanNmGlobalConfig/CanNmStateChangeIndEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_REMOTE_SLEEP_IND_ENABLED                [!IF "node:exists(CanNmGlobalConfig/CanNmRemoteSleepIndEnabled) and (CanNmGlobalConfig/CanNmRemoteSleepIndEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_BUS_SYNCHRONIZATION_ENABLED             [!IF "node:exists(CanNmGlobalConfig/CanNmBusSynchronizationEnabled) and (CanNmGlobalConfig/CanNmBusSynchronizationEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_COM_USER_DATA_SUPPORT                   [!IF "node:exists(CanNmGlobalConfig/CanNmComUserDataSupport) and (CanNmGlobalConfig/CanNmComUserDataSupport = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_COORDINATOR_SYNC_SUPPORT                [!IF "node:exists(CanNmGlobalConfig/CanNmCoordinatorSyncSupport) and (CanNmGlobalConfig/CanNmCoordinatorSyncSupport = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_RUNTIME_MEASUREMENT_SUPPORT             [!IF "node:exists(CanNmGlobalConfig/CanNmRuntimeMeasurementSupport) and (CanNmGlobalConfig/CanNmRuntimeMeasurementSupport = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_CANIF_RANGE_CONFIG_DLC_CHECK            [!IF "not(node:exists(CanNmGlobalConfig/CanNmCanIfRangeConfigDLCCheck)) or (CanNmGlobalConfig/CanNmCanIfRangeConfigDLCCheck = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_PN_EIRA_CALC_FEATURE_ENABLED            [!IF "node:exists(CanNmGlobalConfig/CanNmPnEiraCalcEnabled) and (CanNmGlobalConfig/CanNmPnEiraCalcEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_API_OPTIMIZATION                        [!IF "node:exists(CanNmGlobalConfig/CanNmApiOptimization) and (CanNmGlobalConfig/CanNmApiOptimization = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_NODE_ID_ENABLED                         [!IF "node:exists(CanNmGlobalConfig/CanNmNodeIdEnabled) and (CanNmGlobalConfig/CanNmNodeIdEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_COM_CONTROL_ENABLED                     [!IF "node:exists(CanNmGlobalConfig/CanNmComControlEnabled) and (CanNmGlobalConfig/CanNmComControlEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_IMMEDIATE_RESTART_ENABLED               [!IF "node:exists(CanNmGlobalConfig/CanNmImmediateRestartEnabled) and (CanNmGlobalConfig/CanNmImmediateRestartEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_NODE_DETECTION_ENABLED                  [!IF "node:exists(CanNmGlobalConfig/CanNmNodeDetectionEnabled) and (CanNmGlobalConfig/CanNmNodeDetectionEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_REPEAT_MSG_IND_ENABLED                  [!IF "node:exists(CanNmGlobalConfig/CanNmRepeatMsgIndEnabled) and (CanNmGlobalConfig/CanNmRepeatMsgIndEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANNM_PN_SYNC_SHUTDOWN_ERROR_REACTION_ENABLED [!IF "node:exists(CanNmGlobalConfig/CanNmPnSyncShutdownErrorReactionEnabled) and (CanNmGlobalConfig/CanNmPnSyncShutdownErrorReactionEnabled = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]

# if (CANNM_PN_EIRA_CALC_FEATURE_ENABLED == STD_ON)
#  define CANNM_PN_CALC_FEATURE_ENABLED                STD_ON
# else
#  define CANNM_PN_CALC_FEATURE_ENABLED                STD_OFF
# endif

#endif /* CANNM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: CanNm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
