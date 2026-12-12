[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'ecuc'"!][!//
[!VAR "_hasRx" = "num:i($g_RxPduCount) > 0"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_RxPduBuffer.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_RXPDUBUFFER_H)
# define COM_CFG_RXPDUBUFFER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfHandleRxPduDeferredType, COM_CODE) Com_GetSizeOfHandleRxPduDeferred(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDefPduBufferType, COM_CODE) Com_GetSizeOfRxDefPduBuffer(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredType, COM_CODE) Com_GetHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferType, COM_CODE) Com_GetRxDefPduBuffer(Com_RxDefPduBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferPtrType, COM_CODE) Com_GetAddrRxDefPduBuffer(Com_RxDefPduBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferred(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfHandleRxPduDeferred(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDefPduBuffer(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDefPduBuffer(Com_RxDefPduBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDefPduBuffer(Com_RxDefPduBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfHandleRxPduDeferredType, COM_CODE) Com_GetSizeOfHandleRxPduDeferred(void)
{
  return (Com_SizeOfHandleRxPduDeferredType) Com_GetSizeOfHandleRxPduDeferredOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDefPduBufferType, COM_CODE) Com_GetSizeOfRxDefPduBuffer(void)
{
  return (Com_SizeOfRxDefPduBufferType) Com_GetSizeOfRxDefPduBufferOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredType, COM_CODE) Com_GetHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasRx"!][!//
  return (Com_HandleRxPduDeferredType) (Com_GetHandleRxPduDeferredOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_HandleRxPduDeferredType) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferType, COM_CODE) Com_GetRxDefPduBuffer(Com_RxDefPduBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasRx"!][!//
  return (Com_RxDefPduBufferType) (Com_GetRxDefPduBufferOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxDefPduBufferType) (0u);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value)
{
[!IF "$_hasRx"!][!//
  Com_GetHandleRxPduDeferredOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value)
{
[!IF "$_hasRx"!][!//
  Com_GetRxDefPduBufferOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferPtrType, COM_CODE) Com_GetAddrRxDefPduBuffer(Com_RxDefPduBufferIterType Index)
{
[!IF "$_hasRx"!][!//
  return (Com_RxDefPduBufferPtrType) (&(Com_GetRxDefPduBufferOfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferPtrType) (NULL_PTR);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferred(void)
{
  return (boolean) ([!IF "$_hasRx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBuffer(void)
{
  return (boolean) ([!IF "$_hasRx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfHandleRxPduDeferred(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDefPduBuffer(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index)
{
[!IF "$_hasRx"!][!//
  Com_GetHandleRxPduDeferredOfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDefPduBuffer(Com_RxDefPduBufferIterType Index)
{
[!IF "$_hasRx"!][!//
  Com_GetRxDefPduBufferOfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index)
{
[!IF "$_hasRx"!][!//
  Com_GetHandleRxPduDeferredOfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDefPduBuffer(Com_RxDefPduBufferIterType Index)
{
[!IF "$_hasRx"!][!//
  Com_GetRxDefPduBufferOfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value)
{
[!IF "$_hasRx"!][!//
  Com_SetHandleRxPduDeferred(Index, (Com_GetHandleRxPduDeferredOfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value)
{
[!IF "$_hasRx"!][!//
  Com_SetRxDefPduBuffer(Index, (Com_GetRxDefPduBufferOfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubHandleRxPduDeferred(Com_HandleRxPduDeferredIterType Index, Com_HandleRxPduDeferredType Value)
{
[!IF "$_hasRx"!][!//
  Com_SetHandleRxPduDeferred(Index, (Com_GetHandleRxPduDeferredOfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDefPduBuffer(Com_RxDefPduBufferIterType Index, Com_RxDefPduBufferType Value)
{
[!IF "$_hasRx"!][!//
  Com_SetRxDefPduBuffer(Index, (Com_GetRxDefPduBufferOfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif  /* COM_CFG_RXPDUBUFFER_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg_RxPduBuffer.h
**********************************************************************************************************************/
[!ENDCODE!]