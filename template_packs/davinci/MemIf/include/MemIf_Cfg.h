[!SELECT "as:modconf('MemIf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: MemIf_Cfg.h
 *            Module: MemIf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (MEMIF_CFG_H)
# define MEMIF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "Det.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define MEMIF_CFG_MAJOR_VERSION                    (4u)
# define MEMIF_CFG_MINOR_VERSION                    (0u)

# define MEMIF_DEV_ERROR_REPORT                           [!IF "node:exists(MemIfGeneral/MemIfDevErrorDetect)"!][!IF "MemIfGeneral/MemIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMIF_DEV_ERROR_DETECT                           [!IF "node:exists(MemIfGeneral/MemIfDevErrorDetect)"!][!IF "MemIfGeneral/MemIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define MEMIF_VERSION_INFO_API                           [!IF "node:exists(MemIfGeneral/MemIfVersionInfoApi)"!][!IF "MemIfGeneral/MemIfVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define MEMIF_NUMBER_OF_DEVICES                          [!IF "node:exists(MemIfGeneral/MemIfNumberOfDevices)"!](([!"MemIfGeneral/MemIfNumberOfDevices"!]u))[!ELSE!](1u)[!ENDIF!]
# define MEMIF_SAFE_BSW_CHECKS                            [!IF "node:exists(MemIfGeneral/MemIfSafeBswChecks)"!][!IF "MemIfGeneral/MemIfSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define MEMIF_NUM_OF_MEM_HW_A                            ([!"num:i(count(MemIfMemHwA/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(MemIfMemHwA)"!][!//
[!LOOP "MemIfMemHwA/*"!][!//
[!IF "node:exists(MemIfMemHwAId)"!][!//
# define MemIfConf_MemIfMemHwA_[!"@name"!] ([!"MemIfMemHwAId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* MEMIF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: MemIf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
