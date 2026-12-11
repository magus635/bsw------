[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'rx'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_RxSignalBufferData.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_RXSIGNALBUFFERDATA_H)
# define COM_CFG_RXSIGNALBUFFERDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRxBufferInfoType, COM_CODE) Com_GetSizeOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDynSignalLengthType, COM_CODE) Com_GetSizeOfRxDynSignalLength(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDynSignalTmpLengthForSignalGroupsType, COM_CODE) Com_GetSizeOfRxDynSignalTmpLengthForSignalGroups(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigArrayAccessSigGrpBufferType, COM_CODE) Com_GetSizeOfRxSigArrayAccessSigGrpBuffer(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferArrayBasedType, COM_CODE) Com_GetSizeOfRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferFloat32Type, COM_CODE) Com_GetSizeOfRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferFloat64Type, COM_CODE) Com_GetSizeOfRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesArrayBasedType, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesArrayBased(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesFloat32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesFloat32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesFloat64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesFloat64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSigGrpArrayAccessType, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferArrayBasedType, COM_CODE) Com_GetSizeOfTmpRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferFloat32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferFloat64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt16Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt8Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt16Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt8Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt8(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'InitValueEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueLengthOfRxBufferInfoType, COM_CODE) Com_GetInitValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueOfRxBufferInfoType, COM_CODE) Com_GetInitValueOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueUsedOfRxBufferInfoType, COM_CODE) Com_IsInitValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueLengthOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueOfRxBufferInfo(Com_RxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueUsedOfRxBufferInfoType, COM_CODE) Com_IsRxDataTimeoutSubstitutionValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferUsedOfRxBufferInfoType, COM_CODE) Com_IsTmpSigBufferUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthType, COM_CODE) Com_GetRxDynSignalLength(Com_RxDynSignalLengthIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsType, COM_CODE) Com_GetRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigArrayAccessSigGrpBufferType, COM_CODE) Com_GetRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferArrayBasedType, COM_CODE) Com_GetRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat32Type, COM_CODE) Com_GetRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat64Type, COM_CODE) Com_GetRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt16Type, COM_CODE) Com_GetRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt32Type, COM_CODE) Com_GetRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt64Type, COM_CODE) Com_GetRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt8Type, COM_CODE) Com_GetRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesArrayBasedType, COM_CODE) Com_GetRxSigBufferSubValuesArrayBased(Com_RxSigBufferSubValuesArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat32Type, COM_CODE) Com_GetRxSigBufferSubValuesFloat32(Com_RxSigBufferSubValuesFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat64Type, COM_CODE) Com_GetRxSigBufferSubValuesFloat64(Com_RxSigBufferSubValuesFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt16Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt16(Com_RxSigBufferSubValuesSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt32Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt32(Com_RxSigBufferSubValuesSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt64Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt64(Com_RxSigBufferSubValuesSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt8Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt8(Com_RxSigBufferSubValuesSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSigGrpArrayAccessType, COM_CODE) Com_GetRxSigBufferSubValuesSigGrpArrayAccess(Com_RxSigBufferSubValuesSigGrpArrayAccessIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt16Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt16(Com_RxSigBufferSubValuesUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt32Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt32(Com_RxSigBufferSubValuesUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt64Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt64(Com_RxSigBufferSubValuesUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt8Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt8(Com_RxSigBufferSubValuesUInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt16Type, COM_CODE) Com_GetRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt32Type, COM_CODE) Com_GetRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt64Type, COM_CODE) Com_GetRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt8Type, COM_CODE) Com_GetRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferArrayBasedType, COM_CODE) Com_GetTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat32Type, COM_CODE) Com_GetTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat64Type, COM_CODE) Com_GetTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt16Type, COM_CODE) Com_GetTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt32Type, COM_CODE) Com_GetTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt64Type, COM_CODE) Com_GetTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt8Type, COM_CODE) Com_GetTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt16Type, COM_CODE) Com_GetTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt32Type, COM_CODE) Com_GetTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt64Type, COM_CODE) Com_GetTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt8Type, COM_CODE) Com_GetTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'InitValueEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueLengthOfRxBufferInfoType, COM_CODE) Com_GetInitValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueOfRxBufferInfoType, COM_CODE) Com_GetInitValueOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueUsedOfRxBufferInfoType, COM_CODE) Com_IsInitValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferUsedOfRxBufferInfoType, COM_CODE) Com_IsTmpSigBufferUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index);
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index, Com_RxSigBufferFloat32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index, Com_RxSigBufferFloat64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index, Com_TmpRxSigBufferFloat32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index, Com_TmpRxSigBufferFloat64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxSigArrayAccessSigGrpBufferPtrType, COM_CODE) Com_GetAddrRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferArrayBasedPtrType, COM_CODE) Com_GetAddrRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat32PtrType, COM_CODE) Com_GetAddrRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat64PtrType, COM_CODE) Com_GetAddrRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesArrayBasedPtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesArrayBased(Com_RxSigBufferSubValuesArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesFloat32(Com_RxSigBufferSubValuesFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesFloat64(Com_RxSigBufferSubValuesFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt16(Com_RxSigBufferSubValuesSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt32(Com_RxSigBufferSubValuesSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt64(Com_RxSigBufferSubValuesSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt8(Com_RxSigBufferSubValuesSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSigGrpArrayAccessPtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSigGrpArrayAccess(Com_RxSigBufferSubValuesSigGrpArrayAccessIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt16(Com_RxSigBufferSubValuesUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt32(Com_RxSigBufferSubValuesUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt64(Com_RxSigBufferSubValuesUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt8(Com_RxSigBufferSubValuesUInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferArrayBasedPtrType, COM_CODE) Com_GetAddrTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt16PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt8PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt16PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt8PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueEndIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueLengthOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueStartIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueUsedOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueLengthOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueUsedOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferEndIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferLengthOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferStartIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferEndIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferLengthOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferStartIdxOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferUsedOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroups(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigArrayAccessSigGrpBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDynSignalLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDynSignalTmpLengthForSignalGroups(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigArrayAccessSigGrpBuffer(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSigGrpArrayAccess(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferArrayBased(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferFloat32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferFloat64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt8(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt16(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt32(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt64(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt8(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt8InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt16InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt32InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt64InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt8InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt16InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt32InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt64InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat32InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat64InitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesArrayBasedInitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSigGrpArrayAccessInitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoInitValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt8RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt16RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt8RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt16RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesArrayBasedRxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSigGrpArrayAccessRxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoRxDataTimeoutSubstitutionValueOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt8RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt16RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt32RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt64RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt8RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt16RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt32RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt64RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferFloat32RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferFloat64RxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferArrayBasedRxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigArrayAccessSigGrpBufferRxSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt8TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt16TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt32TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt64TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt8TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt16TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt32TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt64TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferFloat32TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferFloat64TmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferArrayBasedTmpSigBufferOfRxBufferInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoTmpSigBufferOfRxBufferInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDynSignalLength(Com_RxDynSignalLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDynSignalLength(Com_RxDynSignalLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRxBufferInfoType, COM_CODE) Com_GetSizeOfRxBufferInfo(void)
{
  return (Com_SizeOfRxBufferInfoType) Com_GetSizeOfRxBufferInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDynSignalLengthType, COM_CODE) Com_GetSizeOfRxDynSignalLength(void)
{
  return (Com_SizeOfRxDynSignalLengthType) Com_GetSizeOfRxDynSignalLengthOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxDynSignalTmpLengthForSignalGroupsType, COM_CODE) Com_GetSizeOfRxDynSignalTmpLengthForSignalGroups(void)
{
  return (Com_SizeOfRxDynSignalTmpLengthForSignalGroupsType) Com_GetSizeOfRxDynSignalTmpLengthForSignalGroupsOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigArrayAccessSigGrpBufferType, COM_CODE) Com_GetSizeOfRxSigArrayAccessSigGrpBuffer(void)
{
  return (Com_SizeOfRxSigArrayAccessSigGrpBufferType) Com_GetSizeOfRxSigArrayAccessSigGrpBufferOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferArrayBasedType, COM_CODE) Com_GetSizeOfRxSigBufferArrayBased(void)
{
  return (Com_SizeOfRxSigBufferArrayBasedType) Com_GetSizeOfRxSigBufferArrayBasedOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferFloat32Type, COM_CODE) Com_GetSizeOfRxSigBufferFloat32(void)
{
  return (Com_SizeOfRxSigBufferFloat32Type) Com_GetSizeOfRxSigBufferFloat32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferFloat64Type, COM_CODE) Com_GetSizeOfRxSigBufferFloat64(void)
{
  return (Com_SizeOfRxSigBufferFloat64Type) Com_GetSizeOfRxSigBufferFloat64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt16(void)
{
  return (Com_SizeOfRxSigBufferSInt16Type) Com_GetSizeOfRxSigBufferSInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt32(void)
{
  return (Com_SizeOfRxSigBufferSInt32Type) Com_GetSizeOfRxSigBufferSInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt64(void)
{
  return (Com_SizeOfRxSigBufferSInt64Type) Com_GetSizeOfRxSigBufferSInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSInt8(void)
{
  return (Com_SizeOfRxSigBufferSInt8Type) Com_GetSizeOfRxSigBufferSInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesArrayBasedType, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesArrayBased(void)
{
  return (Com_SizeOfRxSigBufferSubValuesArrayBasedType) Com_GetSizeOfRxSigBufferSubValuesArrayBasedOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesFloat32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesFloat32(void)
{
  return (Com_SizeOfRxSigBufferSubValuesFloat32Type) Com_GetSizeOfRxSigBufferSubValuesFloat32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesFloat64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesFloat64(void)
{
  return (Com_SizeOfRxSigBufferSubValuesFloat64Type) Com_GetSizeOfRxSigBufferSubValuesFloat64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt16(void)
{
  return (Com_SizeOfRxSigBufferSubValuesSInt16Type) Com_GetSizeOfRxSigBufferSubValuesSInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt32(void)
{
  return (Com_SizeOfRxSigBufferSubValuesSInt32Type) Com_GetSizeOfRxSigBufferSubValuesSInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt64(void)
{
  return (Com_SizeOfRxSigBufferSubValuesSInt64Type) Com_GetSizeOfRxSigBufferSubValuesSInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSInt8(void)
{
  return (Com_SizeOfRxSigBufferSubValuesSInt8Type) Com_GetSizeOfRxSigBufferSubValuesSInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesSigGrpArrayAccessType, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesSigGrpArrayAccess(void)
{
  return (Com_SizeOfRxSigBufferSubValuesSigGrpArrayAccessType) Com_GetSizeOfRxSigBufferSubValuesSigGrpArrayAccessOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt16(void)
{
  return (Com_SizeOfRxSigBufferSubValuesUInt16Type) Com_GetSizeOfRxSigBufferSubValuesUInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt32(void)
{
  return (Com_SizeOfRxSigBufferSubValuesUInt32Type) Com_GetSizeOfRxSigBufferSubValuesUInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt64(void)
{
  return (Com_SizeOfRxSigBufferSubValuesUInt64Type) Com_GetSizeOfRxSigBufferSubValuesUInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferSubValuesUInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferSubValuesUInt8(void)
{
  return (Com_SizeOfRxSigBufferSubValuesUInt8Type) Com_GetSizeOfRxSigBufferSubValuesUInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt16Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt16(void)
{
  return (Com_SizeOfRxSigBufferUInt16Type) Com_GetSizeOfRxSigBufferUInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt32Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt32(void)
{
  return (Com_SizeOfRxSigBufferUInt32Type) Com_GetSizeOfRxSigBufferUInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt64Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt64(void)
{
  return (Com_SizeOfRxSigBufferUInt64Type) Com_GetSizeOfRxSigBufferUInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigBufferUInt8Type, COM_CODE) Com_GetSizeOfRxSigBufferUInt8(void)
{
  return (Com_SizeOfRxSigBufferUInt8Type) Com_GetSizeOfRxSigBufferUInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferArrayBasedType, COM_CODE) Com_GetSizeOfTmpRxSigBufferArrayBased(void)
{
  return (Com_SizeOfTmpRxSigBufferArrayBasedType) Com_GetSizeOfTmpRxSigBufferArrayBasedOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferFloat32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferFloat32(void)
{
  return (Com_SizeOfTmpRxSigBufferFloat32Type) Com_GetSizeOfTmpRxSigBufferFloat32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferFloat64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferFloat64(void)
{
  return (Com_SizeOfTmpRxSigBufferFloat64Type) Com_GetSizeOfTmpRxSigBufferFloat64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt16Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt16(void)
{
  return (Com_SizeOfTmpRxSigBufferSInt16Type) Com_GetSizeOfTmpRxSigBufferSInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt32(void)
{
  return (Com_SizeOfTmpRxSigBufferSInt32Type) Com_GetSizeOfTmpRxSigBufferSInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt64(void)
{
  return (Com_SizeOfTmpRxSigBufferSInt64Type) Com_GetSizeOfTmpRxSigBufferSInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferSInt8Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferSInt8(void)
{
  return (Com_SizeOfTmpRxSigBufferSInt8Type) Com_GetSizeOfTmpRxSigBufferSInt8OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt16Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt16(void)
{
  return (Com_SizeOfTmpRxSigBufferUInt16Type) Com_GetSizeOfTmpRxSigBufferUInt16OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt32Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt32(void)
{
  return (Com_SizeOfTmpRxSigBufferUInt32Type) Com_GetSizeOfTmpRxSigBufferUInt32OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt64Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt64(void)
{
  return (Com_SizeOfTmpRxSigBufferUInt64Type) Com_GetSizeOfTmpRxSigBufferUInt64OfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTmpRxSigBufferUInt8Type, COM_CODE) Com_GetSizeOfTmpRxSigBufferUInt8(void)
{
  return (Com_SizeOfTmpRxSigBufferUInt8Type) Com_GetSizeOfTmpRxSigBufferUInt8OfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'InitValueEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueLengthOfRxBufferInfoType, COM_CODE) Com_GetInitValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueOfRxBufferInfoType, COM_CODE) Com_GetInitValueOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueUsedOfRxBufferInfoType, COM_CODE) Com_IsInitValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueUsedOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueLengthOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDataTimeoutSubstitutionValueLengthOfRxBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDataTimeoutSubstitutionValueOfRxBufferInfoType) (COM_NO_RXDATATIMEOUTSUBSTITUTIONVALUEOFRXBUFFERINFO);
}
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDataTimeoutSubstitutionValueUsedOfRxBufferInfoType, COM_CODE) Com_IsRxDataTimeoutSubstitutionValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDataTimeoutSubstitutionValueUsedOfRxBufferInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferUsedOfRxBufferInfoType, COM_CODE) Com_IsTmpSigBufferUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferUsedOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthType, COM_CODE) Com_GetRxDynSignalLength(Com_RxDynSignalLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalLengthType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsType, COM_CODE) Com_GetRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalTmpLengthForSignalGroupsType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxSigArrayAccessSigGrpBufferType, COM_CODE) Com_GetRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigArrayAccessSigGrpBufferType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferArrayBasedType, COM_CODE) Com_GetRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferArrayBasedType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat32Type, COM_CODE) Com_GetRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferFloat32Type) (0.0F);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat64Type, COM_CODE) Com_GetRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferFloat64Type) (0.0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt16Type, COM_CODE) Com_GetRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt16Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt32Type, COM_CODE) Com_GetRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt32Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt64Type, COM_CODE) Com_GetRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt64Type) (0LL);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt8Type, COM_CODE) Com_GetRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt8Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesArrayBasedType, COM_CODE) Com_GetRxSigBufferSubValuesArrayBased(Com_RxSigBufferSubValuesArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesArrayBasedType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat32Type, COM_CODE) Com_GetRxSigBufferSubValuesFloat32(Com_RxSigBufferSubValuesFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesFloat32Type) (0.0F);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat64Type, COM_CODE) Com_GetRxSigBufferSubValuesFloat64(Com_RxSigBufferSubValuesFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesFloat64Type) (0.0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt16Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt16(Com_RxSigBufferSubValuesSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt16Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt32Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt32(Com_RxSigBufferSubValuesSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt32Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt64Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt64(Com_RxSigBufferSubValuesSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt64Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt8Type, COM_CODE) Com_GetRxSigBufferSubValuesSInt8(Com_RxSigBufferSubValuesSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt8Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSigGrpArrayAccessType, COM_CODE) Com_GetRxSigBufferSubValuesSigGrpArrayAccess(Com_RxSigBufferSubValuesSigGrpArrayAccessIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSigGrpArrayAccessType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt16Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt16(Com_RxSigBufferSubValuesUInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt16='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt16Type) (Com_GetRxSigBufferSubValuesUInt16OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferSubValuesUInt16Type) (0x0000u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt32Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt32(Com_RxSigBufferSubValuesUInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt32='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt32Type) (Com_GetRxSigBufferSubValuesUInt32OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferSubValuesUInt32Type) (0x00000000u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt64Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt64(Com_RxSigBufferSubValuesUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesUInt64Type) (0x0000000000000000uLL);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt8Type, COM_CODE) Com_GetRxSigBufferSubValuesUInt8(Com_RxSigBufferSubValuesUInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt8='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt8Type) (Com_GetRxSigBufferSubValuesUInt8OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferSubValuesUInt8Type) (0x00u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt16Type, COM_CODE) Com_GetRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt16Type) (Com_GetRxSigBufferUInt16OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferUInt16Type) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt32Type, COM_CODE) Com_GetRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt32Type) (Com_GetRxSigBufferUInt32OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferUInt32Type) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt64Type, COM_CODE) Com_GetRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferUInt64Type) (0uLL);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt8Type, COM_CODE) Com_GetRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt8Type) (Com_GetRxSigBufferUInt8OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_RxSigBufferUInt8Type) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferArrayBasedType, COM_CODE) Com_GetTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferArrayBasedType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat32Type, COM_CODE) Com_GetTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferFloat32Type) (0.0F);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat64Type, COM_CODE) Com_GetTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferFloat64Type) (0.0);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt16Type, COM_CODE) Com_GetTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt16Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt32Type, COM_CODE) Com_GetTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt32Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt64Type, COM_CODE) Com_GetTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt64Type) (0LL);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt8Type, COM_CODE) Com_GetTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt8Type) (0);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt16Type, COM_CODE) Com_GetTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt16Type) (Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TmpRxSigBufferUInt16Type) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt32Type, COM_CODE) Com_GetTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt32Type) (Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TmpRxSigBufferUInt32Type) (0u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt64Type, COM_CODE) Com_GetTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferUInt64Type) (0uLL);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt8Type, COM_CODE) Com_GetTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt8Type) (Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TmpRxSigBufferUInt8Type) (0u);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'InitValueEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueEndIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueLengthOfRxBufferInfoType, COM_CODE) Com_GetInitValueLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueOfRxBufferInfoType, COM_CODE) Com_GetInitValueOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueStartIdxOfRxBufferInfoType, COM_CODE) Com_GetInitValueStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitValueUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitValueUsedOfRxBufferInfoType, COM_CODE) Com_IsInitValueUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitValueUsedOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetRxSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferEndIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferEndIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferEndIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferEndIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferLengthOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferLengthOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferLengthOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferLengthOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferStartIdxOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferStartIdxOfRxBufferInfoType, COM_CODE) Com_GetTmpSigBufferStartIdxOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferStartIdxOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TmpSigBufferUsedOfRxBufferInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TmpSigBufferUsedOfRxBufferInfoType, COM_CODE) Com_IsTmpSigBufferUsedOfRxBufferInfo(Com_RxBufferInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpSigBufferUsedOfRxBufferInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index, Com_RxSigBufferFloat32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index, Com_RxSigBufferFloat64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt16OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt32OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt8OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index, Com_TmpRxSigBufferFloat32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index, Com_TmpRxSigBufferFloat64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RxSigArrayAccessSigGrpBufferPtrType, COM_CODE) Com_GetAddrRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigArrayAccessSigGrpBufferPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferArrayBasedPtrType, COM_CODE) Com_GetAddrRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferArrayBasedPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat32PtrType, COM_CODE) Com_GetAddrRxSigBufferFloat32(Com_RxSigBufferFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferFloat32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferFloat64PtrType, COM_CODE) Com_GetAddrRxSigBufferFloat64(Com_RxSigBufferFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferFloat64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt16PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSInt8PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesArrayBasedPtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesArrayBased(Com_RxSigBufferSubValuesArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesArrayBasedPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesFloat32(Com_RxSigBufferSubValuesFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesFloat32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesFloat64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesFloat64(Com_RxSigBufferSubValuesFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesFloat64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt16(Com_RxSigBufferSubValuesSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt16PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt32(Com_RxSigBufferSubValuesSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt64(Com_RxSigBufferSubValuesSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSInt8(Com_RxSigBufferSubValuesSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSInt8PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesSigGrpArrayAccessPtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesSigGrpArrayAccess(Com_RxSigBufferSubValuesSigGrpArrayAccessIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesSigGrpArrayAccessPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt16(Com_RxSigBufferSubValuesUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt16='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt16PtrType) (&(Com_GetRxSigBufferSubValuesUInt16OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesUInt16PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt32(Com_RxSigBufferSubValuesUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt32='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt32PtrType) (&(Com_GetRxSigBufferSubValuesUInt32OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesUInt32PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt64(Com_RxSigBufferSubValuesUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesUInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferSubValuesUInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferSubValuesUInt8(Com_RxSigBufferSubValuesUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt8='), '|'))) > 0"!][!//
  return (Com_RxSigBufferSubValuesUInt8PtrType) (&(Com_GetRxSigBufferSubValuesUInt8OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferSubValuesUInt8PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt16PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt16PtrType) (&(Com_GetRxSigBufferUInt16OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferUInt16PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt32PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt32PtrType) (&(Com_GetRxSigBufferUInt32OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferUInt32PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt64PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferUInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RxSigBufferUInt8PtrType, COM_CODE) Com_GetAddrRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  return (Com_RxSigBufferUInt8PtrType) (&(Com_GetRxSigBufferUInt8OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigBufferUInt8PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferArrayBasedPtrType, COM_CODE) Com_GetAddrTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferArrayBasedPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferFloat32(Com_TmpRxSigBufferFloat32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferFloat32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferFloat64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferFloat64(Com_TmpRxSigBufferFloat64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferFloat64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt16PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt16PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt32PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferSInt8PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferSInt8PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt16PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt16PtrType) (&(Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferUInt16PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt32PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt32PtrType) (&(Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferUInt32PtrType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt64PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferUInt64PtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_TmpRxSigBufferUInt8PtrType, COM_CODE) Com_GetAddrTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  return (Com_TmpRxSigBufferUInt8PtrType) (&(Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)]));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  return (Com_TmpRxSigBufferUInt8PtrType) (NULL_PTR);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxBufferInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueEndIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitValueEndIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueLengthOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitValueLengthOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitValueOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueStartIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitValueStartIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitValueUsedOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitValueUsedOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueEndIdxOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueLengthOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueStartIdxOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDataTimeoutSubstitutionValueUsedOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferEndIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigBufferEndIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferLengthOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigBufferLengthOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigBufferOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferStartIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigBufferStartIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferEndIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'TmpSigBufferEndIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferLengthOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'TmpSigBufferLengthOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'TmpSigBufferOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferStartIdxOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'TmpSigBufferStartIdxOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpSigBufferUsedOfRxBufferInfo(void)
{
[!CALL "Com_GetField", "key" = "'TmpSigBufferUsedOfRxBufferInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLength(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxDynSignalLength='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroups(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxDynSignalTmpLengthForSignalGroups='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigArrayAccessSigGrpBuffer(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigArrayAccessSigGrpBuffer='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferArrayBased(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferArrayBased='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferFloat32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferFloat32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferFloat64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferFloat64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesArrayBased(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesArrayBased='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesFloat32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesFloat32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesFloat64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesFloat64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesSInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesSInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesSInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesSInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesSigGrpArrayAccess(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesSigGrpArrayAccess='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferSubValuesUInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferSubValuesUInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigBufferUInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxBufferInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDynSignalLength(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxDynSignalTmpLengthForSignalGroups(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigArrayAccessSigGrpBuffer(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferArrayBased(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferFloat32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferFloat64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesArrayBased(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesFloat32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesFloat64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesSigGrpArrayAccess(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferSubValuesUInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigBufferUInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferArrayBased(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferFloat32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferFloat64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferSInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt16(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt32(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt64(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTmpRxSigBufferUInt8(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferArrayBased(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferArrayBased='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferFloat32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferFloat32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferFloat64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferFloat64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferSInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferSInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferSInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferSInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferSInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt16(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt32(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt64(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt64='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTmpRxSigBufferUInt8(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt8InitValueOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas8 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt16InitValueOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas16 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt32InitValueOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas32 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt64InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt8InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt16InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt32InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt64InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat32InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat64InitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesArrayBasedInitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSigGrpArrayAccessInitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoInitValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt8RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt16RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesUInt64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt8RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt16RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSInt64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat32RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesFloat64RxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesArrayBasedRxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSubValuesSigGrpArrayAccessRxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoRxDataTimeoutSubstitutionValueOfRxBufferInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxBufferInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt8RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas8 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt16RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas16 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt32RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas32 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferUInt64RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt8RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt16RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt32RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferSInt64RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferFloat32RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferFloat64RxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigBufferArrayBasedRxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxSigArrayAccessSigGrpBufferRxSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt8TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas8 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt16TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas16 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt32TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) ([!IF "$g_RxBufHas32 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferUInt64TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt8TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt16TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt32TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferSInt64TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferFloat32TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferFloat64TmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTmpRxSigBufferArrayBasedTmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNoTmpSigBufferOfRxBufferInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDynSignalLength(Com_RxDynSignalLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt16OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt32OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt8OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDynSignalLength(Com_RxDynSignalLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt16OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt32OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetRxSigBufferUInt8OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt16(Index, (Com_GetRxSigBufferUInt16OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt32(Index, (Com_GetRxSigBufferUInt32OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt8(Index, (Com_GetRxSigBufferUInt8OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt16(Index, (Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt32(Index, (Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt8(Index, (Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDynSignalLength(Com_RxDynSignalLengthIterType Index, Com_RxDynSignalLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxDynSignalTmpLengthForSignalGroups(Com_RxDynSignalTmpLengthForSignalGroupsIterType Index, Com_RxDynSignalTmpLengthForSignalGroupsType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigArrayAccessSigGrpBuffer(Com_RxSigArrayAccessSigGrpBufferIterType Index, Com_RxSigArrayAccessSigGrpBufferType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferArrayBased(Com_RxSigBufferArrayBasedIterType Index, Com_RxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt16(Com_RxSigBufferSInt16IterType Index, Com_RxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt32(Com_RxSigBufferSInt32IterType Index, Com_RxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt64(Com_RxSigBufferSInt64IterType Index, Com_RxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferSInt8(Com_RxSigBufferSInt8IterType Index, Com_RxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt16(Com_RxSigBufferUInt16IterType Index, Com_RxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt16(Index, (Com_GetRxSigBufferUInt16OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt32(Com_RxSigBufferUInt32IterType Index, Com_RxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt32(Index, (Com_GetRxSigBufferUInt32OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt64(Com_RxSigBufferUInt64IterType Index, Com_RxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRxSigBufferUInt8(Com_RxSigBufferUInt8IterType Index, Com_RxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_SetRxSigBufferUInt8(Index, (Com_GetRxSigBufferUInt8OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferArrayBased(Com_TmpRxSigBufferArrayBasedIterType Index, Com_TmpRxSigBufferArrayBasedType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt16(Com_TmpRxSigBufferSInt16IterType Index, Com_TmpRxSigBufferSInt16Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt32(Com_TmpRxSigBufferSInt32IterType Index, Com_TmpRxSigBufferSInt32Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt64(Com_TmpRxSigBufferSInt64IterType Index, Com_TmpRxSigBufferSInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferSInt8(Com_TmpRxSigBufferSInt8IterType Index, Com_TmpRxSigBufferSInt8Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt16(Com_TmpRxSigBufferUInt16IterType Index, Com_TmpRxSigBufferUInt16Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt16='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt16(Index, (Com_GetTmpRxSigBufferUInt16OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt32(Com_TmpRxSigBufferUInt32IterType Index, Com_TmpRxSigBufferUInt32Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt32='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt32(Index, (Com_GetTmpRxSigBufferUInt32OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt64(Com_TmpRxSigBufferUInt64IterType Index, Com_TmpRxSigBufferUInt64Type Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTmpRxSigBufferUInt8(Com_TmpRxSigBufferUInt8IterType Index, Com_TmpRxSigBufferUInt8Type Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TmpRxSigBufferUInt8='), '|'))) > 0"!][!//
  Com_SetTmpRxSigBufferUInt8(Index, (Com_GetTmpRxSigBufferUInt8OfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_RXSIGNALBUFFERDATA_H */
[!ENDCODE!][!//
