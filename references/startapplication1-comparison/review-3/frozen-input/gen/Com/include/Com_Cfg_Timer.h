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

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_AutoReloadOfComTimerInfoType, COM_CODE) Com_IsAutoReloadOfComTimerInfo(Com_ComTimerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleIdxOfComTimerInfoType, COM_CODE) Com_GetEventCalloutDestHandleIdxOfComTimerInfo(Com_ComTimerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleOfComTimerInfoType, COM_CODE) Com_GetEventCalloutDestHandleOfComTimerInfo(Com_ComTimerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleUsedOfComTimerInfoType, COM_CODE) Com_IsEventCalloutDestHandleUsedOfComTimerInfo(Com_ComTimerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InitValueOfComTimerInfoType, COM_CODE) Com_GetInitValueOfComTimerInfo(Com_ComTimerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_StartValueOfComTimerInfoType, COM_CODE) Com_GetStartValueOfComTimerInfo(Com_ComTimerInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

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
  return (Com_TimerCounterValueType) (Com_GetTimerCounterValueOfPCConfig()[(Index)]);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_AutoReloadOfComTimerInfoType, COM_CODE) Com_IsAutoReloadOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_AutoReloadOfComTimerInfoType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleIdxOfComTimerInfoType, COM_CODE) Com_GetEventCalloutDestHandleIdxOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCalloutDestHandleIdxOfComTimerInfoType) ((Com_EventCalloutDestHandleIdxOfComTimerInfoType)((Index)));
}
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleOfComTimerInfoType, COM_CODE) Com_GetEventCalloutDestHandleOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCalloutDestHandleOfComTimerInfoType) COM_RXTOUTINFO_EVENTCALLOUTDESTHANDLEOFCOMTIMERINFO;
}
COM_LOCAL_INLINE FUNC(Com_EventCalloutDestHandleUsedOfComTimerInfoType, COM_CODE) Com_IsEventCalloutDestHandleUsedOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCalloutDestHandleUsedOfComTimerInfoType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_InitValueOfComTimerInfoType, COM_CODE) Com_GetInitValueOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueOfComTimerInfoType) 201u;
}
COM_LOCAL_INLINE FUNC(Com_StartValueOfComTimerInfoType, COM_CODE) Com_GetStartValueOfComTimerInfo(Com_ComTimerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartValueOfComTimerInfoType) 6u;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
  Com_GetTimerCounterValueOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAutoReloadOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleIdxOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCalloutDestHandleUsedOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartValueOfComTimerInfo(void)
{
  return (boolean) (TRUE != FALSE);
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
  return (boolean) (TRUE != FALSE);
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
  return (boolean) (TRUE != FALSE);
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
  Com_GetTimerCounterValueOfPCConfig()[(Index)]++;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTimerCounterValue(Com_TimerCounterValueIterType Index)
{
  Com_GetTimerCounterValueOfPCConfig()[(Index)]--;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
  Com_SetTimerCounterValue(Index, (Com_GetTimerCounterValueOfPCConfig()[(Index)] + Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTimerCounterValue(Com_TimerCounterValueIterType Index, Com_TimerCounterValueType Value)
{
  Com_SetTimerCounterValue(Index, (Com_GetTimerCounterValueOfPCConfig()[(Index)] - Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TIMER_H */
