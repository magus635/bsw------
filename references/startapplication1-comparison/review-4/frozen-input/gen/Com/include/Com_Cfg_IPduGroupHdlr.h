/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_IPduGroupHdlr.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_IPDUGROUPHDLR_H)
# define COM_CFG_IPDUGROUPHDLR_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfActiveOfRxPduInfoType, COM_CODE) Com_GetSizeOfActiveOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfActiveOfTxPduInfoType, COM_CODE) Com_GetSizeOfActiveOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfAlwaysActiveRxComIPdusType, COM_CODE) Com_GetSizeOfAlwaysActiveRxComIPdus(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfAlwaysActiveTxComIPdusType, COM_CODE) Com_GetSizeOfAlwaysActiveTxComIPdus(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoType, COM_CODE) Com_GetSizeOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduInfoIndType, COM_CODE) Com_GetSizeOfRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfStateOfIPduGroupInfoType, COM_CODE) Com_GetSizeOfStateOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInfoIndType, COM_CODE) Com_GetSizeOfTxPduInfoInd(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ActiveOfRxPduInfoType, COM_CODE) Com_IsActiveOfRxPduInfo(Com_ActiveOfRxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ActiveOfTxPduInfoType, COM_CODE) Com_IsActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfAlwaysActiveRxComIPdusType, COM_CODE) Com_GetRxPduInfoIdxOfAlwaysActiveRxComIPdus(Com_AlwaysActiveRxComIPdusIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfAlwaysActiveTxComIPdusType, COM_CODE) Com_GetTxPduInfoIdxOfAlwaysActiveTxComIPdus(Com_AlwaysActiveTxComIPdusIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfIPduGroupInfoType, COM_CODE) Com_IsInvalidHndOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndEndIdxOfIPduGroupInfoType, COM_CODE) Com_GetRxPduInfoIndEndIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndStartIdxOfIPduGroupInfoType, COM_CODE) Com_GetRxPduInfoIndStartIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndEndIdxOfIPduGroupInfoType, COM_CODE) Com_GetTxPduInfoIndEndIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndStartIdxOfIPduGroupInfoType, COM_CODE) Com_GetTxPduInfoIndStartIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_StateOfIPduGroupInfoType, COM_CODE) Com_GetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfIPduGroupInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructUsedOfIPduGroupInfoType, COM_CODE) Com_IsPartitionsRxStructUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfIPduGroupInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructUsedOfIPduGroupInfoType, COM_CODE) Com_IsPartitionsTxStructUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndUsedOfIPduGroupInfoType, COM_CODE) Com_IsRxPduInfoIndUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndUsedOfIPduGroupInfoType, COM_CODE) Com_IsTxPduInfoIndUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndType, COM_CODE) Com_GetRxPduInfoInd(Com_RxPduInfoIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndType, COM_CODE) Com_GetTxPduInfoInd(Com_TxPduInfoIndIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfRxPduInfo(Com_ActiveOfRxPduInfoIterType Index, Com_ActiveOfRxPduInfoType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index, Com_ActiveOfTxPduInfoType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index, Com_StateOfIPduGroupInfoType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveRxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfAlwaysActiveRxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveTxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfAlwaysActiveTxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructUsedOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructUsedOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndEndIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndStartIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndUsedOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndEndIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndStartIdxOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndUsedOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfActiveOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfActiveOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfAlwaysActiveRxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfAlwaysActiveTxComIPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfStateOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStateOfIPduGroupInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoInd(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfActiveOfRxPduInfoType, COM_CODE) Com_GetSizeOfActiveOfRxPduInfo(void)
{
  return (Com_SizeOfActiveOfRxPduInfoType) Com_GetSizeOfActiveOfRxPduInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfActiveOfTxPduInfoType, COM_CODE) Com_GetSizeOfActiveOfTxPduInfo(void)
{
  return (Com_SizeOfActiveOfTxPduInfoType) Com_GetSizeOfActiveOfTxPduInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfAlwaysActiveRxComIPdusType, COM_CODE) Com_GetSizeOfAlwaysActiveRxComIPdus(void)
{
  return (Com_SizeOfAlwaysActiveRxComIPdusType) Com_GetSizeOfAlwaysActiveRxComIPdusOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfAlwaysActiveTxComIPdusType, COM_CODE) Com_GetSizeOfAlwaysActiveTxComIPdus(void)
{
  return (Com_SizeOfAlwaysActiveTxComIPdusType) Com_GetSizeOfAlwaysActiveTxComIPdusOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoType, COM_CODE) Com_GetSizeOfIPduGroupInfo(void)
{
  return (Com_SizeOfIPduGroupInfoType) Com_GetSizeOfIPduGroupInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduInfoIndType, COM_CODE) Com_GetSizeOfRxPduInfoInd(void)
{
  return (Com_SizeOfRxPduInfoIndType) Com_GetSizeOfRxPduInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfStateOfIPduGroupInfoType, COM_CODE) Com_GetSizeOfStateOfIPduGroupInfo(void)
{
  return (Com_SizeOfStateOfIPduGroupInfoType) Com_GetSizeOfStateOfIPduGroupInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInfoIndType, COM_CODE) Com_GetSizeOfTxPduInfoInd(void)
{
  return (Com_SizeOfTxPduInfoIndType) Com_GetSizeOfTxPduInfoIndOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ActiveOfRxPduInfoType, COM_CODE) Com_IsActiveOfRxPduInfo(Com_ActiveOfRxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ActiveOfRxPduInfoType) ((Com_GetActiveOfRxPduInfoOfPCConfig()[(Index)]) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ActiveOfTxPduInfoType, COM_CODE) Com_IsActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ActiveOfTxPduInfoType) ((Com_GetActiveOfTxPduInfoOfPCConfig()[(Index)]) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfAlwaysActiveRxComIPdusType, COM_CODE) Com_GetRxPduInfoIdxOfAlwaysActiveRxComIPdus(Com_AlwaysActiveRxComIPdusIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfAlwaysActiveRxComIPdusType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfAlwaysActiveTxComIPdusType, COM_CODE) Com_GetTxPduInfoIdxOfAlwaysActiveTxComIPdus(Com_AlwaysActiveTxComIPdusIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfAlwaysActiveTxComIPdusType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfIPduGroupInfoType, COM_CODE) Com_IsInvalidHndOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfIPduGroupInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndEndIdxOfIPduGroupInfoType, COM_CODE) Com_GetRxPduInfoIndEndIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIndEndIdxOfIPduGroupInfoType) (Com_GetIPduGroupInfoOfPCConfig()[(Index)].RxPduInfoIndEndIdxOfIPduGroupInfo);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndStartIdxOfIPduGroupInfoType, COM_CODE) Com_GetRxPduInfoIndStartIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIndStartIdxOfIPduGroupInfoType) (Com_GetIPduGroupInfoOfPCConfig()[(Index)].RxPduInfoIndStartIdxOfIPduGroupInfo);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndEndIdxOfIPduGroupInfoType, COM_CODE) Com_GetTxPduInfoIndEndIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIndEndIdxOfIPduGroupInfoType) (Com_GetIPduGroupInfoOfPCConfig()[(Index)].TxPduInfoIndEndIdxOfIPduGroupInfo);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndStartIdxOfIPduGroupInfoType, COM_CODE) Com_GetTxPduInfoIndStartIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIndStartIdxOfIPduGroupInfoType) (Com_GetIPduGroupInfoOfPCConfig()[(Index)].TxPduInfoIndStartIdxOfIPduGroupInfo);
}
COM_LOCAL_INLINE FUNC(Com_StateOfIPduGroupInfoType, COM_CODE) Com_GetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StateOfIPduGroupInfoType) (Com_GetStateOfIPduGroupInfoOfPCConfig()[(Index)]);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfIPduGroupInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsRxStructIdxOfIPduGroupInfoType) 0u;
}
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructUsedOfIPduGroupInfoType, COM_CODE) Com_IsPartitionsRxStructUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsRxStructUsedOfIPduGroupInfoType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfIPduGroupInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsTxStructIdxOfIPduGroupInfoType) 0u;
}
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructUsedOfIPduGroupInfoType, COM_CODE) Com_IsPartitionsTxStructUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsTxStructUsedOfIPduGroupInfoType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndUsedOfIPduGroupInfoType, COM_CODE) Com_IsRxPduInfoIndUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIndUsedOfIPduGroupInfoType) (((boolean)(Com_GetRxPduInfoIndStartIdxOfIPduGroupInfo(Index) != COM_NO_RXPDUINFOINDSTARTIDXOFIPDUGROUPINFO)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndUsedOfIPduGroupInfoType, COM_CODE) Com_IsTxPduInfoIndUsedOfIPduGroupInfo(Com_IPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIndUsedOfIPduGroupInfoType) (((boolean)(Com_GetTxPduInfoIndStartIdxOfIPduGroupInfo(Index) != COM_NO_TXPDUINFOINDSTARTIDXOFIPDUGROUPINFO)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIndType, COM_CODE) Com_GetRxPduInfoInd(Com_RxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIndType) ((Com_RxPduInfoIndType)((Index)));
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIndType, COM_CODE) Com_GetTxPduInfoInd(Com_TxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIndType) ((Com_TxPduInfoIndType)((Index)));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfRxPduInfo(Com_ActiveOfRxPduInfoIterType Index, Com_ActiveOfRxPduInfoType Value)
{
  Com_GetActiveOfRxPduInfoOfPCConfig()[(Index)] = (Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index, Com_ActiveOfTxPduInfoType Value)
{
  Com_GetActiveOfTxPduInfoOfPCConfig()[(Index)] = (Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index, Com_StateOfIPduGroupInfoType Value)
{
  Com_GetStateOfIPduGroupInfoOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfRxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfTxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveRxComIPdus(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfAlwaysActiveRxComIPdus(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveTxComIPdus(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfAlwaysActiveTxComIPdus(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfIPduGroupInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructUsedOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructUsedOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndEndIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndStartIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndUsedOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndEndIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndStartIdxOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndUsedOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfActiveOfRxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfActiveOfTxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfAlwaysActiveRxComIPdus(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfAlwaysActiveTxComIPdus(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfStateOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStateOfIPduGroupInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_IPDUGROUPHDLR_H */
