[!SELECT "as:modconf('VTTEth')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTEth_Cfg.h
 *            Module: VTTEth
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTETH_CFG_H)
# define VTTETH_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTETH_CFG_MAJOR_VERSION                    (12u)
# define VTTETH_CFG_MINOR_VERSION                    (0u)

# define VTTETH_ETH_DEV_ERROR_DETECT                      [!IF "node:exists(EthGeneral/EthDevErrorDetect)"!][!IF "EthGeneral/EthDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETH_ETH_VERSION_INFO_API                      [!IF "node:exists(EthGeneral/EthVersionInfoApi)"!][!IF "EthGeneral/EthVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_VERSION_INFO_API_MACRO                [!IF "node:exists(EthGeneral/EthVersionInfoApiMacro)"!][!IF "EthGeneral/EthVersionInfoApiMacro = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_INDEX                                 [!IF "node:exists(EthGeneral/EthIndex)"!](([!"EthGeneral/EthIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTETH_ETH_MAX_CTRLS_SUPPORTED                   [!IF "node:exists(EthGeneral/EthMaxCtrlsSupported)"!](([!"EthGeneral/EthMaxCtrlsSupported"!]u))[!ELSE!](1u)[!ENDIF!]
# define VTTETH_ETH_UPDATE_PHYS_ADDR_FILTER               [!IF "node:exists(EthGeneral/EthUpdatePhysAddrFilter)"!][!IF "EthGeneral/EthUpdatePhysAddrFilter = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETH_ETH_ENABLE_RX_INTERRUPT                   [!IF "node:exists(EthGeneral/EthEnableRxInterrupt)"!][!IF "EthGeneral/EthEnableRxInterrupt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETH_ETH_ENABLE_TX_INTERRUPT                   [!IF "node:exists(EthGeneral/EthEnableTxInterrupt)"!][!IF "EthGeneral/EthEnableTxInterrupt = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETH_ETH_OS_ISR_CATEGORY                       [!IF "node:exists(EthGeneral/EthOsIsrCategory)"!][!"EthGeneral/EthOsIsrCategory"!][!ELSE!]CATEGORY_2[!ENDIF!]
# define VTTETH_ETH_ENABLE_EXPLICIT_BUFFER_MAPPING        [!IF "node:exists(EthGeneral/EthEnableExplicitBufferMapping)"!][!IF "EthGeneral/EthEnableExplicitBufferMapping = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_RUNTIME_MEASUREMENT_SUPPORT           [!IF "node:exists(EthGeneral/EthRuntimeMeasurementSupport)"!][!IF "EthGeneral/EthRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_ENABLE_ZERO_COPY_EXTENSIONS           [!IF "node:exists(EthGeneral/EthEnableZeroCopyExtensions)"!][!IF "EthGeneral/EthEnableZeroCopyExtensions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_ENABLE_HEADER_ACCESS_API              [!IF "node:exists(EthGeneral/EthEnableHeaderAccessApi)"!][!IF "EthGeneral/EthEnableHeaderAccessApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_ZERO_COPY_BUFFER_START_OFFSET         [!IF "node:exists(EthGeneral/EthZeroCopyBufferStartOffset)"!](([!"EthGeneral/EthZeroCopyBufferStartOffset"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTETH_ETH_USE_PERIPHERAL_ACCESS_API             [!IF "node:exists(EthGeneral/EthUsePeripheralAccessApi)"!][!IF "EthGeneral/EthUsePeripheralAccessApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_RUNTIME_ENVIRONMENT                   [!IF "node:exists(EthGeneral/EthRuntimeEnvironment)"!][!"EthGeneral/EthRuntimeEnvironment"!][!ELSE!]ETH_AUTOSAR_OS[!ENDIF!]
# define VTTETH_ETH_SAFE_BSW_CHECKS                       [!IF "node:exists(EthGeneral/EthSafeBswChecks)"!][!IF "EthGeneral/EthSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_MAIN_FUNCTION_PERIOD                  [!IF "node:exists(EthGeneral/EthMainFunctionPeriod)"!](([!"EthGeneral/EthMainFunctionPeriod"!]))[!ELSE!](0.02)[!ENDIF!]
# define VTTETH_ETH_GET_ETHER_STATS_API                   [!IF "node:exists(EthGeneral/EthGetEtherStatsApi)"!][!IF "EthGeneral/EthGetEtherStatsApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTETH_ETH_GET_AND_RESET_MEASUREMENT_DATA_API    [!IF "node:exists(EthGeneral/EthGetAndResetMeasurementDataApi)"!][!IF "EthGeneral/EthGetAndResetMeasurementDataApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTETH_NUM_OF_ETH_CTRL_CONFIG                    ([!"num:i(count(EthConfigSet/EthCtrlConfig/*))"!]u)

#endif /* VTTETH_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTEth_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
