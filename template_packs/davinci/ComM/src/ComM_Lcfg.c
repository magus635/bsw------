[!INCLUDE "../ComM_Common.m"!][!CALL "ComM_InitModel"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: ComM_Lcfg.c
 *   Generation Time: [!"$g_GenTime"!]
 *            Module: ComM
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#define CCL_ASR_COMM_LCFG_MODULE

/**********************************************************************************************************************
   LOCAL MISRA / PCLINT JUSTIFICATION
**********************************************************************************************************************/
/* PRQA S 0779 EOF */ /* MD_MSR_Rule5.2_0779 */
/* PRQA S 0777 EOF */ /* MD_MSR_Rule5.1_0777 */
/* PRQA S 3453 EOF */ /* MD_MSR_FctLikeMacro */

/**********************************************************************************************************************
 *  INCLUDES
 **********************************************************************************************************************/
#include "ComM_Private_Cfg.h"
[!LOOP "text:split($g_BusSmHeaders, '~')"!][!//
#include "[!"."!]"
[!ENDLOOP!][!//
#include "Det.h"
#include "Rte_ComM.h"

# include "ComM_Lcfg.h"


#if defined( COMM_LOCAL )
#else
# define COMM_LOCAL static
#endif

/**********************************************************************************************************************
 *  LOCAL DATA PROTOTYPES
 **********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA PROTOTYPES
**********************************************************************************************************************/


/**********************************************************************************************************************
 *  LOCAL DATA
 **********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA
**********************************************************************************************************************/


/**********************************************************************************************************************
 *  GLOBAL DATA
 **********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
[!CALL "ComM_EmitObjects", "isExtern" = "'false'"!][!//


/**********************************************************************************************************************
 *  CONFIG POINTER
 **********************************************************************************************************************/
#if (COMM_USE_INIT_POINTER == STD_ON)
# define COMM_START_SEC_VAR_CLEARED_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
# include "ComM_MemMap.h"

P2CONST( ComM_ConfigType, AUTOMATIC, COMM_INIT_DATA ) ComM_ConfigPtr = NULL_PTR;

# define COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
# include "ComM_MemMap.h"
#endif

/**********************************************************************************************************************
 *  GLOBAL DATA ROM
 **********************************************************************************************************************/

#define COMM_START_SEC_CONST_UNSPECIFIED
 /* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "ComM_MemMap.h"

CONST(ComM_InhibitionStatusType, COMM_CONST) ComM_ECUGroupClassInit = [!"$g_GroupClassInit"!]; /* PRQA S 1533 */ /* MD_ComM_1533 */

#define COMM_STOP_SEC_CONST_UNSPECIFIED
 /* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "ComM_MemMap.h"


/**********************************************************************************************************************
 *  GLOBAL FUNCTIONS
 **********************************************************************************************************************/
#define COMM_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "ComM_MemMap.h"

 /* VCA Disable RCH-21: VCA_COMM_FUNCTION_NOT_USED_AND_NO_ANALYSIS_ENTRY */


[!LOOP "text:split($g_ChanOrder, '~')"!][!//
[!VAR "_cid" = "text:split(., '|')[1]"!][!//
/*********************************************************************************************************************
FUNCTION: ComM_MainFunction_[!"$_cid"!]
*********************************************************************************************************************/
/*!
 * \internal
 * - #10 Call the ComM_MainFunction() for the corresponding channel.
 * \endinternal
 */
 /* VCA NL RCH-21: VCA_COMM_FUNCTION_NOT_CALLED */
FUNC(void, COMM_CODE) ComM_MainFunction_[!"$_cid"!](void)
{
  /* ----- Development Error Checks ------------------------------------- */
  /* Not needed, ComM_MainFunction() performs an initialization check. */

  /* ----- Implementation ----------------------------------------------- */
  /* #10 Call the ComM_MainFunction() for the corresponding channel. */
  ComM_MainFunction((NetworkHandleType)[!"$_cid"!] );
}


[!ENDLOOP!][!//

/*********************************************************************************************************************
  FUNCTION: ComM_CurrentChannelRequestInit
*********************************************************************************************************************/
/*!
 * \internal
 * - #10 For each channel having Full Comm Request Notification feature enabled, initialize
 *       handleArray[] with the invalid user handle and numberOfRequesters with 0.
 * \endinternal
 */
FUNC(void, COMM_CODE) ComM_CurrentChannelRequestInit( void )
{
}
/*********************************************************************************************************************
  FUNCTION: ComM_CurrentChannelRequestNotification
*********************************************************************************************************************/
/*!
 * \internal
 * - #10 For each channel having Full Comm Request Notification feature enabled:
 *       1) update the handle list of users that are requesting FULL_COM,
 *       2) if detected a change, notify it via the corresponding Rte_Write_() function.
 * \endinternal
 */
 /* PRQA S 6030 1 */ /* MD_MSR_STCYC */
FUNC(void, COMM_CODE) ComM_CurrentChannelRequestNotification( NetworkHandleType Channel, ComM_SizeOfFullComRequestersType numberOfRequesters )
{
  COMM_DUMMY_STATEMENT(Channel); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */ /*lint -e{438} */
  COMM_DUMMY_STATEMENT(numberOfRequesters); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */ /*lint -e{438} */
} /* PRQA S 6030, 6050 */ /* MD_MSR_STCYC, MD_MSR_STCAL */

 /* VCA Enable: VCA_COMM_FUNCTION_NOT_USED_AND_NO_ANALYSIS_ENTRY */
 
#define COMM_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "ComM_MemMap.h"

/**********************************************************************************************************************
  END OF FILE: ComM_Lcfg.c
**********************************************************************************************************************/
