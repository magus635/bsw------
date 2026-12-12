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
 *              File: BswM_Private_Cfg.h
 *   Generation Time: [!"$generation_time"!]
 *            Module: BswM
 *         Generator: AUTOSAR Configurator EB Template Engine
 *
 *********************************************************************************************************************/

#if !defined(BSWM_PRIVATE_CFG_H)
#define BSWM_PRIVATE_CFG_H


/* -----------------------------------------------------------------------------
    &&&~ INCLUDE
 ----------------------------------------------------------------------------- */
#include "BswM_Cfg.h"
[!LOOP "text:split($g_PrivateIncludeList, '~')"!][!//
#include "[!"."!]" 
[!ENDLOOP!][!//



/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 **********************************************************************************************************************/


# define BSWM_FUNCTION_BASED STD_ON

#if (defined (BSWM_ACTIONLISTSTRUEIDXOFRULES))
# if ((BSWM_ACTIONLISTSTRUEIDXOFRULES == STD_ON) && defined (BSWM_NO_ACTIONLISTSTRUEIDXOFRULES))
#  define BSWM_NO_ACTIONLIST(partition) BSWM_NO_ACTIONLISTSTRUEIDXOFRULES
# endif
#endif
#if (defined(BSWM_NO_ACTIONLIST))
#else
# if(defined(BSWM_ACTIONLISTSFALSEIDXOFRULES))
#  if ((BSWM_ACTIONLISTSFALSEIDXOFRULES == STD_ON) && defined (BSWM_NO_ACTIONLISTSFALSEIDXOFRULES))
#   define BSWM_NO_ACTIONLIST(partition) BSWM_NO_ACTIONLISTSFALSEIDXOFRULES
#  endif
# endif
#endif
#if (defined(BSWM_NO_ACTIONLIST))
#else
# if(defined(BSWM_SIZEOFACTIONLISTS))
#  if (BSWM_SIZEOFACTIONLISTS == STD_ON)
#   define BSWM_NO_ACTIONLIST(partition) BswM_GetSizeOfActionLists(partition) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */
#  endif
# endif
#endif
#if (defined(BSWM_NO_ACTIONLIST))
#else
# define BSWM_NO_ACTIONLIST(partition) 255
#endif



[!VAR "_maxRIdLen" = "num:i(0)"!][!//
[!LOOP "text:split($g_RuleNames, '~')"!][!//
[!VAR "_l" = "num:i(string-length(concat('BSWM_ID_RULE_', .)))"!][!//
[!IF "num:i($_l) > num:i($_maxRIdLen)"!][!VAR "_maxRIdLen" = "$_l"!][!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "_maxRIdLen" = "num:i($_maxRIdLen + 1)"!][!//
[!LOOP "text:split($g_RuleNames, '~')"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ID_RULE_', .)", "width" = "$_maxRIdLen"!][!VAR "_padded" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "."!][!//
#define [!"$_padded"!][!"$g_Ret"!]u 
[!ENDLOOP!][!//

[!VAR "_maxALIdLen" = "num:i(0)"!][!//
[!LOOP "text:split($g_ALNames, '~')"!][!//
[!VAR "_l" = "num:i(string-length(concat('BSWM_ID_AL_', .)))"!][!//
[!IF "num:i($_l) > num:i($_maxALIdLen)"!][!VAR "_maxALIdLen" = "$_l"!][!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "_maxALIdLen" = "num:i($_maxALIdLen + 1)"!][!//
[!LOOP "text:split($g_ALNames, '~')"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ID_AL_', .)", "width" = "$_maxALIdLen"!][!VAR "_padded" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_ALIdMap", "key" = "."!][!//
#define [!"$_padded"!][!"$g_Ret"!]u 
[!ENDLOOP!][!//


/**********************************************************************************************************************
 *  GLOBAL FUNCTION MACROS
 **********************************************************************************************************************/
/** 
  \defgroup  DataAccessMacros  Data Access Macros
  \brief  generated data access macros to abstract the generated data from the code to read and write CONST or VAR data.
  \{
*/ 
  /* PRQA S 3453 Macros_3453 */  /* MD_MSR_FctLikeMacro */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL FUNCTION MACROS
**********************************************************************************************************************/
/** 
  \defgroup  BswMPCGetConstantDuplicatedRootDataMacros  BswM Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/ 
[!VAR "_hasDefR" = "'false'"!][!IF "num:i($g_DeferredRuleCount) > 0"!][!VAR "_hasDefR" = "'true'"!][!ENDIF!][!//
[!VAR "_hasImm" = "$g_HasImmediateUser"!][!//
[!VAR "_hasRulesInd" = "'false'"!][!IF "num:i($g_RulesIndCount) > 0"!][!VAR "_hasRulesInd" = "'true'"!][!ENDIF!][!//
[!VAR "_hasTmr" = "'false'"!][!IF "$g_TimerNamesSorted != ''"!][!VAR "_hasTmr" = "'true'"!][!ENDIF!][!//
[!VAR "_tmrCnt" = "num:i(count(text:split($g_TimerNamesSorted, '~')))"!][!//
#define BswM_GetPartitionIdentifiersOfPCConfig()                                                    BswM_PartitionIdentifiers  /**< the pointer to BswM_PartitionIdentifiers */
#define BswM_GetSizeOfPartitionIdentifiersOfPCConfig()                                              1u  /**< the number of accomplishable value elements in BswM_PartitionIdentifiers */
#define BswM_GetActionListQueueOfPCPartitionConfig(partitionIndex)                                  BswM_ActionListQueue.raw  /**< the pointer to BswM_ActionListQueue */
#define BswM_GetActionListsOfPCPartitionConfig(partitionIndex)                                      BswM_ActionLists  /**< the pointer to BswM_ActionLists */
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Get', $_mapN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_[!"$_mapN"!]  /**< the pointer to BswM_[!"$_mapN"!] */
[!CALL "BswM_PadRight", "str" = "concat('BswM_Get', $_stateN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_[!"$_stateN"!]  /**< the pointer to BswM_[!"$_stateN"!] */
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_GetDeferredRulesOfPCPartitionConfig(partitionIndex)                                    BswM_DeferredRules  /**< the pointer to BswM_DeferredRules */
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_GetForcedActionListPriorityOfPCPartitionConfig(partitionIndex)                         (&(BswM_ForcedActionListPriority))  /**< the pointer to BswM_ForcedActionListPriority */
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_GetImmediateUserOfPCPartitionConfig(partitionIndex)                                    BswM_ImmediateUser  /**< the pointer to BswM_ImmediateUser */
    [!ENDIF!][!//
#define BswM_GetInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)                              BswM_InitGenVarAndInitAL  /**< the pointer to BswM_InitGenVarAndInitAL */
#define BswM_GetInitializedOfPCPartitionConfig(partitionIndex)                                      (&(BswM_Initialized))  /**< the pointer to BswM_Initialized */
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_GetModeNotificationFctOfPCPartitionConfig(partitionIndex)                              BswM_ModeNotificationFct  /**< the pointer to BswM_ModeNotificationFct */
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_GetModeRequestQueueOfPCPartitionConfig(partitionIndex)                                 BswM_ModeRequestQueue  /**< the pointer to BswM_ModeRequestQueue */
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_GetQueueSemaphoreOfPCPartitionConfig(partitionIndex)                                   (&(BswM_QueueSemaphore))  /**< the pointer to BswM_QueueSemaphore */
#define BswM_GetQueueWrittenOfPCPartitionConfig(partitionIndex)                                     (&(BswM_QueueWritten))  /**< the pointer to BswM_QueueWritten */
#define BswM_GetRuleStatesOfPCPartitionConfig(partitionIndex)                                       BswM_RuleStates.raw  /**< the pointer to BswM_RuleStates */
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_GetRulesIndOfPCPartitionConfig(partitionIndex)                                         BswM_RulesInd  /**< the pointer to BswM_RulesInd */
    [!ENDIF!][!//
#define BswM_GetRulesOfPCPartitionConfig(partitionIndex)                                            BswM_Rules  /**< the pointer to BswM_Rules */
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfActionListsOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_ALCount"!]u  /**< the number of accomplishable value elements in BswM_ActionLists */
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowCountMap", "key" = "$_dKey"!][!VAR "_rc" = "$g_Ret"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOf', $_mapN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_rc"!]u  /**< the number of accomplishable value elements in BswM_[!"$_mapN"!] */
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOf', $_stateN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_rc"!]u  /**< the number of accomplishable value elements in BswM_[!"$_stateN"!] */
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfDeferredRulesOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_DeferredRuleCount"!]u  /**< the number of accomplishable value elements in BswM_DeferredRules */
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfImmediateUserOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_ImmUserCount"!]u  /**< the number of accomplishable value elements in BswM_ImmediateUser */
    [!ENDIF!][!//
#define BswM_GetSizeOfInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)                        1u  /**< the number of accomplishable value elements in BswM_InitGenVarAndInitAL */
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_GetSizeOfModeNotificationFctOfPCPartitionConfig(partitionIndex)                        1u  /**< the number of accomplishable value elements in BswM_ModeNotificationFct */
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfRuleStatesOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_RuleCount"!]u  /**< the number of accomplishable value elements in BswM_RuleStates */
    [!IF "$_hasRulesInd = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfRulesIndOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_RulesIndCount"!]u  /**< the number of accomplishable value elements in BswM_RulesInd */
    [!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfRulesOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_RuleCount"!]u  /**< the number of accomplishable value elements in BswM_Rules */
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_GetSizeOfSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)                    1u  /**< the number of accomplishable value elements in BswM_SwcModeRequestUpdateFct */
[!IF "$_hasTmr = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfTimerStateOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_tmrCnt"!]u  /**< the number of accomplishable value elements in BswM_TimerState */
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOfTimerValueOfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_tmrCnt"!]u  /**< the number of accomplishable value elements in BswM_TimerValue */
[!ENDIF!][!//
#define BswM_GetSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)                          BswM_SwcModeRequestUpdateFct  /**< the pointer to BswM_SwcModeRequestUpdateFct */
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_GetTimerStateOfPCPartitionConfig(partitionIndex)                                       BswM_TimerState.raw  /**< the pointer to BswM_TimerState */
#define BswM_GetTimerValueOfPCPartitionConfig(partitionIndex)                                       BswM_TimerValue.raw  /**< the pointer to BswM_TimerValue */
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCGetDuplicatedRootDataMacros  BswM Get Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated root data elements.
  \{
*/ 
#define BswM_GetSizeOfActionListQueueOfPCPartitionConfig(partitionIndex)                            BswM_GetSizeOfActionListsOfPCPartitionConfig(partitionIndex)  /**< the number of accomplishable value elements in BswM_ActionListQueue */
[!IF "$_hasImm = 'true'"!][!//
#define BswM_GetSizeOfModeRequestQueueOfPCPartitionConfig(partitionIndex)                           BswM_GetSizeOfImmediateUserOfPCPartitionConfig(partitionIndex)  /**< the number of accomplishable value elements in BswM_ModeRequestQueue */
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCGetDataMacros  BswM Get Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read CONST and VAR data.
  \{
*/ 
#define BswM_GetActionListQueue(Index, partitionIndex)                                              (BswM_GetActionListQueueOfPCPartitionConfig(partitionIndex)[(Index)])
#define BswM_GetFctPtrOfActionLists(Index, partitionIndex)                                          (BswM_GetActionListsOfPCPartitionConfig(partitionIndex)[(Index)].FctPtrOfActionLists)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdIsDefMap", "key" = "$_dKey"!][!VAR "_eDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValIsDefMap", "key" = "$_dKey"!][!VAR "_iDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmIsDefMap", "key" = "$_dKey"!][!VAR "_imDef" = "$g_Ret"!][!//
    [!IF "$_hasExt = 'true' and $_eDef = 'false'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetExternalIdOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](BswM_Get[!"$_mapN"!]OfPCPartitionConfig(partitionIndex)[(Index)].ExternalIdOf[!"$_mapN"!])
    [!ENDIF!][!//
    [!IF "$_imUsed = 'true' and $_imDef = 'false'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetImmediateUserEndIdxOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](BswM_Get[!"$_mapN"!]OfPCPartitionConfig(partitionIndex)[(Index)].ImmediateUserEndIdxOf[!"$_mapN"!])
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetImmediateUserStartIdxOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](BswM_Get[!"$_mapN"!]OfPCPartitionConfig(partitionIndex)[(Index)].ImmediateUserStartIdxOf[!"$_mapN"!])
    [!ENDIF!][!//
    [!IF "$_iDef = 'false'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetInitValueOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](BswM_Get[!"$_mapN"!]OfPCPartitionConfig(partitionIndex)[(Index)].InitValueOf[!"$_mapN"!])
    [!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Get', $_stateN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](BswM_Get[!"$_stateN"!]OfPCPartitionConfig(partitionIndex)[(Index)])
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_GetRulesIdxOfDeferredRules(Index, partitionIndex)                                      (BswM_GetDeferredRulesOfPCPartitionConfig(partitionIndex)[(Index)].RulesIdxOfDeferredRules)
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_GetForcedActionListPriority(partitionIndex)                                            ((*(BswM_GetForcedActionListPriorityOfPCPartitionConfig(partitionIndex))))
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
      [!IF "$g_ImmOnInitIsDef = 'false'"!][!//
#define BswM_IsOnInitOfImmediateUser(Index, partitionIndex)                                         ((BswM_GetImmediateUserOfPCPartitionConfig(partitionIndex)[(Index)].OnInitOfImmediateUser) != FALSE)
      [!ENDIF!][!//
      [!IF "$g_ImmEndIsDef = 'false'"!][!//
#define BswM_GetRulesIndEndIdxOfImmediateUser(Index, partitionIndex)                                (BswM_GetImmediateUserOfPCPartitionConfig(partitionIndex)[(Index)].RulesIndEndIdxOfImmediateUser)
      [!ENDIF!][!//
      [!IF "$g_ImmStartIsDef = 'false'"!][!//
#define BswM_GetRulesIndStartIdxOfImmediateUser(Index, partitionIndex)                              (BswM_GetImmediateUserOfPCPartitionConfig(partitionIndex)[(Index)].RulesIndStartIdxOfImmediateUser)
      [!ENDIF!][!//
    [!ENDIF!][!//
#define BswM_GetInitGenVarAndInitAL(Index, partitionIndex)                                          (BswM_GetInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)[(Index)])
#define BswM_IsInitialized(partitionIndex)                                                          (((*(BswM_GetInitializedOfPCPartitionConfig(partitionIndex)))) != FALSE)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_GetModeNotificationFct(Index, partitionIndex)                                          (BswM_GetModeNotificationFctOfPCPartitionConfig(partitionIndex)[(Index)])
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_GetModeRequestQueue(Index, partitionIndex)                                             (BswM_GetModeRequestQueueOfPCPartitionConfig(partitionIndex)[(Index)])
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_GetPCPartitionConfigIdxOfPartitionIdentifiers(Index)                                   (BswM_GetPartitionIdentifiersOfPCConfig()[(Index)].PCPartitionConfigIdxOfPartitionIdentifiers)
#define BswM_GetPartitionSNVOfPartitionIdentifiers(Index)                                           (BswM_GetPartitionIdentifiersOfPCConfig()[(Index)].PartitionSNVOfPartitionIdentifiers)
#define BswM_GetQueueSemaphore(partitionIndex)                                                      ((*(BswM_GetQueueSemaphoreOfPCPartitionConfig(partitionIndex))))
#define BswM_IsQueueWritten(partitionIndex)                                                         (((*(BswM_GetQueueWrittenOfPCPartitionConfig(partitionIndex)))) != FALSE)
#define BswM_GetRuleStates(Index, partitionIndex)                                                   (BswM_GetRuleStatesOfPCPartitionConfig(partitionIndex)[(Index)])
#define BswM_GetFctPtrOfRules(Index, partitionIndex)                                                (BswM_GetRulesOfPCPartitionConfig(partitionIndex)[(Index)].FctPtrOfRules)
#define BswM_GetIdOfRules(Index, partitionIndex)                                                    (BswM_GetRulesOfPCPartitionConfig(partitionIndex)[(Index)].IdOfRules)
    [!IF "$g_AllRuleInitSame = 'false'"!][!//
#define BswM_GetInitOfRules(Index, partitionIndex)                                                  (BswM_GetRulesOfPCPartitionConfig(partitionIndex)[(Index)].InitOfRules)
    [!ENDIF!][!//
#define BswM_GetRuleStatesIdxOfRules(Index, partitionIndex)                                         (BswM_GetRulesOfPCPartitionConfig(partitionIndex)[(Index)].RuleStatesIdxOfRules)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_GetRulesInd(Index, partitionIndex)                                                     (BswM_GetRulesIndOfPCPartitionConfig(partitionIndex)[(Index)])
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_GetSwcModeRequestUpdateFct(Index, partitionIndex)                                      (BswM_GetSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)[(Index)])
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_GetTimerState(Index, partitionIndex)                                                   (BswM_GetTimerStateOfPCPartitionConfig(partitionIndex)[(Index)])
#define BswM_GetTimerValue(Index, partitionIndex)                                                   (BswM_GetTimerValueOfPCPartitionConfig(partitionIndex)[(Index)])
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCGetDeduplicatedDataMacros  BswM Get Deduplicated Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated data elements.
  \{
*/ 
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdIsDefMap", "key" = "$_dKey"!][!VAR "_eDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdEq2Map", "key" = "$_dKey"!][!VAR "_eEq2" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValIsDefMap", "key" = "$_dKey"!][!VAR "_iDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValEq2Map", "key" = "$_dKey"!][!VAR "_iEq2" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmIsDefMap", "key" = "$_dKey"!][!VAR "_imDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmStartEq2Map", "key" = "$_dKey"!][!VAR "_imSEq2" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmEndEq2Map", "key" = "$_dKey"!][!VAR "_imEEq2" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedIsDefMap", "key" = "$_dKey"!][!VAR "_imuDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedEq2Map", "key" = "$_dKey"!][!VAR "_imuEq2" = "$g_Ret"!][!//
    [!IF "$_hasExt = 'true' and $_eDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetExternalIdOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_eEq2"!]  /**< External id of [!"$_srcDef"!]. */
    [!ENDIF!][!//
    [!IF "$_imUsed = 'true'"!][!//
      [!IF "$_imDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetImmediateUserEndIdxOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_imEEq2"!]  /**< the end index of the 0:n relation pointing to BswM_ImmediateUser */
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetImmediateUserStartIdxOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_imSEq2"!]  /**< the start index of the 0:n relation pointing to BswM_ImmediateUser */
      [!ENDIF!][!//
      [!IF "$_imuDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_IsImmediateUserUsedOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]((([!"$_imuEq2"!])) != FALSE)  /**< TRUE, if the 0:n relation has 1 relation pointing to BswM_ImmediateUser */
      [!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_IsImmediateUserUsedOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](((boolean)(BswM_GetImmediateUserStartIdxOf[!"$_mapN"!](((Index)), (partitionIndex)) != BSWM_NO_IMMEDIATEUSERSTARTIDXOF[!"$_mapU"!])) != FALSE)  /**< TRUE, if the 0:n relation has 1 relation pointing to BswM_ImmediateUser */
      [!ENDIF!][!//
    [!ENDIF!][!//
    [!IF "$_iDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetInitValueOf', $_mapN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$_iEq2"!]  /**< Initialization value of port. */
    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "$_dKey = 'GENERIC' and $_hasImm = 'true'"!][!//
    [!IF "$g_ImmOnInitIsDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_IsOnInitOfImmediateUser', $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]((([!"$g_ImmOnInitEq2"!])) != FALSE)  /**< Arbitrate depending rules on initialization. */
    [!ENDIF!][!//
    [!IF "$g_ImmEndIsDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetRulesIndEndIdxOfImmediateUser', $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_ImmEndEq2"!]  /**< the end index of the 0:n relation pointing to BswM_RulesInd */
    [!ENDIF!][!//
    [!IF "$g_ImmStartIsDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetRulesIndStartIdxOfImmediateUser', $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_ImmStartEq2"!]  /**< the start index of the 0:n relation pointing to BswM_RulesInd */
    [!ENDIF!][!//
    [!IF "$g_ImmUsedIsDef = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_IsRulesIndUsedOfImmediateUser', $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]((([!"$g_ImmUsedEq2"!])) != FALSE)  /**< TRUE, if the 0:n relation has 1 relation pointing to BswM_RulesInd */
    [!ELSE!][!//
#define BswM_IsRulesIndUsedOfImmediateUser(Index, partitionIndex)                                   (((boolean)(BswM_GetRulesIndStartIdxOfImmediateUser(((Index)), (partitionIndex)) != BSWM_NO_RULESINDSTARTIDXOFIMMEDIATEUSER)) != FALSE)  /**< TRUE, if the 0:n relation has 1 relation pointing to BswM_RulesInd */
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$g_AllRuleInitSame = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetInitOfRules', $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!][!"$g_CommonRuleInit"!]  /**< Initialization value of rule state (TRUE, FALSE, UNDEFINED or DEACTIVATED). */
[!ENDIF!][!//
#define BswM_GetSizeOfActionListQueue(partitionIndex)                                               BswM_GetSizeOfActionListQueueOfPCPartitionConfig(partitionIndex)
#define BswM_GetSizeOfActionLists(partitionIndex)                                                   BswM_GetSizeOfActionListsOfPCPartitionConfig(partitionIndex)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_GetSizeOf[!"$_mapN"!]OfPCPartitionConfig(partitionIndex)
[!CALL "BswM_PadRight", "str" = "concat('BswM_GetSizeOf', $_stateN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_GetSizeOf[!"$_stateN"!]OfPCPartitionConfig(partitionIndex)
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_GetSizeOfDeferredRules(partitionIndex)                                                 BswM_GetSizeOfDeferredRulesOfPCPartitionConfig(partitionIndex)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_GetSizeOfImmediateUser(partitionIndex)                                                 BswM_GetSizeOfImmediateUserOfPCPartitionConfig(partitionIndex)
    [!ENDIF!][!//
#define BswM_GetSizeOfInitGenVarAndInitAL(partitionIndex)                                           BswM_GetSizeOfInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_GetSizeOfModeNotificationFct(partitionIndex)                                           BswM_GetSizeOfModeNotificationFctOfPCPartitionConfig(partitionIndex)
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_GetSizeOfModeRequestQueue(partitionIndex)                                              BswM_GetSizeOfModeRequestQueueOfPCPartitionConfig(partitionIndex)
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_GetSizeOfPartitionIdentifiers()                                                        BswM_GetSizeOfPartitionIdentifiersOfPCConfig()
#define BswM_GetSizeOfRuleStates(partitionIndex)                                                    BswM_GetSizeOfRuleStatesOfPCPartitionConfig(partitionIndex)
#define BswM_GetSizeOfRules(partitionIndex)                                                         BswM_GetSizeOfRulesOfPCPartitionConfig(partitionIndex)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_GetSizeOfRulesInd(partitionIndex)                                                      BswM_GetSizeOfRulesIndOfPCPartitionConfig(partitionIndex)
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_GetSizeOfSwcModeRequestUpdateFct(partitionIndex)                                       BswM_GetSizeOfSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_GetSizeOfTimerState(partitionIndex)                                                    BswM_GetSizeOfTimerStateOfPCPartitionConfig(partitionIndex)
#define BswM_GetSizeOfTimerValue(partitionIndex)                                                    BswM_GetSizeOfTimerValueOfPCPartitionConfig(partitionIndex)
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCSetDataMacros  BswM Set Data Macros (PRE_COMPILE)
  \brief  These macros can be used to write data.
  \{
*/ 
#define BswM_SetActionListQueue(Index, Value, partitionIndex)                                       BswM_GetActionListQueueOfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Set', $_stateN, $BSWM_LP, 'Index, Value, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_Get[!"$_stateN"!]OfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_SetForcedActionListPriority(Value, partitionIndex)                                     (*(BswM_GetForcedActionListPriorityOfPCPartitionConfig(partitionIndex))) = (Value)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
#define BswM_SetInitialized(Value, partitionIndex)                                                  (*(BswM_GetInitializedOfPCPartitionConfig(partitionIndex))) = (Value)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
#define BswM_SetModeRequestQueue(Index, Value, partitionIndex)                                      BswM_GetModeRequestQueueOfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_SetQueueSemaphore(Value, partitionIndex)                                               (*(BswM_GetQueueSemaphoreOfPCPartitionConfig(partitionIndex))) = (Value)
#define BswM_SetQueueWritten(Value, partitionIndex)                                                 (*(BswM_GetQueueWrittenOfPCPartitionConfig(partitionIndex))) = (Value)
#define BswM_SetRuleStates(Index, Value, partitionIndex)                                            BswM_GetRuleStatesOfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_SetTimerState(Index, Value, partitionIndex)                                            BswM_GetTimerStateOfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
#define BswM_SetTimerValue(Index, Value, partitionIndex)                                            BswM_GetTimerValueOfPCPartitionConfig(partitionIndex)[(Index)] = (Value)
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCHasMacros  BswM Has Macros (PRE_COMPILE)
  \brief  These macros can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/ 
#define BswM_HasActionListQueue(partitionIndex)                                                     (TRUE != FALSE)
#define BswM_HasActionLists(partitionIndex)                                                         (TRUE != FALSE)
#define BswM_HasFctPtrOfActionLists(partitionIndex)                                                 (TRUE != FALSE)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Has', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
    [!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasExternalIdOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
    [!ENDIF!][!//
    [!IF "$_imUsed = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasImmediateUserEndIdxOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasImmediateUserStartIdxOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasImmediateUserUsedOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
    [!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasInitValueOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_Has', $_stateN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_HasDeferredRules(partitionIndex)                                                       (TRUE != FALSE)
#define BswM_HasRulesIdxOfDeferredRules(partitionIndex)                                             (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_HasForcedActionListPriority(partitionIndex)                                            (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasImmediateUser(partitionIndex)                                                       (TRUE != FALSE)
#define BswM_HasOnInitOfImmediateUser(partitionIndex)                                               (TRUE != FALSE)
#define BswM_HasRulesIndEndIdxOfImmediateUser(partitionIndex)                                       (TRUE != FALSE)
#define BswM_HasRulesIndStartIdxOfImmediateUser(partitionIndex)                                     (TRUE != FALSE)
#define BswM_HasRulesIndUsedOfImmediateUser(partitionIndex)                                         (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasInitGenVarAndInitAL(partitionIndex)                                                 (TRUE != FALSE)
#define BswM_HasInitialized(partitionIndex)                                                         (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_HasModeNotificationFct(partitionIndex)                                                 (TRUE != FALSE)
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasModeRequestQueue(partitionIndex)                                                    (TRUE != FALSE)
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_HasPartitionIdentifiers()                                                              (TRUE != FALSE)
#define BswM_HasPCPartitionConfigIdxOfPartitionIdentifiers()                                        (TRUE != FALSE)
#define BswM_HasPartitionSNVOfPartitionIdentifiers()                                                (TRUE != FALSE)
#define BswM_HasQueueSemaphore(partitionIndex)                                                      (TRUE != FALSE)
#define BswM_HasQueueWritten(partitionIndex)                                                        (TRUE != FALSE)
#define BswM_HasRuleStates(partitionIndex)                                                          (TRUE != FALSE)
#define BswM_HasRules(partitionIndex)                                                               (TRUE != FALSE)
#define BswM_HasFctPtrOfRules(partitionIndex)                                                       (TRUE != FALSE)
#define BswM_HasIdOfRules(partitionIndex)                                                           (TRUE != FALSE)
#define BswM_HasInitOfRules(partitionIndex)                                                         (TRUE != FALSE)
#define BswM_HasRuleStatesIdxOfRules(partitionIndex)                                                (TRUE != FALSE)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_HasRulesInd(partitionIndex)                                                            (TRUE != FALSE)
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_HasSizeOfActionListQueue(partitionIndex)                                               (TRUE != FALSE)
#define BswM_HasSizeOfActionLists(partitionIndex)                                                   (TRUE != FALSE)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasSizeOf', $_mapN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasSizeOf', $_stateN, $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_HasSizeOfDeferredRules(partitionIndex)                                                 (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasSizeOfImmediateUser(partitionIndex)                                                 (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasSizeOfInitGenVarAndInitAL(partitionIndex)                                           (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_HasSizeOfModeNotificationFct(partitionIndex)                                           (TRUE != FALSE)
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasSizeOfModeRequestQueue(partitionIndex)                                              (TRUE != FALSE)
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_HasSizeOfPartitionIdentifiers()                                                        (TRUE != FALSE)
#define BswM_HasSizeOfRuleStates(partitionIndex)                                                    (TRUE != FALSE)
#define BswM_HasSizeOfRules(partitionIndex)                                                         (TRUE != FALSE)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_HasSizeOfRulesInd(partitionIndex)                                                      (TRUE != FALSE)
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_HasSizeOfSwcModeRequestUpdateFct(partitionIndex)                                       (TRUE != FALSE)
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_HasSizeOfTimerState(partitionIndex)                                                    (TRUE != FALSE)
#define BswM_HasSizeOfTimerValue(partitionIndex)                                                    (TRUE != FALSE)
[!ENDIF!][!//
#define BswM_HasSwcModeRequestUpdateFct(partitionIndex)                                             (TRUE != FALSE)
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_HasTimerState(partitionIndex)                                                          (TRUE != FALSE)
#define BswM_HasTimerValue(partitionIndex)                                                          (TRUE != FALSE)
[!ENDIF!][!//
#define BswM_HasPCConfig()                                                                          (TRUE != FALSE)
#define BswM_HasPCPartitionConfigOfPCConfig()                                                       (TRUE != FALSE)
#define BswM_HasPartitionIdentifiersOfPCConfig()                                                    (TRUE != FALSE)
#define BswM_HasSizeOfPartitionIdentifiersOfPCConfig()                                              (TRUE != FALSE)
#define BswM_HasPCPartitionConfig()                                                                 (TRUE != FALSE)
#define BswM_HasActionListQueueOfPCPartitionConfig(partitionIndex)                                  (TRUE != FALSE)
#define BswM_HasActionListsOfPCPartitionConfig(partitionIndex)                                      (TRUE != FALSE)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Has', $_mapN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_Has', $_stateN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_HasDeferredRulesOfPCPartitionConfig(partitionIndex)                                    (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_HasForcedActionListPriorityOfPCPartitionConfig(partitionIndex)                         (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasImmediateUserOfPCPartitionConfig(partitionIndex)                                    (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)                              (TRUE != FALSE)
#define BswM_HasInitializedOfPCPartitionConfig(partitionIndex)                                      (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_HasModeNotificationFctOfPCPartitionConfig(partitionIndex)                              (TRUE != FALSE)
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasModeRequestQueueOfPCPartitionConfig(partitionIndex)                                 (TRUE != FALSE)
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_HasQueueSemaphoreOfPCPartitionConfig(partitionIndex)                                   (TRUE != FALSE)
#define BswM_HasQueueWrittenOfPCPartitionConfig(partitionIndex)                                     (TRUE != FALSE)
#define BswM_HasRuleStatesOfPCPartitionConfig(partitionIndex)                                       (TRUE != FALSE)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_HasRulesIndOfPCPartitionConfig(partitionIndex)                                         (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasRulesOfPCPartitionConfig(partitionIndex)                                            (TRUE != FALSE)
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_HasSizeOfActionListQueueOfPCPartitionConfig(partitionIndex)                            (TRUE != FALSE)
#define BswM_HasSizeOfActionListsOfPCPartitionConfig(partitionIndex)                                (TRUE != FALSE)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasSizeOf', $_mapN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
[!CALL "BswM_PadRight", "str" = "concat('BswM_HasSizeOf', $_stateN, 'OfPCPartitionConfig', $BSWM_LP, 'partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!](TRUE != FALSE)
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BswM_HasSizeOfDeferredRulesOfPCPartitionConfig(partitionIndex)                              (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasSizeOfImmediateUserOfPCPartitionConfig(partitionIndex)                              (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasSizeOfInitGenVarAndInitALOfPCPartitionConfig(partitionIndex)                        (TRUE != FALSE)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BswM_HasSizeOfModeNotificationFctOfPCPartitionConfig(partitionIndex)                        (TRUE != FALSE)
    [!IF "$_hasImm = 'true'"!][!//
#define BswM_HasSizeOfModeRequestQueueOfPCPartitionConfig(partitionIndex)                           (TRUE != FALSE)
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_HasSizeOfRuleStatesOfPCPartitionConfig(partitionIndex)                                 (TRUE != FALSE)
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BswM_HasSizeOfRulesIndOfPCPartitionConfig(partitionIndex)                                   (TRUE != FALSE)
    [!ENDIF!][!//
#define BswM_HasSizeOfRulesOfPCPartitionConfig(partitionIndex)                                      (TRUE != FALSE)
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BswM_HasSizeOfSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)                    (TRUE != FALSE)
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_HasSizeOfTimerStateOfPCPartitionConfig(partitionIndex)                                 (TRUE != FALSE)
#define BswM_HasSizeOfTimerValueOfPCPartitionConfig(partitionIndex)                                 (TRUE != FALSE)
[!ENDIF!][!//
#define BswM_HasSwcModeRequestUpdateFctOfPCPartitionConfig(partitionIndex)                          (TRUE != FALSE)
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_HasTimerStateOfPCPartitionConfig(partitionIndex)                                       (TRUE != FALSE)
#define BswM_HasTimerValueOfPCPartitionConfig(partitionIndex)                                       (TRUE != FALSE)
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCIncrementDataMacros  BswM Increment Data Macros (PRE_COMPILE)
  \brief  These macros can be used to increment VAR data with numerical nature.
  \{
*/ 
#define BswM_IncActionListQueue(Index, partitionIndex)                                              BswM_GetActionListQueue(((Index)), (partitionIndex))++
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Inc', $_stateN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_Get[!"$_stateN"!](((Index)), (partitionIndex))++
  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_IncForcedActionListPriority(partitionIndex)                                            BswM_GetForcedActionListPriority(partitionIndex)++
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
#define BswM_IncModeRequestQueue(Index, partitionIndex)                                             BswM_GetModeRequestQueue(((Index)), (partitionIndex))++
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_IncQueueSemaphore(partitionIndex)                                                      BswM_GetQueueSemaphore(partitionIndex)++
#define BswM_IncRuleStates(Index, partitionIndex)                                                   BswM_GetRuleStates(((Index)), (partitionIndex))++
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_IncTimerState(Index, partitionIndex)                                                   BswM_GetTimerState(((Index)), (partitionIndex))++
#define BswM_IncTimerValue(Index, partitionIndex)                                                   BswM_GetTimerValue(((Index)), (partitionIndex))++
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCDecrementDataMacros  BswM Decrement Data Macros (PRE_COMPILE)
  \brief  These macros can be used to decrement VAR data with numerical nature.
  \{
*/ 
#define BswM_DecActionListQueue(Index, partitionIndex)                                              BswM_GetActionListQueue(((Index)), (partitionIndex))--
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Dec', $_stateN, $BSWM_LP, 'Index, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_Get[!"$_stateN"!](((Index)), (partitionIndex))--
  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_DecForcedActionListPriority(partitionIndex)                                            BswM_GetForcedActionListPriority(partitionIndex)--
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
#define BswM_DecModeRequestQueue(Index, partitionIndex)                                             BswM_GetModeRequestQueue(((Index)), (partitionIndex))--
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_DecQueueSemaphore(partitionIndex)                                                      BswM_GetQueueSemaphore(partitionIndex)--
#define BswM_DecRuleStates(Index, partitionIndex)                                                   BswM_GetRuleStates(((Index)), (partitionIndex))--
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_DecTimerState(Index, partitionIndex)                                                   BswM_GetTimerState(((Index)), (partitionIndex))--
#define BswM_DecTimerValue(Index, partitionIndex)                                                   BswM_GetTimerValue(((Index)), (partitionIndex))--
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCAddDataMacros  BswM Add Data Macros (PRE_COMPILE)
  \brief  These macros can be used to add VAR data with numerical nature.
  \{
*/ 
#define BswM_AddActionListQueue(Index, Value, partitionIndex)                                       BswM_SetActionListQueue(Index, (BswM_GetActionListQueue(((Index)), (partitionIndex)) + Value), partitionIndex)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Add', $_stateN, $BSWM_LP, 'Index, Value, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_Set[!"$_stateN"!](Index, (BswM_Get[!"$_stateN"!](((Index)), (partitionIndex)) + Value), partitionIndex)
  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_AddForcedActionListPriority(Value, partitionIndex)                                     BswM_SetForcedActionListPriority((BswM_GetForcedActionListPriority(partitionIndex) + Value), partitionIndex)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
#define BswM_AddModeRequestQueue(Index, Value, partitionIndex)                                      BswM_SetModeRequestQueue(Index, (BswM_GetModeRequestQueue(((Index)), (partitionIndex)) + Value), partitionIndex)
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_AddQueueSemaphore(Value, partitionIndex)                                               BswM_SetQueueSemaphore((BswM_GetQueueSemaphore(partitionIndex) + Value), partitionIndex)
#define BswM_AddRuleStates(Index, Value, partitionIndex)                                            BswM_SetRuleStates(Index, (BswM_GetRuleStates(((Index)), (partitionIndex)) + Value), partitionIndex)
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_AddTimerState(Index, Value, partitionIndex)                                            BswM_SetTimerState(Index, (BswM_GetTimerState(((Index)), (partitionIndex)) + Value), partitionIndex)
#define BswM_AddTimerValue(Index, Value, partitionIndex)                                            BswM_SetTimerValue(Index, (BswM_GetTimerValue(((Index)), (partitionIndex)) + Value), partitionIndex)
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCSubstractDataMacros  BswM Substract Data Macros (PRE_COMPILE)
  \brief  These macros can be used to substract VAR data with numerical nature.
  \{
*/ 
#define BswM_SubActionListQueue(Index, Value, partitionIndex)                                       BswM_SetActionListQueue(Index, (BswM_GetActionListQueue(((Index)), (partitionIndex)) - Value), partitionIndex)
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BswM_Sub', $_stateN, $BSWM_LP, 'Index, Value, partitionIndex', $BSWM_RP)", "width" = "92"!]#define [!"$g_Ret"!]BswM_Set[!"$_stateN"!](Index, (BswM_Get[!"$_stateN"!](((Index)), (partitionIndex)) - Value), partitionIndex)
  [!ENDIF!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BswM_SubForcedActionListPriority(Value, partitionIndex)                                     BswM_SetForcedActionListPriority((BswM_GetForcedActionListPriority(partitionIndex) - Value), partitionIndex)
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL' and $_hasImm = 'true'"!][!//
#define BswM_SubModeRequestQueue(Index, Value, partitionIndex)                                      BswM_SetModeRequestQueue(Index, (BswM_GetModeRequestQueue(((Index)), (partitionIndex)) - Value), partitionIndex)
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BswM_SubQueueSemaphore(Value, partitionIndex)                                               BswM_SetQueueSemaphore((BswM_GetQueueSemaphore(partitionIndex) - Value), partitionIndex)
#define BswM_SubRuleStates(Index, Value, partitionIndex)                                            BswM_SetRuleStates(Index, (BswM_GetRuleStates(((Index)), (partitionIndex)) - Value), partitionIndex)
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
#define BswM_SubTimerState(Index, Value, partitionIndex)                                            BswM_SetTimerState(Index, (BswM_GetTimerState(((Index)), (partitionIndex)) - Value), partitionIndex)
#define BswM_SubTimerValue(Index, Value, partitionIndex)                                            BswM_SetTimerValue(Index, (BswM_GetTimerValue(((Index)), (partitionIndex)) - Value), partitionIndex)
[!ENDIF!][!//
/** 
  \}
*/ 

  /* PRQA L:Macros_3453 */
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL ACCESS FUNCTION MACROS
**********************************************************************************************************************/


/** 
  \defgroup  DataAccessMacros  Data Access Macros
  \brief  generated data access macros to abstract the generated data from the code to read and write CONST or VAR data.
  \{
*/ 
  /* PRQA S 3453 Macros_3453 */  /* MD_MSR_FctLikeMacro */
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL FUNCTION MACROS
**********************************************************************************************************************/
  /* PRQA L:Macros_3453 */
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL ACCESS FUNCTION MACROS
**********************************************************************************************************************/


#define BswM_GetPartitionContext() 0u

/**********************************************************************************************************************
 *  GLOBAL DATA PROTOTYPES
 **********************************************************************************************************************/
/* PRQA S 3449, 3451 EXTERNDECLARATIONS */ /* MD_BSWM_3449, MD_BSWM_3451 */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA PROTOTYPES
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
extern CONST(BswM_ActionListsType, BSWM_CONST) BswM_ActionLists[[!"$g_ALCount"!]];
#define BSWM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomHasTableMap", "key" = "$_dKey"!][!VAR "_hasTbl" = "$g_Ret"!][!//
    [!IF "$_hasTbl = 'true'"!][!//
      [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowCountMap", "key" = "$_dKey"!][!VAR "_rc" = "$g_Ret"!][!//
/**********************************************************************************************************************
  BswM_[!"$_mapN"!]
 **********************************************************************************************************************/
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(BswM_[!"$_mapN"!]Type, BSWM_CONST) BswM_[!"$_mapN"!][[!"$_rc"!]];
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
/** 
  \var    BswM_DeferredRules
  \details
  Element     Description
  RulesIdx    the index of the 1:1 relation pointing to BswM_Rules
*/ 
#define BSWM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(BswM_DeferredRulesType, BSWM_CONST) BswM_DeferredRules[[!"$g_DeferredRuleCount"!]];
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
extern CONST(BswM_ImmediateUserType, BSWM_CONST) BswM_ImmediateUser[[!"$g_ImmUserCount"!]];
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
extern CONST(BswM_InitGenVarAndInitALType, BSWM_CONST) BswM_InitGenVarAndInitAL[1];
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
extern CONST(BswM_PartitionFunctionType, BSWM_CONST) BswM_ModeNotificationFct[1];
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
extern CONST(BswM_PartitionIdentifiersType, BSWM_CONST) BswM_PartitionIdentifiers[1];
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
extern CONST(BswM_RulesType, BSWM_CONST) BswM_Rules[[!"$g_RuleCount"!]];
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
extern CONST(BswM_RulesIndType, BSWM_CONST) BswM_RulesInd[[!"$g_RulesIndCount"!]];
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
extern CONST(BswM_PartitionFunctionType, BSWM_CONST) BswM_SwcModeRequestUpdateFct[1];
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
extern VAR(BswM_ActionListQueueUType, BSWM_VAR_NO_INIT) BswM_ActionListQueue;  /* PRQA S 0759 */  /* MD_CSL_Union */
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
/**********************************************************************************************************************
  BswM_[!"$_stateN"!]
 **********************************************************************************************************************/
#define BSWM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern VAR([!"$_typeN"!], BSWM_VAR_NO_INIT) BswM_[!"$_stateN"!][[!"$_rc"!]];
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
extern VAR(BswM_ForcedActionListPriorityType, BSWM_VAR_NO_INIT) BswM_ForcedActionListPriority;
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
extern VAR(BswM_InitializedType, BSWM_VAR_NO_INIT) BswM_Initialized;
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
extern VAR(BswM_ModeRequestQueueType, BSWM_VAR_NO_INIT) BswM_ModeRequestQueue[[!"$g_ImmUserCount"!]];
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
extern VAR(BswM_QueueSemaphoreType, BSWM_VAR_NO_INIT) BswM_QueueSemaphore;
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
extern VAR(BswM_QueueWrittenType, BSWM_VAR_NO_INIT) BswM_QueueWritten;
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
extern VAR(BswM_RuleStatesUType, BSWM_VAR_NO_INIT) BswM_RuleStates;  /* PRQA S 0759 */  /* MD_CSL_Union */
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
extern VAR(BswM_TimerStateUType, BSWM_VAR_NO_INIT) BswM_TimerState;  /* PRQA S 0759 */  /* MD_CSL_Union */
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
extern VAR(BswM_TimerValueUType, BSWM_VAR_NO_INIT) BswM_TimerValue;  /* PRQA S 0759 */  /* MD_CSL_Union */
#define BSWM_STOP_SEC_VAR_NO_INIT_32
/*lint -save -esym(961, 19.1) */
#include "BswM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/

/* PRQA L:EXTERNDECLARATIONS */


#define BSWM_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "BswM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */

#if (BSWM_USE_INIT_POINTER == STD_ON)
extern  P2CONST(BswM_ConfigType, AUTOMATIC, BSWM_PBCFG) BswM_ConfigPtr;
#endif

#define BSWM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "BswM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */

#define BswM_IsPreInitialized()                     (BswM_PreInitialized) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */
#define BswM_SetPreInitialized(Value)               (BswM_IsPreInitialized()) = (Value) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */

/**********************************************************************************************************************
 *  GLOBAL FUNCTION PROTOTYPES
 **********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/


/* -----------------------------------------------------------------------------
    &&&~ EXTERNAL DECLARATIONS
 ----------------------------------------------------------------------------- */

#define BSWM_START_SEC_CODE
#include "BswM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */






#if (BSWM_FUNCTION_BASED == STD_OFF)
/**********************************************************************************************************************
 *  BswM_Action_ActionListHandler()
 **********************************************************************************************************************/
/*!
 * \brief       Executes an action list.
 * \details     Executes all actions of an action list.
 * \param[in]   handleId  Id of the action list to execute.
 * \param[in]   partitionIdx Index of current partition Context
 * \return      E_OK      Action list was completely executed.
 * \return      E_NOT_OK  Action list was aborted because an action failed.
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
extern FUNC(Std_ReturnType, BSWM_CODE) BswM_Action_ActionListHandler(BswM_HandleType handleId, BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
#endif

#if ((BSWM_RULES == STD_ON)  && (BSWM_FUNCTION_BASED == STD_OFF))
/**********************************************************************************************************************
 *  BswM_ArbitrateRule()
 **********************************************************************************************************************/
/*!
 * \brief       Arbitrates a rule.
 * \details     Evaluates the logical expression of the rule and determines the action list to execute.
 * \param[in]   ruleId  Id of the rule to arbitrate
 * \param[in]   partitionIdx  Index of current partition Context
 * \return      ID of action list to execute (BSWM_NO_ACTIONLIST if no action list shall be executed)
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
extern FUNC(BswM_SizeOfActionListsType, BSWM_CODE) BswM_ArbitrateRule(BswM_HandleType ruleId, BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
#endif

#if(BSWM_IMMEDIATEUSER == STD_ON)
# if (BSWM_DEV_ERROR_REPORT == STD_ON)
/**********************************************************************************************************************
 *  BswM_ImmediateModeRequest()
 **********************************************************************************************************************/
/*!
 * \brief       Processes an immediate mode request.
 * \details     Queues mode request and starts arbitration of depending rules if no other request is currently active.
 * \param[in]   start   Handle of first mode request.
 * \param[in]   end     Handle of last mode request.
 * \param[in]   sid     Service Id of calling API. Only available if BSWM_DEV_ERROR_REPORT is STD_ON.
 * \param[in]   partitionIdx Index of current partition Context
 * \pre         -
 * \context     ANY
 * \reentrant   TRUE
 * \synchronous TRUE
 */
extern FUNC(void, BSWM_CODE) BswM_ImmediateModeRequest(BswM_SizeOfImmediateUserType start, BswM_SizeOfImmediateUserType end, uint8 sid, BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
# else
extern FUNC(void, BSWM_CODE) BswM_ImmediateModeRequest(BswM_SizeOfImmediateUserType start, BswM_SizeOfImmediateUserType end, BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
# endif
#endif

#define BSWM_STOP_SEC_CODE
#include "BswM_MemMap.h" /* PRQA S 5087 */ /* MD_MSR_MemMap */

#endif /* BSWM_PRIVATE_CFG_H */
