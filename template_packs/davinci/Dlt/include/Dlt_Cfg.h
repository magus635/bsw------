[!SELECT "as:modconf('Dlt')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Dlt_Cfg.h
 *            Module: Dlt
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DLT_CFG_H)
# define DLT_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"
# include "Gpt.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DLT_CFG_MAJOR_VERSION                    (9u)
# define DLT_CFG_MINOR_VERSION                    (1u)

# define DLT_INITIAL_GLOBAL_STATE                         [!IF "node:exists(DltGeneral/DltInitialGlobalState)"!][!"DltGeneral/DltInitialGlobalState"!][!ELSE!]OFFLINE[!ENDIF!]
# define DLT_STBM_TIME_BASE_ID                            0u
# define DLT_OS_SOFTWARE_TRACING                          [!IF "node:exists(DltGeneral/DltOsSoftwareTracing)"!][!IF "DltGeneral/DltOsSoftwareTracing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_ECU_ID                                       0u
# define DLT_HEADER_USE_ECU_ID                            [!IF "node:exists(DltConfigSet/DltProtocol/DltHeaderUseEcuId)"!][!IF "DltConfigSet/DltProtocol/DltHeaderUseEcuId = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_NUMBER_OF_PARTITIONS                         1u
# define DLT_PDUR                                         (0u)
# define DLT_XCP                                          (1u)
# define DLT_COM_LAYER                                    [!IF "node:exists(DltGeneral/DltComLayer)"!][!"DltGeneral/DltComLayer"!][!ELSE!]XCP[!ENDIF!]
# define DLT_PROTOCOL_VERSION                             [!IF "node:exists(DltGeneral/DltProtocolVersion)"!](([!"DltGeneral/DltProtocolVersion"!]u))[!ELSE!](1u)[!ENDIF!]
# define DLT_DEFAULT_TRACE_STATUS                         [!IF "node:exists(DltConfigSet/DltTraceStatusSetting/DltDefaultTraceStatus)"!][!IF "DltConfigSet/DltTraceStatusSetting/DltDefaultTraceStatus = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_DET_EVENT                                    1u
# define DLT_DEM_EVENT                                    2u
# define DLT_VERBOSE_MSG_EVENT                            3u
# define DLT_NON_VERBOSE_MSG_EVENT                        4u
# define DLT_RX_DATA_PATH_SUPPORT                         STD_OFF
# define DLT_INJECTION_CALL_SUPPORT                       STD_OFF
# define DLT_NVRAM_SUPPORT                                STD_OFF
# define DLT_TRAFFIC_SHAPING_SUPPORT                      STD_OFF
# define DLT_USE_DEFAULT_API                              STD_ON
# define DLT_IS_DEM_PRESENT                               STD_OFF
# define DLT_DEM_MSG_ID                                   (0x00000001u)
# define DLT_DET_MSG_ID                                   (0x00000002u)
# define DLT_SEND_TRC_MSG_MSG_ID                          (0x00000003u)
# define DLT_PAYLOAD_LENGTH_SCHEDULE                      13u
# define DLT_PAYLOAD_LENGTH_ACTIVATE                      10u
# define DLT_PAYLOAD_LENGTH_SETEVENT                      10u
# define DLT_OS_TRACING_COMMON_INDEX_1_S                  1u
# define DLT_OS_TRACING_COMMON_INDEX_2_T                  2u
# define DLT_OS_TRACING_COMMON_INDEX_3_VERSION            3u
# define DLT_OS_TRACING_COMMON_INDEX_4_CORE               4u
# define DLT_OS_TRACING_COMMON_INDEX_5_TYPE               5u
# define DLT_OS_TRACING_SCHEDULE_INDEX_6_FTI_HIGH         6u
# define DLT_OS_TRACING_SCHEDULE_INDEX_7_FTI_LOW          7u
# define DLT_OS_TRACING_SCHEDULE_INDEX_8_FTI_ARTI         8u
# define DLT_OS_TRACING_SCHEDULE_INDEX_9_TTI_HIGH         9u
# define DLT_OS_TRACING_SCHEDULE_INDEX_10_TTI_LOW         10u
# define DLT_OS_TRACING_SCHEDULE_INDEX_11_TTI_ARTI        11u
# define DLT_OS_TRACING_SCHEDULE_INDEX_12_EC              12u
# define DLT_OS_TRACING_ACT_AND_SE_INDEX_6_TI_HIGH        6u
# define DLT_OS_TRACING_ACT_AND_SE_INDEX_7_TI_LOW         7u
# define DLT_OS_TRACING_ACT_AND_SE_INDEX_8_TI_ARTI        8u
# define DLT_OS_TRACING_ACT_AND_SE_INDEX_9_EC             9u
# define DLT_OS_TRACING_MSG_ID                            (0x76535401u)
# define DLT_OS_TRACING_NUMBER_OF_TYPES                   0x03u
# define DLT_OS_TRACING_TYPE_SCHEDULE                     0x01u
# define DLT_OS_TRACING_TYPE_ACTIVATION                   0x02u
# define DLT_OS_TRACING_TYPE_SETEVENT                     0x03u
# define DLT_ARTI_TASK_ACTIVATE                           0x00u
# define DLT_ARTI_TASK_START                              0x01u
# define DLT_ARTI_TASK_WAIT                               0x02u
# define DLT_ARTI_TASK_RELEASE                            0x03u
# define DLT_ARTI_TASK_PREEMPT                            0x04u
# define DLT_ARTI_TASK_TERMINATE                          0x05u
# define DLT_ARTI_TASK_RESUME                             0x06u
# define DLT_ARTI_TASK_CONTINUE                           0x07u
# define DLT_ARTI_CAT2ISR_START                           0x10u
# define DLT_ARTI_CAT2ISR_STOP                            0x11u
# define DLT_ARTI_CAT2ISR_ACTIVATE                        0x12u
# define DLT_ARTI_CAT2ISR_PREEMPT                         0x13u
# define DLT_ARTI_CAT2ISR_RESUME                          0x14u
# define DLT_ARTI_INVALID                                 0xFFu
# define DLT_TIMESTAMP_SUPPORT                            STD_OFF
# define DLT_SYNC_TIME_SUPPORT                            STD_OFF
# define DLT_CONTROL_BUFFER_SIZE                          256u
# define DLT_CONTROL_MESSAGE_BUFFER_SIZE                  6u
# define DLT_HEADER_USE_SESSION_ID                        [!IF "node:exists(DltConfigSet/DltProtocol/DltHeaderUseSessionID)"!][!IF "DltConfigSet/DltProtocol/DltHeaderUseSessionID = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_HEADER_USE_TIMESTAMP                         [!IF "node:exists(DltConfigSet/DltProtocol/DltHeaderUseTimestamp)"!][!IF "DltConfigSet/DltProtocol/DltHeaderUseTimestamp = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_USE_VERBOSE_MODE                             [!IF "node:exists(DltConfigSet/DltProtocol/DltUseVerboseMode)"!][!IF "DltConfigSet/DltProtocol/DltUseVerboseMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_MAX_CTRL_MSG_LEN                             256u
# define DLT_COMMON_SHARED_MEMORY                         0u
# define DLT_DEFAULT_LOG_LEVEL                            [!IF "node:exists(DltConfigSet/DltLogLevelSetting/DltDefaultLogLevel)"!][!"DltConfigSet/DltLogLevelSetting/DltDefaultLogLevel"!][!ELSE!]DLT_LOG_WARN[!ENDIF!]
# define DLT_USE_EXT_HEADER_IN_NON_VERB_MODE              [!IF "node:exists(DltConfigSet/DltProtocol/DltUseExtHeaderInNonVerbMode)"!][!IF "DltConfigSet/DltProtocol/DltUseExtHeaderInNonVerbMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_GENERAL_DEV_ERROR_DETECT                     [!IF "node:exists(DltGeneral/DltGeneralDevErrorDetect)"!][!IF "DltGeneral/DltGeneralDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_GENERAL_INJECTION_SUPPORT                    [!IF "node:exists(DltGeneral/DltGeneralInjectionSupport)"!][!IF "DltGeneral/DltGeneralInjectionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_GENERAL_NV_RAM_SUPPORT                       [!IF "node:exists(DltGeneral/DltGeneralNvRAMSupport)"!][!IF "DltGeneral/DltGeneralNvRAMSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_GENERAL_REGISTER_CONTEXT_NOTIFICATION        [!IF "node:exists(DltGeneral/DltGeneralRegisterContextNotification)"!][!IF "DltGeneral/DltGeneralRegisterContextNotification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_GENERAL_RX_DATA_PATH_SUPPORT                 [!IF "node:exists(DltGeneral/DltGeneralRxDataPathSupport)"!][!IF "DltGeneral/DltGeneralRxDataPathSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_GENERAL_START_UP_DELAY_TIMER                 [!IF "node:exists(DltGeneral/DltGeneralStartUpDelayTimer)"!](([!"DltGeneral/DltGeneralStartUpDelayTimer"!]))[!ELSE!](0.001)[!ENDIF!]
# define DLT_GENERAL_TIME_STAMP_SUPPORT                   [!IF "node:exists(DltGeneral/DltGeneralTimeStampSupport)"!][!IF "DltGeneral/DltGeneralTimeStampSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_GENERAL_TRAFFIC_SHAPING_SUPPORT              [!IF "node:exists(DltGeneral/DltGeneralTrafficShapingSupport)"!][!IF "DltGeneral/DltGeneralTrafficShapingSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_GENERAL_VERSION_INFO_API                     [!IF "node:exists(DltGeneral/DltGeneralVersionInfoApi)"!][!IF "DltGeneral/DltGeneralVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_MAIN_FUNCTION_CYCLE_TIME                     [!IF "node:exists(DltGeneral/DltMainFunctionCycleTime)"!](([!"DltGeneral/DltMainFunctionCycleTime"!]))[!ELSE!](0.01)[!ENDIF!]
# define DLT_SAFE_BSW_CHECKS                              [!IF "node:exists(DltGeneral/DltSafeBswChecks)"!][!IF "DltGeneral/DltSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_MAX_NUMBER_OF_APPLICATIONS                   [!IF "node:exists(DltGeneral/DltMaxNumberOfApplications)"!](([!"DltGeneral/DltMaxNumberOfApplications"!]u))[!ELSE!](7u)[!ENDIF!]
# define DLT_MAX_NUMBER_OF_CONTEXTS_PER_APPLICATION       [!IF "node:exists(DltGeneral/DltMaxNumberOfContextsPerApplication)"!](([!"DltGeneral/DltMaxNumberOfContextsPerApplication"!]u))[!ELSE!](3u)[!ENDIF!]
# define DLT_DEM_EVENT_FILTERING                          [!IF "node:exists(DltGeneral/DltDemEventFiltering)"!][!IF "DltGeneral/DltDemEventFiltering = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_SUPPORT_DEFAULT_API                          [!IF "node:exists(DltGeneral/DltSupportDefaultAPI)"!][!IF "DltGeneral/DltSupportDefaultAPI = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DLT_SERVER_PORT_QUEUE_SIZE_FOR_LOG_AND_TRACE_MESSAGES [!IF "node:exists(DltGeneral/DltServerPortQueueSizeForLogAndTraceMessages)"!](([!"DltGeneral/DltServerPortQueueSizeForLogAndTraceMessages"!]u))[!ELSE!](1u)[!ENDIF!]
# define DLT_SUPPORT_MULTI_PARTITION                      [!IF "node:exists(DltGeneral/DltSupportMultiPartition)"!][!IF "DltGeneral/DltSupportMultiPartition = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DLT_NUM_OF_LOG_LEVEL_THRESHOLD                   ([!"num:i(count(DltConfigSet/DltLogLevelSetting/DltLogLevelThreshold/*))"!]u)
# define DLT_NUM_OF_LOG_CHANNEL                           ([!"num:i(count(DltConfigSet/DltLogOutput/DltLogChannel/*))"!]u)
# define DLT_NUM_OF_LOG_CHANNEL_ASSIGNMENT                ([!"num:i(count(DltConfigSet/DltLogOutput/DltLogChannelAssignment/*))"!]u)
# define DLT_NUM_OF_RX_PDU                                ([!"num:i(count(DltConfigSet/DltRxPdu/*))"!]u)
# define DLT_NUM_OF_TRACE_STATUS_ASSIGNMENT               ([!"num:i(count(DltConfigSet/DltTraceStatusSetting/DltTraceStatusAssignment/*))"!]u)
# define DLT_NUM_OF_SWC                                   ([!"num:i(count(DltSwc/*))"!]u)
# define DLT_NUM_OF_NON_VERBOSE_MESSAGE                   ([!"num:i(count(DltNonVerboseMessage/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(DltConfigSet/DltRxPdu)"!][!//
[!LOOP "DltConfigSet/DltRxPdu/*"!][!//
[!IF "node:exists(DltRxPduId)"!][!//
# define DltConf_DltRxPdu_[!"@name"!] ([!"DltRxPduId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DltSwc)"!][!//
[!LOOP "DltSwc/*"!][!//
[!IF "node:exists(DltSwcSessionId)"!][!//
# define DltConf_DltSwc_[!"@name"!] ([!"DltSwcSessionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DltNonVerboseMessage)"!][!//
[!LOOP "DltNonVerboseMessage/*"!][!//
[!IF "node:exists(DltMessageId)"!][!//
# define DltConf_DltNonVerboseMessage_[!"@name"!] ([!"DltMessageId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* DLT_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Dlt_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
