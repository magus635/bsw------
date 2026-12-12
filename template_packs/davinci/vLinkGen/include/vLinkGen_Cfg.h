[!SELECT "as:modconf('vLinkGen')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vLinkGen_Cfg.h
 *            Module: vLinkGen
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VLINKGEN_CFG_H)
# define VLINKGEN_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VLINKGEN_CFG_MAJOR_VERSION                    (2u)
# define VLINKGEN_CFG_MINOR_VERSION                    (13u)

# define VLINKGEN_FILE_GENERATION                         [!IF "node:exists(vLinkGenGeneral/vLinkGenFileGeneration)"!][!"vLinkGenGeneral/vLinkGenFileGeneration"!][!ELSE!]STANDARD[!ENDIF!]
# define VLINKGEN_64_BIT_MEMORY_MODE                      [!IF "node:exists(vLinkGenGeneral/vLinkGen64BitMemoryMode)"!][!IF "vLinkGenGeneral/vLinkGen64BitMemoryMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VLINKGEN_GENERATION                              [!IF "node:exists(vLinkGenPublishedInformation/vLinkGenGeneration)"!](([!"vLinkGenPublishedInformation/vLinkGenGeneration"!]u))[!ELSE!](0u)[!ENDIF!]
# define VLINKGEN_DEFAULT_CONST_GROUP_ALIGNMENT           [!IF "node:exists(vLinkGenPublishedInformation/vLinkGenDefaultConstGroupAlignment)"!](([!"vLinkGenPublishedInformation/vLinkGenDefaultConstGroupAlignment"!]u))[!ELSE!](0u)[!ENDIF!]
# define VLINKGEN_DEFAULT_VAR_GROUP_ALIGNMENT             [!IF "node:exists(vLinkGenPublishedInformation/vLinkGenDefaultVarGroupAlignment)"!](([!"vLinkGenPublishedInformation/vLinkGenDefaultVarGroupAlignment"!]u))[!ELSE!](0u)[!ENDIF!]
# define VLINKGEN_DUPLICATED_LABELS                       [!IF "node:exists(vLinkGenPublishedInformation/vLinkGenDuplicatedLabels)"!][!IF "vLinkGenPublishedInformation/vLinkGenDuplicatedLabels = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VLINKGEN_NUM_OF_LINKER_CODE_SECTION              ([!"num:i(count(vLinkGenMemLayout/vLinkGenLinkerSections/vLinkGenLinkerCodeSection/*))"!]u)
# define VLINKGEN_NUM_OF_LINKER_CONST_SECTION             ([!"num:i(count(vLinkGenMemLayout/vLinkGenLinkerSections/vLinkGenLinkerConstSection/*))"!]u)
# define VLINKGEN_NUM_OF_LINKER_VAR_SECTION               ([!"num:i(count(vLinkGenMemLayout/vLinkGenLinkerSections/vLinkGenLinkerVarSection/*))"!]u)
# define VLINKGEN_NUM_OF_LINKER_STACK_SECTION             ([!"num:i(count(vLinkGenMemLayout/vLinkGenLinkerSections/vLinkGenLinkerStackSection/*))"!]u)
# define VLINKGEN_NUM_OF_LINKER_SPEC_SECTION              ([!"num:i(count(vLinkGenMemLayout/vLinkGenLinkerSections/vLinkGenLinkerSpecSection/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_CONST_GROUP              ([!"num:i(count(vLinkGenMemLayout/vLinkGenLogicalConstGroup/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_VAR_GROUP                ([!"num:i(count(vLinkGenMemLayout/vLinkGenLogicalVarGroup/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_SYMBOL_GROUP             ([!"num:i(count(vLinkGenMemLayout/vLinkGenLogicalSymbolGroup/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_USER_GROUP               ([!"num:i(count(vLinkGenMemLayout/vLinkGenLogicalUserGroup/*))"!]u)
# define VLINKGEN_NUM_OF_MEMORY_REGION                    ([!"num:i(count(vLinkGenMemLayout/vLinkGenMemoryRegion/*))"!]u)
# define VLINKGEN_NUM_OF_REGION_BLOCK_FLAG                ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenRegionBlockFlags/vLinkGenRegionBlockFlag/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_CONST_GROUP_FLAG         ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenLogicalConstGroupFlags/vLinkGenLogicalConstGroupFlag/*))"!]u)
# define VLINKGEN_NUM_OF_CONST_GROUP_FLAG                 ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenConstGroupFlags/vLinkGenConstGroupFlag/*))"!]u)
# define VLINKGEN_NUM_OF_CONST_SECTION_FLAG               ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenConstSectionFlags/vLinkGenConstSectionFlag/*))"!]u)
# define VLINKGEN_NUM_OF_LOGICAL_VAR_GROUP_FLAG           ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenLogicalVarGroupFlags/vLinkGenLogicalVarGroupFlag/*))"!]u)
# define VLINKGEN_NUM_OF_VAR_GROUP_FLAG                   ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenVarGroupFlags/vLinkGenVarGroupFlag/*))"!]u)
# define VLINKGEN_NUM_OF_VAR_SECTION_FLAG                 ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenVarSectionFlags/vLinkGenVarSectionFlag/*))"!]u)
# define VLINKGEN_NUM_OF_SPEC_SECTION_FLAG                ([!"num:i(count(vLinkGenPublishedInformation/vLinkGenSpecSectionFlags/vLinkGenSpecSectionFlag/*))"!]u)
# define VLINKGEN_NUM_OF_VARIANT                          ([!"num:i(count(vLinkGenVariantHandling/vLinkGenVariant/*))"!]u)
# define VLINKGEN_NUM_OF_CONST_CONTENT_TYPE               ([!"num:i(count(vLinkGenContentTypes/vLinkGenConstContentType/*))"!]u)
# define VLINKGEN_NUM_OF_VAR_CONTENT_TYPE                 ([!"num:i(count(vLinkGenContentTypes/vLinkGenVarContentType/*))"!]u)

#endif /* VLINKGEN_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vLinkGen_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
