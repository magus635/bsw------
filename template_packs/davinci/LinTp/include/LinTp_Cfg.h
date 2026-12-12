[!SELECT "as:modconf('LinTp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: LinTp_Cfg.h
 *            Module: LinTp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (LINTP_CFG_H)
# define LINTP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"
# include "Lin_GeneralTypes.h"
# include "LinTp_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define LINTP_CFG_MAJOR_VERSION                    (14u)
# define LINTP_CFG_MINOR_VERSION                    (0u)

# define LINTP_LIN_IF_CANCEL_TRANSMIT_SUPPORTED           [!IF "node:exists(LinIfGeneral/LinIfCancelTransmitSupported)"!][!IF "LinIfGeneral/LinIfCancelTransmitSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_DEV_ERROR_DETECT                    [!IF "node:exists(LinIfGeneral/LinIfDevErrorDetect)"!][!IF "LinIfGeneral/LinIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define LINTP_LIN_IF_MULTIPLE_DRIVERS_SUPPORTED          [!IF "node:exists(LinIfGeneral/LinIfMultipleDriversSupported)"!][!IF "LinIfGeneral/LinIfMultipleDriversSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_MULTIPLE_TRCV_DRIVER_SUPPORTED      [!IF "node:exists(LinIfGeneral/LinIfMultipleTrcvDriverSupported)"!][!IF "LinIfGeneral/LinIfMultipleTrcvDriverSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_NC_OPTIONAL_REQUEST_SUPPORTED       [!IF "node:exists(LinIfGeneral/LinIfNcOptionalRequestSupported)"!][!IF "LinIfGeneral/LinIfNcOptionalRequestSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define LINTP_LIN_IF_TP_SUPPORTED                        [!IF "node:exists(LinIfGeneral/LinIfTpSupported)"!][!IF "LinIfGeneral/LinIfTpSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_TRCV_DRIVER_SUPPORTED               [!IF "node:exists(LinIfGeneral/LinIfTrcvDriverSupported)"!][!IF "LinIfGeneral/LinIfTrcvDriverSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_VERSION_INFO_API                    [!IF "node:exists(LinIfGeneral/LinIfVersionInfoApi)"!][!IF "LinIfGeneral/LinIfVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_EVT_FRAME_SUPPORTED                 [!IF "node:exists(LinIfGeneral/LinIfEvtFrameSupported)"!][!IF "LinIfGeneral/LinIfEvtFrameSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_SPORADIC_FRAME_SUPPORTED            [!IF "node:exists(LinIfGeneral/LinIfSporadicFrameSupported)"!][!IF "LinIfGeneral/LinIfSporadicFrameSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_RUNTIME_MEASUREMENT_SUPPORT         [!IF "node:exists(LinIfGeneral/LinIfRuntimeMeasurementSupport)"!][!IF "LinIfGeneral/LinIfRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_SCHEDULE_END_NOTIFICATION_SUPPORTED [!IF "node:exists(LinIfGeneral/LinIfScheduleEndNotificationSupported)"!][!IF "LinIfGeneral/LinIfScheduleEndNotificationSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_J2602_RESPONSE_TOLERANCE_SUPPORT    [!IF "node:exists(LinIfGeneral/LinIfJ2602ResponseToleranceSupport)"!][!IF "LinIfGeneral/LinIfJ2602ResponseToleranceSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_SAFE_BSW_CHECKS                     [!IF "node:exists(LinIfGeneral/LinIfSafeBswChecks)"!][!IF "LinIfGeneral/LinIfSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_SCHEDULE_INFO_API                   [!IF "node:exists(LinIfGeneral/LinIfScheduleInfoApi)"!][!IF "LinIfGeneral/LinIfScheduleInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_BUS_MIRRORING_SUPPORTED             [!IF "node:exists(LinIfGeneral/LinIfBusMirroringSupported)"!][!IF "LinIfGeneral/LinIfBusMirroringSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_PRODUCT_IDENTIFICATION_CONFIGURABLE_SUPPORTED [!IF "node:exists(LinIfGeneral/LinIfProductIdentificationConfigurableSupported)"!][!IF "LinIfGeneral/LinIfProductIdentificationConfigurableSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_READ_BY_IDENTIFIER_SERIAL_NUMBER_SUPPORTED [!IF "node:exists(LinIfGeneral/LinIfReadByIdentifierSerialNumberSupported)"!][!IF "LinIfGeneral/LinIfReadByIdentifierSerialNumberSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_READ_BY_IDENTIFIER_USER_DEFINED_SUPPORTED [!IF "node:exists(LinIfGeneral/LinIfReadByIdentifierUserDefinedSupported)"!][!IF "LinIfGeneral/LinIfReadByIdentifierUserDefinedSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_DATA_DUMP_SUPPORTED                 [!IF "node:exists(LinIfGeneral/LinIfDataDumpSupported)"!][!IF "LinIfGeneral/LinIfDataDumpSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_AUTO_ADDRESSING_SUPPORTED           [!IF "node:exists(LinIfGeneral/LinIfAutoAddressingSupported)"!][!IF "LinIfGeneral/LinIfAutoAddressingSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_SEPARATE_MAIN_FUNCTION_POST_PROCESSING [!IF "node:exists(LinIfGeneral/LinIfSeparateMainFunctionPostProcessing)"!][!IF "LinIfGeneral/LinIfSeparateMainFunctionPostProcessing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_OPTIMIZE_CONST_ARRAYS2_DEFINE       [!IF "node:exists(LinIfGeneral/LinIfOptimization/LinIfOptimizeConstArrays2Define)"!][!IF "LinIfGeneral/LinIfOptimization/LinIfOptimizeConstArrays2Define = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define LINTP_LIN_IF_MINIMIZE_NUMERICAL_DATA_TYPES       [!IF "node:exists(LinIfGeneral/LinIfOptimization/LinIfMinimizeNumericalDataTypes)"!][!"LinIfGeneral/LinIfOptimization/LinIfMinimizeNumericalDataTypes"!][!ELSE!]MINIMIZE_NUMERICAL_DATA_TYPES_WITH_CAST[!ENDIF!]
# define LINTP_LIN_IF_CONST_DATA_DEDUPLICATION            [!IF "node:exists(LinIfGeneral/LinIfOptimization/LinIfConstDataDeduplication)"!][!"LinIfGeneral/LinIfOptimization/LinIfConstDataDeduplication"!][!ELSE!]DEDUPLICATE_CONST_DATA_WITH_CAST[!ENDIF!]
# define LINTP_NUM_OF_LIN_IF_CHANNEL                      ([!"num:i(count(LinIfGlobalConfig/LinIfChannel/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(LinIfGlobalConfig/LinIfChannel)"!][!//
[!LOOP "LinIfGlobalConfig/LinIfChannel/*"!][!//
[!IF "node:exists(LinIfChannelId)"!][!//
# define LinTpConf_LinIfChannel_[!"@name"!] ([!"LinIfChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* LINTP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: LinTp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
