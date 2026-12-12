[!SELECT "as:modconf('vItaHlp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vItaHlp_Cfg.h
 *            Module: vItaHlp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VITAHLP_CFG_H)
# define VITAHLP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VITAHLP_CFG_MAJOR_VERSION                    (7u)
# define VITAHLP_CFG_MINOR_VERSION                    (1u)

# define VITAHLP_MCU_STANDARD_TEST_PERFORM_RESET          [!IF "node:exists(vItaHlpTestModules/vItaHlpMcuTestModule/vItaHlpMcuTestConfig/vItaHlpMcuStandardTestPerformReset)"!][!IF "vItaHlpTestModules/vItaHlpMcuTestModule/vItaHlpMcuTestConfig/vItaHlpMcuStandardTestPerformReset = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VITAHLP_MCU_STANDARD_TEST_CLOCK_TIMING           [!IF "node:exists(vItaHlpTestModules/vItaHlpMcuTestModule/vItaHlpMcuTestConfig/vItaHlpMcuStandardTestClockTiming)"!][!IF "vItaHlpTestModules/vItaHlpMcuTestModule/vItaHlpMcuTestConfig/vItaHlpMcuStandardTestClockTiming = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VITAHLP_NUM_OF_CAN_TEST_MODULE                   ([!"num:i(count(vItaHlpTestModules/vItaHlpCanTestModule/*))"!]u)
# define VITAHLP_NUM_OF_OS_TEST_CONFIG                    ([!"num:i(count(vItaHlpTestModules/vItaHlpOsTestModule/vItaHlpOsTestConfig/*))"!]u)
# define VITAHLP_NUM_OF_ETH_TEST_MODULE                   ([!"num:i(count(vItaHlpTestModules/vItaHlpEthTestModule/*))"!]u)
# define VITAHLP_NUM_OF_FLS_TEST_CONFIG                   ([!"num:i(count(vItaHlpTestModules/vItaHlpFlsTestModule/vItaHlpFlsTestConfig/*))"!]u)
# define VITAHLP_NUM_OF_LIN_TEST_MODULE                   ([!"num:i(count(vItaHlpTestModules/vItaHlpLinTestModule/*))"!]u)
# define VITAHLP_NUM_OF_WDG_TEST_MODULE                   ([!"num:i(count(vItaHlpTestModules/vItaHlpWdgTestModule/*))"!]u)

#endif /* VITAHLP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vItaHlp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
