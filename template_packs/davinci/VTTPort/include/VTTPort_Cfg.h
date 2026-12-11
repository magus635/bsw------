[!SELECT "as:modconf('VTTPort')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTPort_Cfg.h
 *            Module: VTTPort
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTPORT_CFG_H)
# define VTTPORT_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTPORT_CFG_MAJOR_VERSION                    (2u)
# define VTTPORT_CFG_MINOR_VERSION                    (5u)

# define VTTPORT_PORT__PIN_MODE_TYPE                      [!IF "node:exists(PortConfigSet/Port_PinModeType)"!][!"PortConfigSet/Port_PinModeType"!][!ELSE!]uint8[!ENDIF!]
# define VTTPORT_PORT__PIN_TYPE                           [!IF "node:exists(PortConfigSet/Port_PinType)"!][!"PortConfigSet/Port_PinType"!][!ELSE!]uint8[!ENDIF!]
# define VTTPORT_PORT_DEV_ERROR_DETECT                    [!IF "node:exists(PortGeneral/PortDevErrorDetect)"!][!IF "PortGeneral/PortDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPORT_PORT_SET_PIN_DIRECTION_API               [!IF "node:exists(PortGeneral/PortSetPinDirectionApi)"!][!IF "PortGeneral/PortSetPinDirectionApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPORT_PORT_SET_PIN_MODE_API                    [!IF "node:exists(PortGeneral/PortSetPinModeApi)"!][!IF "PortGeneral/PortSetPinModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTPORT_PORT_VERSION_INFO_API                    [!IF "node:exists(PortGeneral/PortVersionInfoApi)"!][!IF "PortGeneral/PortVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTPORT_PORT_SAFE_BSW_CHECKS                     [!IF "node:exists(PortGeneral/PortSafeBswChecks)"!][!IF "PortGeneral/PortSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTPORT_NUM_OF_PORT_CONTAINER                    ([!"num:i(count(PortConfigSet/PortContainer/*))"!]u)

#endif /* VTTPORT_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTPort_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
