[!SELECT "as:modconf('Sbc')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Sbc_Cfg.h
 *            Module: Sbc
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SBC_CFG_H)
# define SBC_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SBC_CFG_MAJOR_VERSION                    (2u)
# define SBC_CFG_MINOR_VERSION                    (0u)

# define SBC_SINGLE_INSTANCE_API                          [!IF "node:exists(SbcPublicCfg/SbcSingleInstanceApi)"!][!IF "SbcPublicCfg/SbcSingleInstanceApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SBC_DEV_ERROR_DETECT                             [!IF "node:exists(SbcPublicCfg/SbcDevErrorDetect)"!][!IF "SbcPublicCfg/SbcDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SBC_GET_VERSION_INFO                             [!IF "node:exists(SbcPublicCfg/SbcGetVersionInfo)"!][!IF "SbcPublicCfg/SbcGetVersionInfo = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SBC_SAFE_BSW_CHECKS                              [!IF "node:exists(SbcPublicCfg/SbcSafeBswChecks)"!][!IF "SbcPublicCfg/SbcSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SBC_NUM_OF_DEVICE                                ([!"num:i(count(SbcDevice/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(SbcDevice)"!][!//
[!LOOP "SbcDevice/*"!][!//
[!IF "node:exists(SbcDeviceId)"!][!//
# define SbcConf_SbcDevice_[!"@name"!] ([!"SbcDeviceId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* SBC_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Sbc_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
