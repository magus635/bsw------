[!SELECT "as:modconf('MemMap')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: MemMap_Cfg.h
 *            Module: MemMap
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (MEMMAP_CFG_H)
# define MEMMAP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define MEMMAP_CFG_MAJOR_VERSION                    (1u)
# define MEMMAP_CFG_MINOR_VERSION                    (9u)

# define MEMMAP_GENERATION                                [!IF "node:exists(MemMapGeneral/MemMapGeneration)"!][!"MemMapGeneral/MemMapGeneration"!][!ELSE!]FULL[!ENDIF!]
# define MEMMAP_COMPATIBILITY_GENERATION                  [!IF "node:exists(MemMapGeneral/MemMapCompatibilityGeneration)"!][!"MemMapGeneral/MemMapCompatibilityGeneration"!][!ELSE!]FULL[!ENDIF!]
# define MEMMAP_TYPED_PRAGMAS                             [!IF "node:exists(MemMapGeneral/MemMapTypedPragmas)"!][!IF "MemMapGeneral/MemMapTypedPragmas = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMMAP_GENERATE_PRAGMAS                          [!IF "node:exists(MemMapGeneral/MemMapGeneratePragmas)"!][!IF "MemMapGeneral/MemMapGeneratePragmas = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMMAP_ERROR_CHECKS                              [!IF "node:exists(MemMapGeneral/MemMapErrorChecks)"!][!"MemMapGeneral/MemMapErrorChecks"!][!ELSE!]ALL[!ENDIF!]
# define MEMMAP_GENERATE_PRAGMAS_FOR_NEAR_ADDRESSING      [!IF "node:exists(MemMapGeneral/MemMapGeneratePragmasForNearAddressing)"!][!IF "MemMapGeneral/MemMapGeneratePragmasForNearAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMMAP_NUM_OF_ADDRESSING_MODE_SET                ([!"num:i(count(MemMapAddressingModeSet/*))"!]u)
# define MEMMAP_NUM_OF_ALLOCATION                         ([!"num:i(count(MemMapAllocation/*))"!]u)
# define MEMMAP_NUM_OF_GENERIC_COMPILER_MEM_CLASS         ([!"num:i(count(MemMapGenericCompilerMemClass/*))"!]u)
# define MEMMAP_NUM_OF_MODULE                             ([!"num:i(count(MemMapModule/*))"!]u)

#endif /* MEMMAP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: MemMap_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
