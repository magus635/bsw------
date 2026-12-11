[!SELECT "as:modconf('VTTMcu')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTMcu_Cfg.h
 *            Module: VTTMcu
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTMCU_CFG_H)
# define VTTMCU_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTMCU_CFG_MAJOR_VERSION                    (2u)
# define VTTMCU_CFG_MINOR_VERSION                    (5u)

# define VTTMCU_MCU_CLOCK_SRC_FAILURE_NOTIFICATION        [!IF "node:exists(McuModuleConfiguration/McuClockSrcFailureNotification)"!][!"McuModuleConfiguration/McuClockSrcFailureNotification"!][!ELSE!]DISABLED[!ENDIF!]
# define VTTMCU_MCU_NUMBER_OF_MCU_MODES                   [!IF "node:exists(McuModuleConfiguration/McuNumberOfMcuModes)"!](([!"McuModuleConfiguration/McuNumberOfMcuModes"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTMCU_MCU_RAM_SECTORS                           [!IF "node:exists(McuModuleConfiguration/McuRamSectors)"!](([!"McuModuleConfiguration/McuRamSectors"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTMCU_MCU_RESET_SETTING                         [!IF "node:exists(McuModuleConfiguration/McuResetSetting)"!](([!"McuModuleConfiguration/McuResetSetting"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTMCU_MCU_DEV_ERROR_DETECT                      [!IF "node:exists(McuGeneralConfiguration/McuDevErrorDetect)"!][!IF "McuGeneralConfiguration/McuDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMCU_MCU_GET_RAM_STATE_API                     [!IF "node:exists(McuGeneralConfiguration/McuGetRamStateApi)"!][!IF "McuGeneralConfiguration/McuGetRamStateApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTMCU_MCU_INIT_CLOCK                            [!IF "node:exists(McuGeneralConfiguration/McuInitClock)"!][!IF "McuGeneralConfiguration/McuInitClock = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMCU_MCU_NO_PLL                                [!IF "node:exists(McuGeneralConfiguration/McuNoPll)"!][!IF "McuGeneralConfiguration/McuNoPll = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMCU_MCU_PERFORM_RESET_API                     [!IF "node:exists(McuGeneralConfiguration/McuPerformResetApi)"!][!IF "McuGeneralConfiguration/McuPerformResetApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTMCU_MCU_VERSION_INFO_API                      [!IF "node:exists(McuGeneralConfiguration/McuVersionInfoApi)"!][!IF "McuGeneralConfiguration/McuVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTMCU_MCU_SAFE_BSW_CHECKS                       [!IF "node:exists(McuGeneralConfiguration/McuSafeBswChecks)"!][!IF "McuGeneralConfiguration/McuSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTMCU_NUM_OF_MCU_CLOCK_SETTING_CONFIG           ([!"num:i(count(McuModuleConfiguration/McuClockSettingConfig/*))"!]u)
# define VTTMCU_NUM_OF_MCU_MODE_SETTING_CONF              ([!"num:i(count(McuModuleConfiguration/McuModeSettingConf/*))"!]u)
# define VTTMCU_NUM_OF_MCU_RAM_SECTOR_SETTING_CONF        ([!"num:i(count(McuModuleConfiguration/McuRamSectorSettingConf/*))"!]u)
# define VTTMCU_NUM_OF_MCU_RESET_REASON_CONF              ([!"num:i(count(McuPublishedInformation/McuResetReasonConf/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(McuModuleConfiguration/McuClockSettingConfig)"!][!//
[!LOOP "McuModuleConfiguration/McuClockSettingConfig/*"!][!//
[!IF "node:exists(McuClockSettingId)"!][!//
# define VTTMcuConf_McuClockSettingConfig_[!"@name"!] ([!"McuClockSettingId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTMCU_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTMcu_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
