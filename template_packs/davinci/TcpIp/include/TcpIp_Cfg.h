[!SELECT "as:modconf('TcpIp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: TcpIp_Cfg.h
 *            Module: TcpIp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (TCPIP_CFG_H)
# define TCPIP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define TCPIP_CFG_MAJOR_VERSION                    (17u)
# define TCPIP_CFG_MINOR_VERSION                    (8u)

# define TCPIP_SUPPORT_TCP_USER_TIMEOUT_OPTION            [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutOptionSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutOptionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_VERSION_INFO_API                           [!IF "node:exists(TcpIpGeneral/TcpIpVersionInfoApi)"!][!IF "TcpIpGeneral/TcpIpVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_DEV_ERROR_DETECT                           [!IF "node:exists(TcpIpGeneral/TcpIpDevErrorDetect)"!][!IF "TcpIpGeneral/TcpIpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_DEV_ERROR_REPORT                           [!IF "node:exists(TcpIpGeneral/TcpIpDevErrorDetect)"!][!IF "TcpIpGeneral/TcpIpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_MULTICORE_SUPPORT_ENABLED                  [!IF "node:exists(TcpIpGeneral/TcpIpMultiCoreSupportEnabled)"!][!IF "TcpIpGeneral/TcpIpMultiCoreSupportEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_SUPPORT_TCP_TIMESTAMP_OPTION               [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTimeStampOptionSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTimeStampOptionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_SUPPORT_IPV6_PRIVACY_EXTENSIONS            STD_OFF
# define TCPIP_SUPPORT_MLD                                STD_OFF
# define TCPIP_SUPPORT_IPV6_DLISTS                        STD_OFF
# define TCPIP_SUPPORT_IPV6_MULTICAST_LOOPBACK            STD_ON
# define TCPIP_NVM_OFFSET_INV                             0xFFFF
# define TCPIP_SOCKETID_INVALID                           0xFF
# define TCPIP_ICMP_TTL                                   [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpTtl)"!](([!"TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpTtl"!]u))[!ELSE!](64u)[!ENDIF!]
# define TCPIP_ICMP_ECHO_REPLY_MAX_LEN                    [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpEchoReplyMaxLen)"!](([!"TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpEchoReplyMaxLen"!]u))[!ELSE!](32u)[!ENDIF!]
# define TCPIP_ICMP_DESTINATION_UNREACHABLE_ENABLED       [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpDestinationUnreachableEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIcmpConfig/TcpIpIcmpDestinationUnreachableEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ICMP_V6_ECHO_DATA_BUFFER_SIZE              [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoDataBufferSize)"!](([!"TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoDataBufferSize"!]u))[!ELSE!](64u)[!ENDIF!]
# define TCPIP_ICMP_V6_ECHO_REPLY_ENABLED                 [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoReplyEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoReplyEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ICMP_V6_HOP_LIMIT                          [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6HopLimit)"!](([!"TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6HopLimit"!]u))[!ELSE!](64u)[!ENDIF!]
# define TCPIP_ICMP_V6_MSG_DESTINATION_UNREACHABLE_ENABLED [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6MsgDestinationUnreachableEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6MsgDestinationUnreachableEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ICMP_V6_MSG_PARAMETER_PROBLEM_ENABLED      [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6MsgParameterProblemEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6MsgParameterProblemEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_ICMP_V6_ECHO_REQUEST_API_ENABLED           [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoRequestApiEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6EchoRequestApiEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ICMP_V6_ERROR_MESSAGES_ENABLED             [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6ErrorMessagesEnabled)"!][!IF "TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6ErrorMessagesEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_ICMP_V6_TX_MESSAGE_BUFFER_SIZE             [!IF "node:exists(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6TxMessageBufferSize)"!](([!"TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIcmpV6Config/TcpIpIcmpV6TxMessageBufferSize"!]u))[!ELSE!](1280u)[!ENDIF!]
# define TCPIP_TCP_CONGESTION_AVOIDANCE_ENABLED           [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpCongestionAvoidanceEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpCongestionAvoidanceEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_FAST_RECOVERY_ENABLED                  [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFastRecoveryEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFastRecoveryEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_FAST_RETRANSMIT_ENABLED                [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFastRetransmitEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFastRetransmitEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_FIN_WAIT2_TIMEOUT                      [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFinWait2Timeout)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpFinWait2Timeout"!]))[!ELSE!](120.0)[!ENDIF!]
# define TCPIP_TCP_KEEP_ALIVE_ENABLED                     [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_KEEP_ALIVE_INTERVAL                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveInterval)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveInterval"!]))[!ELSE!](0.0)[!ENDIF!]
# define TCPIP_TCP_KEEP_ALIVE_PROBES_MAX                  [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveProbesMax)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveProbesMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_TCP_KEEP_ALIVE_TIME                        [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveTime)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpKeepAliveTime"!]))[!ELSE!](7200.0)[!ENDIF!]
# define TCPIP_TCP_MAX_RTX                                [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMaxRtx)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMaxRtx"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_TCP_MSL                                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMsl)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMsl"!]))[!ELSE!](120.0)[!ENDIF!]
# define TCPIP_TCP_NAGLE_ENABLED                          [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNagleEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNagleEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_TCP_RECEIVE_WINDOW_MAX                     [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpReceiveWindowMax)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpReceiveWindowMax"!]u))[!ELSE!](512u)[!ENDIF!]
# define TCPIP_TCP_RETRANSMISSION_TIMEOUT                 [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpRetransmissionTimeout)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpRetransmissionTimeout"!]))[!ELSE!](1.0)[!ENDIF!]
# define TCPIP_TCP_SLOW_START_ENABLED                     [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSlowStartEnabled)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSlowStartEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_SYN_MAX_RTX                            [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSynMaxRtx)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSynMaxRtx"!]u))[!ELSE!](255u)[!ENDIF!]
# define TCPIP_TCP_SYN_RECEIVED_TIMEOUT                   [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSynReceivedTimeout)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSynReceivedTimeout"!]))[!ELSE!](0.0)[!ENDIF!]
# define TCPIP_TCP_TTL                                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTtl)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTtl"!]u))[!ELSE!](64u)[!ENDIF!]
# define TCPIP_TCP_ENABLE_DIAG_READ_ACK_SEQ_NUM           [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpEnableDiagReadAckSeqNum)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpEnableDiagReadAckSeqNum = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_SACK_OPTION_SUPPORT                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSackOptionSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSackOptionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_MAX_NUM_OOO_SEGS_PER_SOCKET            [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMaxNumOooSegsPerSocket)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpMaxNumOooSegsPerSocket"!]u))[!ELSE!](5u)[!ENDIF!]
# define TCPIP_TCP_AVG_NUM_OOO_SEGS_PER_SOCKET            [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpAvgNumOooSegsPerSocket)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpAvgNumOooSegsPerSocket"!]u))[!ELSE!](5u)[!ENDIF!]
# define TCPIP_TCP_USER_TIMEOUT_DEF                       [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutDef)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutDef"!]))[!ELSE!](20.0)[!ENDIF!]
# define TCPIP_TCP_USER_TIMEOUT_MAX                       [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutMax)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutMax"!]))[!ELSE!](300.0)[!ENDIF!]
# define TCPIP_TCP_USER_TIMEOUT_MIN                       [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutMin)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutMin"!]))[!ELSE!](5.0)[!ENDIF!]
# define TCPIP_TCP_USER_TIMEOUT_OPTION_SUPPORT            [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutOptionSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpUserTimeoutOptionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_TIME_STAMP_OPTION_SUPPORT              [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTimeStampOptionSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTimeStampOptionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_NAGLE_TIMEOUT                          [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNagleTimeout)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNagleTimeout"!]))[!ELSE!](0.0)[!ENDIF!]
# define TCPIP_TCP_TX_RESET_QUEUE_SIZE                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTxResetQueueSize)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTxResetQueueSize"!]u))[!ELSE!](8u)[!ENDIF!]
# define TCPIP_TCP_TX_RETRY_QUEUE_SIZE                    [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTxRetryQueueSize)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpTxRetryQueueSize"!]u))[!ELSE!](10u)[!ENDIF!]
# define TCPIP_TCP_OUT_OF_ORDER_RX_SUPPORT                [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpOutOfOrderRxSupport)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpOutOfOrderRxSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_TCP_RETRANSMISSION_TIMEOUT_MAX             [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpRetransmissionTimeoutMax)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpRetransmissionTimeoutMax"!]))[!ELSE!](60.0)[!ENDIF!]
# define TCPIP_TCP_NO_RST_INV_SOCKET                      [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNoRstInvSocket)"!][!IF "TcpIpConfig/TcpIpTcpConfig/TcpIpTcpNoRstInvSocket = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_PORT_MIN                               [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpPortMin)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpPortMin"!]u))[!ELSE!](49152u)[!ENDIF!]
# define TCPIP_TCP_PORT_MAX                               [!IF "node:exists(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpPortMax)"!](([!"TcpIpConfig/TcpIpTcpConfig/TcpIpTcpPortMax"!]u))[!ELSE!](65535u)[!ENDIF!]
# define TCPIP_UDP_TTL                                    [!IF "node:exists(TcpIpConfig/TcpIpUdpConfig/TcpIpUdpTtl)"!](([!"TcpIpConfig/TcpIpUdpConfig/TcpIpUdpTtl"!]u))[!ELSE!](64u)[!ENDIF!]
# define TCPIP_UDP_TX_RETRY_QUEUE_SIZE                    [!IF "node:exists(TcpIpConfig/TcpIpUdpConfig/TcpIpUdpTxRetryQueueSize)"!](([!"TcpIpConfig/TcpIpUdpConfig/TcpIpUdpTxRetryQueueSize"!]u))[!ELSE!](1u)[!ENDIF!]
# define TCPIP_UDP_PORT_MIN                               [!IF "node:exists(TcpIpConfig/TcpIpUdpConfig/TcpIpUdpPortMin)"!](([!"TcpIpConfig/TcpIpUdpConfig/TcpIpUdpPortMin"!]u))[!ELSE!](49152u)[!ENDIF!]
# define TCPIP_UDP_PORT_MAX                               [!IF "node:exists(TcpIpConfig/TcpIpUdpConfig/TcpIpUdpPortMax)"!](([!"TcpIpConfig/TcpIpUdpConfig/TcpIpUdpPortMax"!]u))[!ELSE!](65535u)[!ENDIF!]
# define TCPIP_TLS_MAX_CONNECTIONS                        [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxConnections)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxConnections"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_TLS_MAX_SERVER_INSTANCES                   [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxServerInstances)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxServerInstances"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_TLS_SUPPORT_MASTER_SECRET_ACCESS           [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportMasterSecretAccess)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportMasterSecretAccess = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TLS_CLEAR_BUFFER_AFTER_HANDSHAKE           [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsClearBufferAfterHandshake)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsClearBufferAfterHandshake = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_TLS_SUPPORT_ERROR_INDICATION_CALLOUT       [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportErrorIndicationCallout)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportErrorIndicationCallout = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TLS_MAX_NUM_DISTINGUISHED_NAMES            [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumDistinguishedNames)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumDistinguishedNames"!]u))[!ELSE!](10u)[!ENDIF!]
# define TCPIP_TLS_MAX_NUM_CERTIFICATES                   [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumCertificates)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumCertificates"!]u))[!ELSE!](5u)[!ENDIF!]
# define TCPIP_TLS_SECRETS_VIA_NSS_FRAME                  [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSecretsViaNssFrame)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSecretsViaNssFrame = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TLS_NSS_FRAME_PORT_ASSIGNMENT              [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsNssFramePortAssignment)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsNssFramePortAssignment"!]u))[!ELSE!](54321u)[!ENDIF!]
# define TCPIP_TLS_SUPPORT_SECRET_ACCESS                  [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportSecretAccess)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsSupportSecretAccess = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TLS_USE_KEY_UPDATE_CALLOUT                 [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsUseKeyUpdateCallout)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsUseKeyUpdateCallout = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TLS_MAX_PSK_IDENTITY_LENGTH                [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxPskIdentityLength)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxPskIdentityLength"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_TLS_REJECT_EARLY_DATA_EXTENSION_IN_TICKET  [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsRejectEarlyDataExtensionInTicket)"!][!IF "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsRejectEarlyDataExtensionInTicket = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_TLS_MIN_TICKET_LIFETIME                    [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMinTicketLifetime)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMinTicketLifetime"!]))[!ELSE!](20.0)[!ENDIF!]
# define TCPIP_TLS_MAX_TICKET_LIFETIME                    [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxTicketLifetime)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxTicketLifetime"!]))[!ELSE!](86400.0)[!ENDIF!]
# define TCPIP_TLS_MAX_ACCEPTANCE_TICKET_TIME             [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxAcceptanceTicketTime)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxAcceptanceTicketTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define TCPIP_TLS_MIN_REMAINING_TICKET_LIFETIME          [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMinRemainingTicketLifetime)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMinRemainingTicketLifetime"!]))[!ELSE!](5.0)[!ENDIF!]
# define TCPIP_TLS_MAX_NUM_SIG_ALGS_IN_CERT_REQ_MSG       [!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumSigAlgsInCertReqMsg)"!](([!"TcpIpConfig/TcpIpTlsConfig/TcpIpTlsMaxNumSigAlgsInCertReqMsg"!]u))[!ELSE!](10u)[!ENDIF!]
# define TCPIP_BUFFER_MEMORY                              [!IF "node:exists(TcpIpGeneral/TcpIpBufferMemory)"!](([!"TcpIpGeneral/TcpIpBufferMemory"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_DHCP_SERVER_ENABLED                        [!IF "node:exists(TcpIpGeneral/TcpIpDhcpServerEnabled)"!][!IF "TcpIpGeneral/TcpIpDhcpServerEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_MAIN_FUNCTION_PERIOD                       [!IF "node:exists(TcpIpGeneral/TcpIpMainFunctionPeriod)"!](([!"TcpIpGeneral/TcpIpMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define TCPIP_RESET_IP_ASSIGNMENT_API                    [!IF "node:exists(TcpIpGeneral/TcpIpResetIpAssignmentApi)"!][!IF "TcpIpGeneral/TcpIpResetIpAssignmentApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_SCALABILITY_CLASS                          [!IF "node:exists(TcpIpGeneral/TcpIpScalabilityClass)"!][!"TcpIpGeneral/TcpIpScalabilityClass"!][!ELSE!]SC1[!ENDIF!]
# define TCPIP_TCP_ENABLED                                [!IF "node:exists(TcpIpGeneral/TcpIpTcpEnabled)"!][!IF "TcpIpGeneral/TcpIpTcpEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_TCP_SOCKET_MAX                             [!IF "node:exists(TcpIpGeneral/TcpIpTcpSocketMax)"!](([!"TcpIpGeneral/TcpIpTcpSocketMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_UDP_ENABLED                                [!IF "node:exists(TcpIpGeneral/TcpIpUdpEnabled)"!][!IF "TcpIpGeneral/TcpIpUdpEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_UDP_SOCKET_MAX                             [!IF "node:exists(TcpIpGeneral/TcpIpUdpSocketMax)"!](([!"TcpIpGeneral/TcpIpUdpSocketMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_DIAG_EXTENSIONS_ENABLED                    [!IF "node:exists(TcpIpGeneral/TcpIpDiagExtensionsEnabled)"!][!IF "TcpIpGeneral/TcpIpDiagExtensionsEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_MAIN_FUNCTION_SPLIT_ENABLED                [!IF "node:exists(TcpIpGeneral/TcpIpMainFunctionSplitEnabled)"!][!IF "TcpIpGeneral/TcpIpMainFunctionSplitEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_SAFE_BSW_CHECKS                            [!IF "node:exists(TcpIpGeneral/TcpIpSafeBswChecks)"!][!IF "TcpIpGeneral/TcpIpSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_GET_DHCP_STATUS_API                        [!IF "node:exists(TcpIpGeneral/TcpIpGetDhcpStatusApi)"!][!IF "TcpIpGeneral/TcpIpGetDhcpStatusApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_SEC_ENABLED                             [!IF "node:exists(TcpIpGeneral/TcpIpIpSecEnabled)"!][!IF "TcpIpGeneral/TcpIpIpSecEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_GET_AND_RESET_MEASUREMENT_DATA_API         [!IF "node:exists(TcpIpGeneral/TcpIpGetAndResetMeasurementDataApi)"!][!IF "TcpIpGeneral/TcpIpGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ASR_TLS_ENABLED                            [!IF "node:exists(TcpIpGeneral/TcpIpAsrTlsEnabled)"!][!IF "TcpIpGeneral/TcpIpAsrTlsEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ENABLE_SECURITY_EVENT_REPORTING            [!IF "node:exists(TcpIpGeneral/TcpIpEnableSecurityEventReporting)"!][!IF "TcpIpGeneral/TcpIpEnableSecurityEventReporting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ARP_ENABLED                                [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpArpEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpArpEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_AUTO_IP_ENABLED                            [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpAutoIpEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpAutoIpEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_DHCP_CLIENT_ENABLED                        [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpDhcpClientEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpDhcpClientEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_ICMP_ENABLED                               [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpIcmpEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpIcmpEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_IP_V4_ENABLED                              [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpIpV4Enabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpIpV4Enabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_LOCAL_ADDR_IPV4_ENTRIES_MAX                [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpLocalAddrIpv4EntriesMax)"!](([!"TcpIpGeneral/TcpIpIpV4General/TcpIpLocalAddrIpv4EntriesMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_PATH_MTU_DISCOVERY_ENABLED                 [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpPathMtuDiscoveryEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpPathMtuDiscoveryEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_V4_ETH_IF_UPDATE_PHYS_ADDR_FILTER_API_ENABLED [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpIpV4EthIfUpdatePhysAddrFilterApiEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpIpV4EthIfUpdatePhysAddrFilterApiEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_ARP_DISCARDED_ENTRY_HANDLING               [!IF "node:exists(TcpIpGeneral/TcpIpIpV4General/TcpIpArpDiscardedEntryHandling)"!][!IF "TcpIpGeneral/TcpIpIpV4General/TcpIpArpDiscardedEntryHandling = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_DHCP_V6_CLIENT_ENABLED                     [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpDhcpV6ClientEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpDhcpV6ClientEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_V6_ENABLED                              [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6Enabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6Enabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_V6_PATH_MTU_DISCOVERY_ENABLED           [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6PathMtuDiscoveryEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6PathMtuDiscoveryEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_LOCAL_ADDR_IPV6_ENTRIES_MAX                [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpLocalAddrIpv6EntriesMax)"!](([!"TcpIpGeneral/TcpIpIpV6General/TcpIpLocalAddrIpv6EntriesMax"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_NDP_ADDRESS_RESOLUTION_UNRECHABILITY_DETECTION_ENABLED [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpNdpAddressResolutionUnrechabilityDetectionEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpNdpAddressResolutionUnrechabilityDetectionEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_NDP_PREFIX_AND_ROUTER_DISCOVERY_ENABLED    [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpNdpPrefixAndRouterDiscoveryEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpNdpPrefixAndRouterDiscoveryEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_IP_V6_ETH_IF_UPDATE_PHYS_ADDR_FILTER_API_ENABLED [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6EthIfUpdatePhysAddrFilterApiEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6EthIfUpdatePhysAddrFilterApiEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_IP_V6_SET_TRAFFIC_CLASS_AND_FLOW_LABEL_API_ENABLED [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6SetTrafficClassAndFlowLabelApiEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6SetTrafficClassAndFlowLabelApiEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_V6_EXTENDED_DEST_ADDR_VALIDATION_ENABLED [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6ExtendedDestAddrValidationEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6ExtendedDestAddrValidationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_IP_V6_CACHE_LOOKUP_OPTIMIZATION_ENABLED    [!IF "node:exists(TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6CacheLookupOptimizationEnabled)"!][!IF "TcpIpGeneral/TcpIpIpV6General/TcpIpIpV6CacheLookupOptimizationEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_OUT_OF_BOUNDS_WRITE_PROTECTION_STRATEGY    [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsWriteProtectionStrategy)"!][!"TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsWriteProtectionStrategy"!][!ELSE!]NONE[!ENDIF!]
# define TCPIP_OUT_OF_BOUNDS_WRITE_SANITIZER              [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsWriteSanitizer)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsWriteSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_OUT_OF_BOUNDS_READ_SANITIZER               [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsReadSanitizer)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpOutOfBoundsReadSanitizer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_REDUCE_CONSTANT_DATA2_DEFINE               [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceConstantData2Define)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpReduceConstantData2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_BOOL_DATA_IN_ARRAY_OF_STRUCT_STRATEGY      [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpBoolDataInArrayOfStructStrategy)"!][!"TcpIpGeneral/TcpIpGeneration/TcpIpBoolDataInArrayOfStructStrategy"!][!ELSE!]BITMASKING[!ENDIF!]
# define TCPIP_DEDUPLICATE_INDIRECTED_DATA                [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpDeduplicateIndirectedData)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpDeduplicateIndirectedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define TCPIP_DATA_DEDUPLICATION_STRATEGY                [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpDataDeduplicationStrategy)"!][!"TcpIpGeneral/TcpIpGeneration/TcpIpDataDeduplicationStrategy"!][!ELSE!]NONE[!ENDIF!]
# define TCPIP_REDUCE_BOOL_DATA_BY_NEGATION_THRESHOLD     [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNegationThreshold)"!](([!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNegationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define TCPIP_REDUCE_BOOL_DATA_BY_NUMERICAL_COMPARISON_THRESHOLD [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalComparisonThreshold)"!](([!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalComparisonThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define TCPIP_REDUCE_BOOL_DATA_BY_NUMERICAL_RELATION_THRESHOLD [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalRelationThreshold)"!](([!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalRelationThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define TCPIP_REDUCE_BOOL_DATA_BY_NUMERICAL_OPERAND_STRATEGY [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalOperandStrategy)"!][!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceBoolDataByNumericalOperandStrategy"!][!ELSE!]DEDUPLICATE_DATA_WITH_ANY_VALUE[!ENDIF!]
# define TCPIP_REDUCE_NUMERICAL_DATA_BY_OFFSET_THRESHOLD  [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceNumericalDataByOffsetThreshold)"!](([!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceNumericalDataByOffsetThreshold"!]u))[!ELSE!](0u)[!ENDIF!]
# define TCPIP_REDUCE_NUMERICAL_DATA_BY_ARRAY_SUBTRACTION_THRESHOLD [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceNumericalDataByArraySubtractionThreshold)"!](([!"TcpIpGeneral/TcpIpGeneration/TcpIpReduceNumericalDataByArraySubtractionThreshold"!]u))[!ELSE!](2u)[!ENDIF!]
# define TCPIP_REDUCE_DATA_BY_STREAMING                   [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReduceDataByStreaming)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpReduceDataByStreaming = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_SHORT_SYMBOLS                              [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpShortSymbols)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpShortSymbols = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_INTERFACES_FOR_DEACTIVATED_DATA            [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpInterfacesForDeactivatedData)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpInterfacesForDeactivatedData = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_REFERRING_KEYS_IN_COMMENTS                 [!IF "node:exists(TcpIpGeneral/TcpIpGeneration/TcpIpReferringKeysInComments)"!][!IF "TcpIpGeneral/TcpIpGeneration/TcpIpReferringKeysInComments = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define TCPIP_NUM_OF_CTRL                                ([!"num:i(count(TcpIpConfig/TcpIpCtrl/*))"!]u)
# define TCPIP_NUM_OF_DHCP_SERVER_CONFIG                  ([!"num:i(count(TcpIpConfig/TcpIpDhcpServerConfig/*))"!]u)
# define TCPIP_NUM_OF_ARP_CONFIG                          ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpArpConfig/*))"!]u)
# define TCPIP_NUM_OF_AUTO_IP_CONFIG                      ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpAutoIpConfig/*))"!]u)
# define TCPIP_NUM_OF_DHCP_CONFIG                         ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpDhcpConfig/*))"!]u)
# define TCPIP_NUM_OF_IP_FRAGMENTATION_CONFIG             ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpIpFragmentationConfig/*))"!]u)
# define TCPIP_NUM_OF_STATIC_ARP_TABLE                    ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV4Config/TcpIpStaticArpTable/*))"!]u)
# define TCPIP_NUM_OF_DHCP_V6_CONFIG                      ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpDhcpV6Config/*))"!]u)
# define TCPIP_NUM_OF_IP_V6_FRAGMENTATION_CONFIG          ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpIpV6FragmentationConfig/*))"!]u)
# define TCPIP_NUM_OF_NDP_CONFIG                          ([!"num:i(count(TcpIpConfig/TcpIpIpConfig/TcpIpIpV6Config/TcpIpNdpConfig/*))"!]u)
# define TCPIP_NUM_OF_LOCAL_ADDR                          ([!"num:i(count(TcpIpConfig/TcpIpLocalAddr/*))"!]u)
# define TCPIP_NUM_OF_SOCKET_OWNER                        ([!"num:i(count(TcpIpConfig/TcpIpSocketOwnerConfig/TcpIpSocketOwner/*))"!]u)
# define TCPIP_NUM_OF_TCP_SOCKET_BUFFER                   ([!"num:i(count(TcpIpConfig/TcpIpTcpConfig/TcpIpTcpSocketBuffer/*))"!]u)
# define TCPIP_NUM_OF_UDP_TX_REQ_LIST                     ([!"num:i(count(TcpIpConfig/TcpIpUdpConfig/TcpIpUdpTxReqList/*))"!]u)
# define TCPIP_NUM_OF_IP_SEC_CONFIG_SET                   ([!"num:i(count(TcpIpConfig/TcpIpIpSecConfigSet/*))"!]u)
# define TCPIP_NUM_OF_TLS_CERTIFICATE_IDENTITY            ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsCertificateIdentity/*))"!]u)
# define TCPIP_NUM_OF_TLS_CIPHERSUITE_DEFINITION          ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsCiphersuiteDefinition/*))"!]u)
# define TCPIP_NUM_OF_TLS_CIPHERSUITE_WORKER              ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsCiphersuiteWorker/*))"!]u)
# define TCPIP_NUM_OF_TLS_HANDSHAKE                       ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsHandshake/*))"!]u)
# define TCPIP_NUM_OF_TLS_PSK_IDENTITY                    ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsPskIdentity/*))"!]u)
# define TCPIP_NUM_OF_TLS_CONNECTION                      ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsConnection/*))"!]u)
# define TCPIP_NUM_OF_TLS_CONNECTION_GROUP                ([!"num:i(count(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsConnectionGroup/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(TcpIpConfig/TcpIpLocalAddr)"!][!//
[!LOOP "TcpIpConfig/TcpIpLocalAddr/*"!][!//
[!IF "node:exists(TcpIpAddrId)"!][!//
# define TcpIpConf_TcpIpLocalAddr_[!"@name"!] ([!"TcpIpAddrId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(TcpIpConfig/TcpIpSocketOwnerConfig/TcpIpSocketOwner)"!][!//
[!LOOP "TcpIpConfig/TcpIpSocketOwnerConfig/TcpIpSocketOwner/*"!][!//
[!IF "node:exists(TcpIpSocketOwnerId)"!][!//
# define TcpIpConf_TcpIpSocketOwner_[!"@name"!] ([!"TcpIpSocketOwnerId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsCiphersuiteDefinition)"!][!//
[!LOOP "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsCiphersuites/TcpIpTlsCiphersuiteDefinition/*"!][!//
[!IF "node:exists(TcpIpTlsCiphersuiteId)"!][!//
# define TcpIpConf_TcpIpTlsCiphersuiteDefinition_[!"@name"!] ([!"TcpIpTlsCiphersuiteId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(TcpIpConfig/TcpIpTlsConfig/TcpIpTlsConnection)"!][!//
[!LOOP "TcpIpConfig/TcpIpTlsConfig/TcpIpTlsConnection/*"!][!//
[!IF "node:exists(TcpIpTlsConnectionId)"!][!//
# define TcpIpConf_TcpIpTlsConnection_[!"@name"!] ([!"TcpIpTlsConnectionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* TCPIP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: TcpIp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
