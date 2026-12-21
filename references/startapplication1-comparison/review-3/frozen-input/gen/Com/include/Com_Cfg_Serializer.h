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

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitLengthOfSerializerInfoType, COM_CODE) Com_GetBitLengthOfSerializerInfo(Com_SerializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ConfiguredBitPositionOfSerializerInfoType, COM_CODE) Com_GetConfiguredBitPositionOfSerializerInfo(Com_SerializerInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SignalEndiannessOfSerializerInfoType, COM_CODE) Com_GetSignalEndiannessOfSerializerInfo(Com_SerializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SrcBitOffsetOfSerializerInfoType, COM_CODE) Com_GetSrcBitOffsetOfSerializerInfo(Com_SerializerInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfSerializerInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfSerializerInfo(Com_SerializerInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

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

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitLengthOfSerializerInfoType, COM_CODE) Com_GetBitLengthOfSerializerInfo(Com_SerializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_BitLengthOfSerializerInfoType) (Com_GetSerializerInfoOfPCConfig()[(Index)].BitLengthOfSerializerInfo);
}
COM_LOCAL_INLINE FUNC(Com_ConfiguredBitPositionOfSerializerInfoType, COM_CODE) Com_GetConfiguredBitPositionOfSerializerInfo(Com_SerializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ConfiguredBitPositionOfSerializerInfoType) (Com_GetSerializerInfoOfPCConfig()[(Index)].ConfiguredBitPositionOfSerializerInfo);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SignalEndiannessOfSerializerInfoType, COM_CODE) Com_GetSignalEndiannessOfSerializerInfo(Com_SerializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalEndiannessOfSerializerInfoType) COM_BIG_ENDIAN_SIGNALENDIANNESSOFSERIALIZERINFO;
}
COM_LOCAL_INLINE FUNC(Com_SrcBitOffsetOfSerializerInfoType, COM_CODE) Com_GetSrcBitOffsetOfSerializerInfo(Com_SerializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SrcBitOffsetOfSerializerInfoType) 0u;
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfSerializerInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfSerializerInfo(Com_SerializerInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfSerializerInfoType) ((Com_TxBufferInfoIdxOfSerializerInfoType)((((Com_TxBufferInfoIdxOfSerializerInfoType)(Index)) + 6u)));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitLengthOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasConfiguredBitPositionOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalEndiannessOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSrcBitOffsetOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfSerializerInfo(void)
{
  return (boolean) (TRUE != FALSE);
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
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANSignalEndiannessOfSerializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsOPAQUESignalEndiannessOfSerializerInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_SERIALIZER_H */
