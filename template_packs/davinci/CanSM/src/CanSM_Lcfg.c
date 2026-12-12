[!SELECT "as:modconf('CanSM')[1]"!][!//
[!IF "not(node:exists(CanSMGeneral))"!][!ERROR "CanSMGeneral container is missing in CanSM configuration"!][!ENDIF!][!//
[!INCLUDE "CanSM_Config.m"!][!//
/**********************************************************************************************************************
 *  COPYRIGHT
 *  -------------------------------------------------------------------------------------------------------------------
 *  \verbatim
 *  This file is part of the AUTOSAR BSW Configurator generated output.
 *  \endverbatim
 *  -------------------------------------------------------------------------------------------------------------------
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanSM_Lcfg.c
 *            Module: CanSM
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#define CANSM_LCFG_C

/* -----------------------------------------------------------------------------
    &&&~ Includes
 ----------------------------------------------------------------------------- */

#include "CanSM_EcuM.h"

[!IF "$effChannels > 1"!][!//
#define CANSM_START_SEC_CONST_UNSPECIFIED
#include "CanSM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */
CONST(CanSM_ChannelConfigType, CANSM_CONST) CanSM_ChannelConfig[[!"$effChannels"!]] = {
[!LOOP "CanSMConfiguration/CanSMManagerNetwork/*"!][!//
[!INCLUDE "CanSM_Channel.m"!][!//
  { [!"$chBorL2"!]u, [!"$chBorTx"!]u, [!"$chBorCnt"!]u, [!"$chBorL1"!]u,[!//
[!IF "$anyPolling = 'true'"!] [!IF "$chPoll = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!],[!ENDIF!][!//
 [!"$chCtrlId"!]u, 0xFFu, 0xFFu, [!"$chNetHandle"!]u[!//
[!IF "$anyTrcv = 'true'"!], [!"$chTrcvId"!]u, [!IF "$chHasTrcv = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!ENDIF!][!//
[!IF "$anyPn = 'true' and $allPn = 'false'"!], [!IF "$chPn = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!ENDIF!][!//
[!IF "$anyTrcvInactive = 'true' and $allTrcvInactive = 'false'"!], [!IF "$chTrcvInactive = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!ENDIF!][!//
 }[!IF "not(node:islast())"!],[!ENDIF!]
[!ENDLOOP!]
};
#define CANSM_STOP_SEC_CONST_UNSPECIFIED
#include "CanSM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */

[!ENDIF!][!//
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
#define CANSM_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanSM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */
VAR(CanSM_ChannelVarRecordType, CANSM_VAR_NO_INIT) CanSM_ChannelVarRecord[[!"$effChannels"!]];
#define CANSM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanSM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */
[!ENDSELECT!]
