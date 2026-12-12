[!INCLUDE "BswM_Common.m"!][!CALL "BswM_InitModel"!][!//
/**********************************************************************************************************************
 *  COPYRIGHT
 *  -------------------------------------------------------------------------------------------------------------------
 *  \verbatim
 *                 Copyright (c) 2026 by AUTOSAR Configurator.
 *                 All rights reserved.
 *  \endverbatim
 *  -------------------------------------------------------------------------------------------------------------------
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: BswM_Lcfg.c
 *   Generation Time: [!"$generation_time"!]
 *            Module: BswM
 *         Generator: AUTOSAR Configurator EB Template Engine
 *
 *********************************************************************************************************************/

#define BSWM_LCFG_SOURCE

/* -----------------------------------------------------------------------------
    &&&~ MISRA JUSTIFICATION
 ----------------------------------------------------------------------------- */
/* PRQA S 0785, 0786 EOF */ /* MD_CSL_DistinctIdentifiers */

/* -----------------------------------------------------------------------------
    &&&~ INCLUDE
 ----------------------------------------------------------------------------- */
/* PRQA S 0857 EOF */ /* MD_MSR_1.1_857 */
#include "BswM.h"
#include "BswM_Private_Cfg.h"
#include "SchM_BswM.h"

#if !defined (BSWM_LOCAL)
# define BSWM_LOCAL static
#endif

#if !defined (BSWM_LOCAL_INLINE) /* COV_BSWM_LOCAL_INLINE */
# define BSWM_LOCAL_INLINE LOCAL_INLINE
#endif

[!VAR "_hasDefR" = "'false'"!][!IF "num:i($g_DeferredRuleCount) > 0"!][!VAR "_hasDefR" = "'true'"!][!ENDIF!][!//
[!VAR "_hasImm" = "$g_HasImmediateUser"!][!//
[!VAR "_hasRulesInd" = "'false'"!][!IF "num:i($g_RulesIndCount) > 0"!][!VAR "_hasRulesInd" = "'true'"!][!ENDIF!][!//
[!VAR "_hasTmr" = "'false'"!][!IF "$g_TimerNamesSorted != ''"!][!VAR "_hasTmr" = "'true'"!][!ENDIF!][!//
[!VAR "_needUpdateRuleStates" = "'false'"!][!IF "$g_AnyRuleTriggered = 'true' or $g_RuleControlEnabled = 'true'"!][!VAR "_needUpdateRuleStates" = "'true'"!][!ENDIF!][!//


#define BSWM_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

/* -----------------------------------------------------------------------------
    &&&~ LOCAL FUNCTION DECLARATIONS
 ----------------------------------------------------------------------------- */
[!IF "$g_UseRuleHandler = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_Action_RuleHandler()
 **********************************************************************************************************************/
/*!
 * \brief       Executes a rule.
 * \details     Arbitrates a rule and executes corresponding action list.
 * \param[in]   handleId       Id of the rule to execute.
 * \param[in]   partitionIdx   Current partition context.
 * \return      E_OK      No action list was executed or corresponding action list was completely executed.
 * \return      E_NOT_OK  Action list was aborted because an action failed.
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL FUNC(Std_ReturnType, BSWM_CODE) BswM_Action_RuleHandler(BswM_HandleType handleId,
                                                                   BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);

[!ENDIF!][!//
[!IF "$_needUpdateRuleStates = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_UpdateRuleStates()
 **********************************************************************************************************************/
/*!
 * \brief       Updates the state of a rule.
 * \details     Set rule state of passed ruleId to passed state.
 * \param[in]   ruleId         Id of the rule to update.
 * \param[in]   state          New state of the rule.
 * \param[in]   partitionIdx   Current partition context.
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL_INLINE FUNC(void, BSWM_CODE) BswM_UpdateRuleStates(BswM_SizeOfRuleStatesType ruleId,
                                                              BswM_RuleStatesType state,
                                                              BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);

[!ENDIF!][!//
[!IF "$g_UseTimerControl = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_UpdateTimer()
 **********************************************************************************************************************/
/*!
 * \brief       Updates a timer.
 * \details     Set timer value of passed timerId to passed value and calculates the new state.
 * \param[in]   timerId        Id of the timer to update.
 * \param[in]   value          New value of the timer.
 * \param[in]   partitionIdx   Current partition context.
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL_INLINE FUNC(void, BSWM_CODE) BswM_UpdateTimer(BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx,
                                                         BswM_SizeOfTimerValueType timerId,
                                                         BswM_TimerValueType value);

[!ENDIF!][!//
/*! \addtogroup    BswMGeneratedFunctions BswM Generated Functions
 * \{
 */
/* PRQA S 0779 FUNCTIONDECLARATIONS */ /* MD_MSR_Rule5.2_0779 */

/**********************************************************************************************************************
 *  BswM_InitGenVarAndInitAL_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * \brief       Initializes generated variables and executes action lists configured for initialization.
 * \details     Modifies values of mode request/notification ports and executes initial action lists.
 * \param[in]   partitionIdx  Index of current partition Context
 * \pre         -
 * \context     TASK
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_InitGenVarAndInitAL_[!"$g_PartitionName"!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);

/**********************************************************************************************************************
 *  BswM_ModeNotificationFct_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * \brief       Switch Modes of RTE and writes Mode Notification.
 * \details     forwards changed BswM Mode Notifications to RTE.
 * \pre         -
 * \context     TASK
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_ModeNotificationFct_[!"$g_PartitionName"!](void);

/**********************************************************************************************************************
 *  BswM_SwcModeRequestUpdateFct_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * \brief       Reads port values from RTE.
 * \details     Gets the current Mode Request/Notification values from RTE and stores them.
 * \pre         -
 * \context     TASK
 * \reentrant   TRUE
 * \synchronous TRUE
 */
BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_SwcModeRequestUpdateFct_[!"$g_PartitionName"!](void);

/**********************************************************************************************************************
 *  BswMActionListFunctions
 *********************************************************************************************************************/
/*! \defgroup    BswMActionListFunctions
 * \{
 */

/*!
 * \{
 * \brief       Executes the configured action list.
 * \details     Generated function which depends on the configuration. Executes all action list items.
 * \param[in]   partitionIdx  Index of current partition Context
 * \return      E_OK      Action list was completely executed.
 * \return      E_NOT_OK  Action list was aborted because an action failed.
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
[!LOOP "text:split($g_ALNames, '~')"!][!//
BSWM_LOCAL FUNC(Std_ReturnType, BSWM_CODE) BswM_ActionList_[!"."!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
[!ENDLOOP!][!//
/*! \} */ /* End of sharing description for BswMActionListFunctions */
/*! \} */ /* End of group BswMActionListFunctions */

/**********************************************************************************************************************
 *  BswMRuleFunctions
 *********************************************************************************************************************/
/*! \defgroup    BswMRuleFunctions
 * \{
 */

/*!
 * \{
 * \brief       Arbitrates the configured rule.
 * \details     Generated function which depends on the configuration. Arbitrates the rule and returns the action list
 *              which shall be executed.
 * \return      ID of action list to execute (BSWM_NO_ACTIONLIST if no ActionList shall be executed)
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
[!LOOP "text:split($g_RuleNames, '~')"!][!//
BSWM_LOCAL FUNC(BswM_HandleType, BSWM_CODE) BswM_Rule_[!"."!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
[!ENDLOOP!][!//
/*! \} */ /* End of sharing description for BswMRuleFunctions */
/*! \} */ /* End of group BswMRuleFunctions */
/* PRQA L:FUNCTIONDECLARATIONS */
/*! \} */ /* End of group BswMGeneratedFunctions */

#define BSWM_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"


/* -----------------------------------------------------------------------------
    &&&~ LOCAL VARIABLE DECLARATIONS
 ----------------------------------------------------------------------------- */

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


/* PRQA S 0310 GLOBALDATADECLARATIONS */ /* MD_BSWM_0310 */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  BswM_ActionLists
**********************************************************************************************************************/
/** 
  \var    BswM_ActionLists
  \details
  Element    Description
  FctPtr     Pointer to the array list function.
*/ 
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_ActionListsType, BSWM_CONST) BswM_ActionLists[[!"$g_ALCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    FctPtr */
[!LOOP "text:split($g_ALNames, '~')"!][!//
  [!VAR "_alName" = "."!][!//
  [!VAR "_prio" = "node:fallback(as:modconf('BswM')[1]/BswMConfig/*[1]/BswMModeControl/BswMActionList/*[node:name(.) = $_alName]/BswMActionListPriority, 0)"!][!//
  { /* [!"$@index"!] */ &BswM_ActionList_[!"$_alName"!] }[!IF "not(node:islast())"!],[!ENDIF!]  /* [Priority: [!"$_prio"!]] */  /* [AL_[!"$_alName"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomHasTableMap", "key" = "$_dKey"!][!VAR "_hasTbl" = "$g_Ret"!][!//
    [!IF "$_hasTbl = 'true'"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowCountMap", "key" = "$_dKey"!][!VAR "_rc" = "$g_Ret"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowNamesMap", "key" = "$_dKey"!][!VAR "_rnames" = "$g_Ret"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdIsDefMap", "key" = "$_dKey"!][!VAR "_eDef" = "$g_Ret"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValIsDefMap", "key" = "$_dKey"!][!VAR "_iDef" = "$g_Ret"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmIsDefMap", "key" = "$_dKey"!][!VAR "_imDef" = "$g_Ret"!][!//
/**********************************************************************************************************************
  BswM_[!"$_mapN"!]
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_[!"$_mapN"!]Type, BSWM_CONST) BswM_[!"$_mapN"!][[!"$_rc"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!LOOP "text:split($_rnames, ',')"!][!//
  [!VAR "_rpn" = "."!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortExtIdMap", "key" = "$_rpn"!][!VAR "_pext" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "$_rpn"!][!VAR "_pinit" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowImmStartMap", "key" = "$_rpn"!][!VAR "_rImmSt" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowImmEndMap", "key" = "$_rpn"!][!VAR "_rImmEn" = "$g_Ret"!][!//
  [!VAR "_comma" = "'false'"!][!//
  { /* [!"$@index"!] */ [!IF "$_hasExt = 'true' and $_eDef = 'false'"!][!"$_pext"!][!VAR "_comma" = "'true'"!][!ENDIF!][!IF "$_imUsed = 'true' and $_imDef = 'false'"!][!IF "$_comma = 'true'"!], [!ENDIF!][!"$_rImmEn"!], [!"$_rImmSt"!][!VAR "_comma" = "'true'"!][!ENDIF!][!IF "$_iDef = 'false'"!][!IF "$_comma = 'true'"!], [!ENDIF!][!"$_pinit"!][!ENDIF!] }[!IF "not(node:islast())"!],[!ENDIF!]  /* [[!"$_dKey"!]_[!"$@index"!], MRP_[!"$_rpn"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**********************************************************************************************************************
  BswM_DeferredRules
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_DeferredRulesType, BSWM_CONST) BswM_DeferredRules[[!"$g_DeferredRuleCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    RulesIdx        Referable Keys */
[!LOOP "text:split($g_DeferredRuleNames, '~')"!][!//
  [!VAR "_drn" = "."!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "$_drn"!][!VAR "_drid" = "$g_Ret"!][!//
  { /* [!"$@index"!] */ [!"$_drid"!]u }[!IF "not(node:islast())"!],[!ENDIF!]  /* [R_[!"$_drn"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**********************************************************************************************************************
  BswM_ImmediateUser
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_ImmediateUserType, BSWM_CONST) BswM_ImmediateUser[[!"$g_ImmUserCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!LOOP "text:split($g_ImmUserNames, '~')"!][!//
  [!VAR "_ipn" = "."!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortOnInitMap", "key" = "$_ipn"!][!IF "$g_Ret = 'true'"!][!VAR "_onStr" = "'TRUE'"!][!ELSE!][!VAR "_onStr" = "'FALSE'"!][!ENDIF!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_ImmEndMap", "key" = "$_ipn"!][!VAR "_iEnd" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_ImmStartMap", "key" = "$_ipn"!][!VAR "_iStart" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "$_ipn"!][!VAR "_idom" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInternalIdMap", "key" = "$_ipn"!][!VAR "_iiid" = "$g_Ret"!][!//
  [!VAR "_c" = "'false'"!][!//
  { /* [!"$@index"!] */ [!IF "$g_ImmOnInitIsDef = 'false'"!][!"$_onStr"!][!VAR "_c" = "'true'"!][!ENDIF!][!IF "$g_ImmEndIsDef = 'false'"!][!IF "$_c = 'true'"!], [!ENDIF!][!"$_iEnd"!][!VAR "_c" = "'true'"!][!ENDIF!][!IF "$g_ImmStartIsDef = 'false'"!][!IF "$_c = 'true'"!], [!ENDIF!][!"$_iStart"!][!ENDIF!] }[!IF "not(node:islast())"!],[!ENDIF!]  /* [Name: [!"$_ipn"!]] */  /* [MRP_[!"$_ipn"!], [!"$_idom"!]_[!"$_iiid"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

    [!ENDIF!][!//
/**********************************************************************************************************************
  BswM_InitGenVarAndInitAL
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_InitGenVarAndInitALType, BSWM_CONST) BswM_InitGenVarAndInitAL[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     InitGenVarAndInitAL */
  /*     0 */ &BswM_InitGenVarAndInitAL_[!"$g_PartitionName"!] 
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
/**********************************************************************************************************************
  BswM_ModeNotificationFct
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_PartitionFunctionType, BSWM_CONST) BswM_ModeNotificationFct[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     ModeNotificationFct */
  /*     0 */ &BswM_ModeNotificationFct_[!"$g_PartitionName"!] 
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**********************************************************************************************************************
  BswM_PartitionIdentifiers
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_PartitionIdentifiersType, BSWM_CONST) BswM_PartitionIdentifiers[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    PartitionSNV          PCPartitionConfigIdx */
  { /*     0 */ [!"$g_PartitionName"!],                   0u }
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  BswM_Rules
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_RulesType, BSWM_CONST) BswM_Rules[[!"$g_RuleCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!LOOP "text:split($g_RuleNames, '~')"!][!//
  [!VAR "_rn" = "."!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "$_rn"!][!VAR "_rid" = "$g_Ret"!][!//
  [!VAR "_rInit" = "node:fallback(as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]/BswMRuleInitState, 'BSWM_FALSE')"!][!//
  { /* [!"$@index"!] */ [!"$_rid"!]u, [!IF "$g_AllRuleInitSame = 'false'"!][!"$_rInit"!], [!ENDIF!][!"$_rid"!]u, &BswM_Rule_[!"$_rn"!] }[!IF "not(node:islast())"!],[!ENDIF!]  /* [R_[!"$_rn"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

    [!IF "$_hasRulesInd = 'true'"!][!//
/**********************************************************************************************************************
  BswM_RulesInd
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_RulesIndType, BSWM_CONST) BswM_RulesInd[[!"$g_RulesIndCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     RulesInd      Referable Keys */
[!LOOP "text:split($g_RulesIndList, '~')"!][!//
  [!VAR "_rrid" = "substring-before(., '::')"!][!//
  [!VAR "_rpn" = "substring-after(., '::')"!][!//
  /* [!"$@index"!] */ [!"$_rrid"!]u[!IF "not(node:islast())"!],[!ENDIF!]  /* [MRP_[!"$_rpn"!]] */
[!ENDLOOP!][!//
};
#define BSWM_STOP_SEC_CONST_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
/**********************************************************************************************************************
  BswM_SwcModeRequestUpdateFct
**********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(BswM_PartitionFunctionType, BSWM_CONST) BswM_SwcModeRequestUpdateFct[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     SwcModeRequestUpdateFct */
  /*     0 */ &BswM_SwcModeRequestUpdateFct_[!"$g_PartitionName"!] 
};
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  BswM_ActionListQueue
**********************************************************************************************************************/
/** 
  \var    BswM_ActionListQueue
  \brief  Variable to store action lists which shall be executed.
*/ 
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_ActionListQueueUType, BSWM_VAR_NO_INIT) BswM_ActionListQueue;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($g_ALNames, '~')"!][!//
  /* [!"$@index"!] */  /* [AL_[!"."!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_typeN" = "text:split(., '|')[4]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowCountMap", "key" = "$_dKey"!][!VAR "_rc" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowNamesMap", "key" = "$_dKey"!][!VAR "_rnames" = "$g_Ret"!][!//
/**********************************************************************************************************************
  BswM_[!"$_stateN"!]
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR([!"$_typeN"!], BSWM_VAR_NO_INIT) BswM_[!"$_stateN"!][[!"$_rc"!]];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($_rnames, ',')"!][!//
  /* [!"$@index"!] */  /* [[!"$_dKey"!]_[!"$@index"!], MRP_[!"."!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
/**********************************************************************************************************************
  BswM_ForcedActionListPriority
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_ForcedActionListPriorityType, BSWM_VAR_NO_INIT) BswM_ForcedActionListPriority;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
/**********************************************************************************************************************
  BswM_Initialized
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_InitializedType, BSWM_VAR_NO_INIT) BswM_Initialized;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
/**********************************************************************************************************************
  BswM_ModeRequestQueue
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_ModeRequestQueueType, BSWM_VAR_NO_INIT) BswM_ModeRequestQueue[[!"$g_ImmUserCount"!]];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($g_ImmUserNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "."!][!VAR "_idom" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInternalIdMap", "key" = "."!][!VAR "_iiid" = "$g_Ret"!][!//
  /* [!"$@index"!] */  /* [MRP_[!"."!], [!"$_idom"!]_[!"$_iiid"!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**********************************************************************************************************************
  BswM_QueueSemaphore
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_QueueSemaphoreType, BSWM_VAR_NO_INIT) BswM_QueueSemaphore;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  BswM_QueueWritten
**********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_QueueWrittenType, BSWM_VAR_NO_INIT) BswM_QueueWritten;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  BswM_RuleStates
**********************************************************************************************************************/
/** 
  \var    BswM_RuleStates
  \brief  Stores the last execution state of the rule.
*/ 
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_RuleStatesUType, BSWM_VAR_NO_INIT) BswM_RuleStates;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($g_RuleNames, '~')"!][!//
  /* [!"$@index"!] */  /* [R_[!"."!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
/**********************************************************************************************************************
  BswM_TimerState
**********************************************************************************************************************/
/** 
  \var    BswM_TimerState
  \brief  Variable to store current state of BswMTimer (STARTED, STOPPER OR EXPIRED).
*/ 
#define BSWM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_TimerStateUType, BSWM_VAR_NO_INIT) BswM_TimerState;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
  /* [!"$@index"!] */  /* [MRP_[!"."!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  BswM_TimerValue
**********************************************************************************************************************/
/** 
  \var    BswM_TimerValue
  \brief  Variable to store current timer values.
*/ 
#define BSWM_START_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
VAR(BswM_TimerValueUType, BSWM_VAR_NO_INIT) BswM_TimerValue;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
  /* Index        Referable Keys */
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
  /* [!"$@index"!] */  /* [MRP_[!"."!]] */
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//


/* PRQA L:GLOBALDATADECLARATIONS */

#define BSWM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

[!LOOP "text:split($g_SwitchPortNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortVarMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//

[!LOOP "text:split($g_DeferredSwcReqNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcReqNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_DeferredSwcNotifNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcNotifNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//


VAR(boolean, BSWM_VAR_NO_INIT) BswM_PreInitialized;
#define BSWM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"


#define BSWM_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

/* -----------------------------------------------------------------------------
    &&&~ FUNCTIONS
 ----------------------------------------------------------------------------- */

[!IF "$g_UseRuleHandler = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_Action_RuleHandler()
 **********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 *
 */
BSWM_LOCAL FUNC(Std_ReturnType, BSWM_CODE) BswM_Action_RuleHandler(BswM_HandleType handleId, BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx)
{
  BswM_HandleType actionListIndex;
  Std_ReturnType retVal = E_NOT_OK; /* PRQA S 2981 */ /* MD_MSR_RetVal */

#if ( BSWM_DEV_ERROR_DETECT == STD_ON )
  if (handleId < BswM_GetSizeOfRules(partitionIdx))
#endif
  {
    SchM_Enter_BswM_BSWM_EXCLUSIVE_AREA_0(); /* PRQA S 3109 */ /* MD_MSR_14.3 */
    actionListIndex = BswM_GetFctPtrOfRules(handleId, partitionIdx)(partitionIdx); /* SBSW_BSWM_RULEFCTPTR */
    SchM_Exit_BswM_BSWM_EXCLUSIVE_AREA_0(); /* PRQA S 3109 */ /* MD_MSR_14.3 */
    if(actionListIndex < BswM_GetSizeOfActionLists(partitionIdx))
    {
      retVal = BswM_GetFctPtrOfActionLists(actionListIndex, partitionIdx)(partitionIdx); /* SBSW_BSWM_ACTIONLISTFCTPTR */
    }
    else
    {
      retVal = E_OK;
    }
  }
  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */

  return retVal;
}

[!ENDIF!][!//
[!IF "$_needUpdateRuleStates = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_UpdateRuleStates()
 **********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 */
BSWM_LOCAL_INLINE FUNC(void, BSWM_CODE) BswM_UpdateRuleStates(BswM_SizeOfRuleStatesType ruleId,
                                                                   BswM_RuleStatesType state,
                                                                   BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx)
{
  if (ruleId < BswM_GetSizeOfRuleStates(partitionIdx))
  {
    BswM_SetRuleStates(ruleId, state, partitionIdx); /* SBSW_BSWM_SETRULESTATE */
  }

  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */
}

[!ENDIF!][!//
[!IF "$g_UseTimerControl = 'true'"!][!//
/**********************************************************************************************************************
 *  BswM_UpdateTimer()
 **********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 */
BSWM_LOCAL_INLINE FUNC(void, BSWM_CODE) BswM_UpdateTimer(BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx,
                                                              BswM_SizeOfTimerValueType timerId,
                                                              BswM_TimerValueType value)
{
  if (timerId < BswM_GetSizeOfTimerValue(partitionIdx))
  {
      SchM_Enter_BswM_BSWM_EXCLUSIVE_AREA_0(); /* PRQA S 3109 */ /* MD_MSR_14.3 */
      BswM_SetTimerValue(timerId, value, partitionIdx); /* SBSW_BSWM_SETTIMER */
      BswM_SetTimerState(timerId, (BswM_TimerStateType)((value != 0u) ? BSWM_TIMER_STARTED : BSWM_TIMER_STOPPED), partitionIdx); /* SBSW_BSWM_SETTIMER */
      SchM_Exit_BswM_BSWM_EXCLUSIVE_AREA_0(); /* PRQA S 3109 */ /* MD_MSR_14.3 */
  }
  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */
}

[!ENDIF!][!//
/**********************************************************************************************************************
 *  BswM_InitGenVarAndInitAL_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 */

BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_InitGenVarAndInitAL_[!"$g_PartitionName"!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx)
{

[!LOOP "text:split($g_SwitchPortNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortVarMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortInitMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!"$_v"!] = [!"$_iv"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_DeferredSwcReqNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!"$_v"!] = [!"$_iv"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcReqNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!"$_v"!] = [!"$_iv"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_DeferredSwcNotifNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!"$_v"!] = [!"$_iv"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcNotifNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!"$_v"!] = [!"$_iv"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_InitALNames, '~')"!][!//
  (void)BswM_ActionList_[!"."!](partitionIdx);
[!ENDLOOP!][!//
  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */
}

/**********************************************************************************************************************
 *  BswM_ModeNotificationFct_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 *
 *
 *
 *
 *
 *
 */
/* PRQA S 6010, 6030 */ /* MD_MSR_STPTH, MD_MSR_STCYC */
BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_ModeNotificationFct_[!"$g_PartitionName"!](void)
{
[!LOOP "text:split($g_SwitchPortNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortVarMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortInitMap", "key" = "."!][!VAR "_iv" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortRteNameMap", "key" = "."!][!VAR "_rn" = "$g_Ret"!][!//
  if([!"$_v"!] != [!"$_iv"!])
  {
    if(Rte_Switch_[!"$_rn"!]([!"$_v"!]) == RTE_E_OK)
    {
      [!"$_v"!] = [!"$_iv"!];
    }
  }
[!ENDLOOP!][!//
}

/**********************************************************************************************************************
 *  BswM_SwcModeRequestUpdateFct_[!"$g_PartitionName"!]
 *********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 *
 *
 *
 *
 */

BSWM_LOCAL FUNC(void, BSWM_CODE) BswM_SwcModeRequestUpdateFct_[!"$g_PartitionName"!](void)
{
[!IF "$g_HasDeferredSwcNotif = 'true'"!][!//
  uint32 mode;
[!LOOP "text:split($g_DeferredSwcNotifNames, '~')"!][!//
  [!VAR "_pn" = "."!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "$_pn"!][!VAR "_v" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "$_pn"!][!VAR "_t" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcGrpMap", "key" = "$_pn"!][!VAR "_grp" = "$g_Ret"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcProtoMap", "key" = "$_pn"!][!VAR "_proto" = "$g_Ret"!][!//
  mode = Rte_Mode_Notification_[!"$_pn"!]_[!"$_proto"!]();
  if (mode != RTE_TRANSITION_[!"$_grp"!])
  {
    [!"$_v"!] = ([!"$_t"!])mode;
  }
[!ENDLOOP!][!//
[!ENDIF!][!//
[!LOOP "text:split($g_DeferredSwcReqNames, '~')"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
  (void)Rte_Read_[!"$_v"!](&[!"$_v"!]); /* SBSW_BSWM_RTE_READ */
[!ENDLOOP!][!//
}

/**********************************************************************************************************************
 *  BswMActionListFunctions
 *********************************************************************************************************************/
/*!
 * Internal comment removed.
 *
 *
 *
 *
 *
 *
 */

[!LOOP "text:split($g_ALNames, '~')"!][!//
  [!VAR "_alName" = "."!][!//
  [!VAR "_itemsSort" = "''"!][!//
  [!LOOP "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMModeControl/BswMActionList/*[node:name(.) = $_alName]/BswMActionListItem/*"!][!//
    [!VAR "_idxPad" = "concat('00000', num:i(node:fallback(BswMActionListItemIndex, $@index)))"!][!//
    [!VAR "_idxPad" = "substring($_idxPad, string-length($_idxPad) - 4)"!][!//
    [!VAR "_itemsSort" = "concat($_itemsSort, $_idxPad, '::', @name, '~')"!][!//
  [!ENDLOOP!][!//
/**********************************************************************************************************************
 *  BswM_ActionList_[!"$_alName"!]
 *********************************************************************************************************************/
/* PRQA S 6010, 6030, 6050 1 */ /* MD_MSR_STPTH, MD_MSR_STCYC, MD_MSR_STCAL */
BSWM_LOCAL FUNC(Std_ReturnType, BSWM_CODE) BswM_ActionList_[!"$_alName"!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx)
{
[!LOOP "text:order(text:split($_itemsSort, '~'))"!][!//
  [!VAR "_itName" = "substring-after(., '::')"!][!//
  [!SELECT "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMModeControl/BswMActionList/*[node:name(.) = $_alName]/BswMActionListItem/*[node:name(.) = $_itName]"!][!//
[!CALL "BswM_RenderActionItem"!][!//
  [!ENDSELECT!][!//
[!ENDLOOP!][!//
  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */
  return E_OK;
}

[!ENDLOOP!][!//

/**********************************************************************************************************************
 *  BswMRuleFunctions
 *********************************************************************************************************************/

[!LOOP "text:split($g_RuleNames, '~')"!][!//
  [!VAR "_rn" = "."!][!//
  [!SELECT "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]"!][!//
    [!VAR "_lePath" = "BswMRuleExpressionRef"!][!//
    [!VAR "_leName" = "node:name(node:ref($_lePath))"!][!//
    [!VAR "_hasT" = "'false'"!][!VAR "_alT" = "''"!][!VAR "_trigT" = "'false'"!][!//
    [!IF "node:exists(BswMRuleTrueActionList) and node:exists(node:ref(BswMRuleTrueActionList))"!][!//
      [!VAR "_hasT" = "'true'"!][!//
      [!VAR "_alT" = "node:name(node:ref(BswMRuleTrueActionList))"!][!//
      [!IF "node:ref(BswMRuleTrueActionList)/BswMActionListExecution = 'BSWM_TRIGGER'"!][!VAR "_trigT" = "'true'"!][!ENDIF!][!//
    [!ENDIF!][!//
    [!VAR "_hasF" = "'false'"!][!VAR "_alF" = "''"!][!VAR "_trigF" = "'false'"!][!//
    [!IF "node:exists(BswMRuleFalseActionList) and node:exists(node:ref(BswMRuleFalseActionList))"!][!//
      [!VAR "_hasF" = "'true'"!][!//
      [!VAR "_alF" = "node:name(node:ref(BswMRuleFalseActionList))"!][!//
      [!IF "node:ref(BswMRuleFalseActionList)/BswMActionListExecution = 'BSWM_TRIGGER'"!][!VAR "_trigF" = "'true'"!][!ENDIF!][!//
    [!ENDIF!][!//
    [!VAR "g_TmpHasSideEffect" = "'false'"!][!//
    [!CALL "BswM_CheckSideEffect", "lePath" = "$_lePath"!][!//
    [!VAR "_bothCond" = "'false'"!][!//
    [!IF "$_hasT = 'true' and $_hasF = 'true' and $_trigT = 'false' and $_trigF = 'false'"!][!VAR "_bothCond" = "'true'"!][!ENDIF!][!//
/**********************************************************************************************************************
 *  BswM_Rule_[!"$_rn"!]
 *********************************************************************************************************************/

BSWM_LOCAL FUNC(BswM_HandleType, BSWM_CODE) BswM_Rule_[!"$_rn"!](BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx)
{
[!IF "$_bothCond = 'true'"!][!//
  BswM_HandleType retVal;
[!ELSE!][!//
  BswM_HandleType retVal = BSWM_NO_ACTIONLIST(partitionIdx);
[!ENDIF!][!//
  /* Evaluate logical expression [!"$_leName"!]. */[!IF "$g_TmpHasSideEffect = 'true'"!] /* PRQA S 3415 1 */ /* MD_BSWM_3415 */[!ENDIF!]
  if[!CALL "BswM_RenderLogicalExpr", "$_lePath"!]
  {
[!IF "$_hasT = 'true'"!][!//
  [!IF "$_trigT = 'true'"!][!//
    if( BswM_GetRuleStates(BSWM_ID_RULE_[!"$_rn"!], partitionIdx) != BSWM_TRUE ) /* COV_BSWM_TRIGGEREDRULEEXECUTION */
    {
      BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_TRUE, partitionIdx);
      /* Return triggered action list BswM_ActionList_[!"$_alT"!]. */
      retVal = BSWM_ID_AL_[!"$_alT"!];
    }
  [!ELSE!][!//
    [!IF "$_trigF = 'true' or $g_RuleControlEnabled = 'true'"!][!//
    BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_TRUE, partitionIdx);
    [!ENDIF!][!//
    /* Return conditional action list BswM_ActionList_[!"$_alT"!]. */
    retVal = BSWM_ID_AL_[!"$_alT"!];
  [!ENDIF!][!//
[!ELSE!][!//
  [!IF "$_trigF = 'true' or $g_RuleControlEnabled = 'true'"!][!//
    BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_TRUE, partitionIdx);
  [!ENDIF!][!//
    /* No true action list configured. */
[!ENDIF!][!//
  }
[!IF "$_hasF = 'true'"!][!//
  else
  {
  [!IF "$_trigF = 'true'"!][!//
    if( BswM_GetRuleStates(BSWM_ID_RULE_[!"$_rn"!], partitionIdx) != BSWM_FALSE ) /* COV_BSWM_TRIGGEREDRULEEXECUTION */
    {
      BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_FALSE, partitionIdx);
      /* Return triggered action list BswM_ActionList_[!"$_alF"!]. */
      retVal = BSWM_ID_AL_[!"$_alF"!];
    }
  [!ELSE!][!//
    [!IF "$_trigT = 'true' or $g_RuleControlEnabled = 'true'"!][!//
    BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_FALSE, partitionIdx);
    [!ENDIF!][!//
    /* Return conditional action list BswM_ActionList_[!"$_alF"!]. */
    retVal = BSWM_ID_AL_[!"$_alF"!];
  [!ENDIF!][!//
  }
[!ELSE!][!//
  [!IF "$_trigT = 'true' or $g_RuleControlEnabled = 'true'"!][!//
  else
  {
    BswM_UpdateRuleStates(BSWM_ID_RULE_[!"$_rn"!], BSWM_FALSE, partitionIdx);
    /* No false action list configured. */
  }
  [!ELSE!][!//
  /* No false action list configured. */
  [!ENDIF!][!//
[!ENDIF!][!//
  BSWM_DUMMY_STATEMENT(partitionIdx); /* PRQA S 1338, 2983, 3112 */ /* MD_MSR_DummyStmt */
  return retVal;
}

  [!ENDSELECT!][!//
[!ENDLOOP!][!//

#define BSWM_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"
