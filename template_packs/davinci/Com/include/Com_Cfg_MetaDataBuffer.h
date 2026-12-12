[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_METADATABUFFER_H)
# define COM_CFG_METADATABUFFER_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfMetaDataBufferType, COM_CODE) Com_GetSizeOfMetaDataBuffer(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfMetaDataInitValueType, COM_CODE) Com_GetSizeOfMetaDataInitValue(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxMetaDataBufferInfoType, COM_CODE) Com_GetSizeOfRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxMetaDataBufferInfoType, COM_CODE) Com_GetSizeOfTxMetaDataBufferInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_MetaDataBufferType, COM_CODE) Com_GetMetaDataBuffer(Com_MetaDataBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueType, COM_CODE) Com_GetMetaDataInitValue(Com_MetaDataInitValueIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferEndIdxOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferEndIdxOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferLengthOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferLengthOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferStartIdxOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferStartIdxOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferEndIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferEndIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferLengthOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferLengthOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferStartIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferStartIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueEndIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueEndIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueLengthOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueLengthOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueStartIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueStartIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueUsedOfTxMetaDataBufferInfoType, COM_CODE) Com_IsMetaDataInitValueUsedOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_MetaDataBufferPtrType, COM_CODE) Com_GetAddrMetaDataBuffer(Com_MetaDataBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValuePtrType, COM_CODE) Com_GetAddrMetaDataInitValue(Com_MetaDataInitValueIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferEndIdxOfRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferLengthOfRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferStartIdxOfRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfMetaDataBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfMetaDataInitValue(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferEndIdxOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferLengthOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferStartIdxOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueEndIdxOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueLengthOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueStartIdxOfTxMetaDataBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueUsedOfTxMetaDataBufferInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncMetaDataBuffer(Com_MetaDataBufferIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecMetaDataBuffer(Com_MetaDataBufferIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfMetaDataBufferType, COM_CODE) Com_GetSizeOfMetaDataBuffer(void)
{
  return (Com_SizeOfMetaDataBufferType) Com_GetSizeOfMetaDataBufferOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfMetaDataInitValueType, COM_CODE) Com_GetSizeOfMetaDataInitValue(void)
{
  return (Com_SizeOfMetaDataInitValueType) Com_GetSizeOfMetaDataInitValueOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxMetaDataBufferInfoType, COM_CODE) Com_GetSizeOfRxMetaDataBufferInfo(void)
{
  return (Com_SizeOfRxMetaDataBufferInfoType) Com_GetSizeOfRxMetaDataBufferInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxMetaDataBufferInfoType, COM_CODE) Com_GetSizeOfTxMetaDataBufferInfo(void)
{
  return (Com_SizeOfTxMetaDataBufferInfoType) Com_GetSizeOfTxMetaDataBufferInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_MetaDataBufferType, COM_CODE) Com_GetMetaDataBuffer(Com_MetaDataBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueType, COM_CODE) Com_GetMetaDataInitValue(Com_MetaDataInitValueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValueType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferEndIdxOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferEndIdxOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferEndIdxOfRxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferLengthOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferLengthOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferLengthOfRxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferStartIdxOfRxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferStartIdxOfRxMetaDataBufferInfo(Com_RxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferStartIdxOfRxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferEndIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferEndIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferEndIdxOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferLengthOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferLengthOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferLengthOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataBufferStartIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataBufferStartIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferStartIdxOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueEndIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueEndIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValueEndIdxOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueLengthOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueLengthOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValueLengthOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueStartIdxOfTxMetaDataBufferInfoType, COM_CODE) Com_GetMetaDataInitValueStartIdxOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValueStartIdxOfTxMetaDataBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValueUsedOfTxMetaDataBufferInfoType, COM_CODE) Com_IsMetaDataInitValueUsedOfTxMetaDataBufferInfo(Com_TxMetaDataBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValueUsedOfTxMetaDataBufferInfoType) ((FALSE) != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_MetaDataBufferPtrType, COM_CODE) Com_GetAddrMetaDataBuffer(Com_MetaDataBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataBufferPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataInitValuePtrType, COM_CODE) Com_GetAddrMetaDataInitValue(Com_MetaDataInitValueIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataInitValuePtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBuffer(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValue(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferEndIdxOfRxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferLengthOfRxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferStartIdxOfRxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfMetaDataBuffer(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfMetaDataInitValue(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxMetaDataBufferInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxMetaDataBufferInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferEndIdxOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferLengthOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataBufferStartIdxOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueEndIdxOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueLengthOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueStartIdxOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataInitValueUsedOfTxMetaDataBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncMetaDataBuffer(Com_MetaDataBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecMetaDataBuffer(Com_MetaDataBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubMetaDataBuffer(Com_MetaDataBufferIterType Index, Com_MetaDataBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
