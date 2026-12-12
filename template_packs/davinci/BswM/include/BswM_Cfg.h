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
 *              File: BswM_Cfg.h
 *   Generation Time: [!"$generation_time"!]
 *            Module: BswM
 *         Generator: AUTOSAR Configurator EB Template Engine
 *
 *********************************************************************************************************************/

#if !defined(BSWM_CFG_H)
#define BSWM_CFG_H

/* -----------------------------------------------------------------------------
    &&&~ INCLUDE
 ----------------------------------------------------------------------------- */
#include "Std_Types.h"
[!IF "$g_UseComStackTypes = 'true'"!][!//
#include "ComStack_Types.h"
[!ENDIF!][!//
[!SELECT "as:modconf('BswM')[1]/BswMGeneral"!][!//
[!IF "node:exists(BswMComMEnabled) and BswMComMEnabled = 'true'"!]#include "BswM_ComM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMCanSMEnabled) and BswMCanSMEnabled = 'true'"!]#include "BswM_CanSM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMFrSMEnabled) and BswMFrSMEnabled = 'true'"!]#include "BswM_FrSM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMLinSMEnabled) and BswMLinSMEnabled = 'true'"!]#include "BswM_LinSM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMEthIfEnabled) and BswMEthIfEnabled = 'true'"!]#include "BswM_EthIf.h"
[!ENDIF!][!//
[!IF "node:exists(BswMEthSMEnabled) and BswMEthSMEnabled = 'true'"!]#include "BswM_EthSM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMDcmEnabled) and BswMDcmEnabled = 'true'"!]#include "BswM_Dcm.h"
[!ENDIF!][!//
[!IF "node:exists(BswMEcuMEnabled) and BswMEcuMEnabled = 'true'"!]#include "BswM_EcuM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMLinTPEnabled) and BswMLinTPEnabled = 'true'"!]#include "BswM_LinTp.h"
[!ENDIF!][!//
[!IF "node:exists(BswMNvMEnabled) and BswMNvMEnabled = 'true'"!]#include "BswM_NvM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMPduREnabled) and BswMPduREnabled = 'true'"!]#include "BswM_PduR.h"
[!ENDIF!][!//
[!IF "node:exists(BswMWdgMEnabled) and BswMWdgMEnabled = 'true'"!]#include "BswM_WdgM.h"
[!ENDIF!][!//
[!IF "node:exists(BswMNmEnabled) and BswMNmEnabled = 'true'"!]#include "BswM_Nm.h"
[!ENDIF!][!//
[!IF "node:exists(BswMJ1939DcmEnabled) and BswMJ1939DcmEnabled = 'true'"!]#include "BswM_J1939Dcm.h"
[!ENDIF!][!//
[!IF "node:exists(BswMJ1939NmEnabled) and BswMJ1939NmEnabled = 'true'"!]#include "BswM_J1939Nm.h"
[!ENDIF!][!//
[!IF "node:exists(BswMSdEnabled) and BswMSdEnabled = 'true'"!]#include "BswM_Sd.h"
[!ENDIF!][!//
[!IF "node:exists(BswMDoIPEnabled) and BswMDoIPEnabled = 'true'"!]#include "BswM_DoIP.h"
[!ENDIF!][!//
[!IF "node:exists(BswMDoIPIntEnabled) and BswMDoIPIntEnabled = 'true'"!]#include "BswM_DoIPInt.h"
[!ENDIF!][!//
[!ENDSELECT!][!//
[!IF "$g_UseRte = 'true'"!][!//
#include "Rte_BswM_Type.h"
[!ENDIF!][!//
[!LOOP "text:split($g_CfgIncludeList, '~')"!][!//
#include "[!"."!]" 
[!ENDLOOP!][!//


/* -----------------------------------------------------------------------------
    &&&~ GENERAL DEFINES
 ----------------------------------------------------------------------------- */
#ifndef BSWM_DEV_ERROR_DETECT
#define BSWM_DEV_ERROR_DETECT [!IF "$g_DevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#endif
#ifndef BSWM_DEV_ERROR_REPORT
#define BSWM_DEV_ERROR_REPORT [!IF "$g_DevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#endif
#ifndef BSWM_USE_DUMMY_STATEMENT
#define BSWM_USE_DUMMY_STATEMENT [!IF "$g_DummyKind != 'None'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!] /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef BSWM_DUMMY_STATEMENT
#define BSWM_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef BSWM_DUMMY_STATEMENT_CONST
#define BSWM_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef BSWM_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define BSWM_ATOMIC_BIT_ACCESS_IN_BITFIELD [!IF "$g_AtomicBitAccess = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef BSWM_ATOMIC_VARIABLE_ACCESS
#define BSWM_ATOMIC_VARIABLE_ACCESS [!IF "$g_AtomicVarAccess = 'Atomic16BitAccess'"!]16u[!ELSEIF "$g_AtomicVarAccess = 'Atomic8BitAccess'"!]8u[!ELSE!]32u[!ENDIF!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef BSWM_PROCESSOR_TONGXIN_THA6206
#define BSWM_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef BSWM_COMP_LLVMHIGHTEC
#define BSWM_COMP_LLVMHIGHTEC
#endif
#ifndef BSWM_GEN_GENERATOR_MSR
#define BSWM_GEN_GENERATOR_MSR
#endif
#ifndef BSWM_CPUTYPE_BITORDER_LSB2MSB
#define BSWM_CPUTYPE_BITORDER_[!IF "$g_BitOrder = 'MSB_to_LSB'"!]MSB2LSB[!ELSE!]LSB2MSB[!ENDIF!] /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
#ifndef BSWM_CONFIGURATION_VARIANT_PRECOMPILE
#define BSWM_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef BSWM_CONFIGURATION_VARIANT_LINKTIME
#define BSWM_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef BSWM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define BSWM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef BSWM_CONFIGURATION_VARIANT
#define BSWM_CONFIGURATION_VARIANT BSWM_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef BSWM_POSTBUILD_VARIANT_SUPPORT
#define BSWM_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif


#if !defined (BSWM_DUMMY_STATEMENT)
# define BSWM_DUMMY_STATEMENT(statement) (void)statement
#endif

/* -----------------------------------------------------------------------------
    &&&~ CONFIGURATION DEFINES
 ----------------------------------------------------------------------------- */

/* START of Checksum include for */
/* START of Checksum include for - SysService_Asr4BswMCfg5PrecompileCRC */

[!SELECT "as:modconf('BswM')[1]/BswMGeneral"!][!//
#define BSWM_MODE_CHECK                      [!IF "$g_ModeCheck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_CANSM                    [!IF "node:exists(BswMCanSMEnabled) and BswMCanSMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_FRSM                     [!IF "node:exists(BswMFrSMEnabled) and BswMFrSMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_LINSM                    [!IF "node:exists(BswMLinSMEnabled) and BswMLinSMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_ETHIF                    [!IF "node:exists(BswMEthIfEnabled) and BswMEthIfEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_ETHSM                    [!IF "node:exists(BswMEthSMEnabled) and BswMEthSMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_LINTP                    [!IF "node:exists(BswMLinTPEnabled) and BswMLinTPEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_DOIP                     [!IF "node:exists(BswMDoIPEnabled) and BswMDoIPEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_DOIPINT                  [!IF "node:exists(BswMDoIPIntEnabled) and BswMDoIPIntEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_DCM                      [!IF "node:exists(BswMDcmEnabled) and BswMDcmEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_NVM                      [!IF "node:exists(BswMNvMEnabled) and BswMNvMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_ECUM                     [!IF "node:exists(BswMEcuMEnabled) and BswMEcuMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_COMM                     [!IF "$g_ComMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_J1939DCM                 [!IF "node:exists(BswMJ1939DcmEnabled) and BswMJ1939DcmEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_J1939NM                  [!IF "node:exists(BswMJ1939NmEnabled) and BswMJ1939NmEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_SD                       [!IF "node:exists(BswMSdEnabled) and BswMSdEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_NM                       [!IF "node:exists(BswMNmEnabled) and BswMNmEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_PDUR                     [!IF "node:exists(BswMPduREnabled) and BswMPduREnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_WDGM                     [!IF "node:exists(BswMWdgMEnabled) and BswMWdgMEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ENABLE_RULE_CONTROL             [!IF "$g_RuleControlEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_VERSION_INFO_API                [!IF "$g_VersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_COMM_PNC_SUPPORT                [!IF "$g_ComMPncSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_COMM_INITIATE_RESET             [!IF "$g_ComMInitiateReset = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_CHANNEL_COUNT                   [!"$g_MaxChannelId"!]u
#define BSWM_WAKEUP_SOURCE_COUNT             [!"$g_MaxWakeupSrcId"!]u
#define BSWM_ECUM_MODE_HANDLING              [!IF "$g_EcuMModeHandling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_MULTIPARTITION                  [!IF "$g_MultiPartition = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!ENDSELECT!][!//



/* END of Checksum include for - SysService_Asr4BswMCfg5PrecompileCRC */

/* END of Checksum include for */

/* -----------------------------------------------------------------------------
    &&&~ RULE DEFINES
 ----------------------------------------------------------------------------- */
[!LOOP "text:split($g_RuleNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "."!][!//
#define BswMConf_BswMRule_[!"."!] ([!"$g_Ret"!]) 
[!ENDLOOP!][!//


/* -----------------------------------------------------------------------------
    &&&~ GENERIC DEFINES
 ----------------------------------------------------------------------------- */
[!VAR "_maxGenLen" = "num:i(0)"!][!//
[!LOOP "text:split($g_GenericNamesSorted, '~')"!][!//
[!VAR "_l" = "num:i(string-length(concat('BSWM_GENERIC_', .)))"!][!//
[!IF "num:i($_l) > num:i($_maxGenLen)"!][!VAR "_maxGenLen" = "$_l"!][!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "_maxGenLen" = "num:i($_maxGenLen + 1)"!][!//
[!LOOP "text:split($g_GenericNamesSorted, '~')"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_GENERIC_', .)", "width" = "$_maxGenLen"!][!VAR "_padded" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_GenericIdMap", "key" = "."!][!//
#define [!"$_padded"!][!"$g_Ret"!]u 
[!ENDLOOP!][!//

[!VAR "_maxGvLen" = "num:i(0)"!][!//
[!LOOP "text:split($g_GenericValNamesSorted, '~')"!][!//
[!VAR "_l" = "num:i(string-length(.))"!][!//
[!IF "num:i($_l) > num:i($_maxGvLen)"!][!VAR "_maxGvLen" = "$_l"!][!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "_maxGvLen" = "num:i($_maxGvLen + 1)"!][!//
[!LOOP "text:split($g_GenericValNamesSorted, '~')"!][!//
[!CALL "BswM_PadRight", "str" = ".", "width" = "$_maxGvLen"!][!VAR "_padded" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_GenericValMap", "key" = "."!][!VAR "_gv" = "$g_Ret"!][!//
[!CALL "BswM_FormatHex", "val" = "$_gv", "width" = "4"!][!//
#define [!"$_padded"!][!"$g_Ret"!] 
[!ENDLOOP!][!//


/* -----------------------------------------------------------------------------
    &&&~ TIMER DEFINES
 ----------------------------------------------------------------------------- */
[!VAR "_maxTmrLen" = "num:i(0)"!][!//
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
[!VAR "_l" = "num:i(string-length(concat('BSWM_TMR_', .)))"!][!//
[!IF "num:i($_l) > num:i($_maxTmrLen)"!][!VAR "_maxTmrLen" = "$_l"!][!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "_maxTmrLen" = "num:i($_maxTmrLen + 1)"!][!//
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_TMR_', .)", "width" = "$_maxTmrLen"!][!//
#define [!"$g_Ret"!][!"$@index"!]u 
[!ENDLOOP!][!//



/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 **********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  BswMPCDataSwitches  BswM Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
[!VAR "_hasPrioQ" = "'false'"!][!IF "$g_SearchAlgorithm = 'PRIORITY_QUEUE'"!][!VAR "_hasPrioQ" = "'true'"!][!ENDIF!][!//
[!VAR "_hasAL" = "'false'"!][!IF "num:i($g_ALCount) > 0"!][!VAR "_hasAL" = "'true'"!][!ENDIF!][!//
[!VAR "_hasDefR" = "'false'"!][!IF "num:i($g_DeferredRuleCount) > 0"!][!VAR "_hasDefR" = "'true'"!][!ENDIF!][!//
[!VAR "_hasImm" = "$g_HasImmediateUser"!][!//
[!VAR "_hasRulesInd" = "'false'"!][!IF "num:i($g_RulesIndCount) > 0"!][!VAR "_hasRulesInd" = "'true'"!][!ENDIF!][!//
[!VAR "_hasRules" = "'false'"!][!IF "num:i($g_RuleCount) > 0"!][!VAR "_hasRules" = "'true'"!][!ENDIF!][!//
[!VAR "_hasTmr" = "'false'"!][!IF "$g_TimerNamesSorted != ''"!][!VAR "_hasTmr" = "'true'"!][!ENDIF!][!//
[!VAR "_hasInitGen" = "'true'"!][!//
[!VAR "_hasModeNotifFct" = "'true'"!][!//
[!VAR "_hasSwcReqFct" = "'true'"!][!//
[!IF "$_hasPrioQ = 'true'"!][!//
#define BSWM_ACTIONLISTPRIORITYQUEUE                                                                STD_ON
[!ELSE!][!//
#define BSWM_ACTIONLISTPRIORITYQUEUE                                                                STD_OFF  /**< Deactivateable: 'BswM_ActionListPriorityQueue' Reason: 'Action List Queue Search Algorithm is not equal to PRIORITY_QUEUE' */
[!ENDIF!][!//
#define BSWM_ACTIONLISTQUEUE                                                                        [!IF "$_hasAL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ACTIONLISTS                                                                            [!IF "$_hasAL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_FCTPTROFACTIONLISTS                                                                    [!IF "$_hasAL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!/* Emit DataSwitches in exact alphabetical order across domains & core items */!][!//
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!VAR "_hasIdx" = "text:split(., '|')[8]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!VAR "_stateU" = "text:toupper($_stateN)"!][!//
  [!VAR "_active" = "'false'"!][!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!VAR "_active" = "'true'"!][!ENDIF!][!//
  [!/* Note DcmSetChannelReadyChannel & DeferredRules appear after DcmComState */!][!//
  [!IF "$_dKey = 'DOIPINT_SETCHANNELREADY'"!][!//
#define BSWM_DCMSETCHANNELREADYCHANNEL                                                              STD_OFF  /**< Deactivateable: 'BswM_DcmSetChannelReadyChannel' Reason: 'No SetChannelReady user in configuration.' */
[!CALL "BswM_PadRight", "str" = "'BSWM_DEFERREDRULES'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_hasDefR = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!CALL "BswM_PadRight", "str" = "'BSWM_RULESIDXOFDEFERREDRULES'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_hasDefR = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
  [!/* Note FinalMagicNumber & ForcedActionListPriority appear after EthSMState */!][!//
  [!IF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BSWM_FINALMAGICNUMBER                                                                       STD_OFF  /**< Deactivateable: 'BswM_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define BSWM_FORCEDACTIONLISTPRIORITY                                                               STD_ON
  [!ENDIF!][!//
  [!/* Note ImmediateUser..Initialized appear after GenericState */!][!//
  [!IF "$_dKey = 'J1939_DCM'"!][!//
#define BSWM_IMMEDIATEUSER                                                                          [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_FORCEDOFIMMEDIATEUSER                                                                  STD_OFF  /**< Deactivateable: 'BswM_ImmediateUser.Forced' Reason: 'the value of BswM_ForcedOfImmediateUser is always 'false' due to this, the array is deactivated.' */
#define BSWM_ONINITOFIMMEDIATEUSER                                                                  [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESINDENDIDXOFIMMEDIATEUSER                                                          [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESINDSTARTIDXOFIMMEDIATEUSER                                                        [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESINDUSEDOFIMMEDIATEUSER                                                            [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_INITDATAHASHCODE                                                                       STD_OFF  /**< Deactivateable: 'BswM_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define BSWM_INITGENVARANDINITAL                                                                    STD_ON
#define BSWM_INITIALIZED                                                                            STD_ON
  [!ENDIF!][!//
  [!/* Note LengthOfActionListPriorityQueue appears after J1939NmState */!][!//
  [!IF "$_dKey = 'LINSM_CHANNEL'"!][!//
[!IF "$_hasPrioQ = 'true'"!][!//
#define BSWM_LENGTHOFACTIONLISTPRIORITYQUEUE                                                        STD_ON
[!ELSE!][!//
#define BSWM_LENGTHOFACTIONLISTPRIORITYQUEUE                                                        STD_OFF  /**< Deactivateable: 'BswM_LengthOfActionListPriorityQueue' Reason: 'ActionListPriorityQueue not enabled' */
[!ENDIF!][!//
  [!ENDIF!][!//
  [!/* Note ModeNotificationFct..ModeRequestQueue appear after LinTPState */!][!//
  [!IF "$_dKey = 'NM'"!][!//
#define BSWM_MODENOTIFICATIONFCT                                                                    STD_ON
#define BSWM_MODENOTIFICATIONMAPPING                                                                STD_OFF  /**< Deactivateable: 'BswM_ModeNotificationMapping' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define BSWM_IMMEDIATEUSERENDIDXOFMODENOTIFICATIONMAPPING                                           STD_OFF  /**< Deactivateable: 'BswM_ModeNotificationMapping.ImmediateUserEndIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeNotificationMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_IMMEDIATEUSERSTARTIDXOFMODENOTIFICATIONMAPPING                                         STD_OFF  /**< Deactivateable: 'BswM_ModeNotificationMapping.ImmediateUserStartIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeNotificationMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_IMMEDIATEUSERUSEDOFMODENOTIFICATIONMAPPING                                             STD_OFF  /**< Deactivateable: 'BswM_ModeNotificationMapping.ImmediateUserUsed' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeNotificationMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_MODEREQUESTMAPPING                                                                     STD_OFF  /**< Deactivateable: 'BswM_ModeRequestMapping' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define BSWM_IMMEDIATEUSERENDIDXOFMODEREQUESTMAPPING                                                STD_OFF  /**< Deactivateable: 'BswM_ModeRequestMapping.ImmediateUserEndIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeRequestMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_IMMEDIATEUSERSTARTIDXOFMODEREQUESTMAPPING                                              STD_OFF  /**< Deactivateable: 'BswM_ModeRequestMapping.ImmediateUserStartIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeRequestMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_IMMEDIATEUSERUSEDOFMODEREQUESTMAPPING                                                  STD_OFF  /**< Deactivateable: 'BswM_ModeRequestMapping.ImmediateUserUsed' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOfModeRequestMapping is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define BSWM_MODEREQUESTQUEUE                                                                       [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
  [!/* Note PartitionIdentifiers appears after NvMJobState */!][!//
  [!IF "$_dKey = 'PDUR_PRETRANSMIT'"!][!//
#define BSWM_PARTITIONIDENTIFIERS                                                                   STD_ON
#define BSWM_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                             STD_ON
#define BSWM_PARTITIONSNVOFPARTITIONIDENTIFIERS                                                     STD_ON
  [!ENDIF!][!//
  [!/* Note QueueSemaphore..RulesInd appear after PduRTxConfirmationState */!][!//
  [!IF "$_dKey = 'SD_CLIENT'"!][!//
#define BSWM_QUEUESEMAPHORE                                                                         STD_ON
#define BSWM_QUEUEWRITTEN                                                                           STD_ON
#define BSWM_RULESTATES                                                                             [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULES                                                                                  [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_FCTPTROFRULES                                                                          [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_IDOFRULES                                                                              [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_INITOFRULES                                                                            [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESTATESIDXOFRULES                                                                   [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESIND                                                                               [!IF "$_hasRulesInd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
  [!/* Note SizeOf*, SwcModeRequestUpdateFct, TimerState, TimerValue appear after SdEventHandlerState */!][!//
  [!IF "$_dKey = 'WDGM'"!][!//
[!/* SizeOf switches in alphabetical order */!][!//
[!IF "$_hasPrioQ = 'true'"!][!//
#define BSWM_SIZEOFACTIONLISTPRIORITYQUEUE                                                          STD_ON
[!ELSE!][!//
#define BSWM_SIZEOFACTIONLISTPRIORITYQUEUE                                                          STD_OFF  /**< Deactivateable: 'BswM_SizeOfActionListPriorityQueue' Reason: 'Deactivateable: 'ActionListPriorityQueue' Reason: 'Deactivateable: 'BswM_ActionListPriorityQueue' Reason: 'Action List Queue Search Algorithm is not equal to PRIORITY_QUEUE''' */
[!ENDIF!][!//
#define BSWM_SIZEOFACTIONLISTQUEUE                                                                  STD_ON
#define BSWM_SIZEOFACTIONLISTS                                                                      STD_ON
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_sk" = "text:split(., '|')[1]"!][!//
  [!VAR "_sm" = "text:split(., '|')[2]"!][!//
  [!VAR "_ss" = "text:split(., '|')[3]"!][!//
  [!VAR "_sd" = "text:split(., '|')[6]"!][!//
  [!VAR "_sx" = "text:split(., '|')[7]"!][!//
  [!VAR "_sa" = "'false'"!][!IF "contains($g_ActiveMappingDomains, concat($_sk, '~'))"!][!VAR "_sa" = "'true'"!][!ENDIF!][!//
  [!IF "$_sk = 'DCM_APPL_UPDATE'"!][!//
[!IF "$_sa = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm))", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm))", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_SizeOf[!"$_sm"!]' Reason: 'Deactivateable: '[!"$_sm"!]' Reason: 'Deactivateable: 'BswM_[!"$_sm"!]' Reason: 'No Mode Request for [!"$_sd"!] configured.''' */
[!ENDIF!][!//
  [!ELSEIF "$_sk = 'DOIPINT_SETCHANNELREADY'"!][!//
[!CALL "BswM_PadRight", "str" = "'BSWM_SIZEOFDEFERREDRULES'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_hasDefR = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm))", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_sa = 'true'"!]STD_ON[!ELSE!]STD_OFF  /**< Deactivateable: 'BswM_SizeOf[!"$_sm"!]' Reason: 'Deactivateable: '[!"$_sm"!]' Reason: 'Deactivateable: 'BswM_[!"$_sm"!]' Reason: 'No Mode Request for [!"$_sd"!] configured.''' */[!ENDIF!]
  [!ELSE!][!//
  [!IF "$_sk = 'J1939_DCM'"!][!//
#define BSWM_SIZEOFIMMEDIATEUSER                                                                    [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFINITGENVARANDINITAL                                                              STD_ON
  [!ELSEIF "$_sk = 'NM'"!][!//
#define BSWM_SIZEOFMODENOTIFICATIONFCT                                                              STD_ON
#define BSWM_SIZEOFMODENOTIFICATIONMAPPING                                                          STD_OFF  /**< Deactivateable: 'BswM_SizeOfModeNotificationMapping' Reason: 'Deactivateable: 'ModeNotificationMapping' Reason: 'Deactivateable: 'BswM_ModeNotificationMapping' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define BSWM_SIZEOFMODEREQUESTMAPPING                                                               STD_OFF  /**< Deactivateable: 'BswM_SizeOfModeRequestMapping' Reason: 'Deactivateable: 'ModeRequestMapping' Reason: 'Deactivateable: 'BswM_ModeRequestMapping' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define BSWM_SIZEOFMODEREQUESTQUEUE                                                                 [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_sk = 'PDUR_PRETRANSMIT'"!][!//
#define BSWM_SIZEOFPARTITIONIDENTIFIERS                                                             STD_ON
  [!ELSEIF "$_sk = 'SD_CLIENT'"!][!//
#define BSWM_SIZEOFRULESTATES                                                                       [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFRULES                                                                            [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFRULESIND                                                                         [!IF "$_hasRulesInd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_sk = 'WDGM'"!][!//
#define BSWM_SIZEOFSWCMODEREQUESTUPDATEFCT                                                          STD_ON
#define BSWM_SIZEOFTIMERSTATE                                                                       [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFTIMERVALUE                                                                       [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
[!IF "$_sa = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm))", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_ss))", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm))", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_SizeOf[!"$_sm"!]' Reason: 'Deactivateable: '[!"$_sm"!]' Reason: 'Deactivateable: 'BswM_[!"$_sm"!]' Reason: 'No Mode Request for [!"$_sd"!] configured.''' */
[!IF "$_sx = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_ss))", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_SizeOf[!"$_ss"!]' Reason: 'Deactivateable: '[!"$_ss"!]' Reason: 'Deactivateable: 'BswM_[!"$_ss"!]' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
[!ENDIF!][!//
  [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_SWCMODEREQUESTUPDATEFCT                                                                STD_ON
#define BSWM_TIMERSTATE                                                                             [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_TIMERVALUE                                                                             [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
[!/* Now emit current domain Mapping & State switches */!][!//
[!IF "$_active = 'true'"!][!//
  [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_immUsed" = "$g_Ret"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EXTERNALIDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ENDIF!][!//
[!IF "$_immUsed = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERUSEDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserEndIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOf[!"$_mapN"!] is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserStartIdx' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOf[!"$_mapN"!] is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERUSEDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserUsed' Reason: 'the optional indirection is deactivated because ImmediateUserUsedOf[!"$_mapN"!] is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
[!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_INITVALUEOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!IF "$_hasIdx = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU, 'IDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU)", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!]' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EXTERNALIDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ExternalId' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserEndIdx' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserStartIdx' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!CALL "BswM_PadRight", "str" = "concat('BSWM_IMMEDIATEUSERUSEDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].ImmediateUserUsed' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!CALL "BswM_PadRight", "str" = "concat('BSWM_INITVALUEOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].InitValue' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!IF "$_hasIdx = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU, 'IDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_mapN"!].[!"$_stateN"!]Idx' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!ENDIF!][!//
[!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_stateN"!]' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU)", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_[!"$_stateN"!]' Reason: 'No Mode Request for [!"$_srcDef"!] configured.' */
[!ENDIF!][!//
[!ENDIF!][!//
  [!IF "$_dKey = 'SDEVENTHANDLER'" or "$_dKey = 'SD_EVENT'"!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!/* Notice SwcModeRequestUpdateFct, TimerState, TimerValue sit right before WdgMMapping alphabetically; emit them if needed, wait: in BswM_Cfg.h lines 592-606 SizeOfWdgM* -> SwcModeRequestUpdateFct -> TimerState -> TimerValue -> WdgMMapping -> PCConfig! Wait: above emitted Swc/Timer inside SizeOf block? Check lines 592-606: WdgM SizeOf (595-596), SwcModeRequestUpdateFct (597), TimerState (598), TimerValue (599), WdgMMapping (600-606)! */!][!//
[!/* Fix exact order: SwcModeRequestUpdateFct, TimerState, TimerValue were emitted inside SizeOf block above? No, we put SIZEOFW* before SWC! Wait: in SizeOf loop WdgM came AFTER SdEventHandler, so SizeOfWdgMState came right BEFORE SwcModeRequestUpdateFct! Let's re-emit SwcModeRequestUpdateFct, TimerState, TimerValue right here BEFORE WdgMMapping? Wait: our loop emitted SIZEOF* inside `_dKey = 'WDGM'` BEFORE WdgMMapping! So SwcModeRequestUpdateFct, TimerState, TimerValue ALREADY appear right before WdgMMapping! */!][!//
[!/* Now emit PCConfig & PCPartitionConfig switches */!][!//
#define BSWM_PCCONFIG                                                                               STD_ON
#define BSWM_FINALMAGICNUMBEROFPCCONFIG                                                             STD_OFF  /**< Deactivateable: 'BswM_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define BSWM_INITDATAHASHCODEOFPCCONFIG                                                             STD_OFF  /**< Deactivateable: 'BswM_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define BSWM_PCPARTITIONCONFIGOFPCCONFIG                                                            STD_ON
#define BSWM_PARTITIONIDENTIFIERSOFPCCONFIG                                                         STD_ON
#define BSWM_SIZEOFPARTITIONIDENTIFIERSOFPCCONFIG                                                   STD_ON
#define BSWM_PCPARTITIONCONFIG                                                                      STD_ON
#define BSWM_ACTIONLISTQUEUEOFPCPARTITIONCONFIG                                                     [!IF "$_hasAL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ACTIONLISTSOFPCPARTITIONCONFIG                                                         [!IF "$_hasAL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!VAR "_stateU" = "text:toupper($_stateN)"!][!//
  [!VAR "_active" = "'false'"!][!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!VAR "_active" = "'true'"!][!ENDIF!][!//
  [!IF "$_active = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_mapU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_', $_stateU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM'"!][!//
#define BSWM_DEFERREDRULESOFPCPARTITIONCONFIG                                                       [!IF "$_hasDefR = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BSWM_FORCEDACTIONLISTPRIORITYOFPCPARTITIONCONFIG                                            STD_ON
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
#define BSWM_IMMEDIATEUSEROFPCPARTITIONCONFIG                                                       [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_INITGENVARANDINITALOFPCPARTITIONCONFIG                                                 STD_ON
#define BSWM_INITIALIZEDOFPCPARTITIONCONFIG                                                         STD_ON
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BSWM_MODENOTIFICATIONFCTOFPCPARTITIONCONFIG                                                 STD_ON
#define BSWM_MODEREQUESTQUEUEOFPCPARTITIONCONFIG                                                    [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BSWM_QUEUESEMAPHOREOFPCPARTITIONCONFIG                                                      STD_ON
#define BSWM_QUEUEWRITTENOFPCPARTITIONCONFIG                                                        STD_ON
#define BSWM_RULESTATESOFPCPARTITIONCONFIG                                                          [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESINDOFPCPARTITIONCONFIG                                                            [!IF "$_hasRulesInd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_RULESOFPCPARTITIONCONFIG                                                               [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!/* SizeOf*OfPCPartitionConfig switches */!][!//
[!IF "$_hasPrioQ = 'true'"!][!//
#define BSWM_SIZEOFACTIONLISTPRIORITYQUEUEOFPCPARTITIONCONFIG                                       STD_ON
[!ELSE!][!//
#define BSWM_SIZEOFACTIONLISTPRIORITYQUEUEOFPCPARTITIONCONFIG                                       STD_OFF  /**< Deactivateable: 'BswM_PCPartitionConfig.SizeOfActionListPriorityQueue' Reason: 'Deactivateable: 'ActionListPriorityQueue' Reason: 'Deactivateable: 'BswM_ActionListPriorityQueue' Reason: 'Action List Queue Search Algorithm is not equal to PRIORITY_QUEUE''' */
[!ENDIF!][!//
#define BSWM_SIZEOFACTIONLISTQUEUEOFPCPARTITIONCONFIG                                               STD_ON
#define BSWM_SIZEOFACTIONLISTSOFPCPARTITIONCONFIG                                                   STD_ON
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_sk" = "text:split(., '|')[1]"!][!//
  [!VAR "_sm" = "text:split(., '|')[2]"!][!//
  [!VAR "_ss" = "text:split(., '|')[3]"!][!//
  [!VAR "_sd" = "text:split(., '|')[6]"!][!//
  [!VAR "_sx" = "text:split(., '|')[7]"!][!//
  [!VAR "_sa" = "'false'"!][!IF "contains($g_ActiveMappingDomains, concat($_sk, '~'))"!][!VAR "_sa" = "'true'"!][!ENDIF!][!//
  [!IF "$_sk = 'DOIPINT_SETCHANNELREADY'"!][!//
#define BSWM_SIZEOFDEFERREDRULESOFPCPARTITIONCONFIG                                                 [!IF "$_hasDefR = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
  [!IF "$_sk = 'J1939_DCM'"!][!//
#define BSWM_SIZEOFIMMEDIATEUSEROFPCPARTITIONCONFIG                                                 [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFINITGENVARANDINITALOFPCPARTITIONCONFIG                                           STD_ON
  [!ELSEIF "$_sk = 'NM'"!][!//
#define BSWM_SIZEOFMODENOTIFICATIONFCTOFPCPARTITIONCONFIG                                           STD_ON
#define BSWM_SIZEOFMODENOTIFICATIONMAPPINGOFPCPARTITIONCONFIG                                       STD_OFF  /**< Deactivateable: 'BswM_PCPartitionConfig.SizeOfModeNotificationMapping' Reason: 'Deactivateable: 'ModeNotificationMapping' Reason: 'Deactivateable: 'BswM_ModeNotificationMapping' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define BSWM_SIZEOFMODEREQUESTMAPPINGOFPCPARTITIONCONFIG                                            STD_OFF  /**< Deactivateable: 'BswM_PCPartitionConfig.SizeOfModeRequestMapping' Reason: 'Deactivateable: 'ModeRequestMapping' Reason: 'Deactivateable: 'BswM_ModeRequestMapping' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define BSWM_SIZEOFMODEREQUESTQUEUEOFPCPARTITIONCONFIG                                              [!IF "$_hasImm = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_sk = 'SD_CLIENT'"!][!//
#define BSWM_SIZEOFRULESTATESOFPCPARTITIONCONFIG                                                    [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFRULESINDOFPCPARTITIONCONFIG                                                      [!IF "$_hasRulesInd = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFRULESOFPCPARTITIONCONFIG                                                         [!IF "$_hasRules = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ELSEIF "$_sk = 'WDGM'"!][!//
#define BSWM_SIZEOFSWCMODEREQUESTUPDATEFCTOFPCPARTITIONCONFIG                                       STD_ON
#define BSWM_SIZEOFTIMERSTATEOFPCPARTITIONCONFIG                                                    [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_SIZEOFTIMERVALUEOFPCPARTITIONCONFIG                                                    [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
[!IF "$_sa = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm), 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_ss), 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!ELSE!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_sm), 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_PCPartitionConfig.SizeOf[!"$_sm"!]' Reason: 'Deactivateable: '[!"$_sm"!]' Reason: 'Deactivateable: 'BswM_[!"$_sm"!]' Reason: 'No Mode Request for [!"$_sd"!] configured.''' */
[!IF "$_sx = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_SIZEOF', text:toupper($_ss), 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_OFF  /**< Deactivateable: 'BswM_PCPartitionConfig.SizeOf[!"$_ss"!]' Reason: 'Deactivateable: '[!"$_ss"!]' Reason: 'Deactivateable: 'BswM_[!"$_ss"!]' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
[!ENDIF!][!//
[!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_SWCMODEREQUESTUPDATEFCTOFPCPARTITIONCONFIG                                             STD_ON
#define BSWM_TIMERSTATEOFPCPARTITIONCONFIG                                                          [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_TIMERVALUEOFPCPARTITIONCONFIG                                                          [!IF "$_hasTmr = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCMinNumericValueDefines  BswM Min Numeric Value Defines (PRE_COMPILE)
  \brief  These defines are used to implement against the minimum value in numerical based data.
  \{
*/ 
#define BSWM_MIN_ACTIONLISTQUEUE                                                                    0u
#define BSWM_MIN_FORCEDACTIONLISTPRIORITY                                                           0u
[!IF "$_hasImm = 'true'"!][!//
#define BSWM_MIN_MODEREQUESTQUEUE                                                                   0u
[!ENDIF!][!//
#define BSWM_MIN_QUEUESEMAPHORE                                                                     0u
#define BSWM_MIN_RULESTATES                                                                         0u
[!IF "$_hasTmr = 'true'"!][!//
#define BSWM_MIN_TIMERSTATE                                                                         0u
#define BSWM_MIN_TIMERVALUE                                                                         0u
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCMaxNumericValueDefines  BswM Max Numeric Value Defines (PRE_COMPILE)
  \brief  These defines are used to implement against the maximum value in numerical based data.
  \{
*/ 
#define BSWM_MAX_ACTIONLISTQUEUE                                                                    255u
#define BSWM_MAX_FORCEDACTIONLISTPRIORITY                                                           255u
[!IF "$_hasImm = 'true'"!][!//
#define BSWM_MAX_MODEREQUESTQUEUE                                                                   255u
[!ENDIF!][!//
#define BSWM_MAX_QUEUESEMAPHORE                                                                     255u
#define BSWM_MAX_RULESTATES                                                                         255u
[!IF "$_hasTmr = 'true'"!][!//
#define BSWM_MAX_TIMERSTATE                                                                         255u
#define BSWM_MAX_TIMERVALUE                                                                         4294967295u
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCNoReferenceDefines  BswM No Reference Defines (PRE_COMPILE)
  \brief  These defines are used to indicate unused indexes in data relations.
  \{
*/ 
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!IF "$_dKey = 'J1939_DCM' and $_hasImm = 'true'"!][!//
#define BSWM_NO_RULESINDENDIDXOFIMMEDIATEUSER                                                       255u
#define BSWM_NO_RULESINDSTARTIDXOFIMMEDIATEUSER                                                     255u
  [!ENDIF!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!//
    [!IF "$g_Ret = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_NO_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]255u
[!CALL "BswM_PadRight", "str" = "concat('BSWM_NO_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!]255u
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_NO_IDOFRULES                                                                           255u
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCIsReducedToDefineDefines  BswM Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/ 
#define BSWM_ISDEF_FCTPTROFACTIONLISTS                                                              STD_OFF
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!VAR "_stateU" = "text:toupper($_stateN)"!][!//
  [!IF "$_dKey = 'DOIPINT_SETCHANNELREADY' and $_hasDefR = 'true'"!][!//
#define BSWM_ISDEF_RULESIDXOFDEFERREDRULES                                                          STD_OFF
  [!ELSEIF "$_dKey = 'J1939_DCM'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BSWM_ISDEF_ONINITOFIMMEDIATEUSER                                                            [!IF "$g_ImmOnInitIsDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ISDEF_RULESINDENDIDXOFIMMEDIATEUSER                                                    [!IF "$g_ImmEndIsDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ISDEF_RULESINDSTARTIDXOFIMMEDIATEUSER                                                  [!IF "$g_ImmStartIsDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ISDEF_RULESINDUSEDOFIMMEDIATEUSER                                                      [!IF "$g_ImmUsedIsDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
    [!ENDIF!][!//
#define BSWM_ISDEF_INITGENVARANDINITAL                                                              STD_OFF
  [!ELSEIF "$_dKey = 'NM'"!][!//
#define BSWM_ISDEF_MODENOTIFICATIONFCT                                                              STD_OFF
  [!ELSEIF "$_dKey = 'PDUR_PRETRANSMIT'"!][!//
#define BSWM_ISDEF_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                       STD_OFF
#define BSWM_ISDEF_PARTITIONSNVOFPARTITIONIDENTIFIERS                                               STD_OFF
  [!ELSEIF "$_dKey = 'SD_CLIENT'"!][!//
#define BSWM_ISDEF_FCTPTROFRULES                                                                    STD_OFF
#define BSWM_ISDEF_IDOFRULES                                                                        STD_OFF
#define BSWM_ISDEF_INITOFRULES                                                                      [!IF "$g_AllRuleInitSame = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
#define BSWM_ISDEF_RULESTATESIDXOFRULES                                                             STD_OFF
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BSWM_ISDEF_RULESIND                                                                         STD_OFF
    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdIsDefMap", "key" = "$_dKey"!][!VAR "_eDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValIsDefMap", "key" = "$_dKey"!][!VAR "_iDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmIsDefMap", "key" = "$_dKey"!][!VAR "_imDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedIsDefMap", "key" = "$_dKey"!][!VAR "_imuDef" = "$g_Ret"!][!//
    [!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_EXTERNALIDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_eDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
    [!ENDIF!][!//
    [!IF "$_imUsed = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_IMMEDIATEUSERUSEDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imuDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
    [!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_INITVALUEOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_iDef = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_ISDEF_SWCMODEREQUESTUPDATEFCT                                                          STD_OFF
#define BSWM_ISDEF_PCPARTITIONCONFIGOFPCCONFIG                                                      STD_ON
#define BSWM_ISDEF_PARTITIONIDENTIFIERSOFPCCONFIG                                                   STD_ON
#define BSWM_ISDEF_ACTIONLISTQUEUEOFPCPARTITIONCONFIG                                               STD_ON
#define BSWM_ISDEF_ACTIONLISTSOFPCPARTITIONCONFIG                                                   STD_ON
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapU" = "text:toupper(text:split(., '|')[2])"!][!//
  [!VAR "_stateU" = "text:toupper(text:split(., '|')[3])"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_', $_mapU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
[!CALL "BswM_PadRight", "str" = "concat('BSWM_ISDEF_', $_stateU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]STD_ON
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BSWM_ISDEF_DEFERREDRULESOFPCPARTITIONCONFIG                                                 STD_ON
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BSWM_ISDEF_FORCEDACTIONLISTPRIORITYOFPCPARTITIONCONFIG                                      STD_ON
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BSWM_ISDEF_IMMEDIATEUSEROFPCPARTITIONCONFIG                                                 STD_ON
    [!ENDIF!][!//
#define BSWM_ISDEF_INITGENVARANDINITALOFPCPARTITIONCONFIG                                           STD_ON
#define BSWM_ISDEF_INITIALIZEDOFPCPARTITIONCONFIG                                                   STD_ON
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BSWM_ISDEF_MODENOTIFICATIONFCTOFPCPARTITIONCONFIG                                           STD_ON
    [!IF "$_hasImm = 'true'"!][!//
#define BSWM_ISDEF_MODEREQUESTQUEUEOFPCPARTITIONCONFIG                                              STD_ON
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BSWM_ISDEF_QUEUESEMAPHOREOFPCPARTITIONCONFIG                                                STD_ON
#define BSWM_ISDEF_QUEUEWRITTENOFPCPARTITIONCONFIG                                                  STD_ON
#define BSWM_ISDEF_RULESTATESOFPCPARTITIONCONFIG                                                    STD_ON
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BSWM_ISDEF_RULESINDOFPCPARTITIONCONFIG                                                      STD_ON
    [!ENDIF!][!//
#define BSWM_ISDEF_RULESOFPCPARTITIONCONFIG                                                         STD_ON
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_ISDEF_SWCMODEREQUESTUPDATEFCTOFPCPARTITIONCONFIG                                       STD_ON
[!IF "$_hasTmr = 'true'"!][!//
#define BSWM_ISDEF_TIMERSTATEOFPCPARTITIONCONFIG                                                    STD_ON
#define BSWM_ISDEF_TIMERVALUEOFPCPARTITIONCONFIG                                                    STD_ON
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCEqualsAlwaysToDefines  BswM Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/ 
#define BSWM_EQ2_FCTPTROFACTIONLISTS                                                                
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapU" = "text:toupper(text:split(., '|')[2])"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "$_dKey = 'DOIPINT_SETCHANNELREADY' and $_hasDefR = 'true'"!][!//
#define BSWM_EQ2_RULESIDXOFDEFERREDRULES                                                            
  [!ELSEIF "$_dKey = 'J1939_DCM'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "'BSWM_EQ2_ONINITOFIMMEDIATEUSER'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$g_ImmOnInitIsDef = 'true'"!][!"$g_ImmOnInitEq2"!][!ENDIF!]
[!CALL "BswM_PadRight", "str" = "'BSWM_EQ2_RULESINDENDIDXOFIMMEDIATEUSER'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$g_ImmEndIsDef = 'true'"!][!"$g_ImmEndEq2"!][!ENDIF!]
[!CALL "BswM_PadRight", "str" = "'BSWM_EQ2_RULESINDSTARTIDXOFIMMEDIATEUSER'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$g_ImmStartIsDef = 'true'"!][!"$g_ImmStartEq2"!][!ENDIF!]
[!CALL "BswM_PadRight", "str" = "'BSWM_EQ2_RULESINDUSEDOFIMMEDIATEUSER'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$g_ImmUsedIsDef = 'true'"!][!"$g_ImmUsedEq2"!][!ENDIF!]
    [!ENDIF!][!//
#define BSWM_EQ2_INITGENVARANDINITAL                                                                
  [!ELSEIF "$_dKey = 'NM'"!][!//
#define BSWM_EQ2_MODENOTIFICATIONFCT                                                                
  [!ELSEIF "$_dKey = 'PDUR_PRETRANSMIT'"!][!//
#define BSWM_EQ2_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                         
#define BSWM_EQ2_PARTITIONSNVOFPARTITIONIDENTIFIERS                                                 
  [!ELSEIF "$_dKey = 'SD_CLIENT'"!][!//
#define BSWM_EQ2_FCTPTROFRULES                                                                      
#define BSWM_EQ2_IDOFRULES                                                                          
[!CALL "BswM_PadRight", "str" = "'BSWM_EQ2_INITOFRULES'", "width" = "92"!]#define [!"$g_Ret"!][!IF "$g_AllRuleInitSame = 'true'"!][!"$g_CommonRuleInit"!][!ENDIF!]
#define BSWM_EQ2_RULESTATESIDXOFRULES                                                               
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BSWM_EQ2_RULESIND                                                                           
    [!ENDIF!][!//
  [!ENDIF!][!//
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
    [!IF "$_hasExt = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_EXTERNALIDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_eDef = 'true'"!][!"$_eEq2"!][!ENDIF!]
    [!ENDIF!][!//
    [!IF "$_imUsed = 'true'"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_IMMEDIATEUSERENDIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imDef = 'true'"!][!"$_imEEq2"!][!ENDIF!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_IMMEDIATEUSERSTARTIDXOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imDef = 'true'"!][!"$_imSEq2"!][!ENDIF!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_IMMEDIATEUSERUSEDOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_imuDef = 'true'"!][!"$_imuEq2"!][!ENDIF!]
    [!ENDIF!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_INITVALUEOF', $_mapU)", "width" = "92"!]#define [!"$g_Ret"!][!IF "$_iDef = 'true'"!][!"$_iEq2"!][!ENDIF!]
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_EQ2_SWCMODEREQUESTUPDATEFCT                                                            
#define BSWM_EQ2_PCPARTITIONCONFIGOFPCCONFIG                                                        BswM_PCPartitionConfig
#define BSWM_EQ2_PARTITIONIDENTIFIERSOFPCCONFIG                                                     BswM_PartitionIdentifiers
#define BSWM_EQ2_ACTIONLISTQUEUEOFPCPARTITIONCONFIG                                                 BswM_ActionListQueue.raw
#define BSWM_EQ2_ACTIONLISTSOFPCPARTITIONCONFIG                                                     BswM_ActionLists
[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_mapU" = "text:toupper($_mapN)"!][!//
  [!VAR "_stateU" = "text:toupper($_stateN)"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_', $_mapU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]BswM_[!"$_mapN"!]
[!CALL "BswM_PadRight", "str" = "concat('BSWM_EQ2_', $_stateU, 'OFPCPARTITIONCONFIG')", "width" = "92"!]#define [!"$g_Ret"!]BswM_[!"$_stateN"!]
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
#define BSWM_EQ2_DEFERREDRULESOFPCPARTITIONCONFIG                                                   BswM_DeferredRules
  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
#define BSWM_EQ2_FORCEDACTIONLISTPRIORITYOFPCPARTITIONCONFIG                                        (&(BswM_ForcedActionListPriority))
  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
#define BSWM_EQ2_IMMEDIATEUSEROFPCPARTITIONCONFIG                                                   BswM_ImmediateUser
    [!ENDIF!][!//
#define BSWM_EQ2_INITGENVARANDINITALOFPCPARTITIONCONFIG                                             BswM_InitGenVarAndInitAL
#define BSWM_EQ2_INITIALIZEDOFPCPARTITIONCONFIG                                                     (&(BswM_Initialized))
  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
#define BSWM_EQ2_MODENOTIFICATIONFCTOFPCPARTITIONCONFIG                                             BswM_ModeNotificationFct
    [!IF "$_hasImm = 'true'"!][!//
#define BSWM_EQ2_MODEREQUESTQUEUEOFPCPARTITIONCONFIG                                                BswM_ModeRequestQueue
    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
#define BSWM_EQ2_QUEUESEMAPHOREOFPCPARTITIONCONFIG                                                  (&(BswM_QueueSemaphore))
#define BSWM_EQ2_QUEUEWRITTENOFPCPARTITIONCONFIG                                                    (&(BswM_QueueWritten))
#define BSWM_EQ2_RULESTATESOFPCPARTITIONCONFIG                                                      BswM_RuleStates.raw
    [!IF "$_hasRulesInd = 'true'"!][!//
#define BSWM_EQ2_RULESINDOFPCPARTITIONCONFIG                                                        BswM_RulesInd
    [!ENDIF!][!//
#define BSWM_EQ2_RULESOFPCPARTITIONCONFIG                                                           BswM_Rules
  [!ENDIF!][!//
[!ENDLOOP!][!//
#define BSWM_EQ2_SWCMODEREQUESTUPDATEFCTOFPCPARTITIONCONFIG                                         BswM_SwcModeRequestUpdateFct
[!IF "$_hasTmr = 'true'"!][!//
#define BSWM_EQ2_TIMERSTATEOFPCPARTITIONCONFIG                                                      BswM_TimerState.raw
#define BSWM_EQ2_TIMERVALUEOFPCPARTITIONCONFIG                                                      BswM_TimerValue.raw
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCSymbolicInitializationPointers  BswM Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/ 
#define BswM_Config_Ptr                                                                             NULL_PTR  /**< symbolic identifier which shall be used to initialize 'BswM' */
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCInitializationSymbols  BswM Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/ 
#define BswM_Config                                                                                 NULL_PTR  /**< symbolic identifier which could be used to initialize 'BswM */
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCGeneral  BswM General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/ 
#define BSWM_CHECK_INIT_POINTER                                                                     STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define BSWM_FINAL_MAGIC_NUMBER                                                                     0x2A1Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of BswM */
#define BSWM_INDIVIDUAL_POSTBUILD                                                                   STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'BswM' is not configured to be postbuild capable. */
#define BSWM_INIT_DATA                                                                              BSWM_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define BSWM_INIT_DATA_HASH_CODE                                                                    -1519484662  /**< the precompile constant to validate the initialization structure at initialization time of BswM with a hashcode. The seed value is '0x2A1Eu' */
#define BSWM_USE_ECUM_BSW_ERROR_HOOK                                                                STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define BSWM_USE_INIT_POINTER                                                                       STD_OFF  /**< STD_ON if the init pointer BswM shall be used. */
/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  BswMPBDataSwitches  BswM Data Switches  (POST_BUILD)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
#define BSWM_PBCONFIG                                                                               STD_OFF  /**< Deactivateable: 'BswM_PBConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define BSWM_LTCONFIGIDXOFPBCONFIG                                                                  STD_OFF  /**< Deactivateable: 'BswM_PBConfig.LTConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define BSWM_PBPARTITIONCONFIGOFPBCONFIG                                                            STD_OFF  /**< Deactivateable: 'BswM_PBConfig.PBPartitionConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define BSWM_PCCONFIGIDXOFPBCONFIG                                                                  STD_OFF  /**< Deactivateable: 'BswM_PBConfig.PCConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define BSWM_PBPARTITIONCONFIG                                                                      STD_OFF  /**< Deactivateable: 'BswM_PBPartitionConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
/** 
  \}
*/ 



/**********************************************************************************************************************
 *  GLOBAL DATA TYPES AND STRUCTURES
 **********************************************************************************************************************/
/* PRQA S 0639, 0779 PRECOMPILEGLOBALDATATYPES */ /* MD_MSR_1.1_639, MD_MSR_Rule5.2_0779 */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: SIZEOF DATA TYPES
**********************************************************************************************************************/
/** 
  \defgroup  BswMPCSizeOfTypes  BswM SizeOf Types (PRE_COMPILE)
  \brief  These type definitions are used for the SizeOf information.
  \{
*/ 
/**   \brief  value based type definition for BswM_SizeOfActionListQueue */
typedef uint8 BswM_SizeOfActionListQueueType;

/**   \brief  value based type definition for BswM_SizeOfActionLists */
typedef uint8 BswM_SizeOfActionListsType;

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
/**   \brief  value based type definition for BswM_SizeOf[!"$_mapN"!] */
typedef uint8 BswM_SizeOf[!"$_mapN"!]Type;

/**   \brief  value based type definition for BswM_SizeOf[!"$_stateN"!] */
typedef uint8 BswM_SizeOf[!"$_stateN"!]Type;

  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**   \brief  value based type definition for BswM_SizeOfDeferredRules */
typedef uint8 BswM_SizeOfDeferredRulesType;

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  value based type definition for BswM_SizeOfImmediateUser */
typedef uint8 BswM_SizeOfImmediateUserType;

    [!ENDIF!][!//
/**   \brief  value based type definition for BswM_SizeOfInitGenVarAndInitAL */
typedef uint8 BswM_SizeOfInitGenVarAndInitALType;

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
/**   \brief  value based type definition for BswM_SizeOfModeNotificationFct */
typedef uint8 BswM_SizeOfModeNotificationFctType;

    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  value based type definition for BswM_SizeOfModeRequestQueue */
typedef uint8 BswM_SizeOfModeRequestQueueType;

    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**   \brief  value based type definition for BswM_SizeOfPartitionIdentifiers */
typedef uint8 BswM_SizeOfPartitionIdentifiersType;

/**   \brief  value based type definition for BswM_SizeOfRuleStates */
typedef uint8 BswM_SizeOfRuleStatesType;

/**   \brief  value based type definition for BswM_SizeOfRules */
typedef uint8 BswM_SizeOfRulesType;

    [!IF "$_hasRulesInd = 'true'"!][!//
/**   \brief  value based type definition for BswM_SizeOfRulesInd */
typedef uint8 BswM_SizeOfRulesIndType;

    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
/**   \brief  value based type definition for BswM_SizeOfSwcModeRequestUpdateFct */
typedef uint8 BswM_SizeOfSwcModeRequestUpdateFctType;

[!IF "$_hasTmr = 'true'"!][!//
/**   \brief  value based type definition for BswM_SizeOfTimerState */
typedef uint8 BswM_SizeOfTimerStateType;

/**   \brief  value based type definition for BswM_SizeOfTimerValue */
typedef uint8 BswM_SizeOfTimerValueType;

[!ENDIF!][!//
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/** 
  \defgroup  BswMPCIterableTypes  BswM Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/ 
/**   \brief  type used to iterate BswM_ActionLists */
typedef uint8_least BswM_ActionListsIterType;

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
/**   \brief  type used to iterate BswM_[!"$_mapN"!] */
typedef uint8_least BswM_[!"$_mapN"!]IterType;

/**   \brief  type used to iterate BswM_[!"$_stateN"!] */
typedef uint8_least BswM_[!"$_stateN"!]IterType;

  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**   \brief  type used to iterate BswM_DeferredRules */
typedef uint8_least BswM_DeferredRulesIterType;

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  type used to iterate BswM_ImmediateUser */
typedef uint8_least BswM_ImmediateUserIterType;

    [!ENDIF!][!//
/**   \brief  type used to iterate BswM_InitGenVarAndInitAL */
typedef uint8_least BswM_InitGenVarAndInitALIterType;

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
/**   \brief  type used to iterate BswM_ModeNotificationFct */
typedef uint8_least BswM_ModeNotificationFctIterType;

  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**   \brief  type used to iterate BswM_PartitionIdentifiers */
typedef uint8_least BswM_PartitionIdentifiersIterType;

/**   \brief  type used to iterate BswM_RuleStates */
typedef uint8_least BswM_RuleStatesIterType;

/**   \brief  type used to iterate BswM_Rules */
typedef uint8_least BswM_RulesIterType;

    [!IF "$_hasRulesInd = 'true'"!][!//
/**   \brief  type used to iterate BswM_RulesInd */
typedef uint8_least BswM_RulesIndIterType;

    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
/**   \brief  type used to iterate BswM_SwcModeRequestUpdateFct */
typedef uint8_least BswM_SwcModeRequestUpdateFctIterType;

[!IF "$_hasTmr = 'true'"!][!//
/**   \brief  type used to iterate BswM_TimerState */
typedef uint8_least BswM_TimerStateIterType;

/**   \brief  type used to iterate BswM_TimerValue */
typedef uint8_least BswM_TimerValueIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate BswM_PCPartitionConfig */
typedef uint8_least BswM_PCPartitionConfigIterType;

/** 
  \}
*/ 

/** 
  \defgroup  BswMPCIterableTypesWithSizeRelations  BswM Iterable Types With Size Relations (PRE_COMPILE)
  \brief  These type definitions are used to iterate over a VAR based array with the same iterator as the related CONST array.
  \{
*/ 
/**   \brief  type used to iterate BswM_ActionListQueue */
typedef BswM_ActionListsIterType BswM_ActionListQueueIterType;

[!IF "$_hasImm = 'true'"!][!//
/**   \brief  type used to iterate BswM_ModeRequestQueue */
typedef BswM_ImmediateUserIterType BswM_ModeRequestQueueIterType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCValueTypes  BswM Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/ 
/**   \brief  value based type definition for BswM_ActionListQueue */
typedef uint8 BswM_ActionListQueueType;

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
    [!IF "$_hasExt = 'true'"!][!//
/**   \brief  value based type definition for BswM_ExternalIdOf[!"$_mapN"!] */
typedef uint32 BswM_ExternalIdOf[!"$_mapN"!]Type;

    [!ENDIF!][!//
    [!IF "$_imUsed = 'true'"!][!//
/**   \brief  value based type definition for BswM_ImmediateUserEndIdxOf[!"$_mapN"!] */
typedef uint8 BswM_ImmediateUserEndIdxOf[!"$_mapN"!]Type;

/**   \brief  value based type definition for BswM_ImmediateUserStartIdxOf[!"$_mapN"!] */
typedef uint8 BswM_ImmediateUserStartIdxOf[!"$_mapN"!]Type;

/**   \brief  value based type definition for BswM_ImmediateUserUsedOf[!"$_mapN"!] */
typedef boolean BswM_ImmediateUserUsedOf[!"$_mapN"!]Type;

    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**   \brief  value based type definition for BswM_RulesIdxOfDeferredRules */
typedef uint8 BswM_RulesIdxOfDeferredRulesType;

  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
/**   \brief  value based type definition for BswM_ForcedActionListPriority */
typedef uint8 BswM_ForcedActionListPriorityType;

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  value based type definition for BswM_OnInitOfImmediateUser */
typedef boolean BswM_OnInitOfImmediateUserType;

/**   \brief  value based type definition for BswM_RulesIndEndIdxOfImmediateUser */
typedef uint8 BswM_RulesIndEndIdxOfImmediateUserType;

/**   \brief  value based type definition for BswM_RulesIndStartIdxOfImmediateUser */
typedef uint8 BswM_RulesIndStartIdxOfImmediateUserType;

/**   \brief  value based type definition for BswM_RulesIndUsedOfImmediateUser */
typedef boolean BswM_RulesIndUsedOfImmediateUserType;

    [!ENDIF!][!//
/**   \brief  value based type definition for BswM_Initialized */
typedef boolean BswM_InitializedType;

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  value based type definition for BswM_ModeRequestQueue */
typedef uint8 BswM_ModeRequestQueueType;

    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**   \brief  value based type definition for BswM_PCPartitionConfigIdxOfPartitionIdentifiers */
typedef uint8 BswM_PCPartitionConfigIdxOfPartitionIdentifiersType;

/**   \brief  value based type definition for BswM_PartitionSNVOfPartitionIdentifiers */
typedef uint32 BswM_PartitionSNVOfPartitionIdentifiersType;

/**   \brief  value based type definition for BswM_QueueSemaphore */
typedef uint8 BswM_QueueSemaphoreType;

/**   \brief  value based type definition for BswM_QueueWritten */
typedef boolean BswM_QueueWrittenType;

/**   \brief  value based type definition for BswM_RuleStates */
typedef uint8 BswM_RuleStatesType;

/**   \brief  value based type definition for BswM_IdOfRules */
typedef uint8 BswM_IdOfRulesType;

/**   \brief  value based type definition for BswM_InitOfRules */
typedef uint8 BswM_InitOfRulesType;

/**   \brief  value based type definition for BswM_RuleStatesIdxOfRules */
typedef uint8 BswM_RuleStatesIdxOfRulesType;

    [!IF "$_hasRulesInd = 'true'"!][!//
/**   \brief  value based type definition for BswM_RulesInd */
typedef uint8 BswM_RulesIndType;

    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "$_hasTmr = 'true'"!][!//
/**   \brief  value based type definition for BswM_TimerState */
typedef uint8 BswM_TimerStateType;

/**   \brief  value based type definition for BswM_TimerValue */
typedef uint32 BswM_TimerValueType;

[!ENDIF!][!//
/** 
  \}
*/ 


/* PRQA L:PRECOMPILEGLOBALDATATYPES */

typedef uint8 BswM_UserDomainType; /* user domain: CanSM, LinSM... */

/* It is possible to configure any user number from 0 to 65535 */
typedef uint16 BswM_UserType;
typedef uint16 BswM_ModeType;
typedef [!"$g_HandleSizeType"!] BswM_HandleType;
typedef P2FUNC (void, BSWM_CODE, BswM_InitGenVarAndInitALType)(BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
typedef P2FUNC (BswM_HandleType, BSWM_CODE, BswM_RuleTableFctPtrType)(BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);
typedef P2FUNC (Std_ReturnType, BSWM_CODE, BswM_ActionListFuncType)(BswM_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIdx);

typedef P2FUNC (void, BSWM_CODE, BswM_PartitionFunctionType)(void);

/* PRQA S 0639, 0779 PRECOMPILEGLOBALDATATYPES */ /* MD_MSR_1.1_639, MD_MSR_Rule5.2_0779 */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/** 
  \defgroup  BswMPCStructTypes  BswM Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/ 
/**   \brief  type used in BswM_ActionLists */
typedef struct sBswM_ActionListsType
{
  BswM_ActionListFuncType FctPtrOfActionLists;  /**< Pointer to the array list function. */
} BswM_ActionListsType;

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_typeN" = "text:split(., '|')[4]"!][!//
  [!VAR "_srcDef" = "text:split(., '|')[6]"!][!//
  [!VAR "_hasExt" = "text:split(., '|')[7]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomHasTableMap", "key" = "$_dKey"!][!VAR "_hasTbl" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomExtIdIsDefMap", "key" = "$_dKey"!][!VAR "_eDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomInitValIsDefMap", "key" = "$_dKey"!][!VAR "_iDef" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmUsedMap", "key" = "$_dKey"!][!VAR "_imUsed" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_DomImmIsDefMap", "key" = "$_dKey"!][!VAR "_imDef" = "$g_Ret"!][!//
/**   \brief  type used in BswM_[!"$_mapN"!] */
typedef struct sBswM_[!"$_mapN"!]Type
{
[!IF "$_hasTbl = 'false'"!][!//
  uint8 BswM_[!"$_mapN"!]NeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
[!ELSE!][!//
  [!IF "$_hasExt = 'true' and $_eDef = 'false'"!][!//
  BswM_ExternalIdOf[!"$_mapN"!]Type ExternalIdOf[!"$_mapN"!];  /**< External id of [!"$_srcDef"!]. */
  [!ENDIF!][!//
  [!IF "$_imUsed = 'true' and $_imDef = 'false'"!][!//
  BswM_ImmediateUserEndIdxOf[!"$_mapN"!]Type ImmediateUserEndIdxOf[!"$_mapN"!];  /**< the end index of the 0:n relation pointing to BswM_ImmediateUser */
  BswM_ImmediateUserStartIdxOf[!"$_mapN"!]Type ImmediateUserStartIdxOf[!"$_mapN"!];  /**< the start index of the 0:n relation pointing to BswM_ImmediateUser */
  [!ENDIF!][!//
  [!IF "$_iDef = 'false'"!][!//
  [!"$_typeN"!] InitValueOf[!"$_mapN"!];  /**< Initialization value of port. */
  [!ENDIF!][!//
[!ENDIF!][!//
} BswM_[!"$_mapN"!]Type;

  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**   \brief  type used in BswM_DeferredRules */
typedef struct sBswM_DeferredRulesType
{
  BswM_RulesIdxOfDeferredRulesType RulesIdxOfDeferredRules;  /**< the index of the 1:1 relation pointing to BswM_Rules */
} BswM_DeferredRulesType;

  [!ELSEIF "$_dKey = 'GENERIC' and $_hasImm = 'true'"!][!//
/**   \brief  type used in BswM_ImmediateUser */
typedef struct sBswM_ImmediateUserType
{
  [!IF "$g_ImmOnInitIsDef = 'false'"!][!//
  BswM_OnInitOfImmediateUserType OnInitOfImmediateUser;  /**< Arbitrate depending rules on initialization. */
  [!ENDIF!][!//
  [!IF "$g_ImmEndIsDef = 'false'"!][!//
  BswM_RulesIndEndIdxOfImmediateUserType RulesIndEndIdxOfImmediateUser;  /**< the end index of the 0:n relation pointing to BswM_RulesInd */
  [!ENDIF!][!//
  [!IF "$g_ImmStartIsDef = 'false'"!][!//
  BswM_RulesIndStartIdxOfImmediateUserType RulesIndStartIdxOfImmediateUser;  /**< the start index of the 0:n relation pointing to BswM_RulesInd */
  [!ENDIF!][!//
} BswM_ImmediateUserType;

  [!ELSEIF "$_dKey = 'PDUR_PRETRANSMIT'"!][!//
/**   \brief  type used in BswM_PartitionIdentifiers */
typedef struct sBswM_PartitionIdentifiersType
{
  BswM_PartitionSNVOfPartitionIdentifiersType PartitionSNVOfPartitionIdentifiers;
  BswM_PCPartitionConfigIdxOfPartitionIdentifiersType PCPartitionConfigIdxOfPartitionIdentifiers;  /**< the index of the 1:1 relation pointing to BswM_PCPartitionConfig */
} BswM_PartitionIdentifiersType;

/**   \brief  type used in BswM_Rules */
typedef struct sBswM_RulesType
{
  BswM_IdOfRulesType IdOfRules;  /**< External id of rule. */
  [!IF "$g_AllRuleInitSame = 'false'"!][!//
  BswM_InitOfRulesType InitOfRules;  /**< Initial state of rule. */
  [!ENDIF!][!//
  BswM_RuleStatesIdxOfRulesType RuleStatesIdxOfRules;  /**< the index of the 1:1 relation pointing to BswM_RuleStates */
  BswM_RuleTableFctPtrType FctPtrOfRules;  /**< Pointer to the rule function which does the arbitration. */
} BswM_RulesType;

  [!ENDIF!][!//
[!ENDLOOP!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCSymbolicStructTypes  BswM Symbolic Struct Types (PRE_COMPILE)
  \brief  These structs are used in unions to have a symbol based data representation style.
  \{
*/ 
/**   \brief  type to be used as symbolic data element access to BswM_ActionListQueue in the partition context  */
typedef struct BswM_ActionListQueueStructSTag
{
[!LOOP "text:split($g_ALNames, '~')"!][!//
  BswM_ActionListQueueType AL_[!"."!];
[!ENDLOOP!][!//
} BswM_ActionListQueueStructSType;

/**   \brief  type to be used as symbolic data element access to BswM_RuleStates in the partition context  */
typedef struct BswM_RuleStatesStructSTag
{
[!LOOP "text:split($g_RuleNames, '~')"!][!//
  BswM_RuleStatesType R_[!"."!];
[!ENDLOOP!][!//
} BswM_RuleStatesStructSType;

[!IF "$_hasTmr = 'true'"!][!//
/**   \brief  type to be used as symbolic data element access to BswM_TimerState in the partition context  */
typedef struct BswM_TimerStateStructSTag
{
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
  BswM_TimerStateType MRP_[!"."!];
[!ENDLOOP!][!//
} BswM_TimerStateStructSType;

/**   \brief  type to be used as symbolic data element access to BswM_TimerValue in the partition context  */
typedef struct BswM_TimerValueStructSTag
{
[!LOOP "text:split($g_TimerNamesSorted, '~')"!][!//
  BswM_TimerValueType MRP_[!"."!];
[!ENDLOOP!][!//
} BswM_TimerValueStructSType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCUnionIndexAndSymbolTypes  BswM Union Index And Symbol Types (PRE_COMPILE)
  \brief  These unions are used to access arrays in an index and symbol based style.
  \{
*/ 
/**   \brief  type to access BswM_ActionListQueue in an index and symbol based style. */
typedef union BswM_ActionListQueueUTag
{  /* PRQA S 0750 */  /* MD_CSL_Union */
  BswM_ActionListQueueType raw[[!"$g_ALCount"!]];
  BswM_ActionListQueueStructSType str;
} BswM_ActionListQueueUType;

/**   \brief  type to access BswM_RuleStates in an index and symbol based style. */
typedef union BswM_RuleStatesUTag
{  /* PRQA S 0750 */  /* MD_CSL_Union */
  BswM_RuleStatesType raw[[!"$g_RuleCount"!]];
  BswM_RuleStatesStructSType str;
} BswM_RuleStatesUType;

[!IF "$_hasTmr = 'true'"!][!//
[!VAR "_tmrCnt" = "num:i(count(text:split($g_TimerNamesSorted, '~')))"!][!//
/**   \brief  type to access BswM_TimerState in an index and symbol based style. */
typedef union BswM_TimerStateUTag
{  /* PRQA S 0750 */  /* MD_CSL_Union */
  BswM_TimerStateType raw[[!"$_tmrCnt"!]];
  BswM_TimerStateStructSType str;
} BswM_TimerStateUType;

/**   \brief  type to access BswM_TimerValue in an index and symbol based style. */
typedef union BswM_TimerValueUTag
{  /* PRQA S 0750 */  /* MD_CSL_Union */
  BswM_TimerValueType raw[[!"$_tmrCnt"!]];
  BswM_TimerValueStructSType str;
} BswM_TimerValueUType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCRootPointerTypes  BswM Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/ 
/**   \brief  type used to point to BswM_ActionListQueue */
typedef P2VAR(BswM_ActionListQueueType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_ActionListQueuePtrType;

/**   \brief  type used to point to BswM_ActionLists */
typedef P2CONST(BswM_ActionListsType, TYPEDEF, BSWM_CONST) BswM_ActionListsPtrType;

[!LOOP "text:split($BSWM_CSL_MAP_DOMAINS, '~')"!][!//
  [!VAR "_dKey" = "text:split(., '|')[1]"!][!//
  [!VAR "_mapN" = "text:split(., '|')[2]"!][!//
  [!VAR "_stateN" = "text:split(., '|')[3]"!][!//
  [!VAR "_typeN" = "text:split(., '|')[4]"!][!//
  [!IF "contains($g_ActiveMappingDomains, concat($_dKey, '~'))"!][!//
/**   \brief  type used to point to BswM_[!"$_mapN"!] */
typedef P2CONST(BswM_[!"$_mapN"!]Type, TYPEDEF, BSWM_CONST) BswM_[!"$_mapN"!]PtrType;

/**   \brief  type used to point to BswM_[!"$_stateN"!] */
typedef P2VAR([!"$_typeN"!], TYPEDEF, BSWM_VAR_NO_INIT) BswM_[!"$_stateN"!]PtrType;

  [!ENDIF!][!//
  [!IF "$_dKey = 'DCM_COM' and $_hasDefR = 'true'"!][!//
/**   \brief  type used to point to BswM_DeferredRules */
typedef P2CONST(BswM_DeferredRulesType, TYPEDEF, BSWM_CONST) BswM_DeferredRulesPtrType;

  [!ELSEIF "$_dKey = 'FRSM_CHANNEL'"!][!//
/**   \brief  type used to point to BswM_ForcedActionListPriority */
typedef P2VAR(BswM_ForcedActionListPriorityType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_ForcedActionListPriorityPtrType;

  [!ELSEIF "$_dKey = 'GENERIC'"!][!//
    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  type used to point to BswM_ImmediateUser */
typedef P2CONST(BswM_ImmediateUserType, TYPEDEF, BSWM_CONST) BswM_ImmediateUserPtrType;

    [!ENDIF!][!//
/**   \brief  type used to point to BswM_InitGenVarAndInitAL */
typedef P2CONST(BswM_InitGenVarAndInitALType, TYPEDEF, BSWM_CONST) BswM_InitGenVarAndInitALPtrType;

/**   \brief  type used to point to BswM_Initialized */
typedef P2VAR(BswM_InitializedType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_InitializedPtrType;

  [!ELSEIF "$_dKey = 'LINTP_CHANNEL'"!][!//
/**   \brief  type used to point to BswM_ModeNotificationFct */
typedef P2CONST(BswM_PartitionFunctionType, TYPEDEF, BSWM_CONST) BswM_ModeNotificationFctPtrType;

    [!IF "$_hasImm = 'true'"!][!//
/**   \brief  type used to point to BswM_ModeRequestQueue */
typedef P2VAR(BswM_ModeRequestQueueType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_ModeRequestQueuePtrType;

    [!ENDIF!][!//
  [!ELSEIF "$_dKey = 'NVM_JOB'"!][!//
/**   \brief  type used to point to BswM_PartitionIdentifiers */
typedef P2CONST(BswM_PartitionIdentifiersType, TYPEDEF, BSWM_CONST) BswM_PartitionIdentifiersPtrType;

/**   \brief  type used to point to BswM_QueueSemaphore */
typedef P2VAR(BswM_QueueSemaphoreType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_QueueSemaphorePtrType;

/**   \brief  type used to point to BswM_QueueWritten */
typedef P2VAR(BswM_QueueWrittenType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_QueueWrittenPtrType;

/**   \brief  type used to point to BswM_RuleStates */
typedef P2VAR(BswM_RuleStatesType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_RuleStatesPtrType;

/**   \brief  type used to point to BswM_Rules */
typedef P2CONST(BswM_RulesType, TYPEDEF, BSWM_CONST) BswM_RulesPtrType;

    [!IF "$_hasRulesInd = 'true'"!][!//
/**   \brief  type used to point to BswM_RulesInd */
typedef P2CONST(BswM_RulesIndType, TYPEDEF, BSWM_CONST) BswM_RulesIndPtrType;

    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
/**   \brief  type used to point to BswM_SwcModeRequestUpdateFct */
typedef P2CONST(BswM_PartitionFunctionType, TYPEDEF, BSWM_CONST) BswM_SwcModeRequestUpdateFctPtrType;

[!IF "$_hasTmr = 'true'"!][!//
/**   \brief  type used to point to BswM_TimerState */
typedef P2VAR(BswM_TimerStateType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_TimerStatePtrType;

/**   \brief  type used to point to BswM_TimerValue */
typedef P2VAR(BswM_TimerValueType, TYPEDEF, BSWM_VAR_NO_INIT) BswM_TimerValuePtrType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  BswMPCPartitionRootPointer  BswM Partition Root Pointer (PRE_COMPILE)
  \brief  This type definitions are used for partition specific instance.
  \{
*/ 
/**   \brief  type used in BswM_PCPartitionConfig */
typedef struct sBswM_PCPartitionConfigType
{
  uint8 BswM_PCPartitionConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} BswM_PCPartitionConfigType;

/**   \brief  type used to point to BswM_PCPartitionConfig */
typedef P2CONST(BswM_PCPartitionConfigType, TYPEDEF, BSWM_CONST) BswM_PCPartitionConfigPtrType;

/** 
  \}
*/ 

/** 
  \defgroup  BswMPCRootValueTypes  BswM Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/ 
/**   \brief  type used in BswM_PCConfig */
typedef struct sBswM_PCConfigType
{
  uint8 BswM_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} BswM_PCConfigType;

typedef BswM_PCConfigType BswM_ConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

/** 
  \}
*/ 


/* PRQA L:PRECOMPILEGLOBALDATATYPES */





/* PRQA S 0639, 0779 POSTBUILDGLOBALDATATYPES */ /* MD_MSR_1.1_639, MD_MSR_Rule5.2_0779 */
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: SIZEOF DATA TYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/

/* PRQA L:POSTBUILDGLOBALDATATYPES */

/**********************************************************************************************************************
  GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/
/* PRQA S 3449, 3451 EXTERNDECLARATIONS */ /* MD_BSWM_3449, MD_BSWM_3451 */

/* PRQA L:EXTERNDECLARATIONS */



/**********************************************************************************************************************
 *  GLOBAL DATA
 **********************************************************************************************************************/
/**********************************************************************************************************************
  BswM_OsApplicationToBswM
**********************************************************************************************************************/


#define BSWM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

[!LOOP "text:split($g_SwitchPortNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortVarMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
extern VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_DeferredSwcReqNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
extern VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcReqNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
extern VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_DeferredSwcNotifNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
extern VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//
[!LOOP "text:split($g_ImmediateSwcNotifNames, '~')"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarTypeMap", "key" = "."!][!VAR "_t" = "$g_Ret"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortSwcVarNameMap", "key" = "."!][!VAR "_v" = "$g_Ret"!][!//
extern VAR([!"$_t"!], BSWM_VAR_NO_INIT) [!"$_v"!];
[!ENDLOOP!][!//


extern VAR(boolean, BSWM_VAR_NO_INIT) BswM_PreInitialized;
#define BSWM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"


/**********************************************************************************************************************
 *  GLOBAL FUNCTION PROTOTYPES
 **********************************************************************************************************************/
#define BSWM_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

/* -----------------------------------------------------------------------------
&&&~ USER CALLOUT DECLARATIONS
----------------------------------------------------------------------------- */
/* PRQA S 0777 CALLOUTDECLARATIONS */ /* MD_MSR_Rule5.2_0779 */
[!LOOP "text:split($g_CalloutProtos, '~')"!][!//
extern FUNC(void, BSWM_CODE) [!"."!];
[!ENDLOOP!][!//
/* PRQA L:CALLOUTDECLARATIONS */

/* -----------------------------------------------------------------------------
&&&~ USER CALLOUT DECLARATIONS
----------------------------------------------------------------------------- */
#define BSWM_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_MemMap */
#include "BswM_MemMap.h"

#endif /* BSWM_CFG_H */
