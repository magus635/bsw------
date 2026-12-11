[!SELECT "as:modconf('VTTMemMap')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTMemMap_Cfg.h
 *            Module: VTTMemMap
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTMEMMAP_CFG_H)
# define VTTMEMMAP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTMEMMAP_CFG_MAJOR_VERSION                    (1u)
# define VTTMEMMAP_CFG_MINOR_VERSION                    (0u)

# define VTTMEMMAP_MEM_MAP_GENERATION                     [!IF "node:exists(MemMapGeneral/MemMapGeneration)"!][!"MemMapGeneral/MemMapGeneration"!][!ELSE!]FULL[!ENDIF!]
# define VTTMEMMAP_MEM_MAP_COMPATIBILITY_GENERATION       [!IF "node:exists(MemMapGeneral/MemMapCompatibilityGeneration)"!][!"MemMapGeneral/MemMapCompatibilityGeneration"!][!ELSE!]FULL[!ENDIF!]
# define VTTMEMMAP_MEM_MAP_TYPED_PRAGMAS                  [!IF "node:exists(MemMapGeneral/MemMapTypedPragmas)"!][!IF "MemMapGeneral/MemMapTypedPragmas = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMEMMAP_MEM_MAP_GENERATE_PRAGMAS               [!IF "node:exists(MemMapGeneral/MemMapGeneratePragmas)"!][!IF "MemMapGeneral/MemMapGeneratePragmas = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMEMMAP_MEM_MAP_ERROR_CHECKS                   [!IF "node:exists(MemMapGeneral/MemMapErrorChecks)"!][!"MemMapGeneral/MemMapErrorChecks"!][!ELSE!]ALL[!ENDIF!]
# define VTTMEMMAP_MEM_MAP_GENERATE_PRAGMAS_FOR_NEAR_ADDRESSING [!IF "node:exists(MemMapGeneral/MemMapGeneratePragmasForNearAddressing)"!][!IF "MemMapGeneral/MemMapGeneratePragmasForNearAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMEMMAP_NUM_OF_MEM_MAP_ADDRESSING_MODE_SET     ([!"num:i(count(MemMapAddressingModeSet/*))"!]u)
# define VTTMEMMAP_NUM_OF_MEM_MAP_ALLOCATION              ([!"num:i(count(MemMapAllocation/*))"!]u)
# define VTTMEMMAP_NUM_OF_MEM_MAP_GENERIC_COMPILER_MEM_CLASS ([!"num:i(count(MemMapGenericCompilerMemClass/*))"!]u)
# define VTTMEMMAP_NUM_OF_MEM_MAP_MODULE                  ([!"num:i(count(MemMapModule/*))"!]u)

#endif /* VTTMEMMAP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTMemMap_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
