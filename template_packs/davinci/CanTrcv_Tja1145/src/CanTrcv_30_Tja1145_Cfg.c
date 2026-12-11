[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "hwPnSupport" = "'STD_OFF'"!][!//
[!VAR "fdTolerance" = "'STD_OFF'"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "allChSync" = "'true'"!][!//
[!IF "$channelCount = 0"!][!VAR "allChSync" = "'false'"!][!ENDIF!][!//
[!LOOP "CanTrcvConfigSet/CanTrcvChannel/*"!][!//
  [!IF "CanTrcvHwPnSupport != 'false'"!][!//
    [!VAR "hwPnSupport" = "'STD_ON'"!][!//
  [!ENDIF!][!//
  [!IF "CanTrcvFdTolerance = 'true'"!][!//
    [!VAR "fdTolerance" = "'STD_ON'"!][!//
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
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTrcv_30_Tja1145_Cfg.c
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

/* PRQA S 0777 EOF */ /* MD_MSR_Rule5.1 */
/* PRQA S 0779 EOF */ /* MD_MSR_Rule5.2 */

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "CanTrcv_30_Tja1145.h"

/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#if (DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MAJOR_VERSION != 0x03u)
# error "CanTrcv_30_Tja1145_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MAJOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MINOR_VERSION != 0x04u)
# error "CanTrcv_30_Tja1145_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_MINOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_PATCH_VERSION != 0x00u)
# error "CanTrcv_30_Tja1145_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1145_GENTOOL_CFG5_PATCH_VERSION in generated File!"
#endif


/**********************************************************************************************************************
    ADDITIONAL (HW SPECIFIC)
**********************************************************************************************************************/

[!IF "$spiAccessSync = 'STD_OFF'"!][!//
/* -----------------------------------------------------------------------------
    &&&~ SPI Indications
 ----------------------------------------------------------------------------- */

#define CANTRCV_30_TJA1145_START_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"

[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationN_[!"node:name(.)"!](void)
{
  CanTrcv_30_Tja1145_SpiIndication(CanTrcv_30_Tja1145_[!"node:name(.)"!]);
}


FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationM_[!"node:name(.)"!](void)
{
  CanTrcv_30_Tja1145_SpiIndication(CanTrcv_30_Tja1145_[!"node:name(.)"!]);
}


FUNC(void, CANTRCV_30_TJA1145_CODE) CanTrcv_30_Tja1145_SpiIndicationL_[!"node:name(.)"!](void)
{
  CanTrcv_30_Tja1145_SpiIndication(CanTrcv_30_Tja1145_[!"node:name(.)"!]);
}

[!ENDLOOP!][!//
#define CANTRCV_30_TJA1145_STOP_SEC_CODE
/* PRQA S 5087 1 */ /* MD_MSR_19.1 */
#include "MemMap.h"
[!ENDIF!][!//


/**********************************************************************************************************************
  ComStackLib
**********************************************************************************************************************/
/**********************************************************************************************************************
  LOCAL DATA PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: LOCAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/


/**********************************************************************************************************************
  LOCAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: LOCAL DATA
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
[!IF "$useIcu = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1145_ChannelType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_Channel[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     IcuChannelOfChannel                 IcuChannelSetOfChannel */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!IF "node:exists(CanTrcvIcuChannelRef) and node:refvalid(CanTrcvIcuChannelRef)"!][!//
    [!VAR "icuSym" = "concat('IcuConf_IcuChannel_', node:name(node:ref(CanTrcvIcuChannelRef)))"!][!//
    [!VAR "icuSet" = "'TRUE'"!][!//
  [!ELSE!][!//
    [!VAR "icuSym" = "'0u'"!][!//
    [!VAR "icuSet" = "'FALSE'"!][!//
  [!ENDIF!][!//
  { /* [!"$chIdx"!] */ [!"$icuSym"!], [!"$icuSet"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_ChannelUsedType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_ChannelUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     ChannelUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvChannelUsed = 'false'"!]FALSE[!ELSE!]TRUE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_FdToleranceEnabledType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_FdToleranceEnabled[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     FdToleranceEnabled  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvFdTolerance = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]  /* CanTrcvFdTolerance */
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_PnCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnCfg[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    Baudrate                       CanId0                               CanId1  CanId2  CanId3  CanIdMask0                            CanIdMask1  CanIdMask2  CanIdMask3  FrameControl */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "baudKbps" = "num:i(500)"!][!//
  [!VAR "baudCode" = "num:i(5)"!][!//
  [!VAR "isExt" = "'false'"!][!//
  [!VAR "canId" = "num:i(0)"!][!//
  [!VAR "canIdMask" = "num:i(0)"!][!//
  [!VAR "dlc" = "num:i(8)"!][!//
  [!IF "node:exists(CanTrcvPartialNetwork)"!][!//
    [!IF "string-length(string(CanTrcvPartialNetwork/CanTrcvBaudRate)) > 0"!][!//
      [!VAR "baudKbps" = "num:i(CanTrcvPartialNetwork/CanTrcvBaudRate)"!][!//
    [!ENDIF!][!//
    [!IF "$baudKbps = 50"!][!VAR "baudCode" = "num:i(0)"!][!//
    [!ELSEIF "$baudKbps = 100"!][!VAR "baudCode" = "num:i(1)"!][!//
    [!ELSEIF "$baudKbps = 125"!][!VAR "baudCode" = "num:i(2)"!][!//
    [!ELSEIF "$baudKbps = 250"!][!VAR "baudCode" = "num:i(3)"!][!//
    [!ELSEIF "$baudKbps = 500"!][!VAR "baudCode" = "num:i(5)"!][!//
    [!ELSEIF "$baudKbps = 1000"!][!VAR "baudCode" = "num:i(7)"!][!//
    [!ENDIF!][!//
    [!IF "CanTrcvPartialNetwork/CanTrcvPnCanIdIsExtended = 'true'"!][!//
      [!VAR "isExt" = "'true'"!][!//
    [!ENDIF!][!//
    [!IF "string-length(string(CanTrcvPartialNetwork/CanTrcvPnFrameCanId)) > 0"!][!//
      [!VAR "canId" = "num:i(CanTrcvPartialNetwork/CanTrcvPnFrameCanId)"!][!//
    [!ENDIF!][!//
    [!IF "string-length(string(CanTrcvPartialNetwork/CanTrcvPnFrameCanIdMask)) > 0"!][!//
      [!VAR "canIdMask" = "num:i(CanTrcvPartialNetwork/CanTrcvPnFrameCanIdMask)"!][!//
    [!ENDIF!][!//
    [!IF "string-length(string(CanTrcvPartialNetwork/CanTrcvPnFrameDlc)) > 0"!][!//
      [!VAR "dlc" = "num:i(CanTrcvPartialNetwork/CanTrcvPnFrameDlc)"!][!//
    [!ENDIF!][!//
  [!ENDIF!][!//
  [!IF "$isExt = 'true'"!][!//
    [!VAR "id0" = "num:i(bit:and($canId, 255))"!][!//
    [!VAR "id1" = "num:i(bit:and(bit:shr($canId, 8), 255))"!][!//
    [!VAR "id2" = "num:i(bit:and(bit:shr($canId, 16), 255))"!][!//
    [!VAR "id3" = "num:i(bit:and(bit:shr($canId, 24), 31))"!][!//
    [!VAR "mask0" = "num:i(bit:and($canIdMask, 255))"!][!//
    [!VAR "mask1" = "num:i(bit:and(bit:shr($canIdMask, 8), 255))"!][!//
    [!VAR "mask2" = "num:i(bit:and(bit:shr($canIdMask, 16), 255))"!][!//
    [!VAR "mask3" = "num:i(bit:and(bit:shr($canIdMask, 24), 31))"!][!//
    [!VAR "frameCtrl" = "num:i(128)"!][!//
  [!ELSE!][!//
    [!VAR "id0" = "num:i(0)"!][!//
    [!VAR "id1" = "num:i(0)"!][!//
    [!VAR "id2" = "num:i(bit:and(bit:shl($canId, 2), 252))"!][!//
    [!VAR "id3" = "num:i(bit:and(bit:shr($canId, 6), 31))"!][!//
    [!VAR "mask0" = "num:i(0)"!][!//
    [!VAR "mask1" = "num:i(0)"!][!//
    [!VAR "mask2" = "num:i(bit:and(bit:shl($canIdMask, 2), 252))"!][!//
    [!VAR "mask3" = "num:i(bit:and(bit:shr($canIdMask, 6), 31))"!][!//
    [!VAR "frameCtrl" = "num:i(0)"!][!//
  [!ENDIF!][!//
  [!IF "CanTrcvEnablePNMD != 'false'"!][!//
    [!VAR "frameCtrl" = "num:i(bit:or($frameCtrl, 64))"!][!//
  [!ENDIF!][!//
  [!VAR "frameCtrl" = "num:i(bit:or($frameCtrl, bit:and($dlc, 15)))"!][!//
  { /* [!"$chIdx"!] */ [!"$baudCode"!]u  /* (=[!"$baudKbps"!] KBit/s) */, 0x[!"text:toupper(substring-after(num:inttohex($id0, 2), '0x'))"!]u  /* (CanId = 0x[!"text:toupper(substring-after(num:inttohex($canId, 8), '0x'))"!]u) */, 0x[!"text:toupper(substring-after(num:inttohex($id1, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($id2, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($id3, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($mask0, 2), '0x'))"!]u  /* (MASK=0x[!"text:toupper(substring-after(num:inttohex($canIdMask, 8), '0x'))"!]u) */, 0x[!"text:toupper(substring-after(num:inttohex($mask1, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($mask2, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($mask3, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($frameCtrl, 2), '0x'))"!]u }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_PnEnabledType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnEnabled[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     PnEnabled  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvPartialNetwork) and CanTrcvPartialNetwork/CanTrcvPnEnabled = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_PnPayloadCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_PnPayloadCfg[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    DataMask0  DataMask1  DataMask2  DataMask3  DataMask4  DataMask5  DataMask6  DataMask7 */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "dm0" = "num:i(0)"!][!VAR "dm1" = "num:i(0)"!][!VAR "dm2" = "num:i(0)"!][!VAR "dm3" = "num:i(0)"!][!//
  [!VAR "dm4" = "num:i(0)"!][!VAR "dm5" = "num:i(0)"!][!VAR "dm6" = "num:i(0)"!][!VAR "dm7" = "num:i(0)"!][!//
  [!VAR "dlc" = "num:i(8)"!][!//
  [!IF "node:exists(CanTrcvPartialNetwork) and string-length(string(CanTrcvPartialNetwork/CanTrcvPnFrameDlc)) > 0"!][!//
    [!VAR "dlc" = "num:i(CanTrcvPartialNetwork/CanTrcvPnFrameDlc)"!][!//
  [!ENDIF!][!//
  [!VAR "dmOffset" = "num:i(0)"!][!//
  [!IF "node:exists(CanTrcvPartialNetwork) and $dlc > 0 and $dlc <= 8"!][!//
    [!VAR "dmOffset" = "num:i(8 - $dlc)"!][!//
  [!ENDIF!][!//
  [!LOOP "CanTrcvPartialNetwork/CanTrcvPnFrameDataMaskSpec/*"!][!//
    [!VAR "dmIdx" = "num:i(num:i(CanTrcvPnFrameDataMaskIndex) + $dmOffset)"!][!//
    [!VAR "dmVal" = "num:i(bit:and(num:i(CanTrcvPnFrameDataMask), 255))"!][!//
    [!IF "$dmIdx = 0"!][!VAR "dm0" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 1"!][!VAR "dm1" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 2"!][!VAR "dm2" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 3"!][!VAR "dm3" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 4"!][!VAR "dm4" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 5"!][!VAR "dm5" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 6"!][!VAR "dm6" = "$dmVal"!][!//
    [!ELSEIF "$dmIdx = 7"!][!VAR "dm7" = "$dmVal"!][!//
    [!ENDIF!][!//
  [!ENDLOOP!][!//
  { /* [!"$chIdx"!] */ 0x[!"text:toupper(substring-after(num:inttohex($dm0, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm1, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm2, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm3, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm4, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm5, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm6, 2), '0x'))"!]u, 0x[!"text:toupper(substring-after(num:inttohex($dm7, 2), '0x'))"!]u }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_SpiChannelCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiChannelCfg[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanTrcvSpiChRWData_0             CanTrcvSpiChRWData_1             CanTrcvSpiChRWData_2             CanTrcvSpiChRWData_3            */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "spiCh0" = "'0xFFu'"!][!VAR "spiCh1" = "'0xFFu'"!][!VAR "spiCh2" = "'0xFFu'"!][!VAR "spiCh3" = "'0xFFu'"!][!//
  [!VAR "foundLarge" = "'false'"!][!//
  [!LOOP "CanTrcvAccess/CanTrcvSpiSequence/CanTrcvSpiSequenceAccess/*"!][!//
    [!IF "$foundLarge = 'false' and (CanTrcvSpiSequenceIdentifier = 'SeqRWDataLarge' or node:name(.) = 'SeqRWDataLarge')"!][!//
      [!VAR "foundLarge" = "'true'"!][!//
      [!IF "node:exists(CanTrcvSpiSequenceName) and node:refvalid(CanTrcvSpiSequenceName)"!][!//
        [!VAR "spiChIdx" = "num:i(0)"!][!//
        [!LOOP "node:ref(CanTrcvSpiSequenceName)/SpiJobAssignment/*"!][!//
          [!IF "node:refvalid(.)"!][!//
            [!LOOP "node:order(node:ref(.)/SpiChannelList/*, 'SpiChannelIndex')"!][!//
              [!IF "node:exists(SpiChannelAssignment) and node:refvalid(SpiChannelAssignment)"!][!//
                [!VAR "spiChSym" = "concat('SpiConf_SpiChannel_', node:name(node:ref(SpiChannelAssignment)))"!][!//
                [!IF "$spiChIdx = 0"!][!VAR "spiCh0" = "$spiChSym"!][!//
                [!ELSEIF "$spiChIdx = 1"!][!VAR "spiCh1" = "$spiChSym"!][!//
                [!ELSEIF "$spiChIdx = 2"!][!VAR "spiCh2" = "$spiChSym"!][!//
                [!ELSEIF "$spiChIdx = 3"!][!VAR "spiCh3" = "$spiChSym"!][!//
                [!ENDIF!][!//
                [!VAR "spiChIdx" = "num:i($spiChIdx + 1)"!][!//
              [!ENDIF!][!//
            [!ENDLOOP!][!//
          [!ENDIF!][!//
        [!ENDLOOP!][!//
      [!ENDIF!][!//
    [!ENDIF!][!//
  [!ENDLOOP!][!//
  { /* [!"$chIdx"!] */ [!"$spiCh0"!], [!"$spiCh1"!], [!"$spiCh2"!], [!"$spiCh3"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_SpiSequenceCfgType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_SpiSequenceCfg[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanTrcvSeqRWDataLarge                  CanTrcvSeqRWDataMedium                  CanTrcvSeqRWDataNormal                 */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "seqL" = "'0xFFu'"!][!VAR "seqM" = "'0xFFu'"!][!VAR "seqN" = "'0xFFu'"!][!//
  [!LOOP "CanTrcvAccess/CanTrcvSpiSequence/CanTrcvSpiSequenceAccess/*"!][!//
    [!VAR "seqId" = "node:value(CanTrcvSpiSequenceIdentifier)"!][!//
    [!IF "string-length(string($seqId)) = 0"!][!VAR "seqId" = "node:name(.)"!][!ENDIF!][!//
    [!IF "node:exists(CanTrcvSpiSequenceName) and node:refvalid(CanTrcvSpiSequenceName)"!][!//
      [!VAR "seqSym" = "concat('SpiConf_SpiSequence_', node:name(node:ref(CanTrcvSpiSequenceName)))"!][!//
      [!IF "$seqId = 'SeqRWDataLarge'"!][!VAR "seqL" = "$seqSym"!][!//
      [!ELSEIF "$seqId = 'SeqRWDataMedium'"!][!VAR "seqM" = "$seqSym"!][!//
      [!ELSEIF "$seqId = 'SeqRWDataNormal'"!][!VAR "seqN" = "$seqSym"!][!//
      [!ENDIF!][!//
    [!ENDIF!][!//
  [!ENDLOOP!][!//
  { /* [!"$chIdx"!] */ [!"$seqL"!], [!"$seqM"!], [!"$seqN"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_WakeupByBusUsedType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupByBusUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupByBusUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvWakeupByBusUsed = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1145_START_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1145_WakeupSourceType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WakeupSource[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupSource  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvWakeupSourceRef) and node:refvalid(CanTrcvWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvWakeupSourceRef))"!])[!ELSE!]0x00u[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1145_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TJA1145_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1145_WuSrcPorType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcPor[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcPor  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvPorWakeupSourceRef) and node:refvalid(CanTrcvPorWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvPorWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1145_WuSrcSyserrType, CANTRCV_30_TJA1145_CONST) CanTrcv_30_Tja1145_WuSrcSyserr[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcSyserr  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvSyserrWakeupSourceRef) and node:refvalid(CanTrcvSyserrWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvSyserrWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1145_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
[!ENDSELECT!][!//
