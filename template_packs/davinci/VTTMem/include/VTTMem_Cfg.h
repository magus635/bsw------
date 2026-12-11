[!SELECT "as:modconf('VTTMem')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTMem_Cfg.h
 *            Module: VTTMem
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTMEM_CFG_H)
# define VTTMEM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTMEM_CFG_MAJOR_VERSION                    (1u)
# define VTTMEM_CFG_MINOR_VERSION                    (0u)

# define VTTMEM_MEM_DEV_ERROR_DETECT                      [!IF "node:exists(MemGeneral/MemDevErrorDetect)"!][!IF "MemGeneral/MemDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTMEM_MEM_INDEX                                 [!IF "node:exists(MemGeneral/MemIndex)"!](([!"MemGeneral/MemIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTMEM_MEM_MAIN_FUNCTION_PERIOD                  [!IF "node:exists(MemGeneral/MemMainFunctionPeriod)"!](([!"MemGeneral/MemMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define VTTMEM_MEM_INVOCATION                            [!IF "node:exists(MemGeneral/MemInvocation)"!][!"MemGeneral/MemInvocation"!][!ELSE!]DIRECT_STATIC[!ENDIF!]
# define VTTMEM_MEM_USE_FUNCTION_PTR_TABLE                [!IF "node:exists(MemGeneral/MemUseFunctionPtrTable)"!][!IF "MemGeneral/MemUseFunctionPtrTable = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTMEM_MEM_ERASED_VALUE                          [!IF "node:exists(MemPublishedInformation/MemErasedValue)"!](([!"MemPublishedInformation/MemErasedValue"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTMEM_NUM_OF_MEM_INSTANCE                       ([!"num:i(count(MemInstance/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(MemInstance)"!][!//
[!LOOP "MemInstance/*"!][!//
[!IF "node:exists(MemInstanceId)"!][!//
# define VTTMemConf_MemInstance_[!"@name"!] ([!"MemInstanceId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTMEM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTMem_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
