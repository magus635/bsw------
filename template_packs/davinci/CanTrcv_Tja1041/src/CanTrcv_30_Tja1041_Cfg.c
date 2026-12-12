[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "wakePinUsed" = "'STD_OFF'"!][!//
[!LOOP "CanTrcvConfigSet/CanTrcvChannel/*"!][!//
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
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTrcv_30_Tja1041_Cfg.c
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

/* PRQA S 0777 EOF */ /* MD_MSR_Rule5.1 */
/* PRQA S 0779 EOF */ /* MD_MSR_Rule5.2 */

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "CanTrcv_30_Tja1041.h"

/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#if (DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MAJOR_VERSION != 0x03u)
# error "CanTrcv_30_Tja1041_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MAJOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MINOR_VERSION != 0x02u)
# error "CanTrcv_30_Tja1041_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_MINOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_PATCH_VERSION != 0x00u)
# error "CanTrcv_30_Tja1041_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1041_GENTOOL_CFG5_PATCH_VERSION in generated File!"
#endif


/**********************************************************************************************************************
    ADDITIONAL (HW SPECIFIC)
**********************************************************************************************************************/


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
  CanTrcv_30_Tja1041_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1041_ChannelType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_Channel[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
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
CONST(CanTrcv_30_Tja1041_ChannelUsedType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_ChannelUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     ChannelUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvChannelUsed = 'false'"!]FALSE[!ELSE!]TRUE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1041_DioConfigurationType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_DioConfiguration[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!IF "$wakePinUsed = 'STD_ON'"!][!//
  /* Index     PinENOfDioConfiguration            PinERROfDioConfiguration            PinSTBOfDioConfiguration            PinWAKEOfDioConfiguration */
[!ELSE!][!//
  /* Index     PinENOfDioConfiguration            PinERROfDioConfiguration            PinSTBOfDioConfiguration */
[!ENDIF!][!//
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "pinEn" = "'0xFFu'"!][!VAR "pinErr" = "'0xFFu'"!][!VAR "pinStb" = "'0xFFu'"!][!VAR "pinWake" = "'0xFFu'"!][!//
  [!IF "node:exists(CanTrcvAccess/CanTrcvDioAccess)"!][!//
    [!LOOP "CanTrcvAccess/CanTrcvDioAccess/CanTrcvDioChannelAccess/*"!][!//
      [!VAR "ifName" = "string(CanTrcvHardwareInterfaceName)"!][!//
      [!IF "string-length($ifName) = 0"!][!VAR "ifName" = "node:name(.)"!][!ENDIF!][!//
      [!IF "node:exists(CanTrcvDioSymNameRef) and node:refvalid(CanTrcvDioSymNameRef)"!][!//
        [!VAR "dioSym" = "concat('DioConf_DioChannel_', node:name(node:ref(CanTrcvDioSymNameRef)))"!][!//
        [!IF "$ifName = 'PinEN'"!][!VAR "pinEn" = "$dioSym"!][!ELSEIF "$ifName = 'PinERR'"!][!VAR "pinErr" = "$dioSym"!][!ELSEIF "$ifName = 'PinSTB'"!][!VAR "pinStb" = "$dioSym"!][!ELSEIF "$ifName = 'PinWAKE'"!][!VAR "pinWake" = "$dioSym"!][!ENDIF!][!//
      [!ENDIF!][!//
    [!ENDLOOP!][!//
  [!ENDIF!][!//
  [!IF "$wakePinUsed = 'STD_ON'"!][!//
  { /* [!"$chIdx"!] */ [!"$pinEn"!], [!"$pinErr"!], [!"$pinStb"!], [!"$pinWake"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
  [!ELSE!][!//
  { /* [!"$chIdx"!] */ [!"$pinEn"!], [!"$pinErr"!], [!"$pinStb"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
  [!ENDIF!][!//
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1041_WakeupByBusUsedType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupByBusUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupByBusUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvWakeupByBusUsed = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1041_START_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1041_WakeupSourceType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupSource[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupSource  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvWakeupSourceRef) and node:refvalid(CanTrcvWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvWakeupSourceRef))"!])[!ELSE!]0x00u[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$wakePinUsed = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1041_WakeupWaitTimeFctList
**********************************************************************************************************************/
#define CANTRCV_30_TJA1041_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1041WakeupWaitFunctionType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WakeupWaitTimeFctList[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupWaitTimeFctList  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvWakeupWaitTimeFunction) and string-length(string:trim(node:value(CanTrcvWakeupWaitTimeFunction))) > 0"!][!"string:trim(node:value(CanTrcvWakeupWaitTimeFunction))"!][!ELSE!]NULL_PTR[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1041_WuSrcPorType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcPor[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcPor  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvPorWakeupSourceRef) and node:refvalid(CanTrcvPorWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvPorWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1041_WuSrcSyserrType, CANTRCV_30_TJA1041_CONST) CanTrcv_30_Tja1041_WuSrcSyserr[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcSyserr  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvSyserrWakeupSourceRef) and node:refvalid(CanTrcvSyserrWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvSyserrWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1041_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
[!ENDSELECT!][!//
