[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_DESCRIPTIONGATEWAYDATA_H)
# define COM_CFG_DESCRIPTIONGATEWAYDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetSizeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSizeOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfHandleRxDeferredGwDescriptionType, COM_CODE) Com_GetSizeOfHandleRxDeferredGwDescription(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfSourceDescriptionMaskType, COM_CODE) Com_GetSizeOfSourceDescriptionMask(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitSizeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetBitSizeOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_EndiannessOfGwDescriptionAccessInfoType, COM_CODE) Com_GetEndiannessOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfoType, COM_CODE) Com_GetGwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ImmediateProcessingOfGwDescriptionAccessInfoType, COM_CODE) Com_IsImmediateProcessingOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfoType, COM_CODE) Com_GetSourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxPduInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TypeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTypeOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfGwDescriptionAccessInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfGwDescriptionAccessInfoType, COM_CODE) Com_GetValidDlcOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetCprQueueIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwTxPduDescriptionInfoType, COM_CODE) Com_IsCprQueueUsedOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetGwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetGwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SourceMaxLengthOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSourceMaxLengthOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SourceMinStartBytePositionOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSourceMinStartBytePositionOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionType, COM_CODE) Com_GetHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index);
COM_LOCAL_INLINE FUNC(Com_SourceDescriptionMaskType, COM_CODE) Com_GetSourceDescriptionMask(Com_SourceDescriptionMaskIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SourceDescriptionMaskPtrType, COM_CODE) Com_GetAddrSourceDescriptionMask(Com_SourceDescriptionMaskIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitSizeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEndiannessOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasImmediateProcessingOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceMaxLengthOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceMinStartBytePositionOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescription(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwTxPduDescriptionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfHandleRxDeferredGwDescription(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSourceDescriptionMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceDescriptionMask(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANEndiannessOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANEndiannessOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsPENDINGTypeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGEREDTypeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGETypeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGE_WITHOUT_REPETITIONTypeOfGwDescriptionAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_WITHOUT_REPETITIONTypeOfGwDescriptionAccessInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetSizeOfGwDescriptionAccessInfo(void)
{
  return (Com_SizeOfGwDescriptionAccessInfoType) Com_GetSizeOfGwDescriptionAccessInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSizeOfGwTxPduDescriptionInfo(void)
{
  return (Com_SizeOfGwTxPduDescriptionInfoType) Com_GetSizeOfGwTxPduDescriptionInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfHandleRxDeferredGwDescriptionType, COM_CODE) Com_GetSizeOfHandleRxDeferredGwDescription(void)
{
  return (Com_SizeOfHandleRxDeferredGwDescriptionType) Com_GetSizeOfHandleRxDeferredGwDescriptionOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfSourceDescriptionMaskType, COM_CODE) Com_GetSizeOfSourceDescriptionMask(void)
{
  return (Com_SizeOfSourceDescriptionMaskType) Com_GetSizeOfSourceDescriptionMaskOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_BitSizeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetBitSizeOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_BitSizeOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_EndiannessOfGwDescriptionAccessInfoType, COM_CODE) Com_GetEndiannessOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EndiannessOfGwDescriptionAccessInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_GwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfoType, COM_CODE) Com_GetGwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ImmediateProcessingOfGwDescriptionAccessInfoType, COM_CODE) Com_IsImmediateProcessingOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ImmediateProcessingOfGwDescriptionAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_SourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfoType, COM_CODE) Com_GetSourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTxPduInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TypeOfGwDescriptionAccessInfoType, COM_CODE) Com_GetTypeOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TypeOfGwDescriptionAccessInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfGwDescriptionAccessInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoIdxOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfGwDescriptionAccessInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoUsedOfGwDescriptionAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfGwDescriptionAccessInfoType, COM_CODE) Com_GetValidDlcOfGwDescriptionAccessInfo(Com_GwDescriptionAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ValidDlcOfGwDescriptionAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetCprQueueIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueIdxOfGwTxPduDescriptionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_CprQueueUsedOfGwTxPduDescriptionInfoType, COM_CODE) Com_IsCprQueueUsedOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CprQueueUsedOfGwTxPduDescriptionInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetGwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetGwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SourceMaxLengthOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSourceMaxLengthOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SourceMaxLengthOfGwTxPduDescriptionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SourceMinStartBytePositionOfGwTxPduDescriptionInfoType, COM_CODE) Com_GetSourceMinStartBytePositionOfGwTxPduDescriptionInfo(Com_GwTxPduDescriptionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SourceMinStartBytePositionOfGwTxPduDescriptionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionType, COM_CODE) Com_GetHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxDeferredGwDescriptionType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SourceDescriptionMaskType, COM_CODE) Com_GetSourceDescriptionMask(Com_SourceDescriptionMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SourceDescriptionMaskType) (0x00u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SourceDescriptionMaskPtrType, COM_CODE) Com_GetAddrSourceDescriptionMask(Com_SourceDescriptionMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SourceDescriptionMaskPtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasBitSizeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEndiannessOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwRelativeDestinationStartBitIndexOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasImmediateProcessingOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceStartBitIndexBasedonMinSourceStartBytePositionOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueIdxOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCprQueueUsedOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfoEndIdxOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwDescriptionAccessInfoStartIdxOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceMaxLengthOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceMinStartBytePositionOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescription(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwTxPduDescriptionInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfHandleRxDeferredGwDescription(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSourceDescriptionMask(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSourceDescriptionMask(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBIG_ENDIANEndiannessOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsLITTLE_ENDIANEndiannessOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsPENDINGTypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGEREDTypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGETypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGE_WITHOUT_REPETITIONTypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_WITHOUT_REPETITIONTypeOfGwDescriptionAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubHandleRxDeferredGwDescription(Com_HandleRxDeferredGwDescriptionIterType Index, Com_HandleRxDeferredGwDescriptionType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
