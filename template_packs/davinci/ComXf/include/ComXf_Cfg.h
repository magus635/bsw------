[!SELECT "as:modconf('ComXf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: ComXf_Cfg.h
 *            Module: ComXf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (COMXF_CFG_H)
# define COMXF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define COMXF_CFG_MAJOR_VERSION                    (4u)
# define COMXF_CFG_MINOR_VERSION                    (38u)

# define COMXF_XFRM_DEV_ERROR_DETECT                      [!IF "node:exists(XfrmGeneral/XfrmDevErrorDetect)"!][!IF "XfrmGeneral/XfrmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define COMXF_XFRM_VERSION_INFO_API                      [!IF "node:exists(XfrmGeneral/XfrmVersionInfoApi)"!][!IF "XfrmGeneral/XfrmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define COMXF_NUM_OF_XFRM_IMPLEMENTATION_MAPPING         ([!"num:i(count(XfrmImplementationMapping/*))"!]u)

#endif /* COMXF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: ComXf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
