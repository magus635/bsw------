[!SELECT "as:modconf('StbM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: StbM_Cfg.h
 *            Module: StbM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (STBM_DISABLE_LOCAL_INLINE)
# define STBM_DISABLE_LOCAL_INLINE

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "StbM_Types.h"
# include "EthIf.h"
# include "Gpt.h"
# include "Os.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define STBM_CFG_MAJOR_VERSION                    (9u)
# define STBM_CFG_MINOR_VERSION                    (7u)

# define STBM_DEV_ERROR_DETECT                            [!IF "node:exists(StbMGeneral/StbMDevErrorDetect)"!][!IF "StbMGeneral/StbMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define STBM_DEV_ERROR_REPORT                            [!IF "node:exists(StbMGeneral/StbMDevErrorDetect)"!][!IF "StbMGeneral/StbMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define STBM_VERSION_INFO_API                            [!IF "node:exists(StbMGeneral/StbMVersionInfoApi)"!][!IF "StbMGeneral/StbMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define STBM_GET_CURRENT_TIME_EXTENDED_AVAILABLE         [!IF "node:exists(StbMGeneral/StbMGetCurrentTimeExtendedAvailable)"!][!IF "StbMGeneral/StbMGetCurrentTimeExtendedAvailable = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define STBM_MAIN_FUNCTION_PERIOD                        [!IF "node:exists(StbMGeneral/StbMMainFunctionPeriod)"!](([!"StbMGeneral/StbMMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define STBM_TIME_RECORDING_SUPPORT                      [!IF "node:exists(StbMGeneral/StbMTimeRecordingSupport)"!][!IF "StbMGeneral/StbMTimeRecordingSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define STBM_SAFE_BSW_CHECKS                             [!IF "node:exists(StbMGeneral/StbMSafeBswChecks)"!][!IF "StbMGeneral/StbMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define STBM_FLOAT64_SUPPORT                             [!IF "node:exists(StbMGeneral/StbMFloat64Support)"!][!IF "StbMGeneral/StbMFloat64Support = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define STBM_NUM_OF_SYNCHRONIZED_TIME_BASE               ([!"num:i(count(StbMSynchronizedTimeBase/*))"!]u)
# define STBM_NUM_OF_TRIGGERED_CUSTOMER                   ([!"num:i(count(StbMTriggeredCustomer/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(StbMSynchronizedTimeBase)"!][!//
[!LOOP "StbMSynchronizedTimeBase/*"!][!//
[!IF "node:exists(StbMSynchronizedTimeBaseIdentifier)"!][!//
# define StbMConf_StbMSynchronizedTimeBase_[!"@name"!] ([!"StbMSynchronizedTimeBaseIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* STBM_DISABLE_LOCAL_INLINE */

/**********************************************************************************************************************
 *  END OF FILE: StbM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
