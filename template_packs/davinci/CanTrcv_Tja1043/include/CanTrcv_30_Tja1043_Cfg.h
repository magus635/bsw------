[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1043_WAKEUP_BY_POLLING'"!][!//
[!IF "CanTrcvGeneral/CanTrcvWakeUpSupport = 'CANTRCV_WAKEUP_NOT_SUPPORTED'"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1043_WAKEUP_NOT_SUPPORTED'"!][!//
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
[!VAR "setOpModeWaitTimeSupport" = "'STD_OFF'"!][!//
[!VAR "timerType" = "string(CanTrcvGeneral/CanTrcvTimerType)"!][!//
[!IF "string-length($timerType) > 0 and $timerType != 'None'"!][!//
[!VAR "setOpModeWaitTimeSupport" = "'STD_ON'"!][!//
[!ENDIF!][!//
[!VAR "waitTime" = "num:i(0)"!][!//
[!IF "string-length(string(CanTrcvGeneral/CanTrcvWaitTime)) > 0"!][!//
[!VAR "waitTime" = "num:i(CanTrcvGeneral/CanTrcvWaitTime)"!][!//
[!ENDIF!][!//
[!VAR "wakeupByBusUsed" = "'STD_OFF'"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "allVariantZero" = "'true'"!][!//
[!VAR "allVariantOne" = "'true'"!][!//
[!IF "$channelCount = 0"!][!VAR "allVariantZero" = "'false'"!][!VAR "allVariantOne" = "'false'"!][!ENDIF!][!//
[!VAR "sweTimerUsedActive" = "'STD_OFF'"!][!//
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
  [!VAR "chVariant" = "'0'"!][!//
  [!IF "CanTrcvHardwareVariantGroup = 'TLE9252_REFERENCE_GROUP'"!][!//
    [!VAR "chVariant" = "'1'"!][!//
  [!ENDIF!][!//
  [!IF "$chVariant != '0'"!][!VAR "allVariantZero" = "'false'"!][!ENDIF!][!//
  [!IF "$chVariant != '1'"!][!VAR "allVariantOne" = "'false'"!][!ENDIF!][!//
  [!IF "node:exists(CanTrcvSweTimerUsed) and $chVariant = '0'"!][!//
    [!VAR "sweTimerUsedActive" = "'STD_ON'"!][!//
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
 *              File: CanTrcv_30_Tja1043_Cfg.h
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(CANTRCV_30_TJA1043_CFG_H)
#define CANTRCV_30_TJA1043_CFG_H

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
#define DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MAJOR_VERSION 0x03u
#define DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MINOR_VERSION 0x04u
#define DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_PATCH_VERSION 0x01u

#define CANTRCV_30_TJA1043_GENTOOL_CFG5_BASE_COMP_VERSION 0x0105u
#define CANTRCV_30_TJA1043_GENTOOL_CFG5_HW_COMP_VERSION   0x0105u


/**********************************************************************************************************************
  SWITCHES (BASE)
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_MAX_CHANNEL                       [!"$channelCount"!]u
#define CANTRCV_30_TJA1043_GENERAL_WAKE_UP_SUPPORT           [!"$wakeupSupport"!]
#define CANTRCV_30_TJA1043_WAKEUP_BY_BUS_USED                [!"$wakeupByBusUsed"!]
#define CANTRCV_30_TJA1043_GET_VERSION_INFO                  [!"$getVersionInfo"!]
#define CANTRCV_30_TJA1043_DEV_ERROR_DETECT                  [!"$devErrorDetect"!]
#define CANTRCV_30_TJA1043_DEV_ERROR_REPORT                  [!"$devErrorReport"!]
#define CANTRCV_30_TJA1043_ECUC_SAFE_BSW_CHECKS              [!"$safeBswChecks"!]
#define CANTRCV_30_TJA1043_PROD_ERROR_DETECT                 [!"$prodErrorDetect"!]
#define CANTRCV_30_TJA1043_INSTANCE_ID                       [!"$instanceId"!]
#define CANTRCV_30_TJA1043_HW_PN_SUPPORT                     STD_OFF
#define CANTRCV_30_TJA1043_BUS_ERR_FLAG                      STD_OFF
#define CANTRCV_30_TJA1043_VERIFY_DATA                       STD_ON
#define CANTRCV_30_TJA1043_SPI_ACCESS_SYNCHRONOUS            STD_OFF
#define CANTRCV_30_TJA1043_USE_ICU                           [!"$useIcu"!]
#define CANTRCV_30_TJA1043_USE_EXTENDED_WU_SRC               [!"$useExtendedWuSrc"!]
#define CANTRCV_30_TJA1043_SET_OP_MODE_WAIT_TIME_SUPPORT     [!"$setOpModeWaitTimeSupport"!]
[!IF "$setOpModeWaitTimeSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SET_OP_MODE_ANY_WAIT_TIME_USEC    [!"$waitTime"!]u
[!ENDIF!][!//


[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
#define CanTrcv_30_Tja1043_[!"node:name(.)"!] [!"num:i(CanTrcvChannelId)"!]u
[!ENDLOOP!][!//


[!IF "$dummyKind = 'None'"!][!//
#ifndef CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT STD_OFF /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSEIF "$dummyKind = 'VoidCast'"!][!//
#ifndef CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1043_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1043_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define CANTRCV_30_TJA1043_ATOMIC_BIT_ACCESS_IN_BITFIELD [!"$atomicBitAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef CANTRCV_30_TJA1043_ATOMIC_VARIABLE_ACCESS
#define CANTRCV_30_TJA1043_ATOMIC_VARIABLE_ACCESS [!"$atomicVarAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef CANTRCV_30_TJA1043_PROCESSOR_TONGXIN_THA6206
#define CANTRCV_30_TJA1043_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef CANTRCV_30_TJA1043_COMP_LLVMHIGHTEC
#define CANTRCV_30_TJA1043_COMP_LLVMHIGHTEC
#endif
#ifndef CANTRCV_30_TJA1043_GEN_GENERATOR_MSR
#define CANTRCV_30_TJA1043_GEN_GENERATOR_MSR
#endif
[!IF "$bitOrder = 'MSB_to_LSB'"!][!//
#ifndef CANTRCV_30_TJA1043_CPUTYPE_BITORDER_MSB2LSB
#define CANTRCV_30_TJA1043_CPUTYPE_BITORDER_MSB2LSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1043_CPUTYPE_BITORDER_LSB2MSB
#define CANTRCV_30_TJA1043_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_PRECOMPILE
#define CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_LINKTIME
#define CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef CANTRCV_30_TJA1043_CONFIGURATION_VARIANT
#define CANTRCV_30_TJA1043_CONFIGURATION_VARIANT CANTRCV_30_TJA1043_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef CANTRCV_30_TJA1043_POSTBUILD_VARIANT_SUPPORT
#define CANTRCV_30_TJA1043_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif


/**********************************************************************************************************************
  SWITCHES (HW SPECIFIC)
**********************************************************************************************************************/

[!IF "$allVariantZero = 'true'"!][!//
#define CANTRCV_30_TJA1043_HW_REFERENCE_GROUP_TJA1043
[!ENDIF!][!//
[!IF "$allVariantOne = 'true'"!][!//
#define CANTRCV_30_TJA1043_HW_REFERENCE_GROUP_TLE9252
[!ENDIF!][!//


/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1043PCDataSwitches  CanTrcv_30_Tja1043 Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_CHANNEL                                    STD_ON
#define CANTRCV_30_TJA1043_ICUCHANNELOFCHANNEL                        STD_ON
#define CANTRCV_30_TJA1043_ICUCHANNELSETOFCHANNEL                     STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1043_CHANNEL                                    STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_Channel' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define CANTRCV_30_TJA1043_ICUCHANNELOFCHANNEL                        STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_Channel.IcuChannel' Reason: 'No "ICU" is configured.' */
#define CANTRCV_30_TJA1043_ICUCHANNELSETOFCHANNEL                     STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_Channel.IcuChannelSet' Reason: 'No "ICU" is configured.' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_CHANNELUSED                                STD_ON
#define CANTRCV_30_TJA1043_DIOCONFIGURATION                           STD_ON
#define CANTRCV_30_TJA1043_PINENOFDIOCONFIGURATION                    STD_ON
#define CANTRCV_30_TJA1043_PINERROFDIOCONFIGURATION                   STD_ON
#define CANTRCV_30_TJA1043_PINRXDOFDIOCONFIGURATION                   STD_ON
#define CANTRCV_30_TJA1043_PINSTBOFDIOCONFIGURATION                   STD_ON
#define CANTRCV_30_TJA1043_FINALMAGICNUMBER                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1043_GENERATORCOMPATIBILITYVERSION              STD_ON
#define CANTRCV_30_TJA1043_HW_VARIANTGROUP                            STD_ON
#define CANTRCV_30_TJA1043_INITDATAHASHCODE                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFCHANNEL                              STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_SIZEOFCHANNELUSED                          STD_ON
#define CANTRCV_30_TJA1043_SIZEOFDIOCONFIGURATION                     STD_ON
#define CANTRCV_30_TJA1043_SIZEOFHW_VARIANTGROUP                      STD_ON
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFSWETIMERUSED                         STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_SIZEOFWAKEUPBYBUSUSED                      STD_ON
#define CANTRCV_30_TJA1043_SIZEOFWAKEUPSOURCE                         STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFWUSRCPOR                             STD_ON
#define CANTRCV_30_TJA1043_SIZEOFWUSRCSYSERR                          STD_ON
[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SWETIMERUSED                               STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1043_SWETIMERUSED                               STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_SweTimerUsed' Reason: 'No "SWE Timer" is configured or Hardware Variant Group is set to Tle9252.' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_WAKEUPBYBUSUSED                            STD_ON
#define CANTRCV_30_TJA1043_WAKEUPSOURCE                               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_WUSRCPOR                                   STD_ON
#define CANTRCV_30_TJA1043_WUSRCSYSERR                                STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1043_WUSRCPOR                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_WuSrcPor' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define CANTRCV_30_TJA1043_WUSRCSYSERR                                STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_WuSrcSyserr' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_PCCONFIG                                   STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_CHANNELOFPCCONFIG                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_CHANNELUSEDOFPCCONFIG                      STD_ON
#define CANTRCV_30_TJA1043_DIOCONFIGURATIONOFPCCONFIG                 STD_ON
#define CANTRCV_30_TJA1043_FINALMAGICNUMBEROFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1043_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG    STD_ON
#define CANTRCV_30_TJA1043_HW_VARIANTGROUPOFPCCONFIG                  STD_ON
#define CANTRCV_30_TJA1043_INITDATAHASHCODEOFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFCHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_SIZEOFCHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TJA1043_SIZEOFDIOCONFIGURATIONOFPCCONFIG           STD_ON
#define CANTRCV_30_TJA1043_SIZEOFHW_VARIANTGROUPOFPCCONFIG            STD_ON
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFSWETIMERUSEDOFPCCONFIG               STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_SIZEOFWAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1043_SIZEOFWAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SIZEOFWUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1043_SIZEOFWUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_SWETIMERUSEDOFPCCONFIG                     STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_WAKEUPBYBUSUSEDOFPCCONFIG                  STD_ON
#define CANTRCV_30_TJA1043_WAKEUPSOURCEOFPCCONFIG                     STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_WUSRCPOROFPCCONFIG                         STD_ON
#define CANTRCV_30_TJA1043_WUSRCSYSERROFPCCONFIG                      STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCIsReducedToDefineDefines  CanTrcv_30_Tja1043 Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_ICUCHANNELOFCHANNEL                  STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_ICUCHANNELSETOFCHANNEL               STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_ISDEF_CHANNELUSED                          STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_PINENOFDIOCONFIGURATION              STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_PINERROFDIOCONFIGURATION             STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_PINRXDOFDIOCONFIGURATION             STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_PINSTBOFDIOCONFIGURATION             STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_HW_VARIANTGROUP                      STD_OFF
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_SWETIMERUSED                         STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_ISDEF_WAKEUPBYBUSUSED                      STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_WAKEUPSOURCE                         STD_OFF
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_WUSRCPOR                             STD_OFF
#define CANTRCV_30_TJA1043_ISDEF_WUSRCSYSERR                          STD_OFF
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_CHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_ISDEF_CHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TJA1043_ISDEF_DIOCONFIGURATIONOFPCCONFIG           STD_ON
#define CANTRCV_30_TJA1043_ISDEF_HW_VARIANTGROUPOFPCCONFIG            STD_ON
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_SWETIMERUSEDOFPCCONFIG               STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_ISDEF_WAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1043_ISDEF_WAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_ISDEF_WUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1043_ISDEF_WUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCEqualsAlwaysToDefines  CanTrcv_30_Tja1043 Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_ICUCHANNELOFCHANNEL
#define CANTRCV_30_TJA1043_EQ2_ICUCHANNELSETOFCHANNEL
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_EQ2_CHANNELUSED
#define CANTRCV_30_TJA1043_EQ2_PINENOFDIOCONFIGURATION
#define CANTRCV_30_TJA1043_EQ2_PINERROFDIOCONFIGURATION
#define CANTRCV_30_TJA1043_EQ2_PINRXDOFDIOCONFIGURATION
#define CANTRCV_30_TJA1043_EQ2_PINSTBOFDIOCONFIGURATION
#define CANTRCV_30_TJA1043_EQ2_HW_VARIANTGROUP
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_SWETIMERUSED
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_EQ2_WAKEUPBYBUSUSED
#define CANTRCV_30_TJA1043_EQ2_WAKEUPSOURCE
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_WUSRCPOR
#define CANTRCV_30_TJA1043_EQ2_WUSRCSYSERR
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_CHANNELOFPCCONFIG                      CanTrcv_30_Tja1043_Channel
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_EQ2_CHANNELUSEDOFPCCONFIG                  CanTrcv_30_Tja1043_ChannelUsed
#define CANTRCV_30_TJA1043_EQ2_DIOCONFIGURATIONOFPCCONFIG             CanTrcv_30_Tja1043_DioConfiguration
#define CANTRCV_30_TJA1043_EQ2_HW_VARIANTGROUPOFPCCONFIG              CanTrcv_30_Tja1043_Hw_VariantGroup
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_SWETIMERUSEDOFPCCONFIG                 CanTrcv_30_Tja1043_SweTimerUsed
[!ENDIF!][!//
#define CANTRCV_30_TJA1043_EQ2_WAKEUPBYBUSUSEDOFPCCONFIG              CanTrcv_30_Tja1043_WakeupByBusUsed
#define CANTRCV_30_TJA1043_EQ2_WAKEUPSOURCEOFPCCONFIG                 CanTrcv_30_Tja1043_WakeupSource
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1043_EQ2_WUSRCPOROFPCCONFIG                     CanTrcv_30_Tja1043_WuSrcPor
#define CANTRCV_30_TJA1043_EQ2_WUSRCSYSERROFPCCONFIG                  CanTrcv_30_Tja1043_WuSrcSyserr
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCSymbolicInitializationPointers  CanTrcv_30_Tja1043 Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/
#define CanTrcv_30_Tja1043_Config_Ptr                                 NULL_PTR  /**< symbolic identifier which shall be used to initialize 'CanTrcv_30_Tja1043' */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCInitializationSymbols  CanTrcv_30_Tja1043 Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/
#define CanTrcv_30_Tja1043_Config                                     NULL_PTR  /**< symbolic identifier which could be used to initialize 'CanTrcv_30_Tja1043 */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCGeneral  CanTrcv_30_Tja1043 General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/
#define CANTRCV_30_TJA1043_CHECK_INIT_POINTER                         STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define CANTRCV_30_TJA1043_FINAL_MAGIC_NUMBER                         0x461Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of CanTrcv_30_Tja1043 */
#define CANTRCV_30_TJA1043_INDIVIDUAL_POSTBUILD                       STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'CanTrcv_30_Tja1043' is not configured to be postbuild capable. */
#define CANTRCV_30_TJA1043_INIT_DATA                                  CANTRCV_30_TJA1043_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define CANTRCV_30_TJA1043_INIT_DATA_HASH_CODE                        -1811356774  /**< the precompile constant to validate the initialization structure at initialization time of CanTrcv_30_Tja1043 with a hashcode. The seed value is '0x461Eu' */
#define CANTRCV_30_TJA1043_USE_ECUM_BSW_ERROR_HOOK                    STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define CANTRCV_30_TJA1043_USE_INIT_POINTER                           STD_OFF  /**< STD_ON if the init pointer CanTrcv_30_Tja1043 shall be used. */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1043LTDataSwitches  CanTrcv_30_Tja1043 Data Switches  (LINK)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1043_LTCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_LTConfig' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1043PBDataSwitches  CanTrcv_30_Tja1043 Data Switches  (POST_BUILD)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1043_PBCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_PBConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1043_LTCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_PBConfig.LTConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1043_PCCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1043_PBConfig.PCConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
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
  \defgroup  CanTrcv_30_Tja1043PCGetConstantDuplicatedRootDataMacros  CanTrcv_30_Tja1043 Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetChannelOfPCConfig()                     CanTrcv_30_Tja1043_Channel  /**< the pointer to CanTrcv_30_Tja1043_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetChannelUsedOfPCConfig()                 CanTrcv_30_Tja1043_ChannelUsed  /**< the pointer to CanTrcv_30_Tja1043_ChannelUsed */
#define CanTrcv_30_Tja1043_GetDioConfigurationOfPCConfig()            CanTrcv_30_Tja1043_DioConfiguration  /**< the pointer to CanTrcv_30_Tja1043_DioConfiguration */
#define CanTrcv_30_Tja1043_GetGeneratorCompatibilityVersionOfPCConfig() 0x01050105u
#define CanTrcv_30_Tja1043_GetHw_VariantGroupOfPCConfig()             CanTrcv_30_Tja1043_Hw_VariantGroup  /**< the pointer to CanTrcv_30_Tja1043_Hw_VariantGroup */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfChannelOfPCConfig()               [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetSizeOfChannelUsedOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_ChannelUsed */
#define CanTrcv_30_Tja1043_GetSizeOfDioConfigurationOfPCConfig()      [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_DioConfiguration */
#define CanTrcv_30_Tja1043_GetSizeOfHw_VariantGroupOfPCConfig()       [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_Hw_VariantGroup */
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfSweTimerUsedOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_SweTimerUsed */
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetSizeOfWakeupByBusUsedOfPCConfig()       [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_WakeupByBusUsed */
#define CanTrcv_30_Tja1043_GetSizeOfWakeupSourceOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfWuSrcPorOfPCConfig()              [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_WuSrcPor */
#define CanTrcv_30_Tja1043_GetSizeOfWuSrcSyserrOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1043_WuSrcSyserr */
[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSweTimerUsedOfPCConfig()                CanTrcv_30_Tja1043_SweTimerUsed  /**< the pointer to CanTrcv_30_Tja1043_SweTimerUsed */
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetWakeupByBusUsedOfPCConfig()             CanTrcv_30_Tja1043_WakeupByBusUsed  /**< the pointer to CanTrcv_30_Tja1043_WakeupByBusUsed */
#define CanTrcv_30_Tja1043_GetWakeupSourceOfPCConfig()                CanTrcv_30_Tja1043_WakeupSource  /**< the pointer to CanTrcv_30_Tja1043_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetWuSrcPorOfPCConfig()                    CanTrcv_30_Tja1043_WuSrcPor  /**< the pointer to CanTrcv_30_Tja1043_WuSrcPor */
#define CanTrcv_30_Tja1043_GetWuSrcSyserrOfPCConfig()                 CanTrcv_30_Tja1043_WuSrcSyserr  /**< the pointer to CanTrcv_30_Tja1043_WuSrcSyserr */
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCGetDataMacros  CanTrcv_30_Tja1043 Get Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read CONST and VAR data.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetIcuChannelOfChannel(Index)              ((Icu_ChannelType)CanTrcv_30_Tja1043_GetChannelOfPCConfig()[(Index)].IcuChannelOfChannel)
#define CanTrcv_30_Tja1043_IsIcuChannelSetOfChannel(Index)            ((CanTrcv_30_Tja1043_GetChannelOfPCConfig()[(Index)].IcuChannelSetOfChannel) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_IsChannelUsed(Index)                       ((CanTrcv_30_Tja1043_GetChannelUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tja1043_GetPinENOfDioConfiguration(Index)          (CanTrcv_30_Tja1043_GetDioConfigurationOfPCConfig()[(Index)].PinENOfDioConfiguration)
#define CanTrcv_30_Tja1043_GetPinERROfDioConfiguration(Index)         (CanTrcv_30_Tja1043_GetDioConfigurationOfPCConfig()[(Index)].PinERROfDioConfiguration)
#define CanTrcv_30_Tja1043_GetPinRXDOfDioConfiguration(Index)         (CanTrcv_30_Tja1043_GetDioConfigurationOfPCConfig()[(Index)].PinRXDOfDioConfiguration)
#define CanTrcv_30_Tja1043_GetPinSTBOfDioConfiguration(Index)         (CanTrcv_30_Tja1043_GetDioConfigurationOfPCConfig()[(Index)].PinSTBOfDioConfiguration)
#define CanTrcv_30_Tja1043_GetHw_VariantGroup(Index)                  (CanTrcv_30_Tja1043_GetHw_VariantGroupOfPCConfig()[(Index)])
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_IsSweTimerUsed(Index)                      ((CanTrcv_30_Tja1043_GetSweTimerUsedOfPCConfig()[(Index)]) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_IsWakeupByBusUsed(Index)                   ((CanTrcv_30_Tja1043_GetWakeupByBusUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tja1043_GetWakeupSource(Index)                     ((EcuM_WakeupSourceType)CanTrcv_30_Tja1043_GetWakeupSourceOfPCConfig()[(Index)])
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetWuSrcPor(Index)                         ((EcuM_WakeupSourceType)CanTrcv_30_Tja1043_GetWuSrcPorOfPCConfig()[(Index)])
#define CanTrcv_30_Tja1043_GetWuSrcSyserr(Index)                      ((EcuM_WakeupSourceType)CanTrcv_30_Tja1043_GetWuSrcSyserrOfPCConfig()[(Index)])
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCGetDeduplicatedDataMacros  CanTrcv_30_Tja1043 Get Deduplicated Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated data elements.
  \{
*/
#define CanTrcv_30_Tja1043_GetGeneratorCompatibilityVersion()         CanTrcv_30_Tja1043_GetGeneratorCompatibilityVersionOfPCConfig()
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfChannel()                         CanTrcv_30_Tja1043_GetSizeOfChannelOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetSizeOfChannelUsed()                     CanTrcv_30_Tja1043_GetSizeOfChannelUsedOfPCConfig()
#define CanTrcv_30_Tja1043_GetSizeOfDioConfiguration()                CanTrcv_30_Tja1043_GetSizeOfDioConfigurationOfPCConfig()
#define CanTrcv_30_Tja1043_GetSizeOfHw_VariantGroup()                 CanTrcv_30_Tja1043_GetSizeOfHw_VariantGroupOfPCConfig()
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfSweTimerUsed()                    CanTrcv_30_Tja1043_GetSizeOfSweTimerUsedOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_GetSizeOfWakeupByBusUsed()                 CanTrcv_30_Tja1043_GetSizeOfWakeupByBusUsedOfPCConfig()
#define CanTrcv_30_Tja1043_GetSizeOfWakeupSource()                    CanTrcv_30_Tja1043_GetSizeOfWakeupSourceOfPCConfig()
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_GetSizeOfWuSrcPor()                        CanTrcv_30_Tja1043_GetSizeOfWuSrcPorOfPCConfig()
#define CanTrcv_30_Tja1043_GetSizeOfWuSrcSyserr()                     CanTrcv_30_Tja1043_GetSizeOfWuSrcSyserrOfPCConfig()
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCHasMacros  CanTrcv_30_Tja1043 Has Macros (PRE_COMPILE)
  \brief  These macros can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasChannel()                               (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasIcuChannelOfChannel()                   (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasIcuChannelSetOfChannel()                (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasChannelUsed()                           (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasDioConfiguration()                      (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasPinENOfDioConfiguration()               (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasPinERROfDioConfiguration()              (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasPinRXDOfDioConfiguration()              (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasPinSTBOfDioConfiguration()              (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasGeneratorCompatibilityVersion()         (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasHw_VariantGroup()                       (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfChannel()                         (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasSizeOfChannelUsed()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfDioConfiguration()                (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfHw_VariantGroup()                 (TRUE != FALSE)
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfSweTimerUsed()                    (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasSizeOfWakeupByBusUsed()                 (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfWakeupSource()                    (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfWuSrcPor()                        (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfWuSrcSyserr()                     (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSweTimerUsed()                          (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasWakeupByBusUsed()                       (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasWakeupSource()                          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasWuSrcPor()                              (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasWuSrcSyserr()                           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasPCConfig()                              (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasChannelOfPCConfig()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasChannelUsedOfPCConfig()                 (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasDioConfigurationOfPCConfig()            (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasGeneratorCompatibilityVersionOfPCConfig() (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasHw_VariantGroupOfPCConfig()             (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfChannelOfPCConfig()               (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasSizeOfChannelUsedOfPCConfig()           (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfDioConfigurationOfPCConfig()      (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfHw_VariantGroupOfPCConfig()       (TRUE != FALSE)
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfSweTimerUsedOfPCConfig()          (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasSizeOfWakeupByBusUsedOfPCConfig()       (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfWakeupSourceOfPCConfig()          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSizeOfWuSrcPorOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasSizeOfWuSrcSyserrOfPCConfig()           (TRUE != FALSE)
[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasSweTimerUsedOfPCConfig()                (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1043_HasWakeupByBusUsedOfPCConfig()             (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasWakeupSourceOfPCConfig()                (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1043_HasWuSrcPorOfPCConfig()                    (TRUE != FALSE)
#define CanTrcv_30_Tja1043_HasWuSrcSyserrOfPCConfig()                 (TRUE != FALSE)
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
  \defgroup  CanTrcv_30_Tja1043PCIterableTypes  CanTrcv_30_Tja1043 Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1043_Channel */
typedef uint8_least CanTrcv_30_Tja1043_ChannelIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1043_ChannelUsed */
typedef uint8_least CanTrcv_30_Tja1043_ChannelUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1043_DioConfiguration */
typedef uint8_least CanTrcv_30_Tja1043_DioConfigurationIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1043_Hw_VariantGroup */
typedef uint8_least CanTrcv_30_Tja1043_Hw_VariantGroupIterType;

[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1043_SweTimerUsed */
typedef uint8_least CanTrcv_30_Tja1043_SweTimerUsedIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1043_WakeupByBusUsed */
typedef uint8_least CanTrcv_30_Tja1043_WakeupByBusUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1043_WakeupSource */
typedef uint8_least CanTrcv_30_Tja1043_WakeupSourceIterType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1043_WuSrcPor */
typedef uint8_least CanTrcv_30_Tja1043_WuSrcPorIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1043_WuSrcSyserr */
typedef uint8_least CanTrcv_30_Tja1043_WuSrcSyserrIterType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCValueTypes  CanTrcv_30_Tja1043 Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_IcuChannelOfChannel */
typedef Icu_ChannelType CanTrcv_30_Tja1043_IcuChannelOfChannelType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_IcuChannelSetOfChannel */
typedef boolean CanTrcv_30_Tja1043_IcuChannelSetOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_ChannelUsed */
typedef boolean CanTrcv_30_Tja1043_ChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_GeneratorCompatibilityVersion */
typedef uint32 CanTrcv_30_Tja1043_GeneratorCompatibilityVersionType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_Hw_VariantGroup */
typedef uint8 CanTrcv_30_Tja1043_Hw_VariantGroupType;

[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfChannel */
typedef uint8 CanTrcv_30_Tja1043_SizeOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfChannelUsed */
typedef uint8 CanTrcv_30_Tja1043_SizeOfChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfDioConfiguration */
typedef uint8 CanTrcv_30_Tja1043_SizeOfDioConfigurationType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfHw_VariantGroup */
typedef uint8 CanTrcv_30_Tja1043_SizeOfHw_VariantGroupType;

[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfSweTimerUsed */
typedef uint8 CanTrcv_30_Tja1043_SizeOfSweTimerUsedType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfWakeupByBusUsed */
typedef uint8 CanTrcv_30_Tja1043_SizeOfWakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfWakeupSource */
typedef uint8 CanTrcv_30_Tja1043_SizeOfWakeupSourceType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfWuSrcPor */
typedef uint8 CanTrcv_30_Tja1043_SizeOfWuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_SizeOfWuSrcSyserr */
typedef uint8 CanTrcv_30_Tja1043_SizeOfWuSrcSyserrType;

[!ENDIF!][!//
[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_SweTimerUsed */
typedef boolean CanTrcv_30_Tja1043_SweTimerUsedType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_WakeupByBusUsed */
typedef boolean CanTrcv_30_Tja1043_WakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_WakeupSource */
[!IF "$hasAnyWakeupSource = 'true'"!][!//
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1043_WakeupSourceType;
[!ELSE!][!//
typedef uint8 CanTrcv_30_Tja1043_WakeupSourceType;
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1043_WuSrcPor */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1043_WuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1043_WuSrcSyserr */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1043_WuSrcSyserrType;

[!ENDIF!][!//
/**
  \}
*/

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1043PCStructTypes  CanTrcv_30_Tja1043 Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used in CanTrcv_30_Tja1043_Channel */
typedef struct sCanTrcv_30_Tja1043_ChannelType
{
  CanTrcv_30_Tja1043_IcuChannelOfChannelType IcuChannelOfChannel;
  CanTrcv_30_Tja1043_IcuChannelSetOfChannelType IcuChannelSetOfChannel;
} CanTrcv_30_Tja1043_ChannelType;

[!ENDIF!][!//
/**   \brief  type used in CanTrcv_30_Tja1043_DioConfiguration */
typedef struct sCanTrcv_30_Tja1043_DioConfigurationType
{
  Dio_ChannelType PinENOfDioConfiguration;
  Dio_ChannelType PinERROfDioConfiguration;
  Dio_ChannelType PinRXDOfDioConfiguration;
  Dio_ChannelType PinSTBOfDioConfiguration;
} CanTrcv_30_Tja1043_DioConfigurationType;

/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCRootPointerTypes  CanTrcv_30_Tja1043 Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1043_Channel */
typedef P2CONST(CanTrcv_30_Tja1043_ChannelType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_ChannelPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1043_ChannelUsed */
typedef P2CONST(CanTrcv_30_Tja1043_ChannelUsedType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_ChannelUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1043_DioConfiguration */
typedef P2CONST(CanTrcv_30_Tja1043_DioConfigurationType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_DioConfigurationPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1043_Hw_VariantGroup */
typedef P2CONST(CanTrcv_30_Tja1043_Hw_VariantGroupType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_Hw_VariantGroupPtrType;

[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1043_SweTimerUsed */
typedef P2CONST(CanTrcv_30_Tja1043_SweTimerUsedType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_SweTimerUsedPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1043_WakeupByBusUsed */
typedef P2CONST(CanTrcv_30_Tja1043_WakeupByBusUsedType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupByBusUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1043_WakeupSource */
typedef P2CONST(CanTrcv_30_Tja1043_WakeupSourceType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupSourcePtrType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1043_WuSrcPor */
typedef P2CONST(CanTrcv_30_Tja1043_WuSrcPorType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcPorPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1043_WuSrcSyserr */
typedef P2CONST(CanTrcv_30_Tja1043_WuSrcSyserrType, TYPEDEF, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcSyserrPtrType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1043PCRootValueTypes  CanTrcv_30_Tja1043 Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/
/**   \brief  type used in CanTrcv_30_Tja1043_PCConfig */
typedef struct sCanTrcv_30_Tja1043_PCConfigType
{
  uint8 CanTrcv_30_Tja1043_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} CanTrcv_30_Tja1043_PCConfigType;

typedef CanTrcv_30_Tja1043_PCConfigType CanTrcv_30_Tja1043_ConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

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
  CanTrcv_30_Tja1043_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_ChannelType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_Channel[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1043_ChannelUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_ChannelUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_ChannelUsed[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1043_DioConfiguration
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_DioConfigurationType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_DioConfiguration[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1043_Hw_VariantGroup
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_Hw_VariantGroupType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_Hw_VariantGroup[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$sweTimerUsedActive = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1043_SweTimerUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_SweTimerUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_SweTimerUsed[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WakeupByBusUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_WakeupByBusUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupByBusUsed[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_WakeupSourceType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ELSE!][!//
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_WakeupSourceType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_WuSrcPorType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcPor[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WuSrcSyserr
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1043_WuSrcSyserrType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcSyserr[[!"$channelCount"!]];
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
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
#endif /* CANTRCV_30_TJA1043_CFG_H */
[!ENDSELECT!][!//
