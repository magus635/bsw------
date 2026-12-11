[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'groups'"!][!//
[!VAR "_hasRx" = "num:i($g_RxPduCount) > 0"!][!//
[!VAR "_hasTx" = "num:i($g_TxPduCount) > 0"!][!//
[!VAR "_hasGrp" = "num:i($g_PduGroupCount) > 0"!][!//
[!VAR "_aaRxSz" = "num:i(number(substring-before(substring-after($g_Sizes, '|AlwaysActiveRxComIPdus='), '|')))"!][!//
[!VAR "_aaTxSz" = "num:i(number(substring-before(substring-after($g_Sizes, '|AlwaysActiveTxComIPdus='), '|')))"!][!//
[!VAR "_hasAaRx" = "num:i($_aaRxSz) > 0"!][!//
[!VAR "_hasAaTx" = "num:i($_aaTxSz) > 0"!][!//
[!VAR "_rxIndSz" = "num:i(number(substring-before(substring-after($g_Sizes, '|RxPduInfoInd='), '|')))"!][!//
[!VAR "_txIndSz" = "num:i(number(substring-before(substring-after($g_Sizes, '|TxPduInfoInd='), '|')))"!][!//
[!VAR "_hasRxInd" = "num:i($_rxIndSz) > 0"!][!//
[!VAR "_hasTxInd" = "num:i($_txIndSz) > 0"!][!//
[!VAR "_grpSpecs" = "concat(
  'RxPduInfoIdxOfAlwaysActiveRxComIPdus|Com_RxPduInfoIdxOfAlwaysActiveRxComIPdusType|Com_GetRxPduInfoIdxOfAlwaysActiveRxComIPdus|Com_AlwaysActiveRxComIPdusIterType Index~',
  'TxPduInfoIdxOfAlwaysActiveTxComIPdus|Com_TxPduInfoIdxOfAlwaysActiveTxComIPdusType|Com_GetTxPduInfoIdxOfAlwaysActiveTxComIPdus|Com_AlwaysActiveTxComIPdusIterType Index~',
  'InvalidHndOfIPduGroupInfo|Com_InvalidHndOfIPduGroupInfoType|Com_IsInvalidHndOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'PartitionsRxStructIdxOfIPduGroupInfo|Com_PartitionsRxStructIdxOfIPduGroupInfoType|Com_GetPartitionsRxStructIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'PartitionsRxStructUsedOfIPduGroupInfo|Com_PartitionsRxStructUsedOfIPduGroupInfoType|Com_IsPartitionsRxStructUsedOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'PartitionsTxStructIdxOfIPduGroupInfo|Com_PartitionsTxStructIdxOfIPduGroupInfoType|Com_GetPartitionsTxStructIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'PartitionsTxStructUsedOfIPduGroupInfo|Com_PartitionsTxStructUsedOfIPduGroupInfoType|Com_IsPartitionsTxStructUsedOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'RxPduInfoIndEndIdxOfIPduGroupInfo|Com_RxPduInfoIndEndIdxOfIPduGroupInfoType|Com_GetRxPduInfoIndEndIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'RxPduInfoIndStartIdxOfIPduGroupInfo|Com_RxPduInfoIndStartIdxOfIPduGroupInfoType|Com_GetRxPduInfoIndStartIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'RxPduInfoIndUsedOfIPduGroupInfo|Com_RxPduInfoIndUsedOfIPduGroupInfoType|Com_IsRxPduInfoIndUsedOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'TxPduInfoIndEndIdxOfIPduGroupInfo|Com_TxPduInfoIndEndIdxOfIPduGroupInfoType|Com_GetTxPduInfoIndEndIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'TxPduInfoIndStartIdxOfIPduGroupInfo|Com_TxPduInfoIndStartIdxOfIPduGroupInfoType|Com_GetTxPduInfoIndStartIdxOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'TxPduInfoIndUsedOfIPduGroupInfo|Com_TxPduInfoIndUsedOfIPduGroupInfoType|Com_IsTxPduInfoIndUsedOfIPduGroupInfo|Com_IPduGroupInfoIterType Index~',
  'RxPduInfoInd|Com_RxPduInfoIndType|Com_GetRxPduInfoInd|Com_RxPduInfoIndIterType Index~',
  'TxPduInfoInd|Com_TxPduInfoIndType|Com_GetTxPduInfoInd|Com_TxPduInfoIndIterType Index')"!][!//
[!ENDNOCODE!][!//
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
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StateOfIPduGroupInfoType, COM_CODE) Com_GetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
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
[!IF "$_hasRx"!][!//
  return (Com_ActiveOfRxPduInfoType) ((Com_GetActiveOfRxPduInfoOfPCConfig()[(Index)]) != FALSE);
[!ELSE!][!//
  return (Com_ActiveOfRxPduInfoType) ((FALSE) != FALSE);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_ActiveOfTxPduInfoType, COM_CODE) Com_IsActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasTx"!][!//
  return (Com_ActiveOfTxPduInfoType) ((Com_GetActiveOfTxPduInfoOfPCConfig()[(Index)]) != FALSE);
[!ELSE!][!//
  return (Com_ActiveOfTxPduInfoType) ((FALSE) != FALSE);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StateOfIPduGroupInfoType, COM_CODE) Com_GetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$_hasGrp"!][!//
  return (Com_StateOfIPduGroupInfoType) (Com_GetStateOfIPduGroupInfoOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_StateOfIPduGroupInfoType) (0x00u);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_HasAnyInGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'false'"!][!//
[!IF "$g_Ret = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_grpSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfRxPduInfo(Com_ActiveOfRxPduInfoIterType Index, Com_ActiveOfRxPduInfoType Value)
{
[!IF "$_hasRx"!][!//
  Com_GetActiveOfRxPduInfoOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetActiveOfTxPduInfo(Com_ActiveOfTxPduInfoIterType Index, Com_ActiveOfTxPduInfoType Value)
{
[!IF "$_hasTx"!][!//
  Com_GetActiveOfTxPduInfoOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetStateOfIPduGroupInfo(Com_StateOfIPduGroupInfoIterType Index, Com_StateOfIPduGroupInfoType Value)
{
[!IF "$_hasGrp"!][!//
  Com_GetStateOfIPduGroupInfoOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfRxPduInfo(void)
{
  return (boolean) ([!IF "$_hasRx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasActiveOfTxPduInfo(void)
{
  return (boolean) ([!IF "$_hasTx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveRxComIPdus(void)
{
  return (boolean) ([!IF "$_hasAaRx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfAlwaysActiveRxComIPdus(void)
{
  return (boolean) ([!IF "$_hasAaRx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasAlwaysActiveTxComIPdus(void)
{
  return (boolean) ([!IF "$_hasAaTx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfAlwaysActiveTxComIPdus(void)
{
  return (boolean) ([!IF "$_hasAaTx"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfIPduGroupInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructUsedOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructUsedOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndEndIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasRxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndStartIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasRxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIndUsedOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasRxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndEndIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasTxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndStartIdxOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasTxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIndUsedOfIPduGroupInfo(void)
{
  return (boolean) ([!IF "$_hasGrp and $_hasTxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoInd(void)
{
  return (boolean) ([!IF "$_hasRxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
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
  return (boolean) ([!IF "$_hasGrp"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoInd(void)
{
  return (boolean) ([!IF "$_hasTxInd"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_IPDUGROUPHDLR_H */
[!ENDCODE!][!//
