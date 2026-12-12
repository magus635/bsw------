[!SELECT "as:modconf('Csm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Csm_Cfg.h
 *            Module: Csm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (CSM_CFG_H)
# define CSM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define CSM_CFG_MAJOR_VERSION                    (8u)
# define CSM_CFG_MINOR_VERSION                    (0u)

# define CSM_ASYM_PRIVATE_KEY_MAX_LENGTH                  [!IF "node:exists(CsmGeneral/CsmAsymPrivateKeyMaxLength)"!](([!"CsmGeneral/CsmAsymPrivateKeyMaxLength"!]u))[!ELSE!](32u)[!ENDIF!]
# define CSM_ASYM_PUBLIC_KEY_MAX_LENGTH                   [!IF "node:exists(CsmGeneral/CsmAsymPublicKeyMaxLength)"!](([!"CsmGeneral/CsmAsymPublicKeyMaxLength"!]u))[!ELSE!](1024u)[!ENDIF!]
# define CSM_DEV_ERROR_DETECT                             [!IF "node:exists(CsmGeneral/CsmDevErrorDetect)"!][!IF "CsmGeneral/CsmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CSM_SYM_KEY_MAX_LENGTH                           [!IF "node:exists(CsmGeneral/CsmSymKeyMaxLength)"!](([!"CsmGeneral/CsmSymKeyMaxLength"!]u))[!ELSE!](16u)[!ENDIF!]
# define CSM_USE_DEPRECATED                               [!IF "node:exists(CsmGeneral/CsmUseDeprecated)"!][!IF "CsmGeneral/CsmUseDeprecated = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_VERSION_INFO_API                             [!IF "node:exists(CsmGeneral/CsmVersionInfoApi)"!][!IF "CsmGeneral/CsmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_CALLBACK_START_NOTIFICATION                  [!IF "node:exists(CsmGeneral/CsmCallbackStartNotification)"!][!IF "CsmGeneral/CsmCallbackStartNotification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_CANCELATION_DURING_PROCESSING                [!IF "node:exists(CsmGeneral/CsmCancelationDuringProcessing)"!][!IF "CsmGeneral/CsmCancelationDuringProcessing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_SAFE_BSW_CHECKS                              [!IF "node:exists(CsmGeneral/CsmSafeBswChecks)"!][!IF "CsmGeneral/CsmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_SWC_MAIN_INTERFACE_VERSION                   [!IF "node:exists(CsmGeneral/CsmSwcMainInterfaceVersion)"!][!"CsmGeneral/CsmSwcMainInterfaceVersion"!][!ELSE!]CSM_ASR_VERSION_R21_11[!ENDIF!]
# define CSM_MULTI_PARTITION_RUNTIME_CHECKS               [!IF "node:exists(CsmGeneral/CsmMultiPartitionRuntimeChecks)"!][!IF "CsmGeneral/CsmMultiPartitionRuntimeChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_SWC_USE_ERROR_CODES_CSM_PREFIX               [!IF "node:exists(CsmGeneral/CsmSwcUseErrorCodesCsmPrefix)"!][!IF "CsmGeneral/CsmSwcUseErrorCodesCsmPrefix = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_ASR430_COMPATIBILITY         [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutAsr430Compatibility)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutAsr430Compatibility = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_VAR_MEMBERS                  [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutVarMembers)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutVarMembers = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_INPUT64                      [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutInput64)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutInput64 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_OUTPUT64_PTR                 [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutOutput64Ptr)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutOutput64Ptr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_REDIRECTION_INFO_REF         [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutRedirectionInfoRef)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutRedirectionInfoRef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_JOB_INFO_PTR                 [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutJobInfoPtr)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutJobInfoPtr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_SECURE_COUNTER_ID            [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutSecureCounterId)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutSecureCounterId = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_CALLBACK_UPDATE_NOTIFICATION [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutCallbackUpdateNotification)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutCallbackUpdateNotification = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_RESULT_LENGTH                [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutResultLength)"!][!IF "CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutResultLength = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CSM_JOB_TYPE_LAYOUT_FIELD_ORDERING               [!IF "node:exists(CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutFieldOrdering)"!][!"CsmGeneral/CsmJobTypeLayout/CsmJobTypeLayoutFieldOrdering"!][!ELSE!]CSM_ASR_VERSION_R21_11[!ENDIF!]
# define CSM_DEFAULT_JOB_KEY_API_VERSION                  [!IF "node:exists(CsmGeneral/CsmBswApiCompatibility/CsmDefaultJobKeyApiVersion)"!][!"CsmGeneral/CsmBswApiCompatibility/CsmDefaultJobKeyApiVersion"!][!ELSE!]CSM_ASR_VERSION_4_04[!ENDIF!]
# define CSM_NUM_OF_CALLBACK                              ([!"num:i(count(CsmCallbacks/CsmCallback/*))"!]u)
# define CSM_NUM_OF_BSW_USER_CONFIGURATION                ([!"num:i(count(CsmGeneral/CsmBswApiCompatibility/CsmBswUserConfiguration/*))"!]u)
# define CSM_NUM_OF_JOB                                   ([!"num:i(count(CsmJobs/CsmJob/*))"!]u)
# define CSM_NUM_OF_KEY                                   ([!"num:i(count(CsmKeys/CsmKey/*))"!]u)
# define CSM_NUM_OF_PRIMITIVES                            ([!"num:i(count(CsmPrimitives/*))"!]u)
# define CSM_NUM_OF_QUEUE                                 ([!"num:i(count(CsmQueues/CsmQueue/*))"!]u)
# define CSM_NUM_OF_CALLOUT                               ([!"num:i(count(CsmCallouts/CsmCallout/*))"!]u)
# define CSM_NUM_OF_IN_OUT_REDIRECTION                    ([!"num:i(count(CsmInOutRedirections/CsmInOutRedirection/*))"!]u)
# define CSM_NUM_OF_MAIN_FUNCTION                         ([!"num:i(count(CsmMainFunction/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(CsmCallbacks/CsmCallback)"!][!//
[!LOOP "CsmCallbacks/CsmCallback/*"!][!//
[!IF "node:exists(CsmCallbackId)"!][!//
# define CsmConf_CsmCallback_[!"@name"!] ([!"CsmCallbackId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CsmJobs/CsmJob)"!][!//
[!LOOP "CsmJobs/CsmJob/*"!][!//
[!IF "node:exists(CsmJobId)"!][!//
# define CsmConf_CsmJob_[!"@name"!] ([!"CsmJobId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CsmKeys/CsmKey)"!][!//
[!LOOP "CsmKeys/CsmKey/*"!][!//
[!IF "node:exists(CsmKeyId)"!][!//
# define CsmConf_CsmKey_[!"@name"!] ([!"CsmKeyId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CsmInOutRedirections/CsmInOutRedirection)"!][!//
[!LOOP "CsmInOutRedirections/CsmInOutRedirection/*"!][!//
[!IF "node:exists(CsmInputKeyElementId)"!][!//
# define CsmConf_CsmInOutRedirection_[!"@name"!] ([!"CsmInputKeyElementId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* CSM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Csm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
