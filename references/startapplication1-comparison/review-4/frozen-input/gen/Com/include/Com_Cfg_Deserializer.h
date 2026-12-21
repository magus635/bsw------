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

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitLengthOfDeserializerInfoType, COM_CODE) Com_GetBitLengthOfDeserializerInfo(Com_DeserializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ConfiguredBitPositionOfDeserializerInfoType, COM_CODE) Com_GetConfiguredBitPositionOfDeserializerInfo(Com_DeserializerInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DestBitOffsetOfDeserializerInfoType, COM_CODE) Com_GetDestBitOffsetOfDeserializerInfo(Com_DeserializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SignExtRequiredOfDeserializerInfoType, COM_CODE) Com_IsSignExtRequiredOfDeserializerInfo(Com_DeserializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SignalEndiannessOfDeserializerInfoType, COM_CODE) Com_GetSignalEndiannessOfDeserializerInfo(Com_DeserializerInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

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

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitLengthOfDeserializerInfoType, COM_CODE) Com_GetBitLengthOfDeserializerInfo(Com_DeserializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_BitLengthOfDeserializerInfoType) (Com_GetDeserializerInfoOfPCConfig()[(Index)].BitLengthOfDeserializerInfo);
}
COM_LOCAL_INLINE FUNC(Com_ConfiguredBitPositionOfDeserializerInfoType, COM_CODE) Com_GetConfiguredBitPositionOfDeserializerInfo(Com_DeserializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ConfiguredBitPositionOfDeserializerInfoType) (Com_GetDeserializerInfoOfPCConfig()[(Index)].ConfiguredBitPositionOfDeserializerInfo);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_DestBitOffsetOfDeserializerInfoType, COM_CODE) Com_GetDestBitOffsetOfDeserializerInfo(Com_DeserializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DestBitOffsetOfDeserializerInfoType) 0u;
}
COM_LOCAL_INLINE FUNC(Com_SignExtRequiredOfDeserializerInfoType, COM_CODE) Com_IsSignExtRequiredOfDeserializerInfo(Com_DeserializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignExtRequiredOfDeserializerInfoType) (((FALSE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_SignalEndiannessOfDeserializerInfoType, COM_CODE) Com_GetSignalEndiannessOfDeserializerInfo(Com_DeserializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalEndiannessOfDeserializerInfoType) COM_BIG_ENDIAN_SIGNALENDIANNESSOFDESERIALIZERINFO;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDestBitOffsetOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignExtRequiredOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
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
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfDeserializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_DESERIALIZER_H */
