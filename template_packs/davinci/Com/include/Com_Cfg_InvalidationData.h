[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_INVALIDATIONDATA_H)
# define COM_CFG_INVALIDATIONDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueArrayBasedType, COM_CODE) Com_GetSizeOfInvValueArrayBased(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueFloat32Type, COM_CODE) Com_GetSizeOfInvValueFloat32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueFloat64Type, COM_CODE) Com_GetSizeOfInvValueFloat64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt16Type, COM_CODE) Com_GetSizeOfInvValueSInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt32Type, COM_CODE) Com_GetSizeOfInvValueSInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt64Type, COM_CODE) Com_GetSizeOfInvValueSInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt8Type, COM_CODE) Com_GetSizeOfInvValueSInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSigGrpArrayAccessType, COM_CODE) Com_GetSizeOfInvValueSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt16Type, COM_CODE) Com_GetSizeOfInvValueUInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt32Type, COM_CODE) Com_GetSizeOfInvValueUInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt64Type, COM_CODE) Com_GetSizeOfInvValueUInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt8Type, COM_CODE) Com_GetSizeOfInvValueUInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxInvalidationInfoType, COM_CODE) Com_GetSizeOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxInvalidationInfoType, COM_CODE) Com_GetSizeOfTxInvalidationInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InvValueArrayBasedType, COM_CODE) Com_GetInvValueArrayBased(Com_InvValueArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueFloat32Type, COM_CODE) Com_GetInvValueFloat32(Com_InvValueFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueFloat64Type, COM_CODE) Com_GetInvValueFloat64(Com_InvValueFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt16Type, COM_CODE) Com_GetInvValueSInt16(Com_InvValueSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt32Type, COM_CODE) Com_GetInvValueSInt32(Com_InvValueSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt64Type, COM_CODE) Com_GetInvValueSInt64(Com_InvValueSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt8Type, COM_CODE) Com_GetInvValueSInt8(Com_InvValueSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSigGrpArrayAccessType, COM_CODE) Com_GetInvValueSigGrpArrayAccess(Com_InvValueSigGrpArrayAccessIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt16Type, COM_CODE) Com_GetInvValueUInt16(Com_InvValueUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt32Type, COM_CODE) Com_GetInvValueUInt32(Com_InvValueUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt64Type, COM_CODE) Com_GetInvValueUInt64(Com_InvValueUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt8Type, COM_CODE) Com_GetInvValueUInt8(Com_InvValueUInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueEndIdxOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueEndIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueLengthOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueLengthOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueStartIdxOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueStartIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingInvalidNotificationIdxOfRxInvalidationInfoType, COM_CODE) Com_GetReportingInvalidNotificationIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingInvalidNotificationUsedOfRxInvalidationInfoType, COM_CODE) Com_IsReportingInvalidNotificationUsedOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxInvalidationInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueEndIdxOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueEndIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueLengthOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueLengthOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueStartIdxOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueStartIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxInvalidationInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InvValueArrayBasedPtrType, COM_CODE) Com_GetAddrInvValueArrayBased(Com_InvValueArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueFloat32PtrType, COM_CODE) Com_GetAddrInvValueFloat32(Com_InvValueFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueFloat64PtrType, COM_CODE) Com_GetAddrInvValueFloat64(Com_InvValueFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt16PtrType, COM_CODE) Com_GetAddrInvValueSInt16(Com_InvValueSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt32PtrType, COM_CODE) Com_GetAddrInvValueSInt32(Com_InvValueSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt64PtrType, COM_CODE) Com_GetAddrInvValueSInt64(Com_InvValueSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSInt8PtrType, COM_CODE) Com_GetAddrInvValueSInt8(Com_InvValueSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueSigGrpArrayAccessPtrType, COM_CODE) Com_GetAddrInvValueSigGrpArrayAccess(Com_InvValueSigGrpArrayAccessIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt16PtrType, COM_CODE) Com_GetAddrInvValueUInt16(Com_InvValueUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt32PtrType, COM_CODE) Com_GetAddrInvValueUInt32(Com_InvValueUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt64PtrType, COM_CODE) Com_GetAddrInvValueUInt64(Com_InvValueUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_InvValueUInt8PtrType, COM_CODE) Com_GetAddrInvValueUInt8(Com_InvValueUInt8IterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueEndIdxOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueLengthOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueStartIdxOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingInvalidNotificationIdxOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingInvalidNotificationUsedOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueEndIdxOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueLengthOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueStartIdxOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxInvalidationInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt8InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt16InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt32InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt64InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt8InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt16InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt32InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt64InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat32InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat64InvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueArrayBasedInvValueOfRxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt8InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt16InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt32InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt64InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt8InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt16InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt32InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt64InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat32InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat64InvValueOfTxInvalidationInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueArrayBasedInvValueOfTxInvalidationInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueArrayBasedType, COM_CODE) Com_GetSizeOfInvValueArrayBased(void)
{
  return (Com_SizeOfInvValueArrayBasedType) Com_GetSizeOfInvValueArrayBasedOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueFloat32Type, COM_CODE) Com_GetSizeOfInvValueFloat32(void)
{
  return (Com_SizeOfInvValueFloat32Type) Com_GetSizeOfInvValueFloat32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueFloat64Type, COM_CODE) Com_GetSizeOfInvValueFloat64(void)
{
  return (Com_SizeOfInvValueFloat64Type) Com_GetSizeOfInvValueFloat64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt16Type, COM_CODE) Com_GetSizeOfInvValueSInt16(void)
{
  return (Com_SizeOfInvValueSInt16Type) Com_GetSizeOfInvValueSInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt32Type, COM_CODE) Com_GetSizeOfInvValueSInt32(void)
{
  return (Com_SizeOfInvValueSInt32Type) Com_GetSizeOfInvValueSInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt64Type, COM_CODE) Com_GetSizeOfInvValueSInt64(void)
{
  return (Com_SizeOfInvValueSInt64Type) Com_GetSizeOfInvValueSInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSInt8Type, COM_CODE) Com_GetSizeOfInvValueSInt8(void)
{
  return (Com_SizeOfInvValueSInt8Type) Com_GetSizeOfInvValueSInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueSigGrpArrayAccessType, COM_CODE) Com_GetSizeOfInvValueSigGrpArrayAccess(void)
{
  return (Com_SizeOfInvValueSigGrpArrayAccessType) Com_GetSizeOfInvValueSigGrpArrayAccessOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt16Type, COM_CODE) Com_GetSizeOfInvValueUInt16(void)
{
  return (Com_SizeOfInvValueUInt16Type) Com_GetSizeOfInvValueUInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt32Type, COM_CODE) Com_GetSizeOfInvValueUInt32(void)
{
  return (Com_SizeOfInvValueUInt32Type) Com_GetSizeOfInvValueUInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt64Type, COM_CODE) Com_GetSizeOfInvValueUInt64(void)
{
  return (Com_SizeOfInvValueUInt64Type) Com_GetSizeOfInvValueUInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfInvValueUInt8Type, COM_CODE) Com_GetSizeOfInvValueUInt8(void)
{
  return (Com_SizeOfInvValueUInt8Type) Com_GetSizeOfInvValueUInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxInvalidationInfoType, COM_CODE) Com_GetSizeOfRxInvalidationInfo(void)
{
  return (Com_SizeOfRxInvalidationInfoType) Com_GetSizeOfRxInvalidationInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxInvalidationInfoType, COM_CODE) Com_GetSizeOfTxInvalidationInfo(void)
{
  return (Com_SizeOfTxInvalidationInfoType) Com_GetSizeOfTxInvalidationInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InvValueArrayBasedType, COM_CODE) Com_GetInvValueArrayBased(Com_InvValueArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueArrayBasedType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueFloat32Type, COM_CODE) Com_GetInvValueFloat32(Com_InvValueFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueFloat32Type) (0.0F);
}
COM_LOCAL_INLINE FUNC(Com_InvValueFloat64Type, COM_CODE) Com_GetInvValueFloat64(Com_InvValueFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueFloat64Type) (0.0);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt16Type, COM_CODE) Com_GetInvValueSInt16(Com_InvValueSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt16Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt32Type, COM_CODE) Com_GetInvValueSInt32(Com_InvValueSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt32Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt64Type, COM_CODE) Com_GetInvValueSInt64(Com_InvValueSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt64Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt8Type, COM_CODE) Com_GetInvValueSInt8(Com_InvValueSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt8Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSigGrpArrayAccessType, COM_CODE) Com_GetInvValueSigGrpArrayAccess(Com_InvValueSigGrpArrayAccessIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSigGrpArrayAccessType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt16Type, COM_CODE) Com_GetInvValueUInt16(Com_InvValueUInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt16Type) (0x0000u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt32Type, COM_CODE) Com_GetInvValueUInt32(Com_InvValueUInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt32Type) (0x00000000u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt64Type, COM_CODE) Com_GetInvValueUInt64(Com_InvValueUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt64Type) (0x0000000000000000uLL);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt8Type, COM_CODE) Com_GetInvValueUInt8(Com_InvValueUInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt8Type) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueEndIdxOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueEndIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueEndIdxOfRxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueLengthOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueLengthOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueLengthOfRxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueOfRxInvalidationInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueStartIdxOfRxInvalidationInfoType, COM_CODE) Com_GetInvValueStartIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueStartIdxOfRxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingInvalidNotificationIdxOfRxInvalidationInfoType, COM_CODE) Com_GetReportingInvalidNotificationIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingInvalidNotificationIdxOfRxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingInvalidNotificationUsedOfRxInvalidationInfoType, COM_CODE) Com_IsReportingInvalidNotificationUsedOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingInvalidNotificationUsedOfRxInvalidationInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxInvalidationInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxInvalidationInfo(Com_RxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIdxOfRxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueEndIdxOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueEndIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueEndIdxOfTxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueLengthOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueLengthOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueLengthOfTxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueOfTxInvalidationInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_InvValueStartIdxOfTxInvalidationInfoType, COM_CODE) Com_GetInvValueStartIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueStartIdxOfTxInvalidationInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxInvalidationInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxInvalidationInfo(Com_TxInvalidationInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoIdxOfTxInvalidationInfoType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InvValueArrayBasedPtrType, COM_CODE) Com_GetAddrInvValueArrayBased(Com_InvValueArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueArrayBasedPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueFloat32PtrType, COM_CODE) Com_GetAddrInvValueFloat32(Com_InvValueFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueFloat32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueFloat64PtrType, COM_CODE) Com_GetAddrInvValueFloat64(Com_InvValueFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueFloat64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt16PtrType, COM_CODE) Com_GetAddrInvValueSInt16(Com_InvValueSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt16PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt32PtrType, COM_CODE) Com_GetAddrInvValueSInt32(Com_InvValueSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt64PtrType, COM_CODE) Com_GetAddrInvValueSInt64(Com_InvValueSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSInt8PtrType, COM_CODE) Com_GetAddrInvValueSInt8(Com_InvValueSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSInt8PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueSigGrpArrayAccessPtrType, COM_CODE) Com_GetAddrInvValueSigGrpArrayAccess(Com_InvValueSigGrpArrayAccessIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueSigGrpArrayAccessPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt16PtrType, COM_CODE) Com_GetAddrInvValueUInt16(Com_InvValueUInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt16PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt32PtrType, COM_CODE) Com_GetAddrInvValueUInt32(Com_InvValueUInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt64PtrType, COM_CODE) Com_GetAddrInvValueUInt64(Com_InvValueUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_InvValueUInt8PtrType, COM_CODE) Com_GetAddrInvValueUInt8(Com_InvValueUInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvValueUInt8PtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueArrayBased(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueFloat32(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueFloat64(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt16(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt32(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt64(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSInt8(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueSigGrpArrayAccess(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt16(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt32(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt64(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueUInt8(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueEndIdxOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueLengthOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueStartIdxOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingInvalidNotificationIdxOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingInvalidNotificationUsedOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueArrayBased(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueFloat32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueFloat64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueSigGrpArrayAccess(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfInvValueUInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxInvalidationInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxInvalidationInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueEndIdxOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueLengthOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvValueStartIdxOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt8InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt16InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt32InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt64InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt8InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt16InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt32InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt64InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat32InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat64InvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueArrayBasedInvValueOfRxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt8InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt16InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt32InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueUInt64InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt8InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt16InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt32InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueSInt64InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat32InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueFloat64InvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsInvValueArrayBasedInvValueOfTxInvalidationInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
