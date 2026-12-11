[!SELECT "as:modconf('VTTCntrl')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTCntrl_Cfg.h
 *            Module: VTTCntrl
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTCNTRL_CFG_H)
# define VTTCNTRL_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTCNTRL_CFG_MAJOR_VERSION                    (1u)
# define VTTCNTRL_CFG_MINOR_VERSION                    (0u)

# define VTTCNTRL_USERCALLOUT_ONSTATECHANGE               STD_OFF
# define VTTCNTRL_VTT_USER_CALLOUT_ON_STATE_CHANGE        [!IF "node:exists(VttGeneral/VttUserCalloutOnStateChange)"!][!IF "VttGeneral/VttUserCalloutOnStateChange = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTCNTRL_VTT_CALCULATE_RTE_VFB_HOOKS             [!IF "node:exists(VttGeneral/VttCalculateRteVfbHooks)"!][!IF "VttGeneral/VttCalculateRteVfbHooks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTCNTRL_NUM_OF_VTT_SYS_VAR_TYPE                 ([!"num:i(count(VttSystemVariables/VttSysVarType/*))"!]u)
# define VTTCNTRL_NUM_OF_VTT_SYS_VAR                      ([!"num:i(count(VttSystemVariables/VttSysVar/*))"!]u)
# define VTTCNTRL_NUM_OF_VTT_SYS_VAR_NAMESPACE            ([!"num:i(count(VttSystemVariables/VttSysVarNamespace/*))"!]u)

#endif /* VTTCNTRL_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTCntrl_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
