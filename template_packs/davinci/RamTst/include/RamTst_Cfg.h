[!SELECT "as:modconf('RamTst')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: RamTst_Cfg.h
 *            Module: RamTst
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (RAMTST_CFG_H)
# define RAMTST_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define RAMTST_CFG_MAJOR_VERSION                    (3u)
# define RAMTST_CFG_MINOR_VERSION                    (0u)

# define RAMTST_ABRAHAM_TEST_SELECTED                     [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstAbrahamTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstAbrahamTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_CHECKERBOARD_TEST_SELECTED                [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstCheckerboardTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstCheckerboardTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GALPAT_TEST_SELECTED                      [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstGalpatTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstGalpatTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_MARCH_TEST_SELECTED                       [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstMarchTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstMarchTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_TRANSP_GALPAT_TEST_SELECTED               [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstTranspGalpatTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstTranspGalpatTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_WALK_PATH_TEST_SELECTED                   [!IF "node:exists(RamTstCommon/RamTstAlgorithms/RamTstWalkPathTestSelected)"!][!IF "RamTstCommon/RamTstAlgorithms/RamTstWalkPathTestSelected = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_STOP_API                                  [!IF "node:exists(RamTstCommon/RamTstStopApi)"!][!IF "RamTstCommon/RamTstStopApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_ALLOW_API                                 [!IF "node:exists(RamTstCommon/RamTstAllowApi)"!][!IF "RamTstCommon/RamTstAllowApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_SUSPEND_API                               [!IF "node:exists(RamTstCommon/RamTstSuspendApi)"!][!IF "RamTstCommon/RamTstSuspendApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_RESUME_API                                [!IF "node:exists(RamTstCommon/RamTstResumeApi)"!][!IF "RamTstCommon/RamTstResumeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETEXECUTIONSTATUS_API                    [!IF "node:exists(RamTstCommon/RamTstGetExecutionStatusApi)"!][!IF "RamTstCommon/RamTstGetExecutionStatusApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETTESTRESULT_API                         [!IF "node:exists(RamTstCommon/RamTstGetTestResultApi)"!][!IF "RamTstCommon/RamTstGetTestResultApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETTESTRESULTPERBLOCK_API                 [!IF "node:exists(RamTstCommon/RamTstGetTestResultPerBlockApi)"!][!IF "RamTstCommon/RamTstGetTestResultPerBlockApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETVERSIONINFO_API                        [!IF "node:exists(RamTstCommon/RamTstGetVersionInfoApi)"!][!IF "RamTstCommon/RamTstGetVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RAMTST_GETALGPARAMS_API                          [!IF "node:exists(RamTstCommon/RamTstGetAlgParamsApi)"!][!IF "RamTstCommon/RamTstGetAlgParamsApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETTESTALGORITHM_API                      [!IF "node:exists(RamTstCommon/RamTstGetTestAlgorithmApi)"!][!IF "RamTstCommon/RamTstGetTestAlgorithmApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_GETNUMBEROFTESTEDCELLS_API                [!IF "node:exists(RamTstCommon/RamTstGetNumberOfTestedCellsApi)"!][!IF "RamTstCommon/RamTstGetNumberOfTestedCellsApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_SELECTALGPARAMS_API                       [!IF "node:exists(RamTstCommon/RamTstSelectAlgParamsApi)"!][!IF "RamTstCommon/RamTstSelectAlgParamsApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_RUNFULLTEST_API                           [!IF "node:exists(RamTstCommon/RamTstRunFullTestApi)"!][!IF "RamTstCommon/RamTstRunFullTestApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_RUNPARTIALTEST_API                        [!IF "node:exists(RamTstCommon/RamTstRunPartialTestApi)"!][!IF "RamTstCommon/RamTstRunPartialTestApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_DEV_ERROR_DETECT                          [!IF "node:exists(RamTstCommon/RamTstDevErrorDetect)"!][!IF "RamTstCommon/RamTstDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_DEV_ERROR_REPORTING                       [!IF "node:exists(RamTstCommon/RamTstDevErrorReporting)"!][!IF "RamTstCommon/RamTstDevErrorReporting = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_CHANGE_NUM_OF_TESTED_CELLS_API            [!IF "node:exists(RamTstCommon/RamTstChangeNumOfTestedCellsApi)"!][!IF "RamTstCommon/RamTstChangeNumOfTestedCellsApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RAMTST_MAIN_FUNCTION_PERIOD                      [!IF "node:exists(RamTstCommon/RamTstMainFunctionPeriod)"!](([!"RamTstCommon/RamTstMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define RAMTST_DEFAULT_ALG_PARAMS_ID                     [!IF "node:exists(RamTstCommon/RamTstConfigParams/RamTstDefaultAlgParamsId)"!](([!"RamTstCommon/RamTstConfigParams/RamTstDefaultAlgParamsId"!]u))[!ELSE!](0u)[!ENDIF!]
# define RAMTST_MIN_NUMBER_OF_TESTED_CELLS                [!IF "node:exists(RamTstCommon/RamTstConfigParams/RamTstMinNumberOfTestedCells)"!](([!"RamTstCommon/RamTstConfigParams/RamTstMinNumberOfTestedCells"!]u))[!ELSE!](32u)[!ENDIF!]
# define RAMTST_NUMBER_OF_ALG_PARAM_SETS                  [!IF "node:exists(RamTstCommon/RamTstConfigParams/RamTstNumberOfAlgParamSets)"!](([!"RamTstCommon/RamTstConfigParams/RamTstNumberOfAlgParamSets"!]u))[!ELSE!](1u)[!ENDIF!]
# define RAMTST_CELL_SIZE                                 [!IF "node:exists(RamTstPublishedInformation/RamTstCellSize)"!](([!"RamTstPublishedInformation/RamTstCellSize"!]u))[!ELSE!](32u)[!ENDIF!]
# define RAMTST_NUM_OF_ALG_PARAMS                         ([!"num:i(count(RamTstCommon/RamTstConfigParams/RamTstAlgParams/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(RamTstCommon/RamTstConfigParams/RamTstAlgParams)"!][!//
[!LOOP "RamTstCommon/RamTstConfigParams/RamTstAlgParams/*"!][!//
[!IF "node:exists(RamTstAlgParamsId)"!][!//
# define RamTstConf_RamTstAlgParams_[!"@name"!] ([!"RamTstAlgParamsId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* RAMTST_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: RamTst_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
