[!SELECT "as:modconf('EthSM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EthSM_Cfg.h
 *            Module: EthSM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ETHSM_CFG_H)
# define ETHSM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ETHSM_CFG_MAJOR_VERSION                    (7u)
# define ETHSM_CFG_MINOR_VERSION                    (0u)

# define ETHSM_VERSION_INFO_API                           [!IF "node:exists(EthSMGeneral/EthSMVersionInfoApi)"!][!IF "EthSMGeneral/EthSMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHSM_ENABLE_ETHIF_API_TIMEOUT                   [!IF "node:exists(EthSMGeneral/EthSMEnableEthIfApiTimeout)"!][!IF "EthSMGeneral/EthSMEnableEthIfApiTimeout = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHSM_MAIN_FUNCTION_PERIOD                       [!IF "node:exists(EthSMGeneral/EthSMMainFunctionPeriod)"!](([!"EthSMGeneral/EthSMMainFunctionPeriod"!]))[!ELSE!](0.02)[!ENDIF!]
# define ETHSM_DEV_ERROR_DETECT                           [!IF "node:exists(EthSMGeneral/EthSMDevErrorDetect)"!][!IF "EthSMGeneral/EthSMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHSM_SAFE_BSW_CHECKS                            [!IF "node:exists(EthSMGeneral/EthSMSafeBswChecks)"!][!IF "EthSMGeneral/EthSMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETHSM_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(EthSMGeneral/EthSMGeneration/EthSMOutOfBoundsWriteSanitizer)"!][!IF "EthSMGeneral/EthSMGeneration/EthSMOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHSM_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(EthSMGeneral/EthSMGeneration/EthSMOutOfBoundsReadSanitizer)"!][!IF "EthSMGeneral/EthSMGeneration/EthSMOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHSM_SHORT_SYMBOLS                              [!IF "node:exists(EthSMGeneral/EthSMGeneration/EthSMShortSymbols)"!][!IF "EthSMGeneral/EthSMGeneration/EthSMShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETHSM_NUM_OF_NETWORK                             ([!"num:i(count(EthSMNetwork/*))"!]u)

#endif /* ETHSM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: EthSM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
