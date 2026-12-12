[!SELECT "as:modconf('MemAcc')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: MemAcc_Cfg.h
 *            Module: MemAcc
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (MEMACC_DUMMY_STATEMENT)
# define MEMACC_DUMMY_STATEMENT

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define MEMACC_CFG_MAJOR_VERSION                    (2u)
# define MEMACC_CFG_MINOR_VERSION                    (1u)

# define MEMACC_64_BIT_SUPPORT                            [!IF "node:exists(MemAccGeneral/MemAcc64BitSupport)"!][!IF "MemAccGeneral/MemAcc64BitSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define MEMACC_COMPARE_API                               [!IF "node:exists(MemAccGeneral/MemAccCompareApi)"!][!IF "MemAccGeneral/MemAccCompareApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define MEMACC_DEV_ERROR_DETECT                          [!IF "node:exists(MemAccGeneral/MemAccDevErrorDetect)"!][!IF "MemAccGeneral/MemAccDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMACC_MAIN_FUNCTION_PERIOD                      [!IF "node:exists(MemAccGeneral/MemAccMainFunctionPeriod)"!](([!"MemAccGeneral/MemAccMainFunctionPeriod"!]))[!ELSE!](0.0)[!ENDIF!]
# define MEMACC_USE_MEM_FUNC_PTR_TABLE                    [!IF "node:exists(MemAccGeneral/MemAccUseMemFuncPtrTable)"!][!IF "MemAccGeneral/MemAccUseMemFuncPtrTable = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMACC_SAFE_BSW_CHECKS                           [!IF "node:exists(MemAccGeneral/MemAccSafeBswChecks)"!][!IF "MemAccGeneral/MemAccSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define MEMACC_MAIN_FUNCTION_TRIGGERING                  [!IF "node:exists(MemAccGeneral/MemAccMainFunctionTriggering)"!][!"MemAccGeneral/MemAccMainFunctionTriggering"!][!ELSE!]FixedCycleTime[!ENDIF!]
# define MEMACC_NUM_OF_ADDRESS_AREA_CONFIGURATION         ([!"num:i(count(MemAccAddressAreaConfiguration/*))"!]u)
# define MEMACC_NUM_OF_SYNCHRONIZATION_GROUP_CONFIGURATION ([!"num:i(count(MemAccSynchronizationGroupConfiguration/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(MemAccAddressAreaConfiguration)"!][!//
[!LOOP "MemAccAddressAreaConfiguration/*"!][!//
[!IF "node:exists(MemAccAddressAreaId)"!][!//
# define MemAccConf_MemAccAddressAreaConfiguration_[!"@name"!] ([!"MemAccAddressAreaId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(MemAccSynchronizationGroupConfiguration)"!][!//
[!LOOP "MemAccSynchronizationGroupConfiguration/*"!][!//
[!IF "node:exists(MemAccSynchronizationGroupId)"!][!//
# define MemAccConf_MemAccSynchronizationGroupConfiguration_[!"@name"!] ([!"MemAccSynchronizationGroupId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* MEMACC_DUMMY_STATEMENT */

/**********************************************************************************************************************
 *  END OF FILE: MemAcc_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
