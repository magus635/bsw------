[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'rx'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_ReceptionProcessingData.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_RECEPTIONPROCESSINGDATA_H)
# define COM_CFG_RECEPTIONPROCESSINGDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetSizeOfIPduGroupInfoOfRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoType, COM_CODE) Com_GetSizeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoGrpSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoGrpSigInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoIndType, COM_CODE) Com_GetSizeOfRxAccessInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxInvalidationInfoIndType, COM_CODE) Com_GetSizeOfRxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduInfoType, COM_CODE) Com_GetSizeOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigGrpInfoType, COM_CODE) Com_GetSizeOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigGrpInfoIndType, COM_CODE) Com_GetSizeOfRxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigInfoType, COM_CODE) Com_GetSizeOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoIndType, COM_CODE) Com_GetSizeOfRxTOutInfoInd(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoInd(Com_IPduGroupInfoOfRxPduInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ApplTypeOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ApplTypeOfRxAccessInfoType, COM_CODE) Com_GetApplTypeOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetDeserializerInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsDeserializerInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_FilterInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetFilterInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_FilterInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsFilterInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetGwInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsGwInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxAccessInfoType, COM_CODE) Com_IsInvalidHndOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxBufferInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoMinProcGwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoMinProcGwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoMinProcGwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoMinProcGwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoShdwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoShdwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthIdxOfRxAccessInfoType, COM_CODE) Com_GetRxDynSignalLengthIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthUsedOfRxAccessInfoType, COM_CODE) Com_IsRxDynSignalLengthUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfoType, COM_CODE) Com_GetRxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfoType, COM_CODE) Com_IsRxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalLengthInByteOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalLengthInByteOfRxAccessInfoType, COM_CODE) Com_GetSignalLengthInByteOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfRxAccessInfoType, COM_CODE) Com_GetStartByteInPduPositionOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndType, COM_CODE) Com_GetRxAccessInfoGrpSigInd(Com_RxAccessInfoGrpSigIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndType, COM_CODE) Com_GetRxAccessInfoInd(Com_RxAccessInfoIndIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndType, COM_CODE) Com_GetRxInvalidationInfoInd(Com_RxInvalidationInfoIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetGwInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetGwInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxPduInfoType, COM_CODE) Com_IsGwInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetGwTxPduDescriptionInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetGwTxPduDescriptionInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoUsedOfRxPduInfoType, COM_CODE) Com_IsGwTxPduDescriptionInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxDeferredGwDescriptionIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxDeferredGwDescriptionUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxPduDeferredIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxPduDeferredUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxPduInfoType, COM_CODE) Com_IsInvalidHndOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MainFunctionRouteSignalsStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRouteSignalsStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MainFunctionRouteSignalsStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRouteSignalsStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRxStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutIdxOfRxPduInfoType, COM_CODE) Com_GetReportingRxIPduCalloutIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutUsedOfRxPduInfoType, COM_CODE) Com_IsReportingRxIPduCalloutUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxAccessInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferLengthOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferLengthOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferUsedOfRxPduInfoType, COM_CODE) Com_IsRxDefPduBufferUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxMetaDataBufferInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxMetaDataBufferInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigGrpInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxTpInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTpInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTpInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTpInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'SignalProcessingOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfRxPduInfoType, COM_CODE) Com_GetSignalProcessingOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfRxPduInfoType, COM_CODE) Com_GetTypeOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfRxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_FilterEventOfRxSigGrpInfoType, COM_CODE) Com_IsFilterEventOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetGwInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsGwInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxSigGrpInfoType, COM_CODE) Com_IsInvalidHndOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigGrpInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigGrpInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxInvalidationInfoIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxInvalidationInfoIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxInvalidationInfoIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ShdBufferRequiredOfRxSigGrpInfoType, COM_CODE) Com_IsShdBufferRequiredOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'StartBytePositionOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartBytePositionOfRxSigGrpInfoType, COM_CODE) Com_GetStartBytePositionOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigGrpInfoType, COM_CODE) Com_GetValidDlcOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndType, COM_CODE) Com_GetRxSigGrpInfoInd(Com_RxSigGrpInfoIndIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxSigInfoType, COM_CODE) Com_GetGwInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxSigInfoType, COM_CODE) Com_IsGwInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxInvalidationInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxInvalidationInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfRxSigInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfRxSigInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigInfoType, COM_CODE) Com_GetValidDlcOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndType, COM_CODE) Com_GetRxTOutInfoInd(Com_RxTOutInfoIndIterType Index);
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoInd(Com_IPduGroupInfoOfRxPduInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ApplTypeOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ApplTypeOfRxAccessInfoType, COM_CODE) Com_GetApplTypeOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetDeserializerInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsDeserializerInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoShdwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoShdwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalLengthInByteOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalLengthInByteOfRxAccessInfoType, COM_CODE) Com_GetSignalLengthInByteOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfRxAccessInfoType, COM_CODE) Com_GetStartByteInPduPositionOfRxAccessInfo(Com_RxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndType, COM_CODE) Com_GetRxAccessInfoGrpSigInd(Com_RxAccessInfoGrpSigIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndType, COM_CODE) Com_GetRxAccessInfoInd(Com_RxAccessInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxPduDeferredIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxPduDeferredUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRxStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutIdxOfRxPduInfoType, COM_CODE) Com_GetReportingRxIPduCalloutIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutUsedOfRxPduInfoType, COM_CODE) Com_IsReportingRxIPduCalloutUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxAccessInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferLengthOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferLengthOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferUsedOfRxPduInfoType, COM_CODE) Com_IsRxDefPduBufferUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigGrpInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfRxPduInfoType, COM_CODE) Com_GetSignalProcessingOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfRxPduInfoType, COM_CODE) Com_GetTypeOfRxPduInfo(Com_RxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfRxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartBytePositionOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartBytePositionOfRxSigGrpInfoType, COM_CODE) Com_GetStartBytePositionOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigGrpInfoType, COM_CODE) Com_GetValidDlcOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndType, COM_CODE) Com_GetRxSigGrpInfoInd(Com_RxSigGrpInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigInfoType, COM_CODE) Com_GetValidDlcOfRxSigInfo(Com_RxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndType, COM_CODE) Com_GetRxTOutInfoInd(Com_RxTOutInfoIndIterType Index);
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfoUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterInfoUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoMinProcGwBufferIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoMinProcGwBufferUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoShdwBufferIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoShdwBufferUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLengthIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLengthUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalLengthInByteOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescriptionIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescriptionUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferredIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferredUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRouteSignalsStructIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRouteSignalsStructUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxIPduCalloutIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxIPduCalloutUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferLengthOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndEndIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndStartIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfoIdxOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfoUsedOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalProcessingOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasArrayAccessUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterEventOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndEndIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndStartIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasShdBufferRequiredOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartBytePositionOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationUsedOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoUsedOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfoOfRxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoGrpSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfoInd(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT8ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT16ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT16ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT32ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT32ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT64ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT64ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8_NApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8_DYNApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsZEROBITApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsFLOAT32ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsFLOAT64ApplTypeOfRxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsDEFERREDSignalProcessingOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsIMMEDIATESignalProcessingOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALTypeOfRxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTPTypeOfRxPduInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetSizeOfIPduGroupInfoOfRxPduInfoInd(void)
{
  return (Com_SizeOfIPduGroupInfoOfRxPduInfoIndType) Com_GetSizeOfIPduGroupInfoOfRxPduInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoType, COM_CODE) Com_GetSizeOfRxAccessInfo(void)
{
  return (Com_SizeOfRxAccessInfoType) Com_GetSizeOfRxAccessInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoGrpSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoGrpSigInd(void)
{
  return (Com_SizeOfRxAccessInfoGrpSigIndType) Com_GetSizeOfRxAccessInfoGrpSigIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoIndType, COM_CODE) Com_GetSizeOfRxAccessInfoInd(void)
{
  return (Com_SizeOfRxAccessInfoIndType) Com_GetSizeOfRxAccessInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxInvalidationInfoIndType, COM_CODE) Com_GetSizeOfRxInvalidationInfoInd(void)
{
  return (Com_SizeOfRxInvalidationInfoIndType) Com_GetSizeOfRxInvalidationInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduInfoType, COM_CODE) Com_GetSizeOfRxPduInfo(void)
{
  return (Com_SizeOfRxPduInfoType) Com_GetSizeOfRxPduInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigGrpInfoType, COM_CODE) Com_GetSizeOfRxSigGrpInfo(void)
{
  return (Com_SizeOfRxSigGrpInfoType) Com_GetSizeOfRxSigGrpInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigGrpInfoIndType, COM_CODE) Com_GetSizeOfRxSigGrpInfoInd(void)
{
  return (Com_SizeOfRxSigGrpInfoIndType) Com_GetSizeOfRxSigGrpInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxSigInfoType, COM_CODE) Com_GetSizeOfRxSigInfo(void)
{
  return (Com_SizeOfRxSigInfoType) Com_GetSizeOfRxSigInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoIndType, COM_CODE) Com_GetSizeOfRxTOutInfoInd(void)
{
  return (Com_SizeOfRxTOutInfoIndType) Com_GetSizeOfRxTOutInfoIndOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoInd(Com_IPduGroupInfoOfRxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ApplTypeOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ApplTypeOfRxAccessInfoType, COM_CODE) Com_GetApplTypeOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ApplTypeOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetDeserializerInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DeserializerInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsDeserializerInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DeserializerInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_FilterInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetFilterInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_FilterInfoIdxOfRxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_FilterInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsFilterInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_FilterInfoUsedOfRxAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetGwInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoIdxOfRxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsGwInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoUsedOfRxAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxAccessInfoType, COM_CODE) Com_IsInvalidHndOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfRxAccessInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxBufferInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoMinProcGwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoMinProcGwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoMinProcGwBufferIdxOfRxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoMinProcGwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoMinProcGwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoMinProcGwBufferUsedOfRxAccessInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoShdwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoShdwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthIdxOfRxAccessInfoType, COM_CODE) Com_GetRxDynSignalLengthIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalLengthIdxOfRxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDynSignalLengthUsedOfRxAccessInfoType, COM_CODE) Com_IsRxDynSignalLengthUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalLengthUsedOfRxAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfoType, COM_CODE) Com_GetRxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfoType, COM_CODE) Com_IsRxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalLengthInByteOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalLengthInByteOfRxAccessInfoType, COM_CODE) Com_GetSignalLengthInByteOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalLengthInByteOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfRxAccessInfoType, COM_CODE) Com_GetStartByteInPduPositionOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndType, COM_CODE) Com_GetRxAccessInfoGrpSigInd(Com_RxAccessInfoGrpSigIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndType, COM_CODE) Com_GetRxAccessInfoInd(Com_RxAccessInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndType, COM_CODE) Com_GetRxInvalidationInfoInd(Com_RxInvalidationInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetGwInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoEndIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetGwInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoStartIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxPduInfoType, COM_CODE) Com_IsGwInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetGwTxPduDescriptionInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwTxPduDescriptionInfoEndIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetGwTxPduDescriptionInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwTxPduDescriptionInfoStartIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwTxPduDescriptionInfoUsedOfRxPduInfoType, COM_CODE) Com_IsGwTxPduDescriptionInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwTxPduDescriptionInfoUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxDeferredGwDescriptionIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxDeferredGwDescriptionIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_HandleRxDeferredGwDescriptionUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxDeferredGwDescriptionUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxDeferredGwDescriptionUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxPduDeferredIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxPduDeferredIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxPduDeferredUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxPduDeferredUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxPduInfoType, COM_CODE) Com_IsInvalidHndOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfRxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_MainFunctionRouteSignalsStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRouteSignalsStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRouteSignalsStructIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_MainFunctionRouteSignalsStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRouteSignalsStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRouteSignalsStructUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRxStructIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRxStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRxStructUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataLengthOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsRxStructIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutIdxOfRxPduInfoType, COM_CODE) Com_GetReportingRxIPduCalloutIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxIPduCalloutIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutUsedOfRxPduInfoType, COM_CODE) Com_IsReportingRxIPduCalloutUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxIPduCalloutUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxAccessInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferLengthOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferLengthOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferLengthOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferUsedOfRxPduInfoType, COM_CODE) Com_IsRxDefPduBufferUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxMetaDataBufferInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxMetaDataBufferInfoIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxMetaDataBufferInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxMetaDataBufferInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxMetaDataBufferInfoUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigGrpInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxTpInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTpInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpInfoIdxOfRxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTpInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTpInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTpInfoUsedOfRxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'SignalProcessingOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfRxPduInfoType, COM_CODE) Com_GetSignalProcessingOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalProcessingOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfRxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfRxPduInfoType, COM_CODE) Com_GetTypeOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TypeOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfRxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ArrayAccessUsedOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_FilterEventOfRxSigGrpInfoType, COM_CODE) Com_IsFilterEventOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_FilterEventOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetGwInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsGwInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfRxSigGrpInfoType, COM_CODE) Com_IsInvalidHndOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigGrpInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigGrpInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxInvalidationInfoIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoIndEndIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxInvalidationInfoIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoIndStartIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxInvalidationInfoIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoIndUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ShdBufferRequiredOfRxSigGrpInfoType, COM_CODE) Com_IsShdBufferRequiredOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ShdBufferRequiredOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'StartBytePositionOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartBytePositionOfRxSigGrpInfoType, COM_CODE) Com_GetStartBytePositionOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartBytePositionOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoIdxOfRxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfRxSigGrpInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoUsedOfRxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigGrpInfoType, COM_CODE) Com_GetValidDlcOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ValidDlcOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndType, COM_CODE) Com_GetRxSigGrpInfoInd(Com_RxSigGrpInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_GwInfoIdxOfRxSigInfoType, COM_CODE) Com_GetGwInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoIdxOfRxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwInfoUsedOfRxSigInfoType, COM_CODE) Com_IsGwInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwInfoUsedOfRxSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationUsedOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxInvalidationInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoIdxOfRxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxInvalidationInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxInvalidationInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxInvalidationInfoUsedOfRxSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoIdxOfRxSigInfoType, COM_CODE) Com_GetUpdateBitInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoIdxOfRxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UpdateBitInfoUsedOfRxSigInfoType, COM_CODE) Com_IsUpdateBitInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitInfoUsedOfRxSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigInfoType, COM_CODE) Com_GetValidDlcOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ValidDlcOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndType, COM_CODE) Com_GetRxTOutInfoInd(Com_RxTOutInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoInd(Com_IPduGroupInfoOfRxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ApplTypeOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ApplTypeOfRxAccessInfoType, COM_CODE) Com_GetApplTypeOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ApplTypeOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetDeserializerInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DeserializerInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'DeserializerInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_DeserializerInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsDeserializerInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DeserializerInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType, COM_CODE) Com_GetRxBufferInfoShdwBufferIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoShdwBufferIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoShdwBufferUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoShdwBufferUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxBufferInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxBufferInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxBufferInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxBufferInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxAccessInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxAccessInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalLengthInByteOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalLengthInByteOfRxAccessInfoType, COM_CODE) Com_GetSignalLengthInByteOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalLengthInByteOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfRxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfRxAccessInfoType, COM_CODE) Com_GetStartByteInPduPositionOfRxAccessInfo(Com_RxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfRxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndType, COM_CODE) Com_GetRxAccessInfoGrpSigInd(Com_RxAccessInfoGrpSigIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndType, COM_CODE) Com_GetRxAccessInfoInd(Com_RxAccessInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredIdxOfRxPduInfoType, COM_CODE) Com_GetHandleRxPduDeferredIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxPduDeferredIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_HandleRxPduDeferredUsedOfRxPduInfoType, COM_CODE) Com_IsHandleRxPduDeferredUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_HandleRxPduDeferredUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRxStructIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructUsedOfRxPduInfoType, COM_CODE) Com_IsMainFunctionRxStructUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRxStructUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfRxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataLengthOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsRxStructIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsRxStructIdxOfRxPduInfoType, COM_CODE) Com_GetPartitionsRxStructIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsRxStructIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutIdxOfRxPduInfoType, COM_CODE) Com_GetReportingRxIPduCalloutIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxIPduCalloutIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingRxIPduCalloutUsedOfRxPduInfoType, COM_CODE) Com_IsReportingRxIPduCalloutUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxIPduCalloutUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxAccessInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxAccessInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferLengthOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferLengthOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferLengthOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferLengthOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxDefPduBufferStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxDefPduBufferUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxDefPduBufferUsedOfRxPduInfoType, COM_CODE) Com_IsRxDefPduBufferUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxDefPduBufferUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigGrpInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigGrpInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxSigInfoStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxSigInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigInfoUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndEndIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndEndIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndEndIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndEndIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndStartIdxOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndStartIdxOfRxPduInfoType, COM_CODE) Com_GetRxTOutInfoIndStartIdxOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndStartIdxOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoIndUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxPduInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfRxPduInfoType, COM_CODE) Com_GetSignalProcessingOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalProcessingOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfRxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfRxPduInfoType, COM_CODE) Com_GetTypeOfRxPduInfo(Com_RxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TypeOfRxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfRxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ArrayAccessUsedOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndUsedOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType, COM_CODE) Com_IsRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoGrpSigIndUsedOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxSigGrpInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartBytePositionOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartBytePositionOfRxSigGrpInfoType, COM_CODE) Com_GetStartBytePositionOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartBytePositionOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigGrpInfoType, COM_CODE) Com_GetValidDlcOfRxSigGrpInfo(Com_RxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ValidDlcOfRxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxSigGrpInfoIndType, COM_CODE) Com_GetRxSigGrpInfoInd(Com_RxSigGrpInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxSigGrpInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationIdxOfRxSigInfoType, COM_CODE) Com_GetReportingIndicationNotificationIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingIndicationNotificationUsedOfRxSigInfoType, COM_CODE) Com_IsReportingIndicationNotificationUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIndicationNotificationUsedOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxAccessInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxAccessInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIdxOfRxSigInfoType, COM_CODE) Com_GetRxTOutInfoIdxOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIdxOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoUsedOfRxSigInfoType, COM_CODE) Com_IsRxTOutInfoUsedOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoUsedOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ValidDlcOfRxSigInfoType, COM_CODE) Com_GetValidDlcOfRxSigInfo(Com_RxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ValidDlcOfRxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'RxTOutInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_RxTOutInfoIndType, COM_CODE) Com_GetRxTOutInfoInd(Com_RxTOutInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxTOutInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxAccessInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasApplTypeOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'ApplTypeOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfoIdxOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'DeserializerInfoIdxOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDeserializerInfoUsedOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'DeserializerInfoUsedOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterInfoIdxOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterInfoUsedOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoIdxOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxBufferInfoIdxOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoMinProcGwBufferIdxOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoMinProcGwBufferUsedOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoShdwBufferIdxOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferIdxOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoShdwBufferUsedOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxBufferInfoShdwBufferUsedOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoUsedOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxBufferInfoUsedOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLengthIdxOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalLengthUsedOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroupsIdxOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDynSignalTmpLengthForSignalGroupsUsedOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalLengthInByteOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'SignalLengthInByteOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfRxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfRxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigInd(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoInd(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxInvalidationInfoInd='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxPduInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoEndIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoStartIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoEndIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoStartIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTxPduDescriptionInfoUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescriptionIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxDeferredGwDescriptionUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferredIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasHandleRxPduDeferredUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'HandleRxPduDeferredUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfRxPduInfoIndUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRouteSignalsStructIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRouteSignalsStructUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'MainFunctionRxStructIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructUsedOfRxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_RxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsRxStructIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'PartitionsRxStructIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxIPduCalloutIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxIPduCalloutUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingRxIPduCalloutUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIndUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoIndUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxDefPduBufferEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferLengthOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxDefPduBufferLengthOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxDefPduBufferStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxDefPduBufferUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxDefPduBufferUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxMetaDataBufferInfoUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoIndUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoIndUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigInfoEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigInfoStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfoUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxSigInfoUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndEndIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndEndIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndStartIdxOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndStartIdxOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIndUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIndUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfoIdxOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTpInfoUsedOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalProcessingOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'SignalProcessingOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfRxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TypeOfRxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigGrpInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasArrayAccessUsedOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasFilterEventOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndEndIdxOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndStartIdxOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoGrpSigIndUsedOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoGrpSigIndUsedOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxBufferInfoUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndEndIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndStartIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIndUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxPduInfoIdxOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasShdBufferRequiredOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartBytePositionOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'StartBytePositionOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfRxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfRxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigGrpInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'RxSigGrpInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxSigInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|RxSigInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoIdxOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwInfoUsedOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationIdxOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationIdxOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIndicationNotificationUsedOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingIndicationNotificationUsedOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoIdxOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxAccessInfoIdxOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoIdxOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxInvalidationInfoUsedOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoIdxOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoIdxOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoUsedOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoUsedOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoIdxOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfoUsedOfRxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasValidDlcOfRxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'ValidDlcOfRxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'RxTOutInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfoOfRxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoGrpSigInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxInvalidationInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigGrpInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigGrpInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxSigInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8ApplTypeOfRxAccessInfo(void)
{
  return (boolean) ([!IF "$g_RxAccHasUInt8 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT8ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT16ApplTypeOfRxAccessInfo(void)
{
  return (boolean) ([!IF "$g_RxAccHasUInt16 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT16ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT32ApplTypeOfRxAccessInfo(void)
{
  return (boolean) ([!IF "$g_RxAccHasUInt32 = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT32ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT64ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsSINT64ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8_NApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsUINT8_DYNApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsZEROBITApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsFLOAT32ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsFLOAT64ApplTypeOfRxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsDEFERREDSignalProcessingOfRxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_RxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsIMMEDIATESignalProcessingOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALTypeOfRxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_RxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTPTypeOfRxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_RECEPTIONPROCESSINGDATA_H */
[!ENDCODE!][!//
