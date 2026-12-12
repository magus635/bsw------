[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'txbuf'"!][!//
[!VAR "_hasTx" = "num:i($g_TxPduCount) > 0"!][!//
[!VAR "_tbSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxBufferInfo='), '|')))"!][!//
[!VAR "_bufSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxBuffer='), '|')))"!][!//
[!VAR "_initSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxPduInitValue='), '|')))"!][!//
[!VAR "_maskSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxSigGrpMask='), '|')))"!][!//
[!VAR "_hasTb" = "num:i($_tbSize) > 0"!][!//
[!VAR "_hasBuf" = "num:i($_bufSize) > 0"!][!//
[!VAR "_hasInit" = "num:i($_initSize) > 0"!][!//
[!VAR "_hasMask" = "num:i($_maskSize) > 0"!][!//
[!VAR "_tbSpecs1" = "concat(
  'TxBufferEndIdxOfTxBufferInfo|Com_TxBufferEndIdxOfTxBufferInfoType|Com_GetTxBufferEndIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxBufferStartIdxOfTxBufferInfo|Com_TxBufferStartIdxOfTxBufferInfoType|Com_GetTxBufferStartIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxPduInitValueEndIdxOfTxBufferInfo|Com_TxPduInitValueEndIdxOfTxBufferInfoType|Com_GetTxPduInitValueEndIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxPduInitValueStartIdxOfTxBufferInfo|Com_TxPduInitValueStartIdxOfTxBufferInfoType|Com_GetTxPduInitValueStartIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxSigGrpMaskEndIdxOfTxBufferInfo|Com_TxSigGrpMaskEndIdxOfTxBufferInfoType|Com_GetTxSigGrpMaskEndIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxSigGrpMaskStartIdxOfTxBufferInfo|Com_TxSigGrpMaskStartIdxOfTxBufferInfoType|Com_GetTxSigGrpMaskStartIdxOfTxBufferInfo|Com_TxBufferInfoIterType Index~',
  'TxSigGrpMaskUsedOfTxBufferInfo|Com_TxSigGrpMaskUsedOfTxBufferInfoType|Com_IsTxSigGrpMaskUsedOfTxBufferInfo|Com_TxBufferInfoIterType Index')"!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpMaskEndIdxOfTxBufferInfo'"!][!VAR "_maskUsed" = "$g_F_Sw = 'STD_ON'"!][!//
[!CALL "Com_GetField", "key" = "'TxPduInitValueEndIdxOfTxBufferInfo'"!][!VAR "_initFieldOn" = "$g_F_Sw = 'STD_ON'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_TxBuffer.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TXBUFFER_H)
# define COM_CFG_TXBUFFER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfTxBufferType, COM_CODE) Com_GetSizeOfTxBuffer(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxBufferInfoType, COM_CODE) Com_GetSizeOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInitValueType, COM_CODE) Com_GetSizeOfTxPduInitValue(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpMaskType, COM_CODE) Com_GetSizeOfTxSigGrpMask(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfUbMaskType, COM_CODE) Com_GetSizeOfUbMask(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxBufferType, COM_CODE) Com_GetTxBuffer(Com_TxBufferIterType Index);
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_tbSpecs1", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_UbMaskEndIdxOfTxBufferInfoType, COM_CODE) Com_GetUbMaskEndIdxOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UbMaskStartIdxOfTxBufferInfoType, COM_CODE) Com_GetUbMaskStartIdxOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UbMaskUsedOfTxBufferInfoType, COM_CODE) Com_IsUbMaskUsedOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueType, COM_CODE) Com_GetTxPduInitValue(Com_TxPduInitValueIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskType, COM_CODE) Com_GetTxSigGrpMask(Com_TxSigGrpMaskIterType Index);
COM_LOCAL_INLINE FUNC(Com_UbMaskType, COM_CODE) Com_GetUbMask(Com_UbMaskIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_tbSpecs1", "wantInStruct" = "'false'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferLengthOfTxBufferInfoType, COM_CODE) Com_GetTxBufferLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueLengthOfTxBufferInfoType, COM_CODE) Com_GetTxPduInitValueLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueUsedOfTxBufferInfoType, COM_CODE) Com_IsTxPduInitValueUsedOfTxBufferInfo(Com_TxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskLengthOfTxBufferInfoType, COM_CODE) Com_GetTxSigGrpMaskLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxBufferPtrType, COM_CODE) Com_GetAddrTxBuffer(Com_TxBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInitValuePtrType, COM_CODE) Com_GetAddrTxPduInitValue(Com_TxPduInitValueIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskPtrType, COM_CODE) Com_GetAddrTxSigGrpMask(Com_TxSigGrpMaskIterType Index);
COM_LOCAL_INLINE FUNC(Com_UbMaskPtrType, COM_CODE) Com_GetAddrUbMask(Com_UbMaskIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInitValue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfUbMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferEndIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferLengthOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferStartIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueEndIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueLengthOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueStartIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueUsedOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskEndIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskLengthOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskStartIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskUsedOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskEndIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskStartIdxOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskUsedOfTxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMask(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxBuffer(Com_TxBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxBuffer(Com_TxBufferIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfTxBufferType, COM_CODE) Com_GetSizeOfTxBuffer(void)
{
  return (Com_SizeOfTxBufferType) Com_GetSizeOfTxBufferOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxBufferInfoType, COM_CODE) Com_GetSizeOfTxBufferInfo(void)
{
  return (Com_SizeOfTxBufferInfoType) Com_GetSizeOfTxBufferInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInitValueType, COM_CODE) Com_GetSizeOfTxPduInitValue(void)
{
  return (Com_SizeOfTxPduInitValueType) Com_GetSizeOfTxPduInitValueOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpMaskType, COM_CODE) Com_GetSizeOfTxSigGrpMask(void)
{
  return (Com_SizeOfTxSigGrpMaskType) Com_GetSizeOfTxSigGrpMaskOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfUbMaskType, COM_CODE) Com_GetSizeOfUbMask(void)
{
  return (Com_SizeOfUbMaskType) Com_GetSizeOfUbMaskOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxBufferType, COM_CODE) Com_GetTxBuffer(Com_TxBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasBuf"!][!//
  return (Com_TxBufferType) (Com_GetTxBufferOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TxBufferType) (0x00u);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_tbSpecs1", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_UbMaskEndIdxOfTxBufferInfoType, COM_CODE) Com_GetUbMaskEndIdxOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbMaskEndIdxOfTxBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UbMaskStartIdxOfTxBufferInfoType, COM_CODE) Com_GetUbMaskStartIdxOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbMaskStartIdxOfTxBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UbMaskUsedOfTxBufferInfoType, COM_CODE) Com_IsUbMaskUsedOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbMaskUsedOfTxBufferInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueType, COM_CODE) Com_GetTxPduInitValue(Com_TxPduInitValueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasInit"!][!//
  return (Com_TxPduInitValueType) (Com_GetTxPduInitValueOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TxPduInitValueType) (0x00u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskType, COM_CODE) Com_GetTxSigGrpMask(Com_TxSigGrpMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasMask"!][!//
  return (Com_TxSigGrpMaskType) (Com_GetTxSigGrpMaskOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TxSigGrpMaskType) (0x00u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_UbMaskType, COM_CODE) Com_GetUbMask(Com_UbMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbMaskType) (0x00u);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_tbSpecs1", "wantInStruct" = "'false'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferLengthOfTxBufferInfoType, COM_CODE) Com_GetTxBufferLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferLengthOfTxBufferInfoType) ((Com_TxBufferLengthOfTxBufferInfoType)((Com_GetTxBufferEndIdxOfTxBufferInfo(Index) - Com_GetTxBufferStartIdxOfTxBufferInfo(Index))));
}
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueLengthOfTxBufferInfoType, COM_CODE) Com_GetTxPduInitValueLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInitValueLengthOfTxBufferInfoType) ((Com_TxPduInitValueLengthOfTxBufferInfoType)((Com_GetTxPduInitValueEndIdxOfTxBufferInfo(Index) - Com_GetTxPduInitValueStartIdxOfTxBufferInfo(Index))));
}
COM_LOCAL_INLINE FUNC(Com_TxPduInitValueUsedOfTxBufferInfoType, COM_CODE) Com_IsTxPduInitValueUsedOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInitValueUsedOfTxBufferInfoType) (((boolean)(Com_GetTxPduInitValueLengthOfTxBufferInfo(Index) != 0u)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskLengthOfTxBufferInfoType, COM_CODE) Com_GetTxSigGrpMaskLengthOfTxBufferInfo(Com_TxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpMaskLengthOfTxBufferInfoType) ((Com_TxSigGrpMaskLengthOfTxBufferInfoType)((Com_GetTxSigGrpMaskEndIdxOfTxBufferInfo(Index) - Com_GetTxSigGrpMaskStartIdxOfTxBufferInfo(Index))));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value)
{
[!IF "$_hasBuf"!][!//
  Com_GetTxBufferOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxBufferPtrType, COM_CODE) Com_GetAddrTxBuffer(Com_TxBufferIterType Index)
{
[!IF "$_hasBuf"!][!//
  return (Com_TxBufferPtrType) (&(Com_GetTxBufferOfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferPtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TxPduInitValuePtrType, COM_CODE) Com_GetAddrTxPduInitValue(Com_TxPduInitValueIterType Index)
{
[!IF "$_hasInit"!][!//
  return (Com_TxPduInitValuePtrType) (&(Com_GetTxPduInitValueOfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInitValuePtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpMaskPtrType, COM_CODE) Com_GetAddrTxSigGrpMask(Com_TxSigGrpMaskIterType Index)
{
[!IF "$_hasMask"!][!//
  return (Com_TxSigGrpMaskPtrType) (&(Com_GetTxSigGrpMaskOfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpMaskPtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_UbMaskPtrType, COM_CODE) Com_GetAddrUbMask(Com_UbMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbMaskPtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxBuffer(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxBufferInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInitValue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpMask(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfUbMask(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBuffer(void)
{
  return (boolean) ([!IF "$_hasBuf"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasTb"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferEndIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasTb"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferLengthOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasTb"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferStartIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasTb"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueEndIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasInit"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueLengthOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasInit"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueStartIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasInit"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValueUsedOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasInit"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskEndIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasMask"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskLengthOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasMask"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskStartIdxOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasMask"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMaskUsedOfTxBufferInfo(void)
{
  return (boolean) ([!IF "$_hasMask"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskEndIdxOfTxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskStartIdxOfTxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMaskUsedOfTxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInitValue(void)
{
  return (boolean) ([!IF "$_hasInit"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpMask(void)
{
  return (boolean) ([!IF "$_hasMask"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbMask(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxBuffer(Com_TxBufferIterType Index)
{
[!IF "$_hasBuf"!][!//
  Com_GetTxBufferOfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxBuffer(Com_TxBufferIterType Index)
{
[!IF "$_hasBuf"!][!//
  Com_GetTxBufferOfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value)
{
[!IF "$_hasBuf"!][!//
  Com_SetTxBuffer(Index, (Com_GetTxBufferOfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxBuffer(Com_TxBufferIterType Index, Com_TxBufferType Value)
{
[!IF "$_hasBuf"!][!//
  Com_SetTxBuffer(Index, (Com_GetTxBufferOfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TXBUFFER_H */
[!ENDCODE!][!//
