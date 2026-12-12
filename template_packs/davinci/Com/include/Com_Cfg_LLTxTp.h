[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_LLTXTP_H)
# define COM_CFG_LLTXTP_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpConnectionStateType, COM_CODE) Com_GetSizeOfTxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpInfoType, COM_CODE) Com_GetSizeOfTxTpInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpWrittenBytesCounterType, COM_CODE) Com_GetSizeOfTxTpWrittenBytesCounter(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxTpConnectionStateType, COM_CODE) Com_GetTxTpConnectionState(Com_TxTpConnectionStateIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxTpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxTpInfo(Com_TxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxTpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxTpInfo(Com_TxTpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxTpWrittenBytesCounterType, COM_CODE) Com_GetTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTpConnectionState(Com_TxTpConnectionStateIterType Index, Com_TxTpConnectionStateType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpWrittenBytesCounter(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpConnectionState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxTpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpWrittenBytesCounter(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpConnectionStateType, COM_CODE) Com_GetSizeOfTxTpConnectionState(void)
{
  return (Com_SizeOfTxTpConnectionStateType) Com_GetSizeOfTxTpConnectionStateOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpInfoType, COM_CODE) Com_GetSizeOfTxTpInfo(void)
{
  return (Com_SizeOfTxTpInfoType) Com_GetSizeOfTxTpInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTpWrittenBytesCounterType, COM_CODE) Com_GetSizeOfTxTpWrittenBytesCounter(void)
{
  return (Com_SizeOfTxTpWrittenBytesCounterType) Com_GetSizeOfTxTpWrittenBytesCounterOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxTpConnectionStateType, COM_CODE) Com_GetTxTpConnectionState(Com_TxTpConnectionStateIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTpConnectionStateType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxTpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxTpInfo(Com_TxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfTxTpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxTpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxTpInfo(Com_TxTpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUsedOfTxTpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxTpWrittenBytesCounterType, COM_CODE) Com_GetTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTpWrittenBytesCounterType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTpConnectionState(Com_TxTpConnectionStateIterType Index, Com_TxTpConnectionStateType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpConnectionState(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTpWrittenBytesCounter(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpConnectionState(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxTpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpWrittenBytesCounter(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxTpWrittenBytesCounter(Com_TxTpWrittenBytesCounterIterType Index, Com_TxTpWrittenBytesCounterType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
