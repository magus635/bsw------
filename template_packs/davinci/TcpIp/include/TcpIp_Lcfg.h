[!SELECT "as:modconf('TcpIp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: TcpIp_Lcfg.h
 *            Module: TcpIp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (TCPIP_LCFG_H)
# define TCPIP_LCFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "IpBase.h"
# include "TcpIp_Cfg.h"
# include "TcpIp_Types.h"
# include "TcpIp_IpV6_Types.h"
# include "Dem.h"
# include "IdsM.h"
# include "Csm.h"
# include "KeyM.h"
# include "TcpIp_Tls_Types.h"
# include "Os.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define TCPIP_IPV4_ADDR_ASSIGNMENT_FLAG_LIFETIME_STORE   0x80u
# define TCPIP_IPV4_ADDR_ASSIGNMENT_FLAG_AUTO_TRIGGER     0x40u
# define IPV6_DHCPV6_MODE_DISABLED                        0
# define IPV6_DHCPV6_MODE_MANUAL                          1
# define IPV6_DHCPV6_MODE_AUTOMATIC                       2
# define TCPIP_DHCPV6_DUID_MAX_LEN                        130
# define TCPIP_DHCPV6_OPT_STACK_SIZE                      2
# define TCPIP_IPV6GENERAL_IDX                            0
# define TCPIP_IPV4GENERAL_IDX                            0
# define TCPIP_UDP_TX_RETRY_QUEUE_POOL_IDX                0
# define TCPIP_TCPCONFIG_IDX                              0
# define TCPIP_UDPCONFIG_IDX                              0
# define TCPIP_ICMPV4CONFIG_IDX                           0
# define TCPIP_IDSMEVENT_IDX                              0
# define TCPIP_INV_DEM_ID                                 0xFFu
# define TCPIP_DHCPV4SERVER_ANY_SWITCH_OR_PORT_IDX        0xFF

#endif /* TCPIP_LCFG_H */

/**********************************************************************************************************************
 *  END OF FILE: TcpIp_Lcfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
