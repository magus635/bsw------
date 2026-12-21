/* Dcm link-time type declarations, accessors and service entry points. */
#if !defined(DCM_LCFG_H)
# define DCM_LCFG_H
# define DCM_LCFG_MAJOR_VERSION 22u
# define DCM_LCFG_MINOR_VERSION 4u
# define DCM_LCFG_PATCH_VERSION 0u
# if (DCM_AUTHMGR_SUPPORT_ENABLED == STD_ON)
#define DCM_AUTHMGR_NUM_DELAY_TIMERS                                 DCM_AUTHMGR_NUM_AUTH_CONNECTIONS
#if (DCM_AUTHMGR_WHITELIST_SERVICES_ENABLED == STD_ON) ||\
    (DCM_AUTHMGR_WHITELIST_DID_ENABLED == STD_ON) ||\
    (DCM_AUTHMGR_WHITELIST_RID_ENABLED == STD_ON) ||\
    (DCM_AUTHMGR_WHITELIST_MEM_ENABLED == STD_ON)
# define DCM_AUTHMGR_WHITELISTS_ENABLED                              STD_ON
#else
# define DCM_AUTHMGR_WHITELISTS_ENABLED                              STD_OFF
#endif
# endif

# define Dcm_CfgWrapStatePreconditions(index) (&Dcm_CfgStatePreconditions[(index)])
# define Dcm_CfgWrapStateSessionInfo(index) (&Dcm_CfgStateSessionInfo[(index)])
# define Dcm_CfgWrapDiagServiceInfo(index) (&Dcm_CfgDiagServiceInfo[(index)])
# define Dcm_CfgWrapDiagSvcIdExecPrecondTable(index) (Dcm_CfgDiagSvcIdExecPrecondTable[(index)])
# define Dcm_CfgWrapSvc10SubFuncLookUpTable(index) (Dcm_CfgSvc10SubFuncLookUpTable[(index)])
# define Dcm_CfgWrapSvc10SubFuncInfo(index) (&Dcm_CfgSvc10SubFuncInfo[(index)])
typedef P2FUNC(boolean, DCM_CODE, Dcm_ModeRuleFuncType) (Dcm_Ptr2LocalU8Type modeRuleRef );
typedef uint8 Dcm_CfgNetBufferSizeMemType;
typedef uint8_least Dcm_CfgNetBufferSizeOptType;
typedef uint8 Dcm_CfgNetAuthInfoRefMemType;
typedef uint8_least Dcm_CfgNetAuthInfoRefOptType;
#if (DCM_NET_PROTOCOL_NOTIFICATION_ENABLED == STD_ON)
# if (DCM_DCM_AR_VERSION >= DCM_DCM_AR_VERSION_450)
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_NetProtocolIndicationFuncType) (Dcm_ProtocolType newProtocol
                                                                            ,uint16 connectionId
                                                                            ,uint16 srcAddr );
# else
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_NetProtocolIndicationFuncType) (Dcm_ProtocolType newProtocol);
# endif
struct DCM_CFGNETPROTOCOLNOTIFICATIONINFOTYPE_TAG
{
  Dcm_NetProtocolIndicationFuncType    StartFunc;
};
typedef struct DCM_CFGNETPROTOCOLNOTIFICATIONINFOTYPE_TAG Dcm_CfgNetProtocolNotificationInfoType;
#endif
typedef uint8        Dcm_CfgNetBufferRefMemType;
typedef uint8_least  Dcm_CfgNetBufferRefOptType;
typedef uint8        Dcm_CfgNetNetIdRefMemType;
typedef uint8_least  Dcm_CfgNetNetIdRefOptType;
typedef uint8        Dcm_CfgNetPTxObjHandleMemType;
typedef uint8_least  Dcm_CfgNetPTxObjHandleOptType;
typedef uint8        Dcm_CfgNetProtPrioType;
typedef uint16       Dcm_CfgNetProtLengthType;
typedef uint8        Dcm_CfgNetPerTxPduIdRefMemType;
typedef uint8_least  Dcm_CfgNetPerTxPduIdRefOptType;
typedef uint8        Dcm_CfgNetConnPropertiesType;
typedef PduLengthType Dcm_UudtFrameSizeType;
struct DCM_CFGNETBUFFERINFOTYPE_TAG
{
  Dcm_PbConstMsgType            BufferPtr;
  Dcm_CfgNetBufferSizeMemType   Size;
};
typedef struct DCM_CFGNETBUFFERINFOTYPE_TAG Dcm_CfgNetBufferInfoType;
typedef P2CONST(Dcm_CfgNetBufferInfoType, TYPEDEF, DCM_CONST_PBCFG) Dcm_PbCfgNetBufferInfoPtrType;
struct DCM_CFGNETRXPDUINFOTYPE_TAG
{
  boolean                   IsFuncReq;
  Dcm_NetConnRefMemType     ConnRef;
};
typedef struct DCM_CFGNETRXPDUINFOTYPE_TAG Dcm_CfgNetRxPduInfoType;
struct DCM_CFGNETCONNECTIONTYPE_TAG
{
  uint16                          ConnectionId;
  uint16                          ClientSrcAddr;
#if (DCM_NET_PERIODIC_TX_ENABLED == STD_ON)
  Dcm_TmrTimerCntrMemType         PeriodicTxConfTimeout;
  Dcm_UudtFrameSizeType           UudtFrameSize;
#endif
  PduIdType                       TxPduIdMain;
  Dcm_CfgNetNetIdRefMemType       NetworkIdRef;
  Dcm_NetProtRefMemType           ProtRef;
#if (DCM_NET_PERIODIC_TX_ENABLED == STD_ON)
  Dcm_CfgNetPerTxPduIdRefMemType  PeriodicTxRef;
  Dcm_CfgNetPTxObjHandleMemType   NumPeriodicTxPduIds;
#endif
  uint16                          EcuAddress;
  Dcm_CfgNetConnPropertiesType    Properties;
  uint8                           MetaDataLength;
#if (DCM_STATE_AUTHENTICATION_ENABLED == STD_ON)
  Dcm_CfgNetAuthInfoRefMemType    AuthInfoRef;
#endif
};
typedef struct DCM_CFGNETCONNECTIONTYPE_TAG Dcm_CfgNetConnectionInfoType;
typedef P2CONST(Dcm_CfgNetConnectionInfoType, TYPEDEF, DCM_VAR_NOINIT) Dcm_CfgNetConnectionInfoConstPtrType;
struct DCM_CFGNETPROTOCOLTYPE_TAG
{
  Dcm_DiagP2TimingsType       SrvAdjTime;
  Dcm_CfgNetProtLengthType    MaxLength;
  Dcm_ProtocolType            Id;
  Dcm_CfgNetProtPrioType      Priority;
  boolean                     HasRespPendOnBoot;
  Dcm_CfgNetBufferRefMemType  RxTxBufferRef;
  uint8                       DemClientId;
  uint8                       ThreadId;
#if (DCM_STATE_PROTOCOL_ENABLED == STD_ON)
  uint8                       NetStateRef;
#endif
};
typedef struct DCM_CFGNETPROTOCOLTYPE_TAG Dcm_CfgNetProtocolInfoType;
typedef P2CONST(Dcm_CfgNetProtocolInfoType, TYPEDEF, DCM_VAR_NOINIT) Dcm_CfgNetProtocolInfoConstPtrType;
typedef uint8   Dcm_NetTransportObjectStateType;
typedef uint16  Dcm_NetTransportObjectFlagType;
typedef uint8   Dcm_NetResponseType;
typedef uint8   Dcm_NetComMStateType;
typedef boolean Dcm_NetComMAvailabilityType;
struct DCM_NETTRANSPORTOBJECTTYPE_TAG
{
  Dcm_ReadOnlyMsgType             RxData;
  Dcm_NetTransportObjectFlagType  Flags;
  Dcm_CfgNetBufferSizeMemType     RxLength;
  Dcm_CfgNetBufferSizeMemType     BuffPos;
  PduIdType                       RxPduId;
  Dcm_NetResponseType             ResType;
  Dcm_NetConnRefMemType           ConnHdl;
  Dcm_CfgNetBufferRefMemType      BufferHdl;
  volatile Dcm_NetTransportObjectStateType State;
  Dcm_MsgItemType                 AddBuffer[DCM_NET_TOBJ_ADDBUFFER_SIZE];
  PduInfoType                     BuffInfo;
  uint16                          ClientSrcAddr;
};
typedef struct DCM_NETTRANSPORTOBJECTTYPE_TAG Dcm_NetTransportObjectType;
typedef P2VAR(Dcm_NetTransportObjectType, TYPEDEF, DCM_VAR_NOINIT) Dcm_NetTransportObjectPtrType;
typedef P2CONST(Dcm_NetTransportObjectType, TYPEDEF, DCM_VAR_NOINIT) Dcm_NetTransportObjectConstPtrType;
struct DCM_NETCOMMCONTEXT_TAG
{
  Dcm_NetComMStateType        ComState;
  Dcm_NetComMAvailabilityType ComAvailability;
  Dcm_NetConnRefMemType       RegisteredNetworks;
};
typedef struct DCM_NETCOMMCONTEXT_TAG Dcm_NetComMContextType;
typedef P2VAR(Dcm_NetComMContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_NetComMContextPtrType;
#if (DCM_NET_PERIODIC_TX_ENABLED == STD_ON)
typedef uint8       Dcm_NetPerTxObjStateMemType;
typedef uint8_least Dcm_NetPerTxObjStateOptType;
struct DCM_NETPERIODICTXOBJECTTYPE_TAG
{
  PduInfoType                          TxPduInfo;
  volatile Dcm_TmrTimerCntrMemType     Timer;
  Dcm_MsgItemType                      TxBuffer[DCM_NET_PERIODIC_BUFFER_SIZE];
  volatile Dcm_NetPerTxObjStateMemType State;
  uint16                               Did;
};
typedef struct DCM_NETPERIODICTXOBJECTTYPE_TAG Dcm_NetPeriodicTxObjectType;
typedef P2VAR(Dcm_NetPeriodicTxObjectType, TYPEDEF, DCM_RAM_PBCFG) Dcm_NetPeriodicTxObjectPtrType;
#endif
#if (DCM_VARMGR_MULTI_COM_ENABLED == STD_ON)
struct DCM_NETVARIANTINFOTYPE_TAG
{
  P2CONST(Dcm_CfgNetRxPduInfoType, AUTOMATIC, DCM_PBCFG)       RxPduIdTable;
  P2CONST(Dcm_CfgNetConnectionInfoType, AUTOMATIC, DCM_PBCFG)  ConnectionTable;
  P2CONST(Dcm_CfgNetProtocolInfoType, AUTOMATIC, DCM_PBCFG)    ProtocolTable;
  P2CONST(Dcm_CfgNetNetIdRefMemType, AUTOMATIC, DCM_PBCFG)     NetConnComMChannelMap;
  P2CONST(NetworkHandleType, AUTOMATIC, DCM_PBCFG)             NetworkHandleLookUpTable;
  P2CONST(NetworkHandleType, AUTOMATIC, DCM_PBCFG)             NetAllComMChannelMap;
# if (DCM_NET_COMCTRL_ALLNET_SUPPORT_ENABLED == STD_ON)
  P2CONST(NetworkHandleType, AUTOMATIC, DCM_PBCFG)             ComCtrlChannelListAll;
# endif
  P2CONST(Dcm_NetConnRefMemType, AUTOMATIC, DCM_PBCFG)         TxPduIdMap;
  P2CONST(Dcm_CfgNetPTxObjHandleMemType, AUTOMATIC, DCM_PBCFG) PerTxPduIdMap;
  P2CONST(PduIdType, AUTOMATIC, DCM_PBCFG)                     PerTxPduIdTable;
# if (DCM_NET_MONITOR_FOREIGN_N_TA_ENABLED == STD_ON)
  P2CONST(PduIdType, AUTOMATIC, DCM_PBCFG)                     CanTp2DcmRxPduIdMap;
# endif
  PduIdType                     NumRxPduIds;
  PduIdType                     NumTxPduIds;
# if (DCM_NET_MONITOR_FOREIGN_N_TA_ENABLED == STD_ON)
  PduIdType                     CanTpRxPduIdMin;
  PduIdType                     CanTpRxPduIdMax;
  PduIdType                     NumCanTpRxPduIds;
# endif
  NetworkHandleType             NumComMChannels;
  NetworkHandleType             NumAllComMChannels;
  Dcm_CfgNetPTxObjHandleMemType NumPerTxObjects;
  Dcm_NetConnRefMemType         NumConnections;
  Dcm_NetProtRefMemType         NumProtocols;
  Dcm_CfgNetBufferRefMemType    NumBuffers;
};
typedef struct DCM_NETVARIANTINFOTYPE_TAG Dcm_CfgNetVariantInfoType;
#endif
#if (DCM_VARMGR_MODE_POSTBUILD_LOAD_ENABLED == STD_ON)
struct DCM_NETRAMVARIANTINFOTYPE_TAG
{
# if (DCM_NET_PERIODIC_TX_ENABLED == STD_ON)
  P2VAR(Dcm_NetPeriodicTxObjectType, AUTOMATIC, DCM_RAM_PBCFG) PeriodicTxObjects;
# endif
  P2VAR(Dcm_NetComMContextType, AUTOMATIC, DCM_RAM_PBCFG)      ComMContexts;
  P2VAR(Dcm_NetTransportObjectType, AUTOMATIC, DCM_RAM_PBCFG)  TranspObjects;
  P2VAR(Dcm_NetBufferContextType, AUTOMATIC, DCM_RAM_PBCFG)    BufferContexts;
# if (DCM_MODE_COMMCTRL_ENABLED == STD_ON)
  P2VAR(Dcm_CommunicationModeType, AUTOMATIC, DCM_RAM_PBCFG)   ComCtrlChannels;
# endif
};
typedef struct DCM_NETRAMVARIANTINFOTYPE_TAG Dcm_CfgNetRamVariantInfoType;
struct DCM_NETROMVARIANTINFOTYPE_TAG
{
  P2CONST(Dcm_CfgNetBufferInfoType, AUTOMATIC, DCM_PBCFG)  BufferInfo;
};
typedef struct DCM_NETROMVARIANTINFOTYPE_TAG Dcm_CfgNetRomVariantInfoType;
#endif

typedef uint8 Dcm_CfgModeMgrRuleRefMemType;
typedef uint8_least Dcm_CfgModeMgrRuleRefOptType;
typedef uint8 Dcm_CfgStateGroupMemType;
typedef uint8_least Dcm_CfgStateGroupOptType;
typedef uint8 Dcm_CfgStateProtocolMemType;
typedef uint8_least Dcm_CfgStateProtocolOptType;
typedef uint8 Dcm_CfgStateRefMemType;
typedef uint8_least Dcm_CfgStateRefOptType;
typedef uint8 Dcm_CfgStateSecurityFixedByteRefMemType;
typedef uint8_least Dcm_CfgStateSecurityFixedByteRefOptType;
typedef uint8 Dcm_CfgStateVsgSecurityFixedByteInfoRefMemType;
typedef uint8_least Dcm_CfgStateVsgSecurityFixedByteInfoRefOptType;
struct DCM_CFGSTATEPRECONDITIONTYPE_TAG
{
  Dcm_CfgStateGroupMemType Session;
#if (DCM_STATE_SECURITY_ENABLED == STD_ON)
  Dcm_CfgStateGroupMemType Security;
#endif
#if (DCM_STATE_AUTHENTICATION_ENABLED == STD_ON)
  Dcm_CfgStateGroupMemType AuthRole;
#endif
};
typedef struct DCM_CFGSTATEPRECONDITIONTYPE_TAG Dcm_CfgStateDiagStateInfoType;
struct DCM_CFGSTATEPRECONDITIONINFOTYPE_TAG
{
#if (DCM_STATE_PROTOCOL_ENABLED == STD_ON)
  Dcm_CfgStateProtocolMemType          ProtocolStates;
#endif
#if (DCM_MODEMGR_CHECK_SUPPORT_ENABLED == STD_ON)
  Dcm_CfgModeMgrRuleRefMemType         ModeRuleRef;
#endif
  Dcm_CfgStateDiagStateInfoType        States;
};
typedef struct DCM_CFGSTATEPRECONDITIONINFOTYPE_TAG Dcm_CfgStatePreconditionInfoType;
struct DCM_CFGSTATESESSIONINFOTYPE_TAG
{
  Dcm_DiagP2TimingsType                     P2ServerTime;
  Rte_ModeType_DcmDiagnosticSessionControl  Mode;
  uint8                                     Value;
};
typedef struct DCM_CFGSTATESESSIONINFOTYPE_TAG Dcm_CfgStateSessionInfoType;
struct DCM_CFGSTATESECURITYINFOTYPE_TAG
{
  Dcm_TmrTimerCntrMemType          DelayTimeInvKey;
#if (DCM_STATE_SEC_DELAY_ON_BOOT_ENABLED == STD_ON)
  Dcm_TmrTimerCntrMemType          DelayTimeOnBoot;
#endif
  Dcm_TmrTimerCntrMemType          ReloadTime;
  boolean                          ReloadOnZeroDelay;
  uint8                            NumAttempts;
  uint8                            Value;
#if (DCM_MODE_SECURITY_ACCESS_ENABLED == STD_ON)
  Rte_ModeType_DcmSecurityAccess   Mode;
#endif
};
typedef struct DCM_CFGSTATESECURITYINFOTYPE_TAG Dcm_CfgStateSecurityInfoType;
#if (DCM_STATE_SESSION_NOTIFICATION_ENABLED == STD_ON) ||\
    (DCM_STATE_SECURITY_NOTIFICATION_ENABLED == STD_ON)
typedef P2FUNC(void, DCM_CALLOUT_CODE, Dcm_StateChangeIndicationFuncType)(uint8 formerStateId
                                                                         ,uint8 newStateId );
struct DCM_CFGSTATENOTIFICATIONINFOTYPE_TAG
{
  Dcm_StateChangeIndicationFuncType      OnChgFunc;
};
typedef struct DCM_CFGSTATENOTIFICATIONINFOTYPE_TAG Dcm_CfgStateNotificationInfoType;
typedef P2CONST(Dcm_CfgStateNotificationInfoType, TYPEDEF, DCM_CONST) Dcm_CfgStateNotificationInfoPtrType;
#endif

typedef uint8 Dcm_CfgDidMgrOpHandleMemType;
typedef uint8_least Dcm_CfgDidMgrOpHandleOptType;
typedef uint8 Dcm_CfgDidMgrDidOpClassHandleMemType;
typedef uint8_least Dcm_CfgDidMgrDidOpClassHandleOptType;
typedef uint8 Dcm_CfgDidMgrDidInfoRefType;
typedef uint8 Dcm_CfgDidMgrAbstractOpRefType;
typedef uint8 Dcm_CfgDidMgrCombinedOpRefType;
typedef uint8 Dcm_CfgDidMgrDynDidHandleMemType;
typedef uint8_least Dcm_CfgDidMgrDynDidHandleOptType;
typedef uint8 Dcm_CfgDidMgrDynDidSrcItemIdxMemType;
typedef uint8_least Dcm_CfgDidMgrDynDidSrcItemIdxOptType;
typedef uint8 Dcm_CfgDidMgrIoDidHandleMemType;
typedef uint8_least Dcm_CfgDidMgrIoDidHandleOptType;
typedef uint8 Dcm_CfgDidMgrSignalOpClassRefMemType;
typedef uint8_least Dcm_CfgDidMgrSignalOpClassRefOptType;
typedef uint8 Dcm_CfgDidMgrSignalIterMemType;
typedef uint8_least Dcm_CfgDidMgrSignalIterOptType;
typedef uint8 Dcm_CfgDidMgrIoDidCemrLengthMemType;
typedef uint8_least Dcm_CfgDidMgrIoDidCemrLengthOptType;
typedef uint8 Dcm_CfgDidMgrSupportedDIDRefType;
typedef uint16 Dcm_DidMgrDidLengthType;
typedef uint16 Dcm_CfgDidMgrSignalLengthType;
typedef Dcm_CfgNetBufferSizeMemType Dcm_CfgDidMgrOptimizedDidLengthType;
typedef uint8 Dcm_CfgDidMgrIoCtrlSRHandlersRefMemType;
typedef uint8_least Dcm_CfgDidMgrIoCtrlSRHandlersRefOptType;
# if (DCM_DIDMGR_SUPPORT_ENABLED == STD_ON)
typedef Dcm_DidOpType     Dcm_DidMgrOpMemType;
typedef Dcm_DidOpOptType  Dcm_DidMgrOpOptType;
typedef uint8             Dcm_DidMgrOpCallMemType;
typedef uint8_least       Dcm_DidMgrOpCallOptType;
typedef uint16            Dcm_DidMgrOpClassType;
typedef uint8             Dcm_DidMgrRoEEventIdType;
typedef uint8 Dcm_DidMgrIoDidCemrHandlingType;
typedef P2VAR(Dcm_DidMgrDidLengthType,TYPEDEF,DCM_VAR_NOINIT) Dcm_DidMgrDidLengthPtrType;
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_DidMgrOpFuncType) (void);
struct DCM_DIDMGRDIDINFOTYPE_TAG
{
  Dcm_CfgDidMgrOptimizedDidLengthType  MinLength;
  Dcm_CfgDidMgrOptimizedDidLengthType  MaxLength;
  Dcm_CfgDidMgrOptimizedDidLengthType  ReservedLength;
  Dcm_CfgDidMgrOpHandleMemType         OpBaseIdx;
  Dcm_CfgDidMgrAbstractOpRefType       OpRef;
  Dcm_DidMgrOpMemType                  Operations;
};
typedef struct DCM_DIDMGRDIDINFOTYPE_TAG Dcm_CfgDidMgrDidInfoType;
typedef P2CONST(Dcm_CfgDidMgrDidInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDidMgrDidInfoPtrType;
typedef CONSTP2CONST(Dcm_CfgDidMgrDidInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDidMgrDidInfoConstPtrType;
#if (DCM_DIDMGR_SR_IO_CONTROL_ENABLED == STD_ON)
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DidMgrIoCtrlReqCtrlStateWriteFuncType)(Dcm_ReadOnlyMsgType reqData);
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DidMgrIoCtrlReqUnderCtrlReadFuncType)(P2VAR(uint32, AUTOMATIC, DCM_VAR_NOINIT) underControl);
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DidMgrIoCtrlReqUnderCtrlWriteFuncType)(uint32 underControl);
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DidMgrIoCtrlReqIoOpReqWriteFuncType)(uint8 ioOperation
                                                                                 ,uint32 cemr);
typedef P2FUNC(boolean, DCM_CODE, Dcm_DidMgrIoCtrlResIsUpdatedFuncType)(void);
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DidMgrIoCtrlResReadFuncType)(P2VAR(Dcm_IOOperationResponseType, AUTOMATIC, DCM_VAR_NOINIT) ioResponse);
struct DCM_DIDMGRIOCTRLSRHANDLERSTYPE
{
  Dcm_DidMgrIoCtrlReqCtrlStateWriteFuncType  IoCtrlReqCtrlStateWrite;
  Dcm_DidMgrIoCtrlReqUnderCtrlReadFuncType   IoCtrlReqUnderControlRead;
  Dcm_DidMgrIoCtrlReqUnderCtrlWriteFuncType  IoCtrlReqUnderControlWrite;
  Dcm_DidMgrIoCtrlReqIoOpReqWriteFuncType    IoCtrlReqIoOpReqWrite;
  Dcm_DidMgrIoCtrlResIsUpdatedFuncType       IoCtrlResIsUpdated;
  Dcm_DidMgrIoCtrlResReadFuncType            IoCtrlResRead;
};
typedef struct DCM_DIDMGRIOCTRLSRHANDLERSTYPE Dcm_DidMgrIoCtrlSRHandlersType;
typedef P2CONST(Dcm_DidMgrIoCtrlSRHandlersType, TYPEDEF, DCM_CONST) Dcm_DidMgrIoCtrlSRHandlersPtrType;
typedef CONSTP2CONST(Dcm_DidMgrIoCtrlSRHandlersType, TYPEDEF, DCM_CONST) Dcm_DidMgrIoCtrlSRHandlersConstPtrType;
#endif
struct DCM_DIDMGRDIDOPINFOTYPE_TAG
{
  Dcm_CfgStateRefMemType                 ExecCondRef;
  Dcm_CfgDidMgrDidOpClassHandleMemType   OpTypeBaseIdx;
  Dcm_DidMgrOpCallMemType                CallTypes;
};
typedef struct DCM_DIDMGRDIDOPINFOTYPE_TAG Dcm_CfgDidMgrDidOpInfoType;
struct DCM_CFGDIDMGRDIDOPCLASSINFOTYPE_TAG
{
  Dcm_CfgDidMgrSignalOpClassRefMemType  OpClassRef;
};
typedef struct DCM_CFGDIDMGRDIDOPCLASSINFOTYPE_TAG Dcm_CfgDidMgrDidOpClassInfoType;
typedef P2CONST(Dcm_CfgDidMgrDidOpClassInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDidMgrDidOpClassInfoPtrType;
struct DCM_CFGDIDMGRSIGNALOPCLASSINFOTYPE_TAG
{
  Dcm_DidMgrOpFuncType           OpFunc;
  Dcm_CfgDidMgrSignalLengthType  MinLength;
  Dcm_CfgDidMgrSignalLengthType  MaxLength;
  Dcm_DidMgrOpClassType          FuncClass;
};
typedef struct DCM_CFGDIDMGRSIGNALOPCLASSINFOTYPE_TAG Dcm_CfgDidMgrSignalOpClassInfoType;
typedef P2CONST(Dcm_CfgDidMgrSignalOpClassInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDidMgrSignalOpClassInfoPtrType;
struct DCM_CFGDIDMGRIOCONTROLINFOTYPE_TAG
{
#if (DCM_DIDMGR_OPTYPE_IO_RETCTRL2ECU_ENABLED == STD_ON)
  Dcm_CfgDidMgrDidOpClassHandleMemType  RetCtrlToEcuOpRef;
#endif
  Dcm_CfgStateRefMemType                CtrlExecCondRef;
  Dcm_CfgDidMgrIoDidCemrLengthMemType   CtrlEnblMaskLength;
  Dcm_DidMgrIoDidCemrHandlingType       CtrlEnblMaskHandling;
};
typedef struct DCM_CFGDIDMGRIOCONTROLINFOTYPE_TAG Dcm_CfgDidMgrOpInfoIoControlType;
#if (DCM_DIDMGR_OP_INFO_DEFINE_ENABLED == STD_ON)
struct DCM_CFGDIDMGRDYNDEFINEINFOTYPE_TAG
{
# if (DCM_DIDMGR_PERIODICDYNDID_ENABLED == STD_ON)
  uint16                                  Did;
# endif
# if (DCM_DIDMGR_DYNDID_CLR_ON_STATE_CHG_ENABLED == STD_ON)
  Dcm_CfgStateRefMemType                  ReadExecCondRef;
# endif
  Dcm_CfgDidMgrDynDidSrcItemIdxMemType    SrcItemRef;
  uint8                                   NumItems;
};
typedef struct DCM_CFGDIDMGRDYNDEFINEINFOTYPE_TAG Dcm_CfgDidMgrOpInfoDefineType;
#endif
struct DCM_CFGDIDMGROPINFOCOMBINEDTYPE_TAG
{
  Dcm_CfgDidMgrCombinedOpRefType OpRefIoControl;
  Dcm_CfgDidMgrCombinedOpRefType OpRefRoE;
};
typedef struct DCM_CFGDIDMGROPINFOCOMBINEDTYPE_TAG Dcm_CfgDidMgrOpInfoCombinedType;
typedef Dcm_UtiU16RangeType Dcm_CfgDidMgrDidRangeType;
#if (DCM_DIDMGR_OP_INFO_ROE_ENABLED == STD_ON)
struct DCM_CFGDIDMGROPROETYPE_TAG
{
  Dcm_DidMgrRoEEventIdType EventId;
};
typedef struct DCM_CFGDIDMGROPROETYPE_TAG Dcm_CfgDidMgrOpInfoRoEType;
#endif
struct DCM_DIDMGRDIDDESCRIPTORTYPE_TAG
{
  Dcm_CfgDidMgrDidInfoRefType           DidInfoIdx;
  Dcm_CfgDidMgrOpHandleMemType          DidOpInfoIdx;
  Dcm_CfgDidMgrDidOpClassHandleMemType  DidOpClassInfoIdx;
};
typedef struct DCM_DIDMGRDIDDESCRIPTORTYPE_TAG Dcm_DidMgrDidDescriptorType;
struct DCM_DIDMGRDIDINFOCONTEXTTYPE_TAG
{
  Dcm_DidMgrDidDescriptorType  Descriptor;
  uint16                       Did;
  Dcm_DidMgrDidLengthType      DidLength;
  Dcm_DidMgrDidLengthType      ReservedLength;
};
typedef struct DCM_DIDMGRDIDINFOCONTEXTTYPE_TAG Dcm_DidMgrDidInfoContextType;
typedef P2VAR(Dcm_DidMgrDidInfoContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_DidMgrDidInfoContextPtrType;
# endif
typedef uint8 Dcm_CfgRidMgrOpHandleMemType;
typedef uint8_least Dcm_CfgRidMgrOpHandleOptType;
typedef uint8 Dcm_CfgRidMgrRoutineInfoByteMemType;
typedef uint8 Dcm_CfgRidMgrInfoHandleMemType;
typedef uint8_least Dcm_CfgRidMgrInfoHandleOptType;
# if (DCM_RIDMGR_SUPPORT_ENABLED == STD_ON)
typedef uint8   Dcm_RidMgrOpType;
typedef uint8   Dcm_RidMgrOpCallType;
typedef uint8   Dcm_RidMgrParamIntegrityType;
typedef uint16  Dcm_RidMgrRidLengthType;
typedef P2VAR(Dcm_RidMgrRidLengthType, TYPEDEF, DCM_VAR_NOINIT) Dcm_RidMgrRidLengthPtrType;
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_RidMgrOpFuncType)(void);
struct DCM_RIDMGRRIDINFOTYPE_TAG
{
  Dcm_CfgRidMgrOpHandleMemType         OpBaseIdx;
  Dcm_CfgStateRefMemType               ExecCondRef;
  Dcm_RidMgrOpType                     Operations;
  Dcm_CfgRidMgrRoutineInfoByteMemType  RoutineInfoByte;
};
typedef struct DCM_RIDMGRRIDINFOTYPE_TAG Dcm_CfgRidMgrRidInfoType;
struct DCM_RIDMGROPINFOTYPE_TAG
{
  Dcm_RidMgrOpFuncType          OpFunc;
  Dcm_RidMgrRidLengthType       ReqMinLength;
  Dcm_RidMgrRidLengthType       ReqMaxLength;
  Dcm_RidMgrRidLengthType       ResMinLength;
  Dcm_RidMgrRidLengthType       ResMaxLength;
  Dcm_RidMgrOpCallType          OpType;
  Dcm_RidMgrParamIntegrityType  ParamIntegrity;
};
typedef struct DCM_RIDMGROPINFOTYPE_TAG Dcm_CfgRidMgrOpInfoType;
typedef P2CONST(Dcm_CfgRidMgrOpInfoType, TYPEDEF, DCM_CONST) Dcm_RidMgrOpInfoPtrType;
# endif
typedef uint8 Dcm_CfgMemMgrMemAddrType;
typedef uint32 Dcm_CfgMemMgrReqAddrType;
typedef uint32 Dcm_CfgMemMgrReqSizeType;
typedef uint8 Dcm_CfgMemMgrStateRefType;
typedef uint8 Dcm_CfgMemMgrMemMapIdxMemType;
typedef uint8_least Dcm_CfgMemMgrMemMapIdxOptType;
# if (DCM_MEMMGR_SUPPORT_ENABLED == STD_ON)
struct DCM_CFGMEMMGRMEMMAPINFOTYPE_TAG
{
  Dcm_CfgMemMgrStateRefType    ExecCondRefs[DCM_MEMMGR_NUM_MEMORY_OPERATIONS];
  Dcm_CfgMemMgrMemAddrType     StartAddr;
  Dcm_CfgMemMgrMemAddrType     EndAddr;
};
typedef struct DCM_CFGMEMMGRMEMMAPINFOTYPE_TAG Dcm_CfgMemMgrMemMapInfoType;
typedef P2CONST(Dcm_CfgMemMgrMemMapInfoType, TYPEDEF, DCM_CONST) Dcm_CfgMemMgrMemMapInfoPtrType;
struct DCM_CFGMEMMGRMEMIDINFOTYPE_TAG
{
  Dcm_CfgMemMgrMemMapInfoPtrType MemMapTable;
  Dcm_CfgMemMgrMemMapIdxMemType  Size;
};
typedef struct DCM_CFGMEMMGRMEMIDINFOTYPE_TAG Dcm_CfgMemMgrMemIdInfoType;
typedef P2VAR(Dcm_CfgMemMgrMemIdInfoType, TYPEDEF, AUTOMATIC)   Dcm_CfgMemMgrMemIdInfoPtrType;
typedef P2CONST(Dcm_CfgMemMgrMemIdInfoType, TYPEDEF, AUTOMATIC) Dcm_CfgMemMgrMemIdInfoConstPtrType;
struct DCM_MEMMGRMEMBLOCKTYPE_TAG
{
  Dcm_CfgMemMgrReqAddrType  Address;
  Dcm_CfgMemMgrReqSizeType  Length;
  uint8                     Mid;
};
typedef struct DCM_MEMMGRMEMBLOCKTYPE_TAG Dcm_MemMgrMemBlockType;
typedef P2VAR(Dcm_MemMgrMemBlockType, TYPEDEF, DCM_VAR_NOINIT)   Dcm_MemMgrMemBlockPtrType;
typedef P2CONST(Dcm_MemMgrMemBlockType, TYPEDEF, DCM_VAR_NOINIT) Dcm_MemMgrMemBlockConstPtrType;
# endif
# if (DCM_OBDUDSIDMGR_SUPPORT_ENABLED == STD_ON)
typedef uint8       Dcm_ObdIdMgrHandleMemType;
typedef uint8_least Dcm_ObdIdMgrHandleOptType;
# endif
#if (DCM_DCM_AR_VERSION >= DCM_DCM_AR_VERSION_450)
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DiagIndicationFuncType) (Dcm_MsgItemType                 SID
                                                                     ,Dcm_ReadOnlyMsgType             ReqData
                                                                     ,uint32                          ReqDataLen
                                                                     ,uint8                           ReqType
                                                                     ,uint16                          ConnectionId
                                                                     ,Dcm_NegativeResponseCodePtrType ErrorCode
                                                                     ,Dcm_ProtocolType                ProtocolType
                                                                     ,uint16                          SrcAddr      );
#else
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DiagIndicationFuncType) (Dcm_MsgItemType                 SID
                                                                     ,Dcm_ReadOnlyMsgType             ReqData
                                                                     ,uint16                          ReqDataLen
                                                                     ,uint8                           ReqType
                                                                     ,uint16                          SrcAddr
                                                                     ,Dcm_NegativeResponseCodePtrType ErrorCode  );
#endif
#if (DCM_DCM_AR_VERSION >= DCM_DCM_AR_VERSION_450)
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DiagConfirmationFuncType) (Dcm_MsgItemType            SID
                                                                       ,uint8                      ReqType
                                                                       ,uint16                     ConnectionId
                                                                       ,Dcm_ConfirmationStatusType ConfStatus
                                                                       ,Dcm_ProtocolType           ProtocolType
                                                                       ,uint16                     SrcAddr       );
#else
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_DiagConfirmationFuncType) (Dcm_MsgItemType            SID
                                                                       ,uint8                      ReqType
                                                                       ,uint16                     SrcAddr
                                                                       ,Dcm_ConfirmationStatusType ConfStatus );
#endif
typedef P2FUNC(void, DCM_CODE, Dcm_DiagSvcInitFuncType) (void);
typedef P2FUNC(Std_ReturnType, DCM_CALLOUT_CODE, Dcm_DiagSvcProcessorFuncType) (Dcm_ThreadIdType                threadId
                                                                               ,Dcm_OpStatusType                OpStatus
                                                                               ,Dcm_MsgContextPtrType           pMsgContext
                                                                               ,Dcm_NegativeResponseCodePtrType ErrorCode   );
typedef P2FUNC(void, DCM_CALLOUT_CODE, Dcm_DiagSvcConfirmationFuncType) (Dcm_ThreadIdType           threadId
                                                                        ,Dcm_ConfirmationStatusType ConfStatus );
typedef P2FUNC(Std_ReturnType, DCM_CALLOUT_CODE, Dcm_DiagSvcUpdateFuncType) (Dcm_ThreadIdType                threadId
                                                                            ,Dcm_OpStatusType                OpStatus
                                                                            ,Dcm_DiagDataContextPtrType      pDataContext
                                                                            ,Dcm_NegativeResponseCodePtrType ErrorCode     );
typedef P2FUNC(void, DCM_CALLOUT_CODE, Dcm_DiagSvcCancelFuncType) (Dcm_ThreadIdType threadId );
typedef P2FUNC(Std_ReturnType, DCM_CALLOUT_CODE, Dcm_DiagSvcPreHandlerFuncType) (Dcm_OpStatusType                OpStatus
                                                                                ,Dcm_MsgItemType                 SID
                                                                                ,Dcm_ReadOnlyMsgType             ReqData
                                                                                ,uint32                          ReqDataLen
                                                                                ,Dcm_ProtocolType                ProtocolType
                                                                                ,uint16                          SrcAddr
                                                                                ,uint16                          ConnectionId
                                                                                ,uint8                           ReqType
                                                                                ,Dcm_NegativeResponseCodePtrType ErrorCode    );
typedef P2FUNC(Std_ReturnType, DCM_CALLOUT_CODE, Dcm_DiagSvcPostHandlerFuncType) (Dcm_OpStatusType                OpStatus
                                                                                 ,Dcm_MsgItemType                 SID
                                                                                 ,Dcm_ReadOnlyMsgType             ResData
                                                                                 ,uint32                          ResDataLen
                                                                                 ,Dcm_ProtocolType                ProtocolType
                                                                                 ,uint16                          SrcAddr
                                                                                 ,uint16                          ConnectionId
                                                                                 ,uint8                           ReqType
                                                                                 ,Dcm_NegativeResponseCodePtrType ErrorCode    );
typedef uint8 DcmCfg_DiagServicePropertiesType;
struct DCM_CFGDIAGSERVICEINFOTYPE_TAG
{
  Dcm_DiagSvcProcessorFuncType      ProcFunc;
#if (DCM_DIAG_SERVICE_DISPATCHER_ENABLED == STD_ON)
  Dcm_DiagSvcProcessorFuncType      AltProcFunc;
#endif
  DcmCfg_DiagServicePropertiesType  Props;
  uint8                             MinLength;
  uint8                             ConfFuncRef;
  uint8                             FastConfFuncRef;
#if (DCM_PAGED_BUFFER_ENABLED == STD_ON)
  uint8                             UpdateFuncRef;
#endif
  uint8                             CancelFuncRef;
  uint8                             PreHandlerFuncRef;
  uint8                             PostHandlerFuncRef;
};
typedef struct DCM_CFGDIAGSERVICEINFOTYPE_TAG Dcm_CfgDiagServiceInfoType;
typedef P2CONST(Dcm_CfgDiagServiceInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDiagServiceInfoPtrType;
struct DCM_CFGDIAGSERVICENOFICATIONINFOTYPE_TAG
{
  Dcm_DiagIndicationFuncType      IndFunc;
  Dcm_DiagConfirmationFuncType    ConfFunc;
};
typedef struct DCM_CFGDIAGSERVICENOFICATIONINFOTYPE_TAG Dcm_CfgDiagNotificationInfoType;
typedef P2CONST(Dcm_CfgDiagNotificationInfoType, TYPEDEF, DCM_CONST) Dcm_CfgDiagNotificationInfoPtrType;
typedef uint8 Dcm_CfgDiagSvc2ProtMapMemType;
typedef uint8_least Dcm_CfgDiagSvc2ProtMapOptType;
typedef uint8 Dcm_CfgVarMgrDiagVariantIdMemType;
typedef uint8_least Dcm_CfgVarMgrDiagVariantIdOptType;
typedef uint8 Dcm_CfgVarMgrBitSetBaseType;
typedef Dcm_CfgVarMgrBitSetBaseType Dcm_CfgVarMgrBitSetType[1];
#if (DCM_VARMGR_MULTI_COM_ENABLED == STD_ON)
typedef P2CONST(Dcm_CfgNetVariantInfoType, TYPEDEF, DCM_CONST_PBCFG) Dcm_CfgVarMgrComVariantType;
#endif
struct DCM_CFGVARMGRBRIDGEVARIANTTYPE_TAG
{
  P2CONST(Dcm_CfgDiagSvc2ProtMapMemType, AUTOMATIC, DCM_CONST_PBCFG) Svc2ProtocolMap;
};
typedef struct DCM_CFGVARMGRBRIDGEVARIANTTYPE_TAG Dcm_CfgVarMgrBridgeVariantType;
#if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON) || (DCM_SVC_27_PB_ENABLED == STD_ON)
struct DCM_CFGDIAGVARIANTINFOTYPE_TAG
{
# if (DCM_SVC_27_PB_ENABLED == STD_ON)
  P2CONST(uint8, AUTOMATIC, DCM_CONST) Svc27IndirectionTable;
# endif
# if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON)
  Dcm_CfgVarMgrDiagVariantIdMemType    Id;
# endif
};
typedef struct DCM_CFGDIAGVARIANTINFOTYPE_TAG Dcm_CfgDiagVariantInfoType;
typedef P2CONST(Dcm_CfgDiagVariantInfoType, TYPEDEF, DCM_CONST) Dcm_CfgVarMgrDiagVariantType;
#endif
#if (DCM_VARMGR_MODE_POSTBUILD_LOAD_ENABLED == STD_ON)
struct DCM_CFGVARMGRRAMVARIANTTYPE_TAG
{
  Dcm_CfgNetRamVariantInfoType  NetworkRam;
};
typedef struct DCM_CFGVARMGRRAMVARIANTTYPE_TAG Dcm_CfgVarMgrRamVariantType;
typedef P2CONST(Dcm_CfgVarMgrRamVariantType, TYPEDEF, DCM_CONST_PBCFG) Dcm_CfgVarMgrRamVariantPtrType;
# if (DCM_VARMGR_MODE_POSTBUILD_LOAD_ENABLED == STD_ON)
struct DCM_DIAGROMVARIANTINFOTYPE_TAG
{
  P2CONST(Dcm_CfgVarMgrBitSetType, AUTOMATIC, DCM_CONST_PBCFG) VariantFilter;
};
typedef struct DCM_DIAGROMVARIANTINFOTYPE_TAG Dcm_CfgDiagRomVariantInfoType;
# endif
struct DCM_CFGVARMGRROMVARIANTTYPE_TAG
{
  Dcm_CfgNetRomVariantInfoType  NetworkRom;
# if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON)
  Dcm_CfgDiagRomVariantInfoType DiagRom;
# endif
};
typedef struct DCM_CFGVARMGRROMVARIANTTYPE_TAG Dcm_CfgVarMgrRomVariantType;
typedef P2CONST(Dcm_CfgVarMgrRomVariantType, TYPEDEF, DCM_CONST_PBCFG) Dcm_CfgVarMgrRomVariantPtrType;
#endif
struct DCM_CONFIGTYPE_TAG
{
#if (DCM_VARMGR_SUPPORT_ENABLED == STD_ON)
# if (DCM_VARMGR_MULTI_COM_ENABLED == STD_ON)
  Dcm_CfgVarMgrComVariantType       ComVariant;
# endif
  Dcm_CfgVarMgrBridgeVariantType    BridgeVariant;
# if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON) || (DCM_SVC_27_PB_ENABLED == STD_ON)
  Dcm_CfgDiagVariantInfoType        DiagVariant;
# endif
# if (DCM_VARMGR_MODE_POSTBUILD_LOAD_ENABLED == STD_ON)
  Dcm_CfgVarMgrRamVariantPtrType    RamVariant;
  Dcm_CfgVarMgrRomVariantPtrType    RomVariant;
# endif
# if (DCM_VARMGR_MODE_POSTBUILD_LOAD_ENABLED == STD_ON)
  uint16                            GenOutputType;
  uint16                            FinalMagicNumber;
# endif
#else
  uint8 NoConfig;
#endif
};
typedef struct DCM_CONFIGTYPE_TAG Dcm_ConfigType;
typedef P2CONST(Dcm_ConfigType, TYPEDEF, DCM_CONST_PBCFG) Dcm_ConfigPtrType;
# if (DCM_AUTHMGR_SUPPORT_ENABLED == STD_ON)
#define DCM_AUTHMGR_ELEMENT_SERVICE_SIZE                             4u
#define DCM_AUTHMGR_ELEMENT_DID_SIZE                                 3u
#define DCM_AUTHMGR_ELEMENT_RID_SIZE                                 3u
#define DCM_AUTHMGR_ELEMENT_MEM_SIZE                                 1u
typedef uint16 Dcm_AuthMgrTimerType;
typedef uint32_least Dcm_AuthMgrTimerExpiredMaskType;
#if (DCM_AUTHMGR_EXT_SETTER_ENABLED == STD_ON)
typedef uint8 Dcm_AuthenticationStateType;
#endif
#if (DCM_AUTHMGR_WHITELIST_SERVICES_ENABLED == STD_ON)
struct DCM_WHITELISTSERVICEELEMENTCONTEXTTYPE_TAG
{
  uint8 WhiteListData[DCM_AUTHMGR_ELEMENT_SERVICE_SIZE];
  uint8 WhiteListEntryLength;
};
typedef struct DCM_WHITELISTSERVICEELEMENTCONTEXTTYPE_TAG Dcm_WhiteListServiceElementContextType;
struct DCM_WHITELISTSERVICECONTEXTTYPE_TAG
{
  uint16                                 NumServiceWhiteListElements;
  Dcm_WhiteListServiceElementContextType WhiteListServiceElement[DCM_AUTHMGR_NUM_SERVICE_WL_ELEMENTS];
};
typedef struct DCM_WHITELISTSERVICECONTEXTTYPE_TAG Dcm_WhiteListServiceContextType;
typedef P2VAR(Dcm_WhiteListServiceContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_WhiteListServiceContextPtrType;
#endif
#if (DCM_AUTHMGR_WHITELIST_DID_ENABLED == STD_ON)
struct DCM_WHITELISTDIDELEMENTCONTEXTTYPE_TAG
{
  uint16 DidNumber;
  uint8  DidAccessMask;
};
typedef struct DCM_WHITELISTDIDELEMENTCONTEXTTYPE_TAG Dcm_WhiteListDidElementContextType;
struct DCM_WHITELISTDIDCONTEXTTYPE_TAG
{
  uint16                             NumDidWhiteListElements;
  Dcm_WhiteListDidElementContextType WhiteListDidElement[DCM_AUTHMGR_NUM_DID_WL_ELEMENTS];
};
typedef struct DCM_WHITELISTDIDCONTEXTTYPE_TAG Dcm_WhiteListDidContextType;
typedef P2VAR(Dcm_WhiteListDidContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_WhiteListDidContextPtrType;
#endif
#if (DCM_AUTHMGR_WHITELIST_RID_ENABLED == STD_ON)
struct DCM_WHITELISTRIDELEMENTCONTEXTTYPE_TAG
{
  uint16 RidNumber;
  uint8  RidAccessMask;
};
typedef struct DCM_WHITELISTRIDELEMENTCONTEXTTYPE_TAG Dcm_WhiteListRidElementContextType;
struct DCM_WHITELISTRIDCONTEXTTYPE_TAG
{
  uint16                             NumRidWhiteListElements;
  Dcm_WhiteListRidElementContextType WhiteListRidElement[DCM_AUTHMGR_NUM_RID_WL_ELEMENTS];
};
typedef struct DCM_WHITELISTRIDCONTEXTTYPE_TAG Dcm_WhiteListRidContextType;
typedef P2VAR(Dcm_WhiteListRidContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_WhiteListRidContextPtrType;
#endif
#if (DCM_AUTHMGR_WHITELIST_MEM_ENABLED == STD_ON)
struct DCM_WHITELISTMEMELEMENTCONTEXTTYPE_TAG
{
  uint8 MemNumber;
};
typedef struct DCM_WHITELISTMEMELEMENTCONTEXTTYPE_TAG Dcm_WhiteListMemElementContextType;
struct DCM_WHITELISTMEMCONTEXTTYPE_TAG
{
  uint16                             NumMemWhiteListElements;
  Dcm_WhiteListMemElementContextType WhiteListMemElement[DCM_AUTHMGR_NUM_MEM_WL_ELEMENTS];
};
typedef struct DCM_WHITELISTMEMCONTEXTTYPE_TAG Dcm_WhiteListMemContextType;
typedef P2VAR(Dcm_WhiteListMemContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_WhiteListMemContextPtrType;
#endif
#if(DCM_AUTHMGR_WHITELISTS_ENABLED == STD_ON)
struct DCM_WHITELISTCONTEXTTYPE_TAG
{
# if (DCM_AUTHMGR_WHITELIST_SERVICES_ENABLED == STD_ON)
  Dcm_WhiteListServiceContextType WhiteListServiceContext;
# endif
# if (DCM_AUTHMGR_WHITELIST_DID_ENABLED == STD_ON)
  Dcm_WhiteListDidContextType     WhiteListDidContext;
# endif
# if (DCM_AUTHMGR_WHITELIST_RID_ENABLED == STD_ON)
  Dcm_WhiteListRidContextType     WhiteListRidContext;
# endif
# if (DCM_AUTHMGR_WHITELIST_MEM_ENABLED == STD_ON)
  Dcm_WhiteListMemContextType     WhiteListMemContext;
# endif
};
typedef struct DCM_WHITELISTCONTEXTTYPE_TAG Dcm_WhiteListContextType;
typedef P2VAR(Dcm_WhiteListContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_WhiteListContextPtrType;
typedef P2CONST(Dcm_WhiteListContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_ReadOnlyWhiteListContextPtrType;
#endif
#if (DCM_AUTHMGR_EXT_SETTER_ENABLED == STD_ON)
struct DCM_AUTHENTICATIONINFOTYPE_TAG
{
  Dcm_CfgStateGroupMemType AuthRole;
# if(DCM_AUTHMGR_WHITELISTS_ENABLED == STD_ON)
  Dcm_WhiteListContextType WhiteLists;
# endif
};
typedef struct DCM_AUTHENTICATIONINFOTYPE_TAG Dcm_AuthenticationInfoType;
#endif
#if (DCM_STATE_AUTHENTICATION_ENABLED == STD_ON)
struct DCM_AUTHMGRCONNCONTEXTTYPE_TAG
{
# if(DCM_AUTHMGR_WHITELISTS_ENABLED == STD_ON)
  Dcm_WhiteListContextType    WhiteListContext;
# endif
  Dcm_CfgStateGroupMemType    ActiveRole;
  Dcm_AuthenticationStateType AuthState;
};
typedef struct DCM_AUTHMGRCONNCONTEXTTYPE_TAG Dcm_AuthMgrConnContextType;
typedef P2VAR(Dcm_AuthMgrConnContextType, TYPEDEF, DCM_VAR_NOINIT) Dcm_AuthMgrConnContextPtrType;
#endif
#if (DCM_STATE_AUTHENTICATION_ENABLED == STD_ON)
struct DCM_AUTHMGRNVMDATATYPE_TAG
{
  Dcm_AuthMgrConnContextType  ConnContext[DCM_AUTHMGR_NUM_AUTH_CONNECTIONS];
};
typedef struct DCM_AUTHMGRNVMDATATYPE_TAG Dcm_AuthMgrNvMDataType;
#endif
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_ModeAuthStateModeSwitchOpFuncType) (uint8 nextMode);
#if (DCM_STATE_AUTHENTICATION_ENABLED == STD_ON)
struct DCM_CFGAUTHMGRNETCONNINFOTYPE_TAG
{
  Dcm_ModeAuthStateModeSwitchOpFuncType AuthStateModeSwitchOpFunc;
  uint32  EcuChallengeLength;
  uint32  RandomJobId;
  uint32  ProofOfOwnershipJobId;
# if (DCM_SVC_29_02_SUPPORT_ENABLED == STD_ON)
  uint32  SignClientChallengeJobId;
  uint16  EcuCertificateId;
# endif
  uint16  ConnectionCertificateId;
  uint16  CertRoleId;
# if (DCM_AUTHMGR_WHITELIST_SERVICES_ENABLED == STD_ON)
  uint16  CertWLServicesId;
# endif
# if (DCM_AUTHMGR_WHITELIST_DID_ENABLED == STD_ON)
  uint16  CertWLDidId;
# endif
# if (DCM_AUTHMGR_WHITELIST_RID_ENABLED == STD_ON)
  uint16  CertWLRidId;
# endif
# if (DCM_AUTHMGR_WHITELIST_MEM_ENABLED == STD_ON)
  uint16  CertWLMemId;
# endif
};
typedef struct DCM_CFGAUTHMGRNETCONNINFOTYPE_TAG Dcm_CfgAuthMgrNetConnInfoType;
#endif
#if (DCM_SVC_29_04_SUPPORT_ENABLED == STD_ON)
typedef uint8 Dcm_AuthMgrCertFunctionType;
struct DCM_CFGAUTHMGRTRANSMITCERTIFICATEINFOTYPE_TAG
{
  uint16                        ClientCertId;
  Dcm_AuthMgrCertFunctionType   Function;
};
typedef struct DCM_CFGAUTHMGRTRANSMITCERTIFICATEINFOTYPE_TAG Dcm_CfgAuthMgrTransmitCertificateInfoType;
typedef P2CONST(Dcm_CfgAuthMgrTransmitCertificateInfoType, TYPEDEF, DCM_CONST) Dcm_CfgAuthMgrTransmitCertificateInfoPtrType;
#endif
# endif
# if (DCM_SVC_01_SUPPORT_ENABLED == STD_ON)
typedef P2FUNC(Std_ReturnType, DCM_CODE, Dcm_Svc01OpFuncType)(Dcm_MsgType Data);
struct DCM_CFGSVC01DATAINFOTYPE_TAG
{
  Dcm_Svc01OpFuncType  OpFunc;
  uint16               ResLength;
};
typedef struct DCM_CFGSVC01DATAINFOTYPE_TAG Dcm_CfgSvc01ServiceInfoType;
typedef P2CONST(Dcm_CfgSvc01ServiceInfoType, TYPEDEF, DCM_CONST) Dcm_CfgSvc01ServiceInfoPtrType;
# endif
typedef uint8 Dcm_CfgSvc06Mid2TidRefMemType;
typedef uint8_least Dcm_CfgSvc06Mid2TidRefOptType;
# if (DCM_SVC_06_SUPPORT_ENABLED == STD_ON) && (DCM_OBDIDMGR_OBDMID_SUPPORT_BY_DCM_ENABLED == STD_ON)
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_Svc06MidTidOpFuncType) (Dcm_OpStatusType opStatus
                                                                         ,Dcm_Uint16VarDataPtrType testValue
                                                                         ,Dcm_Uint16VarDataPtrType minValue
                                                                         ,Dcm_Uint16VarDataPtrType maxValue
                                                                         ,Dcm_Uint8VarDataPtrType status     );
struct DCM_CFGSVC06SERVICEINFOTYPE_TAG
{
  Dcm_Svc06MidTidOpFuncType  OpFunc;
  uint8                      Uasid;
  uint8                      Tid;
};
typedef struct DCM_CFGSVC06SERVICEINFOTYPE_TAG Dcm_CfgSvc06MidTidInfoType;
typedef P2CONST(Dcm_CfgSvc06MidTidInfoType, TYPEDEF, DCM_CONST) Dcm_CfgSvc06MidTidInfoPtrType;
# endif
# if (DCM_SVC_08_SUPPORT_ENABLED == STD_ON)
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_Svc08OpFuncType) (Dcm_MsgType resData, Dcm_ReadOnlyMsgType reqData);
struct DCM_CFGSVC08SERVICEINFOTYPE_TAG
{
  Dcm_Svc08OpFuncType OpFunc;
  uint16              ReqLength;
  uint16              ResLength;
};
typedef struct DCM_CFGSVC08SERVICEINFOTYPE_TAG Dcm_CfgSvc08ServiceInfoType;
typedef P2CONST(Dcm_CfgSvc08ServiceInfoType, TYPEDEF, DCM_CONST)  Dcm_CfgSvc08ServiceInfoPtrType;
# endif
# if (DCM_SVC_09_SUPPORT_ENABLED == STD_ON)
typedef P2FUNC(Std_ReturnType, DCM_APPL_CODE, Dcm_Svc09OpFuncType) (Dcm_OpStatusType opStatus
                                                                   ,Dcm_MsgType DataValueBuffer
#if (DCM_DCM_AR_VERSION >= DCM_DCM_AR_VERSION_422)
                                                                   ,Dcm_Uint8VarDataPtrType DataValueBufferSize
#endif
                                                                   );
struct DCM_CFGSVC09SERVICEINFOTYPE_TAG
{
  Dcm_Svc09OpFuncType OpFunc;
  uint8               ResLength;
};
typedef struct DCM_CFGSVC09SERVICEINFOTYPE_TAG Dcm_CfgSvc09ServiceInfoType;
typedef P2CONST(Dcm_CfgSvc09ServiceInfoType, TYPEDEF, DCM_CONST) Dcm_CfgSvc09ServiceInfoPtrType;
# endif
struct DCM_CFGSVC10SUBFUNCINFOTYPE_TAG
{
  Dcm_Svc10P2TimingsType   ResponseTime;
#if (DCM_SVC_10_JMP2BOOT_ENABLED == STD_ON)
  Dcm_Svc10SessionBootType BootType;
#endif
};
typedef struct DCM_CFGSVC10SUBFUNCINFOTYPE_TAG Dcm_CfgSvc10SubFuncInfoType;
# if (DCM_SVC_11_SUPPORT_ENABLED == STD_ON)
typedef uint8 Dcm_Svc11ResponseType;
struct DCM_CFGSVC11SUBFUNCINFOTYPE_TAG
{
  Dcm_DiagSvcProcessorFuncType      SubSvcFunc;
#if (DCM_SVC_11_RST2BOOT_HIS_ENABLED == STD_ON)
  Dcm_Svc11ResponseType             ResponseType;
#endif
};
typedef struct DCM_CFGSVC11SUBFUNCINFOTYPE_TAG Dcm_CfgSvc11SubFuncInfoType;
typedef P2CONST(Dcm_CfgSvc11SubFuncInfoType, TYPEDEF, DCM_CONST) Dcm_CfgSvc11SubFuncInfoPtrType;
# endif
# if (DCM_SVC_2C_SUPPORT_ENABLED == STD_ON)
#if (DCM_SVC_2C_01_SUPPORT_ENABLED == STD_ON)
typedef uint8 Dcm_Svc2CSrcDidOffsetType;
typedef uint8 Dcm_Svc2CSrcDidSizeType;
#endif
typedef Dcm_UtiBitSetBaseType Dcm_Svc2CSrcClassType;
struct DCM_SVC2CDYNDIDITEMTYPE_TAG
{
  Dcm_DidMgrDidLengthType         Length;
  uint8                           Count;
};
typedef struct DCM_SVC2CDYNDIDITEMTYPE_TAG Dcm_Svc2CDynDidItemType;
typedef P2VAR(Dcm_Svc2CDynDidItemType, TYPEDEF, DCM_VAR_NOINIT) Dcm_Svc2CDynDidItemPtrType;
typedef P2CONST(Dcm_Svc2CDynDidItemType, TYPEDEF, DCM_VAR_NOINIT) Dcm_Svc2CDynDidItemConstPtrType;
struct DCM_CFGSVC2CSUBFUNCINFOTYPE_TAG
{
  Dcm_DiagSvcProcessorFuncType SubSvcFunc;
  Dcm_CfgNetBufferSizeMemType  MinReqLength;
};
typedef struct DCM_CFGSVC2CSUBFUNCINFOTYPE_TAG Dcm_CfgSvc2CSubFuncInfoType;
typedef P2CONST(Dcm_CfgSvc2CSubFuncInfoType, TYPEDEF, DCM_CONST) Dcm_CfgSvc2CSubFuncInfoPtrType;
#if (DCM_SVC_2C_01_SUPPORT_ENABLED == STD_ON)
struct DCM_SVC2CSRCDIDITEMINFOTYPE_TAG
{
  uint16                       SrcDid;
  Dcm_Svc2CSrcDidOffsetType    Offset;
  Dcm_Svc2CSrcDidSizeType      Size;
};
typedef struct DCM_SVC2CSRCDIDITEMINFOTYPE_TAG Dcm_Svc2CSrcDidItemInfoType;
#endif
#if (DCM_SVC_2C_02_SUPPORT_ENABLED == STD_ON)
struct DCM_SVC2CSRCMEMITEMINFOTYPE_TAG
{
  Dcm_MemMgrMemBlockType MemBlock;
};
typedef struct DCM_SVC2CSRCMEMITEMINFOTYPE_TAG Dcm_Svc2CSrcMemItemInfoType;
#endif
union DCM_SVC2CDYNDIDSRCITEMTYPE_TAG
{
#if (DCM_SVC_2C_01_SUPPORT_ENABLED == STD_ON)
  Dcm_Svc2CSrcDidItemInfoType      DidDescriptor;
#endif
#if (DCM_SVC_2C_02_SUPPORT_ENABLED == STD_ON)
  Dcm_Svc2CSrcMemItemInfoType      MemDescriptor;
#endif
};
typedef union DCM_SVC2CDYNDIDSRCITEMTYPE_TAG Dcm_Svc2CDynDidSrcItemType;
typedef P2VAR(Dcm_Svc2CDynDidSrcItemType, TYPEDEF, DCM_VAR_NOINIT) Dcm_Svc2CDynDidSrcItemPtrType;
typedef P2CONST(Dcm_Svc2CDynDidSrcItemType, TYPEDEF, DCM_VAR_NOINIT) Dcm_Svc2CDynDidSrcItemConstPtrType;
struct DCM_SVC2CDYNDIDNVMDATATYPE_TAG
{
  Dcm_Svc2CDynDidSrcItemType         SrcItems[DCM_NUM_DYNDID_ITEMS];
  Dcm_Svc2CSrcClassType              Sequencer[Dcm_UtiGenericBitSetCalcSize(DCM_NUM_DYNDID_ITEMS)];
  Dcm_Svc2CDynDidItemType            Items[DCM_NUM_DYNDIDS];
#if (DCM_SVC_2C_NVRAM_SUPPORT_ENABLED == STD_ON)
  uint16                             MagicNumber;
# if (DCM_VARMGR_MULTI_SVC_EXCLUSIVE_ENABLED == STD_ON)
  Dcm_CfgVarMgrDiagVariantIdMemType  CfgVariantId;
# endif
#endif
};
typedef struct DCM_SVC2CDYNDIDNVMDATATYPE_TAG Dcm_Svc2CDynDidNvMDataType;
# endif

# define DCM_START_SEC_CODE
# include "Dcm_MemMap.h"
# if (DCM_DIDMGR_SUPPORT_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_DidMgrDidNoOp(Dcm_MsgType data);
#if (DCM_DIDMGR_NVM_READ_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_DidMgrNvMReadSignal(Dcm_OpStatusType opStatus
                                                      ,Dcm_MsgType      data
                                                      ,uint16           blockId);
#endif
#if (DCM_DIDMGR_NVM_WRITE_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_DidMgrNvMWriteSignal(Dcm_ReadOnlyMsgType             data
                                                       ,Dcm_OpStatusType                opStatus
                                                       ,Dcm_NegativeResponseCodePtrType errorCode
                                                       ,uint16                          blockId);
#endif
#if (DCM_DIDMGR_SR_IO_CONTROL_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_DidMgrIoCtrlSRHandler_Control(Dcm_CfgDidMgrIoCtrlSRHandlersRefOptType srEntryIndex
                                                                ,uint8                                   ioOperation
                                                                ,Dcm_ReadOnlyMsgType                     reqData
                                                                ,Dcm_OpStatusType                        opStatus
                                                                ,uint32                                  cemr
                                                                ,Dcm_NegativeResponseCodePtrType         errorCode);
#endif
#if (DCM_DIDMGR_SR_IO_CONTROL_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_DidMgrIoCtrlSRHandler_Reset(Dcm_CfgDidMgrIoCtrlSRHandlersRefOptType srEntryIndex
                                                              ,uint32                                  cemr
                                                              ,Dcm_NegativeResponseCodePtrType         errorCode);
#endif
# endif
# if (DCM_RIDMGR_SUPPORT_ENABLED == STD_ON)
#if (DCM_RIDMGR_SECURE_CODING_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_RidMgr_SecureCodingValidation_Start(
  Dcm_OpStatusType opStatus,
  Dcm_MsgContextPtrType pMsgContext,
  Dcm_RidMgrRidLengthPtrType DataLength,
  Dcm_NegativeResponseCodePtrType ErrorCode
  );
#endif
# endif
# if (DCM_OBDUDSIDMGR_SUPPORT_ENABLED == STD_ON)
#if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON) && \
    (DCM_DIDMGR_SUPPORT_ENABLED == STD_ON)
FUNC(uint32, DCM_CODE) Dcm_ObdIdMgrGetDidAvailabilityMask(uint16 DidLookUpRefStart
                                                         ,uint16 DidLookUpRefEnd
                                                         ,Dcm_ObdIdMgrMaskValueTableType maskValue);
#else
# define Dcm_ObdIdMgrGetDidAvailabilityMask(DidLookUpRefStart, DidLookUpRefEnd, maskValue) (maskValue)
#endif
#if (DCM_VARMGR_MULTI_SVC_ANY_ENABLED == STD_ON) && \
    (DCM_RIDMGR_SUPPORT_ENABLED == STD_ON)
FUNC(uint32, DCM_CODE) Dcm_ObdIdMgrGetRidAvailabilityMask(uint16 RidLookUpRefStart
                                                         ,uint16 RidLookUpRefEnd
                                                         ,Dcm_ObdIdMgrMaskValueTableType maskValue);
#else
# define Dcm_ObdIdMgrGetRidAvailabilityMask(RidLookUpRefStart, RidLookUpRefEnd, maskValue) (maskValue)
#endif
#if (DCM_OBDUDSIDMGR_UDSMID_SUPPORT_BY_DCM_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_ObdIdMgrReadUdsMid(Dcm_ObdIdMgrHandleMemType handle
                                                     ,Dcm_OpStatusType opStatus
                                                     ,Dcm_DiagDataContextPtrType pDataContext);
#endif
# endif
# if (DCM_SVC_2C_SUPPORT_ENABLED == STD_ON)
#if (DCM_DIDMGR_DYNDID_SRCITEM_CHECK_COND_ENABLED == STD_ON)
FUNC(Std_ReturnType, DCM_CODE) Dcm_Svc2CDefMgrConditionCheckRead(Dcm_CfgDidMgrDynDidHandleMemType dynDidHandle
                                                                ,Dcm_OpStatusType opStatus
                                                                ,Dcm_NegativeResponseCodePtrType errorCode);
#endif
FUNC(Std_ReturnType, DCM_CODE) Dcm_Svc2CDefMgrRead(Dcm_CfgDidMgrDynDidHandleMemType dynDidHandle
                                                  ,Dcm_OpStatusType opStatus
                                                  ,Dcm_DiagDataContextPtrType pDataContext);
FUNC(Std_ReturnType, DCM_CODE) Dcm_Svc2CDefMgrReadDataLength(Dcm_CfgDidMgrDynDidHandleMemType dynDidHandle
                                                            ,Dcm_DidMgrDidLengthPtrType dataLength);
# endif
# define DCM_STOP_SEC_CODE
# include "Dcm_MemMap.h"
# define DCM_START_SEC_CALLOUT_CODE
# include "Dcm_MemMap.h"
FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_Service10Processor(
  Dcm_ThreadIdType threadId,
  Dcm_OpStatusType opStatus,
  Dcm_MsgContextPtrType pMsgContext,
  Dcm_NegativeResponseCodePtrType ErrorCode
  );
FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_Service3EProcessor(
  Dcm_ThreadIdType threadId,
  Dcm_OpStatusType opStatus,
  Dcm_MsgContextPtrType pMsgContext,
  Dcm_NegativeResponseCodePtrType ErrorCode
  );
FUNC(void, DCM_CALLOUT_CODE) Dcm_Service10PostProcessor(
  Dcm_ThreadIdType threadId,
  Dcm_ConfirmationStatusType status
  );
FUNC(void, DCM_CALLOUT_CODE) Dcm_Service10FastPostProcessor(
  Dcm_ThreadIdType threadId,
  Dcm_ConfirmationStatusType status
  );
FUNC(Std_ReturnType, DCM_CALLOUT_CODE) Dcm_RepeaterDeadEnd(
  Dcm_ThreadIdType threadId,
  Dcm_OpStatusType opStatus,
  Dcm_MsgContextPtrType pMsgContext,
  Dcm_NegativeResponseCodePtrType ErrorCode
  );
# define DCM_STOP_SEC_CALLOUT_CODE
# include "Dcm_MemMap.h"

#define DCM_START_SEC_CONST_8
#include "Dcm_MemMap.h"
extern CONST(Dcm_NetConnRefMemType, DCM_CONST) Dcm_CfgNetTxPduInfo[1];
extern CONST(Dcm_CfgNetNetIdRefMemType, DCM_CONST) Dcm_CfgNetConnComMChannelMap[1];
extern CONST(uint8, DCM_CONST) Dcm_CfgDiagSvcIdLookUpTable[3];
extern CONST(uint8, DCM_CONST) Dcm_CfgSvc10SubFuncLookUpTable[3];
extern CONST(uint8, DCM_CONST) Dcm_CfgSvc3ESubFuncLookUpTable[2];

#define DCM_STOP_SEC_CONST_8
#include "Dcm_MemMap.h"

#define DCM_START_SEC_CONST_UNSPECIFIED
#include "Dcm_MemMap.h"
extern CONST(Dcm_CfgNetBufferInfoType, DCM_CONST) Dcm_CfgNetBufferInfo[1];
extern CONST(Dcm_CfgNetRxPduInfoType, DCM_CONST) Dcm_CfgNetRxPduInfo[2];
extern CONST(Dcm_CfgNetConnectionInfoType, DCM_CONST) Dcm_CfgNetConnectionInfo[1];
extern CONST(Dcm_CfgNetProtocolInfoType, DCM_CONST) Dcm_CfgNetProtocolInfo[1];
extern CONST(NetworkHandleType, DCM_CONST) Dcm_CfgNetAllComMChannelMap[1];
extern CONST(NetworkHandleType, DCM_CONST) Dcm_CfgNetNetworkHandleLookUpTable[2];
extern CONST(Dcm_CfgStatePreconditionInfoType, DCM_CONST) Dcm_CfgStatePreconditions[1];
extern CONST(Dcm_CfgStateSessionInfoType, DCM_CONST) Dcm_CfgStateSessionInfo[2];
extern CONST(Dcm_CfgDiagServiceInfoType, DCM_CONST) Dcm_CfgDiagServiceInfo[3];
extern CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgDiagSvcIdExecPrecondTable[2];
extern CONST(Dcm_DiagSvcConfirmationFuncType, DCM_CONST) Dcm_CfgDiagSvcPostProcessors[3];
extern CONST(Dcm_DiagSvcCancelFuncType, DCM_CONST) Dcm_CfgDiagSvcCancellers[1];
extern CONST(Dcm_DiagSvcPreHandlerFuncType, DCM_CONST) Dcm_CfgDiagSvcPreHandlers[1];
extern CONST(Dcm_DiagSvcPostHandlerFuncType, DCM_CONST) Dcm_CfgDiagSvcPostHandlers[1];
extern CONST(Dcm_CfgDiagSvc2ProtMapMemType, DCM_CONST) Dcm_CfgDiagSvcId2ProtMap[2];
extern CONST(Dcm_CfgSvc10SubFuncInfoType, DCM_CONST) Dcm_CfgSvc10SubFuncInfo[2];
extern CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgSvc10SubFuncExecPrecondTable[2];
extern CONST(Dcm_CfgStateRefMemType, DCM_CONST) Dcm_CfgSvc3ESubFuncExecPrecondTable[1];

#define DCM_STOP_SEC_CONST_UNSPECIFIED
#include "Dcm_MemMap.h"

#endif /* DCM_LCFG_H */
