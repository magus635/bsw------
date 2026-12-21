/* Dcm link-time configuration and RTE data adapters. */
#define DCM_LCFG_SOURCE
#ifdef __PRQA__
#pragma PRQA_MACRO_MESSAGES_OFF "Dcm_UtiGetReqData" 2985
#pragma PRQA_MACRO_MESSAGES_OFF "Dcm_UtiGetResData" 2985
#endif
#include "Dcm.h"
#include "Rte_Dcm.h"
#include "Det.h"
#include "Dcm_Uti.h"
#include "PduR_Dcm.h"
#include "Dcm_Net.h"
#include "ComM_Dcm.h"
#include "Dcm_PagedBuffer.h"
#include "Dcm_VarMgr.h"
#include "Dcm_Svc28.h"

#if (DCM_DIDMGR_NVM_READ_ENABLED == STD_ON) || \
    (DCM_DIDMGR_NVM_WRITE_ENABLED == STD_ON)
# if defined(NVM_VENDOR_ID)
#  if (NVM_VENDOR_ID == 30u)
#   define Dcm_GetDcmNvMBlockId(blockId) (uint16)(NvM_GetDcmBlockId(blockId))
#  endif
# endif
# if !defined(Dcm_GetDcmNvMBlockId)
#  define Dcm_GetDcmNvMBlockId(blockId) (uint16)(blockId)
# endif
#endif


#define DCM_START_SEC_CALLOUT_CODE
#include "Dcm_MemMap.h"
DCM_LOCAL FUNC(void, DCM_CALLOUT_CODE) Dcm_ServiceNoPostProcessor(
  Dcm_ThreadIdType threadId,
  Dcm_ConfirmationStatusType status
  );
DCM_LOCAL FUNC(void, DCM_CALLOUT_CODE) Dcm_ServiceNoCancel(
  Dcm_ThreadIdType threadId
  );
DCM_LOCAL FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_ServiceNoPreHandler(
  Dcm_OpStatusType OpStatus,
  uint8 SID,
  P2CONST(uint8, AUTOMATIC, DCM_VAR_NOINIT) RequestData,
  uint32 DataSize,
  Dcm_ProtocolType ProtocolType,
  uint16 SourceAddress,
  uint16 ConnectionId,
  uint8 ReqType,
  P2VAR(Dcm_NegativeResponseCodeType, AUTOMATIC, DCM_VAR_NOINIT) ErrorCode
  );
DCM_LOCAL FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_ServiceNoPostHandler(
  Dcm_OpStatusType OpStatus,
  uint8 SID,
  P2CONST(uint8, AUTOMATIC, DCM_VAR_NOINIT) ResponseData,
  uint32 DataSize,
  Dcm_ProtocolType ProtocolType,
  uint16 SourceAddress,
  uint16 ConnectionId,
  uint8 ReqType,
  P2VAR(Dcm_NegativeResponseCodeType, AUTOMATIC, DCM_VAR_NOINIT) ErrorCode
  );

#define DCM_STOP_SEC_CALLOUT_CODE
#include "Dcm_MemMap.h"


#define DCM_START_SEC_VAR_NO_INIT_8
#include "Dcm_MemMap.h"
DCM_LOCAL VAR(Dcm_MsgItemType, DCM_VAR_NOINIT) Dcm_CfgNetBuffer_000[50];

#define DCM_STOP_SEC_VAR_NO_INIT_8
#include "Dcm_MemMap.h"


#define DCM_START_SEC_CONST_8
#include "Dcm_MemMap.h"
CONST(Dcm_NetConnRefMemType, DCM_CONST) Dcm_CfgNetTxPduInfo[1] =
{
    0u
};
CONST(Dcm_CfgNetNetIdRefMemType, DCM_CONST) Dcm_CfgNetConnComMChannelMap[1] =
{
    0u
};
CONST(uint8, DCM_CONST) Dcm_CfgDiagSvcIdLookUpTable[3] =
{
    2u
  , 0x10u
  , 0x3Eu
};
CONST(uint8, DCM_CONST) Dcm_CfgSvc10SubFuncLookUpTable[3] =
{
    2u
  , 0x01u
  , 0x03u
};
CONST(uint8, DCM_CONST) Dcm_CfgSvc3ESubFuncLookUpTable[2] =
{
    1u
  , 0x00u
};

#define DCM_STOP_SEC_CONST_8
#include "Dcm_MemMap.h"

#define DCM_START_SEC_CONST_UNSPECIFIED
#include "Dcm_MemMap.h"
CONST(Dcm_CfgNetBufferInfoType, DCM_CONST) Dcm_CfgNetBufferInfo[1] =
{
    { Dcm_CfgNetBuffer_000, 50u }
};
CONST(Dcm_CfgNetRxPduInfoType, DCM_CONST) Dcm_CfgNetRxPduInfo[2] =
{
    { TRUE, 0u }
  , { FALSE, 0u }
};
CONST(Dcm_CfgNetConnectionInfoType, DCM_CONST) Dcm_CfgNetConnectionInfo[1] =
{
    { 0u, 0x0000u, PduRConf_PduRSrcPdu_PduRSrcPdu_64340fc5, 0u, 0u, 0x0000u, 0x00u, 0u }
};
CONST(Dcm_CfgNetProtocolInfoType, DCM_CONST) Dcm_CfgNetProtocolInfo[1] =
{
    { { 0u, 0u }, 4095u, 3u, 0u, TRUE, 0u, 255u, 0u }
};
CONST(NetworkHandleType, DCM_CONST) Dcm_CfgNetAllComMChannelMap[1] =
{
    ComMConf_ComMChannel_CN_MotorDomain_7dbd6036
};
CONST(NetworkHandleType, DCM_CONST) Dcm_CfgNetNetworkHandleLookUpTable[2] =
{
    1u
  , ComMConf_ComMChannel_CN_MotorDomain_7dbd6036
};
CONST(Dcm_CfgStatePreconditionInfoType, DCM_CONST) Dcm_CfgStatePreconditions[1] =
{
    { { 0x03u } }
};
CONST(Dcm_CfgStateSessionInfoType, DCM_CONST) Dcm_CfgStateSessionInfo[2] =
{
    { { 5u, 500u }, RTE_MODE_DcmDiagnosticSessionControl_DEFAULT_SESSION, 0x01u }
  , { { 5u, 500u }, RTE_MODE_DcmDiagnosticSessionControl_EXTENDED_SESSION, 0x03u }
};
CONST(Dcm_CfgDiagServiceInfoType, DCM_CONST) Dcm_CfgDiagServiceInfo[3] =
{
    { Dcm_Service10Processor, 0x01u, 1u, 1u, 2u, 0u, 0u, 0u }
  , { Dcm_Service3EProcessor, 0x01u, 1u, 0u, 0u, 0u, 0u, 0u }
  , { Dcm_RepeaterDeadEnd, 0x00u, 0u, 0u, 0u, 0u, 0u, 0u }
};
CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgDiagSvcIdExecPrecondTable[2] =
{
    0u
  , 0u
};
CONST(Dcm_DiagSvcConfirmationFuncType, DCM_CONST) Dcm_CfgDiagSvcPostProcessors[3] =
{
    Dcm_ServiceNoPostProcessor
  , Dcm_Service10PostProcessor
  , Dcm_Service10FastPostProcessor
};
CONST(Dcm_DiagSvcCancelFuncType, DCM_CONST) Dcm_CfgDiagSvcCancellers[1] =
{
    Dcm_ServiceNoCancel
};
CONST(Dcm_DiagSvcPreHandlerFuncType, DCM_CONST) Dcm_CfgDiagSvcPreHandlers[1] =
{
    Dcm_ServiceNoPreHandler
};
CONST(Dcm_DiagSvcPostHandlerFuncType, DCM_CONST) Dcm_CfgDiagSvcPostHandlers[1] =
{
    Dcm_ServiceNoPostHandler
};
CONST(Dcm_CfgDiagSvc2ProtMapMemType, DCM_CONST) Dcm_CfgDiagSvcId2ProtMap[2] =
{
    0x01u
  , 0x01u
};
CONST(Dcm_CfgSvc10SubFuncInfoType, DCM_CONST) Dcm_CfgSvc10SubFuncInfo[2] =
{
    { { 50u, 500u } }
  , { { 50u, 500u } }
};
CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgSvc10SubFuncExecPrecondTable[2] =
{
    0u
  , 0u
};
CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgSvc3ESubFuncExecPrecondTable[1] =
{
    0u
};

#define DCM_STOP_SEC_CONST_UNSPECIFIED
#include "Dcm_MemMap.h"

#define DCM_START_SEC_CALLOUT_CODE
#include "Dcm_MemMap.h"
DCM_LOCAL FUNC(void, DCM_CALLOUT_CODE) Dcm_ServiceNoPostProcessor(
  Dcm_ThreadIdType threadId,
  Dcm_ConfirmationStatusType status
  )
{
  DCM_IGNORE_UNREF_PARAM(threadId);
  DCM_IGNORE_UNREF_PARAM(status);
}

DCM_LOCAL FUNC(void, DCM_CALLOUT_CODE) Dcm_ServiceNoCancel(
  Dcm_ThreadIdType threadId
  )
{
  DCM_IGNORE_UNREF_PARAM(threadId);
}

DCM_LOCAL FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_ServiceNoPreHandler(
  Dcm_OpStatusType OpStatus,
  uint8 SID,
  P2CONST(uint8, AUTOMATIC, DCM_VAR_NOINIT) RequestData,
  uint32 DataSize,
  Dcm_ProtocolType ProtocolType,
  uint16 SourceAddress,
  uint16 ConnectionId,
  uint8 ReqType,
  P2VAR(Dcm_NegativeResponseCodeType, AUTOMATIC, DCM_VAR_NOINIT) ErrorCode
  )
{
  DCM_IGNORE_UNREF_PARAM(OpStatus);
  DCM_IGNORE_UNREF_PARAM(SID);
  DCM_IGNORE_UNREF_PARAM(RequestData);
  DCM_IGNORE_UNREF_PARAM(DataSize);
  DCM_IGNORE_UNREF_PARAM(ProtocolType);
  DCM_IGNORE_UNREF_PARAM(SourceAddress);
  DCM_IGNORE_UNREF_PARAM(ConnectionId);
  DCM_IGNORE_UNREF_PARAM(ReqType);
  DCM_IGNORE_UNREF_PARAM(ErrorCode);
  return E_OK;
}

DCM_LOCAL FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_ServiceNoPostHandler(
  Dcm_OpStatusType OpStatus,
  uint8 SID,
  P2CONST(uint8, AUTOMATIC, DCM_VAR_NOINIT) ResponseData,
  uint32 DataSize,
  Dcm_ProtocolType ProtocolType,
  uint16 SourceAddress,
  uint16 ConnectionId,
  uint8 ReqType,
  P2VAR(Dcm_NegativeResponseCodeType, AUTOMATIC, DCM_VAR_NOINIT) ErrorCode
  )
{
  DCM_IGNORE_UNREF_PARAM(OpStatus);
  DCM_IGNORE_UNREF_PARAM(SID);
  DCM_IGNORE_UNREF_PARAM(ResponseData);
  DCM_IGNORE_UNREF_PARAM(DataSize);
  DCM_IGNORE_UNREF_PARAM(ProtocolType);
  DCM_IGNORE_UNREF_PARAM(SourceAddress);
  DCM_IGNORE_UNREF_PARAM(ConnectionId);
  DCM_IGNORE_UNREF_PARAM(ReqType);
  DCM_IGNORE_UNREF_PARAM(ErrorCode);
  return E_OK;
}


#define DCM_STOP_SEC_CALLOUT_CODE
#include "Dcm_MemMap.h"
