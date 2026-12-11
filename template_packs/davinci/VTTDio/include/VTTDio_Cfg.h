[!SELECT "as:modconf('VTTDio')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTDio_Cfg.h
 *            Module: VTTDio
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTDIO_CFG_H)
# define VTTDIO_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTDIO_CFG_MAJOR_VERSION                    (2u)
# define VTTDIO_CFG_MINOR_VERSION                    (5u)

# define VTTDIO_DIO_DEV_ERROR_DETECT                      [!IF "node:exists(DioGeneral/DioDevErrorDetect)"!][!IF "DioGeneral/DioDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTDIO_DIO_FLIP_CHANNEL_API                      [!IF "node:exists(DioGeneral/DioFlipChannelApi)"!][!IF "DioGeneral/DioFlipChannelApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTDIO_DIO_VERSION_INFO_API                      [!IF "node:exists(DioGeneral/DioVersionInfoApi)"!][!IF "DioGeneral/DioVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTDIO_DIO_SAFE_BSW_CHECKS                       [!IF "node:exists(DioGeneral/DioSafeBswChecks)"!][!IF "DioGeneral/DioSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTDIO_NUM_OF_DIO_PORT                           ([!"num:i(count(DioConfig/DioPort/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(DioConfig/DioPort)"!][!//
[!LOOP "DioConfig/DioPort/*"!][!//
[!IF "node:exists(DioPortId)"!][!//
# define VTTDioConf_DioPort_[!"@name"!] ([!"DioPortId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTDIO_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTDio_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
