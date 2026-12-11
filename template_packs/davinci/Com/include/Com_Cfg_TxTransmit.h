[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'ecuc'"!][!//
[!VAR "_hasTx" = "num:i($g_TxPduCount) > 0"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_TxTransmit.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TXTRANSMIT_H)
# define COM_CFG_TXTRANSMIT_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfDirectTriggerType, COM_CODE) Com_GetSizeOfDirectTrigger(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInitialTransmitType, COM_CODE) Com_GetSizeOfInitialTransmit(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTransmitRequestType, COM_CODE) Com_GetSizeOfTransmitRequest(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DirectTriggerType, COM_CODE) Com_IsDirectTrigger(Com_DirectTriggerIterType Index);
COM_LOCAL_INLINE FUNC(Com_InitialTransmitType, COM_CODE) Com_IsInitialTransmit(Com_InitialTransmitIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmitRequestType, COM_CODE) Com_IsTransmitRequest(Com_TransmitRequestIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetDirectTrigger(Com_DirectTriggerIterType Index, Com_DirectTriggerType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetInitialTransmit(Com_InitialTransmitIterType Index, Com_InitialTransmitType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTransmitRequest(Com_TransmitRequestIterType Index, Com_TransmitRequestType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectTrigger(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitialTransmit(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDirectTrigger(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInitialTransmit(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTransmitRequest(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmitRequest(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfDirectTriggerType, COM_CODE) Com_GetSizeOfDirectTrigger(void)
{
  return (Com_SizeOfDirectTriggerType) Com_GetSizeOfDirectTriggerOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInitialTransmitType, COM_CODE) Com_GetSizeOfInitialTransmit(void)
{
  return (Com_SizeOfInitialTransmitType) Com_GetSizeOfInitialTransmitOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTransmitRequestType, COM_CODE) Com_GetSizeOfTransmitRequest(void)
{
  return (Com_SizeOfTransmitRequestType) Com_GetSizeOfTransmitRequestOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DirectTriggerType, COM_CODE) Com_IsDirectTrigger(Com_DirectTriggerIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DirectTriggerType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_InitialTransmitType, COM_CODE) Com_IsInitialTransmit(Com_InitialTransmitIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitialTransmitType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TransmitRequestType, COM_CODE) Com_IsTransmitRequest(Com_TransmitRequestIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasTx"!][!//
  return (Com_TransmitRequestType) ((Com_GetTransmitRequestOfPCConfig()[(Index)]) != FALSE);
[!ELSE!][!//
  return (Com_TransmitRequestType) ((FALSE) != FALSE);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetDirectTrigger(Com_DirectTriggerIterType Index, Com_DirectTriggerType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetInitialTransmit(Com_InitialTransmitIterType Index, Com_InitialTransmitType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTransmitRequest(Com_TransmitRequestIterType Index, Com_TransmitRequestType Value)
{
[!IF "$_hasTx"!][!//
  Com_GetTransmitRequestOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDirectTrigger(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitialTransmit(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDirectTrigger(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInitialTransmit(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTransmitRequest(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmitRequest(void)
{
  return (boolean) ([!IF "$_hasTx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif  /* COM_CFG_TXTRANSMIT_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg_TxTransmit.h
**********************************************************************************************************************/
[!ENDCODE!]