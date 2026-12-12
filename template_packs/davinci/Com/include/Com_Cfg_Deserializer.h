[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'rx'"!][!//
[!VAR "_desSpecs" = "concat(
  'BitLengthOfDeserializerInfo|Com_BitLengthOfDeserializerInfoType|Com_GetBitLengthOfDeserializerInfo|Com_DeserializerInfoIterType Index~',
  'ConfiguredBitPositionOfDeserializerInfo|Com_ConfiguredBitPositionOfDeserializerInfoType|Com_GetConfiguredBitPositionOfDeserializerInfo|Com_DeserializerInfoIterType Index~',
  'DestBitOffsetOfDeserializerInfo|Com_DestBitOffsetOfDeserializerInfoType|Com_GetDestBitOffsetOfDeserializerInfo|Com_DeserializerInfoIterType Index~',
  'SignExtRequiredOfDeserializerInfo|Com_SignExtRequiredOfDeserializerInfoType|Com_IsSignExtRequiredOfDeserializerInfo|Com_DeserializerInfoIterType Index~',
  'SignalEndiannessOfDeserializerInfo|Com_SignalEndiannessOfDeserializerInfoType|Com_GetSignalEndiannessOfDeserializerInfo|Com_DeserializerInfoIterType Index')"!][!//
[!VAR "_desSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|DeserializerInfo='), '|')))"!][!//
[!VAR "_hasDes" = "num:i($_desSize) > 0"!][!//
[!VAR "_hasAnyData" = "'false'"!][!VAR "_hasAnyDedup" = "'false'"!][!//
[!CALL "Com_HasAnyInGroup", "specList" = "$_desSpecs", "wantInStruct" = "'true'"!][!VAR "_hasAnyData" = "$g_Ret"!][!//
[!CALL "Com_HasAnyInGroup", "specList" = "$_desSpecs", "wantInStruct" = "'false'"!][!VAR "_hasAnyDedup" = "$g_Ret"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_Deserializer.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_DESERIALIZER_H)
# define COM_CFG_DESERIALIZER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfDeserializerInfoType, COM_CODE) Com_GetSizeOfDeserializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasAnyData = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_desSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
[!IF "$_hasAnyDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_desSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDestBitOffsetOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignExtRequiredOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDeserializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANSignalEndiannessOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfDeserializerInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfDeserializerInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfDeserializerInfoType, COM_CODE) Com_GetSizeOfDeserializerInfo(void)
{
  return (Com_SizeOfDeserializerInfoType) Com_GetSizeOfDeserializerInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasAnyData = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_desSpecs", "wantInStruct" = "'true'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
[!IF "$_hasAnyDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_desSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDestBitOffsetOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignExtRequiredOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$_hasDes"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANSignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$g_DeserHasBE = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) ([!IF "$g_DeserHasLE = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_DESERIALIZER_H */
[!ENDCODE!][!//
