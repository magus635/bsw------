[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'tx'"!][!//
[!VAR "_hasTx" = "num:i($g_TxPduCount) > 0"!][!//
[!VAR "_tmfSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxModeFalse='), '|')))"!][!//
[!VAR "_tmtSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxModeTrue='), '|')))"!][!//
[!VAR "_hasTmf" = "num:i($_tmfSize) > 0"!][!//
[!VAR "_hasTmt" = "num:i($_tmtSize) > 0"!][!//
[!VAR "_tmSpecs" = "concat(
  'DirectOfTxModeFalse|Com_DirectOfTxModeFalseType|Com_IsDirectOfTxModeFalse|Com_TxModeFalseIterType Index~',
  'PeriodicOfTxModeFalse|Com_PeriodicOfTxModeFalseType|Com_IsPeriodicOfTxModeFalse|Com_TxModeFalseIterType Index~',
  'TimeOffsetOfTxModeFalse|Com_TimeOffsetOfTxModeFalseType|Com_GetTimeOffsetOfTxModeFalse|Com_TxModeFalseIterType Index~',
  'TimePeriodOfTxModeFalse|Com_TimePeriodOfTxModeFalseType|Com_GetTimePeriodOfTxModeFalse|Com_TxModeFalseIterType Index~',
  'DirectOfTxModeTrue|Com_DirectOfTxModeTrueType|Com_IsDirectOfTxModeTrue|Com_TxModeTrueIterType Index~',
  'PeriodicOfTxModeTrue|Com_PeriodicOfTxModeTrueType|Com_IsPeriodicOfTxModeTrue|Com_TxModeTrueIterType Index~',
  'TimeOffsetOfTxModeTrue|Com_TimeOffsetOfTxModeTrueType|Com_GetTimeOffsetOfTxModeTrue|Com_TxModeTrueIterType Index~',
  'TimePeriodOfTxModeTrue|Com_TimePeriodOfTxModeTrueType|Com_GetTimePeriodOfTxModeTrue|Com_TxModeTrueIterType Index')"!][!//
[!ENDNOCODE!][!//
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
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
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
[!IF "$_hasTx"!][!//
  return (Com_CurrentTxModeType) ((Com_GetCurrentTxModeOfPCConfig()[(Index)]) != FALSE);
[!ELSE!][!//
  return (Com_CurrentTxModeType) ((FALSE) != FALSE);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_tmSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCurrentTxMode(Com_CurrentTxModeIterType Index, Com_CurrentTxModeType Value)
{
[!IF "$_hasTx"!][!//
  Com_GetCurrentTxModeOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCurrentTxMode(void)
{
  return (boolean) ([!IF "$_hasTx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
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
  return (boolean) ([!IF "$_hasTmf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeFalse(void)
{
  return (boolean) ([!IF "$_hasTmf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeFalse(void)
{
  return (boolean) ([!IF "$_hasTmf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeFalse(void)
{
  return (boolean) ([!IF "$_hasTmf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeFalse(void)
{
  return (boolean) ([!IF "$_hasTmf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeTrue(void)
{
  return (boolean) ([!IF "$_hasTmt"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectOfTxModeTrue(void)
{
  return (boolean) ([!IF "$_hasTmt"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPeriodicOfTxModeTrue(void)
{
  return (boolean) ([!IF "$_hasTmt"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimeOffsetOfTxModeTrue(void)
{
  return (boolean) ([!IF "$_hasTmt"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTimePeriodOfTxModeTrue(void)
{
  return (boolean) ([!IF "$_hasTmt"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TXMODEHDLR_H */
[!ENDCODE!][!//
