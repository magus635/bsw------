[!SELECT "as:modconf('Dcm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Dcm_Cfg.h
 *            Module: Dcm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DCM_CFG_H)
# define DCM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DCM_CFG_MAJOR_VERSION                    (22u)
# define DCM_CFG_MINOR_VERSION                    (4u)

# define DCM_DSL_DIAG_RESP_MAX_NUM_RESP_PEND              [!IF "node:exists(DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespMaxNumRespPend)"!](([!"DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespMaxNumRespPend"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSL_DIAG_RESP_ON_SECOND_DECLINED_REQUEST     [!IF "node:exists(DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespOnSecondDeclinedRequest)"!][!IF "DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespOnSecondDeclinedRequest = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSL_DIAG_RESP_PERIODIC_MSG_PADDING_PATTERN   [!IF "node:exists(DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespPeriodicMsgPaddingPattern)"!](([!"DcmConfigSet/DcmDsl/DcmDslDiagResp/DcmDslDiagRespPeriodicMsgPaddingPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_MAX_DID_TO_READ                          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMaxDidToRead)"!](([!"DcmConfigSet/DcmDsp/DcmDspMaxDidToRead"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_POWER_DOWN_TIME                          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPowerDownTime)"!](([!"DcmConfigSet/DcmDsp/DcmDspPowerDownTime"!]u))[!ELSE!](255u)[!ENDIF!]
# define DCM_DSP_DD_DID_CHECK_PER_SOURCE_DID              [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspDDDidCheckPerSourceDid)"!][!IF "DcmConfigSet/DcmDsp/DcmDspDDDidCheckPerSourceDid = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_DD_DID_CHECK_CONDITION_READ_PER_SOURCE_DID [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspDDDidCheckConditionReadPerSourceDid)"!][!IF "DcmConfigSet/DcmDsp/DcmDspDDDidCheckConditionReadPerSourceDid = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_MAX_PERIODIC_DID_TO_READ                 [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMaxPeriodicDidToRead)"!](([!"DcmConfigSet/DcmDsp/DcmDspMaxPeriodicDidToRead"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_DD_DID_CLEAR_ON_STATE_CHANGE             [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspDDDidClearOnStateChange)"!][!IF "DcmConfigSet/DcmDsp/DcmDspDDDidClearOnStateChange = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_DID_LOOK_UP_FILTER_ENABLED               [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspDidLookUpFilterEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspDidLookUpFilterEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_RID_LOOK_UP_FILTER_ENABLED               [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRidLookUpFilterEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspRidLookUpFilterEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_READ_DID_REPORTS_NODI_BYTE               [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspReadDIDReportsNODIByte)"!][!IF "DcmConfigSet/DcmDsp/DcmDspReadDIDReportsNODIByte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_READ_PAGED_DATA_PAGE_SIZE                [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspReadPagedDataPageSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspReadPagedDataPageSize"!]u))[!ELSE!](7u)[!ENDIF!]
# define DCM_DSP_GAP_PADDING_PATTERN                      [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspGapPaddingPattern)"!](([!"DcmConfigSet/DcmDsp/DcmDspGapPaddingPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_ROLE_SIZE                 [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationRoleSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationRoleSize"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_WHITE_LIST_DID_MAX_SIZE   [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListDIDMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListDIDMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_WHITE_LIST_MEMORY_SELECTION_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListMemorySelectionMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListMemorySelectionMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_WHITE_LIST_RID_MAX_SIZE   [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListRIDMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListRIDMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_WHITE_LIST_SERVICES_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListServicesMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationWhiteListServicesMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_CHALLENGE_CLIENT_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationChallengeClientMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationChallengeClientMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_CERTIFICATE_CLIENT_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateClientMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateClientMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_PROOF_OF_OWNERSHIP_CLIENT_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationProofOfOwnershipClientMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationProofOfOwnershipClientMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_CERTIFICATE_ECU_MAX_SIZE  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateEcuMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateEcuMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_PROOF_OF_OWNERSHIP_ECU_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationProofOfOwnershipEcuMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationProofOfOwnershipEcuMaxSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_GENERAL_NRC               [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationGeneralNRC)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationGeneralNRC"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_DEFAULT_SESSION_TIME_OUT  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationDefaultSessionTimeOut)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationDefaultSessionTimeOut"!]))[!ELSE!](0.0)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_SET_DEAUTHENTICATED_ROLE_API [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationSetDeauthenticatedRoleApi)"!][!IF "DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationSetDeauthenticatedRoleApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_CERTIFICATE_DATA_MAX_SIZE [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateDataMaxSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationCertificateDataMaxSize"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_USER_SPECIFIC_ROLES       [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationUserSpecificRoles)"!][!IF "DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationUserSpecificRoles = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_AUTHENTICATION_BYPASS_ENABLED            [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationBypassEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationBypassEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_CLEAR_DTC_MEMORY_SELECTION_ENABLED       [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspClearDTC/DcmDspClearDTCMemorySelectionEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspClearDTC/DcmDspClearDTCMemorySelectionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_CLEAR_DTC_MEMORY_USER_MEMORY_ID          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspClearDTC/DcmDspClearDTCMemoryUserMemoryId)"!](([!"DcmConfigSet/DcmDsp/DcmDspClearDTC/DcmDspClearDTCMemoryUserMemoryId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_SUBNET_NUMBER                            [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspComControl/DcmDspComControlSpecificChannel/DcmDspSubnetNumber)"!](([!"DcmConfigSet/DcmDsp/DcmDspComControl/DcmDspComControlSpecificChannel/DcmDspSubnetNumber"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_SUPPORT_DTC_SETTING_CONTROL_OPTION_RECORD    [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspControlDTCSetting/DcmSupportDTCSettingControlOptionRecord)"!][!IF "DcmConfigSet/DcmDsp/DcmDspControlDTCSetting/DcmSupportDTCSettingControlOptionRecord = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_FAULT_MEMORY_USER_MEMORY_ID              [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspFaultMemory/DcmDspFaultMemoryUserMemoryIdInfo/DcmDspFaultMemoryUserMemoryId)"!](([!"DcmConfigSet/DcmDsp/DcmDspFaultMemory/DcmDspFaultMemoryUserMemoryIdInfo/DcmDspFaultMemoryUserMemoryId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_USE_MEMORY_ID                            [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspUseMemoryId)"!][!IF "DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspUseMemoryId = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_MEMORY_MAX_GAP_SIZE_BETWEEN_TWO_BLOCKS   [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspMemoryMaxGapSizeBetweenTwoBlocks)"!](([!"DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspMemoryMaxGapSizeBetweenTwoBlocks"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_MEMORY_SUPPORTED_ADDRESS_AND_LENGTH_FORMAT_IDENTIFIER [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspMemoryAddressAndLengthFormatIdentifier/DcmDspMemorySupportedAddressAndLengthFormatIdentifier)"!](([!"DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspMemoryAddressAndLengthFormatIdentifier/DcmDspMemorySupportedAddressAndLengthFormatIdentifier"!]u))[!ELSE!](36u)[!ENDIF!]
# define DCM_DSP_MEMORY_TRANSFER_USE_PORT                 [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMemoryTransfer/DcmDspMemoryTransferUsePort)"!][!IF "DcmConfigSet/DcmDsp/DcmDspMemoryTransfer/DcmDspMemoryTransferUsePort = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_ADDRESS_AND_LENGTH_FORMAT_IDENTIFIER     [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspMemoryTransfer/DcmDspAddressAndLengthFormatIdentifier/DcmDspAddressAndLengthFormatIdentifier)"!](([!"DcmConfigSet/DcmDsp/DcmDspMemoryTransfer/DcmDspAddressAndLengthFormatIdentifier/DcmDspAddressAndLengthFormatIdentifier"!]u))[!ELSE!](36u)[!ENDIF!]
# define DCM_DSP_MAX_PERIODIC_DID_SCHEDULER               [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicDidTransmission/DcmDspMaxPeriodicDidScheduler)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicDidTransmission/DcmDspMaxPeriodicDidScheduler"!]u))[!ELSE!](5u)[!ENDIF!]
# define DCM_DSP_PERIODIC_DID_STOP_ON_STATE_CHANGE        [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicDidTransmission/DcmDspPeriodicDidStopOnStateChange)"!][!IF "DcmConfigSet/DcmDsp/DcmDspPeriodicDidTransmission/DcmDspPeriodicDidStopOnStateChange = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_SLOW_RATE          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionSlowRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionSlowRate"!]))[!ELSE!](1.0)[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_MEDIUM_RATE        [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionMediumRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionMediumRate"!]))[!ELSE!](0.1)[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_FAST_RATE          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionFastRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionFastRate"!]))[!ELSE!](0.05)[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_DELAY_SLOW_RATE    [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelaySlowRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelaySlowRate"!]))[!ELSE!](1.0)[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_DELAY_MEDIUM_RATE  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelayMediumRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelayMediumRate"!]))[!ELSE!](0.1)[!ENDIF!]
# define DCM_DSP_PERIODIC_TRANSMISSION_DELAY_FAST_RATE    [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelayFastRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspPeriodicTransmission/DcmDspPeriodicTransmissionDelayFastRate"!]))[!ELSE!](0.05)[!ENDIF!]
# define DCM_DSP_ROE_BUF_SIZE                             [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeBufSize)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeBufSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_ROE_INIT_ON_DSC                          [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeInitOnDSC)"!][!IF "DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeInitOnDSC = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_ROE_INTER_MESSAGE_TIME                   [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeInterMessageTime)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeInterMessageTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define DCM_DSP_ROE_MAX_EVENT_LENGTH                     [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxEventLength)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxEventLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_ROE_MAX_NUMBER_OF_RETRY                  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumberOfRetry)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumberOfRetry"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_ROE_MAX_QUEUE_LENGTH                     [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxQueueLength)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxQueueLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_DSP_ROE_QUEUE_ENABLED                        [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeQueueEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeQueueEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_ROE_STRT_MAX_LENGTH                      [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeSTRTMaxLength)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeSTRTMaxLength"!]u))[!ELSE!](3u)[!ENDIF!]
# define DCM_DSP_ROE_SCHEDULER_RATE                       [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeSchedulerRate)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeSchedulerRate"!]))[!ELSE!](0.01)[!ENDIF!]
# define DCM_DSP_ROE_MAX_SUPPORTED_DID_LENGTH             [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxSupportedDidLength)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxSupportedDidLength"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_ROE_MAX_NUM_CHANGE_OF_DID_EVENTS         [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumChangeOfDidEvents)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumChangeOfDidEvents"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_ROE_MAX_NUM_COMPARISON_OF_VALUE_EVENTS   [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumComparisonOfValueEvents)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumComparisonOfValueEvents"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_ROE_MAX_NUM_STORED_DTC_STATUS_CHANGED_EVENTS [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumStoredDTCStatusChangedEvents)"!](([!"DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeMaxNumStoredDTCStatusChangedEvents"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_DSP_ROE_STORAGE_STATE_STORE_EVENT_ENABLED    [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeStorageStateStoreEventEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeStorageStateStoreEventEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SECURITY_SINGLE_INSTANCE_ATTEMPT_MONITOR [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecuritySingleInstanceAttemptMonitor)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecuritySingleInstanceAttemptMonitor = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SECURITY_SINGLE_INSTANCE_DELAY_TIMER     [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecuritySingleInstanceDelayTimer)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecuritySingleInstanceDelayTimer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SECURITY_RESET_ATTEMPT_COUNTER_ON_TIMEOUT [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityResetAttemptCounterOnTimeout)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityResetAttemptCounterOnTimeout = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SECURITY_BYPASS_ENABLED                  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityBypassEnabled)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityBypassEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SECURITY_RETAIN_ON_SESSION_SELF_TRANSITION [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityRetainOnSessionSelfTransition)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityRetainOnSessionSelfTransition = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SESSION_TIMER_S3_SERVER_API_OVERRIDE     [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionTimerS3ServerApiOverride)"!][!IF "DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionTimerS3ServerApiOverride = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DSP_SESSION_TIMER_S3_SERVER                  [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionTimerS3Server)"!](([!"DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionTimerS3Server"!]))[!ELSE!](5.0)[!ENDIF!]
# define DCM_DSP_READ_DTC_INFORMATION_SUPPORTED_OBD_UDS_DTC_SEPARATION [!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspReadDTCInformation/DcmDspReadDTCInformationSupportedObdUdsDtcSeparation)"!][!IF "DcmConfigSet/DcmDsp/DcmDspReadDTCInformation/DcmDspReadDTCInformationSupportedObdUdsDtcSeparation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DEV_ERROR_DETECT                             [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmDevErrorDetect)"!][!IF "DcmConfigSet/DcmGeneral/DcmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_REQUEST_MANUFACTURER_NOTIFICATION_ENABLED    [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmRequestManufacturerNotificationEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmRequestManufacturerNotificationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_REQUEST_SUPPLIER_NOTIFICATION_ENABLED        [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmRequestSupplierNotificationEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmRequestSupplierNotificationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_RESPOND_ALL_REQUEST                          [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmRespondAllRequest)"!][!IF "DcmConfigSet/DcmGeneral/DcmRespondAllRequest = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_TASK_TIME                                    [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmTaskTime)"!](([!"DcmConfigSet/DcmGeneral/DcmTaskTime"!]))[!ELSE!](0.01)[!ENDIF!]
# define DCM_VERSION_INFO_API                             [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmVersionInfoApi)"!][!IF "DcmConfigSet/DcmGeneral/DcmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DEFENSIVE_BEHAVIOR_ENABLED                   [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmDefensiveBehaviorEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmDefensiveBehaviorEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_MAX_NUMBER_ITERATIONS_PER_TASK               [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmMaxNumberIterationsPerTask)"!](([!"DcmConfigSet/DcmGeneral/DcmMaxNumberIterationsPerTask"!]u))[!ELSE!](0u)[!ENDIF!]
# define DCM_FINAL_RESPONSE_TO_FBL_ENABLED                [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmFinalResponseToFblEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmFinalResponseToFblEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_RESET_TO_FBL_AFTER_SESSION_FINAL_RESPONSE_ENABLED [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmResetToFblAfterSessionFinalResponseEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmResetToFblAfterSessionFinalResponseEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_CALIBRATION_OF_OBD_IDS_ENABLED               [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmCalibrationOfObdIdsEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmCalibrationOfObdIdsEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_CALIBRATION_OF_OBD_IDS_MEMORY_TYPE           [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmCalibrationOfObdIdsMemoryType)"!][!"DcmConfigSet/DcmGeneral/DcmCalibrationOfObdIdsMemoryType"!][!ELSE!]DCM_OBD_CALIB_MEM_NON_VOLATILE[!ENDIF!]
# define DCM_DSP_DATA_DEFAULT_ENDIANNESS                  [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmDspDataDefaultEndianness)"!][!"DcmConfigSet/DcmGeneral/DcmDspDataDefaultEndianness"!][!ELSE!]LITTLE_ENDIAN[!ENDIF!]
# define DCM_DEM_API_VERSION                              [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmDemApiVersion)"!][!"DcmConfigSet/DcmGeneral/DcmDemApiVersion"!][!ELSE!]DCM_DEM_API_4_03_00[!ENDIF!]
# define DCM_SECURITY_LEVEL_CHANGE_NOTIFICATION_ENABLED   [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSecurityLevelChangeNotificationEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmSecurityLevelChangeNotificationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SPLIT_TASKS_ENABLED                          [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSplitTasksEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmSplitTasksEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_MAIN_FUNCTION_WORKER_TASK_TIME               [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmMainFunctionWorkerTaskTime)"!](([!"DcmConfigSet/DcmGeneral/DcmMainFunctionWorkerTaskTime"!]))[!ELSE!](0.01)[!ENDIF!]
# define DCM_STATE_RECOVERY_AFTER_RESET_ENABLED           [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmStateRecoveryAfterResetEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmStateRecoveryAfterResetEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_KEEP_ALIVE_TIME                              [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmKeepAliveTime)"!](([!"DcmConfigSet/DcmGeneral/DcmKeepAliveTime"!]))[!ELSE!](5.0)[!ENDIF!]
# define DCM_SAFE_BSW_CHECKS                              [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSafeBswChecks)"!][!IF "DcmConfigSet/DcmGeneral/DcmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_VIRTUAL_REQUEST_ENABLED                      [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmVirtualRequestEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmVirtualRequestEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SUPPORTED_ID_CALCULATION_SUPPRESSION_ENABLED [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSupportedIDCalculationSuppressionEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmSupportedIDCalculationSuppressionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_DTR_DATA_PROVISION_VIA_DEM_ENABLED           [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmDtrDataProvisionViaDemEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmDtrDataProvisionViaDemEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_FOREIGN_DIAGNOSTIC_REQUEST_DETECTION_ENABLED [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmForeignDiagnosticRequestDetectionEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmForeignDiagnosticRequestDetectionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SUPPRESS_RESPONSE_ON_CAN_TP_FUNC_MIXED_ADDR_REQUESTS [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSuppressResponseOnCanTpFuncMixedAddrRequests)"!][!IF "DcmConfigSet/DcmGeneral/DcmSuppressResponseOnCanTpFuncMixedAddrRequests = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SENDER_RECEIVER_PR_PORTS_ENABLED             [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSenderReceiverPRPortsEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmSenderReceiverPRPortsEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_MAX_NUMBER_OF_THREADS                        [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmMaxNumberOfThreads)"!](([!"DcmConfigSet/DcmGeneral/DcmMaxNumberOfThreads"!]u))[!ELSE!](1u)[!ENDIF!]
# define DCM_KEEP_ALIVE_TIME_START_ON_FUNC3_E80           [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmKeepAliveTimeStartOnFunc3E80)"!][!IF "DcmConfigSet/DcmGeneral/DcmKeepAliveTimeStartOnFunc3E80 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_AUTOSAR_VERSION                              [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmAutosarVersion)"!][!"DcmConfigSet/DcmGeneral/DcmAutosarVersion"!][!ELSE!]AUTOSAR_4_02_02[!ENDIF!]
# define DCM_PARALLEL_PROTOCOL_PROCESSING_ENABLED         [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmParallelProtocolProcessingEnabled)"!][!IF "DcmConfigSet/DcmGeneral/DcmParallelProtocolProcessingEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SECURE_CODING_DATA_BUFFER_SIZE               [!IF "node:exists(DcmConfigSet/DcmGeneral/DcmSecureCoding/DcmSecureCodingDataBufferSize)"!](([!"DcmConfigSet/DcmGeneral/DcmSecureCoding/DcmSecureCodingDataBufferSize"!]u))[!ELSE!](3u)[!ENDIF!]
# define DCM_PAGED_BUFFER_ENABLED                         [!IF "node:exists(DcmConfigSet/DcmPageBufferCfg/DcmPagedBufferEnabled)"!][!IF "DcmConfigSet/DcmPageBufferCfg/DcmPagedBufferEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DCM_PAGED_BUFFER_TIMEOUT                         [!IF "node:exists(DcmConfigSet/DcmPageBufferCfg/DcmPagedBufferTimeout)"!](([!"DcmConfigSet/DcmPageBufferCfg/DcmPagedBufferTimeout"!]))[!ELSE!](0.0)[!ENDIF!]
# define DCM_SENDING_NRC7E7F_ON_FUNC_REQUEST_ENABLED      [!IF "node:exists(DcmConfigSet/DcmMiscellaneous/DcmSendingNrc7e7fOnFuncRequestEnabled)"!][!IF "DcmConfigSet/DcmMiscellaneous/DcmSendingNrc7e7fOnFuncRequestEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_ACCEPTING_OTHER_CLIENTS_DURING_NON_DEFAULT_SESSION_ENABLED [!IF "node:exists(DcmConfigSet/DcmMiscellaneous/DcmAcceptingOtherClientsDuringNonDefaultSessionEnabled)"!][!IF "DcmConfigSet/DcmMiscellaneous/DcmAcceptingOtherClientsDuringNonDefaultSessionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_OMIT_COM_CONTROL_CURRENT_CHANNEL_PARAM_ENABLED [!IF "node:exists(DcmConfigSet/DcmMiscellaneous/DcmOmitComControlCurrentChannelParamEnabled)"!][!IF "DcmConfigSet/DcmMiscellaneous/DcmOmitComControlCurrentChannelParamEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_HIGH_PERFORMANCE_PERIODIC_TX_ENABLED         [!IF "node:exists(DcmConfigSet/DcmMiscellaneous/DcmHighPerformancePeriodicTxEnabled)"!][!IF "DcmConfigSet/DcmMiscellaneous/DcmHighPerformancePeriodicTxEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_SPECIFIC_CAUSE_CODE_ENABLED                  [!IF "node:exists(DcmConfigSet/DcmMiscellaneous/DcmSpecificCauseCodeEnabled)"!][!IF "DcmConfigSet/DcmMiscellaneous/DcmSpecificCauseCodeEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DCM_NUM_OF_DSD_SERVICE_TABLE                     ([!"num:i(count(DcmConfigSet/DcmDsd/DcmDsdServiceTable/*))"!]u)
# define DCM_NUM_OF_DSL_BUFFER                            ([!"num:i(count(DcmConfigSet/DcmDsl/DcmDslBuffer/*))"!]u)
# define DCM_NUM_OF_DSL_CALLBACK_DCM_REQUEST_SERVICE      ([!"num:i(count(DcmConfigSet/DcmDsl/DcmDslCallbackDCMRequestService/*))"!]u)
# define DCM_NUM_OF_DSL_PROTOCOL_ROW                      ([!"num:i(count(DcmConfigSet/DcmDsl/DcmDslProtocol/DcmDslProtocolRow/*))"!]u)
# define DCM_NUM_OF_DSL_SERVICE_REQUEST_MANUFACTURER_NOTIFICATION ([!"num:i(count(DcmConfigSet/DcmDsl/DcmDslServiceRequestManufacturerNotification/*))"!]u)
# define DCM_NUM_OF_DSL_SERVICE_REQUEST_SUPPLIER_NOTIFICATION ([!"num:i(count(DcmConfigSet/DcmDsl/DcmDslServiceRequestSupplierNotification/*))"!]u)
# define DCM_NUM_OF_DSP_AUTHENTICATION_CONNECTION         ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationConnection/*))"!]u)
# define DCM_NUM_OF_DSP_AUTHENTICATION_ROW                ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationRow/*))"!]u)
# define DCM_NUM_OF_DSP_AUTHENTICATION_TRANSMIT_CERTIFICATE ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationTransmitCertificate/*))"!]u)
# define DCM_NUM_OF_DSP_COM_CONTROL_ALL_CHANNEL           ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspComControl/DcmDspComControlAllChannel/*))"!]u)
# define DCM_NUM_OF_DSP_DATA                              ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspData/*))"!]u)
# define DCM_NUM_OF_DSP_DATA_INFO                         ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspDataInfo/*))"!]u)
# define DCM_NUM_OF_DSP_DID                               ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspDid/*))"!]u)
# define DCM_NUM_OF_DSP_DID_INFO                          ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspDidInfo/*))"!]u)
# define DCM_NUM_OF_DSP_DID_RANGE                         ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspDidRange/*))"!]u)
# define DCM_NUM_OF_DSP_ECU_RESET_ROW                     ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspEcuReset/DcmDspEcuResetRow/*))"!]u)
# define DCM_NUM_OF_DSP_FAULT_MEMORY_FF_RECORD            ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspFaultMemory/DcmDspFaultMemoryRecords/DcmDspFaultMemoryFFRecord/*))"!]u)
# define DCM_NUM_OF_DSP_FAULT_MEMORY_EXT_DATA_RECORD      ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspFaultMemory/DcmDspFaultMemoryRecords/DcmDspFaultMemoryExtDataRecord/*))"!]u)
# define DCM_NUM_OF_DSP_MEMORY_ID_INFO                    ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspMemory/DcmDspMemoryIdInfo/*))"!]u)
# define DCM_NUM_OF_DSP_MEMORY_TRANSFER_ID_INFO           ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspMemoryTransfer/DcmDspMemoryTransferIdInfo/*))"!]u)
# define DCM_NUM_OF_DSP_PID                               ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspPid/*))"!]u)
# define DCM_NUM_OF_DSP_REQUEST_CONTROL                   ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspRequestControl/*))"!]u)
# define DCM_NUM_OF_DSP_ROE_EVENT                         ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeEvent/*))"!]u)
# define DCM_NUM_OF_DSP_ROE_EVENT_WINDOW_TIME             ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeEventWindowTime/*))"!]u)
# define DCM_NUM_OF_DSP_ROUTINE                           ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspRoutine/*))"!]u)
# define DCM_NUM_OF_DSP_ROUTINE_INFO                      ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspRoutineInfo/*))"!]u)
# define DCM_NUM_OF_DSP_SECURITY_ROW                      ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityRow/*))"!]u)
# define DCM_NUM_OF_DSP_SECURITY_CALLBACK                 ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspSecurity/DcmDspSecurityCallback/*))"!]u)
# define DCM_NUM_OF_DSP_SESSION_ROW                       ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionRow/*))"!]u)
# define DCM_NUM_OF_DSP_SESSION_CALLBACK                  ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspSession/DcmDspSessionCallback/*))"!]u)
# define DCM_NUM_OF_DSP_TEST_RESULT_OBDMID_TID            ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspTestResultByObdmid/DcmDspTestResultObdmidTid/*))"!]u)
# define DCM_NUM_OF_DSP_TEST_RESULT_TID                   ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspTestResultByObdmid/DcmDspTestResultTid/*))"!]u)
# define DCM_NUM_OF_DSP_VEHICLE_SYSTEM_GROUP_ROW          ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspVehicleSystemGroups/DcmDspVehicleSystemGroupRow/*))"!]u)
# define DCM_NUM_OF_DSP_VEH_INFO                          ([!"num:i(count(DcmConfigSet/DcmDsp/DcmDspVehInfo/*))"!]u)
# define DCM_NUM_OF_MODE_CONDITION                        ([!"num:i(count(DcmConfigSet/DcmProcessingConditions/DcmModeCondition/*))"!]u)
# define DCM_NUM_OF_MODE_RULE                             ([!"num:i(count(DcmConfigSet/DcmProcessingConditions/DcmModeRule/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(DcmConfigSet/DcmDsd/DcmDsdServiceTable)"!][!//
[!LOOP "DcmConfigSet/DcmDsd/DcmDsdServiceTable/*"!][!//
[!IF "node:exists(DcmDsdSidTabId)"!][!//
# define DcmConf_DcmDsdServiceTable_[!"@name"!] ([!"DcmDsdSidTabId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationTransmitCertificate)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspAuthentication/DcmDspAuthenticationTransmitCertificate/*"!][!//
[!IF "node:exists(DcmDspAuthenticationTransmitCertificateEvaluationId)"!][!//
# define DcmConf_DcmDspAuthenticationTransmitCertificate_[!"@name"!] ([!"DcmDspAuthenticationTransmitCertificateEvaluationId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspDid)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspDid/*"!][!//
[!IF "node:exists(DcmDspDidIdentifier)"!][!//
# define DcmConf_DcmDspDid_[!"@name"!] ([!"DcmDspDidIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspEcuReset/DcmDspEcuResetRow)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspEcuReset/DcmDspEcuResetRow/*"!][!//
[!IF "node:exists(DcmDspEcuResetId)"!][!//
# define DcmConf_DcmDspEcuResetRow_[!"@name"!] ([!"DcmDspEcuResetId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspPid)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspPid/*"!][!//
[!IF "node:exists(DcmDspPidIdentifier)"!][!//
# define DcmConf_DcmDspPid_[!"@name"!] ([!"DcmDspPidIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRequestControl)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspRequestControl/*"!][!//
[!IF "node:exists(DcmDspRequestControlTestId)"!][!//
# define DcmConf_DcmDspRequestControl_[!"@name"!] ([!"DcmDspRequestControlTestId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeEvent)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspRoe/DcmDspRoeEvent/*"!][!//
[!IF "node:exists(DcmDspRoeEventId)"!][!//
# define DcmConf_DcmDspRoeEvent_[!"@name"!] ([!"DcmDspRoeEventId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspRoutine)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspRoutine/*"!][!//
[!IF "node:exists(DcmDspRoutineIdentifier)"!][!//
# define DcmConf_DcmDspRoutine_[!"@name"!] ([!"DcmDspRoutineIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspTestResultByObdmid/DcmDspTestResultTid)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspTestResultByObdmid/DcmDspTestResultTid/*"!][!//
[!IF "node:exists(DcmDspTestResultTestId)"!][!//
# define DcmConf_DcmDspTestResultTid_[!"@name"!] ([!"DcmDspTestResultTestId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(DcmConfigSet/DcmDsp/DcmDspVehicleSystemGroups/DcmDspVehicleSystemGroupRow)"!][!//
[!LOOP "DcmConfigSet/DcmDsp/DcmDspVehicleSystemGroups/DcmDspVehicleSystemGroupRow/*"!][!//
[!IF "node:exists(DcmDspVehicleSystemGroupId)"!][!//
# define DcmConf_DcmDspVehicleSystemGroupRow_[!"@name"!] ([!"DcmDspVehicleSystemGroupId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* DCM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Dcm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
