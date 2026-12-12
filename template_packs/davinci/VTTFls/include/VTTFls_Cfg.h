[!SELECT "as:modconf('VTTFls')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTFls_Cfg.h
 *            Module: VTTFls
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTFLS_CFG_H)
# define VTTFLS_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTFLS_CFG_MAJOR_VERSION                    (3u)
# define VTTFLS_CFG_MINOR_VERSION                    (6u)

# define VTTFLS_FLS_AC_ERASE                              [!IF "node:exists(FlsConfigSet/FlsAcErase)"!](([!"FlsConfigSet/FlsAcErase"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_AC_WRITE                              [!IF "node:exists(FlsConfigSet/FlsAcWrite)"!](([!"FlsConfigSet/FlsAcWrite"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_CALL_CYCLE                            [!IF "node:exists(FlsConfigSet/FlsCallCycle)"!](([!"FlsConfigSet/FlsCallCycle"!]))[!ELSE!](0.01)[!ENDIF!]
# define VTTFLS_FLS_DEFAULT_MODE                          [!IF "node:exists(FlsConfigSet/FlsDefaultMode)"!][!"FlsConfigSet/FlsDefaultMode"!][!ELSE!]MEMIF_MODE_SLOW[!ENDIF!]
# define VTTFLS_FLS_MAX_READ_FAST_MODE                    [!IF "node:exists(FlsConfigSet/FlsMaxReadFastMode)"!](([!"FlsConfigSet/FlsMaxReadFastMode"!]u))[!ELSE!](16u)[!ENDIF!]
# define VTTFLS_FLS_MAX_READ_NORMAL_MODE                  [!IF "node:exists(FlsConfigSet/FlsMaxReadNormalMode)"!](([!"FlsConfigSet/FlsMaxReadNormalMode"!]u))[!ELSE!](8u)[!ENDIF!]
# define VTTFLS_FLS_MAX_WRITE_FAST_MODE                   [!IF "node:exists(FlsConfigSet/FlsMaxWriteFastMode)"!](([!"FlsConfigSet/FlsMaxWriteFastMode"!]u))[!ELSE!](16u)[!ENDIF!]
# define VTTFLS_FLS_MAX_WRITE_NORMAL_MODE                 [!IF "node:exists(FlsConfigSet/FlsMaxWriteNormalMode)"!](([!"FlsConfigSet/FlsMaxWriteNormalMode"!]u))[!ELSE!](8u)[!ENDIF!]
# define VTTFLS_FLS_PROTECTION                            [!IF "node:exists(FlsConfigSet/FlsProtection)"!](([!"FlsConfigSet/FlsProtection"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_AC_LOAD_ON_JOB_START                  [!IF "node:exists(FlsGeneral/FlsAcLoadOnJobStart)"!][!IF "FlsGeneral/FlsAcLoadOnJobStart = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_BASE_ADDRESS                          [!IF "node:exists(FlsGeneral/FlsBaseAddress)"!](([!"FlsGeneral/FlsBaseAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_CANCEL_API                            [!IF "node:exists(FlsGeneral/FlsCancelApi)"!][!IF "FlsGeneral/FlsCancelApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_COMPARE_API                           [!IF "node:exists(FlsGeneral/FlsCompareApi)"!][!IF "FlsGeneral/FlsCompareApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_DEV_ERROR_DETECT                      [!IF "node:exists(FlsGeneral/FlsDevErrorDetect)"!][!IF "FlsGeneral/FlsDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_DRIVER_INDEX                          [!IF "node:exists(FlsGeneral/FlsDriverIndex)"!](([!"FlsGeneral/FlsDriverIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_GET_JOB_RESULT_API                    [!IF "node:exists(FlsGeneral/FlsGetJobResultApi)"!][!IF "FlsGeneral/FlsGetJobResultApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_GET_STATUS_API                        [!IF "node:exists(FlsGeneral/FlsGetStatusApi)"!][!IF "FlsGeneral/FlsGetStatusApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_SET_MODE_API                          [!IF "node:exists(FlsGeneral/FlsSetModeApi)"!][!IF "FlsGeneral/FlsSetModeApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_TOTAL_SIZE                            [!IF "node:exists(FlsGeneral/FlsTotalSize)"!](([!"FlsGeneral/FlsTotalSize"!]u))[!ELSE!](131072u)[!ENDIF!]
# define VTTFLS_FLS_USE_INTERRUPTS                        [!IF "node:exists(FlsGeneral/FlsUseInterrupts)"!][!IF "FlsGeneral/FlsUseInterrupts = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_VERSION_INFO_API                      [!IF "node:exists(FlsGeneral/FlsVersionInfoApi)"!][!IF "FlsGeneral/FlsVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_SAFE_BSW_CHECKS                       [!IF "node:exists(FlsGeneral/FlsSafeBswChecks)"!][!IF "FlsGeneral/FlsSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTFLS_FLS_AC_LOCATION_ERASE                     [!IF "node:exists(FlsPublishedInformation/FlsAcLocationErase)"!](([!"FlsPublishedInformation/FlsAcLocationErase"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_AC_LOCATION_WRITE                     [!IF "node:exists(FlsPublishedInformation/FlsAcLocationWrite)"!](([!"FlsPublishedInformation/FlsAcLocationWrite"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_AC_SIZE_ERASE                         [!IF "node:exists(FlsPublishedInformation/FlsAcSizeErase)"!](([!"FlsPublishedInformation/FlsAcSizeErase"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_AC_SIZE_WRITE                         [!IF "node:exists(FlsPublishedInformation/FlsAcSizeWrite)"!](([!"FlsPublishedInformation/FlsAcSizeWrite"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_ERASE_TIME                            [!IF "node:exists(FlsPublishedInformation/FlsEraseTime)"!](([!"FlsPublishedInformation/FlsEraseTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define VTTFLS_FLS_ERASED_VALUE                          [!IF "node:exists(FlsPublishedInformation/FlsErasedValue)"!](([!"FlsPublishedInformation/FlsErasedValue"!]u))[!ELSE!](255u)[!ENDIF!]
# define VTTFLS_FLS_SPECIFIED_ERASE_CYCLES                [!IF "node:exists(FlsPublishedInformation/FlsSpecifiedEraseCycles)"!](([!"FlsPublishedInformation/FlsSpecifiedEraseCycles"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTFLS_FLS_WRITE_TIME                            [!IF "node:exists(FlsPublishedInformation/FlsWriteTime)"!](([!"FlsPublishedInformation/FlsWriteTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define VTTFLS_NUM_OF_FLS_SECTOR                         ([!"num:i(count(FlsConfigSet/FlsSectorList/FlsSector/*))"!]u)

#endif /* VTTFLS_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTFls_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
