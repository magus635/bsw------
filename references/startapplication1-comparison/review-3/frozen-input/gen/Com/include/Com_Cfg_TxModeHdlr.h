/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_TxModeHdlr.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TXMODEHDLR_H)
# define COM_CFG_TXMODEHDLR_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCurrentTxModeType, COM_CODE) Com_GetSizeOfCurrentTxMode(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxModeFalseType, COM_CODE) Com_GetSizeOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxModeTrueType, COM_CODE) Com_GetSizeOfTxModeTrue(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CurrentTxModeType, COM_CODE) Com_IsCurrentTxMode(Com_CurrentTxModeIterType Index);
COM_LOCAL_INLINE FUNC(Com_TimePeriodOfTxModeFalseType, COM_CODE) Com_GetTimePeriodOfTxModeFalse(Com_TxModeFalseIterType Index);
COM_LOCAL_INLINE FUNC(Com_TimePeriodOfTxModeTrueType, COM_CODE) Com_GetTimePeriodOfTxModeTrue(Com_TxModeTrueIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DirectOfTxModeFalseType, COM_CODE) Com_IsDirectOfTxModeFalse(Com_TxModeFalseIterType Index);
COM_LOCAL_INLINE FUNC(Com_PeriodicOfTxModeFalseType, COM_CODE) Com_IsPeriodicOfTxModeFalse(Com_TxModeFalseIterType Index);
COM_LOCAL_INLINE FUNC(Com_TimeOffsetOfTxModeFalseType, COM_CODE) Com_GetTimeOffsetOfTxModeFalse(Com_TxModeFalseIterType Index);
COM_LOCAL_INLINE FUNC(Com_DirectOfTxModeTrueType, COM_CODE) Com_IsDirectOfTxModeTrue(Com_TxModeTrueIterType Index);
COM_LOCAL_INLINE FUNC(Com_PeriodicOfTxModeTrueType, COM_CODE) Com_IsPeriodicOfTxModeTrue(Com_TxModeTrueIterType Index);
COM_LOCAL_INLINE FUNC(Com_TimeOffsetOfTxModeTrueType, COM_CODE) Com_GetTimeOffsetOfTxModeTrue(Com_TxModeTrueIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCurrentTxMode(Com_CurrentTxModeIterType Index, Com_CurrentTxModeType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCurrentTxMode(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCurrentTxMode(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxModeTrue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeFalse(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeTrue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeTrue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeTrue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeTrue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeTrue(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCurrentTxModeType, COM_CODE) Com_GetSizeOfCurrentTxMode(void)
{
  return (Com_SizeOfCurrentTxModeType) Com_GetSizeOfCurrentTxModeOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxModeFalseType, COM_CODE) Com_GetSizeOfTxModeFalse(void)
{
  return (Com_SizeOfTxModeFalseType) Com_GetSizeOfTxModeFalseOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxModeTrueType, COM_CODE) Com_GetSizeOfTxModeTrue(void)
{
  return (Com_SizeOfTxModeTrueType) Com_GetSizeOfTxModeTrueOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CurrentTxModeType, COM_CODE) Com_IsCurrentTxMode(Com_CurrentTxModeIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CurrentTxModeType) ((Com_GetCurrentTxModeOfPCConfig()[(Index)]) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TimePeriodOfTxModeFalseType, COM_CODE) Com_GetTimePeriodOfTxModeFalse(Com_TxModeFalseIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TimePeriodOfTxModeFalseType) (Com_GetTxModeFalseOfPCConfig()[(Index)].TimePeriodOfTxModeFalse);
}
COM_LOCAL_INLINE FUNC(Com_TimePeriodOfTxModeTrueType, COM_CODE) Com_GetTimePeriodOfTxModeTrue(Com_TxModeTrueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TimePeriodOfTxModeTrueType) (Com_GetTxModeTrueOfPCConfig()[(Index)].TimePeriodOfTxModeTrue);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DirectOfTxModeFalseType, COM_CODE) Com_IsDirectOfTxModeFalse(Com_TxModeFalseIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DirectOfTxModeFalseType) (((FALSE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_PeriodicOfTxModeFalseType, COM_CODE) Com_IsPeriodicOfTxModeFalse(Com_TxModeFalseIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PeriodicOfTxModeFalseType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TimeOffsetOfTxModeFalseType, COM_CODE) Com_GetTimeOffsetOfTxModeFalse(Com_TxModeFalseIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TimeOffsetOfTxModeFalseType) 1u;
}
COM_LOCAL_INLINE FUNC(Com_DirectOfTxModeTrueType, COM_CODE) Com_IsDirectOfTxModeTrue(Com_TxModeTrueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DirectOfTxModeTrueType) (((FALSE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_PeriodicOfTxModeTrueType, COM_CODE) Com_IsPeriodicOfTxModeTrue(Com_TxModeTrueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PeriodicOfTxModeTrueType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TimeOffsetOfTxModeTrueType, COM_CODE) Com_GetTimeOffsetOfTxModeTrue(Com_TxModeTrueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TimeOffsetOfTxModeTrueType) 1u;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCurrentTxMode(Com_CurrentTxModeIterType Index, Com_CurrentTxModeType Value)
{
  Com_GetCurrentTxModeOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCurrentTxMode(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCurrentTxMode(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeFalse(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeTrue(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TXMODEHDLR_H */
