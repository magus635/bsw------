[!NOCODE!]
[!IF "not(var:defined('BSWM_COMMON_M_INCLUDED'))"!]
[!VAR "BSWM_COMMON_M_INCLUDED" = "'true'"!]

[!/* ============================================================================
 *  BswM_Common.m
 *  Shared EB Tresos model analysis and code generation macros for BswM
 *  (Aligned with Vector SysService_Asr4BswMCfg5 Java Generator)
 * ============================================================================ */!]

[!/* --- Helper: Pad name + spaces to width N (sets g_Ret) --- */!]
[!MACRO "BswM_PadRight", "str"="", "width"="92", "_spaces"="", "_len"=""!][!NOCODE!]
[!VAR "_spaces" = "'                                                                                                    '"!]
[!VAR "_len" = "num:i(string-length($str))"!]
[!IF "num:i($_len) < num:i($width)"!]
  [!VAR "g_Ret" = "concat($str, substring($_spaces, 1, num:i(num:i($width) - num:i($_len))))"!]
[!ELSE!]
  [!VAR "g_Ret" = "concat($str, ' ')"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Map lookup: map stores ~key::=val~ entries (sets g_Ret) --- */!]
[!MACRO "BswM_MapGet", "mapStr"="", "key"="", "defaultVal"=""!][!NOCODE!]
[!IF "not(var:defined('mapStr')) or $mapStr = ''"!][!VAR "mapStr" = "''"!][!ENDIF!]
[!IF "not(var:defined('defaultVal'))"!][!VAR "defaultVal" = "''"!][!ENDIF!]
[!IF "contains($mapStr, concat('~', $key, '::='))"!]
  [!VAR "g_Ret" = "substring-before(substring-after($mapStr, concat('~', $key, '::=')), '~')"!]
[!ELSE!]
  [!VAR "g_Ret" = "$defaultVal"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Set check (sets g_Ret = 'true'/'false') --- */!]
[!MACRO "BswM_SetHas", "setStr"="", "item"=""!][!NOCODE!]
[!IF "contains($setStr, concat('~', $item, '~'))"!]
  [!VAR "g_Ret" = "'true'"!]
[!ELSE!]
  [!VAR "g_Ret" = "'false'"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Format integer as uppercase hex with given min width (2 or 4) (sets g_Ret) --- */!]
[!MACRO "BswM_FormatHex", "val"="0", "width"="4", "_hex"=""!][!NOCODE!]
[!VAR "_hex" = "text:toupper(substring-after(num:inttohex(num:i($val), num:i($width)), '0x'))"!]
[!IF "num:i($width) = 4"!]
  [!IF "string-length($_hex) = 1"!][!VAR "_hex" = "concat('000', $_hex)"!]
  [!ELSEIF "string-length($_hex) = 2"!][!VAR "_hex" = "concat('00', $_hex)"!]
  [!ELSEIF "string-length($_hex) = 3"!][!VAR "_hex" = "concat('0', $_hex)"!]
  [!ENDIF!]
[!ELSEIF "num:i($width) = 2"!]
  [!IF "string-length($_hex) = 1"!][!VAR "_hex" = "concat('0', $_hex)"!][!ENDIF!]
[!ENDIF!]
[!VAR "g_Ret" = "concat('0x', $_hex, 'u')"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: AUTOSAR AR4 Symbolic Name from container path (sets g_Ret) --- */!]
[!MACRO "BswM_SymbolicName", "nodePath"="", "_mod"="", "_defName"="", "_instName"=""!][!NOCODE!]
[!IF "node:exists(node:ref($nodePath))"!]
  [!SELECT "node:ref($nodePath)"!]
    [!VAR "_instName" = "@name"!]
    [!VAR "_defName" = "node:name(..)"!]
    [!VAR "_mod" = "substring-before(substring-after(node:path(.), '/'), '/')"!]
    [!VAR "g_Ret" = "concat($_mod, 'Conf_', $_defName, '_', $_instName)"!]
  [!ENDSELECT!]
[!ELSE!]
  [!VAR "g_Ret" = "'0'"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Last path segment (sets g_Ret) --- */!]
[!MACRO "BswM_LastSeg", "p"="", "_cur"=""!][!NOCODE!]
[!VAR "_cur" = "$p"!]
[!LOOP "text:split($p, '/')"!]
  [!VAR "_cur" = "."!]
[!ENDLOOP!]
[!VAR "g_Ret" = "$_cur"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Second-to-last path segment (sets g_Ret) --- */!]
[!MACRO "BswM_PrevSeg", "p"="", "_prev"="", "_cur"=""!][!NOCODE!]
[!VAR "_prev" = "''"!]
[!VAR "_cur" = "''"!]
[!LOOP "text:split($p, '/')"!]
  [!VAR "_prev" = "$_cur"!]
  [!VAR "_cur" = "."!]
[!ENDLOOP!]
[!VAR "g_Ret" = "$_prev"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Map BswMModeRequestSource choice child name -> domain metadata (sets g_Ret) --- */!]
[!/* Returns "domIdx|domKey|mapName|stateName|typeName|mapType|defShortName" */!]
[!MACRO "BswM_GetDomainMeta", "srcName"=""!][!NOCODE!]
[!IF "$srcName = 'BswMCanSMIndication'"!][!VAR "g_Ret" = "'00|CANSM_CHANNEL|CanSMChannelMapping|CanSMChannelState|CanSM_BswMCurrentStateType|EXT_ONE2ONE|BswMCanSMIndication'"!]
[!ELSEIF "$srcName = 'BswMComMIndication'"!][!VAR "g_Ret" = "'01|COMM_CHANNEL|ComMChannelMapping|ComMChannelState|ComM_ModeType|EXT_ONE2ONE|BswMComMIndication'"!]
[!ELSEIF "$srcName = 'BswMComMInitiateReset'"!][!VAR "g_Ret" = "'02|COMM_INIT_RESET|ComMInitiateResetMapping|ComMInitiateResetState|uint8|EXT_ZERO2UNIQUE|BswMComMInitiateReset'"!]
[!ELSEIF "$srcName = 'BswMComMPncRequest'"!][!VAR "g_Ret" = "'03|COMM_PNC|ComMPncMapping|ComMPncState|ComM_PncModeType|EXT_ONE2ONE|BswMComMPncRequest'"!]
[!ELSEIF "$srcName = 'BswMDoIPSetChannelReady'"!][!VAR "g_Ret" = "'04|DOIP_SETCHANNELREADY|DoIPSetChannelReadyMapping|DoIPSetChannelReadyState|uint8|EXT_ZERO2UNIQUE|BswMDoIPSetChannelReady'"!]
[!ELSEIF "$srcName = 'BswMDoIPIntSetChannelReady'"!][!VAR "g_Ret" = "'05|DOIPINT_SETCHANNELREADY|DoIPIntSetChannelReadyMapping|DoIPIntSetChannelReadyState|uint8|EXT_ZERO2UNIQUE|BswMDoIPIntSetChannelReady'"!]
[!ELSEIF "$srcName = 'BswMDcmApplicationUpdatedIndication'"!][!VAR "g_Ret" = "'06|DCM_APPL_UPDATE|DcmApplUpdateMapping|DcmApplUpdateState|uint8|EXT_ZERO2UNIQUE|BswMDcmApplicationUpdatedIndication'"!]
[!ELSEIF "$srcName = 'BswMDcmComModeRequest'"!][!VAR "g_Ret" = "'07|DCM_COM|DcmComMapping|DcmComState|Dcm_CommunicationModeType|EXT_ONE2ONE|BswMDcmComModeRequest'"!]
[!ELSEIF "$srcName = 'BswMEcuMIndication'"!][!VAR "g_Ret" = "'08|ECUM_MODE|EcuMModeMapping|EcuMModeState|uint8|EXT_ZERO2UNIQUE|BswMEcuMIndication'"!]
[!ELSEIF "$srcName = 'BswMEcuMRUNRequestIndication'"!][!VAR "g_Ret" = "'09|ECUM_RUNREQUEST|EcuMRunRequestMapping|EcuMRunRequestState|EcuM_RunStatusType|EXT_ONE2ONE|BswMEcuMRUNRequestIndication'"!]
[!ELSEIF "$srcName = 'BswMEcuMWakeupSource'"!][!VAR "g_Ret" = "'10|ECUM_WAKEUP|EcuMWakeupMapping|EcuMWakeupState|EcuM_WakeupStateType|EXT_ONE2ONE|BswMEcuMWakeupSource'"!]
[!ELSEIF "$srcName = 'BswMEthIfPortGroupLinkStateChg'"!][!VAR "g_Ret" = "'11|ETHIF_GROUP|EthIfPortMapping|EthIfPortState|EthIf_SwitchPortGroupIdxType|EXT_ONE2ONE|BswMEthIfPortGroupLinkStateChg'"!]
[!ELSEIF "$srcName = 'BswMEthSMIndication'"!][!VAR "g_Ret" = "'12|ETHSM_CHANNEL|EthSMMapping|EthSMState|EthSM_NetworkModeStateType|EXT_ONE2ONE|BswMEthSMIndication'"!]
[!ELSEIF "$srcName = 'BswMFrSMIndication'"!][!VAR "g_Ret" = "'13|FRSM_CHANNEL|FrSMMapping|FrSMState|FrSM_BswM_StateType|EXT_ONE2ONE|BswMFrSMIndication'"!]
[!ELSEIF "$srcName = 'BswMGenericRequest'"!][!VAR "g_Ret" = "'14|GENERIC|GenericMapping|GenericState|BswM_ModeType|EXT_ONE2ONE_DIRECT|BswMGenericRequest'"!]
[!ELSEIF "$srcName = 'BswMJ1939DcmBroadcastStatus'"!][!VAR "g_Ret" = "'15|J1939_DCM|J1939DcmMapping|J1939DcmState|uint16|EXT_ZERO2UNIQUE|BswMJ1939DcmBroadcastStatus'"!]
[!ELSEIF "$srcName = 'BswMJ1939NmIndication'"!][!VAR "g_Ret" = "'16|J1939_NM|J1939NmMapping|J1939NmState|Nm_StateType|EXT_ONE2ONE|BswMJ1939NmIndication'"!]
[!ELSEIF "$srcName = 'BswMLinScheduleIndication'"!][!VAR "g_Ret" = "'17|LIN_SCHEDULE|LinScheduleMapping|LinScheduleState|LinIf_SchHandleType|EXT_ONE2ONE|BswMLinScheduleIndication'"!]
[!ELSEIF "$srcName = 'BswMLinScheduleEndNotification'"!][!VAR "g_Ret" = "'18|LIN_SCHEDULEEND|LinScheduleEndMapping|LinScheduleEndState|LinIf_SchHandleType|EXT_ONE2ONE|BswMLinScheduleEndNotification'"!]
[!ELSEIF "$srcName = 'BswMLinSMIndication'"!][!VAR "g_Ret" = "'19|LINSM_CHANNEL|LinSMMapping|LinSMState|LinSM_ModeType|EXT_ONE2ONE|BswMLinSMIndication'"!]
[!ELSEIF "$srcName = 'BswMLinTpModeRequest'"!][!VAR "g_Ret" = "'20|LINTP_CHANNEL|LinTPMapping|LinTPState|LinTp_Mode|EXT_ONE2ONE|BswMLinTpModeRequest'"!]
[!ELSEIF "$srcName = 'BswMNmIndication'"!][!VAR "g_Ret" = "'21|NM|NmMapping|NmState|Nm_StateType|EXT_ONE2ONE|BswMNmIndication'"!]
[!ELSEIF "$srcName = 'BswMNvMRequest'"!][!VAR "g_Ret" = "'22|NVM_BLOCK|NvMBlockMapping|NvMBlockState|NvM_RequestResultType|EXT_ONE2ONE|BswMNvMRequest'"!]
[!ELSEIF "$srcName = 'BswMNvMJobModeIndication'"!][!VAR "g_Ret" = "'23|NVM_JOB|NvMJobMapping|NvMJobState|NvM_RequestResultType|EXT_ONE2ONE|BswMNvMJobModeIndication'"!]
[!ELSEIF "$srcName = 'BswMPduRPreTransmit'"!][!VAR "g_Ret" = "'24|PDUR_PRETRANSMIT|PduRPreTransmitMapping|PduRPreTransmitState|uint8|EXT_N2N|BswMPduRPreTransmit'"!]
[!ELSEIF "$srcName = 'BswMPduRRxIndication'"!][!VAR "g_Ret" = "'25|PDUR_RX|PduRRxIndicationMapping|PduRRxIndicationState|uint8|EXT_N2N|BswMPduRRxIndication'"!]
[!ELSEIF "$srcName = 'BswMPduRTpRxIndication'"!][!VAR "g_Ret" = "'26|PDUR_TPRX|PduRTpRxIndicationMapping|PduRTpRxIndicationState|uint8|EXT_N2N|BswMPduRTpRxIndication'"!]
[!ELSEIF "$srcName = 'BswMPduRTpStartOfReception'"!][!VAR "g_Ret" = "'27|PDUR_TPSOR|PduRTpStartOfReceptionMapping|PduRTpStartOfReceptionState|uint8|EXT_N2N|BswMPduRTpStartOfReception'"!]
[!ELSEIF "$srcName = 'BswMPduRTpTxConfirmation'"!][!VAR "g_Ret" = "'28|PDUR_TPTXCONF|PduRTpTxConfirmationMapping|PduRTpTxConfirmationState|uint8|EXT_N2N|BswMPduRTpTxConfirmation'"!]
[!ELSEIF "$srcName = 'BswMPduRTransmit'"!][!VAR "g_Ret" = "'29|PDUR_TRANSMIT|PduRTransmitMapping|PduRTransmitState|uint8|EXT_N2N|BswMPduRTransmit'"!]
[!ELSEIF "$srcName = 'BswMPduRTxConfirmation'"!][!VAR "g_Ret" = "'30|PDUR_TXCONF|PduRTxConfirmationMapping|PduRTxConfirmationState|uint8|EXT_N2N|BswMPduRTxConfirmation'"!]
[!ELSEIF "$srcName = 'BswMSdClientServiceCurrentState'"!][!VAR "g_Ret" = "'31|SD_CLIENT|SdClientServiceMapping|SdClientServiceState|Sd_ClientServiceCurrentStateType|EXT_ONE2ONE|BswMSdClientServiceCurrentState'"!]
[!ELSEIF "$srcName = 'BswMSdConsumedEventGroupCurrentState'"!][!VAR "g_Ret" = "'32|SD_CONSUMED|SdConsumedEventMapping|SdConsumedEventState|Sd_ConsumedEventGroupCurrentStateType|EXT_ONE2ONE|BswMSdConsumedEventGroupCurrentState'"!]
[!ELSEIF "$srcName = 'BswMSdEventHandlerCurrentState'"!][!VAR "g_Ret" = "'33|SD_EVENT|SdEventHandlerMapping|SdEventHandlerState|Sd_EventHandlerCurrentStateType|EXT_ONE2ONE|BswMSdEventHandlerCurrentState'"!]
[!ELSEIF "$srcName = 'BswMSwcModeNotification'"!][!VAR "g_Ret" = "'34|SWC_NOTIFICATION|ModeNotificationMapping|||INT_ONE2ONE_DIRECT|BswMSwcModeNotification'"!]
[!ELSEIF "$srcName = 'BswMSwcModeRequest'"!][!VAR "g_Ret" = "'35|SWC_REQUEST|ModeRequestMapping|||INT_ONE2ONE_DIRECT|BswMSwcModeRequest'"!]
[!ELSEIF "$srcName = 'BswMTimer'"!][!VAR "g_Ret" = "'36|TIMER||TimerState|uint8|INT_ONE2ONE_DIRECT|BswMTimer'"!]
[!ELSEIF "$srcName = 'BswMUserConditionRequest'"!][!VAR "g_Ret" = "'37|USER_CONDITION||||NONE|BswMUserConditionRequest'"!]
[!ELSEIF "$srcName = 'BswMWdgMRequestPartitionReset'"!][!VAR "g_Ret" = "'38|WDGM|WdgMMapping|WdgMState|uint8|EXT_ONE2ONE|BswMWdgMRequestPartitionReset'"!]
[!ELSE!][!VAR "g_Ret" = "''"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- All domain keys in exact EBswMDomainHandle enum order --- */!]
[!VAR "BSWM_ALL_DOMAINS_STR" = "'CANSM_CHANNEL~COMM_CHANNEL~COMM_INIT_RESET~COMM_PNC~DOIP_SETCHANNELREADY~DOIPINT_SETCHANNELREADY~DCM_APPL_UPDATE~DCM_COM~ECUM_MODE~ECUM_RUNREQUEST~ECUM_WAKEUP~ETHIF_GROUP~ETHSM_CHANNEL~FRSM_CHANNEL~GENERIC~J1939_DCM~J1939_NM~LIN_SCHEDULE~LIN_SCHEDULEEND~LINSM_CHANNEL~LINTP_CHANNEL~NM~NVM_BLOCK~NVM_JOB~PDUR_PRETRANSMIT~PDUR_RX~PDUR_TPRX~PDUR_TPSOR~PDUR_TPTXCONF~PDUR_TRANSMIT~PDUR_TXCONF~SD_CLIENT~SD_CONSUMED~SD_EVENT~SWC_NOTIFICATION~SWC_REQUEST~TIMER~USER_CONDITION~WDGM'"!]
[!/* --- All CSL mapping/state domains in exact CSL alphabetical order --- */!]
[!/* Format: domKey|mapName|stateName|typeName|mapType|srcDef|hasExt|hasIdx */!]
[!VAR "BSWM_CSL_MAP_DOMAINS" = "'CANSM_CHANNEL|CanSMChannelMapping|CanSMChannelState|CanSM_BswMCurrentStateType|EXT_ONE2ONE|BswMCanSMIndication|true|false~COMM_CHANNEL|ComMChannelMapping|ComMChannelState|ComM_ModeType|EXT_ONE2ONE|BswMComMIndication|true|false~COMM_INIT_RESET|ComMInitiateResetMapping|ComMInitiateResetState|uint8|EXT_ZERO2UNIQUE|BswMComMInitiateReset|false|false~COMM_PNC|ComMPncMapping|ComMPncState|ComM_PncModeType|EXT_ONE2ONE|BswMComMPncRequest|true|false~DCM_APPL_UPDATE|DcmApplUpdateMapping|DcmApplUpdateState|uint8|EXT_ZERO2UNIQUE|BswMDcmApplicationUpdatedIndication|false|false~DCM_COM|DcmComMapping|DcmComState|Dcm_CommunicationModeType|EXT_ONE2ONE|BswMDcmComModeRequest|true|false~DOIPINT_SETCHANNELREADY|DoIPIntSetChannelReadyMapping|DoIPIntSetChannelReadyState|uint8|EXT_ZERO2UNIQUE|BswMDoIPIntSetChannelReady|false|false~DOIP_SETCHANNELREADY|DoIPSetChannelReadyMapping|DoIPSetChannelReadyState|uint8|EXT_ZERO2UNIQUE|BswMDoIPSetChannelReady|false|false~ECUM_MODE|EcuMModeMapping|EcuMModeState|uint8|EXT_ZERO2UNIQUE|BswMEcuMIndication|false|false~ECUM_RUNREQUEST|EcuMRunRequestMapping|EcuMRunRequestState|EcuM_RunStatusType|EXT_ONE2ONE|BswMEcuMRUNRequestIndication|true|false~ECUM_WAKEUP|EcuMWakeupMapping|EcuMWakeupState|EcuM_WakeupStateType|EXT_ONE2ONE|BswMEcuMWakeupSource|true|false~ETHIF_GROUP|EthIfPortMapping|EthIfPortState|EthIf_SwitchPortGroupIdxType|EXT_ONE2ONE|BswMEthIfPortGroupLinkStateChg|true|false~ETHSM_CHANNEL|EthSMMapping|EthSMState|EthSM_NetworkModeStateType|EXT_ONE2ONE|BswMEthSMIndication|true|false~FRSM_CHANNEL|FrSMMapping|FrSMState|FrSM_BswM_StateType|EXT_ONE2ONE|BswMFrSMIndication|true|false~GENERIC|GenericMapping|GenericState|BswM_ModeType|EXT_ONE2ONE_DIRECT|BswMGenericRequest|true|false~J1939_DCM|J1939DcmMapping|J1939DcmState|uint16|EXT_ZERO2UNIQUE|BswMJ1939DcmBroadcastStatus|false|false~J1939_NM|J1939NmMapping|J1939NmState|Nm_StateType|EXT_ONE2ONE|BswMJ1939NmIndication|true|false~LINSM_CHANNEL|LinSMMapping|LinSMState|LinSM_ModeType|EXT_ONE2ONE|BswMLinSMIndication|true|false~LIN_SCHEDULEEND|LinScheduleEndMapping|LinScheduleEndState|LinIf_SchHandleType|EXT_ONE2ONE|BswMLinScheduleEndNotification|true|false~LIN_SCHEDULE|LinScheduleMapping|LinScheduleState|LinIf_SchHandleType|EXT_ONE2ONE|BswMLinScheduleIndication|true|false~LINTP_CHANNEL|LinTPMapping|LinTPState|LinTp_Mode|EXT_ONE2ONE|BswMLinTpModeRequest|true|false~NM|NmMapping|NmState|Nm_StateType|EXT_ONE2ONE|BswMNmIndication|true|false~NVM_BLOCK|NvMBlockMapping|NvMBlockState|NvM_RequestResultType|EXT_ONE2ONE|BswMNvMRequest|true|false~NVM_JOB|NvMJobMapping|NvMJobState|NvM_RequestResultType|EXT_ONE2ONE|BswMNvMJobModeIndication|true|false~PDUR_PRETRANSMIT|PduRPreTransmitMapping|PduRPreTransmitState|uint8|EXT_N2N|BswMPduRPreTransmit|true|true~PDUR_RX|PduRRxIndicationMapping|PduRRxIndicationState|uint8|EXT_N2N|BswMPduRRxIndication|true|true~PDUR_TPRX|PduRTpRxIndicationMapping|PduRTpRxIndicationState|uint8|EXT_N2N|BswMPduRTpRxIndication|true|true~PDUR_TPSOR|PduRTpStartOfReceptionMapping|PduRTpStartOfReceptionState|uint8|EXT_N2N|BswMPduRTpStartOfReception|true|true~PDUR_TPTXCONF|PduRTpTxConfirmationMapping|PduRTpTxConfirmationState|uint8|EXT_N2N|BswMPduRTpTxConfirmation|true|true~PDUR_TRANSMIT|PduRTransmitMapping|PduRTransmitState|uint8|EXT_N2N|BswMPduRTransmit|true|true~PDUR_TXCONF|PduRTxConfirmationMapping|PduRTxConfirmationState|uint8|EXT_N2N|BswMPduRTxConfirmation|true|true~SD_CLIENT|SdClientServiceMapping|SdClientServiceState|Sd_ClientServiceCurrentStateType|EXT_ONE2ONE|BswMSdClientServiceCurrentState|true|false~SD_CONSUMED|SdConsumedEventMapping|SdConsumedEventState|Sd_ConsumedEventGroupCurrentStateType|EXT_ONE2ONE|BswMSdConsumedEventGroupCurrentState|true|false~SD_EVENT|SdEventHandlerMapping|SdEventHandlerState|Sd_EventHandlerCurrentStateType|EXT_ONE2ONE|BswMSdEventHandlerCurrentState|true|false~WDGM|WdgMMapping|WdgMState|uint8|EXT_ONE2ONE|BswMWdgMRequestPartitionReset|true|false'"!]
[!VAR "BSWM_LP" = "'('"!]
[!VAR "BSWM_RP" = "')'"!]

[!/* --- Helper: Determine Port ExternalId (context = BswMModeRequestPort node, sets g_Ret) --- */!]
[!MACRO "BswM_GetPortExternalId", "_srcName"="", "_tmp"="", "_tmp2"=""!]
[!NOCODE!]
[!VAR "_srcName" = "''"!]
[!VAR "g_Ret" = "''"!]
[!LOOP "BswMModeRequestSource/*/*"!][!VAR "_srcName" = "@name"!][!ENDLOOP!]
[!IF "$_srcName = 'BswMCanSMIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMCanSMIndication/BswMCanSMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMComMIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMComMIndication/BswMComMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMComMPncRequest'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMComMPncRequest/BswMComMPncRef"!]
[!ELSEIF "$_srcName = 'BswMDcmComModeRequest'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMDcmComModeRequest/BswMDcmComMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMEcuMRUNRequestIndication'"!]
  [!VAR "g_Ret" = "concat('ECUM_STATE_APP_', BswMModeRequestSource/BswMEcuMRUNRequestIndication/BswMEcuMRUNRequestProtocolPort)"!]
[!ELSEIF "$_srcName = 'BswMEcuMWakeupSource'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMEcuMWakeupSource/BswMEcuMWakeupSrcRef"!]
  [!VAR "g_Ret" = "concat($BSWM_LP, $BSWM_LP, 'EcuM_WakeupSourceType', $BSWM_RP, '1u << ', $BSWM_LP, 'EcuM_WakeupSourceType', $BSWM_RP, $g_Ret, $BSWM_RP)"!]
[!ELSEIF "$_srcName = 'BswMEthIfPortGroupLinkStateChg'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMEthIfPortGroupLinkStateChg/BswMEthIfSwitchPortGroupRef"!]
[!ELSEIF "$_srcName = 'BswMEthSMIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMEthSMIndication/BswMEthSMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMFrSMIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMFrSMIndication/BswMFrSMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMGenericRequest'"!]
  [!VAR "g_Ret" = "concat('BSWM_GENERIC_', @name)"!]
[!ELSEIF "$_srcName = 'BswMJ1939NmIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMJ1939NmIndication/BswMJ1939NmNodeRef"!]
  [!VAR "_tmp" = "$g_Ret"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMJ1939NmIndication/BswMJ1939NmChannelRef"!]
  [!VAR "g_Ret" = "concat($BSWM_LP, $BSWM_LP, $BSWM_LP, 'uint16', $BSWM_RP, $_tmp, ' << 8u', $BSWM_RP, ' | ', $g_Ret, $BSWM_RP)"!]
[!ELSEIF "$_srcName = 'BswMLinSMIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMLinSMIndication/BswMLinSMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMLinTpModeRequest'"!]
  [!VAR "_tmp" = "node:ref(BswMModeRequestSource/BswMLinTpModeRequest/BswMLinTpChannelRef)/LinIfComMNetworkHandleRef"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "$_tmp"!]
[!ELSEIF "$_srcName = 'BswMLinScheduleIndication'"!]
  [!VAR "_tmp" = "node:ref(BswMModeRequestSource/BswMLinScheduleIndication/BswMLinScheduleRef)/../../LinSMComMNetworkHandleRef"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "$_tmp"!]
[!ELSEIF "$_srcName = 'BswMLinScheduleEndNotification'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMLinScheduleEndNotification/BswMLinSMChannelRef"!]
[!ELSEIF "$_srcName = 'BswMNmIndication'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMNmIndication/BswMNmChannelRef"!]
[!ELSEIF "$_srcName = 'BswMNvMRequest'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMNvMRequest/BswMNvMBlockRef"!]
[!ELSEIF "$_srcName = 'BswMNvMJobModeIndication'"!]
  [!IF "BswMModeRequestSource/BswMNvMJobModeIndication/BswMNvmService = 'NvmReadAll'"!][!VAR "g_Ret" = "'NVM_READ_ALL'"!][!ELSE!][!VAR "g_Ret" = "'NVM_WRITE_ALL'"!][!ENDIF!]
[!ELSEIF "$_srcName = 'BswMSdClientServiceCurrentState'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMSdClientServiceCurrentState/BswMSdClientMethodsRef"!]
[!ELSEIF "$_srcName = 'BswMSdConsumedEventGroupCurrentState'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMSdConsumedEventGroupCurrentState/BswMSdConsumedEventGroupRef"!]
[!ELSEIF "$_srcName = 'BswMSdEventHandlerCurrentState'"!]
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMModeRequestSource/BswMSdEventHandlerCurrentState/BswMSdEventHandlerRef"!]
[!ELSEIF "$_srcName = 'BswMSwcModeNotification' or $_srcName = 'BswMSwcModeRequest' or $_srcName = 'BswMTimer'"!]
  [!VAR "g_Ret" = "@name"!]
[!ELSEIF "$_srcName = 'BswMWdgMRequestPartitionReset'"!]
  [!VAR "g_Ret" = "node:name(node:ref(BswMModeRequestSource/BswMWdgMRequestPartitionReset/BswMWdgMRequestPartitionResetRef))"!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Determine Port InitValue (context = BswMModeRequestPort node, sets g_Ret) --- */!]
[!MACRO "BswM_GetPortInitVal", "_srcName"="", "_rawInit"="", "_refPath"="", "_grp"="", "_mode"=""!]
[!NOCODE!]
[!VAR "_srcName" = "''"!]
[!LOOP "BswMModeRequestSource/*/*"!][!VAR "_srcName" = "@name"!][!ENDLOOP!]
[!IF "$_srcName = 'BswMLinScheduleIndication' or $_srcName = 'BswMLinScheduleEndNotification'"!]
  [!VAR "g_Ret" = "'0'"!]
[!ELSEIF "$_srcName = 'BswMUserConditionRequest'"!]
  [!VAR "g_Ret" = "''"!]
[!ELSEIF "$_srcName = 'BswMWdgMRequestPartitionReset'"!]
  [!VAR "g_Ret" = "'FALSE'"!]
[!ELSEIF "$_srcName = 'BswMSwcModeNotification'"!]
  [!IF "node:exists(BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef)"!]
    [!VAR "_refPath" = "BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef"!]
    [!CALL "BswM_PrevSeg", "p" = "$_refPath"!]
    [!VAR "_grp" = "$g_Ret"!]
    [!CALL "BswM_LastSeg", "p" = "$_refPath"!]
    [!VAR "_mode" = "$g_Ret"!]
    [!VAR "g_Ret" = "concat('RTE_MODE_', $_grp, '_', $_mode)"!]
  [!ELSE!]
    [!VAR "g_Ret" = "'0'"!]
  [!ENDIF!]
[!ELSEIF "$_srcName = 'BswMSwcModeRequest'"!]
  [!IF "node:exists(BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef)"!]
    [!CALL "BswM_LastSeg", "p" = "BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef"!]
  [!ELSEIF "node:exists(BswMModeInitValue/BswMCompuScaleModeValue/BswMCompuConstText)"!]
    [!VAR "g_Ret" = "BswMModeInitValue/BswMCompuScaleModeValue/BswMCompuConstText"!]
  [!ELSE!]
    [!VAR "g_Ret" = "'0'"!]
  [!ENDIF!]
[!ELSE!]
  [!VAR "_rawInit" = "''"!]
  [!IF "node:exists(BswMModeInitValue/BswMBswModeInitValue/BswMBswModeInitValueMode)"!]
    [!VAR "_rawInit" = "BswMModeInitValue/BswMBswModeInitValue/BswMBswModeInitValueMode"!]
  [!ELSEIF "node:exists(BswMModeInitValue/BswMCompuScaleModeValue/BswMCompuConstText)"!]
    [!VAR "_rawInit" = "BswMModeInitValue/BswMCompuScaleModeValue/BswMCompuConstText"!]
  [!ENDIF!]
  [!IF "$_srcName = 'BswMGenericRequest'"!]
    [!IF "$_rawInit != ''"!][!VAR "g_Ret" = "concat('BSWM_GENERICVALUE_', @name, '_', $_rawInit)"!][!ELSE!][!VAR "g_Ret" = "'0'"!][!ENDIF!]
  [!ELSEIF "$_srcName = 'BswMJ1939DcmBroadcastStatus' and $_rawInit = 'BSWM_J1939_BROADCAST_ENABLED'"!]
    [!VAR "g_Ret" = "'0xFFFFu'"!]
  [!ELSEIF "$_rawInit != ''"!]
    [!VAR "g_Ret" = "$_rawInit"!]
  [!ELSE!]
    [!VAR "g_Ret" = "'0'"!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Recursively mark used LogicalExpressions, ModeConditions, and ModeRequestPorts --- */!]
[!MACRO "BswM_MarkExprUsed", "lePath"="", "_leName"="", "_argRef"="", "_cName"="", "_mp"="", "_mpName"=""!]
[!NOCODE!]
[!IF "node:exists(node:ref($lePath))"!]
  [!VAR "_leName" = "node:name(node:ref($lePath))"!]
  [!IF "not(contains($g_UsedLESet, concat('~', $_leName, '~')))"!]
    [!VAR "g_UsedLESet" = "concat($g_UsedLESet, '~', $_leName, '~')"!]
    [!LOOP "node:ref($lePath)/BswMArgumentRef/*"!]
      [!VAR "_argRef" = "."!]
      [!IF "node:exists(node:ref($_argRef)/BswMConditionType)"!]
        [!VAR "_cName" = "node:name(node:ref($_argRef))"!]
        [!IF "not(contains($g_UsedCondSet, concat('~', $_cName, '~')))"!]
          [!VAR "g_UsedCondSet" = "concat($g_UsedCondSet, '~', $_cName, '~')"!]
          [!IF "node:exists(node:ref($_argRef)/BswMConditionMode)"!]
            [!VAR "_mp" = "node:ref($_argRef)/BswMConditionMode"!]
            [!IF "node:exists(node:ref($_mp))"!]
              [!VAR "_mpName" = "node:name(node:ref($_mp))"!]
              [!IF "not(contains($g_UsedPortSet, concat('~', $_mpName, '~')))"!]
                [!VAR "g_UsedPortSet" = "concat($g_UsedPortSet, '~', $_mpName, '~')"!]
              [!ENDIF!]
            [!ENDIF!]
          [!ENDIF!]
        [!ENDIF!]
      [!ELSE!]
        [!CALL "BswM_MarkExprUsed", "lePath" = "$_argRef"!]
      [!ENDIF!]
    [!ENDLOOP!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Recursively mark used ActionList and its items/actions/nested rules --- */!]
[!MACRO "BswM_MarkActionListUsed", "alPath"="", "_alName"="", "_itemRef"="", "_actName"=""!]
[!NOCODE!]
[!IF "node:exists(node:ref($alPath))"!]
  [!VAR "_alName" = "node:name(node:ref($alPath))"!]
  [!IF "not(contains($g_UsedALSet, concat('~', $_alName, '~')))"!]
    [!VAR "g_UsedALSet" = "concat($g_UsedALSet, '~', $_alName, '~')"!]
    [!LOOP "node:ref($alPath)/BswMActionListItem/*"!]
      [!VAR "_itemRef" = "BswMActionListItemRef"!]
      [!IF "node:exists(node:ref($_itemRef))"!]
        [!IF "node:exists(node:ref($_itemRef)/BswMActionListExecution)"!]
          [!CALL "BswM_MarkActionListUsed", "alPath" = "$_itemRef"!]
        [!ELSEIF "node:exists(node:ref($_itemRef)/BswMRuleExpressionRef)"!]
          [!CALL "BswM_MarkRuleUsed", "rulePath" = "$_itemRef"!]
        [!ELSEIF "node:exists(node:ref($_itemRef)/BswMAvailableActions)"!]
          [!VAR "_actName" = "node:name(node:ref($_itemRef))"!]
          [!IF "not(contains($g_UsedActionSet, concat('~', $_actName, '~')))"!]
            [!VAR "g_UsedActionSet" = "concat($g_UsedActionSet, '~', $_actName, '~')"!]
          [!ENDIF!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Mark used Rule, its Expression, and its True/False ActionLists --- */!]
[!MACRO "BswM_MarkRuleUsed", "rulePath"="", "_rName"="", "_le"="", "_alT"="", "_alF"=""!]
[!NOCODE!]
[!IF "node:exists(node:ref($rulePath))"!]
  [!VAR "_rName" = "node:name(node:ref($rulePath))"!]
  [!IF "not(contains($g_UsedRuleSet, concat('~', $_rName, '~')))"!]
    [!VAR "g_UsedRuleSet" = "concat($g_UsedRuleSet, '~', $_rName, '~')"!]
    [!IF "node:exists(node:ref($rulePath)/BswMRuleExpressionRef)"!]
      [!VAR "_le" = "node:ref($rulePath)/BswMRuleExpressionRef"!]
      [!CALL "BswM_MarkExprUsed", "lePath" = "$_le"!]
    [!ENDIF!]
    [!IF "node:exists(node:ref($rulePath)/BswMRuleTrueActionList)"!]
      [!VAR "_alT" = "node:ref($rulePath)/BswMRuleTrueActionList"!]
      [!CALL "BswM_MarkActionListUsed", "alPath" = "$_alT"!]
    [!ENDIF!]
    [!IF "node:exists(node:ref($rulePath)/BswMRuleFalseActionList)"!]
      [!VAR "_alF" = "node:ref($rulePath)/BswMRuleFalseActionList"!]
      [!CALL "BswM_MarkActionListUsed", "alPath" = "$_alF"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Recursively collect ModeRequestPort names referenced by a LogicalExpression --- */!]
[!MACRO "BswM_CollectExprPorts", "lePath"="", "_argRef"="", "_mp"="", "_mpName"=""!]
[!NOCODE!]
[!IF "node:exists(node:ref($lePath))"!]
  [!LOOP "node:ref($lePath)/BswMArgumentRef/*"!]
    [!VAR "_argRef" = "."!]
    [!IF "node:exists(node:ref($_argRef)/BswMConditionType)"!]
      [!IF "node:exists(node:ref($_argRef)/BswMConditionMode)"!]
        [!VAR "_mp" = "node:ref($_argRef)/BswMConditionMode"!]
        [!IF "node:exists(node:ref($_mp))"!]
          [!VAR "_mpName" = "node:name(node:ref($_mp))"!]
          [!IF "not(contains($g_TmpExprPorts, concat('~', $_mpName, '~')))"!]
            [!VAR "g_TmpExprPorts" = "concat($g_TmpExprPorts, '~', $_mpName, '~')"!]
          [!ENDIF!]
        [!ENDIF!]
      [!ENDIF!]
    [!ELSE!]
      [!CALL "BswM_CollectExprPorts", "$_argRef"!]
    [!ENDIF!]
  [!ENDLOOP!]
[!ENDIF!]
[!ENDNOCODE!]
[!ENDMACRO!]

[!/* --- Helper: Check if a LogicalExpression has side effect possibility (PRQA 3415) --- */!]
[!/* Matches BswMLogicalExpressionData.hasSideEffectPossibility() */!]
[!MACRO "BswM_CheckSideEffect", "lePath"="", "_cnt"="0", "_argRef"="", "_portRef"="", "_srcName"=""!][!NOCODE!]
[!IF "node:exists(node:ref($lePath))"!]
  [!VAR "_cnt" = "num:i(count(node:ref($lePath)/BswMArgumentRef/*))"!]
  [!IF "num:i($_cnt) > 1"!]
    [!LOOP "node:ref($lePath)/BswMArgumentRef/*"!]
      [!VAR "_argRef" = "."!]
      [!IF "$@index = 0"!]
        [!IF "not(node:exists(node:ref($_argRef)/BswMConditionType))"!]
          [!CALL "BswM_CheckSideEffect", "$_argRef"!]
        [!ENDIF!]
      [!ELSE!]
        [!IF "not(node:exists(node:ref($_argRef)/BswMConditionType))"!]
          [!VAR "g_TmpHasSideEffect" = "'true'"!]
        [!ELSEIF "node:exists(node:ref($_argRef)/BswMConditionMode)"!]
          [!VAR "_portRef" = "node:ref($_argRef)/BswMConditionMode"!]
          [!VAR "_srcName" = "''"!]
          [!LOOP "node:ref($_portRef)/BswMModeRequestSource/*/*"!][!VAR "_srcName" = "@name"!][!ENDLOOP!]
          [!IF "$_srcName = 'BswMUserConditionRequest'"!]
            [!VAR "g_TmpHasSideEffect" = "'true'"!]
          [!ENDIF!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Render a LogicalExpression C condition string --- */!]
[!/* Matches BswMLogicalExpressionData.buildString(false) and BswMLogicalConditionData.toString() */!]
[!MACRO "BswM_RenderLogicalExpr", "lePath"="", "_cnt"="0", "_op"="", "_opStr"="", "_argRef"="", "_condType"="", "_portRef"="", "_portName"="", "_varExpr"="", "_reqMode"="", "_srcName"="", "_valRef"="", "_grp"="", "_mode"=""!][!//
[!IF "node:exists(node:ref($lePath))"!][!//
[!VAR "_cnt" = "num:i(count(node:ref($lePath)/BswMArgumentRef/*))"!][!//
[!VAR "_op" = "node:fallback(node:ref($lePath)/BswMLogicalOperator, 'BSWM_AND')"!][!//
[!IF "$_op = 'BSWM_OR'"!][!VAR "_opStr" = "' || '"!][!//
[!ELSEIF "$_op = 'BSWM_XOR'"!][!VAR "_opStr" = "' ^ '"!][!//
[!ELSE!][!VAR "_opStr" = "' && '"!][!ENDIF!][!//
[!IF "num:i($_cnt) > 1"!][!IF "$_op = 'BSWM_NAND'"!](!([!ELSEIF "$_op = 'BSWM_XOR'"!](([!ELSE!]([!ENDIF!][!ENDIF!][!//
[!LOOP "node:ref($lePath)/BswMArgumentRef/*"!][!//
[!IF "$@index > 0"!][!"$_opStr"!][!ENDIF!][!//
[!VAR "_argRef" = "."!][!//
[!IF "$_op = 'BSWM_XOR'"!]([!ENDIF!][!//
[!IF "node:exists(node:ref($_argRef)/BswMConditionType)"!][!//
[!VAR "_condType" = "node:ref($_argRef)/BswMConditionType"!][!//
[!VAR "_portRef" = "node:ref($_argRef)/BswMConditionMode"!][!//
[!VAR "_portName" = "node:name(node:ref($_portRef))"!][!//
[!CALL "BswM_MapGet", "mapStr" = "$g_PortVarExprMap", "key" = "$_portName"!][!//
[!VAR "_varExpr" = "$g_Ret"!][!//
[!VAR "_srcName" = "''"!][!//
[!LOOP "node:ref($_portRef)/BswMModeRequestSource/*/*"!][!VAR "_srcName" = "@name"!][!ENDLOOP!][!//
[!VAR "_reqMode" = "''"!][!//
[!IF "node:exists(node:ref($_argRef)/BswMConditionValue/BswMBswMode/BswMBswRequestedMode)"!][!//
[!VAR "_reqMode" = "node:ref($_argRef)/BswMConditionValue/BswMBswMode/BswMBswRequestedMode"!][!//
[!IF "num:isnumber($_reqMode) and not(contains($_reqMode, '.')) and not(starts-with($_reqMode, '0x'))"!][!//
[!VAR "_reqMode" = "concat($_reqMode, 'u')"!][!//
[!ENDIF!][!//
[!ELSEIF "node:exists(node:ref($_argRef)/BswMConditionValue/BswMModeDeclaration/BswMModeValueRef)"!][!//
[!VAR "_valRef" = "node:ref($_argRef)/BswMConditionValue/BswMModeDeclaration/BswMModeValueRef"!][!//
[!CALL "BswM_LastSeg", "p" = "$_valRef"!][!//
[!VAR "_mode" = "$g_Ret"!][!//
[!IF "$_srcName = 'BswMSwcModeNotification'"!][!//
[!CALL "BswM_PrevSeg", "p" = "$_valRef"!][!//
[!VAR "_grp" = "$g_Ret"!][!//
[!VAR "_reqMode" = "concat('RTE_MODE_', $_grp, '_', $_mode)"!][!//
[!ELSE!][!//
[!VAR "_reqMode" = "$_mode"!][!//
[!ENDIF!][!//
[!ENDIF!][!//
[!IF "$_srcName = 'BswMDcmApplicationUpdatedIndication' or $_srcName = 'BswMDoIPIntSetChannelReady' or $_srcName = 'BswMDoIPSetChannelReady'"!][!//
[!VAR "_reqMode" = "'TRUE'"!][!//
[!ELSEIF "$_srcName = 'BswMGenericRequest'"!][!//
[!VAR "_reqMode" = "concat('BSWM_GENERICVALUE_', $_portName, '_', $_reqMode)"!][!//
[!ENDIF!][!//
([!"$_varExpr"!][!IF "$_condType = 'BSWM_EQUALS'"!] == [!ELSE!] != [!ENDIF!][!"$_reqMode"!])[!//
[!ELSE!][!//
[!CALL "BswM_RenderLogicalExpr", "$_argRef"!][!//
[!ENDIF!][!//
[!IF "$_op = 'BSWM_XOR'"!] ? 1u : 0u)[!ENDIF!][!//
[!ENDLOOP!][!//
[!IF "num:i($_cnt) > 1"!][!IF "$_op = 'BSWM_NAND'"!]))[!ELSEIF "$_op = 'BSWM_XOR'"!]) != 0u)[!ELSE!])[!ENDIF!][!ENDIF!][!//
[!ENDIF!][!//
[!ENDMACRO!]

[!/* ============================================================================
 *  Main Initialization Macro: BswM_InitModel
 * ============================================================================ */!]
[!MACRO "BswM_InitModel"!][!NOCODE!]
[!IF "not(var:defined('g_ModelInitialized'))"!]
[!VAR "g_ModelInitialized" = "'true'"!]
[!VAR "g_Ret" = "''"!]
[!SELECT "as:modconf('BswM')[1]"!]

[!/* --- 1. General & Cross-Module Config --- */!]
[!VAR "g_BswMConfigPath" = "node:path(BswMConfig/*[1])"!]
[!IF "count(BswMConfig/*) > 1"!][!VAR "g_MultiPartition" = "'true'"!][!ELSE!][!VAR "g_MultiPartition" = "'false'"!][!ENDIF!]
[!VAR "g_PartitionName" = "'BSWM_SINGLEPARTITION'"!]
[!VAR "g_IsPreCompile" = "'true'"!]
[!VAR "g_MainFunctionPeriod" = "node:fallback(BswMGeneral/BswMMainFunctionPeriod, 0.01)"!]
[!IF "node:exists(BswMGeneral/BswMRuleControlEnabled) and (BswMGeneral/BswMRuleControlEnabled = 'true')"!][!VAR "g_RuleControlEnabled" = "'true'"!][!ELSE!][!VAR "g_RuleControlEnabled" = "'false'"!][!ENDIF!]
[!VAR "g_SearchAlgorithm" = "node:fallback(BswMGeneral/BswMActionListQueueSearchAlgorithm, 'LINEAR_SEARCH')"!]
[!IF "not(node:exists(BswMGeneral/BswMDevErrorDetect)) or (BswMGeneral/BswMDevErrorDetect = 'true')"!][!VAR "g_DevErrorDetect" = "'true'"!][!ELSE!][!VAR "g_DevErrorDetect" = "'false'"!][!ENDIF!]
[!IF "not(node:exists(BswMGeneral/BswMModeCheck)) or (BswMGeneral/BswMModeCheck = 'true')"!][!VAR "g_ModeCheck" = "'true'"!][!ELSE!][!VAR "g_ModeCheck" = "'false'"!][!ENDIF!]
[!IF "node:exists(BswMGeneral/BswMVersionInfoApi) and (BswMGeneral/BswMVersionInfoApi = 'true')"!][!VAR "g_VersionInfoApi" = "'true'"!][!ELSE!][!VAR "g_VersionInfoApi" = "'false'"!][!ENDIF!]

[!/* ComM Cross-Module */!]
[!IF "node:exists(BswMGeneral/BswMComMEnabled) and (BswMGeneral/BswMComMEnabled = 'true')"!][!VAR "g_ComMEnabled" = "'true'"!][!ELSE!][!VAR "g_ComMEnabled" = "'false'"!][!ENDIF!]
[!VAR "g_ComMPncSupport" = "'false'"!]
[!VAR "g_ComMInitiateReset" = "'false'"!]
[!VAR "g_MaxChannelId" = "num:i(0)"!]
[!IF "node:exists(as:modconf('ComM')[1])"!]
  [!SELECT "as:modconf('ComM')[1]"!]
    [!IF "$g_ComMEnabled = 'true' and node:exists(ComMGeneral/ComMPncSupport) and (ComMGeneral/ComMPncSupport = 'true')"!]
      [!VAR "g_ComMPncSupport" = "'true'"!]
    [!ENDIF!]
    [!IF "$g_ComMEnabled = 'true' and node:exists(ComMGeneral/ComMResetAfterForcingNoComm) and (ComMGeneral/ComMResetAfterForcingNoComm = 'true')"!]
      [!VAR "g_ComMInitiateReset" = "'true'"!]
    [!ENDIF!]
    [!VAR "_cnt" = "num:i(0)"!]
    [!LOOP "ComMConfigSet/*/ComMChannel/*"!]
      [!VAR "_cnt" = "num:i($_cnt + 1)"!]
      [!IF "node:exists(ComMChannelId)"!]
        [!IF "num:i(ComMChannelId) + 1 > num:i($g_MaxChannelId)"!]
          [!VAR "g_MaxChannelId" = "num:i(num:i(ComMChannelId) + 1)"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "num:i($_cnt) > num:i($g_MaxChannelId)"!][!VAR "g_MaxChannelId" = "num:i($_cnt)"!][!ENDIF!]
  [!ENDSELECT!]
[!ENDIF!]

[!/* EcuM Cross-Module */!]
[!VAR "g_EcuMModeHandling" = "'false'"!]
[!VAR "g_MaxWakeupSrcId" = "num:i(0)"!]
[!IF "node:exists(as:modconf('EcuM')[1])"!]
  [!SELECT "as:modconf('EcuM')[1]"!]
    [!IF "node:exists(EcuMFlexGeneral/EcuMModeHandling) and (EcuMFlexGeneral/EcuMModeHandling = 'true')"!]
      [!VAR "g_EcuMModeHandling" = "'true'"!]
    [!ENDIF!]
    [!VAR "_cnt" = "num:i(0)"!]
    [!LOOP "EcuMConfiguration/*/EcuMCommonConfiguration/EcuMWakeupSource/*"!]
      [!VAR "_cnt" = "num:i($_cnt + 1)"!]
      [!IF "node:exists(EcuMWakeupSourceId)"!]
        [!IF "num:i(EcuMWakeupSourceId) + 1 > num:i($g_MaxWakeupSrcId)"!]
          [!VAR "g_MaxWakeupSrcId" = "num:i(num:i(EcuMWakeupSourceId) + 1)"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "num:i($_cnt) > num:i($g_MaxWakeupSrcId)"!][!VAR "g_MaxWakeupSrcId" = "num:i($_cnt)"!][!ENDIF!]
  [!ENDSELECT!]
[!ENDIF!]

[!/* vSet & EcuC Platform Defines */!]
[!VAR "g_DummyKind" = "'SelfAssignment'"!]
[!VAR "g_BitOrder" = "'LSB_to_MSB'"!]
[!VAR "g_AtomicBitAccess" = "'false'"!]
[!VAR "g_AtomicVarAccess" = "'Atomic32BitAccess'"!]
[!IF "node:exists(as:modconf('vSet')[1])"!]
  [!IF "node:exists(as:modconf('vSet')[1]/vSetGeneral/vSetDummyStatementKind)"!]
    [!VAR "g_DummyKind" = "as:modconf('vSet')[1]/vSetGeneral/vSetDummyStatementKind"!]
  [!ENDIF!]
  [!IF "node:exists(as:modconf('vSet')[1]/vSetPlatform/vSetBitOrder)"!]
    [!VAR "g_BitOrder" = "as:modconf('vSet')[1]/vSetPlatform/vSetBitOrder"!]
  [!ENDIF!]
[!ENDIF!]
[!IF "node:exists(as:modconf('EcuC')[1]/EcucGeneral)"!]
  [!SELECT "as:modconf('EcuC')[1]/EcucGeneral"!]
    [!IF "node:exists(AtomicBitAccessInBitfield)"!][!VAR "g_AtomicBitAccess" = "AtomicBitAccessInBitfield"!][!ENDIF!]
    [!IF "node:exists(AtomicVariableAccess)"!][!VAR "g_AtomicVarAccess" = "AtomicVariableAccess"!][!ENDIF!]
  [!ENDSELECT!]
[!ENDIF!]

[!/* --- 2. Reachability Analysis (Rules, ActionLists, Actions, LEs, Ports) --- */!]
[!VAR "g_UsedRuleSet" = "''"!]
[!VAR "g_UsedALSet" = "''"!]
[!VAR "g_UsedActionSet" = "''"!]
[!VAR "g_UsedLESet" = "''"!]
[!VAR "g_UsedCondSet" = "''"!]
[!VAR "g_UsedPortSet" = "''"!]

[!/* 2a. InitActionLists */!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMInitActionListRef/*"!]
  [!CALL "BswM_MarkActionListUsed", "alPath" = "."!]
[!ENDLOOP!]

[!/* 2b. Non-nested Rules */!]
[!LOOP "BswMConfig/*[1]/BswMArbitration/BswMRule/*"!]
  [!IF "node:exists(BswMNestedExecutionOnly) and (BswMNestedExecutionOnly = 'true')"!][!VAR "_nested" = "'true'"!][!ELSE!][!VAR "_nested" = "'false'"!][!ENDIF!]
  [!IF "$g_RuleControlEnabled = 'false' and (node:fallback(BswMRuleInitState, 'BSWM_FALSE') = 'BSWM_DEACTIVATED')"!][!VAR "_deact" = "'true'"!][!ELSE!][!VAR "_deact" = "'false'"!][!ENDIF!]
  [!IF "$_nested = 'false' and $_deact = 'false'"!]
    [!CALL "BswM_MarkRuleUsed", "rulePath" = "node:path(.)"!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* 2c. UserCallout with BswMCreateCallout = true are always used in PreCompile */!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMAction/*"!]
  [!IF "node:exists(BswMAvailableActions/BswMUserCallout) and (node:fallback(BswMAvailableActions/BswMUserCallout/BswMCreateCallout, 'false') = 'true')"!]
    [!VAR "_an" = "@name"!]
    [!IF "not(contains($g_UsedActionSet, concat('~', $_an, '~')))"!]
      [!VAR "g_UsedActionSet" = "concat($g_UsedActionSet, '~', $_an, '~')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* 2d. ModeRequestPorts referenced by GenericModeSwitch and TimerControl */!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMAction/*"!]
  [!VAR "_an" = "@name"!]
  [!IF "contains($g_UsedActionSet, concat('~', $_an, '~'))"!]
    [!IF "node:exists(BswMAvailableActions/BswMGenericModeSwitch/BswMGenericRequestRef)"!]
      [!VAR "_mp" = "BswMAvailableActions/BswMGenericModeSwitch/BswMGenericRequestRef"!]
      [!IF "node:exists(node:ref($_mp))"!]
        [!VAR "_mpn" = "node:name(node:ref($_mp))"!]
        [!IF "not(contains($g_UsedPortSet, concat('~', $_mpn, '~')))"!][!VAR "g_UsedPortSet" = "concat($g_UsedPortSet, '~', $_mpn, '~')"!][!ENDIF!]
      [!ENDIF!]
    [!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMTimerControl/BswMTimerRef)"!]
      [!VAR "_mp" = "BswMAvailableActions/BswMTimerControl/BswMTimerRef"!]
      [!IF "node:exists(node:ref($_mp))"!]
        [!VAR "_mpn" = "node:name(node:ref($_mp))"!]
        [!IF "not(contains($g_UsedPortSet, concat('~', $_mpn, '~')))"!][!VAR "g_UsedPortSet" = "concat($g_UsedPortSet, '~', $_mpn, '~')"!][!ENDIF!]
      [!ENDIF!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* --- 3. Sort Used ActionLists (Priority DESC, Name ASC) --- */!]
[!VAR "_alSortList" = "''"!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMActionList/*"!]
  [!VAR "_an" = "@name"!]
  [!IF "contains($g_UsedALSet, concat('~', $_an, '~'))"!]
    [!VAR "_prio" = "num:i(node:fallback(BswMActionListPriority, 0))"!]
    [!VAR "_pkey" = "num:i(900000000 - num:i($_prio))"!]
    [!VAR "_alSortList" = "concat($_alSortList, $_pkey, '::', $_an, '~')"!]
  [!ENDIF!]
[!ENDLOOP!]

[!VAR "g_ALNames" = "''"!]
[!VAR "g_ALIdMap" = "''"!]
[!VAR "g_ALCount" = "num:i(0)"!]
[!LOOP "text:order(text:split($_alSortList, '~'))"!]
  [!VAR "_alName" = "substring-after(., '::')"!]
  [!VAR "g_ALNames" = "concat($g_ALNames, $_alName, '~')"!]
  [!VAR "g_ALIdMap" = "concat($g_ALIdMap, '~', $_alName, '::=', $g_ALCount, '~')"!]
  [!VAR "g_ALCount" = "num:i($g_ALCount + 1)"!]
[!ENDLOOP!]

[!/* Init ActionLists sorted by Priority DESC, Name ASC */!]
[!VAR "_initAlSortList" = "''"!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMInitActionListRef/*"!]
  [!SELECT "node:ref(.)"!]
    [!VAR "_prio" = "num:i(node:fallback(BswMActionListPriority, 0))"!]
    [!VAR "_pkey" = "num:i(900000000 - num:i($_prio))"!]
    [!VAR "_initAlSortList" = "concat($_initAlSortList, $_pkey, '::', @name, '~')"!]
  [!ENDSELECT!]
[!ENDLOOP!]
[!VAR "g_InitALNames" = "''"!]
[!LOOP "text:order(text:split($_initAlSortList, '~'))"!]
  [!VAR "g_InitALNames" = "concat($g_InitALNames, substring-after(., '::'), '~')"!]
[!ENDLOOP!]

[!/* --- 4. Sort Used Rules (Priority DESC, Name ASC) --- */!]
[!VAR "_ruleSortList" = "''"!]
[!LOOP "BswMConfig/*[1]/BswMArbitration/BswMRule/*"!]
  [!VAR "_rn" = "@name"!]
  [!IF "contains($g_UsedRuleSet, concat('~', $_rn, '~'))"!]
    [!VAR "_pT" = "num:i(0)"!]
    [!VAR "_pF" = "num:i(0)"!]
    [!IF "node:exists(BswMRuleTrueActionList) and node:exists(node:ref(BswMRuleTrueActionList))"!]
      [!VAR "_pT" = "num:i(node:fallback(node:ref(BswMRuleTrueActionList)/BswMActionListPriority, 0))"!]
    [!ENDIF!]
    [!IF "node:exists(BswMRuleFalseActionList) and node:exists(node:ref(BswMRuleFalseActionList))"!]
      [!VAR "_pF" = "num:i(node:fallback(node:ref(BswMRuleFalseActionList)/BswMActionListPriority, 0))"!]
    [!ENDIF!]
    [!VAR "_rPrio" = "$_pF"!]
    [!IF "num:i($_pT) < num:i($_pF)"!][!VAR "_rPrio" = "$_pT"!][!ENDIF!]
    [!VAR "_pkey" = "num:i(900000000 - num:i($_rPrio))"!]
    [!VAR "_ruleSortList" = "concat($_ruleSortList, $_pkey, '::', $_rn, '~')"!]
  [!ENDIF!]
[!ENDLOOP!]

[!VAR "g_RuleNames" = "''"!]
[!VAR "g_RuleIdMap" = "''"!]
[!VAR "g_RuleCount" = "num:i(0)"!]
[!VAR "g_AnyRuleTriggered" = "'false'"!]
[!VAR "g_AllRuleInitSame" = "'true'"!]
[!VAR "g_CommonRuleInit" = "''"!]
[!LOOP "text:order(text:split($_ruleSortList, '~'))"!]
  [!VAR "_rName" = "substring-after(., '::')"!]
  [!VAR "g_RuleNames" = "concat($g_RuleNames, $_rName, '~')"!]
  [!VAR "g_RuleIdMap" = "concat($g_RuleIdMap, '~', $_rName, '::=', $g_RuleCount, '~')"!]
  [!VAR "g_RuleCount" = "num:i($g_RuleCount + 1)"!]
[!ENDLOOP!]

[!/* Compute g_AnyRuleTriggered & g_AllRuleInitSame */!]
[!LOOP "text:split($g_RuleNames, '~')"!]
  [!VAR "_rn" = "."!]
  [!SELECT "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]"!]
    [!VAR "_initSt" = "node:fallback(BswMRuleInitState, 'BSWM_FALSE')"!]
    [!IF "$g_CommonRuleInit = ''"!][!VAR "g_CommonRuleInit" = "$_initSt"!]
    [!ELSEIF "$g_CommonRuleInit != $_initSt"!][!VAR "g_AllRuleInitSame" = "'false'"!][!ENDIF!]
    [!IF "node:exists(BswMRuleTrueActionList) and (node:ref(BswMRuleTrueActionList)/BswMActionListExecution = 'BSWM_TRIGGER')"!]
      [!VAR "g_AnyRuleTriggered" = "'true'"!]
    [!ENDIF!]
    [!IF "node:exists(BswMRuleFalseActionList) and (node:ref(BswMRuleFalseActionList)/BswMActionListExecution = 'BSWM_TRIGGER')"!]
      [!VAR "g_AnyRuleTriggered" = "'true'"!]
    [!ENDIF!]
  [!ENDSELECT!]
[!ENDLOOP!]

[!/* HandleSizeType matching BswMDataAccess.getHandleSizeType() */!]
[!VAR "_maxHandle" = "$g_RuleCount"!]
[!IF "num:i($g_ALCount) > num:i($_maxHandle)"!][!VAR "_maxHandle" = "$g_ALCount"!][!ENDIF!]
[!IF "num:i($_maxHandle) < 255"!][!VAR "g_HandleSizeType" = "'uint8'"!]
[!ELSEIF "num:i($_maxHandle) < 65535"!][!VAR "g_HandleSizeType" = "'uint16'"!]
[!ELSE!][!VAR "g_HandleSizeType" = "'uint32'"!][!ENDIF!]

[!/* --- 5. Analyze Used Action Flags, Callouts, and Includes --- */!]
[!VAR "g_UseRuleHandler" = "'false'"!]
[!VAR "g_UseTimerControl" = "'false'"!]
[!VAR "g_UseCom" = "'false'"!]
[!VAR "g_UsePduR" = "'false'"!]
[!VAR "g_UseNm" = "'false'"!]
[!VAR "g_UseDem" = "'false'"!]
[!VAR "g_UseIdsM" = "'false'"!]
[!VAR "g_UseJ1939Rm" = "'false'"!]
[!VAR "g_UseRteSwitch" = "'false'"!]
[!VAR "g_UseRteModeReq" = "'false'"!]
[!VAR "g_UsedSwitchPortSet" = "''"!]
[!VAR "g_UsedRteModeReqPortSet" = "''"!]
[!VAR "g_CfgIncludeList" = "''"!]
[!VAR "g_UserIncludeList" = "''"!]
[!VAR "g_CalloutSortList" = "''"!]
[!VAR "g_CalloutCodeMap" = "''"!]
[!VAR "g_CalloutProtoMap" = "''"!]

[!/* Check ActionListItems for RuleHandler and ReportToDem */!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMActionList/*"!]
  [!IF "contains($g_UsedALSet, concat('~', @name, '~'))"!]
    [!LOOP "BswMActionListItem/*"!]
      [!IF "node:exists(BswMReportFailToDemRef)"!][!VAR "g_UseDem" = "'true'"!][!ENDIF!]
      [!IF "node:exists(node:ref(BswMActionListItemRef)/BswMRuleExpressionRef)"!]
        [!VAR "g_UseRuleHandler" = "'true'"!]
      [!ENDIF!]
    [!ENDLOOP!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* Check BswMGeneral/BswMUserIncludeFiles */!]
[!IF "node:exists(BswMGeneral/BswMUserIncludeFiles)"!]
  [!LOOP "BswMGeneral/BswMUserIncludeFiles/BswMUserIncludeFile/*"!]
    [!IF ". != '' and not(contains(concat('~', $g_UserIncludeList), concat('~', ., '~')))"!]
      [!VAR "g_UserIncludeList" = "concat($g_UserIncludeList, ., '~')"!]
    [!ENDIF!]
  [!ENDLOOP!]
[!ENDIF!]

[!/* Check all BswMAction containers */!]
[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMAction/*"!]
  [!VAR "_an" = "@name"!]
  [!IF "node:exists(BswMAvailableActions/BswMUserCallout/BswMUserIncludeFile)"!]
    [!VAR "_inc" = "BswMAvailableActions/BswMUserCallout/BswMUserIncludeFile"!]
    [!IF "$_inc != '' and not(contains(concat('~', $g_UserIncludeList), concat('~', $_inc, '~')))"!]
      [!VAR "g_UserIncludeList" = "concat($g_UserIncludeList, $_inc, '~')"!]
    [!ENDIF!]
  [!ENDIF!]
  [!IF "contains($g_UsedActionSet, concat('~', $_an, '~'))"!]
    [!IF "node:exists(BswMAvailableActions/BswMPduGroupSwitch) or node:exists(BswMAvailableActions/BswMDeadlineMonitoringControl) or node:exists(BswMAvailableActions/BswMTriggerIPduSend) or node:exists(BswMAvailableActions/BswMSwitchIPduMode)"!]
      [!VAR "g_UseCom" = "'true'"!]
    [!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMPduRouterControl)"!][!VAR "g_UsePduR" = "'true'"!][!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMNMControl)"!][!VAR "g_UseNm" = "'true'"!][!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMTimerControl)"!][!VAR "g_UseTimerControl" = "'true'"!][!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMIdsMBlockStateChangeRequest)"!][!VAR "g_UseIdsM" = "'true'"!][!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMJ1939RmStateSwitch)"!][!VAR "g_UseJ1939Rm" = "'true'"!][!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMRteSwitch)"!]
      [!VAR "g_UseRteSwitch" = "'true'"!]
      [!VAR "_spName" = "node:name(node:ref(BswMAvailableActions/BswMRteSwitch/BswMRteSwitchPortRef))"!]
      [!IF "not(contains($g_UsedSwitchPortSet, concat('~', $_spName, '~')))"!]
        [!VAR "g_UsedSwitchPortSet" = "concat($g_UsedSwitchPortSet, '~', $_spName, '~')"!]
      [!ENDIF!]
    [!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMRteModeRequest)"!]
      [!VAR "g_UseRteModeReq" = "'true'"!]
      [!VAR "_rpName" = "node:name(node:ref(BswMAvailableActions/BswMRteModeRequest/BswMRteModeRequestPortRef))"!]
      [!IF "not(contains($g_UsedRteModeReqPortSet, concat('~', $_rpName, '~')))"!]
        [!VAR "g_UsedRteModeReqPortSet" = "concat($g_UsedRteModeReqPortSet, '~', $_rpName, '~')"!]
      [!ENDIF!]
    [!ENDIF!]
    [!IF "node:exists(BswMAvailableActions/BswMUserCallout) and (node:fallback(BswMAvailableActions/BswMUserCallout/BswMCreateCallout, 'false') = 'true')"!]
      [!IF "node:exists(BswMAvailableActions/BswMUserCallout/BswMUserIncludeFile)"!]
        [!VAR "_inc" = "BswMAvailableActions/BswMUserCallout/BswMUserIncludeFile"!]
        [!IF "$_inc != '' and not(contains(concat('~', $g_CfgIncludeList), concat('~', $_inc, '~')))"!]
          [!VAR "g_CfgIncludeList" = "concat($g_CfgIncludeList, $_inc, '~')"!]
        [!ENDIF!]
      [!ENDIF!]
      [!VAR "_fnRaw" = "BswMAvailableActions/BswMUserCallout/BswMUserCalloutFunction"!]
      [!IF "contains($_fnRaw, $BSWM_LP) and contains($_fnRaw, $BSWM_RP)"!]
        [!VAR "_fnName" = "substring-before($_fnRaw, $BSWM_LP)"!]
        [!VAR "_fnArgs" = "substring-before(substring-after($_fnRaw, $BSWM_LP), $BSWM_RP)"!]
        [!IF "string-length($_fnArgs) > 0"!]
          [!VAR "_pl" = "text:replace(node:fallback(BswMAvailableActions/BswMUserCallout/BswMCalloutParameterList, ''), ';', ',')"!]
          [!IF "ends-with($_pl, ',')"!][!VAR "_pl" = "substring($_pl, 1, string-length($_pl) - 1)"!][!ENDIF!]
          [!VAR "_proto" = "concat($_fnName, $BSWM_LP, $_pl, $BSWM_RP)"!]
        [!ELSE!]
          [!VAR "_proto" = "concat($_fnName, $BSWM_LP, 'void', $BSWM_RP)"!]
        [!ENDIF!]
        [!IF "not(contains($g_CalloutProtoMap, concat('~', $_proto, '::=')))"!]
          [!VAR "g_CalloutSortList" = "concat($g_CalloutSortList, $_proto, '~')"!]
          [!VAR "g_CalloutProtoMap" = "concat($g_CalloutProtoMap, '~', $_proto, '::=', $_fnName, '~')"!]
          [!VAR "_ucode" = "node:fallback(BswMAvailableActions/BswMUserCallout/BswMUserCode, '')"!]
          [!VAR "g_CalloutCodeMap" = "concat($g_CalloutCodeMap, '~', $_proto, '::=', $_ucode, '~')"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]
[!VAR "g_CalloutProtos" = "''"!]
[!LOOP "text:order(text:split($g_CalloutSortList, '~'))"!]
  [!VAR "g_CalloutProtos" = "concat($g_CalloutProtos, ., '~')"!]
[!ENDLOOP!]

[!/* --- 6. ModeRequestPorts, Domain Grouping, InternalIds, Generic & Timer Defines --- */!]
[!VAR "g_UseNvMPort" = "'false'"!]
[!VAR "g_UseRteReceivePort" = "'false'"!]
[!VAR "g_HasImmediateSwcReq" = "'false'"!]
[!VAR "g_HasImmediateSwcNotif" = "'false'"!]
[!VAR "g_HasDeferredSwcReq" = "'false'"!]
[!VAR "g_HasDeferredSwcNotif" = "'false'"!]

[!VAR "g_PortDomainMap" = "''"!]
[!VAR "g_PortSrcNameMap" = "''"!]
[!VAR "g_PortExtIdMap" = "''"!]
[!VAR "g_PortInitValMap" = "''"!]
[!VAR "g_PortProcMap" = "''"!]
[!VAR "g_PortOnInitMap" = "''"!]
[!VAR "g_PortInternalIdMap" = "''"!]
[!VAR "g_PortVarExprMap" = "''"!]
[!VAR "g_PortSwcVarNameMap" = "''"!]
[!VAR "g_PortSwcVarTypeMap" = "''"!]
[!VAR "g_PortSwcGrpMap" = "''"!]
[!VAR "g_PortSwcProtoMap" = "''"!]

[!VAR "g_GenericPortNames" = "''"!]
[!VAR "g_GenericIdMap" = "''"!]
[!VAR "g_GenericValSortList" = "''"!]
[!VAR "g_GenericValMap" = "''"!]
[!VAR "g_TimerPortNames" = "''"!]

[!VAR "g_UsedPortNames" = "''"!]
[!VAR "g_UnusedImmediateSwcReqNames" = "''"!]
[!VAR "g_UnusedImmediateSwcNotifNames" = "''"!]
[!VAR "g_DeferredSwcReqNames" = "''"!]
[!VAR "g_DeferredSwcNotifNames" = "''"!]
[!VAR "g_ImmediateSwcReqNames" = "''"!]
[!VAR "g_ImmediateSwcNotifNames" = "''"!]

[!LOOP "BswMConfig/*[1]/BswMArbitration/BswMModeRequestPort/*"!]
  [!VAR "_pname" = "@name"!]
  [!VAR "_srcName" = "''"!]
  [!LOOP "BswMModeRequestSource/*/*"!][!VAR "_srcName" = "@name"!][!ENDLOOP!]
  [!CALL "BswM_GetDomainMeta", "srcName" = "$_srcName"!]
  [!VAR "_meta" = "$g_Ret"!]
  [!VAR "_domKey" = "text:split($_meta, '|')[2]"!]
  [!VAR "_proc" = "node:fallback(BswMRequestProcessing, 'BSWM_DEFERRED')"!]
  [!VAR "_onInit" = "node:fallback(BswMArbitrateOnInit, 'false')"!]
  [!VAR "g_PortDomainMap" = "concat($g_PortDomainMap, '~', $_pname, '::=', $_domKey, '~')"!]
  [!VAR "g_PortSrcNameMap" = "concat($g_PortSrcNameMap, '~', $_pname, '::=', $_srcName, '~')"!]
  [!VAR "g_PortProcMap" = "concat($g_PortProcMap, '~', $_pname, '::=', $_proc, '~')"!]
  [!VAR "g_PortOnInitMap" = "concat($g_PortOnInitMap, '~', $_pname, '::=', $_onInit, '~')"!]

  [!IF "contains($g_UsedPortSet, concat('~', $_pname, '~'))"!]
    [!CALL "BswM_GetPortExternalId"!]
    [!VAR "_extId" = "$g_Ret"!]
    [!CALL "BswM_GetPortInitVal"!]
    [!VAR "_initVal" = "$g_Ret"!]
    [!VAR "g_PortExtIdMap" = "concat($g_PortExtIdMap, '~', $_pname, '::=', $_extId, '~')"!]
    [!VAR "g_PortInitValMap" = "concat($g_PortInitValMap, '~', $_pname, '::=', $_initVal, '~')"!]
    [!VAR "g_UsedPortNames" = "concat($g_UsedPortNames, $_pname, '~')"!]

    [!IF "$_domKey = 'NVM_BLOCK' or $_domKey = 'NVM_JOB'"!][!VAR "g_UseNvMPort" = "'true'"!][!ENDIF!]
    [!IF "$_domKey = 'SWC_REQUEST' or $_domKey = 'SWC_NOTIFICATION'"!][!VAR "g_UseRteReceivePort" = "'true'"!][!ENDIF!]

    [!IF "$_domKey = 'GENERIC'"!]
      [!VAR "g_GenericPortNames" = "concat($g_GenericPortNames, $_pname, '~')"!]
      [!VAR "_gid" = "BswMModeRequestSource/BswMGenericRequest/BswMModeRequesterId"!]
      [!VAR "g_GenericIdMap" = "concat($g_GenericIdMap, '~', $_pname, '::=', $_gid, '~')"!]
      [!LOOP "BswMModeRequestSource/BswMGenericRequest/BswMGenericRequestMode/*"!]
        [!VAR "_gvSym" = "concat('BSWM_GENERICVALUE_', $_pname, '_', @name)"!]
        [!IF "not(node:exists(BswMGenericRequestPortValueRef))"!]
          [!VAR "g_GenericValSortList" = "concat($g_GenericValSortList, $_gvSym, '~')"!]
          [!VAR "g_GenericValMap" = "concat($g_GenericValMap, '~', $_gvSym, '::=', BswMGenericRequestModeValue, '~')"!]
        [!ENDIF!]
      [!ENDLOOP!]
    [!ENDIF!]

    [!IF "$_domKey = 'TIMER'"!]
      [!VAR "g_TimerPortNames" = "concat($g_TimerPortNames, $_pname, '~')"!]
    [!ENDIF!]

    [!IF "$_domKey = 'SWC_REQUEST'"!]
      [!VAR "_deName" = "BswMModeRequestSource/BswMSwcModeRequest/BswMModeRequestDataElementPrototypeName"!]
      [!VAR "_refP" = "node:fallback(BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef, '')"!]
      [!CALL "BswM_PrevSeg", "p" = "$_refP"!]
      [!VAR "_grp" = "$g_Ret"!]
      [!VAR "_vName" = "concat('Request_', $_pname, '_', $_deName)"!]
      [!VAR "_vType" = "concat('BswM_', $_grp)"!]
      [!VAR "g_PortSwcVarNameMap" = "concat($g_PortSwcVarNameMap, '~', $_pname, '::=', $_vName, '~')"!]
      [!VAR "g_PortSwcVarTypeMap" = "concat($g_PortSwcVarTypeMap, '~', $_pname, '::=', $_vType, '~')"!]
      [!VAR "g_PortSwcGrpMap" = "concat($g_PortSwcGrpMap, '~', $_pname, '::=', $_grp, '~')"!]
      [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pname, '::=', $_vName, '~')"!]
      [!IF "$_proc = 'BSWM_DEFERRED'"!]
        [!VAR "g_HasDeferredSwcReq" = "'true'"!]
        [!VAR "g_DeferredSwcReqNames" = "concat($g_DeferredSwcReqNames, $_pname, '~')"!]
      [!ELSE!]
        [!VAR "g_HasImmediateSwcReq" = "'true'"!]
        [!VAR "g_ImmediateSwcReqNames" = "concat($g_ImmediateSwcReqNames, $_pname, '~')"!]
      [!ENDIF!]
    [!ENDIF!]

    [!IF "$_domKey = 'SWC_NOTIFICATION'"!]
      [!VAR "_protoRef" = "BswMModeRequestSource/BswMSwcModeNotification/BswMSwcModeNotificationModeDeclarationGroupPrototypeRef"!]
      [!CALL "BswM_LastSeg", "p" = "$_protoRef"!]
      [!VAR "_protoName" = "$g_Ret"!]
      [!VAR "_refP" = "node:fallback(BswMModeInitValue/BswMSwcModeInitValue/BswMSwcModeInitValueRef, '')"!]
      [!CALL "BswM_PrevSeg", "p" = "$_refP"!]
      [!VAR "_grp" = "$g_Ret"!]
      [!VAR "_vName" = "concat('BswM_Mode_Notification_', $_pname, '_', $_protoName)"!]
      [!VAR "_vType" = "concat('Rte_ModeType_', $_grp)"!]
      [!VAR "g_PortSwcVarNameMap" = "concat($g_PortSwcVarNameMap, '~', $_pname, '::=', $_vName, '~')"!]
      [!VAR "g_PortSwcVarTypeMap" = "concat($g_PortSwcVarTypeMap, '~', $_pname, '::=', $_vType, '~')"!]
      [!VAR "g_PortSwcGrpMap" = "concat($g_PortSwcGrpMap, '~', $_pname, '::=', $_grp, '~')"!]
      [!VAR "g_PortSwcProtoMap" = "concat($g_PortSwcProtoMap, '~', $_pname, '::=', $_protoName, '~')"!]
      [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pname, '::=', $_vName, '~')"!]
      [!IF "$_proc = 'BSWM_DEFERRED'"!]
        [!VAR "g_HasDeferredSwcNotif" = "'true'"!]
        [!VAR "g_DeferredSwcNotifNames" = "concat($g_DeferredSwcNotifNames, $_pname, '~')"!]
      [!ELSE!]
        [!VAR "g_HasImmediateSwcNotif" = "'true'"!]
        [!VAR "g_ImmediateSwcNotifNames" = "concat($g_ImmediateSwcNotifNames, $_pname, '~')"!]
      [!ENDIF!]
    [!ENDIF!]

    [!IF "$_domKey = 'USER_CONDITION'"!]
      [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pname, '::=', BswMModeRequestSource/BswMUserConditionRequest/BswMUserCondition, '~')"!]
    [!ENDIF!]

  [!ELSE!]
    [!IF "$_domKey = 'SWC_REQUEST' and $_proc != 'BSWM_DEFERRED'"!]
      [!VAR "g_UnusedImmediateSwcReqNames" = "concat($g_UnusedImmediateSwcReqNames, $_pname, '~')"!]
    [!ENDIF!]
    [!IF "$_domKey = 'SWC_NOTIFICATION' and $_proc != 'BSWM_DEFERRED'"!]
      [!VAR "g_UnusedImmediateSwcNotifNames" = "concat($g_UnusedImmediateSwcNotifNames, $_pname, '~')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* --- 7. Assign Internal IDs per Domain --- */!]
[!VAR "g_DomRowNamesMap" = "''"!]
[!VAR "g_DomRowCountMap" = "''"!]
[!VAR "g_DomImmUsedMap" = "''"!]
[!VAR "g_DomExtIdIsDefMap" = "''"!]
[!VAR "g_DomExtIdEq2Map" = "''"!]
[!VAR "g_DomInitValIsDefMap" = "''"!]
[!VAR "g_DomInitValEq2Map" = "''"!]
[!VAR "g_DomImmIsDefMap" = "''"!]
[!VAR "g_DomImmStartEq2Map" = "''"!]
[!VAR "g_DomImmEndEq2Map" = "''"!]
[!VAR "g_DomImmUsedIsDefMap" = "''"!]
[!VAR "g_DomImmUsedEq2Map" = "''"!]
[!VAR "g_DomHasTableMap" = "''"!]
[!VAR "g_ActiveMappingDomains" = "''"!]
[!VAR "g_ActiveStateDomains" = "''"!]
[!VAR "g_ImmUserSortList" = "''"!]
[!VAR "g_HasImmediateUser" = "'false'"!]

[!LOOP "text:split($BSWM_ALL_DOMAINS_STR, '~')"!]
  [!VAR "_domKey" = "."!]
  [!VAR "_domMeta" = "''"!]
  [!VAR "_domExtSort" = "''"!]
  [!VAR "_domExtSeen" = "''"!]
  [!VAR "_domHasPorts" = "'false'"!]

  [!LOOP "text:split($g_UsedPortNames, '~')"!]
    [!VAR "_pn" = "."!]
    [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "$_pn"!]
    [!VAR "_pdom" = "$g_Ret"!]
    [!IF "$_pdom = $_domKey"!]
      [!VAR "_domHasPorts" = "'true'"!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortSrcNameMap", "key" = "$_pn"!]
      [!CALL "BswM_GetDomainMeta", "srcName" = "$g_Ret"!]
      [!VAR "_domMeta" = "$g_Ret"!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortExtIdMap", "key" = "$_pn"!]
      [!VAR "_pext" = "$g_Ret"!]
      [!IF "$_pext = ''"!][!VAR "_pext" = "$_pn"!][!ENDIF!]
      [!IF "not(contains($_domExtSeen, concat('~', $_pext, '~')))"!]
        [!VAR "_domExtSeen" = "concat($_domExtSeen, '~', $_pext, '~')"!]
        [!VAR "_domExtSort" = "concat($_domExtSort, $_pext, '::=', $_pn, '~')"!]
      [!ENDIF!]
    [!ENDIF!]
  [!ENDLOOP!]

  [!IF "$_domHasPorts = 'true'"!]
    [!VAR "_domIdx" = "text:split($_domMeta, '|')[1]"!]
    [!VAR "_mapName" = "text:split($_domMeta, '|')[3]"!]
    [!VAR "_stateName" = "text:split($_domMeta, '|')[4]"!]
    [!VAR "_mapType" = "text:split($_domMeta, '|')[6]"!]
    [!VAR "_rowNames" = "''"!]
    [!VAR "_iid" = "num:i(0)"!]
    [!VAR "_extIdToIid" = "''"!]

    [!LOOP "text:order(text:split($_domExtSort, '~'))"!]
      [!VAR "_pext" = "substring-before(., '::=')"!]
      [!VAR "_repPn" = "substring-after(., '::=')"!]
      [!VAR "_extIdToIid" = "concat($_extIdToIid, '~', $_pext, '::=', $_iid, '~')"!]
      [!VAR "_rowNames" = "concat($_rowNames, $_repPn, ',')"!]
      [!VAR "_iid" = "num:i($_iid + 1)"!]
    [!ENDLOOP!]

    [!LOOP "text:split($g_UsedPortNames, '~')"!]
      [!VAR "_pn" = "."!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "$_pn"!]
      [!VAR "_pdom" = "$g_Ret"!]
      [!IF "$_pdom = $_domKey"!]
        [!CALL "BswM_MapGet", "mapStr" = "$g_PortExtIdMap", "key" = "$_pn"!]
        [!VAR "_pext" = "$g_Ret"!]
        [!IF "$_pext = ''"!][!VAR "_pext" = "$_pn"!][!ENDIF!]
        [!CALL "BswM_MapGet", "mapStr" = "$_extIdToIid", "key" = "$_pext"!]
        [!VAR "_assignedId" = "$g_Ret"!]
        [!VAR "g_PortInternalIdMap" = "concat($g_PortInternalIdMap, '~', $_pn, '::=', $_assignedId, '~')"!]
        [!IF "$_mapType != 'NONE' and $_domKey != 'SWC_REQUEST' and $_domKey != 'SWC_NOTIFICATION'"!]
          [!IF "$_mapType = 'EXT_ZERO2UNIQUE'"!]
            [!IF "$_domKey = 'J1939_DCM'"!]
              [!CALL "BswM_SymbolicName", "nodePath" = "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMModeRequestPort/*[node:name(.) = $_pn]/BswMModeRequestSource/BswMJ1939DcmBroadcastStatus/BswMJ1939DcmChannelRef"!]
              [!VAR "_jch" = "$g_Ret"!]
              [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pn, '::=', $BSWM_LP, $BSWM_LP, 'BswM_Get', $_stateName, $BSWM_LP, '0u', $BSWM_RP, ' & ', $BSWM_LP, '1u << ', $_jch, $BSWM_RP, $BSWM_RP, ' >> ', $_jch, $BSWM_RP, '~')"!]
            [!ELSE!]
              [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pn, '::=BswM_Get', $_stateName, $BSWM_LP, '0u', $BSWM_RP, '~')"!]
            [!ENDIF!]
          [!ELSE!]
            [!VAR "g_PortVarExprMap" = "concat($g_PortVarExprMap, '~', $_pn, '::=BswM_Get', $_stateName, $BSWM_LP, $_assignedId, ', 0u', $BSWM_RP, '~')"!]
          [!ENDIF!]
        [!ENDIF!]
        [!CALL "BswM_MapGet", "mapStr" = "$g_PortProcMap", "key" = "$_pn"!]
        [!VAR "_proc" = "$g_Ret"!]
        [!IF "$_proc != 'BSWM_DEFERRED'"!]
          [!VAR "g_HasImmediateUser" = "'true'"!]
          [!VAR "_iidPad" = "concat('0000', $_assignedId)"!]
          [!VAR "_iidPad" = "substring($_iidPad, string-length($_iidPad) - 3)"!]
          [!VAR "g_ImmUserSortList" = "concat($g_ImmUserSortList, $_domIdx, '_', $_iidPad, '::=', $_pn, '~')"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]

    [!VAR "g_DomRowNamesMap" = "concat($g_DomRowNamesMap, '~', $_domKey, '::=', $_rowNames, '~')"!]
    [!VAR "g_DomRowCountMap" = "concat($g_DomRowCountMap, '~', $_domKey, '::=', $_iid, '~')"!]
    [!IF "$_mapName != '' and $_domKey != 'SWC_REQUEST' and $_domKey != 'SWC_NOTIFICATION'"!]
      [!VAR "g_ActiveMappingDomains" = "concat($g_ActiveMappingDomains, $_domKey, '~')"!]
    [!ENDIF!]
    [!IF "$_stateName != ''"!]
      [!VAR "g_ActiveStateDomains" = "concat($g_ActiveStateDomains, $_domKey, '~')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* --- 8. Build ImmediateUser List, RulesInd, and Domain ImmediateUser Indices --- */!]
[!VAR "g_ImmUserNames" = "''"!]
[!VAR "g_ImmUserCount" = "num:i(0)"!]
[!VAR "g_RulesIndList" = "''"!]
[!VAR "g_RulesIndCount" = "num:i(0)"!]
[!VAR "g_ImmStartMap" = "''"!]
[!VAR "g_ImmEndMap" = "''"!]
[!VAR "g_RulePortNamesMap" = "''"!]
[!VAR "g_DeferredRuleIds" = "''"!]
[!VAR "g_DeferredRuleNames" = "''"!]
[!VAR "g_DeferredRuleCount" = "num:i(0)"!]

[!LOOP "text:split($g_RuleNames, '~')"!]
  [!VAR "_rn" = "."!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "$_rn"!]
  [!VAR "_rid" = "$g_Ret"!]
  [!SELECT "as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]"!]
    [!VAR "g_TmpExprPorts" = "''"!]
    [!IF "node:exists(BswMRuleExpressionRef)"!]
      [!CALL "BswM_CollectExprPorts", "lePath" = "BswMRuleExpressionRef"!]
    [!ENDIF!]
    [!VAR "_rPorts" = "''"!]
    [!VAR "_rDef" = "'false'"!]
    [!LOOP "text:split($g_TmpExprPorts, '~')"!]
      [!VAR "_mpn" = "."!]
      [!VAR "_rPorts" = "concat($_rPorts, $_mpn, ',')"!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortProcMap", "key" = "$_mpn"!]
      [!IF "$g_Ret = 'BSWM_DEFERRED'"!][!VAR "_rDef" = "'true'"!][!ENDIF!]
    [!ENDLOOP!]
    [!VAR "g_RulePortNamesMap" = "concat($g_RulePortNamesMap, '~', $_rn, '::=', $_rPorts, '~')"!]
    [!IF "node:exists(BswMNestedExecutionOnly) and (BswMNestedExecutionOnly = 'true')"!][!VAR "_isNested" = "'true'"!][!ELSE!][!VAR "_isNested" = "'false'"!][!ENDIF!]
    [!IF "$_isNested = 'false' and $_rDef = 'true'"!]
      [!VAR "g_DeferredRuleIds" = "concat($g_DeferredRuleIds, $_rid, '~')"!]
      [!VAR "g_DeferredRuleNames" = "concat($g_DeferredRuleNames, $_rn, '~')"!]
      [!VAR "g_DeferredRuleCount" = "num:i($g_DeferredRuleCount + 1)"!]
    [!ENDIF!]
  [!ENDSELECT!]
[!ENDLOOP!]

[!VAR "_immSeenKey" = "''"!]
[!LOOP "text:order(text:split($g_ImmUserSortList, '~'))"!]
  [!VAR "_pn" = "substring-after(., '::=')"!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "$_pn"!][!VAR "_pdom" = "$g_Ret"!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortInternalIdMap", "key" = "$_pn"!][!VAR "_piid" = "$g_Ret"!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortOnInitMap", "key" = "$_pn"!][!VAR "_pon" = "$g_Ret"!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortProcMap", "key" = "$_pn"!][!VAR "_pproc" = "$g_Ret"!]
  [!VAR "_dupKey" = "concat($_pdom, '_', $_piid, '_', $_pproc, '_', $_pon)"!]
  [!IF "not(contains($_immSeenKey, concat('~', $_dupKey, '~')))"!]
    [!VAR "_immSeenKey" = "concat($_immSeenKey, '~', $_dupKey, '~')"!]
    [!VAR "g_ImmUserNames" = "concat($g_ImmUserNames, $_pn, '~')"!]
    [!VAR "g_ImmUserCount" = "num:i($g_ImmUserCount + 1)"!]
    [!VAR "_rsStart" = "$g_RulesIndCount"!]
    [!LOOP "text:split($g_RuleNames, '~')"!]
      [!VAR "_rn" = "."!]
      [!IF "node:exists(as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]/BswMNestedExecutionOnly) and (as:modconf('BswM')[1]/BswMConfig/*[1]/BswMArbitration/BswMRule/*[node:name(.) = $_rn]/BswMNestedExecutionOnly = 'true')"!][!VAR "_isNested" = "'true'"!][!ELSE!][!VAR "_isNested" = "'false'"!][!ENDIF!]
      [!IF "$_isNested = 'false'"!]
        [!CALL "BswM_MapGet", "mapStr" = "$g_RulePortNamesMap", "key" = "$_rn"!]
        [!IF "contains(concat(',', $g_Ret), concat(',', $_pn, ','))"!]
          [!CALL "BswM_MapGet", "mapStr" = "$g_RuleIdMap", "key" = "$_rn"!]
          [!VAR "g_RulesIndList" = "concat($g_RulesIndList, $g_Ret, '::', $_pn, '~')"!]
          [!VAR "g_RulesIndCount" = "num:i($g_RulesIndCount + 1)"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "num:i($g_RulesIndCount) > num:i($_rsStart)"!]
      [!VAR "g_ImmStartMap" = "concat($g_ImmStartMap, '~', $_pn, '::=', $_rsStart, 'u~')"!]
      [!VAR "g_ImmEndMap" = "concat($g_ImmEndMap, '~', $_pn, '::=', $g_RulesIndCount, 'u~')"!]
    [!ELSE!]
      [!VAR "g_ImmStartMap" = "concat($g_ImmStartMap, '~', $_pn, '::=BSWM_NO_RULESINDSTARTIDXOFIMMEDIATEUSER~')"!]
      [!VAR "g_ImmEndMap" = "concat($g_ImmEndMap, '~', $_pn, '::=BSWM_NO_RULESINDENDIDXOFIMMEDIATEUSER~')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* Compute ImmediateUser deduplication flags */!]
[!VAR "g_ImmOnInitIsDef" = "'true'"!]
[!VAR "g_ImmOnInitEq2" = "''"!]
[!VAR "g_ImmStartIsDef" = "'true'"!]
[!VAR "g_ImmStartEq2" = "''"!]
[!VAR "g_ImmEndIsDef" = "'true'"!]
[!VAR "g_ImmEndEq2" = "''"!]
[!VAR "g_ImmUsedIsDef" = "'true'"!]
[!VAR "g_ImmUsedEq2" = "''"!]
[!LOOP "text:split($g_ImmUserNames, '~')"!]
  [!VAR "_pn" = "."!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_PortOnInitMap", "key" = "$_pn"!][!VAR "_on" = "$g_Ret"!]
  [!IF "$_on = 'true'"!][!VAR "_onStr" = "'TRUE'"!][!ELSE!][!VAR "_onStr" = "'FALSE'"!][!ENDIF!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_ImmStartMap", "key" = "$_pn"!][!VAR "_st" = "$g_Ret"!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_ImmEndMap", "key" = "$_pn"!][!VAR "_en" = "$g_Ret"!]
  [!IF "$_st = 'BSWM_NO_RULESINDSTARTIDXOFIMMEDIATEUSER'"!][!VAR "_us" = "'FALSE'"!][!ELSE!][!VAR "_us" = "'TRUE'"!][!ENDIF!]
  [!IF "$g_ImmOnInitEq2 = ''"!][!VAR "g_ImmOnInitEq2" = "$_onStr"!][!ELSEIF "$g_ImmOnInitEq2 != $_onStr"!][!VAR "g_ImmOnInitIsDef" = "'false'"!][!ENDIF!]
  [!IF "$g_ImmStartEq2 = ''"!][!VAR "g_ImmStartEq2" = "$_st"!][!ELSEIF "$g_ImmStartEq2 != $_st"!][!VAR "g_ImmStartIsDef" = "'false'"!][!ENDIF!]
  [!IF "$g_ImmEndEq2 = ''"!][!VAR "g_ImmEndEq2" = "$_en"!][!ELSEIF "$g_ImmEndEq2 != $_en"!][!VAR "g_ImmEndIsDef" = "'false'"!][!ENDIF!]
  [!IF "$g_ImmUsedEq2 = ''"!][!VAR "g_ImmUsedEq2" = "$_us"!][!ELSEIF "$g_ImmUsedEq2 != $_us"!][!VAR "g_ImmUsedIsDef" = "'false'"!][!ENDIF!]
[!ENDLOOP!]

[!/* Compute CSL deduplication flags for each active mapping domain */!]
[!VAR "g_DomRowImmStartMap" = "''"!]
[!VAR "g_DomRowImmEndMap" = "''"!]
[!LOOP "text:split($g_ActiveMappingDomains, '~')"!]
  [!VAR "_domKey" = "."!]
  [!CALL "BswM_MapGet", "mapStr" = "$g_DomRowNamesMap", "key" = "$_domKey"!][!VAR "_rnames" = "$g_Ret"!]
  [!VAR "_mapName" = "''"!]
  [!VAR "_hasExt" = "'true'"!]
  [!VAR "_extDef" = "'true'"!][!VAR "_extEq2" = "''"!]
  [!VAR "_initDef" = "'true'"!][!VAR "_initEq2" = "''"!]
  [!VAR "_immUsedAny" = "'false'"!]
  [!VAR "_immDef" = "'true'"!][!VAR "_immStartEq2" = "''"!][!VAR "_immEndEq2" = "''"!]
  [!VAR "_immUsedDef" = "'true'"!][!VAR "_immUsedEq2" = "''"!]

  [!LOOP "text:split($_rnames, ',')"!]
    [!VAR "_pn" = "."!]
    [!CALL "BswM_MapGet", "mapStr" = "$g_PortSrcNameMap", "key" = "$_pn"!]
    [!CALL "BswM_GetDomainMeta", "srcName" = "$g_Ret"!][!VAR "_meta" = "$g_Ret"!]
    [!VAR "_mapName" = "text:split($_meta, '|')[3]"!]
    [!VAR "_mapType" = "text:split($_meta, '|')[6]"!]
    [!IF "$_mapType = 'EXT_ZERO2UNIQUE'"!][!VAR "_hasExt" = "'false'"!][!ENDIF!]
    [!CALL "BswM_MapGet", "mapStr" = "$g_PortInternalIdMap", "key" = "$_pn"!][!VAR "_piid" = "$g_Ret"!]
    [!CALL "BswM_MapGet", "mapStr" = "$g_PortExtIdMap", "key" = "$_pn"!][!VAR "_pext" = "$g_Ret"!]
    [!CALL "BswM_MapGet", "mapStr" = "$g_PortInitValMap", "key" = "$_pn"!][!VAR "_pinit" = "$g_Ret"!]

    [!VAR "_rImmSt" = "''"!]
    [!VAR "_rImmEn" = "''"!]
    [!LOOP "text:split($g_ImmUserNames, '~')"!]
      [!VAR "_ipn" = "."!]
      [!VAR "_immIdx" = "$@index"!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortDomainMap", "key" = "$_ipn"!][!VAR "_idom" = "$g_Ret"!]
      [!CALL "BswM_MapGet", "mapStr" = "$g_PortInternalIdMap", "key" = "$_ipn"!][!VAR "_iiid" = "$g_Ret"!]
      [!IF "$_idom = $_domKey and $_iiid = $_piid"!]
        [!IF "$_rImmSt = ''"!][!VAR "_rImmSt" = "concat($_immIdx, 'u')"!][!ENDIF!]
        [!VAR "_rImmEn" = "concat(num:i($_immIdx + 1), 'u')"!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "$_rImmSt != ''"!]
      [!VAR "_immUsedAny" = "'true'"!]
      [!VAR "_rImmUsed" = "'TRUE'"!]
    [!ELSE!]
      [!VAR "_rImmSt" = "concat('BSWM_NO_IMMEDIATEUSERSTARTIDXOF', text:toupper($_mapName))"!]
      [!VAR "_rImmEn" = "concat('BSWM_NO_IMMEDIATEUSERENDIDXOF', text:toupper($_mapName))"!]
      [!VAR "_rImmUsed" = "'FALSE'"!]
    [!ENDIF!]
    [!VAR "g_DomRowImmStartMap" = "concat($g_DomRowImmStartMap, '~', $_pn, '::=', $_rImmSt, '~')"!]
    [!VAR "g_DomRowImmEndMap" = "concat($g_DomRowImmEndMap, '~', $_pn, '::=', $_rImmEn, '~')"!]

    [!IF "$_extEq2 = ''"!][!VAR "_extEq2" = "$_pext"!][!ELSEIF "$_extEq2 != $_pext"!][!VAR "_extDef" = "'false'"!][!ENDIF!]
    [!IF "$_initEq2 = ''"!][!VAR "_initEq2" = "$_pinit"!][!ELSEIF "$_initEq2 != $_pinit"!][!VAR "_initDef" = "'false'"!][!ENDIF!]
    [!IF "$_immStartEq2 = ''"!][!VAR "_immStartEq2" = "$_rImmSt"!][!ELSEIF "$_immStartEq2 != $_rImmSt"!][!VAR "_immDef" = "'false'"!][!ENDIF!]
    [!IF "$_immEndEq2 = ''"!][!VAR "_immEndEq2" = "$_rImmEn"!][!ELSEIF "$_immEndEq2 != $_rImmEn"!][!VAR "_immDef" = "'false'"!][!ENDIF!]
    [!IF "$_immUsedEq2 = ''"!][!VAR "_immUsedEq2" = "$_rImmUsed"!][!ELSEIF "$_immUsedEq2 != $_rImmUsed"!][!VAR "_immUsedDef" = "'false'"!][!ENDIF!]
  [!ENDLOOP!]

  [!VAR "g_DomImmUsedMap" = "concat($g_DomImmUsedMap, '~', $_domKey, '::=', $_immUsedAny, '~')"!]
  [!VAR "g_DomExtIdIsDefMap" = "concat($g_DomExtIdIsDefMap, '~', $_domKey, '::=', $_extDef, '~')"!]
  [!VAR "g_DomExtIdEq2Map" = "concat($g_DomExtIdEq2Map, '~', $_domKey, '::=', $_extEq2, '~')"!]
  [!VAR "g_DomInitValIsDefMap" = "concat($g_DomInitValIsDefMap, '~', $_domKey, '::=', $_initDef, '~')"!]
  [!VAR "g_DomInitValEq2Map" = "concat($g_DomInitValEq2Map, '~', $_domKey, '::=', $_initEq2, '~')"!]
  [!VAR "g_DomImmIsDefMap" = "concat($g_DomImmIsDefMap, '~', $_domKey, '::=', $_immDef, '~')"!]
  [!VAR "g_DomImmStartEq2Map" = "concat($g_DomImmStartEq2Map, '~', $_domKey, '::=', $_immStartEq2, '~')"!]
  [!VAR "g_DomImmEndEq2Map" = "concat($g_DomImmEndEq2Map, '~', $_domKey, '::=', $_immEndEq2, '~')"!]
  [!VAR "g_DomImmUsedIsDefMap" = "concat($g_DomImmUsedIsDefMap, '~', $_domKey, '::=', $_immUsedDef, '~')"!]
  [!VAR "g_DomImmUsedEq2Map" = "concat($g_DomImmUsedEq2Map, '~', $_domKey, '::=', $_immUsedEq2, '~')"!]
  [!VAR "_hasTable" = "'false'"!]
  [!IF "($_hasExt = 'true' and $_extDef = 'false') or ($_initDef = 'false') or ($_immUsedAny = 'true' and $_immDef = 'false')"!]
    [!VAR "_hasTable" = "'true'"!]
  [!ENDIF!]
  [!VAR "g_DomHasTableMap" = "concat($g_DomHasTableMap, '~', $_domKey, '::=', $_hasTable, '~')"!]
[!ENDLOOP!]

[!/* --- 9. Analyze SWC SwitchPorts and RteModeRequestPorts --- */!]
[!VAR "g_SwitchPortNames" = "''"!]
[!VAR "g_SwitchPortVarMap" = "''"!]
[!VAR "g_SwitchPortTypeMap" = "''"!]
[!VAR "g_SwitchPortInitMap" = "''"!]
[!VAR "g_SwitchPortRteNameMap" = "''"!]
[!VAR "g_SwitchPortGrpMap" = "''"!]

[!LOOP "BswMConfig/*[1]/BswMModeControl/BswMSwitchPort/*"!]
  [!VAR "_spName" = "@name"!]
  [!IF "contains($g_UsedSwitchPortSet, concat('~', $_spName, '~'))"!]
    [!VAR "_ifaceRef" = "BswMModeSwitchInterfaceRef"!]
    [!VAR "_grpName" = "''"!]
    [!LOOP "../../BswMAction/*"!]
      [!IF "node:exists(BswMAvailableActions/BswMRteSwitch) and (node:name(node:ref(BswMAvailableActions/BswMRteSwitch/BswMRteSwitchPortRef)) = $_spName)"!]
        [!CALL "BswM_PrevSeg", "p" = "BswMAvailableActions/BswMRteSwitch/BswMSwitchedMode"!]
        [!VAR "_grpName" = "$g_Ret"!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "$_grpName = ''"!][!VAR "_grpName" = "$_spName"!][!ENDIF!]
    [!VAR "_protoName" = "concat('BswM_MDGP_', $_grpName)"!]
    [!LOOP "../../BswMArbitration/BswMModeRequestPort/*"!]
      [!IF "node:exists(BswMModeRequestSource/BswMSwcModeNotification/BswMSwcModeNotificationModeDeclarationGroupPrototypeRef)"!]
        [!VAR "_pref" = "BswMModeRequestSource/BswMSwcModeNotification/BswMSwcModeNotificationModeDeclarationGroupPrototypeRef"!]
        [!IF "starts-with($_pref, concat($_ifaceRef, '/'))"!]
          [!CALL "BswM_LastSeg", "p" = "$_pref"!]
          [!VAR "_protoName" = "$g_Ret"!]
        [!ENDIF!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!VAR "_usedVals" = "''"!]
    [!IF "node:exists(../../BswMRteModeDclGroup/*[node:name(.) = $_grpName])"!]
      [!LOOP "../../BswMRteModeDclGroup/*[node:name(.) = $_grpName]/BswMRteMode/*"!]
        [!VAR "_usedVals" = "concat($_usedVals, '~', BswMModePhysicalValue, '~')"!]
      [!ENDLOOP!]
    [!ENDIF!]
    [!VAR "_initInt" = "num:i(255)"!]
    [!FOR "_v" = "255" TO "0" STEP "-1"!]
      [!IF "not(contains($_usedVals, concat('~', num:i($_v), '~')))"!]
        [!VAR "_initInt" = "num:i($_v)"!]
        [!BREAK!]
      [!ENDIF!]
    [!ENDFOR!]
    [!CALL "BswM_FormatHex", "val" = "$_initInt", "width" = "2"!]
    [!VAR "_initHex" = "$g_Ret"!]
    [!VAR "_rteName" = "concat('Switch_', $_spName, '_', $_protoName)"!]
    [!VAR "_varName" = "concat('BswM_', $_rteName)"!]
    [!VAR "_varType" = "concat('Rte_ModeType_', $_grpName)"!]
    [!VAR "g_SwitchPortNames" = "concat($g_SwitchPortNames, $_spName, '~')"!]
    [!VAR "g_SwitchPortVarMap" = "concat($g_SwitchPortVarMap, '~', $_spName, '::=', $_varName, '~')"!]
    [!VAR "g_SwitchPortTypeMap" = "concat($g_SwitchPortTypeMap, '~', $_spName, '::=', $_varType, '~')"!]
    [!VAR "g_SwitchPortInitMap" = "concat($g_SwitchPortInitMap, '~', $_spName, '::=', $_initHex, '~')"!]
    [!VAR "g_SwitchPortRteNameMap" = "concat($g_SwitchPortRteNameMap, '~', $_spName, '::=', $_rteName, '~')"!]
    [!VAR "g_SwitchPortGrpMap" = "concat($g_SwitchPortGrpMap, '~', $_spName, '::=', $_grpName, '~')"!]
  [!ENDIF!]
[!ENDLOOP!]

[!IF "$g_SwitchPortNames != ''"!][!VAR "g_UseRteProvidePort" = "'true'"!][!ELSE!][!VAR "g_UseRteProvidePort" = "'false'"!][!ENDIF!]
[!IF "$g_UseRteProvidePort = 'true' or $g_UseRteReceivePort = 'true'"!][!VAR "g_UseRte" = "'true'"!][!ELSE!][!VAR "g_UseRte" = "'false'"!][!ENDIF!]
[!IF "$g_ComMEnabled = 'true' or (node:exists(BswMGeneral/BswMDcmEnabled) and BswMGeneral/BswMDcmEnabled = 'true') or (node:exists(BswMGeneral/BswMCanSMEnabled) and BswMGeneral/BswMCanSMEnabled = 'true') or (node:exists(BswMGeneral/BswMEthSMEnabled) and BswMGeneral/BswMEthSMEnabled = 'true') or (node:exists(BswMGeneral/BswMFrSMEnabled) and BswMGeneral/BswMFrSMEnabled = 'true') or (node:exists(BswMGeneral/BswMJ1939NmEnabled) and BswMGeneral/BswMJ1939NmEnabled = 'true') or (node:exists(BswMGeneral/BswMLinSMEnabled) and BswMGeneral/BswMLinSMEnabled = 'true') or (node:exists(BswMGeneral/BswMLinTPEnabled) and BswMGeneral/BswMLinTPEnabled = 'true') or (node:exists(BswMGeneral/BswMNmEnabled) and BswMGeneral/BswMNmEnabled = 'true') or (node:exists(BswMGeneral/BswMPduREnabled) and BswMGeneral/BswMPduREnabled = 'true') or ($g_UseCom = 'true') or ($g_UseNm = 'true')"!][!VAR "g_UseComStackTypes" = "'true'"!][!ELSE!][!VAR "g_UseComStackTypes" = "'false'"!][!ENDIF!]

[!/* --- 10. Compute Sorted Generic Defines & Generic Value Defines --- */!]
[!VAR "g_GenericNamesSorted" = "''"!]
[!LOOP "text:order(text:split($g_GenericPortNames, '~'))"!]
  [!VAR "g_GenericNamesSorted" = "concat($g_GenericNamesSorted, ., '~')"!]
[!ENDLOOP!]
[!VAR "g_GenericValNamesSorted" = "''"!]
[!LOOP "text:order(text:split($g_GenericValSortList, '~'))"!]
  [!VAR "g_GenericValNamesSorted" = "concat($g_GenericValNamesSorted, ., '~')"!]
[!ENDLOOP!]
[!VAR "g_TimerNamesSorted" = "''"!]
[!LOOP "text:order(text:split($g_TimerPortNames, '~'))"!]
  [!VAR "g_TimerNamesSorted" = "concat($g_TimerNamesSorted, ., '~')"!]
[!ENDLOOP!]

[!/* --- 11. Compute Private Includes in exact Java LinkedHashSet order --- */!]
[!VAR "g_PrivateIncludeList" = "''"!]
[!IF "$g_UseCom = 'true'"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'Com.h~')"!][!ENDIF!]
[!IF "$g_UsePduR = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~PduR.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'PduR.h~')"!][!ENDIF!][!ENDIF!]
[!IF "$g_UseNm = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~Nm.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'Nm.h~')"!][!ENDIF!][!ENDIF!]
[!IF "$g_UseDem = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~Dem.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'Dem.h~')"!][!ENDIF!][!ENDIF!]
[!IF "$g_UseRte = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~Rte_BswM.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'Rte_BswM.h~')"!][!ENDIF!][!ENDIF!]
[!IF "$g_UseIdsM = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~IdsM_Cbk.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'IdsM_Cbk.h~')"!][!ENDIF!][!ENDIF!]
[!IF "$g_UseJ1939Rm = 'true'"!][!IF "not(contains(concat('~', $g_PrivateIncludeList), '~J1939Rm.h~'))"!][!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, 'J1939Rm.h~')"!][!ENDIF!][!ENDIF!]
[!LOOP "text:split($g_UserIncludeList, '~')"!]
  [!IF ". != '' and not(contains(concat('~', $g_PrivateIncludeList), concat('~', ., '~')))"!]
    [!VAR "g_PrivateIncludeList" = "concat($g_PrivateIncludeList, ., '~')"!]
  [!ENDIF!]
[!ENDLOOP!]

[!ENDSELECT!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* ============================================================================
 *  Helper: Render a single BswMActionListItem in C (for BswM_ActionList_*)
 * ============================================================================ */!]
[!MACRO "BswM_RenderActionItem", "_itemRef"="", "_abortOnFail"="'false'", "_demRef"="'BSWM_NO_DEM_REPORT'", "_stmt"="", "_hasRet"="'false'", "_tmp"="", "_tmp2"="", "_spName"="", "_spVar"="", "_spGrp"="", "_swMode"="", "_reinit"="", "_tmrName"="", "_ticks"="", "_gPort"="", "_gMode"="", "_alw"="", "_lim"="", "_cm"="", "_pf"="", "_nf"="", "_st"="", "_tgt"="", "_gm"="", "_fn"="", "_m"="", "_rn"="", "_aln"="", "_schedRef"="", "_commRef"=""!][!//
[!VAR "_stmt" = "''"!][!//
[!VAR "_hasRet" = "'false'"!][!//
[!VAR "_itemRef" = "BswMActionListItemRef"!][!//
[!VAR "_abortOnFail" = "node:fallback(BswMAbortOnFail, 'false')"!][!//
[!IF "node:exists(BswMReportFailToDemRef)"!][!//
  [!CALL "BswM_SymbolicName", "nodePath" = "BswMReportFailToDemRef"!][!//
  [!VAR "_demRef" = "$g_Ret"!][!//
[!ELSE!][!//
  [!VAR "_demRef" = "'BSWM_NO_DEM_REPORT'"!][!//
[!ENDIF!][!//
[!IF "node:exists(node:ref($_itemRef)/BswMRuleExpressionRef)"!][!//
  [!VAR "_rn" = "node:name(node:ref($_itemRef))"!][!//
  [!VAR "_stmt" = "concat('BswM_Action_RuleHandler', $BSWM_LP, 'BSWM_ID_RULE_', $_rn, ', partitionIdx', $BSWM_RP)"!][!//
  [!VAR "_hasRet" = "'true'"!][!//
[!ELSEIF "node:exists(node:ref($_itemRef)/BswMActionListExecution)"!][!//
  [!VAR "_aln" = "node:name(node:ref($_itemRef))"!][!//
  [!VAR "_stmt" = "concat('BswM_ActionList_', $_aln, $BSWM_LP, 'partitionIdx', $BSWM_RP)"!][!//
  [!VAR "_hasRet" = "'true'"!][!//
[!ELSEIF "node:exists(node:ref($_itemRef)/BswMAvailableActions)"!][!//
  [!SELECT "node:ref($_itemRef)/BswMAvailableActions"!][!//
  [!IF "node:exists(BswMUserCallout)"!][!//
    [!VAR "_fn" = "BswMUserCallout/BswMUserCalloutFunction"!][!//
    [!IF "node:fallback(BswMUserCallout/BswMCreateCallout, 'false') = 'false'"!][!//
  /*lint -save -e534 *//* PRQA S 3109, 3200 1 */ /* MD_MSR_14.3, MD_BSWM_3200 */
  [!"$_fn"!];
  /*lint -restore */
    [!ELSE!][!//
  [!"$_fn"!];
    [!ENDIF!][!//
  [!ELSEIF "node:exists(BswMPduGroupSwitch)"!][!//
    [!VAR "_reinit" = "'FALSE'"!][!//
    [!IF "node:fallback(BswMPduGroupSwitch/BswMPduGroupSwitchReinit, 'false') = 'true'"!][!VAR "_reinit" = "'TRUE'"!][!ENDIF!][!//
    [!LOOP "BswMPduGroupSwitch/BswMDisabledPduGroupRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  Com_IpduGroupStop([!"$g_Ret"!]);
    [!ENDLOOP!][!//
    [!LOOP "BswMPduGroupSwitch/BswMEnabledPduGroupRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  Com_IpduGroupStart([!"$g_Ret"!], [!"$_reinit"!]);
    [!ENDLOOP!][!//
  [!ELSEIF "node:exists(BswMDeadlineMonitoringControl)"!][!//
    [!LOOP "BswMDeadlineMonitoringControl/BswMEnabledDMPduGroupRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  Com_EnableReceptionDM([!"$g_Ret"!]);
    [!ENDLOOP!][!//
    [!LOOP "BswMDeadlineMonitoringControl/BswMDisabledDMPduGroupRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  Com_DisableReceptionDM([!"$g_Ret"!]);
    [!ENDLOOP!][!//
  [!ELSEIF "node:exists(BswMTriggerIPduSend)"!][!//
    [!LOOP "BswMTriggerIPduSend/BswMTriggeredIPduRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  Com_TriggerIPDUSend([!"$g_Ret"!]);
    [!ENDLOOP!][!//
  [!ELSEIF "node:exists(BswMSwitchIPduMode)"!][!//
    [!VAR "_m" = "'FALSE'"!][!IF "BswMSwitchIPduMode/BswMSwitchIPduModeValue = 'true'"!][!VAR "_m" = "'TRUE'"!][!ENDIF!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMSwitchIPduMode/BswMSwitchIPduModeRef"!][!//
  Com_SwitchIpduTxMode([!"$g_Ret"!], [!"$_m"!]);
  [!ELSEIF "node:exists(BswMLinScheduleSwitch)"!][!//
    [!VAR "_schedRef" = "BswMLinScheduleSwitch/BswMLinScheduleRef"!][!//
    [!VAR "_commRef" = "node:ref($_schedRef)/../../LinSMComMNetworkHandleRef"!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "$_commRef"!][!//
    [!VAR "_tmp" = "$g_Ret"!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "$_schedRef"!][!//
    [!VAR "_tmp2" = "$g_Ret"!][!//
    [!VAR "_stmt" = "concat('LinSM_ScheduleRequest', $BSWM_LP, $_tmp, ', ', $_tmp2, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMTimerControl)"!][!//
    [!VAR "_tmrName" = "node:name(node:ref(BswMTimerControl/BswMTimerRef))"!][!//
    [!IF "BswMTimerControl/BswMTimerAction = 'BSWM_TIMER_START'"!][!//
      [!VAR "_ticks" = "num:i(num:ceiling(num:f(BswMTimerControl/BswMTimerValue) div num:f($g_MainFunctionPeriod)))"!][!//
  BswM_UpdateTimer(partitionIdx, BSWM_TMR_[!"$_tmrName"!], [!"$_ticks"!]u);
    [!ELSE!][!//
  BswM_UpdateTimer(partitionIdx, BSWM_TMR_[!"$_tmrName"!], 0u);
    [!ENDIF!][!//
  [!ELSEIF "node:exists(BswMGenericModeSwitch)"!][!//
    [!VAR "_gPort" = "node:name(node:ref(BswMGenericModeSwitch/BswMGenericRequestRef))"!][!//
    [!VAR "_gMode" = "node:name(node:ref(BswMGenericModeSwitch/BswMGenericRequestModeRef))"!][!//
  BswM_RequestMode(BSWM_GENERIC_[!"$_gPort"!], BSWM_GENERICVALUE_[!"$_gPort"!]_[!"$_gMode"!]);
  [!ELSEIF "node:exists(BswMRteSwitch)"!][!//
    [!VAR "_spName" = "node:name(node:ref(BswMRteSwitch/BswMRteSwitchPortRef))"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortVarMap", "key" = "$_spName"!][!//
    [!VAR "_spVar" = "$g_Ret"!][!//
    [!CALL "BswM_MapGet", "mapStr" = "$g_SwitchPortGrpMap", "key" = "$_spName"!][!//
    [!VAR "_spGrp" = "$g_Ret"!][!//
    [!CALL "BswM_LastSeg", "p" = "BswMRteSwitch/BswMSwitchedMode"!][!//
    [!VAR "_swMode" = "$g_Ret"!][!//
  [!"$_spVar"!] = RTE_MODE_[!"$_spGrp"!]_[!"$_swMode"!];
  [!ELSEIF "node:exists(BswMComMAllowCom)"!][!//
    [!VAR "_alw" = "'FALSE'"!][!IF "BswMComMAllowCom/BswMComAllowed = 'true'"!][!VAR "_alw" = "'TRUE'"!][!ENDIF!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMComMAllowCom/BswMComMAllowChannelRef"!][!//
  ComM_CommunicationAllowed([!"$g_Ret"!], [!"$_alw"!]);
  [!ELSEIF "node:exists(BswMComMModeLimitation)"!][!//
    [!VAR "_lim" = "'FALSE'"!][!IF "BswMComMModeLimitation/BswMComMLimitMode = 'true'"!][!VAR "_lim" = "'TRUE'"!][!ENDIF!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMComMModeLimitation/BswMComMLimitChannelRef"!][!//
    [!VAR "_tmp" = "$g_Ret"!][!//
    [!VAR "_stmt" = "concat('ComM_LimitChannelToNoComMode', $BSWM_LP, $_tmp, ', ', $_lim, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMComMModeSwitch)"!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMComMModeSwitch/BswMComMUserRef"!][!//
    [!VAR "_tmp" = "$g_Ret"!][!//
    [!VAR "_cm" = "'COMM_NO_COMMUNICATION'"!][!IF "BswMComMModeSwitch/BswMComMRequestedMode = 'BSWM_FULL_COM'"!][!VAR "_cm" = "'COMM_FULL_COMMUNICATION'"!][!ENDIF!][!//
    [!VAR "_stmt" = "concat('ComM_RequestComMode', $BSWM_LP, $_tmp, ', ', $_cm, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMPduRouterControl)"!][!//
    [!VAR "_pf" = "'PduR_EnableRouting'"!][!IF "BswMPduRouterControl/BswPduRouterAction = 'BSWM_PDUR_DISABLE'"!][!VAR "_pf" = "'PduR_DisableRouting'"!][!ENDIF!][!//
    [!LOOP "BswMPduRouterControl/BswMPduRoutingPathGroupRef/*"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "."!][!//
  [!"$_pf"!]([!"$g_Ret"!]);
    [!ENDLOOP!][!//
  [!ELSEIF "node:exists(BswMNMControl)"!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMNMControl/BswMComMNetworkHandleRef"!][!//
    [!VAR "_tmp" = "$g_Ret"!][!//
    [!VAR "_nf" = "'Nm_EnableCommunication'"!][!IF "BswMNMControl/BswMNMAction = 'BSWM_NM_DISABLE'"!][!VAR "_nf" = "'Nm_DisableCommunication'"!][!ENDIF!][!//
    [!VAR "_stmt" = "concat($_nf, $BSWM_LP, $_tmp, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEcuMGoDown)"!][!//
    [!VAR "_stmt" = "concat('EcuM_GoDown', $BSWM_LP, 'BSWM_MODULE_ID', $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEcuMGoHalt)"!][!//
    [!VAR "_stmt" = "concat('EcuM_GoHalt', $BSWM_LP, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEcuMGoPoll)"!][!//
    [!VAR "_stmt" = "concat('EcuM_GoPoll', $BSWM_LP, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEcuMStateSwitch)"!][!//
    [!VAR "_st" = "BswMEcuMStateSwitch/BswMEcuMState"!][!//
    [!IF "$_st = 'RUN' or $_st = 'POST_RUN'"!][!VAR "_st" = "concat('ECUM_STATE_APP_', $_st)"!][!ELSE!][!VAR "_st" = "concat('ECUM_STATE_', $_st)"!][!ENDIF!][!//
  EcuM_SetState([!"$_st"!]);
  [!ELSEIF "node:exists(BswMEcuMSelectShutdownTarget)"!][!//
    [!VAR "_tgt" = "BswMEcuMSelectShutdownTarget/BswMEcuMShutdownTarget"!][!//
    [!IF "$_tgt = 'SLEEP'"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "BswMEcuMSelectShutdownTarget/BswMEcuMSleepModeRef"!][!//
      [!VAR "_stmt" = "concat('EcuM_SelectShutdownTarget', $BSWM_LP, 'ECUM_STATE_SLEEP, ', $g_Ret, $BSWM_RP)"!][!//
    [!ELSEIF "$_tgt = 'RESET'"!][!//
      [!CALL "BswM_SymbolicName", "nodePath" = "BswMEcuMSelectShutdownTarget/BswMEcuMResetModeRef"!][!//
      [!VAR "_stmt" = "concat('EcuM_SelectShutdownTarget', $BSWM_LP, 'ECUM_STATE_RESET, ', $g_Ret, $BSWM_RP)"!][!//
    [!ELSE!][!//
      [!VAR "_stmt" = "concat('EcuM_SelectShutdownTarget', $BSWM_LP, 'ECUM_STATE_OFF, 0', $BSWM_RP)"!][!//
    [!ENDIF!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEthIfStartAllPorts)"!][!//
    [!VAR "_stmt" = "concat('EthIf_StartAllPorts', $BSWM_LP, $BSWM_RP)"!][!//
    [!VAR "_hasRet" = "'true'"!][!//
  [!ELSEIF "node:exists(BswMEthIfSwitchPortGroupRequestMode)"!][!//
    [!VAR "_gm" = "BswMEthIfSwitchPortGroupRequestMode/BswMEthIfGroupMode"!][!//
    [!LOOP "BswMEthIfSwitchPortGroupRequestMode/BswMEthIfSwitchPortGroupRef/*"!][!//
      [!VAR "_tmp" = "concat('EthIfConf_EthIfSwitchPortGroup_', node:name(node:ref(.)))"!][!//
  (void)EthIf_SwitchPortGroupRequestMode([!"$_tmp"!], [!"$_gm"!]);
    [!ENDLOOP!][!//
  [!ELSEIF "node:exists(BswMRuleControl)"!][!//
    [!CALL "BswM_SymbolicName", "nodePath" = "BswMRuleControl/BswMRuleRef"!][!//
  (void)BswM_RuleControl([!"$g_Ret"!], [!"BswMRuleControl/BswMRuleAction"!]);
  [!ENDIF!][!//
  [!ENDSELECT!][!//
[!ENDIF!][!//
[!IF "$_stmt != ''"!][!//
  [!IF "$_abortOnFail = 'true' or $_demRef != 'BSWM_NO_DEM_REPORT'"!][!//
  if(E_OK != [!"$_stmt"!])
  {
    [!IF "$_demRef != 'BSWM_NO_DEM_REPORT'"!][!//
    Dem_ReportErrorStatus([!"$_demRef"!], DEM_EVENT_STATUS_FAILED);
    [!ENDIF!][!//
    [!IF "$_abortOnFail = 'true'"!][!//
    return E_NOT_OK;
    [!ENDIF!][!//
  }
  [!ELSE!][!//
  [!IF "$_hasRet = 'true'"!](void)[!ENDIF!][!"$_stmt"!];
  [!ENDIF!][!//
[!ENDIF!][!//
[!ENDMACRO!]

[!ENDIF!]
[!ENDNOCODE!][!//
