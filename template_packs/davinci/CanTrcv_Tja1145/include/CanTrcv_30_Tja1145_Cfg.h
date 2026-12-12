[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1145_WAKEUP_BY_POLLING'"!][!//
[!IF "CanTrcvGeneral/CanTrcvWakeUpSupport = 'CANTRCV_WAKEUP_NOT_SUPPORTED'"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TJA1145_WAKEUP_NOT_SUPPORTED'"!][!//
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
[!VAR "hwPnSupport" = "'STD_OFF'"!][!//
[!VAR "fdTolerance" = "'STD_OFF'"!][!//
[!VAR "busErrFlag" = "'STD_OFF'"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "allChSync" = "'true'"!][!//
[!IF "$channelCount = 0"!][!VAR "allChSync" = "'false'"!][!ENDIF!][!//
[!LOOP "CanTrcvConfigSet/CanTrcvChannel/*"!][!//
  [!IF "CanTrcvWakeupByBusUsed = 'true'"!][!//
    [!VAR "wakeupByBusUsed" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "CanTrcvHwPnSupport != 'false'"!][!//
    [!VAR "hwPnSupport" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "CanTrcvFdTolerance = 'true'"!][!//
    [!VAR "fdTolerance" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "node:exists(CanTrcvPartialNetwork) and CanTrcvPartialNetwork/CanTrcvBusErrFlag = 'true'"!][!//
    [!VAR "busErrFlag" = "'STD_ON'"!][!//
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
  [!VAR "chSync" = "'false'"!][!//
  [!IF "node:exists(CanTrcvAccess/CanTrcvSpiSequence)"!][!//
    [!IF "CanTrcvAccess/CanTrcvSpiSequence/CanTrcvSpiAccessSynchronous = 'true'"!][!//
      [!VAR "chSync" = "'true'"!][!//
    [!ENDIF!][!//
    [!VAR "seqAccCount" = "num:i(count(CanTrcvAccess/CanTrcvSpiSequence/CanTrcvSpiSequenceAccess/*))"!][!//
    [!IF "$seqAccCount > 0"!][!//
      [!VAR "anySeqAsync" = "'false'"!][!//
      [!LOOP "CanTrcvAccess/CanTrcvSpiSequence/CanTrcvSpiSequenceAccess/*"!][!//
        [!IF "CanTrcvSpiAccessSynchronous != 'true'"!][!//
          [!VAR "anySeqAsync" = "'true'"!][!//
        [!ENDIF!][!//
      [!ENDLOOP!][!//
      [!IF "$anySeqAsync = 'true'"!][!//
        [!VAR "chSync" = "'false'"!][!//
      [!ELSE!][!//
        [!VAR "chSync" = "'true'"!][!//
      [!ENDIF!][!//
    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "$chSync != 'true'"!][!//
    [!VAR "allChSync" = "'false'"!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
[!VAR "spiAccessSync" = "'STD_OFF'"!][!//
[!IF "$allChSync = 'true'"!][!VAR "spiAccessSync" = "'STD_ON'"!][!ENDIF!][!//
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
 *              File: CanTrcv_30_Tja1145_Cfg.h
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(CANTRCV_30_TJA1145_CFG_H)
#define CANTRCV_30_TJA1145_CFG_H

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
/* SREQ00010148 */
# include "ComStack_Types.h"
# include "Can_GeneralTypes.h"


#include "Spi.h"
#include "CanIf.h"
#include "EcuM_Cbk.h"
[!IF "$useIcu = 'STD_ON'"!]#include "Icu.h"
[!ENDIF!][!//
[!IF "$prodErrorDetect = 'STD_ON'"!]#include "Dem.h"
[!ENDIF!][!//



/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#define DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MAJOR_VERSION 0x03u
#define DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MINOR_VERSION 0x04u
#define DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_PATCH_VERSION 0x00u

#define CANTRCV_30_TJA1145_GENTOOL_CFG5_BASE_COMP_VERSION 0x0105u
#define CANTRCV_30_TJA1145_GENTOOL_CFG5_HW_COMP_VERSION   0x0105u


/**********************************************************************************************************************
  SWITCHES (BASE)
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_MAX_CHANNEL                       [!"$channelCount"!]u
#define CANTRCV_30_TJA1145_GENERAL_WAKE_UP_SUPPORT           [!"$wakeupSupport"!]
#define CANTRCV_30_TJA1145_WAKEUP_BY_BUS_USED                [!"$wakeupByBusUsed"!]
#define CANTRCV_30_TJA1145_GET_VERSION_INFO                  [!"$getVersionInfo"!]
#define CANTRCV_30_TJA1145_DEV_ERROR_DETECT                  [!"$devErrorDetect"!]
#define CANTRCV_30_TJA1145_DEV_ERROR_REPORT                  [!"$devErrorReport"!]
#define CANTRCV_30_TJA1145_ECUC_SAFE_BSW_CHECKS              [!"$safeBswChecks"!]
#define CANTRCV_30_TJA1145_PROD_ERROR_DETECT                 [!"$prodErrorDetect"!]
#define CANTRCV_30_TJA1145_INSTANCE_ID                       [!"$instanceId"!]
#define CANTRCV_30_TJA1145_HW_PN_SUPPORT                     [!"$hwPnSupport"!]
#define CANTRCV_30_TJA1145_BUS_ERR_FLAG                      [!"$busErrFlag"!]
#define CANTRCV_30_TJA1145_VERIFY_DATA                       STD_ON
#define CANTRCV_30_TJA1145_SPI_ACCESS_SYNCHRONOUS            [!"$spiAccessSync"!]
#define CANTRCV_30_TJA1145_USE_ICU                           [!"$useIcu"!]
#define CANTRCV_30_TJA1145_USE_EXTENDED_WU_SRC               [!"$useExtendedWuSrc"!]
#define CANTRCV_30_TJA1145_SET_OP_MODE_WAIT_TIME_SUPPORT     [!"$setOpModeWaitTimeSupport"!]
[!IF "$setOpModeWaitTimeSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SET_OP_MODE_ANY_WAIT_TIME_USEC    [!"$waitTime"!]u
[!ENDIF!][!//


[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
#define CanTrcv_30_Tja1145_[!"node:name(.)"!] [!"num:i(CanTrcvChannelId)"!]u
[!ENDLOOP!][!//


[!IF "$dummyKind = 'None'"!][!//
#ifndef CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT STD_OFF /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSEIF "$dummyKind = 'VoidCast'"!][!//
#ifndef CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TJA1145_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1145_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define CANTRCV_30_TJA1145_ATOMIC_BIT_ACCESS_IN_BITFIELD [!"$atomicBitAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef CANTRCV_30_TJA1145_ATOMIC_VARIABLE_ACCESS
#define CANTRCV_30_TJA1145_ATOMIC_VARIABLE_ACCESS [!"$atomicVarAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef CANTRCV_30_TJA1145_PROCESSOR_TONGXIN_THA6206
#define CANTRCV_30_TJA1145_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef CANTRCV_30_TJA1145_COMP_LLVMHIGHTEC
#define CANTRCV_30_TJA1145_COMP_LLVMHIGHTEC
#endif
#ifndef CANTRCV_30_TJA1145_GEN_GENERATOR_MSR
#define CANTRCV_30_TJA1145_GEN_GENERATOR_MSR
#endif
[!IF "$bitOrder = 'MSB_to_LSB'"!][!//
#ifndef CANTRCV_30_TJA1145_CPUTYPE_BITORDER_MSB2LSB
#define CANTRCV_30_TJA1145_CPUTYPE_BITORDER_MSB2LSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TJA1145_CPUTYPE_BITORDER_LSB2MSB
#define CANTRCV_30_TJA1145_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_PRECOMPILE
#define CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_LINKTIME
#define CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef CANTRCV_30_TJA1145_CONFIGURATION_VARIANT
#define CANTRCV_30_TJA1145_CONFIGURATION_VARIANT CANTRCV_30_TJA1145_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef CANTRCV_30_TJA1145_POSTBUILD_VARIANT_SUPPORT
#define CANTRCV_30_TJA1145_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif


/**********************************************************************************************************************
  SWITCHES (HW SPECIFIC)
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_FD_TOLERANCE           [!"$fdTolerance"!]

[!IF "$spiAccessSync = 'STD_OFF'"!][!//
/* -----------------------------------------------------------------------------
    &&&~ SPI Indications (declarations)
 ----------------------------------------------------------------------------- */

#define CANTRCV_30_TJA1145_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"

[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationN_[!"node:name(.)"!](void);
FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationM_[!"node:name(.)"!](void);
FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationL_[!"node:name(.)"!](void);

[!ENDLOOP!][!//
#define CANTRCV_30_TJA1145_STOP_SEC_CODE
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
  \defgroup  CanTrcv_30_Tja1145PCDataSwitches  CanTrcv_30_Tja1145 Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_CHANNEL                                    STD_ON
#define CANTRCV_30_TJA1145_ICUCHANNELOFCHANNEL                        STD_ON
#define CANTRCV_30_TJA1145_ICUCHANNELSETOFCHANNEL                     STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1145_CHANNEL                                    STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_Channel' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define CANTRCV_30_TJA1145_ICUCHANNELOFCHANNEL                        STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_Channel.IcuChannel' Reason: 'No "ICU" is configured.' */
#define CANTRCV_30_TJA1145_ICUCHANNELSETOFCHANNEL                     STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_Channel.IcuChannelSet' Reason: 'No "ICU" is configured.' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_CHANNELUSED                                STD_ON
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_FDTOLERANCEENABLED                         STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1145_FDTOLERANCEENABLED                         STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_FdToleranceEnabled' Reason: '"Fd Tolerance" is deactivated.' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_FINALMAGICNUMBER                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1145_GENERATORCOMPATIBILITYVERSION              STD_ON
#define CANTRCV_30_TJA1145_INITDATAHASHCODE                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1145_PNCFG                                      STD_ON
#define CANTRCV_30_TJA1145_BAUDRATEOFPNCFG                            STD_ON
#define CANTRCV_30_TJA1145_CANID0OFPNCFG                              STD_ON
#define CANTRCV_30_TJA1145_CANID1OFPNCFG                              STD_ON
#define CANTRCV_30_TJA1145_CANID2OFPNCFG                              STD_ON
#define CANTRCV_30_TJA1145_CANID3OFPNCFG                              STD_ON
#define CANTRCV_30_TJA1145_CANIDMASK0OFPNCFG                          STD_ON
#define CANTRCV_30_TJA1145_CANIDMASK1OFPNCFG                          STD_ON
#define CANTRCV_30_TJA1145_CANIDMASK2OFPNCFG                          STD_ON
#define CANTRCV_30_TJA1145_CANIDMASK3OFPNCFG                          STD_ON
#define CANTRCV_30_TJA1145_FRAMECONTROLOFPNCFG                        STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_PNENABLED                                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_PNPAYLOADCFG                               STD_ON
#define CANTRCV_30_TJA1145_DATAMASK0OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK1OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK2OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK3OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK4OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK5OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK6OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TJA1145_DATAMASK7OFPNPAYLOADCFG                    STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFCHANNEL                              STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFCHANNELUSED                          STD_ON
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFFDTOLERANCEENABLED                   STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNCFG                                STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNENABLED                            STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNPAYLOADCFG                         STD_ON
#define CANTRCV_30_TJA1145_SIZEOFSPICHANNELCFG                        STD_ON
#define CANTRCV_30_TJA1145_SIZEOFSPISEQUENCECFG                       STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWAKEUPBYBUSUSED                      STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWAKEUPSOURCE                         STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFWUSRCPOR                             STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWUSRCSYSERR                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SPICHANNELCFG                              STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSPICHRWDATA_3OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TJA1145_SPISEQUENCECFG                             STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG      STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG     STD_ON
#define CANTRCV_30_TJA1145_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG     STD_ON
#define CANTRCV_30_TJA1145_WAKEUPBYBUSUSED                            STD_ON
#define CANTRCV_30_TJA1145_WAKEUPSOURCE                               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_WUSRCPOR                                   STD_ON
#define CANTRCV_30_TJA1145_WUSRCSYSERR                                STD_ON
[!ELSE!][!//
#define CANTRCV_30_TJA1145_WUSRCPOR                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_WuSrcPor' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define CANTRCV_30_TJA1145_WUSRCSYSERR                                STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_WuSrcSyserr' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_PCCONFIG                                   STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_CHANNELOFPCCONFIG                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_CHANNELUSEDOFPCCONFIG                      STD_ON
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_FDTOLERANCEENABLEDOFPCCONFIG               STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_FINALMAGICNUMBEROFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1145_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG    STD_ON
#define CANTRCV_30_TJA1145_INITDATAHASHCODEOFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TJA1145_PNCFGOFPCCONFIG                            STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_PNENABLEDOFPCCONFIG                        STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_PNPAYLOADCFGOFPCCONFIG                     STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFCHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFCHANNELUSEDOFPCCONFIG                STD_ON
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFFDTOLERANCEENABLEDOFPCCONFIG         STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNCFGOFPCCONFIG                      STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNENABLEDOFPCCONFIG                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SIZEOFPNPAYLOADCFGOFPCCONFIG               STD_ON
#define CANTRCV_30_TJA1145_SIZEOFSPICHANNELCFGOFPCCONFIG              STD_ON
#define CANTRCV_30_TJA1145_SIZEOFSPISEQUENCECFGOFPCCONFIG             STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_SIZEOFWUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1145_SIZEOFWUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_SPICHANNELCFGOFPCCONFIG                    STD_ON
#define CANTRCV_30_TJA1145_SPISEQUENCECFGOFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1145_WAKEUPBYBUSUSEDOFPCCONFIG                  STD_ON
#define CANTRCV_30_TJA1145_WAKEUPSOURCEOFPCCONFIG                     STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_WUSRCPOROFPCCONFIG                         STD_ON
#define CANTRCV_30_TJA1145_WUSRCSYSERROFPCCONFIG                      STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCIsReducedToDefineDefines  CanTrcv_30_Tja1145 Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_ICUCHANNELOFCHANNEL                  STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_ICUCHANNELSETOFCHANNEL               STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_CHANNELUSED                          STD_OFF
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_FDTOLERANCEENABLED                   STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_BAUDRATEOFPNCFG                      STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANID0OFPNCFG                        STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANID1OFPNCFG                        STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANID2OFPNCFG                        STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANID3OFPNCFG                        STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANIDMASK0OFPNCFG                    STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANIDMASK1OFPNCFG                    STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANIDMASK2OFPNCFG                    STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANIDMASK3OFPNCFG                    STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_FRAMECONTROLOFPNCFG                  STD_OFF
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_PNENABLED                            STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK0OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK1OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK2OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK3OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK4OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK5OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK6OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_DATAMASK7OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSPICHRWDATA_3OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_WAKEUPBYBUSUSED                      STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_WAKEUPSOURCE                         STD_OFF
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_WUSRCPOR                             STD_OFF
#define CANTRCV_30_TJA1145_ISDEF_WUSRCSYSERR                          STD_OFF
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_CHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_CHANNELUSEDOFPCCONFIG                STD_ON
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_FDTOLERANCEENABLEDOFPCCONFIG         STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_PNCFGOFPCCONFIG                      STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_PNENABLEDOFPCCONFIG                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_ISDEF_PNPAYLOADCFGOFPCCONFIG               STD_ON
#define CANTRCV_30_TJA1145_ISDEF_SPICHANNELCFGOFPCCONFIG              STD_ON
#define CANTRCV_30_TJA1145_ISDEF_SPISEQUENCECFGOFPCCONFIG             STD_ON
#define CANTRCV_30_TJA1145_ISDEF_WAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TJA1145_ISDEF_WAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_ISDEF_WUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TJA1145_ISDEF_WUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCEqualsAlwaysToDefines  CanTrcv_30_Tja1145 Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_ICUCHANNELOFCHANNEL
#define CANTRCV_30_TJA1145_EQ2_ICUCHANNELSETOFCHANNEL
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_CHANNELUSED
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_FDTOLERANCEENABLED
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_BAUDRATEOFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANID0OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANID1OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANID2OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANID3OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANIDMASK0OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANIDMASK1OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANIDMASK2OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_CANIDMASK3OFPNCFG
#define CANTRCV_30_TJA1145_EQ2_FRAMECONTROLOFPNCFG
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_PNENABLED
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_DATAMASK0OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK1OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK2OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK3OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK4OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK5OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK6OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_DATAMASK7OFPNPAYLOADCFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSPICHRWDATA_3OFSPICHANNELCFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG
#define CANTRCV_30_TJA1145_EQ2_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG
#define CANTRCV_30_TJA1145_EQ2_WAKEUPBYBUSUSED
#define CANTRCV_30_TJA1145_EQ2_WAKEUPSOURCE
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_WUSRCPOR
#define CANTRCV_30_TJA1145_EQ2_WUSRCSYSERR
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_CHANNELOFPCCONFIG                      CanTrcv_30_Tja1145_Channel
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_CHANNELUSEDOFPCCONFIG                  CanTrcv_30_Tja1145_ChannelUsed
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_FDTOLERANCEENABLEDOFPCCONFIG           CanTrcv_30_Tja1145_FdToleranceEnabled
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_PNCFGOFPCCONFIG                        CanTrcv_30_Tja1145_PnCfg
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_PNENABLEDOFPCCONFIG                    CanTrcv_30_Tja1145_PnEnabled
[!ENDIF!][!//
#define CANTRCV_30_TJA1145_EQ2_PNPAYLOADCFGOFPCCONFIG                 CanTrcv_30_Tja1145_PnPayloadCfg
#define CANTRCV_30_TJA1145_EQ2_SPICHANNELCFGOFPCCONFIG                CanTrcv_30_Tja1145_SpiChannelCfg
#define CANTRCV_30_TJA1145_EQ2_SPISEQUENCECFGOFPCCONFIG               CanTrcv_30_Tja1145_SpiSequenceCfg
#define CANTRCV_30_TJA1145_EQ2_WAKEUPBYBUSUSEDOFPCCONFIG              CanTrcv_30_Tja1145_WakeupByBusUsed
#define CANTRCV_30_TJA1145_EQ2_WAKEUPSOURCEOFPCCONFIG                 CanTrcv_30_Tja1145_WakeupSource
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TJA1145_EQ2_WUSRCPOROFPCCONFIG                     CanTrcv_30_Tja1145_WuSrcPor
#define CANTRCV_30_TJA1145_EQ2_WUSRCSYSERROFPCCONFIG                  CanTrcv_30_Tja1145_WuSrcSyserr
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCSymbolicInitializationPointers  CanTrcv_30_Tja1145 Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/
#define CanTrcv_30_Tja1145_Config_Ptr                                 NULL_PTR  /**< symbolic identifier which shall be used to initialize 'CanTrcv_30_Tja1145' */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCInitializationSymbols  CanTrcv_30_Tja1145 Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/
#define CanTrcv_30_Tja1145_Config                                     NULL_PTR  /**< symbolic identifier which could be used to initialize 'CanTrcv_30_Tja1145 */
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCGeneral  CanTrcv_30_Tja1145 General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/
#define CANTRCV_30_TJA1145_CHECK_INIT_POINTER                         STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define CANTRCV_30_TJA1145_FINAL_MAGIC_NUMBER                         0x461Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of CanTrcv_30_Tja1145 */
#define CANTRCV_30_TJA1145_INDIVIDUAL_POSTBUILD                       STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'CanTrcv_30_Tja1145' is not configured to be postbuild capable. */
#define CANTRCV_30_TJA1145_INIT_DATA                                  CANTRCV_30_TJA1145_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define CANTRCV_30_TJA1145_INIT_DATA_HASH_CODE                        -1811356774  /**< the precompile constant to validate the initialization structure at initialization time of CanTrcv_30_Tja1145 with a hashcode. The seed value is '0x461Eu' */
#define CANTRCV_30_TJA1145_USE_ECUM_BSW_ERROR_HOOK                    STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define CANTRCV_30_TJA1145_USE_INIT_POINTER                           STD_OFF  /**< STD_ON if the init pointer CanTrcv_30_Tja1145 shall be used. */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1145LTDataSwitches  CanTrcv_30_Tja1145 Data Switches  (LINK)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1145_LTCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_LTConfig' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
/**
  \}
*/


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1145PBDataSwitches  CanTrcv_30_Tja1145 Data Switches  (POST_BUILD)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/
#define CANTRCV_30_TJA1145_PBCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_PBConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1145_LTCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_PBConfig.LTConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TJA1145_PCCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tja1145_PBConfig.PCConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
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
  \defgroup  CanTrcv_30_Tja1145PCGetConstantDuplicatedRootDataMacros  CanTrcv_30_Tja1145 Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetChannelOfPCConfig()                     CanTrcv_30_Tja1145_Channel  /**< the pointer to CanTrcv_30_Tja1145_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetChannelUsedOfPCConfig()                 CanTrcv_30_Tja1145_ChannelUsed  /**< the pointer to CanTrcv_30_Tja1145_ChannelUsed */
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetFdToleranceEnabledOfPCConfig()          CanTrcv_30_Tja1145_FdToleranceEnabled  /**< the pointer to CanTrcv_30_Tja1145_FdToleranceEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetGeneratorCompatibilityVersionOfPCConfig() 0x01050105u
#define CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()                       CanTrcv_30_Tja1145_PnCfg  /**< the pointer to CanTrcv_30_Tja1145_PnCfg */
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetPnEnabledOfPCConfig()                   CanTrcv_30_Tja1145_PnEnabled  /**< the pointer to CanTrcv_30_Tja1145_PnEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()                CanTrcv_30_Tja1145_PnPayloadCfg  /**< the pointer to CanTrcv_30_Tja1145_PnPayloadCfg */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfChannelOfPCConfig()               [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfChannelUsedOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_ChannelUsed */
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfFdToleranceEnabledOfPCConfig()    [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_FdToleranceEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnCfgOfPCConfig()                 [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_PnCfg */
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnEnabledOfPCConfig()             [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_PnEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnPayloadCfgOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_PnPayloadCfg */
#define CanTrcv_30_Tja1145_GetSizeOfSpiChannelCfgOfPCConfig()         [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_SpiChannelCfg */
#define CanTrcv_30_Tja1145_GetSizeOfSpiSequenceCfgOfPCConfig()        [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_SpiSequenceCfg */
#define CanTrcv_30_Tja1145_GetSizeOfWakeupByBusUsedOfPCConfig()       [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_WakeupByBusUsed */
#define CanTrcv_30_Tja1145_GetSizeOfWakeupSourceOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfWuSrcPorOfPCConfig()              [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_WuSrcPor */
#define CanTrcv_30_Tja1145_GetSizeOfWuSrcSyserrOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tja1145_WuSrcSyserr */
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSpiChannelCfgOfPCConfig()               CanTrcv_30_Tja1145_SpiChannelCfg  /**< the pointer to CanTrcv_30_Tja1145_SpiChannelCfg */
#define CanTrcv_30_Tja1145_GetSpiSequenceCfgOfPCConfig()              CanTrcv_30_Tja1145_SpiSequenceCfg  /**< the pointer to CanTrcv_30_Tja1145_SpiSequenceCfg */
#define CanTrcv_30_Tja1145_GetWakeupByBusUsedOfPCConfig()             CanTrcv_30_Tja1145_WakeupByBusUsed  /**< the pointer to CanTrcv_30_Tja1145_WakeupByBusUsed */
#define CanTrcv_30_Tja1145_GetWakeupSourceOfPCConfig()                CanTrcv_30_Tja1145_WakeupSource  /**< the pointer to CanTrcv_30_Tja1145_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetWuSrcPorOfPCConfig()                    CanTrcv_30_Tja1145_WuSrcPor  /**< the pointer to CanTrcv_30_Tja1145_WuSrcPor */
#define CanTrcv_30_Tja1145_GetWuSrcSyserrOfPCConfig()                 CanTrcv_30_Tja1145_WuSrcSyserr  /**< the pointer to CanTrcv_30_Tja1145_WuSrcSyserr */
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCGetDataMacros  CanTrcv_30_Tja1145 Get Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read CONST and VAR data.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetIcuChannelOfChannel(Index)              ((Icu_ChannelType)CanTrcv_30_Tja1145_GetChannelOfPCConfig()[(Index)].IcuChannelOfChannel)
#define CanTrcv_30_Tja1145_IsIcuChannelSetOfChannel(Index)            ((CanTrcv_30_Tja1145_GetChannelOfPCConfig()[(Index)].IcuChannelSetOfChannel) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_IsChannelUsed(Index)                       ((CanTrcv_30_Tja1145_GetChannelUsedOfPCConfig()[(Index)]) != FALSE)
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_IsFdToleranceEnabled(Index)                ((CanTrcv_30_Tja1145_GetFdToleranceEnabledOfPCConfig()[(Index)]) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetBaudrateOfPnCfg(Index)                  (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].BaudrateOfPnCfg)
#define CanTrcv_30_Tja1145_GetCanId0OfPnCfg(Index)                    (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanId0OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanId1OfPnCfg(Index)                    (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanId1OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanId2OfPnCfg(Index)                    (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanId2OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanId3OfPnCfg(Index)                    (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanId3OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanIdMask0OfPnCfg(Index)                (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanIdMask0OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanIdMask1OfPnCfg(Index)                (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanIdMask1OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanIdMask2OfPnCfg(Index)                (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanIdMask2OfPnCfg)
#define CanTrcv_30_Tja1145_GetCanIdMask3OfPnCfg(Index)                (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].CanIdMask3OfPnCfg)
#define CanTrcv_30_Tja1145_GetFrameControlOfPnCfg(Index)              (CanTrcv_30_Tja1145_GetPnCfgOfPCConfig()[(Index)].FrameControlOfPnCfg)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_IsPnEnabled(Index)                         ((CanTrcv_30_Tja1145_GetPnEnabledOfPCConfig()[(Index)]) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetDataMask0OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask0OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask1OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask1OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask2OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask2OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask3OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask3OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask4OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask4OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask5OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask5OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask6OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask6OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetDataMask7OfPnPayloadCfg(Index)          (CanTrcv_30_Tja1145_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask7OfPnPayloadCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSpiChRWData_0OfSpiChannelCfg(Index) (CanTrcv_30_Tja1145_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_0OfSpiChannelCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSpiChRWData_1OfSpiChannelCfg(Index) (CanTrcv_30_Tja1145_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_1OfSpiChannelCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSpiChRWData_2OfSpiChannelCfg(Index) (CanTrcv_30_Tja1145_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_2OfSpiChannelCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSpiChRWData_3OfSpiChannelCfg(Index) (CanTrcv_30_Tja1145_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_3OfSpiChannelCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSeqRWDataLargeOfSpiSequenceCfg(Index) (CanTrcv_30_Tja1145_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataLargeOfSpiSequenceCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSeqRWDataMediumOfSpiSequenceCfg(Index) (CanTrcv_30_Tja1145_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataMediumOfSpiSequenceCfg)
#define CanTrcv_30_Tja1145_GetCanTrcvSeqRWDataNormalOfSpiSequenceCfg(Index) (CanTrcv_30_Tja1145_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataNormalOfSpiSequenceCfg)
#define CanTrcv_30_Tja1145_IsWakeupByBusUsed(Index)                   ((CanTrcv_30_Tja1145_GetWakeupByBusUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tja1145_GetWakeupSource(Index)                     ((EcuM_WakeupSourceType)CanTrcv_30_Tja1145_GetWakeupSourceOfPCConfig()[(Index)])
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetWuSrcPor(Index)                         ((EcuM_WakeupSourceType)CanTrcv_30_Tja1145_GetWuSrcPorOfPCConfig()[(Index)])
#define CanTrcv_30_Tja1145_GetWuSrcSyserr(Index)                      ((EcuM_WakeupSourceType)CanTrcv_30_Tja1145_GetWuSrcSyserrOfPCConfig()[(Index)])
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCGetDeduplicatedDataMacros  CanTrcv_30_Tja1145 Get Deduplicated Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated data elements.
  \{
*/
#define CanTrcv_30_Tja1145_GetGeneratorCompatibilityVersion()         CanTrcv_30_Tja1145_GetGeneratorCompatibilityVersionOfPCConfig()
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfChannel()                         CanTrcv_30_Tja1145_GetSizeOfChannelOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfChannelUsed()                     CanTrcv_30_Tja1145_GetSizeOfChannelUsedOfPCConfig()
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfFdToleranceEnabled()              CanTrcv_30_Tja1145_GetSizeOfFdToleranceEnabledOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnCfg()                           CanTrcv_30_Tja1145_GetSizeOfPnCfgOfPCConfig()
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnEnabled()                       CanTrcv_30_Tja1145_GetSizeOfPnEnabledOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_GetSizeOfPnPayloadCfg()                    CanTrcv_30_Tja1145_GetSizeOfPnPayloadCfgOfPCConfig()
#define CanTrcv_30_Tja1145_GetSizeOfSpiChannelCfg()                   CanTrcv_30_Tja1145_GetSizeOfSpiChannelCfgOfPCConfig()
#define CanTrcv_30_Tja1145_GetSizeOfSpiSequenceCfg()                  CanTrcv_30_Tja1145_GetSizeOfSpiSequenceCfgOfPCConfig()
#define CanTrcv_30_Tja1145_GetSizeOfWakeupByBusUsed()                 CanTrcv_30_Tja1145_GetSizeOfWakeupByBusUsedOfPCConfig()
#define CanTrcv_30_Tja1145_GetSizeOfWakeupSource()                    CanTrcv_30_Tja1145_GetSizeOfWakeupSourceOfPCConfig()
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_GetSizeOfWuSrcPor()                        CanTrcv_30_Tja1145_GetSizeOfWuSrcPorOfPCConfig()
#define CanTrcv_30_Tja1145_GetSizeOfWuSrcSyserr()                     CanTrcv_30_Tja1145_GetSizeOfWuSrcSyserrOfPCConfig()
[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCHasMacros  CanTrcv_30_Tja1145 Has Macros (PRE_COMPILE)
  \brief  These macros can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasChannel()                               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasIcuChannelOfChannel()                   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasIcuChannelSetOfChannel()                (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasChannelUsed()                           (TRUE != FALSE)
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasFdToleranceEnabled()                    (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasGeneratorCompatibilityVersion()         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasPnCfg()                                 (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasBaudrateOfPnCfg()                       (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanId0OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanId1OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanId2OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanId3OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanIdMask0OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanIdMask1OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanIdMask2OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanIdMask3OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasFrameControlOfPnCfg()                   (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasPnEnabled()                             (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasPnPayloadCfg()                          (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask0OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask1OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask2OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask3OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask4OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask5OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask6OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasDataMask7OfPnPayloadCfg()               (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfChannel()                         (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfChannelUsed()                     (TRUE != FALSE)
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfFdToleranceEnabled()              (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnCfg()                           (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnEnabled()                       (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnPayloadCfg()                    (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfSpiChannelCfg()                   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfSpiSequenceCfg()                  (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWakeupByBusUsed()                 (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWakeupSource()                    (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfWuSrcPor()                        (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWuSrcSyserr()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSpiChannelCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSpiChRWData_0OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSpiChRWData_1OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSpiChRWData_2OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSpiChRWData_3OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSpiSequenceCfg()                        (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSeqRWDataLargeOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSeqRWDataMediumOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasCanTrcvSeqRWDataNormalOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWakeupByBusUsed()                       (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWakeupSource()                          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasWuSrcPor()                              (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWuSrcSyserr()                           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasPCConfig()                              (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasChannelOfPCConfig()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasChannelUsedOfPCConfig()                 (TRUE != FALSE)
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasFdToleranceEnabledOfPCConfig()          (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasGeneratorCompatibilityVersionOfPCConfig() (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasPnCfgOfPCConfig()                       (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasPnEnabledOfPCConfig()                   (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasPnPayloadCfgOfPCConfig()                (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfChannelOfPCConfig()               (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfChannelUsedOfPCConfig()           (TRUE != FALSE)
[!IF "$fdTolerance = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfFdToleranceEnabledOfPCConfig()    (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnCfgOfPCConfig()                 (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnEnabledOfPCConfig()             (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSizeOfPnPayloadCfgOfPCConfig()          (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfSpiChannelCfgOfPCConfig()         (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfSpiSequenceCfgOfPCConfig()        (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWakeupByBusUsedOfPCConfig()       (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWakeupSourceOfPCConfig()          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasSizeOfWuSrcPorOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSizeOfWuSrcSyserrOfPCConfig()           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tja1145_HasSpiChannelCfgOfPCConfig()               (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasSpiSequenceCfgOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWakeupByBusUsedOfPCConfig()             (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWakeupSourceOfPCConfig()                (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tja1145_HasWuSrcPorOfPCConfig()                    (TRUE != FALSE)
#define CanTrcv_30_Tja1145_HasWuSrcSyserrOfPCConfig()                 (TRUE != FALSE)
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
  \defgroup  CanTrcv_30_Tja1145PCIterableTypes  CanTrcv_30_Tja1145 Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_Channel */
typedef uint8_least CanTrcv_30_Tja1145_ChannelIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_ChannelUsed */
typedef uint8_least CanTrcv_30_Tja1145_ChannelUsedIterType;

[!IF "$fdTolerance = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_FdToleranceEnabled */
typedef uint8_least CanTrcv_30_Tja1145_FdToleranceEnabledIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_PnCfg */
typedef uint8_least CanTrcv_30_Tja1145_PnCfgIterType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_PnEnabled */
typedef uint8_least CanTrcv_30_Tja1145_PnEnabledIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_PnPayloadCfg */
typedef uint8_least CanTrcv_30_Tja1145_PnPayloadCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1145_SpiChannelCfg */
typedef uint8_least CanTrcv_30_Tja1145_SpiChannelCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1145_SpiSequenceCfg */
typedef uint8_least CanTrcv_30_Tja1145_SpiSequenceCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1145_WakeupByBusUsed */
typedef uint8_least CanTrcv_30_Tja1145_WakeupByBusUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1145_WakeupSource */
typedef uint8_least CanTrcv_30_Tja1145_WakeupSourceIterType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tja1145_WuSrcPor */
typedef uint8_least CanTrcv_30_Tja1145_WuSrcPorIterType;

/**   \brief  type used to iterate CanTrcv_30_Tja1145_WuSrcSyserr */
typedef uint8_least CanTrcv_30_Tja1145_WuSrcSyserrIterType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCValueTypes  CanTrcv_30_Tja1145 Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_IcuChannelOfChannel */
typedef Icu_ChannelType CanTrcv_30_Tja1145_IcuChannelOfChannelType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_IcuChannelSetOfChannel */
typedef boolean CanTrcv_30_Tja1145_IcuChannelSetOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_ChannelUsed */
typedef boolean CanTrcv_30_Tja1145_ChannelUsedType;

[!IF "$fdTolerance = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_FdToleranceEnabled */
typedef boolean CanTrcv_30_Tja1145_FdToleranceEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_GeneratorCompatibilityVersion */
typedef uint32 CanTrcv_30_Tja1145_GeneratorCompatibilityVersionType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_BaudrateOfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_BaudrateOfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanId0OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanId0OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanId1OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanId1OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanId2OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanId2OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanId3OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanId3OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanIdMask0OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanIdMask0OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanIdMask1OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanIdMask1OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanIdMask2OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanIdMask2OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_CanIdMask3OfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_CanIdMask3OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_FrameControlOfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_FrameControlOfPnCfgType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_PnEnabled */
typedef boolean CanTrcv_30_Tja1145_PnEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask0OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask0OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask1OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask1OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask2OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask2OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask3OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask3OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask4OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask4OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask5OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask5OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask6OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask6OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_DataMask7OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_DataMask7OfPnPayloadCfgType;

[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfChannel */
typedef uint8 CanTrcv_30_Tja1145_SizeOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfChannelUsed */
typedef uint8 CanTrcv_30_Tja1145_SizeOfChannelUsedType;

[!IF "$fdTolerance = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfFdToleranceEnabled */
typedef uint8 CanTrcv_30_Tja1145_SizeOfFdToleranceEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfPnCfg */
typedef uint8 CanTrcv_30_Tja1145_SizeOfPnCfgType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfPnEnabled */
typedef uint8 CanTrcv_30_Tja1145_SizeOfPnEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tja1145_SizeOfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfSpiChannelCfg */
typedef uint8 CanTrcv_30_Tja1145_SizeOfSpiChannelCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfSpiSequenceCfg */
typedef uint8 CanTrcv_30_Tja1145_SizeOfSpiSequenceCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfWakeupByBusUsed */
typedef uint8 CanTrcv_30_Tja1145_SizeOfWakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfWakeupSource */
typedef uint8 CanTrcv_30_Tja1145_SizeOfWakeupSourceType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfWuSrcPor */
typedef uint8 CanTrcv_30_Tja1145_SizeOfWuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_SizeOfWuSrcSyserr */
typedef uint8 CanTrcv_30_Tja1145_SizeOfWuSrcSyserrType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_WakeupByBusUsed */
typedef boolean CanTrcv_30_Tja1145_WakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_WakeupSource */
[!IF "$hasAnyWakeupSource = 'true'"!][!//
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1145_WakeupSourceType;
[!ELSE!][!//
typedef uint8 CanTrcv_30_Tja1145_WakeupSourceType;
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tja1145_WuSrcPor */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1145_WuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tja1145_WuSrcSyserr */
typedef EcuM_WakeupSourceType CanTrcv_30_Tja1145_WuSrcSyserrType;

[!ENDIF!][!//
/**
  \}
*/

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/**
  \defgroup  CanTrcv_30_Tja1145PCStructTypes  CanTrcv_30_Tja1145 Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used in CanTrcv_30_Tja1145_Channel */
typedef struct sCanTrcv_30_Tja1145_ChannelType
{
  CanTrcv_30_Tja1145_IcuChannelOfChannelType IcuChannelOfChannel;
  CanTrcv_30_Tja1145_IcuChannelSetOfChannelType IcuChannelSetOfChannel;
} CanTrcv_30_Tja1145_ChannelType;

[!ENDIF!][!//
/**   \brief  type used in CanTrcv_30_Tja1145_PnCfg */
typedef struct sCanTrcv_30_Tja1145_PnCfgType
{
  CanTrcv_30_Tja1145_BaudrateOfPnCfgType BaudrateOfPnCfg;  /**< Baudrate register */
  CanTrcv_30_Tja1145_CanId0OfPnCfgType CanId0OfPnCfg;  /**< CAN identifier register 0 [Std: don't care, Ext: ID07..ID00] */
  CanTrcv_30_Tja1145_CanId1OfPnCfgType CanId1OfPnCfg;  /**< CAN identifier register 1 [Std: don't care, Ext: ID15..ID08] */
  CanTrcv_30_Tja1145_CanId2OfPnCfgType CanId2OfPnCfg;  /**< CAN identifier register 2 [Std: ID05..ID00: Ext: ID23..ID16] */
  CanTrcv_30_Tja1145_CanId3OfPnCfgType CanId3OfPnCfg;  /**< CAN identifier register 3 [Std: ID10..ID06, Ext: ID28..ID24] */
  CanTrcv_30_Tja1145_CanIdMask0OfPnCfgType CanIdMask0OfPnCfg;  /**< CAN identifier mask register 0 [Std: don't care, Ext: ID07..ID00] */
  CanTrcv_30_Tja1145_CanIdMask1OfPnCfgType CanIdMask1OfPnCfg;  /**< CAN identifier mask register 1 [Std: don't care, Ext: ID15..ID08] */
  CanTrcv_30_Tja1145_CanIdMask2OfPnCfgType CanIdMask2OfPnCfg;  /**< CAN identifier mask register 2 [Std: ID05..ID00: Ext: ID23..ID16] */
  CanTrcv_30_Tja1145_CanIdMask3OfPnCfgType CanIdMask3OfPnCfg;  /**< CAN identifier mask register 3 [Std: ID10..ID06, Ext: ID28..ID24] */
  CanTrcv_30_Tja1145_FrameControlOfPnCfgType FrameControlOfPnCfg;  /**< Frame control register (IDE, PNMD, DLC) */
} CanTrcv_30_Tja1145_PnCfgType;

/**   \brief  type used in CanTrcv_30_Tja1145_PnPayloadCfg */
typedef struct sCanTrcv_30_Tja1145_PnPayloadCfgType
{
  CanTrcv_30_Tja1145_DataMask0OfPnPayloadCfgType DataMask0OfPnPayloadCfg;  /**< Data mask register 0 */
  CanTrcv_30_Tja1145_DataMask1OfPnPayloadCfgType DataMask1OfPnPayloadCfg;  /**< Data mask register 1 */
  CanTrcv_30_Tja1145_DataMask2OfPnPayloadCfgType DataMask2OfPnPayloadCfg;  /**< Data mask register 2 */
  CanTrcv_30_Tja1145_DataMask3OfPnPayloadCfgType DataMask3OfPnPayloadCfg;  /**< Data mask register 3 */
  CanTrcv_30_Tja1145_DataMask4OfPnPayloadCfgType DataMask4OfPnPayloadCfg;  /**< Data mask register 4 */
  CanTrcv_30_Tja1145_DataMask5OfPnPayloadCfgType DataMask5OfPnPayloadCfg;  /**< Data mask register 5 */
  CanTrcv_30_Tja1145_DataMask6OfPnPayloadCfgType DataMask6OfPnPayloadCfg;  /**< Data mask register 6 */
  CanTrcv_30_Tja1145_DataMask7OfPnPayloadCfgType DataMask7OfPnPayloadCfg;  /**< Data mask register 7 */
} CanTrcv_30_Tja1145_PnPayloadCfgType;

/**   \brief  type used in CanTrcv_30_Tja1145_SpiChannelCfg */
typedef struct sCanTrcv_30_Tja1145_SpiChannelCfgType
{
  Spi_ChannelType CanTrcvSpiChRWData_0OfSpiChannelCfg;
  Spi_ChannelType CanTrcvSpiChRWData_1OfSpiChannelCfg;
  Spi_ChannelType CanTrcvSpiChRWData_2OfSpiChannelCfg;
  Spi_ChannelType CanTrcvSpiChRWData_3OfSpiChannelCfg;
} CanTrcv_30_Tja1145_SpiChannelCfgType;

/**   \brief  type used in CanTrcv_30_Tja1145_SpiSequenceCfg */
typedef struct sCanTrcv_30_Tja1145_SpiSequenceCfgType
{
  Spi_SequenceType CanTrcvSeqRWDataLargeOfSpiSequenceCfg;
  Spi_SequenceType CanTrcvSeqRWDataMediumOfSpiSequenceCfg;
  Spi_SequenceType CanTrcvSeqRWDataNormalOfSpiSequenceCfg;
} CanTrcv_30_Tja1145_SpiSequenceCfgType;

/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCRootPointerTypes  CanTrcv_30_Tja1145 Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_Channel */
typedef P2CONST(CanTrcv_30_Tja1145_ChannelType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_ChannelPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_ChannelUsed */
typedef P2CONST(CanTrcv_30_Tja1145_ChannelUsedType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_ChannelUsedPtrType;

[!IF "$fdTolerance = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_FdToleranceEnabled */
typedef P2CONST(CanTrcv_30_Tja1145_FdToleranceEnabledType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_FdToleranceEnabledPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_PnCfg */
typedef P2CONST(CanTrcv_30_Tja1145_PnCfgType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnCfgPtrType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_PnEnabled */
typedef P2CONST(CanTrcv_30_Tja1145_PnEnabledType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnEnabledPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_PnPayloadCfg */
typedef P2CONST(CanTrcv_30_Tja1145_PnPayloadCfgType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnPayloadCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1145_SpiChannelCfg */
typedef P2CONST(CanTrcv_30_Tja1145_SpiChannelCfgType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiChannelCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1145_SpiSequenceCfg */
typedef P2CONST(CanTrcv_30_Tja1145_SpiSequenceCfgType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiSequenceCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1145_WakeupByBusUsed */
typedef P2CONST(CanTrcv_30_Tja1145_WakeupByBusUsedType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupByBusUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1145_WakeupSource */
typedef P2CONST(CanTrcv_30_Tja1145_WakeupSourceType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupSourcePtrType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tja1145_WuSrcPor */
typedef P2CONST(CanTrcv_30_Tja1145_WuSrcPorType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcPorPtrType;

/**   \brief  type used to point to CanTrcv_30_Tja1145_WuSrcSyserr */
typedef P2CONST(CanTrcv_30_Tja1145_WuSrcSyserrType, TYPEDEF, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcSyserrPtrType;

[!ENDIF!][!//
/**
  \}
*/

/**
  \defgroup  CanTrcv_30_Tja1145PCRootValueTypes  CanTrcv_30_Tja1145 Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/
/**   \brief  type used in CanTrcv_30_Tja1145_PCConfig */
typedef struct sCanTrcv_30_Tja1145_PCConfigType
{
  uint8 CanTrcv_30_Tja1145_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} CanTrcv_30_Tja1145_PCConfigType;

typedef CanTrcv_30_Tja1145_PCConfigType CanTrcv_30_Tja1145_ConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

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
  CanTrcv_30_Tja1145_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_ChannelType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_Channel[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_ChannelUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_ChannelUsedType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_ChannelUsed[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$fdTolerance = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_FdToleranceEnabled
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_FdToleranceEnabledType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_FdToleranceEnabled[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_PnCfg
**********************************************************************************************************************/
/**
  \var    CanTrcv_30_Tja1145_PnCfg
  \details
  Element         Description
  Baudrate        Baudrate register
  CanId0          CAN identifier register 0 [Std: don't care, Ext: ID07..ID00]
  CanId1          CAN identifier register 1 [Std: don't care, Ext: ID15..ID08]
  CanId2          CAN identifier register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanId3          CAN identifier register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  CanIdMask0      CAN identifier mask register 0 [Std: don't care, Ext: ID07..ID00]
  CanIdMask1      CAN identifier mask register 1 [Std: don't care, Ext: ID15..ID08]
  CanIdMask2      CAN identifier mask register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanIdMask3      CAN identifier mask register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  FrameControl    Frame control register (IDE, PNMD, DLC)
*/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_PnCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnCfg[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_PnEnabled
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_PnEnabledType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnEnabled[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_PnPayloadCfg
**********************************************************************************************************************/
/**
  \var    CanTrcv_30_Tja1145_PnPayloadCfg
  \details
  Element      Description
  DataMask0    Data mask register 0
  DataMask1    Data mask register 1
  DataMask2    Data mask register 2
  DataMask3    Data mask register 3
  DataMask4    Data mask register 4
  DataMask5    Data mask register 5
  DataMask6    Data mask register 6
  DataMask7    Data mask register 7
*/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_PnPayloadCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnPayloadCfg[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_SpiChannelCfg
**********************************************************************************************************************/
/**
  \var    CanTrcv_30_Tja1145_SpiChannelCfg
  \details
  Element                 Description
  CanTrcvSpiChRWData_0
  CanTrcvSpiChRWData_1
  CanTrcvSpiChRWData_2
  CanTrcvSpiChRWData_3
*/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_SpiChannelCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiChannelCfg[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_SpiSequenceCfg
**********************************************************************************************************************/
/**
  \var    CanTrcv_30_Tja1145_SpiSequenceCfg
  \details
  Element                   Description
  CanTrcvSeqRWDataLarge
  CanTrcvSeqRWDataMedium
  CanTrcvSeqRWDataNormal
*/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_SpiSequenceCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiSequenceCfg[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WakeupByBusUsed
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_WakeupByBusUsedType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupByBusUsed[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_WakeupSourceType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ELSE!][!//
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_WakeupSourceType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_WuSrcPorType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcPor[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WuSrcSyserr
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tja1145_WuSrcSyserrType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcSyserr[[!"$channelCount"!]];
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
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
#endif /* CANTRCV_30_TJA1145_CFG_H */
[!ENDSELECT!][!//
