[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_LLRXTP_H)
# define COM_CFG_LLRXTP_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpBufferType, COM_CODE) Com_GetSizeOfRxTpBuffer(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpConnectionStateType, COM_CODE) Com_GetSizeOfRxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpInfoType, COM_CODE) Com_GetSizeOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpSduLengthType, COM_CODE) Com_GetSizeOfRxTpSduLength(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpWrittenBytesCounterType, COM_CODE) Com_GetSizeOfRxTpWrittenBytesCounter(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxTpBufferType, COM_CODE) Com_GetRxTpBuffer(Com_RxTpBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpConnectionStateType, COM_CODE) Com_GetRxTpConnectionState(Com_RxTpConnectionStateIterType Index);
COM_LOCAL_INLINE FUNC(Com_BufferSizeOfRxTpInfoType, COM_CODE) Com_GetBufferSizeOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxTpInfoType, COM_CODE) Com_GetMetaDataLengthOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoIdxOfRxTpInfoType, COM_CODE) Com_GetRxMetaDataBufferInfoIdxOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoUsedOfRxTpInfoType, COM_CODE) Com_IsRxMetaDataBufferInfoUsedOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpBufferEndIdxOfRxTpInfoType, COM_CODE) Com_GetRxTpBufferEndIdxOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpBufferStartIdxOfRxTpInfoType, COM_CODE) Com_GetRxTpBufferStartIdxOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpBufferUsedOfRxTpInfoType, COM_CODE) Com_IsRxTpBufferUsedOfRxTpInfo(Com_RxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpSduLengthType, COM_CODE) Com_GetRxTpSduLength(Com_RxTpSduLengthIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpWrittenBytesCounterType, COM_CODE) Com_GetRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpConnectionState(Com_RxTpConnectionStateIterType Index, Com_RxTpConnectionStateType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxTpBufferPtrType, COM_CODE) Com_GetAddrRxTpBuffer(Com_RxTpBufferIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBufferSizeOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoIdxOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoUsedOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferEndIdxOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferStartIdxOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferUsedOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpSduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpWrittenBytesCounter(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpSduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpWrittenBytesCounter(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpBuffer(Com_RxTpBufferIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpSduLength(Com_RxTpSduLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpBuffer(Com_RxTpBufferIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpSduLength(Com_RxTpSduLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpBufferType, COM_CODE) Com_GetSizeOfRxTpBuffer(void)
{
  return (Com_SizeOfRxTpBufferType) Com_GetSizeOfRxTpBufferOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpConnectionStateType, COM_CODE) Com_GetSizeOfRxTpConnectionState(void)
{
  return (Com_SizeOfRxTpConnectionStateType) Com_GetSizeOfRxTpConnectionStateOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpInfoType, COM_CODE) Com_GetSizeOfRxTpInfo(void)
{
  return (Com_SizeOfRxTpInfoType) Com_GetSizeOfRxTpInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpSduLengthType, COM_CODE) Com_GetSizeOfRxTpSduLength(void)
{
  return (Com_SizeOfRxTpSduLengthType) Com_GetSizeOfRxTpSduLengthOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTpWrittenBytesCounterType, COM_CODE) Com_GetSizeOfRxTpWrittenBytesCounter(void)
{
  return (Com_SizeOfRxTpWrittenBytesCounterType) Com_GetSizeOfRxTpWrittenBytesCounterOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxTpBufferType, COM_CODE) Com_GetRxTpBuffer(Com_RxTpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpBufferType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTpConnectionStateType, COM_CODE) Com_GetRxTpConnectionState(Com_RxTpConnectionStateIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpConnectionStateType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_BufferSizeOfRxTpInfoType, COM_CODE) Com_GetBufferSizeOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_BufferSizeOfRxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxTpInfoType, COM_CODE) Com_GetMetaDataLengthOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataLengthOfRxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoIdxOfRxTpInfoType, COM_CODE) Com_GetRxMetaDataBufferInfoIdxOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxMetaDataBufferInfoIdxOfRxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoUsedOfRxTpInfoType, COM_CODE) Com_IsRxMetaDataBufferInfoUsedOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxMetaDataBufferInfoUsedOfRxTpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxTpBufferEndIdxOfRxTpInfoType, COM_CODE) Com_GetRxTpBufferEndIdxOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpBufferEndIdxOfRxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTpBufferStartIdxOfRxTpInfoType, COM_CODE) Com_GetRxTpBufferStartIdxOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpBufferStartIdxOfRxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTpBufferUsedOfRxTpInfoType, COM_CODE) Com_IsRxTpBufferUsedOfRxTpInfo(Com_RxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpBufferUsedOfRxTpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxTpSduLengthType, COM_CODE) Com_GetRxTpSduLength(Com_RxTpSduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpSduLengthType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTpWrittenBytesCounterType, COM_CODE) Com_GetRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpWrittenBytesCounterType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpConnectionState(Com_RxTpConnectionStateIterType Index, Com_RxTpConnectionStateType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxTpBufferPtrType, COM_CODE) Com_GetAddrRxTpBuffer(Com_RxTpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpBufferPtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBuffer(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpConnectionState(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBufferSizeOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoIdxOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoUsedOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferEndIdxOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferStartIdxOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpBufferUsedOfRxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpSduLength(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpWrittenBytesCounter(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpBuffer(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpConnectionState(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpSduLength(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTpWrittenBytesCounter(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpBuffer(Com_RxTpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpSduLength(Com_RxTpSduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpBuffer(Com_RxTpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpSduLength(Com_RxTpSduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpBuffer(Com_RxTpBufferIterType Index, Com_RxTpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpSduLength(Com_RxTpSduLengthIterType Index, Com_RxTpSduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxTpWrittenBytesCounter(Com_RxTpWrittenBytesCounterIterType Index, Com_RxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
