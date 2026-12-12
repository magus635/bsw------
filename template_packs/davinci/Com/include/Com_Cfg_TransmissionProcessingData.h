[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'tx'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_TransmissionProcessingData.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TRANSMISSIONPROCESSINGDATA_H)
# define COM_CFG_TRANSMISSIONPROCESSINGDATA_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCallDeferredConfirmationNotificationType, COM_CODE) Com_GetSizeOfCallDeferredConfirmationNotification(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfDynamicInitialLengthType, COM_CODE) Com_GetSizeOfDynamicInitialLength(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetSizeOfIPduGroupInfoOfTxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingConfirmationNotificationIndType, COM_CODE) Com_GetSizeOfReportingConfirmationNotificationInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingErrorNotificationIndType, COM_CODE) Com_GetSizeOfReportingErrorNotificationInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfSigGrpEventFlagType, COM_CODE) Com_GetSizeOfSigGrpEventFlag(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxAccessInfoType, COM_CODE) Com_GetSizeOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxGrpSigInfoType, COM_CODE) Com_GetSizeOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxInvalidationInfoIndType, COM_CODE) Com_GetSizeOfTxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInfoType, COM_CODE) Com_GetSizeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxProcessingPdusType, COM_CODE) Com_GetSizeOfTxProcessingPdus(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSduLengthType, COM_CODE) Com_GetSizeOfTxSduLength(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpInfoType, COM_CODE) Com_GetSizeOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpInfoIndType, COM_CODE) Com_GetSizeOfTxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpOnChangeMaskType, COM_CODE) Com_GetSizeOfTxSigGrpOnChangeMask(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigInfoType, COM_CODE) Com_GetSizeOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTmpPduLengthType, COM_CODE) Com_GetSizeOfTxTmpPduLength(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfWaitingForConfirmationType, COM_CODE) Com_GetSizeOfWaitingForConfirmation(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CallDeferredConfirmationNotificationType, COM_CODE) Com_IsCallDeferredConfirmationNotification(Com_CallDeferredConfirmationNotificationIterType Index);
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthType, COM_CODE) Com_GetDynamicInitialLength(Com_DynamicInitialLengthIterType Index);
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoInd(Com_IPduGroupInfoOfTxPduInfoIndIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndType, COM_CODE) Com_GetReportingConfirmationNotificationInd(Com_ReportingConfirmationNotificationIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndType, COM_CODE) Com_GetReportingErrorNotificationInd(Com_ReportingErrorNotificationIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_SigGrpEventFlagType, COM_CODE) Com_GetSigGrpEventFlag(Com_SigGrpEventFlagIterType Index);
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthIdxOfTxAccessInfoType, COM_CODE) Com_GetDynamicInitialLengthIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthUsedOfTxAccessInfoType, COM_CODE) Com_IsDynamicInitialLengthUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxAccessInfoType, COM_CODE) Com_IsInvalidHndOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxGrpSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxGrpSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxInvalidationInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxInvalidationInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxGrpSigInfoType, COM_CODE) Com_GetByteLengthOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxGrpSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTransferPropertyFilterInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTransferPropertyFilterInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxGrpSigInfoType, COM_CODE) Com_IsTriggeredOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxSigGrpInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxTmpPduLengthIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTxTmpPduLengthUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxGrpSigInfoType, COM_CODE) Com_IsWithoutRepOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndType, COM_CODE) Com_GetTxInvalidationInfoInd(Com_TxInvalidationInfoIndIterType Index);
[!CALL "Com_GetField", "key" = "'CancellationSupportOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_CancellationSupportOfTxPduInfoType, COM_CODE) Com_IsCancellationSupportOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ClrUbOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ClrUbOfTxPduInfoType, COM_CODE) Com_GetClrUbOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoMDTTimerIdxOfTxPduInfoType, COM_CODE) Com_GetComTimerInfoMDTTimerIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoMDTTimerUsedOfTxPduInfoType, COM_CODE) Com_IsComTimerInfoMDTTimerUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'ExternalIdOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ExternalIdOfTxPduInfoType, COM_CODE) Com_GetExternalIdOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_GwTimeoutInfoIdxOfTxPduInfoType, COM_CODE) Com_GetGwTimeoutInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_GwTimeoutInfoUsedOfTxPduInfoType, COM_CODE) Com_IsGwTimeoutInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitModeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitModeOfTxPduInfoType, COM_CODE) Com_IsInitModeOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxPduInfoType, COM_CODE) Com_IsInvalidHndOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'MainFunctionTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetMainFunctionTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfTxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RepetitionInfoIdxOfTxPduInfoType, COM_CODE) Com_GetRepetitionInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepetitionInfoUsedOfTxPduInfoType, COM_CODE) Com_IsRepetitionInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetReportingConfirmationNotificationIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetReportingConfirmationNotificationIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndUsedOfTxPduInfoType, COM_CODE) Com_IsReportingConfirmationNotificationIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetReportingErrorNotificationIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetReportingErrorNotificationIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndUsedOfTxPduInfoType, COM_CODE) Com_IsReportingErrorNotificationIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingIPduTriggerTransmitCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingIPduTriggerTransmitCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingIPduTriggerTransmitCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingIPduTriggerTransmitCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingTxIPduCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingTxIPduCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfTxPduInfoType, COM_CODE) Com_GetSignalProcessingOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoDynSigIdxOfTxPduInfoType, COM_CODE) Com_GetTxAccessInfoDynSigIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoDynSigUsedOfTxPduInfoType, COM_CODE) Com_IsTxAccessInfoDynSigUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxMetaDataBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxMetaDataBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxMetaDataBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxMetaDataBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxModeFalseIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeFalseIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeFalseIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeTrueIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeTrueIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeTrueIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduFilterInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxPduFilterInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsTxSigGrpInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTOutInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxTOutInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxTOutInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxTOutInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxTpInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxTpInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxTpInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxTpInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TypeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfTxPduInfoType, COM_CODE) Com_GetTypeOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxProcessingPdus'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxProcessingPdusType, COM_CODE) Com_GetTxPduInfoIdxOfTxProcessingPdus(Com_TxProcessingPdusIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSduLengthType, COM_CODE) Com_GetTxSduLength(Com_TxSduLengthIterType Index);
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfTxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxSigGrpInfoType, COM_CODE) Com_IsInvalidHndOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeOffsetOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeOffsetOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeStartPositionOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeStartPositionOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TransferPropertyOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyOfTxSigGrpInfoType, COM_CODE) Com_GetTransferPropertyOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxInvalidationInfoIndEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxInvalidationInfoIndStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxInvalidationInfoIndUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndType, COM_CODE) Com_GetTxSigGrpInfoInd(Com_TxSigGrpInfoIndIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskType, COM_CODE) Com_GetTxSigGrpOnChangeMask(Com_TxSigGrpOnChangeMaskIterType Index);
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxSigInfoType, COM_CODE) Com_GetByteLengthOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTransferPropertyFilterInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoUsedOfTxSigInfoType, COM_CODE) Com_IsTransferPropertyFilterInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxSigInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TriggeredOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxSigInfoType, COM_CODE) Com_IsTriggeredOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfTxSigInfo(Com_TxSigInfoIterType Index);
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'WithoutRepOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxSigInfoType, COM_CODE) Com_IsWithoutRepOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthType, COM_CODE) Com_GetTxTmpPduLength(Com_TxTmpPduLengthIterType Index);
COM_LOCAL_INLINE FUNC(Com_WaitingForConfirmationType, COM_CODE) Com_IsWaitingForConfirmation(Com_WaitingForConfirmationIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoInd(Com_IPduGroupInfoOfTxPduInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxGrpSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxGrpSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxGrpSigInfoType, COM_CODE) Com_GetByteLengthOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxGrpSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxSigGrpInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'CancellationSupportOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_CancellationSupportOfTxPduInfoType, COM_CODE) Com_IsCancellationSupportOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ClrUbOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ClrUbOfTxPduInfoType, COM_CODE) Com_GetClrUbOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ExternalIdOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ExternalIdOfTxPduInfoType, COM_CODE) Com_GetExternalIdOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitModeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitModeOfTxPduInfoType, COM_CODE) Com_IsInitModeOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetMainFunctionTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfTxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingTxIPduCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingTxIPduCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfTxPduInfoType, COM_CODE) Com_GetSignalProcessingOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeFalseIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeFalseIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeFalseIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeTrueIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeTrueIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeTrueIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsTxSigGrpInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfTxPduInfoType, COM_CODE) Com_GetTypeOfTxPduInfo(Com_TxPduInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxProcessingPdus'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxProcessingPdusType, COM_CODE) Com_GetTxPduInfoIdxOfTxProcessingPdus(Com_TxProcessingPdusIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfTxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TransferPropertyOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyOfTxSigGrpInfoType, COM_CODE) Com_GetTransferPropertyOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndType, COM_CODE) Com_GetTxSigGrpInfoInd(Com_TxSigGrpInfoIndIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxSigInfoType, COM_CODE) Com_GetByteLengthOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TriggeredOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxSigInfoType, COM_CODE) Com_IsTriggeredOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'WithoutRepOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxSigInfoType, COM_CODE) Com_IsWithoutRepOfTxSigInfo(Com_TxSigInfoIterType Index);
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCallDeferredConfirmationNotification(Com_CallDeferredConfirmationNotificationIterType Index, Com_CallDeferredConfirmationNotificationType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetSigGrpEventFlag(Com_SigGrpEventFlagIterType Index, Com_SigGrpEventFlagType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetWaitingForConfirmation(Com_WaitingForConfirmationIterType Index, Com_WaitingForConfirmationType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskPtrType, COM_CODE) Com_GetAddrTxSigGrpOnChangeMask(Com_TxSigGrpOnChangeMaskIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCallDeferredConfirmationNotification(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGrpEventFlag(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCallDeferredConfirmationNotification(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDynamicInitialLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfoOfTxPduInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingConfirmationNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingErrorNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSigGrpEventFlag(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxProcessingPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpOnChangeMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTmpPduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfWaitingForConfirmation(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLengthIdxOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLengthUsedOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoIdxOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoUsedOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIdxOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoUsedOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoIdxOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoUsedOfTxAccessInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasByteLengthOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoUsedOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoUsedOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTriggeredOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLengthIdxOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLengthUsedOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWithoutRepOfTxGrpSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCancellationSupportOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasClrUbOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoMDTTimerIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoMDTTimerUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasExternalIdOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitModeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionTxStructIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndEndIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndStartIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndEndIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndStartIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIPduTriggerTransmitCalloutIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIPduTriggerTransmitCalloutUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxIPduCalloutIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxIPduCalloutUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalProcessingOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoDynSigIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoDynSigUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeFalseIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeTrueIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduFilterInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndEndIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndStartIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfoIdxOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfoUsedOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxProcessingPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxProcessingPdus(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasArrayAccessUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeOffsetOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeStartPositionOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoEndIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoStartIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndEndIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndStartIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMask(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasByteLengthOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoUsedOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoUsedOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTriggeredOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWithoutRepOfTxSigInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLength(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWaitingForConfirmation(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRANSMITClrUbOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGER_TRANSMITClrUbOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNOT_USEDClrUbOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsCONFIRMATIONClrUbOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsDEFERREDSignalProcessingOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsIMMEDIATESignalProcessingOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALTypeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTPTypeOfTxPduInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsPENDINGTransferPropertyOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGEREDTransferPropertyOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_WITHOUT_REPETITIONTransferPropertyOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGETransferPropertyOfTxSigGrpInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGE_WITHOUT_REPETITIONTransferPropertyOfTxSigGrpInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxSduLength(Com_TxSduLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxTmpPduLength(Com_TxTmpPduLengthIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxSduLength(Com_TxSduLengthIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxTmpPduLength(Com_TxTmpPduLengthIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCallDeferredConfirmationNotificationType, COM_CODE) Com_GetSizeOfCallDeferredConfirmationNotification(void)
{
  return (Com_SizeOfCallDeferredConfirmationNotificationType) Com_GetSizeOfCallDeferredConfirmationNotificationOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfDynamicInitialLengthType, COM_CODE) Com_GetSizeOfDynamicInitialLength(void)
{
  return (Com_SizeOfDynamicInitialLengthType) Com_GetSizeOfDynamicInitialLengthOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfIPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetSizeOfIPduGroupInfoOfTxPduInfoInd(void)
{
  return (Com_SizeOfIPduGroupInfoOfTxPduInfoIndType) Com_GetSizeOfIPduGroupInfoOfTxPduInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingConfirmationNotificationIndType, COM_CODE) Com_GetSizeOfReportingConfirmationNotificationInd(void)
{
  return (Com_SizeOfReportingConfirmationNotificationIndType) Com_GetSizeOfReportingConfirmationNotificationIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingErrorNotificationIndType, COM_CODE) Com_GetSizeOfReportingErrorNotificationInd(void)
{
  return (Com_SizeOfReportingErrorNotificationIndType) Com_GetSizeOfReportingErrorNotificationIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfSigGrpEventFlagType, COM_CODE) Com_GetSizeOfSigGrpEventFlag(void)
{
  return (Com_SizeOfSigGrpEventFlagType) Com_GetSizeOfSigGrpEventFlagOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxAccessInfoType, COM_CODE) Com_GetSizeOfTxAccessInfo(void)
{
  return (Com_SizeOfTxAccessInfoType) Com_GetSizeOfTxAccessInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxGrpSigInfoType, COM_CODE) Com_GetSizeOfTxGrpSigInfo(void)
{
  return (Com_SizeOfTxGrpSigInfoType) Com_GetSizeOfTxGrpSigInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxInvalidationInfoIndType, COM_CODE) Com_GetSizeOfTxInvalidationInfoInd(void)
{
  return (Com_SizeOfTxInvalidationInfoIndType) Com_GetSizeOfTxInvalidationInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxPduInfoType, COM_CODE) Com_GetSizeOfTxPduInfo(void)
{
  return (Com_SizeOfTxPduInfoType) Com_GetSizeOfTxPduInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxProcessingPdusType, COM_CODE) Com_GetSizeOfTxProcessingPdus(void)
{
  return (Com_SizeOfTxProcessingPdusType) Com_GetSizeOfTxProcessingPdusOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSduLengthType, COM_CODE) Com_GetSizeOfTxSduLength(void)
{
  return (Com_SizeOfTxSduLengthType) Com_GetSizeOfTxSduLengthOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpInfoType, COM_CODE) Com_GetSizeOfTxSigGrpInfo(void)
{
  return (Com_SizeOfTxSigGrpInfoType) Com_GetSizeOfTxSigGrpInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpInfoIndType, COM_CODE) Com_GetSizeOfTxSigGrpInfoInd(void)
{
  return (Com_SizeOfTxSigGrpInfoIndType) Com_GetSizeOfTxSigGrpInfoIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigGrpOnChangeMaskType, COM_CODE) Com_GetSizeOfTxSigGrpOnChangeMask(void)
{
  return (Com_SizeOfTxSigGrpOnChangeMaskType) Com_GetSizeOfTxSigGrpOnChangeMaskOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxSigInfoType, COM_CODE) Com_GetSizeOfTxSigInfo(void)
{
  return (Com_SizeOfTxSigInfoType) Com_GetSizeOfTxSigInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTmpPduLengthType, COM_CODE) Com_GetSizeOfTxTmpPduLength(void)
{
  return (Com_SizeOfTxTmpPduLengthType) Com_GetSizeOfTxTmpPduLengthOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfWaitingForConfirmationType, COM_CODE) Com_GetSizeOfWaitingForConfirmation(void)
{
  return (Com_SizeOfWaitingForConfirmationType) Com_GetSizeOfWaitingForConfirmationOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CallDeferredConfirmationNotificationType, COM_CODE) Com_IsCallDeferredConfirmationNotification(Com_CallDeferredConfirmationNotificationIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CallDeferredConfirmationNotificationType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthType, COM_CODE) Com_GetDynamicInitialLength(Com_DynamicInitialLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DynamicInitialLengthType) (0u);
}
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoInd(Com_IPduGroupInfoOfTxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndType, COM_CODE) Com_GetReportingConfirmationNotificationInd(Com_ReportingConfirmationNotificationIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingConfirmationNotificationIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndType, COM_CODE) Com_GetReportingErrorNotificationInd(Com_ReportingErrorNotificationIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingErrorNotificationIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SigGrpEventFlagType, COM_CODE) Com_GetSigGrpEventFlag(Com_SigGrpEventFlagIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|SigGrpEventFlag='), '|'))) > 0"!][!//
  return (Com_SigGrpEventFlagType) (Com_GetSigGrpEventFlagOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_SigGrpEventFlagType) (0x00u);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthIdxOfTxAccessInfoType, COM_CODE) Com_GetDynamicInitialLengthIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DynamicInitialLengthIdxOfTxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_DynamicInitialLengthUsedOfTxAccessInfoType, COM_CODE) Com_IsDynamicInitialLengthUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_DynamicInitialLengthUsedOfTxAccessInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxAccessInfoType, COM_CODE) Com_IsInvalidHndOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfTxAccessInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxGrpSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxGrpSigInfoIdxOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxGrpSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxGrpSigInfoUsedOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxInvalidationInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoIdxOfTxAccessInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxInvalidationInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoUsedOfTxAccessInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigInfoIdxOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigInfoUsedOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxGrpSigInfoType, COM_CODE) Com_GetByteLengthOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ByteLengthOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoUsedOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxGrpSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTransferPropertyFilterInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyFilterInfoIdxOfTxGrpSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTransferPropertyFilterInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyFilterInfoUsedOfTxGrpSigInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoIdxOfTxGrpSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoUsedOfTxGrpSigInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxGrpSigInfoType, COM_CODE) Com_IsTriggeredOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TriggeredOfTxGrpSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxSigGrpInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxTmpPduLengthIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTmpPduLengthIdxOfTxGrpSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthUsedOfTxGrpSigInfoType, COM_CODE) Com_IsTxTmpPduLengthUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTmpPduLengthUsedOfTxGrpSigInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxGrpSigInfoType, COM_CODE) Com_IsWithoutRepOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_WithoutRepOfTxGrpSigInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndType, COM_CODE) Com_GetTxInvalidationInfoInd(Com_TxInvalidationInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoIndType) (0u);
}
[!CALL "Com_GetField", "key" = "'CancellationSupportOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_CancellationSupportOfTxPduInfoType, COM_CODE) Com_IsCancellationSupportOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CancellationSupportOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ClrUbOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ClrUbOfTxPduInfoType, COM_CODE) Com_GetClrUbOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ClrUbOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoMDTTimerIdxOfTxPduInfoType, COM_CODE) Com_GetComTimerInfoMDTTimerIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ComTimerInfoMDTTimerIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoMDTTimerUsedOfTxPduInfoType, COM_CODE) Com_IsComTimerInfoMDTTimerUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ComTimerInfoMDTTimerUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'ExternalIdOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ExternalIdOfTxPduInfoType, COM_CODE) Com_GetExternalIdOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ExternalIdOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_GwTimeoutInfoIdxOfTxPduInfoType, COM_CODE) Com_GetGwTimeoutInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwTimeoutInfoIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_GwTimeoutInfoUsedOfTxPduInfoType, COM_CODE) Com_IsGwTimeoutInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_GwTimeoutInfoUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitModeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitModeOfTxPduInfoType, COM_CODE) Com_IsInitModeOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitModeOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxPduInfoType, COM_CODE) Com_IsInvalidHndOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'MainFunctionTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetMainFunctionTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionTxStructIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfTxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataLengthOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsTxStructIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_RepetitionInfoIdxOfTxPduInfoType, COM_CODE) Com_GetRepetitionInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepetitionInfoIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepetitionInfoUsedOfTxPduInfoType, COM_CODE) Com_IsRepetitionInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepetitionInfoUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetReportingConfirmationNotificationIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingConfirmationNotificationIndEndIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetReportingConfirmationNotificationIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingConfirmationNotificationIndStartIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingConfirmationNotificationIndUsedOfTxPduInfoType, COM_CODE) Com_IsReportingConfirmationNotificationIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingConfirmationNotificationIndUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetReportingErrorNotificationIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingErrorNotificationIndEndIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetReportingErrorNotificationIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingErrorNotificationIndStartIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingErrorNotificationIndUsedOfTxPduInfoType, COM_CODE) Com_IsReportingErrorNotificationIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingErrorNotificationIndUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_ReportingIPduTriggerTransmitCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingIPduTriggerTransmitCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIPduTriggerTransmitCalloutIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingIPduTriggerTransmitCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingIPduTriggerTransmitCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingIPduTriggerTransmitCalloutUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingTxIPduCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxIPduCalloutIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingTxIPduCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxIPduCalloutUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfTxPduInfoType, COM_CODE) Com_GetSignalProcessingOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalProcessingOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoDynSigIdxOfTxPduInfoType, COM_CODE) Com_GetTxAccessInfoDynSigIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoDynSigIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoDynSigUsedOfTxPduInfoType, COM_CODE) Com_IsTxAccessInfoDynSigUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoDynSigUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxMetaDataBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxMetaDataBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxMetaDataBufferInfoIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxMetaDataBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxMetaDataBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxMetaDataBufferInfoUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxModeFalseIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeFalseIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeFalseIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxModeFalseIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeTrueIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeTrueIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeTrueIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxModeTrueIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduFilterInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxPduFilterInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduFilterInfoIdxOfTxPduInfoType) (0u);
}
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsTxSigGrpInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTOutInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxTOutInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTOutInfoIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxTOutInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxTOutInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTOutInfoUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxTpInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxTpInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTpInfoIdxOfTxPduInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxTpInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxTpInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTpInfoUsedOfTxPduInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TypeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfTxPduInfoType, COM_CODE) Com_GetTypeOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TypeOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxProcessingPdus'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxProcessingPdusType, COM_CODE) Com_GetTxPduInfoIdxOfTxProcessingPdus(Com_TxProcessingPdusIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxProcessingPdusType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSduLengthType, COM_CODE) Com_GetTxSduLength(Com_TxSduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  return (Com_TxSduLengthType) (Com_GetTxSduLengthOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (Com_TxSduLengthType) (0u);
[!ENDIF!][!//
}
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfTxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ArrayAccessUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_InvalidHndOfTxSigGrpInfoType, COM_CODE) Com_IsInvalidHndOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InvalidHndOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeOffsetOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeOffsetOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SigGroupOnChangeOffsetOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeStartPositionOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeStartPositionOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SigGroupOnChangeStartPositionOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_SigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfoType, COM_CODE) Com_GetSigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfoType) (0u);
}
[!CALL "Com_GetField", "key" = "'TransferPropertyOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyOfTxSigGrpInfoType, COM_CODE) Com_GetTransferPropertyOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoEndIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoStartIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoUsedOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxInvalidationInfoIndEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoIndEndIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxInvalidationInfoIndStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoIndStartIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxInvalidationInfoIndUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxInvalidationInfoIndUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxInvalidationInfoIndUsedOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndType, COM_CODE) Com_GetTxSigGrpInfoInd(Com_TxSigGrpInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskType, COM_CODE) Com_GetTxSigGrpOnChangeMask(Com_TxSigGrpOnChangeMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskType) (0x00u);
}
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxSigInfoType, COM_CODE) Com_GetByteLengthOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ByteLengthOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoUsedOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTransferPropertyFilterInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyFilterInfoIdxOfTxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransferPropertyFilterInfoUsedOfTxSigInfoType, COM_CODE) Com_IsTransferPropertyFilterInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyFilterInfoUsedOfTxSigInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTransmissionModeFilterInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoIdxOfTxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TransmissionModeFilterInfoUsedOfTxSigInfoType, COM_CODE) Com_IsTransmissionModeFilterInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransmissionModeFilterInfoUsedOfTxSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TriggeredOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxSigInfoType, COM_CODE) Com_IsTriggeredOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TriggeredOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigInfoType, COM_CODE) Com_GetTxBufferInfoUbIdxAndMaskIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskIdxOfTxSigInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigInfoType, COM_CODE) Com_IsTxBufferInfoUbIdxAndMaskUsedOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUbIdxAndMaskUsedOfTxSigInfoType) ((FALSE) != FALSE);
}
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'WithoutRepOfTxSigInfo'"!][!//
[!IF "$g_F_Sw != 'STD_ON' or $g_F_InStruct = 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxSigInfoType, COM_CODE) Com_IsWithoutRepOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_WithoutRepOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
COM_LOCAL_INLINE FUNC(Com_TxTmpPduLengthType, COM_CODE) Com_GetTxTmpPduLength(Com_TxTmpPduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxTmpPduLengthType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_WaitingForConfirmationType, COM_CODE) Com_IsWaitingForConfirmation(Com_WaitingForConfirmationIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_WaitingForConfirmationType) ((FALSE) != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoInd(Com_IPduGroupInfoOfTxPduInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxGrpSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxGrpSigInfoIdxOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxGrpSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxGrpSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxGrpSigInfoUsedOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoIdxOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoIdxOfTxAccessInfoType, COM_CODE) Com_GetTxSigInfoIdxOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigInfoIdxOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigInfoUsedOfTxAccessInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigInfoUsedOfTxAccessInfoType, COM_CODE) Com_IsTxSigInfoUsedOfTxAccessInfo(Com_TxAccessInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigInfoUsedOfTxAccessInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxGrpSigInfoType, COM_CODE) Com_GetByteLengthOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ByteLengthOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxGrpSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoUsedOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxGrpSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIdxOfTxGrpSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIdxOfTxGrpSigInfoType, COM_CODE) Com_GetTxSigGrpInfoIdxOfTxGrpSigInfo(Com_TxGrpSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIdxOfTxGrpSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'CancellationSupportOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_CancellationSupportOfTxPduInfoType, COM_CODE) Com_IsCancellationSupportOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CancellationSupportOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ClrUbOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ClrUbOfTxPduInfoType, COM_CODE) Com_GetClrUbOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ClrUbOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ExternalIdOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ExternalIdOfTxPduInfoType, COM_CODE) Com_GetExternalIdOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ExternalIdOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'InitModeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_InitModeOfTxPduInfoType, COM_CODE) Com_IsInitModeOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_InitModeOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MainFunctionTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MainFunctionTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetMainFunctionTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionTxStructIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_MetaDataLengthOfTxPduInfoType, COM_CODE) Com_GetMetaDataLengthOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MetaDataLengthOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'PartitionsTxStructIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_PartitionsTxStructIdxOfTxPduInfoType, COM_CODE) Com_GetPartitionsTxStructIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_PartitionsTxStructIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutIdxOfTxPduInfoType, COM_CODE) Com_GetReportingTxIPduCalloutIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxIPduCalloutIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ReportingTxIPduCalloutUsedOfTxPduInfoType, COM_CODE) Com_IsReportingTxIPduCalloutUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxIPduCalloutUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SignalProcessingOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SignalProcessingOfTxPduInfoType, COM_CODE) Com_GetSignalProcessingOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SignalProcessingOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxPduInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxPduInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeFalseIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeFalseIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeFalseIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxModeFalseIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxModeTrueIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxModeTrueIdxOfTxPduInfoType, COM_CODE) Com_GetTxModeTrueIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxModeTrueIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndEndIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndEndIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndEndIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndStartIdxOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType, COM_CODE) Com_GetTxSigGrpInfoIndStartIdxOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndStartIdxOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndUsedOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndUsedOfTxPduInfoType, COM_CODE) Com_IsTxSigGrpInfoIndUsedOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndUsedOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TypeOfTxPduInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TypeOfTxPduInfoType, COM_CODE) Com_GetTypeOfTxPduInfo(Com_TxPduInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TypeOfTxPduInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxProcessingPdus'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxProcessingPdusType, COM_CODE) Com_GetTxPduInfoIdxOfTxProcessingPdus(Com_TxProcessingPdusIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxProcessingPdusType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ArrayAccessUsedOfTxSigGrpInfoType, COM_CODE) Com_IsArrayAccessUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ArrayAccessUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TransferPropertyOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TransferPropertyOfTxSigGrpInfoType, COM_CODE) Com_GetTransferPropertyOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TransferPropertyOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxBufferInfoUsedOfTxSigGrpInfoType, COM_CODE) Com_IsTxBufferInfoUsedOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxBufferInfoUsedOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigGrpInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigGrpInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigGrpInfo(Com_TxSigGrpInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxSigGrpInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoInd'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxSigGrpInfoIndType, COM_CODE) Com_GetTxSigGrpInfoInd(Com_TxSigGrpInfoIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpInfoIndType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_ByteLengthOfTxSigInfoType, COM_CODE) Com_GetByteLengthOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ByteLengthOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoIdxOfTxSigInfoType, COM_CODE) Com_GetSerializerInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_SerializerInfoUsedOfTxSigInfoType, COM_CODE) Com_IsSerializerInfoUsedOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_SerializerInfoUsedOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_StartByteInPduPositionOfTxSigInfoType, COM_CODE) Com_GetStartByteInPduPositionOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_StartByteInPduPositionOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TriggeredOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TriggeredOfTxSigInfoType, COM_CODE) Com_IsTriggeredOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TriggeredOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxAccessInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxAccessInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxAccessInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxSigInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//
[!CALL "Com_GetField", "key" = "'WithoutRepOfTxSigInfo'"!][!//
[!IF "$g_F_Sw = 'STD_ON' and $g_F_InStruct != 'true'"!][!//
COM_LOCAL_INLINE FUNC(Com_WithoutRepOfTxSigInfoType, COM_CODE) Com_IsWithoutRepOfTxSigInfo(Com_TxSigInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_WithoutRepOfTxSigInfoType) [!"$g_F_Expr"!];
}
[!ENDIF!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCallDeferredConfirmationNotification(Com_CallDeferredConfirmationNotificationIterType Index, Com_CallDeferredConfirmationNotificationType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetSigGrpEventFlag(Com_SigGrpEventFlagIterType Index, Com_SigGrpEventFlagType Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|SigGrpEventFlag='), '|'))) > 0"!][!//
  Com_GetSigGrpEventFlagOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  Com_GetTxSduLengthOfPCConfig()[(Index)] = (Value);
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetWaitingForConfirmation(Com_WaitingForConfirmationIterType Index, Com_WaitingForConfirmationType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_TxSigGrpOnChangeMaskPtrType, COM_CODE) Com_GetAddrTxSigGrpOnChangeMask(Com_TxSigGrpOnChangeMaskIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxSigGrpOnChangeMaskPtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCallDeferredConfirmationNotification(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|CallDeferredConfirmationNotification='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLength(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|DynamicInitialLength='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationInd(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|ReportingConfirmationNotificationInd='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationInd(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|ReportingErrorNotificationInd='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGrpEventFlag(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|SigGrpEventFlag='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCallDeferredConfirmationNotification(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfDynamicInitialLength(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfIPduGroupInfoOfTxPduInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingConfirmationNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingErrorNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfSigGrpEventFlag(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxAccessInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxGrpSigInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxInvalidationInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxPduInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxProcessingPdus(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSduLength(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpInfoInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigGrpOnChangeMask(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxSigInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTmpPduLength(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfWaitingForConfirmation(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxAccessInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLengthIdxOfTxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasDynamicInitialLengthUsedOfTxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoIdxOfTxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoIdxOfTxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfoUsedOfTxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxGrpSigInfoUsedOfTxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIdxOfTxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoUsedOfTxAccessInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoIdxOfTxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigInfoIdxOfTxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfoUsedOfTxAccessInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigInfoUsedOfTxAccessInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxGrpSigInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxGrpSigInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasByteLengthOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoIdxOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoUsedOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoIdxOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoUsedOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoIdxOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTriggeredOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIdxOfTxGrpSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIdxOfTxGrpSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLengthIdxOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLengthUsedOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWithoutRepOfTxGrpSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoInd(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxInvalidationInfoInd='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxPduInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCancellationSupportOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'CancellationSupportOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasClrUbOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ClrUbOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoMDTTimerIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoMDTTimerUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasExternalIdOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ExternalIdOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfoUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndEndIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndStartIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasIPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'IPduGroupInfoOfTxPduInfoIndUsedOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitModeOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'InitModeOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionTxStructIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'MainFunctionTxStructIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMetaDataLengthOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'MetaDataLengthOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasPartitionsTxStructIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'PartitionsTxStructIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfoUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndEndIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndStartIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingConfirmationNotificationIndUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndEndIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndStartIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingErrorNotificationIndUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIPduTriggerTransmitCalloutIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingIPduTriggerTransmitCalloutUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxIPduCalloutIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxIPduCalloutUsedOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'ReportingTxIPduCalloutUsedOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSignalProcessingOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'SignalProcessingOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoDynSigIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoDynSigUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxMetaDataBufferInfoUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeFalseIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxModeFalseIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxModeTrueIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxModeTrueIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduFilterInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndEndIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndEndIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndStartIdxOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndStartIdxOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoIndUsedOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoIndUsedOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfoUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfoIdxOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTpInfoUsedOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTypeOfTxPduInfo(void)
{
[!CALL "Com_GetField", "key" = "'TypeOfTxPduInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxProcessingPdus(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxProcessingPdus='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxProcessingPdus(void)
{
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxProcessingPdus'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSduLength(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSigGrpInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasArrayAccessUsedOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'ArrayAccessUsedOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInvalidHndOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeOffsetOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeStartPositionOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeWithoutRepOffsetOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSigGroupOnChangeWithoutRepStartPositionOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TransferPropertyOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoEndIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoStartIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoIdxOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoIdxOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUIdxOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoSigGrpInTxIPDUUsedOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUsedOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxBufferInfoUsedOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndEndIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndStartIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxInvalidationInfoIndUsedOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxSigGrpInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigGrpInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeEndIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeLengthOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeStartIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeUsedOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepEndIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepLengthOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepStartIdxOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMaskOnChangeWithoutRepUsedOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpInfoInd(void)
{
[!CALL "Com_GetField", "key" = "'TxSigGrpInfoInd'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigGrpOnChangeMask(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSigGrpOnChangeMask='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxSigInfo(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSigInfo='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasByteLengthOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'ByteLengthOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoIdxOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'SerializerInfoIdxOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSerializerInfoUsedOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'SerializerInfoUsedOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasStartByteInPduPositionOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'StartByteInPduPositionOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoIdxOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransferPropertyFilterInfoUsedOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoIdxOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTransmissionModeFilterInfoUsedOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTriggeredOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TriggeredOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxAccessInfoIdxOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxAccessInfoIdxOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskIdxOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxBufferInfoUbIdxAndMaskUsedOfTxSigInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'TxPduInfoIdxOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWithoutRepOfTxSigInfo(void)
{
[!CALL "Com_GetField", "key" = "'WithoutRepOfTxSigInfo'"!][!//
  return (boolean) ([!IF "$g_F_Sw = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTmpPduLength(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxTmpPduLength='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasWaitingForConfirmation(void)
{
  return (boolean) ([!IF "num:i(number(substring-before(substring-after($g_Sizes, '|WaitingForConfirmation='), '|'))) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRANSMITClrUbOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGER_TRANSMITClrUbOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNOT_USEDClrUbOfTxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_TxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsCONFIRMATIONClrUbOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsDEFERREDSignalProcessingOfTxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_TxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsIMMEDIATESignalProcessingOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALTypeOfTxPduInfo(void)
{
  return (boolean) ([!IF "num:i($g_TxPduCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTPTypeOfTxPduInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsPENDINGTransferPropertyOfTxSigGrpInfo(void)
{
  return (boolean) ([!IF "num:i($g_TxGroupCount) > 0"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGEREDTransferPropertyOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_WITHOUT_REPETITIONTransferPropertyOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGETransferPropertyOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTRIGGERED_ON_CHANGE_WITHOUT_REPETITIONTransferPropertyOfTxSigGrpInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxSduLength(Com_TxSduLengthIterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  Com_GetTxSduLengthOfPCConfig()[(Index)]++;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncTxTmpPduLength(Com_TxTmpPduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxSduLength(Com_TxSduLengthIterType Index)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  Com_GetTxSduLengthOfPCConfig()[(Index)]--;
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecTxTmpPduLength(Com_TxTmpPduLengthIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  Com_SetTxSduLength(Index, (Com_GetTxSduLengthOfPCConfig()[(Index)] + Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxSduLength(Com_TxSduLengthIterType Index, Com_TxSduLengthType Value)
{
[!IF "num:i(number(substring-before(substring-after($g_Sizes, '|TxSduLength='), '|'))) > 0"!][!//
  Com_SetTxSduLength(Index, (Com_GetTxSduLengthOfPCConfig()[(Index)] - Value));
[!ELSE!][!//
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubTxTmpPduLength(Com_TxTmpPduLengthIterType Index, Com_TxTmpPduLengthType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_TRANSMISSIONPROCESSINGDATA_H */
[!ENDCODE!][!//
