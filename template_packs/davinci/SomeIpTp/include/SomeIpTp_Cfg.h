[!SELECT "as:modconf('SomeIpTp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: SomeIpTp_Cfg.h
 *            Module: SomeIpTp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (SOMEIPTP_CFG_H)
# define SOMEIPTP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define SOMEIPTP_CFG_MAJOR_VERSION                    (6u)
# define SOMEIPTP_CFG_MINOR_VERSION                    (0u)

# define SOMEIPTP_DEV_ERROR_DETECT                        [!IF "node:exists(SomeIpTpGeneral/SomeIpTpDevErrorDetect)"!][!IF "SomeIpTpGeneral/SomeIpTpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOMEIPTP_DEV_ERROR_REPORT                        [!IF "node:exists(SomeIpTpGeneral/SomeIpTpDevErrorDetect)"!][!IF "SomeIpTpGeneral/SomeIpTpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOMEIPTP_VERSION_INFO_API                        [!IF "node:exists(SomeIpTpGeneral/SomeIpTpVersionInfoApi)"!][!IF "SomeIpTpGeneral/SomeIpTpVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define SOMEIPTP_RUNTIME_ERROR_REPORT                    [!IF "node:exists(SomeIpTpGeneral/SomeIpTpRuntimeErrorReport)"!][!IF "SomeIpTpGeneral/SomeIpTpRuntimeErrorReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOMEIPTP_RX_MAIN_FUNCTION_PERIOD                 [!IF "node:exists(SomeIpTpGeneral/SomeIpTpRxMainFunctionPeriod)"!](([!"SomeIpTpGeneral/SomeIpTpRxMainFunctionPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define SOMEIPTP_TX_MAIN_FUNCTION_PERIOD                 [!IF "node:exists(SomeIpTpGeneral/SomeIpTpTxMainFunctionPeriod)"!](([!"SomeIpTpGeneral/SomeIpTpTxMainFunctionPeriod"!]))[!ELSE!](0.001)[!ENDIF!]
# define SOMEIPTP_SAFE_BSW_CHECKS                         [!IF "node:exists(SomeIpTpGeneral/SomeIpTpSafeBswChecks)"!][!IF "SomeIpTpGeneral/SomeIpTpSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define SOMEIPTP_NUM_OF_CHANNEL                          ([!"num:i(count(SomeIpTpChannel/*))"!]u)

#endif /* SOMEIPTP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: SomeIpTp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
