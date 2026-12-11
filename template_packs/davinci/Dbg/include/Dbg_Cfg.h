[!SELECT "as:modconf('Dbg')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Dbg_Cfg.h
 *            Module: Dbg
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (DBG_CFG_H)
# define DBG_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "Rte_Type.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define DBG_CFG_MAJOR_VERSION                    (2u)
# define DBG_CFG_MINOR_VERSION                    (0u)

# define DBG_VERSION_INFO_API                             [!IF "node:exists(DbgGeneral/DbgVersionInfoApi)"!][!IF "DbgGeneral/DbgVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DBG_USE_COMLAYER_XCP                             STD_ON
# define DBG_DEV_ERROR_DETECT                             [!IF "node:exists(DbgGeneral/DbgDevErrorDetect)"!][!IF "DbgGeneral/DbgDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DBG_DEV_ERROR_REPORT                             [!IF "node:exists(DbgGeneral/DbgDevErrorDetect)"!][!IF "DbgGeneral/DbgDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define DBG_BUFFER_SIZE                                  [!IF "node:exists(DbgBuffering/DbgBufferSize)"!](([!"DbgBuffering/DbgBufferSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_BUFFER_STRATEGY                              [!IF "node:exists(DbgBuffering/DbgBufferStrategy)"!][!"DbgBuffering/DbgBufferStrategy"!][!ELSE!]StopStorage[!ENDIF!]
# define DBG_BUFFER_TRANSMISSION                          [!IF "node:exists(DbgBuffering/DbgBufferTransmission)"!][!"DbgBuffering/DbgBufferTransmission"!][!ELSE!]StartOnHostRequest[!ENDIF!]
# define DBG_RX_PDU_ID                                    [!IF "node:exists(DbgCommunication/DbgRxPdu/DbgRxPduId)"!](([!"DbgCommunication/DbgRxPdu/DbgRxPduId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_TX_CONFIRMATION_PDU_ID                       [!IF "node:exists(DbgCommunication/DbgTxPdu/DbgTxConfirmationPduId)"!](([!"DbgCommunication/DbgTxPdu/DbgTxConfirmationPduId"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_SAMPLING_FUNCTION_PERIOD                     [!IF "node:exists(DbgGeneral/DbgSamplingFunctionPeriod)"!](([!"DbgGeneral/DbgSamplingFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define DBG_SAFE_BSW_CHECKS                              [!IF "node:exists(DbgGeneral/DbgSafeBswChecks)"!][!IF "DbgGeneral/DbgSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DBG_MAX_DYNAMIC_DID                              [!IF "node:exists(DbgMultipleConfigurationContainer/DbgMaxDynamicDID)"!](([!"DbgMultipleConfigurationContainer/DbgMaxDynamicDID"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_MAX_STATIC_DID                               [!IF "node:exists(DbgMultipleConfigurationContainer/DbgMaxStaticDID)"!](([!"DbgMultipleConfigurationContainer/DbgMaxStaticDID"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_PREDEFINED_DID_ACTIVATION                    [!IF "node:exists(DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDActivation)"!][!IF "DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDActivation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DBG_PREDEFINED_DID_BUFFERING                     [!IF "node:exists(DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDBuffering)"!][!IF "DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDBuffering = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DBG_PREDEFINED_DID_NAME                          [!IF "node:exists(DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDName)"!][!"DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDName"!][!ELSE!]Dbg_PreTaskHook[!ENDIF!]
# define DBG_PREDEFINED_DID_TIME_STAMP_ACTIVATION         [!IF "node:exists(DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDTimeStampActivation)"!][!IF "DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDTimeStampActivation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define DBG_DATA_COLLECTION_TICK                         [!IF "node:exists(DbgPeriodicDataCollection/DbgDataCollectionTick)"!](([!"DbgPeriodicDataCollection/DbgDataCollectionTick"!]u))[!ELSE!](0u)[!ENDIF!]
# define DBG_GLOBAL_TIMESTAMP_ACTIVATION                  [!IF "node:exists(DbgTimestampConfiguration/DbgGlobalTimestampActivation)"!][!"DbgTimestampConfiguration/DbgGlobalTimestampActivation"!][!ELSE!]TimestampOff[!ENDIF!]
# define DBG_TIME_STAMP_SIZE                              [!IF "node:exists(DbgTimestampConfiguration/DbgTimeStampSize)"!][!"DbgTimestampConfiguration/DbgTimeStampSize"!][!ELSE!]TimeStampSize_16Bit[!ENDIF!]
# define DBG_NUM_OF_PREDEFINED_DID_ADD_INFO               ([!"num:i(count(DbgMultipleConfigurationContainer/DbgPredefinedDID/DbgPredefinedDIDAddInfo/*))"!]u)
# define DBG_NUM_OF_STATIC_DID                            ([!"num:i(count(DbgMultipleConfigurationContainer/DbgStaticDID/*))"!]u)

#endif /* DBG_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Dbg_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
