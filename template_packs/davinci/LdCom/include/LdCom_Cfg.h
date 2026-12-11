[!SELECT "as:modconf('LdCom')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: LdCom_Cfg.h
 *            Module: LdCom
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (LDCOM_CFG_H)
# define LDCOM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define LDCOM_CFG_MAJOR_VERSION                    (6u)
# define LDCOM_CFG_MINOR_VERSION                    (0u)

# define LDCOM_DEV_ERROR_DETECT                           [!IF "node:exists(LdComGeneral/LdComDevErrorDetect)"!][!IF "LdComGeneral/LdComDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define LDCOM_DEV_ERROR_REPORT                           [!IF "node:exists(LdComGeneral/LdComDevErrorDetect)"!][!IF "LdComGeneral/LdComDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define LDCOM_VERSION_INFO_API                           [!IF "node:exists(LdComGeneral/LdComVersionInfoApi)"!][!IF "LdComGeneral/LdComVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_SAFE_BSW_CHECKS                            [!IF "node:exists(LdComGeneral/LdComSafeBswChecks)"!][!IF "LdComGeneral/LdComSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_REDUCE_CONSTANT_DATA2_DEFINE               [!IF "node:exists(LdComGeneral/LdComGeneration/LdComReduceConstantData2Define)"!][!IF "LdComGeneral/LdComGeneration/LdComReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(LdComGeneral/LdComGeneration/LdComReduceBoolDataByNumericalComparisonThreshold)"!](([!"LdComGeneral/LdComGeneration/LdComReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define LDCOM_REDUCE_DATA_BY_STREAMING                   [!IF "node:exists(LdComGeneral/LdComGeneration/LdComReduceDataByStreaming)"!][!IF "LdComGeneral/LdComGeneration/LdComReduceDataByStreaming = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(LdComGeneral/LdComGeneration/LdComReduceBoolDataByNumericalRelationThreshold)"!](([!"LdComGeneral/LdComGeneration/LdComReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define LDCOM_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(LdComGeneral/LdComGeneration/LdComOutOfBoundsReadSanitizer)"!][!IF "LdComGeneral/LdComGeneration/LdComOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_SHORT_SYMBOLS                              [!IF "node:exists(LdComGeneral/LdComGeneration/LdComShortSymbols)"!][!IF "LdComGeneral/LdComGeneration/LdComShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_INTERFACES_FOR_DEACTIVATED_DATA            [!IF "node:exists(LdComGeneral/LdComGeneration/LdComInterfacesForDeactivatedData)"!][!IF "LdComGeneral/LdComGeneration/LdComInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_REFERRING_KEYS_IN_COMMENTS                 [!IF "node:exists(LdComGeneral/LdComGeneration/LdComReferringKeysInComments)"!][!IF "LdComGeneral/LdComGeneration/LdComReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_ENABLE_ADDITIONAL_RAM_DEBUG_DATA           [!IF "node:exists(LdComGeneral/LdComGeneration/LdComEnableAdditionalRAMDebugData)"!][!IF "LdComGeneral/LdComGeneration/LdComEnableAdditionalRAMDebugData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LDCOM_NUM_OF_I_PDU                               ([!"num:i(count(LdComConfig/LdComIPdu/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(LdComConfig/LdComIPdu)"!][!//
[!LOOP "LdComConfig/LdComIPdu/*"!][!//
[!IF "node:exists(LdComHandleId)"!][!//
# define LdComConf_LdComIPdu_[!"@name"!] ([!"LdComHandleId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* LDCOM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: LdCom_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
