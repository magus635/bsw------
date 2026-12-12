[!SELECT "as:modconf('Arti')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Arti_Lcfg.h
 *            Module: Arti
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with Arti.jar)
 *********************************************************************************************************************/

#ifndef ARTI_LCFG_H
# define ARTI_LCFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
/* AUTOSAR includes */
# include "Std_Types.h"

[!IF "node:exists(ArtiGeneral/ArtiMacroAccessIncludeHeader) and (ArtiGeneral/ArtiMacroAccessIncludeHeader != '')"!][!//
/* User file includes */
# include "[!"ArtiGeneral/ArtiMacroAccessIncludeHeader"!]"
[!ENDIF!][!//

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL FUNCTION MACROS
 *********************************************************************************************************************/
/***********************************************************************************************************************
 *  ARTI_TRACE()
 **********************************************************************************************************************/
/*! \brief       General ARTI trace hook
 *  \details     The hook decides based on the parameter values, in which trace variable the hook call shall be traced.
 *  \param[in]   _contextName       Name of the context, passed as token literal text.
 *  \param[in]   _className         Name of the class of macros, passed as token literal text.
 *  \param[in]   _instanceName      Name of the calling instance, passed as token literal text.
 *  \param[in]   instanceParameter  Configuration specific uint32 value.
 *  \param[in]   _eventName         Name of the event that shall be traced, passed as token literal text.
 *  \param[in]   eventParameter     Configuration specific event argument, passed as an uint32 value.
 *  \pre         -
 *  \context     ANY
 *  \reentrant   TRUE, if hook trace variable access is atomic.
 *  \synchronous TRUE
 **********************************************************************************************************************/
# define ARTI_TRACE(_contextName, _className, _instanceName,\
                   instanceParameter, _eventName, eventParameter)\
{\
ARTI_TRACE ## _ ## (_contextName, _className, _instanceName,/* PRQA S 0342 */ /* MD_MSR_Rule20.10_0342 */\
instanceParameter, _eventName, eventParameter)\
}

/**********************************************************************************************************************
 *  GLOBAL CONSTANT DATA PROTOTYPES
 *********************************************************************************************************************/
[!IF "node:exists(ArtiHookTraceVariable) and (count(ArtiHookTraceVariable/*) > 0)"!][!//
# define ARTI_START_SEC_VAR_NO_INIT_32
# include "Arti_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */

[!LOOP "ArtiHookTraceVariable/*"!][!//
[!IF "node:exists(ArtiHookTraceVariableIndex)"!][!//
extern VAR(uint32 volatile, ARTI_VAR_NO_INIT) Arti_[!"@name"!][1];
[!ELSE!][!//
extern VAR(uint32 volatile, ARTI_VAR_NO_INIT) Arti_[!"@name"!];
[!ENDIF!][!//
[!ENDLOOP!][!//

# define ARTI_STOP_SEC_VAR_NO_INIT_32
# include "Arti_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */
[!ENDIF!][!//

#endif /* ARTI_LCFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Arti_Lcfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
