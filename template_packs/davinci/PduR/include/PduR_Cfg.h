[!INCLUDE "../PduR_Common.m"!][!//
[!CALL "PduR_InitModel"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: PduR_Cfg.h
 *   Generation Time: [!"$g_GenTime"!]
 *            Module: PduR
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (PDUR_CFG_H)
# define PDUR_CFG_H

/**********************************************************************************************************************
 * INCLUDES
 *********************************************************************************************************************/
#include "PduR_Types.h"

/**********************************************************************************************************************
 * GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
#ifndef PDUR_USE_DUMMY_STATEMENT
#define PDUR_USE_DUMMY_STATEMENT [!"$g_UseDummyStmt"!] /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef PDUR_DUMMY_STATEMENT
#define PDUR_DUMMY_STATEMENT(v)[!IF "$g_DummyStmtExpr != ''"!] [!"$g_DummyStmtExpr"!][!ENDIF!] /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef PDUR_DUMMY_STATEMENT_CONST
#define PDUR_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef PDUR_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define PDUR_ATOMIC_BIT_ACCESS_IN_BITFIELD [!"$g_AtomicBitAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef PDUR_ATOMIC_VARIABLE_ACCESS
#define PDUR_ATOMIC_VARIABLE_ACCESS [!"$g_AtomicVarAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef [!"$g_ProcessorDefine"!]
#define [!"$g_ProcessorDefine"!]
#endif
#ifndef [!"$g_CompilerDefine"!]
#define [!"$g_CompilerDefine"!]
#endif
#ifndef PDUR_GEN_GENERATOR_MSR
#define PDUR_GEN_GENERATOR_MSR
#endif
#ifndef [!"$g_BitOrderDefine"!]
#define [!"$g_BitOrderDefine"!] /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
#ifndef PDUR_CONFIGURATION_VARIANT_PRECOMPILE
#define PDUR_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef PDUR_CONFIGURATION_VARIANT_LINKTIME
#define PDUR_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef PDUR_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define PDUR_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef PDUR_CONFIGURATION_VARIANT
#define PDUR_CONFIGURATION_VARIANT PDUR_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef PDUR_POSTBUILD_VARIANT_SUPPORT
#define PDUR_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif



#define PDUR_DEV_ERROR_DETECT [!"$g_DevErrorDetect"!]  /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRSafeBswChecks] || /ActiveEcuC/PduR/PduRGeneral[0:PduRDevErrorDetect] */
#define PDUR_DEV_ERROR_REPORT [!"$g_DevErrorReport"!]  /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRDevErrorDetect] */

#define PDUR_EXTENDED_ERROR_CHECKS [!"$g_ExtendedErrorChecks"!]  /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRExtendedErrorChecks] */

#define PDUR_VERSION_INFO_API [!"$g_VersionInfoApi"!]  /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRVersionInfoApi] */

#define PDUR_ERROR_NOTIFICATION STD_OFF

#define PDUR_MULTICORE STD_OFF /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] */

#define PDUR_BSWM_CALLBACKS STD_OFF /**< /ActiveEcuC/PduR/PduRGeneral[0:PduRPduCallback] */

#define PduR_PBConfigIdType uint32

 /*  DET Error define list  */ 
[!LOOP "text:split($g_DetFctList, '~')"!][!//
#define [!"text:split(., '|')[1]"!] [!"text:split(., '|')[2]"!] 
[!ENDLOOP!][!//
 /*   [!LOOP "text:split($g_DetFctList, '~')"!][!"text:split(., '|')[3]"!]  [!ENDLOOP!]*/ 


[!IF "$g_HndIfRxDest != ''"!]
/**
 * \defgroup PduRHandleIdsIfRxDest Handle IDs of handle space IfRxDest.
 * \brief Communication interface Rx destination PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndIfRxDest, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRDestPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndIfRxSrc != ''"!]
/**
 * \defgroup PduRHandleIdsIfRxSrc Handle IDs of handle space IfRxSrc.
 * \brief Communication interface Rx source PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndIfRxSrc, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRSrcPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndIfTpTxSrc != ''"!]
/**
 * \defgroup PduRHandleIdsIfTpTxSrc Handle IDs of handle space IfTpTxSrc.
 * \brief Communication interface and transport protocol Tx PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndIfTpTxSrc, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRSrcPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndIfTxDest != ''"!]
/**
 * \defgroup PduRHandleIdsIfTxDest Handle IDs of handle space IfTxDest.
 * \brief Communication interface Tx destination PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndIfTxDest, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRDestPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndTpRxDest != ''"!]
/**
 * \defgroup PduRHandleIdsTpRxDest Handle IDs of handle space TpRxDest.
 * \brief Transport protocol Rx destination PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndTpRxDest, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRDestPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndTpRxSrc != ''"!]
/**
 * \defgroup PduRHandleIdsTpRxSrc Handle IDs of handle space TpRxSrc.
 * \brief Transport protocol Rx source PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndTpRxSrc, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRSrcPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]

[!IF "$g_HndTpTxDest != ''"!]
/**
 * \defgroup PduRHandleIdsTpTxDest Handle IDs of handle space TpTxDest.
 * \brief Transport protocol Tx PDUs
 * \{
 */

/* Handle IDs active in all predefined variants (the application has not to take the active variant into account) */
/*      Symbolic Name                                                 Value   Active in predefined variant(s) */
[!LOOP "text:split($g_HndTpTxDest, '~')"!][!//
[!CALL "PduR_PadRight", "str" = "concat('#define PduRConf_PduRDestPdu_', text:split(., '|')[1])", "width" = "70"!][!//
[!"$g_Ret"!][!"text:split(., '|')[2]"!]u
[!ENDLOOP!][!//
/**\} */
[!ENDIF!]


#endif  /* PDUR_CFG_H */
/**********************************************************************************************************************
 * END OF FILE: PduR_Cfg.h
 *********************************************************************************************************************/
