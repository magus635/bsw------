[!SELECT "as:modconf('CryIf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CryIf_Cfg.h
 *            Module: CryIf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (CRYIF_CFG_H)
# define CRYIF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define CRYIF_CFG_MAJOR_VERSION                    (8u)
# define CRYIF_CFG_MINOR_VERSION                    (1u)

# define CRYIF_DEV_ERROR_DETECT                           [!IF "node:exists(CryIfGeneral/CryIfDevErrorDetect)"!][!IF "CryIfGeneral/CryIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CRYIF_VERSION_INFO_API                           [!IF "node:exists(CryIfGeneral/CryIfVersionInfoApi)"!][!IF "CryIfGeneral/CryIfVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CRYIF_MAX_NUMBER_OF_KEY_ELEMENTS                 [!IF "node:exists(CryIfGeneral/CryIfMaxNumberOfKeyElements)"!](([!"CryIfGeneral/CryIfMaxNumberOfKeyElements"!]u))[!ELSE!](10u)[!ENDIF!]
# define CRYIF_MAX_SIZE_OF_KEY_ELEMENT                    [!IF "node:exists(CryIfGeneral/CryIfMaxSizeOfKeyElement)"!](([!"CryIfGeneral/CryIfMaxSizeOfKeyElement"!]u))[!ELSE!](32u)[!ENDIF!]
# define CRYIF_REDIRECTION                                [!IF "node:exists(CryIfGeneral/CryIfRedirection)"!][!IF "CryIfGeneral/CryIfRedirection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CRYIF_SAFE_BSW_CHECKS                            [!IF "node:exists(CryIfGeneral/CryIfSafeBswChecks)"!][!IF "CryIfGeneral/CryIfSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CRYIF_NUM_OF_CHANNEL                             ([!"num:i(count(CryIfChannel/*))"!]u)
# define CRYIF_NUM_OF_KEY                                 ([!"num:i(count(CryIfKey/*))"!]u)
# define CRYIF_NUM_OF_CRYPTO_MODULE                       ([!"num:i(count(CryIfCryptoModule/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(CryIfChannel)"!][!//
[!LOOP "CryIfChannel/*"!][!//
[!IF "node:exists(CryIfChannelId)"!][!//
# define CryIfConf_CryIfChannel_[!"@name"!] ([!"CryIfChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CryIfKey)"!][!//
[!LOOP "CryIfKey/*"!][!//
[!IF "node:exists(CryIfKeyId)"!][!//
# define CryIfConf_CryIfKey_[!"@name"!] ([!"CryIfKeyId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* CRYIF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: CryIf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
