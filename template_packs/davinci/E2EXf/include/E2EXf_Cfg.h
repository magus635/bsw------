[!SELECT "as:modconf('E2EXf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: E2EXf_Cfg.h
 *            Module: E2EXf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (E2EXF_CFG_H)
# define E2EXF_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define E2EXF_CFG_MAJOR_VERSION                    (4u)
# define E2EXF_CFG_MINOR_VERSION                    (38u)

# define E2EXF_XFRM_DEV_ERROR_DETECT                      [!IF "node:exists(XfrmGeneral/XfrmDevErrorDetect)"!][!IF "XfrmGeneral/XfrmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define E2EXF_XFRM_VERSION_INFO_API                      [!IF "node:exists(XfrmGeneral/XfrmVersionInfoApi)"!][!IF "XfrmGeneral/XfrmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define E2EXF_XFRM_SAFE_BSW_CHECKS                       [!IF "node:exists(XfrmGeneral/XfrmSafeBswChecks)"!][!IF "XfrmGeneral/XfrmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define E2EXF_XFRM_LEGACY_STATE_MACHINE                  [!IF "node:exists(XfrmGeneral/XfrmLegacyStateMachine)"!][!IF "XfrmGeneral/XfrmLegacyStateMachine = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define E2EXF_XFRM_USE_TX_ACK                            [!IF "node:exists(XfrmGeneral/XfrmUseTxAck)"!][!IF "XfrmGeneral/XfrmUseTxAck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define E2EXF_NUM_OF_XFRM_IMPLEMENTATION_MAPPING         ([!"num:i(count(XfrmImplementationMapping/*))"!]u)

#endif /* E2EXF_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: E2EXf_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
