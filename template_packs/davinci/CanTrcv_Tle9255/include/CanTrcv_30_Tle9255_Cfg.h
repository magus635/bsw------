[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TLE9255_WAKEUP_BY_POLLING'"!][!//
[!IF "CanTrcvGeneral/CanTrcvWakeUpSupport = 'CANTRCV_WAKEUP_NOT_SUPPORTED'"!][!//
[!VAR "wakeupSupport" = "'CANTRCV_30_TLE9255_WAKEUP_NOT_SUPPORTED'"!][!//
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
[!VAR "wakeupByBusUsed" = "'STD_OFF'"!][!//
[!VAR "hwPnSupport" = "'STD_OFF'"!][!//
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
  [!IF "CanTrcvHwPnSupport = 'true'"!][!//
    [!VAR "hwPnSupport" = "'STD_ON'"!][!//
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
 *              File: CanTrcv_30_Tle9255_Cfg.h
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(CANTRCV_30_TLE9255_CFG_H)
#define CANTRCV_30_TLE9255_CFG_H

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
#define DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_MAJOR_VERSION 0x01u
#define DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_MINOR_VERSION 0x01u
#define DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_PATCH_VERSION 0x00u

#define CANTRCV_30_TLE9255_GENTOOL_CFG5_BASE_COMP_VERSION 0x0105u
#define CANTRCV_30_TLE9255_GENTOOL_CFG5_HW_COMP_VERSION   0x0100u


/**********************************************************************************************************************
  SWITCHES (BASE)
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_MAX_CHANNEL                       [!"$channelCount"!]u
#define CANTRCV_30_TLE9255_GENERAL_WAKE_UP_SUPPORT           [!"$wakeupSupport"!]
#define CANTRCV_30_TLE9255_WAKEUP_BY_BUS_USED                [!"$wakeupByBusUsed"!]
#define CANTRCV_30_TLE9255_GET_VERSION_INFO                  [!"$getVersionInfo"!]
#define CANTRCV_30_TLE9255_DEV_ERROR_DETECT                  [!"$devErrorDetect"!]
#define CANTRCV_30_TLE9255_DEV_ERROR_REPORT                  [!"$devErrorReport"!]
#define CANTRCV_30_TLE9255_ECUC_SAFE_BSW_CHECKS              [!"$safeBswChecks"!]
#define CANTRCV_30_TLE9255_PROD_ERROR_DETECT                 [!"$prodErrorDetect"!]
#define CANTRCV_30_TLE9255_INSTANCE_ID                       [!"$instanceId"!]
#define CANTRCV_30_TLE9255_HW_PN_SUPPORT                     [!"$hwPnSupport"!]
#define CANTRCV_30_TLE9255_BUS_ERR_FLAG                      [!"$busErrFlag"!]
#define CANTRCV_30_TLE9255_VERIFY_DATA                       STD_ON
#define CANTRCV_30_TLE9255_SPI_ACCESS_SYNCHRONOUS            [!"$spiAccessSync"!]
#define CANTRCV_30_TLE9255_USE_ICU                           [!"$useIcu"!]
#define CANTRCV_30_TLE9255_USE_EXTENDED_WU_SRC               [!"$useExtendedWuSrc"!]
#define CANTRCV_30_TLE9255_SET_OP_MODE_WAIT_TIME_SUPPORT     [!"$setOpModeWaitTimeSupport"!]


[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
#define CanTrcv_30_Tle9255_[!"node:name(.)"!] [!"num:i(CanTrcvChannelId)"!]u 
[!ENDLOOP!][!//


[!IF "$dummyKind = 'None'"!][!//
#ifndef CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT STD_OFF /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSEIF "$dummyKind = 'VoidCast'"!][!//
#ifndef CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_USE_DUMMY_STATEMENT STD_ON /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
#ifndef CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST
#define CANTRCV_30_TLE9255_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */  /* [!"$dummyKindOrigin"!] */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TLE9255_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define CANTRCV_30_TLE9255_ATOMIC_BIT_ACCESS_IN_BITFIELD [!"$atomicBitAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef CANTRCV_30_TLE9255_ATOMIC_VARIABLE_ACCESS
#define CANTRCV_30_TLE9255_ATOMIC_VARIABLE_ACCESS [!"$atomicVarAccess"!] /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef CANTRCV_30_TLE9255_PROCESSOR_TONGXIN_THA6206
#define CANTRCV_30_TLE9255_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef CANTRCV_30_TLE9255_COMP_LLVMHIGHTEC
#define CANTRCV_30_TLE9255_COMP_LLVMHIGHTEC
#endif
#ifndef CANTRCV_30_TLE9255_GEN_GENERATOR_MSR
#define CANTRCV_30_TLE9255_GEN_GENERATOR_MSR
#endif
[!IF "$bitOrder = 'MSB_to_LSB'"!][!//
#ifndef CANTRCV_30_TLE9255_CPUTYPE_BITORDER_MSB2LSB
#define CANTRCV_30_TLE9255_CPUTYPE_BITORDER_MSB2LSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ELSE!][!//
#ifndef CANTRCV_30_TLE9255_CPUTYPE_BITORDER_LSB2MSB
#define CANTRCV_30_TLE9255_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
[!ENDIF!][!//
#ifndef CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_PRECOMPILE
#define CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_LINKTIME
#define CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef CANTRCV_30_TLE9255_CONFIGURATION_VARIANT
#define CANTRCV_30_TLE9255_CONFIGURATION_VARIANT CANTRCV_30_TLE9255_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef CANTRCV_30_TLE9255_POSTBUILD_VARIANT_SUPPORT
#define CANTRCV_30_TLE9255_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif


/**********************************************************************************************************************
  SWITCHES (HW SPECIFIC)
**********************************************************************************************************************/

[!IF "$spiAccessSync = 'STD_OFF'"!][!//
/* -----------------------------------------------------------------------------
    &&&~ SPI Indications (declarations)
 ----------------------------------------------------------------------------- */

#define CANTRCV_30_TLE9255_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"

[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
FUNC(void, CANTRCV_30_TLE9255_CODE) CanTrcv_30_Tle9255_SpiIndicationN_[!"node:name(.)"!](void);
FUNC(void, CANTRCV_30_TLE9255_CODE) CanTrcv_30_Tle9255_SpiIndicationM_[!"node:name(.)"!](void);
FUNC(void, CANTRCV_30_TLE9255_CODE) CanTrcv_30_Tle9255_SpiIndicationL_[!"node:name(.)"!](void);

[!ENDLOOP!][!//
#define CANTRCV_30_TLE9255_STOP_SEC_CODE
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
  \defgroup  CanTrcv_30_Tle9255PCDataSwitches  CanTrcv_30_Tle9255 Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_CHANNEL                                    STD_ON
#define CANTRCV_30_TLE9255_ICUCHANNELOFCHANNEL                        STD_ON
#define CANTRCV_30_TLE9255_ICUCHANNELSETOFCHANNEL                     STD_ON
[!ELSE!][!//
#define CANTRCV_30_TLE9255_CHANNEL                                    STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_Channel' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define CANTRCV_30_TLE9255_ICUCHANNELOFCHANNEL                        STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_Channel.IcuChannel' Reason: 'No "ICU" is configured.' */
#define CANTRCV_30_TLE9255_ICUCHANNELSETOFCHANNEL                     STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_Channel.IcuChannelSet' Reason: 'No "ICU" is configured.' */
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_CHANNELUSED                                STD_ON
#define CANTRCV_30_TLE9255_FINALMAGICNUMBER                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TLE9255_GENERATORCOMPATIBILITYVERSION              STD_ON
#define CANTRCV_30_TLE9255_INITDATAHASHCODE                           STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TLE9255_PNCFG                                      STD_ON
#define CANTRCV_30_TLE9255_BAUDRATEOFPNCFG                            STD_ON
#define CANTRCV_30_TLE9255_CANID0OFPNCFG                              STD_ON
#define CANTRCV_30_TLE9255_CANID1OFPNCFG                              STD_ON
#define CANTRCV_30_TLE9255_CANID2OFPNCFG                              STD_ON
#define CANTRCV_30_TLE9255_CANID3OFPNCFG                              STD_ON
#define CANTRCV_30_TLE9255_CANIDMASK0OFPNCFG                          STD_ON
#define CANTRCV_30_TLE9255_CANIDMASK1OFPNCFG                          STD_ON
#define CANTRCV_30_TLE9255_CANIDMASK2OFPNCFG                          STD_ON
#define CANTRCV_30_TLE9255_CANIDMASK3OFPNCFG                          STD_ON
#define CANTRCV_30_TLE9255_DLCCONTROLOFPNCFG                          STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_PNENABLED                                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_PNPAYLOADCFG                               STD_ON
#define CANTRCV_30_TLE9255_DATAMASK0OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK1OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK2OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK3OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK4OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK5OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK6OFPNPAYLOADCFG                    STD_ON
#define CANTRCV_30_TLE9255_DATAMASK7OFPNPAYLOADCFG                    STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFCHANNEL                              STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SIZEOFCHANNELUSED                          STD_ON
#define CANTRCV_30_TLE9255_SIZEOFPNCFG                                STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFPNENABLED                            STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SIZEOFPNPAYLOADCFG                         STD_ON
#define CANTRCV_30_TLE9255_SIZEOFSPICHANNELCFG                        STD_ON
#define CANTRCV_30_TLE9255_SIZEOFSPISEQUENCECFG                       STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWAKEUPBYBUSUSED                      STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWAKEUPSOURCE                         STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFWUSRCPOR                             STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWUSRCSYSERR                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SPICHANNELCFG                              STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG        STD_ON
#define CANTRCV_30_TLE9255_SPISEQUENCECFG                             STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG      STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG     STD_ON
#define CANTRCV_30_TLE9255_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG     STD_ON
#define CANTRCV_30_TLE9255_WAKEUPBYBUSUSED                            STD_ON
#define CANTRCV_30_TLE9255_WAKEUPSOURCE                               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_WUSRCPOR                                   STD_ON
#define CANTRCV_30_TLE9255_WUSRCSYSERR                                STD_ON
[!ELSE!][!//
#define CANTRCV_30_TLE9255_WUSRCPOR                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_WuSrcPor' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define CANTRCV_30_TLE9255_WUSRCSYSERR                                STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_WuSrcSyserr' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_PCCONFIG                                   STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_CHANNELOFPCCONFIG                          STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_CHANNELUSEDOFPCCONFIG                      STD_ON
#define CANTRCV_30_TLE9255_FINALMAGICNUMBEROFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TLE9255_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG    STD_ON
#define CANTRCV_30_TLE9255_INITDATAHASHCODEOFPCCONFIG                 STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define CANTRCV_30_TLE9255_PNCFGOFPCCONFIG                            STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_PNENABLEDOFPCCONFIG                        STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_PNPAYLOADCFGOFPCCONFIG                     STD_ON
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFCHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SIZEOFCHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TLE9255_SIZEOFPNCFGOFPCCONFIG                      STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFPNENABLEDOFPCCONFIG                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SIZEOFPNPAYLOADCFGOFPCCONFIG               STD_ON
#define CANTRCV_30_TLE9255_SIZEOFSPICHANNELCFGOFPCCONFIG              STD_ON
#define CANTRCV_30_TLE9255_SIZEOFSPISEQUENCECFGOFPCCONFIG             STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_SIZEOFWUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TLE9255_SIZEOFWUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_SPICHANNELCFGOFPCCONFIG                    STD_ON
#define CANTRCV_30_TLE9255_SPISEQUENCECFGOFPCCONFIG                   STD_ON
#define CANTRCV_30_TLE9255_WAKEUPBYBUSUSEDOFPCCONFIG                  STD_ON
#define CANTRCV_30_TLE9255_WAKEUPSOURCEOFPCCONFIG                     STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_WUSRCPOROFPCCONFIG                         STD_ON
#define CANTRCV_30_TLE9255_WUSRCSYSERROFPCCONFIG                      STD_ON
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCIsReducedToDefineDefines  CanTrcv_30_Tle9255 Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_ICUCHANNELOFCHANNEL                  STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_ICUCHANNELSETOFCHANNEL               STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_ISDEF_CHANNELUSED                          STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_BAUDRATEOFPNCFG                      STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANID0OFPNCFG                        STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANID1OFPNCFG                        STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANID2OFPNCFG                        STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANID3OFPNCFG                        STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANIDMASK0OFPNCFG                    STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANIDMASK1OFPNCFG                    STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANIDMASK2OFPNCFG                    STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANIDMASK3OFPNCFG                    STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DLCCONTROLOFPNCFG                    STD_OFF
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_PNENABLED                            STD_OFF
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK0OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK1OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK2OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK3OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK4OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK5OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK6OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_DATAMASK7OFPNPAYLOADCFG              STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG  STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_WAKEUPBYBUSUSED                      STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_WAKEUPSOURCE                         STD_OFF
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_WUSRCPOR                             STD_OFF
#define CANTRCV_30_TLE9255_ISDEF_WUSRCSYSERR                          STD_OFF
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_CHANNELOFPCCONFIG                    STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_ISDEF_CHANNELUSEDOFPCCONFIG                STD_ON
#define CANTRCV_30_TLE9255_ISDEF_PNCFGOFPCCONFIG                      STD_ON
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_PNENABLEDOFPCCONFIG                  STD_ON
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_ISDEF_PNPAYLOADCFGOFPCCONFIG               STD_ON
#define CANTRCV_30_TLE9255_ISDEF_SPICHANNELCFGOFPCCONFIG              STD_ON
#define CANTRCV_30_TLE9255_ISDEF_SPISEQUENCECFGOFPCCONFIG             STD_ON
#define CANTRCV_30_TLE9255_ISDEF_WAKEUPBYBUSUSEDOFPCCONFIG            STD_ON
#define CANTRCV_30_TLE9255_ISDEF_WAKEUPSOURCEOFPCCONFIG               STD_ON
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_ISDEF_WUSRCPOROFPCCONFIG                   STD_ON
#define CANTRCV_30_TLE9255_ISDEF_WUSRCSYSERROFPCCONFIG                STD_ON
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCEqualsAlwaysToDefines  CanTrcv_30_Tle9255 Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_ICUCHANNELOFCHANNEL                    
#define CANTRCV_30_TLE9255_EQ2_ICUCHANNELSETOFCHANNEL                 
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_EQ2_CHANNELUSED                            
#define CANTRCV_30_TLE9255_EQ2_BAUDRATEOFPNCFG                        
#define CANTRCV_30_TLE9255_EQ2_CANID0OFPNCFG                          
#define CANTRCV_30_TLE9255_EQ2_CANID1OFPNCFG                          
#define CANTRCV_30_TLE9255_EQ2_CANID2OFPNCFG                          
#define CANTRCV_30_TLE9255_EQ2_CANID3OFPNCFG                          
#define CANTRCV_30_TLE9255_EQ2_CANIDMASK0OFPNCFG                      
#define CANTRCV_30_TLE9255_EQ2_CANIDMASK1OFPNCFG                      
#define CANTRCV_30_TLE9255_EQ2_CANIDMASK2OFPNCFG                      
#define CANTRCV_30_TLE9255_EQ2_CANIDMASK3OFPNCFG                      
#define CANTRCV_30_TLE9255_EQ2_DLCCONTROLOFPNCFG                      
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_PNENABLED                              
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_EQ2_DATAMASK0OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK1OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK2OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK3OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK4OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK5OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK6OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_DATAMASK7OFPNPAYLOADCFG                
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSPICHRWDATA_0OFSPICHANNELCFG    
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSPICHRWDATA_1OFSPICHANNELCFG    
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSPICHRWDATA_2OFSPICHANNELCFG    
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSEQRWDATALARGEOFSPISEQUENCECFG  
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSEQRWDATAMEDIUMOFSPISEQUENCECFG 
#define CANTRCV_30_TLE9255_EQ2_CANTRCVSEQRWDATANORMALOFSPISEQUENCECFG 
#define CANTRCV_30_TLE9255_EQ2_WAKEUPBYBUSUSED                        
#define CANTRCV_30_TLE9255_EQ2_WAKEUPSOURCE                           
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_WUSRCPOR                               
#define CANTRCV_30_TLE9255_EQ2_WUSRCSYSERR                            
[!ENDIF!][!//
[!IF "$useIcu = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_CHANNELOFPCCONFIG                      CanTrcv_30_Tle9255_Channel
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_EQ2_CHANNELUSEDOFPCCONFIG                  CanTrcv_30_Tle9255_ChannelUsed
#define CANTRCV_30_TLE9255_EQ2_PNCFGOFPCCONFIG                        CanTrcv_30_Tle9255_PnCfg
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_PNENABLEDOFPCCONFIG                    CanTrcv_30_Tle9255_PnEnabled
[!ENDIF!][!//
#define CANTRCV_30_TLE9255_EQ2_PNPAYLOADCFGOFPCCONFIG                 CanTrcv_30_Tle9255_PnPayloadCfg
#define CANTRCV_30_TLE9255_EQ2_SPICHANNELCFGOFPCCONFIG                CanTrcv_30_Tle9255_SpiChannelCfg
#define CANTRCV_30_TLE9255_EQ2_SPISEQUENCECFGOFPCCONFIG               CanTrcv_30_Tle9255_SpiSequenceCfg
#define CANTRCV_30_TLE9255_EQ2_WAKEUPBYBUSUSEDOFPCCONFIG              CanTrcv_30_Tle9255_WakeupByBusUsed
#define CANTRCV_30_TLE9255_EQ2_WAKEUPSOURCEOFPCCONFIG                 CanTrcv_30_Tle9255_WakeupSource
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CANTRCV_30_TLE9255_EQ2_WUSRCPOROFPCCONFIG                     CanTrcv_30_Tle9255_WuSrcPor
#define CANTRCV_30_TLE9255_EQ2_WUSRCSYSERROFPCCONFIG                  CanTrcv_30_Tle9255_WuSrcSyserr
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCSymbolicInitializationPointers  CanTrcv_30_Tle9255 Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/ 
#define CanTrcv_30_Tle9255_Config_Ptr                                 NULL_PTR  /**< symbolic identifier which shall be used to initialize 'CanTrcv_30_Tle9255' */
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCInitializationSymbols  CanTrcv_30_Tle9255 Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/ 
#define CanTrcv_30_Tle9255_Config                                     NULL_PTR  /**< symbolic identifier which could be used to initialize 'CanTrcv_30_Tle9255 */
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCGeneral  CanTrcv_30_Tle9255 General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/ 
#define CANTRCV_30_TLE9255_CHECK_INIT_POINTER                         STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define CANTRCV_30_TLE9255_FINAL_MAGIC_NUMBER                         0x461Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of CanTrcv_30_Tle9255 */
#define CANTRCV_30_TLE9255_INDIVIDUAL_POSTBUILD                       STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'CanTrcv_30_Tle9255' is not configured to be postbuild capable. */
#define CANTRCV_30_TLE9255_INIT_DATA                                  CANTRCV_30_TLE9255_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define CANTRCV_30_TLE9255_INIT_DATA_HASH_CODE                        -1811356774  /**< the precompile constant to validate the initialization structure at initialization time of CanTrcv_30_Tle9255 with a hashcode. The seed value is '0x461Eu' */
#define CANTRCV_30_TLE9255_USE_ECUM_BSW_ERROR_HOOK                    STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define CANTRCV_30_TLE9255_USE_INIT_POINTER                           STD_OFF  /**< STD_ON if the init pointer CanTrcv_30_Tle9255 shall be used. */
/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  CanTrcv_30_Tle9255LTDataSwitches  CanTrcv_30_Tle9255 Data Switches  (LINK)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
#define CANTRCV_30_TLE9255_LTCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_LTConfig' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  CanTrcv_30_Tle9255PBDataSwitches  CanTrcv_30_Tle9255 Data Switches  (POST_BUILD)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
#define CANTRCV_30_TLE9255_PBCONFIG                                   STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_PBConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TLE9255_LTCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_PBConfig.LTConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define CANTRCV_30_TLE9255_PCCONFIGIDXOFPBCONFIG                      STD_OFF  /**< Deactivateable: 'CanTrcv_30_Tle9255_PBConfig.PCConfigIdx' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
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
  \defgroup  CanTrcv_30_Tle9255PCGetConstantDuplicatedRootDataMacros  CanTrcv_30_Tle9255 Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetChannelOfPCConfig()                     CanTrcv_30_Tle9255_Channel  /**< the pointer to CanTrcv_30_Tle9255_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetChannelUsedOfPCConfig()                 CanTrcv_30_Tle9255_ChannelUsed  /**< the pointer to CanTrcv_30_Tle9255_ChannelUsed */
#define CanTrcv_30_Tle9255_GetGeneratorCompatibilityVersionOfPCConfig() 0x01050100u
#define CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()                       CanTrcv_30_Tle9255_PnCfg  /**< the pointer to CanTrcv_30_Tle9255_PnCfg */
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetPnEnabledOfPCConfig()                   CanTrcv_30_Tle9255_PnEnabled  /**< the pointer to CanTrcv_30_Tle9255_PnEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()                CanTrcv_30_Tle9255_PnPayloadCfg  /**< the pointer to CanTrcv_30_Tle9255_PnPayloadCfg */
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfChannelOfPCConfig()               [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_Channel */
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetSizeOfChannelUsedOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_ChannelUsed */
#define CanTrcv_30_Tle9255_GetSizeOfPnCfgOfPCConfig()                 [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_PnCfg */
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfPnEnabledOfPCConfig()             [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_PnEnabled */
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetSizeOfPnPayloadCfgOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_PnPayloadCfg */
#define CanTrcv_30_Tle9255_GetSizeOfSpiChannelCfgOfPCConfig()         [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_SpiChannelCfg */
#define CanTrcv_30_Tle9255_GetSizeOfSpiSequenceCfgOfPCConfig()        [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_SpiSequenceCfg */
#define CanTrcv_30_Tle9255_GetSizeOfWakeupByBusUsedOfPCConfig()       [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_WakeupByBusUsed */
#define CanTrcv_30_Tle9255_GetSizeOfWakeupSourceOfPCConfig()          [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfWuSrcPorOfPCConfig()              [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_WuSrcPor */
#define CanTrcv_30_Tle9255_GetSizeOfWuSrcSyserrOfPCConfig()           [!"$channelCount"!]u  /**< the number of accomplishable value elements in CanTrcv_30_Tle9255_WuSrcSyserr */
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetSpiChannelCfgOfPCConfig()               CanTrcv_30_Tle9255_SpiChannelCfg  /**< the pointer to CanTrcv_30_Tle9255_SpiChannelCfg */
#define CanTrcv_30_Tle9255_GetSpiSequenceCfgOfPCConfig()              CanTrcv_30_Tle9255_SpiSequenceCfg  /**< the pointer to CanTrcv_30_Tle9255_SpiSequenceCfg */
#define CanTrcv_30_Tle9255_GetWakeupByBusUsedOfPCConfig()             CanTrcv_30_Tle9255_WakeupByBusUsed  /**< the pointer to CanTrcv_30_Tle9255_WakeupByBusUsed */
#define CanTrcv_30_Tle9255_GetWakeupSourceOfPCConfig()                CanTrcv_30_Tle9255_WakeupSource  /**< the pointer to CanTrcv_30_Tle9255_WakeupSource */
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetWuSrcPorOfPCConfig()                    CanTrcv_30_Tle9255_WuSrcPor  /**< the pointer to CanTrcv_30_Tle9255_WuSrcPor */
#define CanTrcv_30_Tle9255_GetWuSrcSyserrOfPCConfig()                 CanTrcv_30_Tle9255_WuSrcSyserr  /**< the pointer to CanTrcv_30_Tle9255_WuSrcSyserr */
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCGetDataMacros  CanTrcv_30_Tle9255 Get Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read CONST and VAR data.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetIcuChannelOfChannel(Index)              ((Icu_ChannelType)CanTrcv_30_Tle9255_GetChannelOfPCConfig()[(Index)].IcuChannelOfChannel)
#define CanTrcv_30_Tle9255_IsIcuChannelSetOfChannel(Index)            ((CanTrcv_30_Tle9255_GetChannelOfPCConfig()[(Index)].IcuChannelSetOfChannel) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_IsChannelUsed(Index)                       ((CanTrcv_30_Tle9255_GetChannelUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tle9255_GetBaudrateOfPnCfg(Index)                  (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].BaudrateOfPnCfg)
#define CanTrcv_30_Tle9255_GetCanId0OfPnCfg(Index)                    (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanId0OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanId1OfPnCfg(Index)                    (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanId1OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanId2OfPnCfg(Index)                    (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanId2OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanId3OfPnCfg(Index)                    (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanId3OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanIdMask0OfPnCfg(Index)                (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanIdMask0OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanIdMask1OfPnCfg(Index)                (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanIdMask1OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanIdMask2OfPnCfg(Index)                (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanIdMask2OfPnCfg)
#define CanTrcv_30_Tle9255_GetCanIdMask3OfPnCfg(Index)                (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].CanIdMask3OfPnCfg)
#define CanTrcv_30_Tle9255_GetDlcControlOfPnCfg(Index)                (CanTrcv_30_Tle9255_GetPnCfgOfPCConfig()[(Index)].DlcControlOfPnCfg)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_IsPnEnabled(Index)                         ((CanTrcv_30_Tle9255_GetPnEnabledOfPCConfig()[(Index)]) != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetDataMask0OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask0OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask1OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask1OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask2OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask2OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask3OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask3OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask4OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask4OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask5OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask5OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask6OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask6OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetDataMask7OfPnPayloadCfg(Index)          (CanTrcv_30_Tle9255_GetPnPayloadCfgOfPCConfig()[(Index)].DataMask7OfPnPayloadCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSpiChRWData_0OfSpiChannelCfg(Index) (CanTrcv_30_Tle9255_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_0OfSpiChannelCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSpiChRWData_1OfSpiChannelCfg(Index) (CanTrcv_30_Tle9255_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_1OfSpiChannelCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSpiChRWData_2OfSpiChannelCfg(Index) (CanTrcv_30_Tle9255_GetSpiChannelCfgOfPCConfig()[(Index)].CanTrcvSpiChRWData_2OfSpiChannelCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSeqRWDataLargeOfSpiSequenceCfg(Index) (CanTrcv_30_Tle9255_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataLargeOfSpiSequenceCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSeqRWDataMediumOfSpiSequenceCfg(Index) (CanTrcv_30_Tle9255_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataMediumOfSpiSequenceCfg)
#define CanTrcv_30_Tle9255_GetCanTrcvSeqRWDataNormalOfSpiSequenceCfg(Index) (CanTrcv_30_Tle9255_GetSpiSequenceCfgOfPCConfig()[(Index)].CanTrcvSeqRWDataNormalOfSpiSequenceCfg)
#define CanTrcv_30_Tle9255_IsWakeupByBusUsed(Index)                   ((CanTrcv_30_Tle9255_GetWakeupByBusUsedOfPCConfig()[(Index)]) != FALSE)
#define CanTrcv_30_Tle9255_GetWakeupSource(Index)                     ((EcuM_WakeupSourceType)CanTrcv_30_Tle9255_GetWakeupSourceOfPCConfig()[(Index)])
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetWuSrcPor(Index)                         ((EcuM_WakeupSourceType)CanTrcv_30_Tle9255_GetWuSrcPorOfPCConfig()[(Index)])
#define CanTrcv_30_Tle9255_GetWuSrcSyserr(Index)                      ((EcuM_WakeupSourceType)CanTrcv_30_Tle9255_GetWuSrcSyserrOfPCConfig()[(Index)])
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCGetDeduplicatedDataMacros  CanTrcv_30_Tle9255 Get Deduplicated Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated data elements.
  \{
*/ 
#define CanTrcv_30_Tle9255_GetGeneratorCompatibilityVersion()         CanTrcv_30_Tle9255_GetGeneratorCompatibilityVersionOfPCConfig()
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfChannel()                         CanTrcv_30_Tle9255_GetSizeOfChannelOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetSizeOfChannelUsed()                     CanTrcv_30_Tle9255_GetSizeOfChannelUsedOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfPnCfg()                           CanTrcv_30_Tle9255_GetSizeOfPnCfgOfPCConfig()
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfPnEnabled()                       CanTrcv_30_Tle9255_GetSizeOfPnEnabledOfPCConfig()
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_GetSizeOfPnPayloadCfg()                    CanTrcv_30_Tle9255_GetSizeOfPnPayloadCfgOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfSpiChannelCfg()                   CanTrcv_30_Tle9255_GetSizeOfSpiChannelCfgOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfSpiSequenceCfg()                  CanTrcv_30_Tle9255_GetSizeOfSpiSequenceCfgOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfWakeupByBusUsed()                 CanTrcv_30_Tle9255_GetSizeOfWakeupByBusUsedOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfWakeupSource()                    CanTrcv_30_Tle9255_GetSizeOfWakeupSourceOfPCConfig()
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_GetSizeOfWuSrcPor()                        CanTrcv_30_Tle9255_GetSizeOfWuSrcPorOfPCConfig()
#define CanTrcv_30_Tle9255_GetSizeOfWuSrcSyserr()                     CanTrcv_30_Tle9255_GetSizeOfWuSrcSyserrOfPCConfig()
[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCHasMacros  CanTrcv_30_Tle9255 Has Macros (PRE_COMPILE)
  \brief  These macros can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasChannel()                               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasIcuChannelOfChannel()                   (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasIcuChannelSetOfChannel()                (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasChannelUsed()                           (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasGeneratorCompatibilityVersion()         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasPnCfg()                                 (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasBaudrateOfPnCfg()                       (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanId0OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanId1OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanId2OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanId3OfPnCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanIdMask0OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanIdMask1OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanIdMask2OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanIdMask3OfPnCfg()                     (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDlcControlOfPnCfg()                     (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasPnEnabled()                             (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasPnPayloadCfg()                          (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask0OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask1OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask2OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask3OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask4OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask5OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask6OfPnPayloadCfg()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasDataMask7OfPnPayloadCfg()               (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfChannel()                         (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSizeOfChannelUsed()                     (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfPnCfg()                           (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfPnEnabled()                       (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSizeOfPnPayloadCfg()                    (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfSpiChannelCfg()                   (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfSpiSequenceCfg()                  (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWakeupByBusUsed()                 (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWakeupSource()                    (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfWuSrcPor()                        (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWuSrcSyserr()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSpiChannelCfg()                         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSpiChRWData_0OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSpiChRWData_1OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSpiChRWData_2OfSpiChannelCfg()   (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSpiSequenceCfg()                        (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSeqRWDataLargeOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSeqRWDataMediumOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasCanTrcvSeqRWDataNormalOfSpiSequenceCfg() (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWakeupByBusUsed()                       (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWakeupSource()                          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasWuSrcPor()                              (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWuSrcSyserr()                           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasPCConfig()                              (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasChannelOfPCConfig()                     (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasChannelUsedOfPCConfig()                 (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasGeneratorCompatibilityVersionOfPCConfig() (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasPnCfgOfPCConfig()                       (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasPnEnabledOfPCConfig()                   (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasPnPayloadCfgOfPCConfig()                (TRUE != FALSE)
[!IF "$useIcu = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfChannelOfPCConfig()               (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSizeOfChannelUsedOfPCConfig()           (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfPnCfgOfPCConfig()                 (TRUE != FALSE)
[!IF "$hwPnSupport = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfPnEnabledOfPCConfig()             (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSizeOfPnPayloadCfgOfPCConfig()          (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfSpiChannelCfgOfPCConfig()         (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfSpiSequenceCfgOfPCConfig()        (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWakeupByBusUsedOfPCConfig()       (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWakeupSourceOfPCConfig()          (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasSizeOfWuSrcPorOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSizeOfWuSrcSyserrOfPCConfig()           (TRUE != FALSE)
[!ENDIF!][!//
#define CanTrcv_30_Tle9255_HasSpiChannelCfgOfPCConfig()               (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasSpiSequenceCfgOfPCConfig()              (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWakeupByBusUsedOfPCConfig()             (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWakeupSourceOfPCConfig()                (TRUE != FALSE)
[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
#define CanTrcv_30_Tle9255_HasWuSrcPorOfPCConfig()                    (TRUE != FALSE)
#define CanTrcv_30_Tle9255_HasWuSrcSyserrOfPCConfig()                 (TRUE != FALSE)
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
  \defgroup  CanTrcv_30_Tle9255PCIterableTypes  CanTrcv_30_Tle9255 Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tle9255_Channel */
typedef uint8_least CanTrcv_30_Tle9255_ChannelIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tle9255_ChannelUsed */
typedef uint8_least CanTrcv_30_Tle9255_ChannelUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_PnCfg */
typedef uint8_least CanTrcv_30_Tle9255_PnCfgIterType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tle9255_PnEnabled */
typedef uint8_least CanTrcv_30_Tle9255_PnEnabledIterType;

[!ENDIF!][!//
/**   \brief  type used to iterate CanTrcv_30_Tle9255_PnPayloadCfg */
typedef uint8_least CanTrcv_30_Tle9255_PnPayloadCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_SpiChannelCfg */
typedef uint8_least CanTrcv_30_Tle9255_SpiChannelCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_SpiSequenceCfg */
typedef uint8_least CanTrcv_30_Tle9255_SpiSequenceCfgIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_WakeupByBusUsed */
typedef uint8_least CanTrcv_30_Tle9255_WakeupByBusUsedIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_WakeupSource */
typedef uint8_least CanTrcv_30_Tle9255_WakeupSourceIterType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to iterate CanTrcv_30_Tle9255_WuSrcPor */
typedef uint8_least CanTrcv_30_Tle9255_WuSrcPorIterType;

/**   \brief  type used to iterate CanTrcv_30_Tle9255_WuSrcSyserr */
typedef uint8_least CanTrcv_30_Tle9255_WuSrcSyserrIterType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCValueTypes  CanTrcv_30_Tle9255 Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_IcuChannelOfChannel */
typedef Icu_ChannelType CanTrcv_30_Tle9255_IcuChannelOfChannelType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_IcuChannelSetOfChannel */
typedef boolean CanTrcv_30_Tle9255_IcuChannelSetOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_ChannelUsed */
typedef boolean CanTrcv_30_Tle9255_ChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_GeneratorCompatibilityVersion */
typedef uint32 CanTrcv_30_Tle9255_GeneratorCompatibilityVersionType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_BaudrateOfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_BaudrateOfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanId0OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanId0OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanId1OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanId1OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanId2OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanId2OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanId3OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanId3OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanIdMask0OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanIdMask0OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanIdMask1OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanIdMask1OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanIdMask2OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanIdMask2OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_CanIdMask3OfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_CanIdMask3OfPnCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DlcControlOfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_DlcControlOfPnCfgType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_PnEnabled */
typedef boolean CanTrcv_30_Tle9255_PnEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask0OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask0OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask1OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask1OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask2OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask2OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask3OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask3OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask4OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask4OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask5OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask5OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask6OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask6OfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_DataMask7OfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_DataMask7OfPnPayloadCfgType;

[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfChannel */
typedef uint8 CanTrcv_30_Tle9255_SizeOfChannelType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfChannelUsed */
typedef uint8 CanTrcv_30_Tle9255_SizeOfChannelUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfPnCfg */
typedef uint8 CanTrcv_30_Tle9255_SizeOfPnCfgType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfPnEnabled */
typedef uint8 CanTrcv_30_Tle9255_SizeOfPnEnabledType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfPnPayloadCfg */
typedef uint8 CanTrcv_30_Tle9255_SizeOfPnPayloadCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfSpiChannelCfg */
typedef uint8 CanTrcv_30_Tle9255_SizeOfSpiChannelCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfSpiSequenceCfg */
typedef uint8 CanTrcv_30_Tle9255_SizeOfSpiSequenceCfgType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfWakeupByBusUsed */
typedef uint8 CanTrcv_30_Tle9255_SizeOfWakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfWakeupSource */
typedef uint8 CanTrcv_30_Tle9255_SizeOfWakeupSourceType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfWuSrcPor */
typedef uint8 CanTrcv_30_Tle9255_SizeOfWuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_SizeOfWuSrcSyserr */
typedef uint8 CanTrcv_30_Tle9255_SizeOfWuSrcSyserrType;

[!ENDIF!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_WakeupByBusUsed */
typedef boolean CanTrcv_30_Tle9255_WakeupByBusUsedType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_WakeupSource */
[!IF "$hasAnyWakeupSource = 'true'"!][!//
typedef EcuM_WakeupSourceType CanTrcv_30_Tle9255_WakeupSourceType;
[!ELSE!][!//
typedef uint8 CanTrcv_30_Tle9255_WakeupSourceType;
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  value based type definition for CanTrcv_30_Tle9255_WuSrcPor */
typedef EcuM_WakeupSourceType CanTrcv_30_Tle9255_WuSrcPorType;

/**   \brief  value based type definition for CanTrcv_30_Tle9255_WuSrcSyserr */
typedef EcuM_WakeupSourceType CanTrcv_30_Tle9255_WuSrcSyserrType;

[!ENDIF!][!//
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/** 
  \defgroup  CanTrcv_30_Tle9255PCStructTypes  CanTrcv_30_Tle9255 Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used in CanTrcv_30_Tle9255_Channel */
typedef struct sCanTrcv_30_Tle9255_ChannelType
{
  CanTrcv_30_Tle9255_IcuChannelOfChannelType IcuChannelOfChannel;
  CanTrcv_30_Tle9255_IcuChannelSetOfChannelType IcuChannelSetOfChannel;
} CanTrcv_30_Tle9255_ChannelType;

[!ENDIF!][!//
/**   \brief  type used in CanTrcv_30_Tle9255_PnCfg */
typedef struct sCanTrcv_30_Tle9255_PnCfgType
{
  CanTrcv_30_Tle9255_BaudrateOfPnCfgType BaudrateOfPnCfg;  /**< Baudrate register */
  CanTrcv_30_Tle9255_CanId0OfPnCfgType CanId0OfPnCfg;  /**< CAN identifier register 0 [Std: don't care, Ext: ID07..ID00] */
  CanTrcv_30_Tle9255_CanId1OfPnCfgType CanId1OfPnCfg;  /**< CAN identifier register 1 [Std: don't care, Ext: ID15..ID08] */
  CanTrcv_30_Tle9255_CanId2OfPnCfgType CanId2OfPnCfg;  /**< CAN identifier register 2 [Std: ID05..ID00: Ext: ID23..ID16] */
  CanTrcv_30_Tle9255_CanId3OfPnCfgType CanId3OfPnCfg;  /**< CAN identifier register 3 [Std: ID10..ID06, Ext: ID28..ID24] */
  CanTrcv_30_Tle9255_CanIdMask0OfPnCfgType CanIdMask0OfPnCfg;  /**< CAN identifier mask register 0 [Std: don't care, Ext: ID07..ID00] */
  CanTrcv_30_Tle9255_CanIdMask1OfPnCfgType CanIdMask1OfPnCfg;  /**< CAN identifier mask register 1 [Std: don't care, Ext: ID15..ID08] */
  CanTrcv_30_Tle9255_CanIdMask2OfPnCfgType CanIdMask2OfPnCfg;  /**< CAN identifier mask register 2 [Std: ID05..ID00: Ext: ID23..ID16] */
  CanTrcv_30_Tle9255_CanIdMask3OfPnCfgType CanIdMask3OfPnCfg;  /**< CAN identifier mask register 3 [Std: ID10..ID06, Ext: ID28..ID24] */
  CanTrcv_30_Tle9255_DlcControlOfPnCfgType DlcControlOfPnCfg;  /**< DLC control register */
} CanTrcv_30_Tle9255_PnCfgType;

/**   \brief  type used in CanTrcv_30_Tle9255_PnPayloadCfg */
typedef struct sCanTrcv_30_Tle9255_PnPayloadCfgType
{
  CanTrcv_30_Tle9255_DataMask0OfPnPayloadCfgType DataMask0OfPnPayloadCfg;  /**< Data mask register 0 */
  CanTrcv_30_Tle9255_DataMask1OfPnPayloadCfgType DataMask1OfPnPayloadCfg;  /**< Data mask register 1 */
  CanTrcv_30_Tle9255_DataMask2OfPnPayloadCfgType DataMask2OfPnPayloadCfg;  /**< Data mask register 2 */
  CanTrcv_30_Tle9255_DataMask3OfPnPayloadCfgType DataMask3OfPnPayloadCfg;  /**< Data mask register 3 */
  CanTrcv_30_Tle9255_DataMask4OfPnPayloadCfgType DataMask4OfPnPayloadCfg;  /**< Data mask register 4 */
  CanTrcv_30_Tle9255_DataMask5OfPnPayloadCfgType DataMask5OfPnPayloadCfg;  /**< Data mask register 5 */
  CanTrcv_30_Tle9255_DataMask6OfPnPayloadCfgType DataMask6OfPnPayloadCfg;  /**< Data mask register 6 */
  CanTrcv_30_Tle9255_DataMask7OfPnPayloadCfgType DataMask7OfPnPayloadCfg;  /**< Data mask register 7 */
} CanTrcv_30_Tle9255_PnPayloadCfgType;

/**   \brief  type used in CanTrcv_30_Tle9255_SpiChannelCfg */
typedef struct sCanTrcv_30_Tle9255_SpiChannelCfgType
{
  Spi_ChannelType CanTrcvSpiChRWData_0OfSpiChannelCfg;
  Spi_ChannelType CanTrcvSpiChRWData_1OfSpiChannelCfg;
  Spi_ChannelType CanTrcvSpiChRWData_2OfSpiChannelCfg;
} CanTrcv_30_Tle9255_SpiChannelCfgType;

/**   \brief  type used in CanTrcv_30_Tle9255_SpiSequenceCfg */
typedef struct sCanTrcv_30_Tle9255_SpiSequenceCfgType
{
  Spi_SequenceType CanTrcvSeqRWDataLargeOfSpiSequenceCfg;
  Spi_SequenceType CanTrcvSeqRWDataMediumOfSpiSequenceCfg;
  Spi_SequenceType CanTrcvSeqRWDataNormalOfSpiSequenceCfg;
} CanTrcv_30_Tle9255_SpiSequenceCfgType;

/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCRootPointerTypes  CanTrcv_30_Tle9255 Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/ 
[!IF "$useIcu = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tle9255_Channel */
typedef P2CONST(CanTrcv_30_Tle9255_ChannelType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_ChannelPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tle9255_ChannelUsed */
typedef P2CONST(CanTrcv_30_Tle9255_ChannelUsedType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_ChannelUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_PnCfg */
typedef P2CONST(CanTrcv_30_Tle9255_PnCfgType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnCfgPtrType;

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tle9255_PnEnabled */
typedef P2CONST(CanTrcv_30_Tle9255_PnEnabledType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnEnabledPtrType;

[!ENDIF!][!//
/**   \brief  type used to point to CanTrcv_30_Tle9255_PnPayloadCfg */
typedef P2CONST(CanTrcv_30_Tle9255_PnPayloadCfgType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnPayloadCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_SpiChannelCfg */
typedef P2CONST(CanTrcv_30_Tle9255_SpiChannelCfgType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiChannelCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_SpiSequenceCfg */
typedef P2CONST(CanTrcv_30_Tle9255_SpiSequenceCfgType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiSequenceCfgPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_WakeupByBusUsed */
typedef P2CONST(CanTrcv_30_Tle9255_WakeupByBusUsedType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupByBusUsedPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_WakeupSource */
typedef P2CONST(CanTrcv_30_Tle9255_WakeupSourceType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupSourcePtrType;

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**   \brief  type used to point to CanTrcv_30_Tle9255_WuSrcPor */
typedef P2CONST(CanTrcv_30_Tle9255_WuSrcPorType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WuSrcPorPtrType;

/**   \brief  type used to point to CanTrcv_30_Tle9255_WuSrcSyserr */
typedef P2CONST(CanTrcv_30_Tle9255_WuSrcSyserrType, TYPEDEF, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WuSrcSyserrPtrType;

[!ENDIF!][!//
/** 
  \}
*/ 

/** 
  \defgroup  CanTrcv_30_Tle9255PCRootValueTypes  CanTrcv_30_Tle9255 Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/ 
/**   \brief  type used in CanTrcv_30_Tle9255_PCConfig */
typedef struct sCanTrcv_30_Tle9255_PCConfigType
{
  uint8 CanTrcv_30_Tle9255_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} CanTrcv_30_Tle9255_PCConfigType;

typedef CanTrcv_30_Tle9255_PCConfigType CanTrcv_30_Tle9255_ConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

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
  CanTrcv_30_Tle9255_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_ChannelType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_Channel[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tle9255_ChannelUsed
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_ChannelUsedType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_ChannelUsed[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_PnCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_PnCfg
  \details
  Element       Description
  Baudrate      Baudrate register
  CanId0        CAN identifier register 0 [Std: don't care, Ext: ID07..ID00]
  CanId1        CAN identifier register 1 [Std: don't care, Ext: ID15..ID08]
  CanId2        CAN identifier register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanId3        CAN identifier register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  CanIdMask0    CAN identifier mask register 0 [Std: don't care, Ext: ID07..ID00]
  CanIdMask1    CAN identifier mask register 1 [Std: don't care, Ext: ID15..ID08]
  CanIdMask2    CAN identifier mask register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanIdMask3    CAN identifier mask register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  DlcControl    DLC control register
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_PnCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnCfg[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$hwPnSupport = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tle9255_PnEnabled
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_PnEnabledType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnEnabled[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tle9255_PnPayloadCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_PnPayloadCfg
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
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_PnPayloadCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnPayloadCfg[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_SpiChannelCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_SpiChannelCfg
  \details
  Element                 Description
  CanTrcvSpiChRWData_0
  CanTrcvSpiChRWData_1
  CanTrcvSpiChRWData_2
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_SpiChannelCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiChannelCfg[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_SpiSequenceCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_SpiSequenceCfg
  \details
  Element                   Description
  CanTrcvSeqRWDataLarge 
  CanTrcvSeqRWDataMedium
  CanTrcvSeqRWDataNormal
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_SpiSequenceCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiSequenceCfg[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WakeupByBusUsed
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_WakeupByBusUsedType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupByBusUsed[[!"$channelCount"!]];  /* PRQA S 0777 */  /* MD_MSR_Rule5.1 */
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_WakeupSourceType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ELSE!][!//
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_WakeupSourceType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupSource[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_WuSrcPorType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WuSrcPor[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WuSrcSyserr
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(CanTrcv_30_Tle9255_WuSrcSyserrType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WuSrcSyserr[[!"$channelCount"!]];
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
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
#endif /* CANTRCV_30_TLE9255_CFG_H */
[!ENDSELECT!][!//
