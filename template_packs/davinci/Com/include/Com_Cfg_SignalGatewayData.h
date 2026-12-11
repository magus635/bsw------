[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_SIGNALGATEWAYDATA_H)
# define COM_CFG_SIGNALGATEWAYDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwEventType, COM_CODE) Com_GetSizeOfGwEvent(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwGrpSigMappingType, COM_CODE) Com_GetSizeOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwInfoType, COM_CODE) Com_GetSizeOfGwInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigGrpMappingType, COM_CODE) Com_GetSizeOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigMappingType, COM_CODE) Com_GetSizeOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetSizeOfGwSigOrGrpSigTmpBufferInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_GwEventType, COM_CODE) Com_IsGwEvent(Com_GwEventIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetGwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMappingType, COM_CODE) Com_IsGwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetRxAccessInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetTxGrpSigInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingEndIdxOfGwInfoType, COM_CODE) Com_GetGwSigGrpMappingEndIdxOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingStartIdxOfGwInfoType, COM_CODE) Com_GetGwSigGrpMappingStartIdxOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingUsedOfGwInfoType, COM_CODE) Com_IsGwSigGrpMappingUsedOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigMappingEndIdxOfGwInfoType, COM_CODE) Com_GetGwSigMappingEndIdxOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigMappingStartIdxOfGwInfoType, COM_CODE) Com_GetGwSigMappingStartIdxOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigMappingUsedOfGwInfoType, COM_CODE) Com_IsGwSigMappingUsedOfGwInfo(Com_GwInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwSigGrpMappingType, COM_CODE) Com_GetCprQueueIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwSigGrpMappingType, COM_CODE) Com_IsCprQueueUsedOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwGrpSigMappingEndIdxOfGwSigGrpMappingType, COM_CODE) Com_GetGwGrpSigMappingEndIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwGrpSigMappingStartIdxOfGwSigGrpMappingType, COM_CODE) Com_GetGwGrpSigMappingStartIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_SignalGroupLengthInByteOfGwSigGrpMappingType, COM_CODE) Com_GetSignalGroupLengthInByteOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfGwSigGrpMappingType, COM_CODE) Com_GetTxSigGrpInfoIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwSigMappingType, COM_CODE) Com_GetCprQueueIdxOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwSigMappingType, COM_CODE) Com_IsCprQueueUsedOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwSigMappingType, COM_CODE) Com_GetGwSigOrGrpSigTmpBufferInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwSigMappingType, COM_CODE) Com_IsGwSigOrGrpSigTmpBufferInfoUsedOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfGwSigMappingType, COM_CODE) Com_GetRxAccessInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfGwSigMappingType, COM_CODE) Com_GetTxSigInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetGwEvent(Com_GwEventIterType Index, Com_GwEventType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwEvent(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoIdxOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingEndIdxOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingStartIdxOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingUsedOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingEndIdxOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingStartIdxOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingUsedOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMappingEndIdxOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMappingStartIdxOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalGroupLengthInByteOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIdxOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoIdxOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoUsedOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoIdxOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwEvent(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwGrpSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigGrpMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigMapping(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigOrGrpSigTmpBufferInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt8TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt16TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt8TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt16TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferFloat32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferFloat64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferArrayBasedTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwEventType, COM_CODE) Com_GetSizeOfGwEvent(void)
{
  return (Com_SizeOfGwEventType) Com_GetSizeOfGwEventOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwGrpSigMappingType, COM_CODE) Com_GetSizeOfGwGrpSigMapping(void)
{
  return (Com_SizeOfGwGrpSigMappingType) Com_GetSizeOfGwGrpSigMappingOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwInfoType, COM_CODE) Com_GetSizeOfGwInfo(void)
{
  return (Com_SizeOfGwInfoType) Com_GetSizeOfGwInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigGrpMappingType, COM_CODE) Com_GetSizeOfGwSigGrpMapping(void)
{
  return (Com_SizeOfGwSigGrpMappingType) Com_GetSizeOfGwSigGrpMappingOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigMappingType, COM_CODE) Com_GetSizeOfGwSigMapping(void)
{
  return (Com_SizeOfGwSigMappingType) Com_GetSizeOfGwSigMappingOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetSizeOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (Com_SizeOfGwSigOrGrpSigTmpBufferInfoType) Com_GetSizeOfGwSigOrGrpSigTmpBufferInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_GwEventType, COM_CODE) Com_IsGwEvent(Com_GwEventIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwEventType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetGwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMappingType, COM_CODE) Com_IsGwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMappingType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetRxAccessInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIdxOfGwGrpSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfGwGrpSigMappingType, COM_CODE) Com_GetTxGrpSigInfoIdxOfGwGrpSigMapping(Com_GwGrpSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxGrpSigInfoIdxOfGwGrpSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingEndIdxOfGwInfoType, COM_CODE) Com_GetGwSigGrpMappingEndIdxOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigGrpMappingEndIdxOfGwInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingStartIdxOfGwInfoType, COM_CODE) Com_GetGwSigGrpMappingStartIdxOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigGrpMappingStartIdxOfGwInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigGrpMappingUsedOfGwInfoType, COM_CODE) Com_IsGwSigGrpMappingUsedOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigGrpMappingUsedOfGwInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwSigMappingEndIdxOfGwInfoType, COM_CODE) Com_GetGwSigMappingEndIdxOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigMappingEndIdxOfGwInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigMappingStartIdxOfGwInfoType, COM_CODE) Com_GetGwSigMappingStartIdxOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigMappingStartIdxOfGwInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigMappingUsedOfGwInfoType, COM_CODE) Com_IsGwSigMappingUsedOfGwInfo(Com_GwInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigMappingUsedOfGwInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwSigGrpMappingType, COM_CODE) Com_GetCprQueueIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueIdxOfGwSigGrpMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwSigGrpMappingType, COM_CODE) Com_IsCprQueueUsedOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueUsedOfGwSigGrpMappingType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwGrpSigMappingEndIdxOfGwSigGrpMappingType, COM_CODE) Com_GetGwGrpSigMappingEndIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwGrpSigMappingEndIdxOfGwSigGrpMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwGrpSigMappingStartIdxOfGwSigGrpMappingType, COM_CODE) Com_GetGwGrpSigMappingStartIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwGrpSigMappingStartIdxOfGwSigGrpMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SignalGroupLengthInByteOfGwSigGrpMappingType, COM_CODE) Com_GetSignalGroupLengthInByteOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalGroupLengthInByteOfGwSigGrpMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfGwSigGrpMappingType, COM_CODE) Com_GetTxSigGrpInfoIdxOfGwSigGrpMapping(Com_GwSigGrpMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIdxOfGwSigGrpMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwSigMappingType, COM_CODE) Com_GetCprQueueIdxOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueIdxOfGwSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwSigMappingType, COM_CODE) Com_IsCprQueueUsedOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueUsedOfGwSigMappingType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwSigMappingType, COM_CODE) Com_GetGwSigOrGrpSigTmpBufferInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigOrGrpSigTmpBufferInfoIdxOfGwSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwSigMappingType, COM_CODE) Com_IsGwSigOrGrpSigTmpBufferInfoUsedOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwSigOrGrpSigTmpBufferInfoUsedOfGwSigMappingType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfGwSigMappingType, COM_CODE) Com_GetRxAccessInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIdxOfGwSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfGwSigMappingType, COM_CODE) Com_GetTxSigInfoIdxOfGwSigMapping(Com_GwSigMappingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigInfoIdxOfGwSigMappingType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_TmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfoType, COM_CODE) Com_GetTmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfo(Com_GwSigOrGrpSigTmpBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfoType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetGwEvent(Com_GwEventIterType Index, Com_GwEventType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwEvent(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoIdxOfGwGrpSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoUsedOfGwGrpSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfGwGrpSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoIdxOfGwGrpSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingEndIdxOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingStartIdxOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMappingUsedOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingEndIdxOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingStartIdxOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMappingUsedOfGwInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMappingEndIdxOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwGrpSigMappingStartIdxOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalGroupLengthInByteOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIdxOfGwSigGrpMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoIdxOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfoUsedOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoIdxOfGwSigMapping(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferEndIdxOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferLengthOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpTxSigBufferStartIdxOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwEvent(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwGrpSigMapping(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigGrpMapping(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigMapping(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt8TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt16TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferUInt64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt8TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt16TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferSInt64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferFloat32TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferFloat64TmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpTxSigBufferBufferArrayBasedTmpTxSigBufferOfGwSigOrGrpSigTmpBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
