[!SELECT "as:modconf('DiagXf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: DiagXf_Cfg.h
 *            Module: DiagXf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DIAGXF_CFG_H)
# define DIAGXF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DIAGXF_CFG_MAJOR_VERSION                    (4u)
# define DIAGXF_CFG_MINOR_VERSION                    (38u)

# define DIAGXF_XFRM_DEV_ERROR_DETECT                     [!IF "node:exists(XfrmGeneral/XfrmDevErrorDetect)"!][!IF "XfrmGeneral/XfrmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DIAGXF_XFRM_VERSION_INFO_API                     [!IF "node:exists(XfrmGeneral/XfrmVersionInfoApi)"!][!IF "XfrmGeneral/XfrmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DIAGXF_XFRM_DISABLE_RANGE_CHECKS                 [!IF "node:exists(XfrmGeneral/XfrmDisableRangeChecks)"!][!IF "XfrmGeneral/XfrmDisableRangeChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DIAGXF_NUM_OF_XFRM_IMPLEMENTATION_MAPPING        ([!"num:i(count(XfrmImplementationMapping/*))"!]u)

#endif /* DIAGXF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: DiagXf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
