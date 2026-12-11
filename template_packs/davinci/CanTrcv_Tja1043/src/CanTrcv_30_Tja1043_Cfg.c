[!SELECT "as:modconf('CanTrcv')[1]"!][!//
[!IF "not(node:exists(CanTrcvGeneral))"!][!ERROR "CanTrcvGeneral container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!IF "not(node:exists(CanTrcvConfigSet))"!][!ERROR "CanTrcvConfigSet container is missing in CanTrcv configuration"!][!ENDIF!][!//
[!VAR "channelCount" = "num:i(count(CanTrcvConfigSet/CanTrcvChannel/*))"!][!//
[!VAR "useIcu" = "'STD_OFF'"!][!//
[!VAR "useExtendedWuSrc" = "'STD_OFF'"!][!//
[!VAR "hasAnyWakeupSource" = "'false'"!][!//
[!VAR "sweTimerUsedActive" = "'STD_OFF'"!][!//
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
  [!VAR "chVariant" = "'0'"!][!//
  [!IF "CanTrcvHardwareVariantGroup = 'TLE9252_REFERENCE_GROUP'"!][!//
    [!VAR "chVariant" = "'1'"!][!//
  [!ENDIF!][!//
  [!IF "node:exists(CanTrcvSweTimerUsed) and $chVariant = '0'"!][!//
    [!VAR "sweTimerUsedActive" = "'STD_ON'"!][!//
  [!ENDIF!][!//
[!ENDLOOP!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTrcv_30_Tja1043_Cfg.c
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

/* PRQA S 0777 EOF */ /* MD_MSR_Rule5.1 */
/* PRQA S 0779 EOF */ /* MD_MSR_Rule5.2 */

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "CanTrcv_30_Tja1043.h"

/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#if (DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MAJOR_VERSION != 0x03u)
# error "CanTrcv_30_Tja1043_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MAJOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MINOR_VERSION != 0x04u)
# error "CanTrcv_30_Tja1043_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_MINOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_PATCH_VERSION != 0x01u)
# error "CanTrcv_30_Tja1043_Cfg.c : Incompatible DRVTRANS_CAN_30_TJA1043_GENTOOL_CFG5_PATCH_VERSION in generated File!"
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
  CanTrcv_30_Tja1043_Channel
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1043_ChannelType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_Channel[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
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
CONST(CanTrcv_30_Tja1043_ChannelUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_ChannelUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     ChannelUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvChannelUsed = 'false'"!]FALSE[!ELSE!]TRUE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1043_DioConfigurationType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_DioConfiguration[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     PinENOfDioConfiguration            PinERROfDioConfiguration            PinRXDOfDioConfiguration            PinSTBOfDioConfiguration */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "pinEn" = "'0xFFu'"!][!VAR "pinErr" = "'0xFFu'"!][!VAR "pinRxd" = "'0xFFu'"!][!VAR "pinStb" = "'0xFFu'"!][!//
  [!IF "node:exists(CanTrcvAccess/CanTrcvDioAccess)"!][!//
    [!LOOP "CanTrcvAccess/CanTrcvDioAccess/CanTrcvDioChannelAccess/*"!][!//
      [!VAR "ifName" = "string(CanTrcvHardwareInterfaceName)"!][!//
      [!IF "string-length($ifName) = 0"!][!VAR "ifName" = "node:name(.)"!][!ENDIF!][!//
      [!IF "node:exists(CanTrcvDioSymNameRef) and node:refvalid(CanTrcvDioSymNameRef)"!][!//
        [!VAR "dioSym" = "concat('DioConf_DioChannel_', node:name(node:ref(CanTrcvDioSymNameRef)))"!][!//
        [!IF "$ifName = 'PinEN'"!][!VAR "pinEn" = "$dioSym"!][!ELSEIF "$ifName = 'PinERR'"!][!VAR "pinErr" = "$dioSym"!][!ELSEIF "$ifName = 'PinRXD'"!][!VAR "pinRxd" = "$dioSym"!][!ELSEIF "$ifName = 'PinSTB'"!][!VAR "pinStb" = "$dioSym"!][!ENDIF!][!//
      [!ENDIF!][!//
    [!ENDLOOP!][!//
  [!ENDIF!][!//
  { /* [!"$chIdx"!] */ [!"$pinEn"!], [!"$pinErr"!], [!"$pinRxd"!], [!"$pinStb"!] }[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1043_Hw_VariantGroupType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_Hw_VariantGroup[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     Hw_VariantGroup  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!IF "CanTrcvHardwareVariantGroup = 'TLE9252_REFERENCE_GROUP'"!][!//
  /* [!"$chIdx"!] */ 0x01u  /* Tle9252 Reference Group */[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
  [!ELSE!][!//
  /* [!"$chIdx"!] */ 0x00u  /* Tja1043 Reference Group */[!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
  [!ENDIF!][!//
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1043_SweTimerUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_SweTimerUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     SweTimerUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  [!VAR "chVariant" = "'0'"!][!//
  [!IF "CanTrcvHardwareVariantGroup = 'TLE9252_REFERENCE_GROUP'"!][!//
    [!VAR "chVariant" = "'1'"!][!//
  [!ENDIF!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvSweTimerUsed) and CanTrcvSweTimerUsed = 'true' and $chVariant = '0'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1043_WakeupByBusUsedType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupByBusUsed[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupByBusUsed  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "CanTrcvWakeupByBusUsed = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WakeupSource
**********************************************************************************************************************/
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1043_START_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1043_WakeupSourceType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WakeupSource[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupSource  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvWakeupSourceRef) and node:refvalid(CanTrcvWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvWakeupSourceRef))"!])[!ELSE!]0x00u[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
[!IF "$hasAnyWakeupSource = 'true'"!][!//
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
[!ELSE!][!//
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_8BIT
[!ENDIF!][!//
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "$useExtendedWuSrc = 'STD_ON'"!][!//
/**********************************************************************************************************************
  CanTrcv_30_Tja1043_WuSrcPor
**********************************************************************************************************************/
#define CANTRCV_30_TJA1043_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tja1043_WuSrcPorType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcPor[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcPor  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvPorWakeupSourceRef) and node:refvalid(CanTrcvPorWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvPorWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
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
CONST(CanTrcv_30_Tja1043_WuSrcSyserrType, CANTRCV_30_TJA1043_CONST) CanTrcv_30_Tja1043_WuSrcSyserr[[!"$channelCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WuSrcSyserr  */
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "node:order(CanTrcvConfigSet/CanTrcvChannel/*, 'CanTrcvChannelId')"!][!//
  /* [!"$chIdx"!] */ [!IF "node:exists(CanTrcvSyserrWakeupSourceRef) and node:refvalid(CanTrcvSyserrWakeupSourceRef)"!]((EcuM_WakeupSourceType)1u << EcuMConf_EcuMWakeupSource_[!"node:name(node:ref(CanTrcvSyserrWakeupSourceRef))"!])[!ELSE!]((EcuM_WakeupSourceType)0x00u)[!ENDIF!][!IF "$chIdx < ($channelCount - 1)"!],[!ENDIF!]
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
};
#define CANTRCV_30_TJA1043_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
[!ENDSELECT!][!//
