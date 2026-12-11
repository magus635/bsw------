[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'tx'"!][!//
[!VAR "_serSpecs" = "concat(
  'BitLengthOfSerializerInfo|Com_BitLengthOfSerializerInfoType|Com_GetBitLengthOfSerializerInfo|Com_SerializerInfoIterType Index~',
  'ConfiguredBitPositionOfSerializerInfo|Com_ConfiguredBitPositionOfSerializerInfoType|Com_GetConfiguredBitPositionOfSerializerInfo|Com_SerializerInfoIterType Index~',
  'SignalEndiannessOfSerializerInfo|Com_SignalEndiannessOfSerializerInfoType|Com_GetSignalEndiannessOfSerializerInfo|Com_SerializerInfoIterType Index~',
  'SrcBitOffsetOfSerializerInfo|Com_SrcBitOffsetOfSerializerInfoType|Com_GetSrcBitOffsetOfSerializerInfo|Com_SerializerInfoIterType Index~',
  'TxBufferInfoIdxOfSerializerInfo|Com_TxBufferInfoIdxOfSerializerInfoType|Com_GetTxBufferInfoIdxOfSerializerInfo|Com_SerializerInfoIterType Index')"!][!//
[!VAR "_serSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|SerializerInfo='), '|')))"!][!//
[!VAR "_hasSer" = "num:i($_serSize) > 0"!][!//
[!VAR "_hasAnyData" = "'false'"!][!VAR "_hasAnyDedup" = "'false'"!][!//
[!CALL "Com_HasAnyInGroup", "specList" = "$_serSpecs", "wantInStruct" = "'true'"!][!VAR "_hasAnyData" = "$g_Ret"!][!//
[!CALL "Com_HasAnyInGroup", "specList" = "$_serSpecs", "wantInStruct" = "'false'"!][!VAR "_hasAnyDedup" = "$g_Ret"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_Serializer.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_SERIALIZER_H)
# define COM_CFG_SERIALIZER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfSerializerInfoType, COM_CODE) Com_GetSizeOfSerializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasAnyData = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_serSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
[!IF "$_hasAnyDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_serSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSrcBitOffsetOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSerializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANSignalEndiannessOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfSerializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfSerializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfSerializerInfoType, COM_CODE) Com_GetSizeOfSerializerInfo(void)
{
  return (Com_SizeOfSerializerInfoType) Com_GetSizeOfSerializerInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasAnyData = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_serSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
[!IF "$_hasAnyDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_serSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSrcBitOffsetOfSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfSerializerInfo(void)
{
  return (boolean) ([!IF "$_hasSer"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANSignalEndiannessOfSerializerInfo(void)
{
  return (boolean) ([!IF "$g_SerHasBE = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfSerializerInfo(void)
{
  return (boolean) ([!IF "$g_SerHasLE = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfSerializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_SERIALIZER_H */
[!ENDCODE!][!//
