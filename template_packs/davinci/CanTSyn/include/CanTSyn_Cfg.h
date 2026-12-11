[!SELECT "as:modconf('CanTSyn')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTSyn_Cfg.h
 *            Module: CanTSyn
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (CANTSYN_DISABLE_LOCAL_INLINE)
# define CANTSYN_DISABLE_LOCAL_INLINE

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "CanTSyn_Types.h"
# include "Os.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define CANTSYN_CFG_MAJOR_VERSION                    (6u)
# define CANTSYN_CFG_MINOR_VERSION                    (5u)

# define CANTSYN_DEV_ERROR_DETECT                         [!IF "node:exists(CanTSynGeneral/CanTSynDevErrorDetect)"!][!IF "CanTSynGeneral/CanTSynDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTSYN_DEV_ERROR_REPORT                         [!IF "node:exists(CanTSynGeneral/CanTSynDevErrorDetect)"!][!IF "CanTSynGeneral/CanTSynDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTSYN_VERSION_INFO_API                         [!IF "node:exists(CanTSynGeneral/CanTSynVersionInfoApi)"!][!IF "CanTSynGeneral/CanTSynVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTSYN_TIME_SYNC_MESSAGE_DLC                    (8u)
# define CANTSYN_TIME_SYNC_EXTENDED_MESSAGE_DLC           (16u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_SYNC_NOT_CRC      (0x10u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_SYNC_CRC          (0x20u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_FUP_NOT_CRC       (0x18u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_FUP_CRC           (0x28u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_OFS_NOT_CRC       (0x30u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_OFS_CRC           (0x40u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_OFNS_NOT_CRC      (0x38u)
# define CANTSYN_TIME_SYNC_MESSAGE_TYPE_OFNS_CRC          (0x48u)
# define CANTSYN_STATE_RECEIVE_WAITING_FOR_SYNC           (0u)
# define CANTSYN_STATE_RECEIVE_WAITING_FOR_FOLLOW_UP      (1u)
# define CANTSYN_STATE_SEND_WAITING_FOR_SYNC_SEND         (0u)
# define CANTSYN_STATE_SEND_WAITING_FOR_SYNC_TX_CONFIRMATION (1u)
# define CANTSYN_STATE_SEND_WAITING_FOR_FOLLOW_UP_SEND    (2u)
# define CANTSYN_STATE_SEND_WAITING_FOR_FOLLOW_UP_TX_CONFIRMATION (3u)
# define CANTSYN_STATE_SEND_WAITING_FOR_SEND              (4u)
# define CANTSYN_STATE_SEND_WAITING_FOR_TX_CONFIRMATION   (5u)
# define CANTSYN_MAIN_FUNCTION_PERIOD                     [!IF "node:exists(CanTSynGeneral/CanTSynMainFunctionPeriod)"!](([!"CanTSynGeneral/CanTSynMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define CANTSYN_MESSAGE_COMPATIBILITY                    [!IF "node:exists(CanTSynGeneral/CanTSynMessageCompatibility)"!][!"CanTSynGeneral/CanTSynMessageCompatibility"!][!ELSE!]AR_4_3_X[!ENDIF!]
# define CANTSYN_SAFE_BSW_CHECKS                          [!IF "node:exists(CanTSynGeneral/CanTSynSafeBswChecks)"!][!IF "CanTSynGeneral/CanTSynSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTSYN_NUM_OF_GLOBAL_TIME_DOMAIN                ([!"num:i(count(CanTSynGlobalTimeDomain/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(CanTSynGlobalTimeDomain)"!][!//
[!LOOP "CanTSynGlobalTimeDomain/*"!][!//
[!IF "node:exists(CanTSynGlobalTimeDomainId)"!][!//
# define CanTSynConf_CanTSynGlobalTimeDomain_[!"@name"!] ([!"CanTSynGlobalTimeDomainId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* CANTSYN_DISABLE_LOCAL_INLINE */

/**********************************************************************************************************************
 *  END OF FILE: CanTSyn_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
