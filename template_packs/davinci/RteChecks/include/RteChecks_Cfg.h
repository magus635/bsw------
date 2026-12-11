[!SELECT "as:modconf('RteChecks')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: RteChecks_Cfg.h
 *            Module: RteChecks
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (RTECHECKS_CFG_H)
# define RTECHECKS_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define RTECHECKS_CFG_MAJOR_VERSION                    (4u)
# define RTECHECKS_CFG_MINOR_VERSION                    (38u)

# define RTECHECKS_RTE_SCH_M_VERSION_INFO_API             [!IF "node:exists(RteBswGeneral/RteSchMVersionInfoApi)"!][!IF "RteBswGeneral/RteSchMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_USE_COM_SHADOW_SIGNAL_API          [!IF "node:exists(RteBswGeneral/RteUseComShadowSignalApi)"!][!IF "RteBswGeneral/RteUseComShadowSignalApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_CALIBRATION_SUPPORT                [!IF "node:exists(RteGeneration/RteCalibrationSupport)"!][!"RteGeneration/RteCalibrationSupport"!][!ELSE!]NONE[!ENDIF!]
# define RTECHECKS_RTE_CODE_VENDOR_ID                     [!IF "node:exists(RteGeneration/RteCodeVendorId)"!](([!"RteGeneration/RteCodeVendorId"!]u))[!ELSE!](30u)[!ENDIF!]
# define RTECHECKS_RTE_DEV_ERROR_DETECT                   [!IF "node:exists(RteGeneration/RteDevErrorDetect)"!][!IF "RteGeneration/RteDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_DEV_ERROR_DETECT_UNINIT            [!IF "node:exists(RteGeneration/RteDevErrorDetectUninit)"!][!IF "RteGeneration/RteDevErrorDetectUninit = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_GENERATION_MODE                    [!IF "node:exists(RteGeneration/RteGenerationMode)"!][!"RteGeneration/RteGenerationMode"!][!ELSE!]COMPATIBILITY_MODE[!ENDIF!]
# define RTECHECKS_RTE_IOC_INTERACTION_RETURN_VALUE       [!IF "node:exists(RteGeneration/RteIocInteractionReturnValue)"!][!"RteGeneration/RteIocInteractionReturnValue"!][!ELSE!]RTE_IOC[!ENDIF!]
# define RTECHECKS_RTE_MEASUREMENT_SUPPORT                [!IF "node:exists(RteGeneration/RteMeasurementSupport)"!][!IF "RteGeneration/RteMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_OPTIMIZATION_MODE                  [!IF "node:exists(RteGeneration/RteOptimizationMode)"!][!"RteGeneration/RteOptimizationMode"!][!ELSE!]RUNTIME[!ENDIF!]
# define RTECHECKS_RTE_TOOL_CHAIN_SIGNIFICANT_CHARACTERS  [!IF "node:exists(RteGeneration/RteToolChainSignificantCharacters)"!](([!"RteGeneration/RteToolChainSignificantCharacters"!]u))[!ELSE!](31u)[!ENDIF!]
# define RTECHECKS_RTE_VALUE_RANGE_CHECK_ENABLED          [!IF "node:exists(RteGeneration/RteValueRangeCheckEnabled)"!][!IF "RteGeneration/RteValueRangeCheckEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_VFB_TRACE_ENABLED                  [!IF "node:exists(RteGeneration/RteVfbTraceEnabled)"!][!IF "RteGeneration/RteVfbTraceEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_A2_L_VERSION                       [!IF "node:exists(RteGeneration/RteA2LVersion)"!][!"RteGeneration/RteA2LVersion"!][!ELSE!]V160[!ENDIF!]
# define RTECHECKS_RTE_XCP_EVENT_SUPPORT                  [!IF "node:exists(RteGeneration/RteXcpEventSupport)"!][!IF "RteGeneration/RteXcpEventSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_CALIBRATION_BUFFER_SIZE            [!IF "node:exists(RteGeneration/RteCalibrationBufferSize)"!](([!"RteGeneration/RteCalibrationBufferSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define RTECHECKS_RTE_ENFORCE_IOC                        [!IF "node:exists(RteGeneration/RteEnforceIoc)"!][!IF "RteGeneration/RteEnforceIoc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_INITIALIZE_IMPLICIT_BUFFERS        [!IF "node:exists(RteGeneration/RteInitializeImplicitBuffers)"!][!IF "RteGeneration/RteInitializeImplicitBuffers = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_COM_TIMEOUT_SOURCE                 [!IF "node:exists(RteGeneration/RteComTimeoutSource)"!][!"RteGeneration/RteComTimeoutSource"!][!ELSE!]SWC[!ENDIF!]
# define RTECHECKS_RTE_ENFORCE_QUEUED_IOC                 [!IF "node:exists(RteGeneration/RteEnforceQueuedIoc)"!][!IF "RteGeneration/RteEnforceQueuedIoc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_USE_ABS_ALARM_INITIALIZATION       [!IF "node:exists(RteGeneration/RteUseAbsAlarmInitialization)"!][!IF "RteGeneration/RteUseAbsAlarmInitialization = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_OPTIMIZE_LOCKS_IN_ASIL_PARTITIONS  [!IF "node:exists(RteGeneration/RteOptimizeLocksInASILPartitions)"!][!IF "RteGeneration/RteOptimizeLocksInASILPartitions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_USE_RTE_SEMANTICS_FOR_INTRA_LET_COMMUNICATION [!IF "node:exists(RteGeneration/UseRteSemanticsForIntraLetCommunication)"!][!IF "RteGeneration/UseRteSemanticsForIntraLetCommunication = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RTECHECKS_RTE_BASIC_RUNTIME_ENVIRONMENT_MODE     [!IF "node:exists(RteGeneration/RteBasicRuntimeEnvironmentMode)"!][!IF "RteGeneration/RteBasicRuntimeEnvironmentMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_ENABLE_LET                         [!IF "node:exists(RteGeneration/RteEnableLET)"!][!IF "RteGeneration/RteEnableLET = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_ENABLE_MEMORY_PROTECTION           [!IF "node:exists(RteGeneration/RteEnableMemoryProtection)"!][!IF "RteGeneration/RteEnableMemoryProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_ENABLE_MULTI_CORE                  [!IF "node:exists(RteGeneration/RteEnableMultiCore)"!][!IF "RteGeneration/RteEnableMultiCore = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_DISABLE_INTER_ECU_INT_TO_INT_DATA_CONVERSION [!IF "node:exists(RteGeneration/RteDisableInterEcuIntToIntDataConversion)"!][!IF "RteGeneration/RteDisableInterEcuIntToIntDataConversion = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_ALARM_GLOBAL_START_OFFSET          [!IF "node:exists(RteGeneration/RteAlarmGlobalStartOffset)"!](([!"RteGeneration/RteAlarmGlobalStartOffset"!]u))[!ELSE!](1u)[!ENDIF!]
# define RTECHECKS_RTE_DISABLE_RTE_INIT_MEMORY            [!IF "node:exists(RteGeneration/RteDisableRteInitMemory)"!][!IF "RteGeneration/RteDisableRteInitMemory = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_RTE_DISABLE_OS_SCHEDULE_TABLE_AND_ALARM_GENERATION [!IF "node:exists(RteGeneration/RteDisableOsScheduleTableAndAlarmGeneration)"!][!IF "RteGeneration/RteDisableOsScheduleTableAndAlarmGeneration = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTECHECKS_NUM_OF_RTE_BSW_MODULE_INSTANCE         ([!"num:i(count(RteBswModuleInstance/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_EXCLUSIVE_ACCESS_OPTIMIZATION ([!"num:i(count(RteExclusiveAccessOptimization/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_VFB_TRACE_CLIENT            ([!"num:i(count(RteGeneration/RteVfbTraceClient/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_IMPLICIT_COMMUNICATION      ([!"num:i(count(RteImplicitCommunication/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_INITIALIZATION_BEHAVIOR     ([!"num:i(count(RteInitializationBehavior/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_OS_INTERACTION              ([!"num:i(count(RteOsInteraction/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_SW_COMPONENT_INSTANCE       ([!"num:i(count(RteSwComponentInstance/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_SW_COMPONENT_TYPE           ([!"num:i(count(RteSwComponentType/*))"!]u)
# define RTECHECKS_NUM_OF_RTE_INITIALIZATION_RUNNABLE_BATCH ([!"num:i(count(RteInitializationRunnableBatch/*))"!]u)

#endif /* RTECHECKS_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: RteChecks_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
