[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'rx'"!][!//
[!VAR "_hasTout" = "num:i($g_RxTOutCount) > 0"!][!//
[!VAR "_rtNotifSz" = "num:i(number(substring-before(substring-after($g_Sizes, '|ReportingRxTimeoutNotificationInd='), '|')))"!][!//
[!VAR "_hasRtNotif" = "num:i($_rtNotifSz) > 0"!][!//
[!VAR "_rtSpecs" = "concat(
  'ComTimerInfoIdxOfRxTOutInfo|Com_ComTimerInfoIdxOfRxTOutInfoType|Com_GetComTimerInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'MainFunctionRxStructIdxOfRxTOutInfo|Com_MainFunctionRxStructIdxOfRxTOutInfoType|Com_GetMainFunctionRxStructIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType|Com_IsReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'RxPduInfoIdxOfRxTOutInfo|Com_RxPduInfoIdxOfRxTOutInfoType|Com_GetRxPduInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index')"!][!//
[!VAR "_rtSpecsPre" = "concat(
  'ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType|Com_IsReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ComTimerInfoIdxOfRxTOutInfo|Com_ComTimerInfoIdxOfRxTOutInfoType|Com_GetComTimerInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'MainFunctionRxStructIdxOfRxTOutInfo|Com_MainFunctionRxStructIdxOfRxTOutInfoType|Com_GetMainFunctionRxStructIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'RxPduInfoIdxOfRxTOutInfo|Com_RxPduInfoIdxOfRxTOutInfoType|Com_GetRxPduInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index')"!][!//
[!VAR "_rtSpecsIdx" = "concat(
  'ComTimerInfoIdxOfRxTOutInfo|Com_ComTimerInfoIdxOfRxTOutInfoType|Com_GetComTimerInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'MainFunctionRxStructIdxOfRxTOutInfo|Com_MainFunctionRxStructIdxOfRxTOutInfoType|Com_GetMainFunctionRxStructIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType|Com_IsReportingRxTimeoutNotificationIndUsedOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'RxPduInfoIdxOfRxTOutInfo|Com_RxPduInfoIdxOfRxTOutInfoType|Com_GetRxPduInfoIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index')"!][!//
[!VAR "_rtSpecsNotif" = "concat(
  'ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index~',
  'ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType|Com_GetReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo|Com_RxTOutInfoIterType Index')"!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxTimeoutNotificationIndUsedOfRxTOutInfo'"!][!VAR "_rtNotifUsedSw" = "$g_F_Sw"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_RxDlMon.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_RXDLMON_H)
# define COM_CFG_RXDLMON_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoReplaceSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduDmStateType, COM_CODE) Com_GetSizeOfRxPduDmState(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoType, COM_CODE) Com_GetSizeOfRxTOutInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetReportingRxTimeoutNotificationInd(Com_ReportingRxTimeoutNotificationIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndType, COM_CODE) Com_GetRxAccessInfoReplaceSigInd(Com_RxAccessInfoReplaceSigIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduDmStateType, COM_CODE) Com_GetRxPduDmState(Com_RxPduDmStateIterType Index);
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_rtSpecsNotif", "wantInStruct" = "'true'"!][!//
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_rtSpecsIdx", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType, COM_CODE) Com_IsRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_rtSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_rtSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxPduDmState(Com_RxPduDmStateIterType Index, Com_RxPduDmStateType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduDmState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduDmState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingRxTimeoutNotificationInd(void)
{
  return (Com_SizeOfReportingRxTimeoutNotificationIndType) Com_GetSizeOfReportingRxTimeoutNotificationIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoReplaceSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoReplaceSigInd(void)
{
  return (Com_SizeOfRxAccessInfoReplaceSigIndType) Com_GetSizeOfRxAccessInfoReplaceSigIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduDmStateType, COM_CODE) Com_GetSizeOfRxPduDmState(void)
{
  return (Com_SizeOfRxPduDmStateType) Com_GetSizeOfRxPduDmStateOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoType, COM_CODE) Com_GetSizeOfRxTOutInfo(void)
{
  return (Com_SizeOfRxTOutInfoType) Com_GetSizeOfRxTOutInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetReportingRxTimeoutNotificationInd(Com_ReportingRxTimeoutNotificationIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasRtNotif"!][!//
  return (Com_ReportingRxTimeoutNotificationIndType) (Com_GetReportingRxTimeoutNotificationIndOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_ReportingRxTimeoutNotificationIndType) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndType, COM_CODE) Com_GetRxAccessInfoReplaceSigInd(Com_RxAccessInfoReplaceSigIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxPduDmStateType, COM_CODE) Com_GetRxPduDmState(Com_RxPduDmStateIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasTout"!][!//
  return (Com_RxPduDmStateType) (Com_GetRxPduDmStateOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxPduDmStateType) (0u);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_rtSpecsNotif", "wantInStruct" = "'true'"!][!//
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_rtSpecsIdx", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType, COM_CODE) Com_IsRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType) ((FALSE) != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_rtSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_rtSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxPduDmState(Com_RxPduDmStateIterType Index, Com_RxPduDmStateType Value)
{
[!IF "$_hasTout"!][!//
  Com_GetRxPduDmStateOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationInd(void)
{
  return (boolean) ([!IF "$_hasRtNotif"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigInd(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduDmState(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout and $_hasRtNotif"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout and $_hasRtNotif"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout and $_hasRtNotif"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxTOutInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingRxTimeoutNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoReplaceSigInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduDmState(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_RXDLMON_H */
[!ENDCODE!][!//
