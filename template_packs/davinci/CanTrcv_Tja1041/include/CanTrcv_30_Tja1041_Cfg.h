[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1041_WAKEUP_BY_POLLING'"!][!//
[!IF "CanTrcvGeneral/CanTrcvWakeUpSupport = 'CANTRCV_WAKEUP_NOT_SUPPORTED'"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1041_WAKEUP_NOT_SUPPORTED'"!][!//
[!ENDIF!][!//
[!VAR "getVersionInfo" = "'STD_OFF'"!][!//
[!IF "CanTrcvGeneral/CanTrcvGetVersionInfo = 'true'"!][!//
[!VAR "getVersionInfo" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "safeBswChecks" = "'STD_OFF'"!][!//
[!IF "CanTrcvGeneral/CanTrcvSafeBswChecks = 'true'"!][!//
[!VAR "safeBswChecks" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "devErrorReport" = "'STD_ON'"!][!//
[!IF "CanTrcvGeneral/CanTrcvDevErrorDetect = 'false'"!][!//
[!VAR "devErrorReport" = "'STD_OFF'"!][!//
[!ENDIF!][!//
[!VAR "devErrorDetect" = "'STD_OFF'"!][!//
[!IF "$devErrorReport = 'STD_ON' or $safeBswChecks = 'STD_ON'"!][!//
[!VAR "devErrorDetect" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "prodErrorDetect" = "'STD_OFF'"!][!//
[!IF "node:exists(CanTrcvConfigSet/CanTrcvDemEventParameterRefs/CANTRCV_E_BUS_ERROR) and node:refvalid(CanTrcvConfigSet/CanTrcvDemEventParameterRefs/CANTRCV_E_BUS_ERROR)"!][!//
[!VAR "prodErrorDetect" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "instanceId" = "num:i(0)"!][!//
[!IF "string-length(string(CanTrcvGeneral/CanTrcvIndex)) > 0"!][!//
[!VAR "instanceId" = "num:i(CanTrcvGeneral/CanTrcvIndex)"!][!//
[!ENDIF!][!//
[!VAR "wakeupByBusUsed" = "'STD_OFF'"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "wakePinUsed" = "'STD_OFF'"!][!//
[!LOOP "CanTrcvConfigSet/CanTrcvChannel/*"!][!//
  [!IF "CanTrcvWakeupByBusUsed = 'true'"!][!//
    [!VAR "wakeupByBusUsed" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "node:exists(CanTrcvIcuChannelRef) and node:refvalid(CanTrcvIcuChannelRef)"!][!//
    [!VAR "useIcu" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "(node:exists(CanTrcvPorWakeupSourceRef) and node:refvalid(CanTrcvPorWakeupSourceRef)) or (node:exists(CanTrcvSyserrWakeupSourceRef) and node:refvalid(CanTrcvSyserrWakeupSourceRef))"!][!//
    [!VAR "useExtendedWuSrc" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "node:exists(CanTrcvWakeupSourceRef) and node:refvalid(CanTrcvWakeupSourceRef)"!][!//
    [!VAR "hasAnyWakeupSource" = "'true'"!][!//
  [!ENDIF!][!//
  [!IF "node:exists(CanTrcvWakeupWaitTimeFunction) and string-length(string:trim(node:value(CanTrcvWakeupWaitTimeFunction))) > 0"!][!//
    [!VAR "wakePinUsed" = "'STD_ON'"!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "dummyKind" = "'SelfAssignment'"!][!//
[!VAR "dummyKindOrigin" = "'/MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind'"!][!//
[!IF "node:exists(as:modconf('vSet')[1]/vSetGeneral) and string-length(string(as:modconf('vSet')[1]/vSetGeneral/vSetDummyStatementKind)) > 0"!][!//
[!VAR "dummyKind" = "node:value(as:modconf('vSet')[1]/vSetGeneral/vSetDummyStatementKind)"!][!//
[!ELSEIF "node:exists(as:modconf('EcuC')[1]/EcucGeneral)"!][!//
[!IF "as:modconf('EcuC')[1]/EcucGeneral/DummyStatement = 'false'"!][!//
[!VAR "dummyKind" = "'None'"!][!//
[!VAR "dummyKindOrigin" = "'/MICROSAR/EcuC/EcucGeneral/DummyStatement'"!][!//
[!ELSEIF "string-length(string(as:modconf('EcuC')[1]/EcucGeneral/DummyStatementKind)) > 0"!][!//
[!VAR "dummyKind" = "node:value(as:modconf('EcuC')[1]/EcucGeneral/DummyStatementKind)"!][!//
[!VAR "dummyKindOrigin" = "'/MICROSAR/EcuC/EcucGeneral/DummyStatementKind'"!][!//
[!ENDIF!][!//
[!ENDIF!][!//
[!VAR "atomicBitAccess" = "'STD_OFF'"!][!//
[!IF "node:exists(as:modconf('EcuC')[1]/EcucGeneral) and as:modconf('EcuC')[1]/EcucGeneral/AtomicBitAccessInBitfield = 'true'"!][!//
[!VAR "atomicBitAccess" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "atomicVarAccess" = "'32u'"!][!//
[!IF "node:exists(as:modconf('EcuC')[1]/EcucGeneral) and string-length(string(as:modconf('EcuC')[1]/EcucGeneral/AtomicVariableAccess)) > 0"!][!//
[!VAR "avaVal" = "node:value(as:modconf('EcuC')[1]/EcucGeneral/AtomicVariableAccess)"!][!//
[!IF "$avaVal = 'Atomic8BitAccess'"!][!//
[!VAR "atomicVarAccess" = "'8u'"!][!//
[!ELSEIF "$avaVal = 'Atomic16BitAccess'"!][!//
[!VAR "atomicVarAccess" = "'16u'"!][!//
[!ELSEIF "$avaVal = 'Atomic32BitAccess'"!][!//
[!VAR "atomicVarAccess" = "'32u'"!][!//
[!ELSEIF "$avaVal = 'Atomic64BitAccess'"!][!//
[!VAR "atomicVarAccess" = "'64u'"!][!//
[!ENDIF!][!//
[!ENDIF!][!//
[!VAR "bitOrder" = "'LSB_to_MSB'"!][!//
[!IF "node:exists(as:modconf('vSet')[1]/vSetPlatform) and string-length(string(as:modconf('vSet')[1]/vSetPlatform/vSetBitOrder)) > 0"!][!//
[!VAR "bitOrder" = "node:value(as:modconf('vSet')[1]/vSetPlatform/vSetBitOrder)"!][!//
[!ELSEIF "node:exists(as:modconf('EcuC')[1]/EcucGeneral) and string-length(string(as:modconf('EcuC')[1]/EcucGeneral/BitOrder)) > 0"!][!//
[!VAR "bitOrder" = "node:value(as:modconf('EcuC')[1]/EcucGeneral/BitOrder)"!][!//
[!ENDIF!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTrcv_30_Tja1041_Cfg.h
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(CANTRCV_30_TJA1041_CFG_H)
#define CANTRCV_30_TJA1041_CFG_H

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
/* SREQ00010148 */
# include "ComStack_Types.h"
# include "Can_GeneralTypes.h"


#include "Dio.h"
#include "CanIf.h"
#include "EcuM_Cbk.h"
[!IF "$useIcu = 'STD_ON'"!]#include "Icu.h"
[!ENDIF!][!//
[!IF "$prodErrorDetect = 'STD_ON'"!]#include "Dem.h"
[!ENDIF!][!//



/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#define DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MAJOR_VERSION 0x03u
#define DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MINOR_VERSION 0x02u
#define DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_PATCH_VERSION 0x00u

#define CANTRCV_30_TJA1041_GENTOOL_CFG5_BASE_COMP_VERSION 0x0105u
#define CANTRCV_30_TJA1041_GENTOOL_CFG5_HW_COMP_VERSION   0x0103u


/**********************************************************************************************************************
  SWITCHES (BASE)
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_MAX_CHANNEL                       [!"$channelCount"!]u
#define CANTRCV_30_TJA1041_GENERAL_WAKE_UP_SUPPORT           [!"$wakeupSupport"!]
#define CANTRCV_30_TJA1041_WAKEUP_BY_BUS_USED                [!"$wakeupByBusUsed"!]
#define CANTRCV_30_TJA1041_GET_VERSION_INFO                  [!"$getVersionInfo"!]
#define CANTRCV_30_TJA1041_DEV_ERROR_DETECT                  [!"$devErrorDetect"!]
#define CANTRCV_30_TJA1041_DEV_ERROR_REPORT                  [!"$devErrorReport"!]
#define CANTRCV_30_TJA1041_ECUC_SAFE_BSW_CHECKS              [!"$safeBswChecks"!]
#define CANTRCV_30_TJA1041_PROD_ERROR_DETECT                 [!"$prodErrorDetect"!]
#define CANTRCV_30_TJA1041_INSTANCE_ID                       [!"$instanceId"!]
#define CANTRCV_30_TJA1041_HW_PN_SUPPORT                     STD_OFF
#define CANTRCV_30_TJA1041_BUS_ERR_FLAG                      STD_OFF
#define CANTRCV_30_TJA1041_VERIFY_DATA                       STD_ON
#define CANTRCV_30_TJA1041_SPI_ACCESS_SYNCHRONOUS            STD_OFF
#define CANTRCV_30_TJA1041_USE_ICU                           [!"$useIcu"!]
#define CANTRCV_30_TJA1041_USE_EXTENDED_WU_SRC               [!"$useExtendedWuSrc"!]
#define CANTRCV_30_TJA1041_SET_OP_MODE_WAIT_TIME_SUPPORT     STD_OFF


[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
#define CanTrcv_30_Tja1041_[!"node:name(.)"!] [!"num:i(CanTrcvChannelId)"!]u
[!ENDLOOP!][!//


[!IF "$dummyKind = 'None'"!][!//
#ifndef CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT STD_OFF /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSEIF "$dummyKind = 'VoidCast'"!][!//
#ifndef CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1041_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1041_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define CANTRCV_30_TJA1041_ATOMIC_BIT_ACCESS_IN_BITFIELD [!"$atomicBitAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef CANTRCV_30_TJA1041_ATOMIC_VARIABLE_ACCESS
#define CANTRCV_30_TJA1041_ATOMIC_VARIABLE_ACCESS [!"$atomicVarAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef CANTRCV_30_TJA1041_PROCESSOR_TONGXIN_THA6206
#define CANTRCV_30_TJA1041_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef CANTRCV_30_TJA1041_COMP_LLVMHIGHTEC
#define CANTRCV_30_TJA1041_COMP_LLVMHIGHTEC
#endif
#ifndef CANTRCV_30_TJA1041_GEN_GENERATOR_MSR
#define CANTRCV_30_TJA1041_GEN_GENERATOR_MSR
#endif
[!IF "$bitOrder = 'MSB_to_LSB'"!][!//
#ifndef CANTRCV_30_TJA1041_CPUTYPE_BITORDER_MSB2LSB
#define CANTRCV_30_TJA1041_CPUTYPE_BITORDER_MSB2LSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1041_CPUTYPE_BITORDER_LSB2MSB
#define CANTRCV_30_TJA1041_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_PRECOMPILE
#define CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_LINKTIME
#define CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef CANTRCV_30_TJA1041_CONFIGURATION_VARIANT
#define CANTRCV_30_TJA1041_CONFIGURATION_VARIANT CANTRCV_30_TJA1041_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef CANTRCV_30_TJA1041_POSTBUILD_VARIANT_SUPPORT
#define CANTRCV_30_TJA1041_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif


/**********************************************************************************************************************
  SWITCHES (HW SPECIFIC)
**********************************************************************************************************************/

#define CANTRCV_30_TJA1041_WAKE_PIN_USED [!"$wakePinUsed"!]

typedef P2FUNC (void, CANTRCV_30_TJA1041_APPL_CODE, CanTrcv_30_Tja1041WakeupWaitFunctionType) (void);

[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"

[!VAR "emittedWaitFns" = "'|'"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!IF "node:exists(CanTrcvWakeupWaitTimeFunction) and string-length(string:trim(node:value(CanTrcvWakeupWaitTimeFunction))) > 0"!][!//
    [!VAR "wfName" = "string:trim(node:value(CanTrcvWakeupWaitTimeFunction))"!][!//
    [!IF "not(contains($emittedWaitFns, concat('|', $wfName, '|')))"!][!//
extern FUNC(void, CANTRCV_30_TJA1041_APPL_CODE) [!"$wfName"!](void);
[!VAR "emittedWaitFns" = "concat($emittedWaitFns, $wfName, '|')"!][!//
    [!ENDIF!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//

#define CANTRCV_30_TJA1041_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"

[!ENDIF!][!//

/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1041PCDataSwitches  CanTrcv_30_Tja1041 Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_CHANNEL                                    STD_ON
#define CANTRCV_30_TJA1041_ICUCHANNELOFCHANNEL                        STD_ON
#define CANTRCV_30_TJA1041_ICUCHANNELSETOFCHANNEL                     STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1041_CHANNEL                                    STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_Channel' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define CANTRCV_30_TJA1041_ICUCHANNELOFCHANNEL                        STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_Channel.IcuChannel' Reason: 'No "ICU" is configured.' */
#define CANTRCV_30_TJA1041_ICUCHANNELSETOFCHANNEL                     STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_Channel.IcuChannelSet' Reason: 'No "ICU" is configured.' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_CHANNELUSED                                STD_ON
#define CANTRCV_30_TJA1041_DIOCONFIGURATION                           STD_ON
#define CANTRCV_30_TJA1041_PINENOFDIOCONFIGURATION                    STD_ON
#define CANTRCV_30_TJA1041_PINERROFDIOCONFIGURATION                   STD_ON
#define CANTRCV_30_TJA1041_PINSTBOFDIOCONFIGURATION                   STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_PINWAKEOFDIOCONFIGURATION                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_FINALMAGICNUMBER                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1041_GENERATORCOMPATIBILITYVERSION              STD_ON
#define CANTRCV_30_TJA1041_INITDATAHASHCODE                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFCHANNEL                              STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_SIZEOFCHANNELUSED                          STD_ON
#define CANTRCV_30_TJA1041_SIZEOFDIOCONFIGURATION                     STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPBYBUSUSED                      STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPSOURCE                         STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPWAITTIMEFCTLIST                STD_ON
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFWUSRCPOR                             STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWUSRCSYSERR                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_WAKEUPBYBUSUSED                            STD_ON
#define CANTRCV_30_TJA1041_WAKEUPSOURCE                               STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_WAKEUPWAITTIMEFCTLIST                      STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1041_WAKEUPWAITTIMEFCTLIST                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_WakeupWaitTimeFctList' Reason: 'No "CanTrcvWakeupWaitTimeFunction" is configured.' */
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_WUSRCPOR                                   STD_ON
#define CANTRCV_30_TJA1041_WUSRCSYSERR                                STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1041_WUSRCPOR                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_WuSrcPor' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define CANTRCV_30_TJA1041_WUSRCSYSERR                                STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_WuSrcSyserr' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_PCCONFIG                                   STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_CHANNELOFPCCONFIG                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_CHANNELUSEDOFPCCONFIG                      STD_ON
#define CANTRCV_30_TJA1041_DIOCONFIGURATIONOFPCCONFIG                 STD_ON
#define CANTRCV_30_TJA1041_FINALMAGICNUMBEROFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1041_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG    STD_ON
#define CANTRCV_30_TJA1041_INITDATAHASHCODEOFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFCHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_SIZEOFCHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TJA1041_SIZEOFDIOCONFIGURATIONOFPCCONFIG           STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFWAKEUPWAITTIMEFCTLISTOFPCCONFIG      STD_ON
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_SIZEOFWUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1041_SIZEOFWUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_WAKEUPBYBUSUSEDOFPCCONFIG                  STD_ON
#define CANTRCV_30_TJA1041_WAKEUPSOURCEOFPCCONFIG                     STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_WAKEUPWAITTIMEFCTLISTOFPCCONFIG            STD_ON
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_WUSRCPOROFPCCONFIG                         STD_ON
#define CANTRCV_30_TJA1041_WUSRCSYSERROFPCCONFIG                      STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCIsReducedToDefineDefines  CanTrcv_30_Tja1041 Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_ICUCHANNELOFCHANNEL                  STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_ICUCHANNELSETOFCHANNEL               STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_ISDEF_CHANNELUSED                          STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_PINENOFDIOCONFIGURATION              STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_PINERROFDIOCONFIGURATION             STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_PINSTBOFDIOCONFIGURATION             STD_OFF
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_PINWAKEOFDIOCONFIGURATION            STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPBYBUSUSED                      STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPSOURCE                         STD_OFF
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPWAITTIMEFCTLIST                STD_OFF
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_WUSRCPOR                             STD_OFF
#define CANTRCV_30_TJA1041_ISDEF_WUSRCSYSERR                          STD_OFF
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_CHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_ISDEF_CHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TJA1041_ISDEF_DIOCONFIGURATIONOFPCCONFIG           STD_ON
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_WAKEUPWAITTIMEFCTLISTOFPCCONFIG      STD_ON
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_ISDEF_WUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1041_ISDEF_WUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCEqualsAlwaysToDefines  CanTrcv_30_Tja1041 Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_ICUCHANNELOFCHANNEL
#define CANTRCV_30_TJA1041_EQ2_ICUCHANNELSETOFCHANNEL
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_EQ2_CHANNELUSED
#define CANTRCV_30_TJA1041_EQ2_PINENOFDIOCONFIGURATION
#define CANTRCV_30_TJA1041_EQ2_PINERROFDIOCONFIGURATION
#define CANTRCV_30_TJA1041_EQ2_PINSTBOFDIOCONFIGURATION
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_PINWAKEOFDIOCONFIGURATION
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_EQ2_WAKEUPBYBUSUSED
#define CANTRCV_30_TJA1041_EQ2_WAKEUPSOURCE
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_WAKEUPWAITTIMEFCTLIST
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_WUSRCPOR
#define CANTRCV_30_TJA1041_EQ2_WUSRCSYSERR
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_CHANNELOFPCCONFIG                      CanTrcv_30_Tja1041_Channel
[!ENDIF!][!//
#define CANTRCV_30_TJA1041_EQ2_CHANNELUSEDOFPCCONFIG                  CanTrcv_30_Tja1041_ChannelUsed
#define CANTRCV_30_TJA1041_EQ2_DIOCONFIGURATIONOFPCCONFIG             CanTrcv_30_Tja1041_DioConfiguration
#define CANTRCV_30_TJA1041_EQ2_WAKEUPBYBUSUSEDOFPCCONFIG              CanTrcv_30_Tja1041_WakeupByBusUsed
#define CANTRCV_30_TJA1041_EQ2_WAKEUPSOURCEOFPCCONFIG                 CanTrcv_30_Tja1041_WakeupSource
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_WAKEUPWAITTIMEFCTLISTOFPCCONFIG        CanTrcv_30_Tja1041_WakeupWaitTimeFctList
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1041_EQ2_WUSRCPOROFPCCONFIG                     CanTrcv_30_Tja1041_WuSrcPor
#define CANTRCV_30_TJA1041_EQ2_WUSRCSYSERROFPCCONFIG                  CanTrcv_30_Tja1041_WuSrcSyserr
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCSymbolicInitializationPointers  CanTrcv_30_Tja1041 Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/
#define CanTrcv_30_Tja1041_Config_Ptr                                 NULL_PTR  /**< symbolic identifier which shall be used to initialize 'CanTrcv_30_Tja1041' */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCInitializationSymbols  CanTrcv_30_Tja1041 Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/
#define CanTrcv_30_Tja1041_Config                                     NULL_PTR  /**< symbolic identifier which could be used to initialize 'CanTrcv_30_Tja1041 */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCGeneral  CanTrcv_30_Tja1041 General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/
#define CANTRCV_30_TJA1041_CHECK_INIT_POINTER                         STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define CANTRCV_30_TJA1041_FINAL_MAGIC_NUMBER                         0x461Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of CanTrcv_30_Tja1041 */
#define CANTRCV_30_TJA1041_INDIVIDUAL_POSTBUILD                       STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'CanTrcv_30_Tja1041' is not configured to be postbuild capable. */
#define CANTRCV_30_TJA1041_INIT_DATA                                  CANTRCV_30_TJA1041_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define CANTRCV_30_TJA1041_INIT_DATA_HASH_CODE                        -1811356774  /**< the precompile constant to validate the initialization structure at initialization time of CanTrcv_30_Tja1041 with a hashcode. The seed value is '0x461Eu' */
#define CANTRCV_30_TJA1041_USE_ECUM_BSW_ERROR_HOOK                    STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define CANTRCV_30_TJA1041_USE_INIT_POINTER                           STD_OFF  /**< STD_ON if the init pointer CanTrcv_30_Tja1041 shall be used. */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1041LTDataSwitches  CanTrcv_30_Tja1041 Data Switches  (LINK)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1041_LTCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_LTConfig' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1041PBDataSwitches  CanTrcv_30_Tja1041 Data Switches  (POST_BUILD)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1041_PBCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_PBConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1041_LTCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_PBConfig.LTConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1041_PCCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1041_PBConfig.PCConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
/**
  \}
*/



/**********************************************************************************************************************
  GLOBAL FUNCTION MACROS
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
  \defgroup  CanTrcv_30_Tja1041PCGetConstantDuplicatedRootDataMacros  CanTrcv_30_Tja1041 Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetChannelOfPCConfig()                     CanTrcv_30_Tja1041_Channel  /**< the pointer to CanTrcv_30_Tja1041_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_GetChannelUsedOfPCConfig()                 CanTrcv_30_Tja1041_ChannelUsed  /**< the pointer to CanTrcv_30_Tja1041_ChannelUsed */
#define CanTrcv_30_Tja1041_GetDioConfigurationOfPCConfig()            CanTrcv_30_Tja1041_DioConfiguration  /**< the pointer to CanTrcv_30_Tja1041_DioConfiguration */
#define CanTrcv_30_Tja1041_GetGeneratorCompatibilityVersionOfPCConfig() 0x01050103u
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfChannelOfPCConfig()               [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_GetSizeOfChannelUsedOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_ChannelUsed */
#define CanTrcv_30_Tja1041_GetSizeOfDioConfigurationOfPCConfig()      [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_DioConfiguration */
#define CanTrcv_30_Tja1041_GetSizeOfWakeupByBusUsedOfPCConfig()       [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_WakeupByBusUsed */
#define CanTrcv_30_Tja1041_GetSizeOfWakeupSourceOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_WakeupSource */
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfWakeupWaitTimeFctListOfPCConfig() [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_WakeupWaitTimeFctList */
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfWuSrcPorOfPCConfig()              [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_WuSrcPor */
#define CanTrcv_30_Tja1041_GetSizeOfWuSrcSyserrOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1041_WuSrcSyserr */
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_GetWakeupByBusUsedOfPCConfig()             CanTrcv_30_Tja1041_WakeupByBusUsed  /**< the pointer to CanTrcv_30_Tja1041_WakeupByBusUsed */
#define CanTrcv_30_Tja1041_GetWakeupSourceOfPCConfig()                CanTrcv_30_Tja1041_WakeupSource  /**< the pointer to CanTrcv_30_Tja1041_WakeupSource */
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetWakeupWaitTimeFctListOfPCConfig()       CanTrcv_30_Tja1041_WakeupWaitTimeFctList  /**< the pointer to CanTrcv_30_Tja1041_WakeupWaitTimeFctList */
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetWuSrcPorOfPCConfig()                    CanTrcv_30_Tja1041_WuSrcPor  /**< the pointer to CanTrcv_30_Tja1041_WuSrcPor */
#define CanTrcv_30_Tja1041_GetWuSrcSyserrOfPCConfig()                 CanTrcv_30_Tja1041_WuSrcSyserr  /**< the pointer to CanTrcv_30_Tja1041_WuSrcSyserr */
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCGetDataMacros  CanTrcv_30_Tja1041 Get Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read CONST and VAR data.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetIcuChannelOfChannel(Index)              ((Icu_ChannelType)CanTrcv_30_Tja1041_GetChannelOfPCConfig()[(Index)].IcuChannelOfChannel)
#define CanTrcv_30_Tja1041_IsIcuChannelSetOfChannel(Index)            ((CanTrcv_30_Tja1041_GetChannelOfPCConfig()[(Index)].IcuChannelSetOfChannel) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_IsChannelUsed(Index)                       ((CanTrcv_30_Tja1041_GetChannelUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tja1041_GetPinENOfDioConfiguration(Index)          (CanTrcv_30_Tja1041_GetDioConfigurationOfPCConfig()[(Index)].PinENOfDioConfiguration)
#define CanTrcv_30_Tja1041_GetPinERROfDioConfiguration(Index)         (CanTrcv_30_Tja1041_GetDioConfigurationOfPCConfig()[(Index)].PinERROfDioConfiguration)
#define CanTrcv_30_Tja1041_GetPinSTBOfDioConfiguration(Index)         (CanTrcv_30_Tja1041_GetDioConfigurationOfPCConfig()[(Index)].PinSTBOfDioConfiguration)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetPinWAKEOfDioConfiguration(Index)        (CanTrcv_30_Tja1041_GetDioConfigurationOfPCConfig()[(Index)].PinWAKEOfDioConfiguration)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_IsWakeupByBusUsed(Index)                   ((CanTrcv_30_Tja1041_GetWakeupByBusUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tja1041_GetWakeupSource(Index)                     ((EcuM_WakeupSourceType)CanTrcv_30_Tja1041_GetWakeupSourceOfPCConfig()[(Index)])
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetWakeupWaitTimeFctList(Index)            (CanTrcv_30_Tja1041_GetWakeupWaitTimeFctListOfPCConfig()[(Index)])
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetWuSrcPor(Index)                         ((EcuM_WakeupSourceType)CanTrcv_30_Tja1041_GetWuSrcPorOfPCConfig()[(Index)])
#define CanTrcv_30_Tja1041_GetWuSrcSyserr(Index)                      ((EcuM_WakeupSourceType)CanTrcv_30_Tja1041_GetWuSrcSyserrOfPCConfig()[(Index)])
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCGetDeduplicatedDataMacros  CanTrcv_30_Tja1041 Get Deduplicated Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated data elements.
  \{
*/
#define CanTrcv_30_Tja1041_GetGeneratorCompatibilityVersion()         CanTrcv_30_Tja1041_GetGeneratorCompatibilityVersionOfPCConfig()
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfChannel()                         CanTrcv_30_Tja1041_GetSizeOfChannelOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_GetSizeOfChannelUsed()                     CanTrcv_30_Tja1041_GetSizeOfChannelUsedOfPCConfig()
#define CanTrcv_30_Tja1041_GetSizeOfDioConfiguration()                CanTrcv_30_Tja1041_GetSizeOfDioConfigurationOfPCConfig()
#define CanTrcv_30_Tja1041_GetSizeOfWakeupByBusUsed()                 CanTrcv_30_Tja1041_GetSizeOfWakeupByBusUsedOfPCConfig()
#define CanTrcv_30_Tja1041_GetSizeOfWakeupSource()                    CanTrcv_30_Tja1041_GetSizeOfWakeupSourceOfPCConfig()
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfWakeupWaitTimeFctList()           CanTrcv_30_Tja1041_GetSizeOfWakeupWaitTimeFctListOfPCConfig()
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_GetSizeOfWuSrcPor()                        CanTrcv_30_Tja1041_GetSizeOfWuSrcPorOfPCConfig()
#define CanTrcv_30_Tja1041_GetSizeOfWuSrcSyserr()                     CanTrcv_30_Tja1041_GetSizeOfWuSrcSyserrOfPCConfig()
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCHasMacros  CanTrcv_30_Tja1041 Has Macros (PRE_COMPILE)
  \brief  These macros can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasChannel()                               (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasIcuChannelOfChannel()                   (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasIcuChannelSetOfChannel()                (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasChannelUsed()                           (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasDioConfiguration()                      (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasPinENOfDioConfiguration()               (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasPinERROfDioConfiguration()              (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasPinSTBOfDioConfiguration()              (TRUE != FALSE)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasPinWAKEOfDioConfiguration()             (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasGeneratorCompatibilityVersion()         (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfChannel()                         (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasSizeOfChannelUsed()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfDioConfiguration()                (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWakeupByBusUsed()                 (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWakeupSource()                    (TRUE != FALSE)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfWakeupWaitTimeFctList()           (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfWuSrcPor()                        (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWuSrcSyserr()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasWakeupByBusUsed()                       (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasWakeupSource()                          (TRUE != FALSE)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasWakeupWaitTimeFctList()                 (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasWuSrcPor()                              (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasWuSrcSyserr()                           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasPCConfig()                              (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasChannelOfPCConfig()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasChannelUsedOfPCConfig()                 (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasDioConfigurationOfPCConfig()            (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasGeneratorCompatibilityVersionOfPCConfig() (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfChannelOfPCConfig()               (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasSizeOfChannelUsedOfPCConfig()           (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfDioConfigurationOfPCConfig()      (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWakeupByBusUsedOfPCConfig()       (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWakeupSourceOfPCConfig()          (TRUE != FALSE)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfWakeupWaitTimeFctListOfPCConfig() (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasSizeOfWuSrcPorOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasSizeOfWuSrcSyserrOfPCConfig()           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1041_HasWakeupByBusUsedOfPCConfig()             (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasWakeupSourceOfPCConfig()                (TRUE != FALSE)
[!IF "$wakePinUsed = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasWakeupWaitTimeFctListOfPCConfig()       (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1041_HasWuSrcPorOfPCConfig()                    (TRUE != FALSE)
#define CanTrcv_30_Tja1041_HasWuSrcSyserrOfPCConfig()                 (TRUE != FALSE)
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
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL FUNCTION MACROS
**********************************************************************************************************************/
  /* PRQA L:Macros_3453 */
/**
  \}
*/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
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


/**********************************************************************************************************************
  GLOBAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1041PCIterableTypes  CanTrcv_30_Tja1041 Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1041_Channel */
typedef uint8_least CanTrcv_30_Tja1041_ChannelIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1041_ChannelUsed */
typedef uint8_least CanTrcv_30_Tja1041_ChannelUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1041_DioConfiguration */
typedef uint8_least CanTrcv_30_Tja1041_DioConfigurationIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1041_WakeupByBusUsed */
typedef uint8_least CanTrcv_30_Tja1041_WakeupByBusUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1041_WakeupSource */
typedef uint8_least CanTrcv_30_Tja1041_WakeupSourceIterType;

[!IF "$wakePinUsed = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1041_WakeupWaitTimeFctList */
typedef uint8_least CanTrcv_30_Tja1041_WakeupWaitTimeFctListIterType;

[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1041_WuSrcPor */
typedef uint8_least CanTrcv_30_Tja1041_WuSrcPorIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1041_WuSrcSyserr */
typedef uint8_least CanTrcv_30_Tja1041_WuSrcSyserrIterType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCValueTypes  CanTrcv_30_Tja1041 Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_IcuChannelOfChannel */
typedef Icu_ChannelType CanTrcv_30_Tja1041_IcuChannelOfChannelType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_IcuChannelSetOfChannel */
typedef boolean CanTrcv_30_Tja1041_IcuChannelSetOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_ChannelUsed */
typedef boolean CanTrcv_30_Tja1041_ChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_GeneratorCompatibilityVersion */
typedef uint32 CanTrcv_30_Tja1041_GeneratorCompatibilityVersionType;

[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfChannel */
typedef uint8 CanTrcv_30_Tja1041_SizeOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfChannelUsed */
typedef uint8 CanTrcv_30_Tja1041_SizeOfChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfDioConfiguration */
typedef uint8 CanTrcv_30_Tja1041_SizeOfDioConfigurationType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfWakeupByBusUsed */
typedef uint8 CanTrcv_30_Tja1041_SizeOfWakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfWakeupSource */
typedef uint8 CanTrcv_30_Tja1041_SizeOfWakeupSourceType;

[!IF "$wakePinUsed = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfWakeupWaitTimeFctList */
typedef uint8 CanTrcv_30_Tja1041_SizeOfWakeupWaitTimeFctListType;

[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfWuSrcPor */
typedef uint8 CanTrcv_30_Tja1041_SizeOfWuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_SizeOfWuSrcSyserr */
typedef uint8 CanTrcv_30_Tja1041_SizeOfWuSrcSyserrType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_WakeupByBusUsed */
typedef boolean CanTrcv_30_Tja1041_WakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_WakeupSource */
[!IF "$hasAnyWakeupSource = 'true'"!][!//
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1041_WakeupSourceType;
[!ELSE!][!//
typedef uint8 CanTrcv_30_Tja1041_WakeupSourceType;
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1041_WuSrcPor */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1041_WuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1041_WuSrcSyserr */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1041_WuSrcSyserrType;

[!ENDIF!][!//
/**
  \}
*/

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1041PCStructTypes  CanTrcv_30_Tja1041 Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used in CanTrcv_30_Tja1041_Channel */
typedef struct sCanTrcv_30_Tja1041_ChannelType
{
  CanTrcv_30_Tja1041_IcuChannelOfChannelType IcuChannelOfChannel;
  CanTrcv_30_Tja1041_IcuChannelSetOfChannelType IcuChannelSetOfChannel;
} CanTrcv_30_Tja1041_ChannelType;

[!ENDIF!][!//
/**   \brief  type used in CanTrcv_30_Tja1041_DioConfiguration */
typedef struct sCanTrcv_30_Tja1041_DioConfigurationType
{
  Dio_ChannelType PinENOfDioConfiguration;
  Dio_ChannelType PinERROfDioConfiguration;
  Dio_ChannelType PinSTBOfDioConfiguration;
[!IF "$wakePinUsed = 'STD_ON'"!][!//
  Dio_ChannelType PinWAKEOfDioConfiguration;
[!ENDIF!][!//
} CanTrcv_30_Tja1041_DioConfigurationType;

/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCRootPointerTypes  CanTrcv_30_Tja1041 Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1041_Channel */
typedef P2CONST(CanTrcv_30_Tja1041_ChannelType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_ChannelPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1041_ChannelUsed */
typedef P2CONST(CanTrcv_30_Tja1041_ChannelUsedType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_ChannelUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1041_DioConfiguration */
typedef P2CONST(CanTrcv_30_Tja1041_DioConfigurationType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_DioConfigurationPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1041_WakeupByBusUsed */
typedef P2CONST(CanTrcv_30_Tja1041_WakeupByBusUsedType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupByBusUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1041_WakeupSource */
typedef P2CONST(CanTrcv_30_Tja1041_WakeupSourceType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupSourcePtrType;

[!IF "$wakePinUsed = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1041_WakeupWaitTimeFctList */
typedef P2CONST(CanTrcv_30_Tja1041WakeupWaitFunctionType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupWaitTimeFctListPtrType;

[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1041_WuSrcPor */
typedef P2CONST(CanTrcv_30_Tja1041_WuSrcPorType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcPorPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1041_WuSrcSyserr */
typedef P2CONST(CanTrcv_30_Tja1041_WuSrcSyserrType, TYPEDEF, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcSyserrPtrType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1041PCRootValueTypes  CanTrcv_30_Tja1041 Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/
/**   \brief  type used in CanTrcv_30_Tja1041_PCConfig */
typedef struct sCanTrcv_30_Tja1041_PCConfigType
{
  uint8 CanTrcv_30_Tja1041_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} CanTrcv_30_Tja1041_PCConfigType;

typedef CanTrcv_30_Tja1041_PCConfigType CanTrcv_30_Tja1041_ConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/
[!IF "$useIcu = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1041_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_ChannelType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_Channel[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1041_ChannelUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_ChannelUsedType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_ChannelUsed[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1041_DioConfiguration
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_DioConfigurationType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_DioConfiguration[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WakeupByBusUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_WakeupByBusUsedType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupByBusUsed[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_WakeupSourceType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ELSE!][!//
#define CANTRCV_30_TJA1041_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_WakeupSourceType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

[!IF "$wakePinUsed = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WakeupWaitTimeFctList
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041WakeupWaitFunctionType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupWaitTimeFctList[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_WuSrcPorType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcPor[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WuSrcSyserr
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1041_WuSrcSyserrType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcSyserr[[!"$channelCount"!]];
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/





[!IF "node:exists(CanTrcvGeneral/CanTrcvUserConfigFile) and string-length(string:trim(node:value(CanTrcvGeneral/CanTrcvUserConfigFile))) > 0"!][!//
#include "[!"string:trim(node:value(CanTrcvGeneral/CanTrcvUserConfigFile))"!]"
[!ENDIF!][!//
#endif /* CANTRCV_30_TJA1041_CFG_H */
[!ENDSELECT!][!//
