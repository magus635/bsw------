"""Definition paths selected by EcuC_AsrEcuC's PduIdTypeEnumValidator.

Recovered from the validator and GenModel_EcuC DefRefs static initializers.
Artifact SHA-256: 19fe81af44f27e1b3b74b6a378b1d4bf4597ae3eaf36b331fc1c4491cc51745d.
Paths are module-relative; the supplier's /[ANY] package prefix is not a scope.
Some selections are references or containers. The validator collects only
MINumericalValue objects: do not follow those references or descend into a
selected container to invent additional handle selections.
"""

PDU_HANDLE_QUERIES = {
    "CanIf": (
        "CanIfInitCfg/CanIfRxPduCfg/CanIfRxPduId",
        "CanIfInitCfg/CanIfTxPduCfg/CanIfTxPduId",
    ),
    "CanNm": (
        "CanNmGlobalConfig/CanNmChannelConfig/CanNmRxPdu/CanNmRxPduId",
        "CanNmGlobalConfig/CanNmChannelConfig/CanNmTxPdu/CanNmTxConfirmationPduId",
        "CanNmGlobalConfig/CanNmChannelConfig/CanNmUserDataTxPdu/CanNmTxUserDataPduId",
    ),
    "CanTp": (
        "CanTpConfig/CanTpChannel/CanTpRxNSdu/CanTpRxNPdu/CanTpRxNPduId",
        "CanTpConfig/CanTpChannel/CanTpRxNSdu/CanTpRxNSduId",
        "CanTpConfig/CanTpChannel/CanTpRxNSdu/CanTpTxFcNPdu/CanTpTxFcNPduConfirmationPduId",
        "CanTpConfig/CanTpChannel/CanTpTxNSdu/CanTpRxFcNPdu/CanTpRxFcNPduId",
        "CanTpConfig/CanTpChannel/CanTpTxNSdu/CanTpTxNPdu/CanTpTxNPduConfirmationPduId",
        "CanTpConfig/CanTpChannel/CanTpTxNSdu/CanTpTxNSduId",
    ),
    "Cdd": (
        "CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerRxPdu",
        "CddComStackContribution/CddComIfUpperLayerContribution/CddComIfUpperLayerTxPdu",
        "CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerRxPdu/CddPduRLowerLayerHandleId",
        "CddComStackContribution/CddPduRLowerLayerContribution/CddPduRLowerLayerTxPdu/CddPduRLowerLayerHandleId",
        "CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerRxPdu/CddPduRUpperLayerHandleId",
        "CddComStackContribution/CddPduRUpperLayerContribution/CddPduRUpperLayerTxPdu/CddPduRUpperLayerHandleId",
    ),
    "Com": ("ComConfig/ComIPdu/ComIPduHandleId",),
    "Dbg": (
        "DbgCommunication/DbgRxPdu/DbgRxPduId",
        "DbgCommunication/DbgTxPdu/DbgTxConfirmationPduId",
    ),
    "Dcm": (
        "DcmConfigSet/DcmDsl/DcmDslProtocol/DcmDslProtocolRow/DcmDslConnection/DcmDslMainConnection/DcmDslProtocolRx/DcmDslProtocolRxPduId",
        "DcmConfigSet/DcmDsl/DcmDslProtocol/DcmDslProtocolRow/DcmDslConnection/DcmDslMainConnection/DcmDslProtocolTx/DcmDslTxConfirmationPduId",
        "DcmConfigSet/DcmDsl/DcmDslProtocol/DcmDslProtocolRow/DcmDslConnection/DcmDslPeriodicTransmission/DcmDslPeriodicConnection/DcmDslPeriodicTxConfirmationPduId",
        "DcmConfigSet/DcmDsl/DcmDslProtocol/DcmDslProtocolRow/DcmDslConnection/DcmDslResponseOnEvent/DcmDslRoeTxConfirmationPduId",
    ),
    "DoIP": (
        "DoIPConfigSet/DoIPInterface/DoIPChannel/DoIPPduRRxPdu/DoIPPduRRxPduRef",
        "DoIPConfigSet/DoIPInterface/DoIPChannel/DoIPPduRTxPdu/DoIPPduRTxPduRef",
    ),
    "FrArTp": (
        "FrArTpMultipleConfig/FrArTpChannel/FrArTpConnection/FrArTpRxSdu/FrArTpSduRxId",
        "FrArTpMultipleConfig/FrArTpChannel/FrArTpConnection/FrArTpTxSdu/FrArTpSduTxId",
        "FrArTpMultipleConfig/FrArTpChannel/FrArTpPdu/FrArTpPduId",
        "FrArTpMultipleConfig/FrArTpChannel/FrArTpPduFc/FrArTpPduFcId",
    ),
    "FrIf": ("FrIfConfig/FrIfPdu/FrIfPduDirection/FrIfTxPdu/FrIfTxPduId",),
    "FrNm": (
        "FrNmChannelConfig/FrNmChannel/FrNmChannelIdentifiers/FrNmRxPdu/FrNmRxPduId",
        "FrNmChannelConfig/FrNmChannel/FrNmChannelIdentifiers/FrNmTxPdu/FrNmTxConfirmationPduId",
        "FrNmChannelConfig/FrNmChannel/FrNmChannelIdentifiers/FrNmUserDataTxPdu/FrNmTxUserDataPduId",
    ),
    "FrTp": (
        "FrTpMultipleConfig/FrTpConnection/FrTpRxSdu/FrTpRxSduId",
        "FrTpMultipleConfig/FrTpConnection/FrTpTxSdu/FrTpTxSduId",
        "FrTpMultipleConfig/FrTpRxPduPool/FrTpRxPdu/FrTpRxPduId",
        "FrTpMultipleConfig/FrTpTxPduPool/FrTpTxPdu/FrTpTxConfirmationPduId",
    ),
    "IpduM": (
        "IpduMConfig/IpduMRxPathway/IpduMRxIndication/IpduMRxHandleId",
        "IpduMConfig/IpduMTxPathway/IpduMTxRequest/IpduMTxConfirmationPduId",
        "IpduMConfig/IpduMTxPathway/IpduMTxRequest/IpduMTxDynamicPart/IpduMTxDynamicHandleId",
        "IpduMConfig/IpduMTxPathway/IpduMTxRequest/IpduMTxStaticPart/IpduMTxStaticHandleId",
    ),
    "J1939Dcm": (
        "J1939DcmConfigSet/J1939DcmNode/J1939DcmDiagnosticMessageSupport/J1939DcmRxPdu/J1939DcmRxPduId",
        "J1939DcmConfigSet/J1939DcmNode/J1939DcmDiagnosticMessageSupport/J1939DcmTxPdu/J1939DcmTxPduId",
    ),
    "J1939Nm": (
        "J1939NmConfigSet/J1939NmChannel/J1939NmRxPdu/J1939NmRxPduId",
        "J1939NmConfigSet/J1939NmChannel/J1939NmTxPdu/J1939NmTxPduId",
    ),
    "J1939Rm": (
        "J1939RmConfigSet/J1939RmChannel/J1939RmAckmRxPdu/J1939RmAckmRxPduId",
        "J1939RmConfigSet/J1939RmChannel/J1939RmAckmTxPdu/J1939RmAckmTxPduId",
        "J1939RmConfigSet/J1939RmChannel/J1939RmRqstRxPdu/J1939RmRqstRxPduId",
        "J1939RmConfigSet/J1939RmChannel/J1939RmRqstTxPdu/J1939RmRqstTxPduId",
        "J1939RmConfigSet/J1939RmNode/J1939RmUser/J1939RmComIPdu/J1939RmLowerComIPdu/J1939RmLowerComIPduId",
        "J1939RmConfigSet/J1939RmNode/J1939RmUser/J1939RmComIPdu/J1939RmUpperComIPdu/J1939RmUpperComIPduId",
    ),
    "J1939Tp": (
        "J1939TpConfiguration/J1939TpRxChannel/J1939TpRxCmNPdu/J1939TpRxCmNPduId",
        "J1939TpConfiguration/J1939TpRxChannel/J1939TpRxDtNPdu/J1939TpRxDtNPduId",
        "J1939TpConfiguration/J1939TpRxChannel/J1939TpRxPg/J1939TpRxDirectNPdu/J1939TpRxDirectNPduId",
        "J1939TpConfiguration/J1939TpRxChannel/J1939TpRxPg/J1939TpRxNSdu/J1939TpRxNSduId",
        "J1939TpConfiguration/J1939TpRxChannel/J1939TpTxFcNPdu/J1939TpTxFcNPduTxConfId",
        "J1939TpConfiguration/J1939TpTxChannel/J1939TpRxFcNPdu/J1939TpRxFcNPduId",
        "J1939TpConfiguration/J1939TpTxChannel/J1939TpTxCmNPdu/J1939TpTxCmNPduTxConfId",
        "J1939TpConfiguration/J1939TpTxChannel/J1939TpTxDtNPdu/J1939TpTxDtNPduTxConfId",
        "J1939TpConfiguration/J1939TpTxChannel/J1939TpTxPg/J1939TpTxDirectNPdu/J1939TpTxDirectNPduTxConfId",
        "J1939TpConfiguration/J1939TpTxChannel/J1939TpTxPg/J1939TpTxNSdu/J1939TpTxNSduId",
    ),
    "LdCom": ("LdComConfig/LdComIPdu/LdComHandleId",),
    "LinIf": ("LinIfGlobalConfig/LinIfChannel/LinIfFrame/LinIfPduDirection/LinIfTxPdu/LinIfTxPduId",),
    "LinTp": (
        "LinTpGlobalConfig/LinTpRxNSdu/LinTpRxNSduId",
        "LinTpGlobalConfig/LinTpTxNSdu/LinTpTxNSduId",
    ),
    "PduR": (
        "PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu/PduRSourcePduHandleId",
        "PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRDestPdu/PduRDestPduHandleId",
    ),
    "SoAd": (
        "SoAdConfig/SoAdSocketRoute/SoAdSocketRouteDest/SoAdRxPduId",
        "SoAdConfig/SoAdPduRoute/SoAdTxPduId",
    ),
    "UdpNm": (
        "UdpNmGlobalConfig/UdpNmChannelConfig/UdpNmRxPdu/UdpNmRxPduId",
        "UdpNmGlobalConfig/UdpNmChannelConfig/UdpNmTxPdu/UdpNmTxConfirmationPduId",
        "UdpNmGlobalConfig/UdpNmChannelConfig/UdpNmUserDataTxPdu/UdpNmTxUserDataPduId",
    ),
    "Xcp": (
        "XcpConfig/XcpPdu/XcpRxPdu/XcpRxPduId",
        "XcpConfig/XcpPdu/XcpTxPdu/XcpTxPduId",
    ),
}
