[!SELECT "as:modconf('SomeIpXf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: SomeIpXf_Cfg.h
 *            Module: SomeIpXf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SOMEIPXF_CFG_H)
# define SOMEIPXF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SOMEIPXF_CFG_MAJOR_VERSION                    (4u)
# define SOMEIPXF_CFG_MINOR_VERSION                    (38u)

# define SOMEIPXF_XFRM_DEV_ERROR_DETECT                   [!IF "node:exists(XfrmGeneral/XfrmDevErrorDetect)"!][!IF "XfrmGeneral/XfrmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOMEIPXF_XFRM_VERSION_INFO_API                   [!IF "node:exists(XfrmGeneral/XfrmVersionInfoApi)"!][!IF "XfrmGeneral/XfrmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOMEIPXF_NUM_OF_XFRM_IMPLEMENTATION_MAPPING      ([!"num:i(count(XfrmImplementationMapping/*))"!]u)

#endif /* SOMEIPXF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: SomeIpXf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
