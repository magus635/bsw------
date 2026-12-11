[!SELECT "as:modconf('LinSM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: LinSM_Cfg.h
 *            Module: LinSM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (LINSM_CFG_H)
# define LINSM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "LinSM_PBcfg.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define LINSM_CFG_MAJOR_VERSION                    (9u)
# define LINSM_CFG_MINOR_VERSION                    (0u)

# define LINSM_VERSION_INFO_API                           [!IF "node:exists(LinSMGeneral/LinSMVersionInfoApi)"!][!IF "LinSMGeneral/LinSMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINSM_CFG_PATCH_VERSION                          (0u)
# define LINSM_MASTER_SLAVE_MIX                           STD_ON
# define LINSM_MASTERNODE_PURE                            STD_OFF
# define LINSM_MASTERNODE_POSSIBLE                        STD_ON
# define LINSM_SLAVENODE_PURE                             STD_OFF
# define LINSM_SLAVENODE_POSSIBLE                         STD_ON
# define LINSM_MODE_REQUEST_REPETITION_MAX                [!IF "node:exists(LinSMConfigSet/LinSMModeRequestRepetitionMax)"!](([!"LinSMConfigSet/LinSMModeRequestRepetitionMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define LINSM_DEV_ERROR_DETECT                           [!IF "node:exists(LinSMGeneral/LinSMDevErrorDetect)"!][!IF "LinSMGeneral/LinSMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define LINSM_MAIN_PROCESSING_PERIOD                     [!IF "node:exists(LinSMGeneral/LinSMMainProcessingPeriod)"!](([!"LinSMGeneral/LinSMMainProcessingPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define LINSM_SAFE_BSW_CHECKS                            [!IF "node:exists(LinSMGeneral/LinSMSafeBswChecks)"!][!IF "LinSMGeneral/LinSMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINSM_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(LinSMGeneral/LinSMGeneration/LinSMOutOfBoundsWriteSanitizer)"!][!IF "LinSMGeneral/LinSMGeneration/LinSMOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINSM_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(LinSMGeneral/LinSMGeneration/LinSMOutOfBoundsReadSanitizer)"!][!IF "LinSMGeneral/LinSMGeneration/LinSMOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINSM_SHORT_SYMBOLS                              [!IF "node:exists(LinSMGeneral/LinSMGeneration/LinSMShortSymbols)"!][!IF "LinSMGeneral/LinSMGeneration/LinSMShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINSM_NUM_OF_CHANNEL                             ([!"num:i(count(LinSMConfigSet/LinSMChannel/*))"!]u)

#endif /* LINSM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: LinSM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
