[!SELECT "as:modconf('Etm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Etm_Cfg.h
 *            Module: Etm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (ETM_CFG_H)
# define ETM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "TcpIp_Cfg.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define ETM_CFG_MAJOR_VERSION                    (10u)
# define ETM_CFG_MINOR_VERSION                    (1u)

# define ETM_VERSION_INFO_API                             [!IF "node:exists(EtmGeneral/EtmVersionInfoApi)"!][!IF "EtmGeneral/EtmVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_DEV_ERROR_DETECT                             [!IF "node:exists(EtmGeneral/EtmDevErrorDetect)"!][!IF "EtmGeneral/EtmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETM_MAIN_FUNCTION_CYCLE_TIME                     [!IF "node:exists(EtmGeneral/EtmMainFunctionCycleTime)"!](([!"EtmGeneral/EtmMainFunctionCycleTime"!]))[!ELSE!](0.005)[!ENDIF!]
# define ETM_SERVICE_ID                                   [!IF "node:exists(EtmConfig/EtmServiceId)"!](([!"EtmConfig/EtmServiceId"!]u))[!ELSE!](261u)[!ENDIF!]
# define ETM_STUB_LISTEN_PORT                             [!IF "node:exists(EtmConfig/EtmStubListenPort)"!](([!"EtmConfig/EtmStubListenPort"!]u))[!ELSE!](10000u)[!ENDIF!]
# define ETM_PROTOCOL_VERSION                             [!IF "node:exists(EtmConfig/EtmProtocolVersion)"!][!"EtmConfig/EtmProtocolVersion"!][!ELSE!]Version_1_2_0[!ENDIF!]
# define ETM_MAX_FORWARD_LENGTH                           [!IF "node:exists(EtmConfig/EtmMaxForwardLength)"!](([!"EtmConfig/EtmMaxForwardLength"!]u))[!ELSE!](1500u)[!ENDIF!]
# define ETM_SUPPORT_ANY_ADDRESSES                        [!IF "node:exists(EtmConfig/EtmSupportAnyAddresses)"!][!IF "EtmConfig/EtmSupportAnyAddresses = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_SUPPORT_DEFAULT_ADDRESSES                    [!IF "node:exists(EtmConfig/EtmSupportDefaultAddresses)"!][!IF "EtmConfig/EtmSupportDefaultAddresses = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_SUPPORT_MULTICAST_ADDRESSES                  [!IF "node:exists(EtmConfig/EtmSupportMulticastAddresses)"!][!IF "EtmConfig/EtmSupportMulticastAddresses = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_NUMBER_TEST_CHANNELS_UDP                     [!IF "node:exists(EtmConfig/EtmNumberTestChannelsUdp)"!](([!"EtmConfig/EtmNumberTestChannelsUdp"!]u))[!ELSE!](1u)[!ENDIF!]
# define ETM_NUMBER_TEST_CHANNELS_TCP                     [!IF "node:exists(EtmConfig/EtmNumberTestChannelsTcp)"!](([!"EtmConfig/EtmNumberTestChannelsTcp"!]u))[!ELSE!](1u)[!ENDIF!]
# define ETM_NUMBER_TEST_CHANNELS_TCP_LISTEN              [!IF "node:exists(EtmConfig/EtmNumberTestChannelsTcpListen)"!](([!"EtmConfig/EtmNumberTestChannelsTcpListen"!]u))[!ELSE!](1u)[!ENDIF!]
# define ETM_TCP_TEST_CHANNEL_BUFFER_SIZE_RX              [!IF "node:exists(EtmConfig/EtmTcpTestChannelBufferSizeRx)"!](([!"EtmConfig/EtmTcpTestChannelBufferSizeRx"!]u))[!ELSE!](1500u)[!ENDIF!]
# define ETM_TCP_TEST_CHANNEL_BUFFER_SIZE_TX              [!IF "node:exists(EtmConfig/EtmTcpTestChannelBufferSizeTx)"!](([!"EtmConfig/EtmTcpTestChannelBufferSizeTx"!]u))[!ELSE!](1500u)[!ENDIF!]
# define ETM_TCP_COMMAND_CHANNEL_BUFFER_SIZE_RX           [!IF "node:exists(EtmConfig/EtmTcpCommandChannelBufferSizeRx)"!](([!"EtmConfig/EtmTcpCommandChannelBufferSizeRx"!]u))[!ELSE!](256u)[!ENDIF!]
# define ETM_TCP_COMMAND_CHANNEL_BUFFER_SIZE_TX           [!IF "node:exists(EtmConfig/EtmTcpCommandChannelBufferSizeTx)"!](([!"EtmConfig/EtmTcpCommandChannelBufferSizeTx"!]u))[!ELSE!](256u)[!ENDIF!]
# define ETM_COMMAND_CHANNEL_UDP_V4                       [!IF "node:exists(EtmConfig/EtmCommandChannelUdpV4)"!][!IF "EtmConfig/EtmCommandChannelUdpV4 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define ETM_COMMAND_CHANNEL_UDP_V6                       [!IF "node:exists(EtmConfig/EtmCommandChannelUdpV6)"!][!IF "EtmConfig/EtmCommandChannelUdpV6 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_COMMAND_CHANNEL_TCP_V4                       [!IF "node:exists(EtmConfig/EtmCommandChannelTcpV4)"!][!IF "EtmConfig/EtmCommandChannelTcpV4 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_COMMAND_CHANNEL_TCP_V6                       [!IF "node:exists(EtmConfig/EtmCommandChannelTcpV6)"!][!IF "EtmConfig/EtmCommandChannelTcpV6 = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_COMMAND_CHANNEL_ETH_IF                       [!IF "node:exists(EtmConfig/EtmCommandChannelEthIf)"!][!IF "EtmConfig/EtmCommandChannelEthIf = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_STUB_MAX_COMMAND_SIZE                        [!IF "node:exists(EtmConfig/EtmStubMaxCommandSize)"!](([!"EtmConfig/EtmStubMaxCommandSize"!]u))[!ELSE!](100u)[!ENDIF!]
# define ETM_USE_ETH_SERVICE_PRIMITIVES                   [!IF "node:exists(EtmConfig/EtmUseEthServicePrimitives)"!][!IF "EtmConfig/EtmUseEthServicePrimitives = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_USE_PHY_SERVICE_PRIMITIVES                   [!IF "node:exists(EtmConfig/EtmUsePhyServicePrimitives)"!][!IF "EtmConfig/EtmUsePhyServicePrimitives = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_USE_DHCP_SERVICE_PRIMITIVES                  [!IF "node:exists(EtmConfig/EtmUseDhcpServicePrimitives)"!][!IF "EtmConfig/EtmUseDhcpServicePrimitives = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_ENABLE_APPL_USER_FUNCTION                    [!IF "node:exists(EtmConfig/EtmEnableApplUserFunction)"!][!IF "EtmConfig/EtmEnableApplUserFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_ENABLE_APPL_INIT_FUNCTION                    [!IF "node:exists(EtmConfig/EtmEnableApplInitFunction)"!][!IF "EtmConfig/EtmEnableApplInitFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_ENABLE_APPL_MAIN_FUNCTION                    [!IF "node:exists(EtmConfig/EtmEnableApplMainFunction)"!][!IF "EtmConfig/EtmEnableApplMainFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_USE_TCP_IP_INTERNAL_ERROR_CODES              [!IF "node:exists(EtmUserConfig/EtmUseTcpIpInternalErrorCodes)"!][!IF "EtmUserConfig/EtmUseTcpIpInternalErrorCodes = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define ETM_PROCESSING                                   [!IF "node:exists(EtmNvmBlock/EtmProcessing)"!][!"EtmNvmBlock/EtmProcessing"!][!ELSE!]DEFAULT_INACTIVE[!ENDIF!]
# define ETM_NUM_OF_ETH_INTERFACE_CONFIG                  ([!"num:i(count(EtmConfig/EtmEthInterfaceConfig/*))"!]u)
# define ETM_NUM_OF_PHY_INTERFACE_CONFIG                  ([!"num:i(count(EtmConfig/EtmPhyInterfaceConfig/*))"!]u)
# define ETM_NUM_OF_DHCP_INTERFACE_CONFIG                 ([!"num:i(count(EtmConfig/EtmDhcpInterfaceConfig/*))"!]u)

#endif /* ETM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Etm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
