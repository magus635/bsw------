[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'rx'"!][!//
[!VAR "_hasTout" = "num:i($g_RxTOutCount) > 0"!][!//
[!VAR "_timerSpecs" = "concat(
  'AutoReloadOfComTimerInfo|Com_AutoReloadOfComTimerInfoType|Com_IsAutoReloadOfComTimerInfo|Com_ComTimerInfoIterType Index~',
  'EventCalloutDestHandleIdxOfComTimerInfo|Com_EventCalloutDestHandleIdxOfComTimerInfoType|Com_GetEventCalloutDestHandleIdxOfComTimerInfo|Com_ComTimerInfoIterType Index~',
  'EventCalloutDestHandleOfComTimerInfo|Com_EventCalloutDestHandleOfComTimerInfoType|Com_GetEventCalloutDestHandleOfComTimerInfo|Com_ComTimerInfoIterType Index~',
  'EventCalloutDestHandleUsedOfComTimerInfo|Com_EventCalloutDestHandleUsedOfComTimerInfoType|Com_IsEventCalloutDestHandleUsedOfComTimerInfo|Com_ComTimerInfoIterType Index~',
  'InitValueOfComTimerInfo|Com_InitValueOfComTimerInfoType|Com_GetInitValueOfComTimerInfo|Com_ComTimerInfoIterType Index~',
  'StartValueOfComTimerInfo|Com_StartValueOfComTimerInfoType|Com_GetStartValueOfComTimerInfo|Com_ComTimerInfoIterType Index')"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_Timer.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TIMER_H)
# define COM_CFG_TIMER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfComTimerInfoType, COM_CODE) Com_GetSizeOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTimerCounterValueType, COM_CODE) Com_GetSizeOfTimerCounterValue(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TimerCounterValueType, COM_CODE) Com_GetTimerCounterValue(Com_TimerCounterValueIterType Index);
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAutoReloadOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleIdxOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleUsedOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartValueOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTimerCounterValue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimerCounterValue(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxPduInfoEventCalloutDestHandleOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxTOutInfoEventCalloutDestHandleOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxTOutInfoEventCalloutDestHandleOfComTimerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoEventCalloutDestHandleOfComTimerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTimerCounterValue(Com_TimerCounterValueIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTimerCounterValue(Com_TimerCounterValueIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfComTimerInfoType, COM_CODE) Com_GetSizeOfComTimerInfo(void)
{
  return (Com_SizeOfComTimerInfoType) Com_GetSizeOfComTimerInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTimerCounterValueType, COM_CODE) Com_GetSizeOfTimerCounterValue(void)
{
  return (Com_SizeOfTimerCounterValueType) Com_GetSizeOfTimerCounterValueOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TimerCounterValueType, COM_CODE) Com_GetTimerCounterValue(Com_TimerCounterValueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasTout"!][!//
  return (Com_TimerCounterValueType) (Com_GetTimerCounterValueOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TimerCounterValueType) (0u);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_timerSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
[!IF "$_hasTout"!][!//
  Com_GetTimerCounterValueOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAutoReloadOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleIdxOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleUsedOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartValueOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTimerCounterValue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimerCounterValue(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxPduInfoEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxTOutInfoEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxTOutInfoEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) ([!IF "$_hasTout"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTimerCounterValue(Com_TimerCounterValueIterType Index)
{
[!IF "$_hasTout"!][!//
  Com_GetTimerCounterValueOfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTimerCounterValue(Com_TimerCounterValueIterType Index)
{
[!IF "$_hasTout"!][!//
  Com_GetTimerCounterValueOfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
[!IF "$_hasTout"!][!//
  Com_SetTimerCounterValue(Index, (Com_GetTimerCounterValueOfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
[!IF "$_hasTout"!][!//
  Com_SetTimerCounterValue(Index, (Com_GetTimerCounterValueOfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TIMER_H */
[!ENDCODE!][!//
