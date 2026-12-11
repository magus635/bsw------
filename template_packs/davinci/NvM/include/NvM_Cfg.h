[!SELECT "as:modconf('NvM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: NvM_Cfg.h
 *            Module: NvM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (NVM_CFG_H)
# define NVM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define NVM_CFG_MAJOR_VERSION                    (10u)
# define NVM_CFG_MINOR_VERSION                    (4u)

# define NVM_INTERNAL_BUFFER_LENGTH                       (1u)
# define NVM_INTERNAL_IMMEDIATE_DATA_BUFFER_LENGTH        (1u)
# define NVM_CFG_PATCH_VERSION                            (0u)
# define NVM_DEV_ERROR_DETECT                             [!IF "node:exists(NvMCommon/NvMDevErrorDetect)"!][!IF "NvMCommon/NvMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_DYNAMIC_CONFIGURATION                        [!IF "node:exists(NvMCommon/NvMDynamicConfiguration)"!][!IF "NvMCommon/NvMDynamicConfiguration = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_API_CONFIG_CLASS_1                           (1u)
# define NVM_API_CONFIG_CLASS_2                           (3u)
# define NVM_API_CONFIG_CLASS_3                           (7u)
# define NVM_API_CONFIG_CLASS                             [!IF "node:exists(NvMCommon/NvMApiConfigClass)"!][!"NvMCommon/NvMApiConfigClass"!][!ELSE!]NVM_API_CONFIG_CLASS_3[!ENDIF!]
# define NVM_COMPILED_CONFIG_ID                           [!IF "node:exists(NvMCommon/NvMCompiledConfigId)"!](([!"NvMCommon/NvMCompiledConfigId"!]u))[!ELSE!](1u)[!ENDIF!]
# define NVM_DRV_MODE_SWITCH                              [!IF "node:exists(NvMCommon/NvMDrvModeSwitch)"!][!IF "NvMCommon/NvMDrvModeSwitch = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_POLLING_MODE                                 [!IF "node:exists(NvMCommon/NvMPollingMode)"!][!IF "NvMCommon/NvMPollingMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_DATA_INTEGRITY_INT_BUFFER                    [!IF "node:exists(NvMCommonVendorParams/NvMDataIntegrityIntBuffer)"!][!IF "NvMCommonVendorParams/NvMDataIntegrityIntBuffer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_VERSION_INFO_API                             [!IF "node:exists(NvMCommon/NvMVersionInfoApi)"!][!IF "NvMCommon/NvMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_SET_RAM_BLOCK_STATUS_API                     [!IF "node:exists(NvMCommon/NvMSetRamBlockStatusApi)"!][!IF "NvMCommon/NvMSetRamBlockStatusApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_KILL_WRITEALL_API                            [!IF "node:exists(NvMCommonVendorParams/NvMKillWriteAllApi)"!][!IF "NvMCommonVendorParams/NvMKillWriteAllApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_REPAIR_REDUNDANT_BLOCKS_API                  [!IF "node:exists(NvMCommon/NvMRepairRedundantBlocksApi)"!][!IF "NvMCommon/NvMRepairRedundantBlocksApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_PRE_READALL_API                              [!IF "node:exists(NvMCommonVendorParams/NvMPreReadAllApi)"!][!IF "NvMCommonVendorParams/NvMPreReadAllApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_DATASET_SELECTION_BITS                       [!IF "node:exists(NvMCommon/NvMDatasetSelectionBits)"!](([!"NvMCommon/NvMDatasetSelectionBits"!]u))[!ELSE!](4u)[!ENDIF!]
# define NVM_JOB_FORWARDING_TO_MEMORY_CORE                [!IF "node:exists(NvMCommonVendorParams/NvMJobForwardingToMemoryCore)"!][!IF "NvMCommonVendorParams/NvMJobForwardingToMemoryCore = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_DCM_BLOCK_OFFSET                             0x8000u
# define NVM_USE_ASR440_CALLBACK_INTERFACE                [!IF "node:exists(NvMCommon/NvMUseAsr440CallbackInterface)"!][!IF "NvMCommon/NvMUseAsr440CallbackInterface = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_DEV_ERROR_REPORT                             [!IF "node:exists(NvMCommon/NvMDevErrorDetect)"!][!IF "NvMCommon/NvMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_BSW_M_MULTI_BLOCK_JOB_STATUS_INFORMATION     [!IF "node:exists(NvMCommon/NvMBswMMultiBlockJobStatusInformation)"!][!IF "NvMCommon/NvMBswMMultiBlockJobStatusInformation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_CRC_NUM_OF_BYTES                             [!IF "node:exists(NvMCommon/NvMCrcNumOfBytes)"!](([!"NvMCommon/NvMCrcNumOfBytes"!]u))[!ELSE!](64u)[!ENDIF!]
# define NVM_JOB_PRIORITIZATION                           [!IF "node:exists(NvMCommon/NvMJobPrioritization)"!][!IF "NvMCommon/NvMJobPrioritization = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_REPEAT_MIRROR_OPERATIONS                     [!IF "node:exists(NvMCommon/NvMRepeatMirrorOperations)"!](([!"NvMCommon/NvMRepeatMirrorOperations"!]u))[!ELSE!](0u)[!ENDIF!]
# define NVM_SIZE_IMMEDIATE_JOB_QUEUE                     [!IF "node:exists(NvMCommon/NvMSizeImmediateJobQueue)"!](([!"NvMCommon/NvMSizeImmediateJobQueue"!]u))[!ELSE!](1u)[!ENDIF!]
# define NVM_SIZE_STANDARD_JOB_QUEUE                      [!IF "node:exists(NvMCommon/NvMSizeStandardJobQueue)"!](([!"NvMCommon/NvMSizeStandardJobQueue"!]u))[!ELSE!](8u)[!ENDIF!]
# define NVM_MAX_NO_OF_WRITE_RETRIES                      [!IF "node:exists(NvMCommon/NvMMaxNoOfWriteRetries)"!](([!"NvMCommon/NvMMaxNoOfWriteRetries"!]u))[!ELSE!](1u)[!ENDIF!]
# define NVM_MAIN_FUNCTION_PERIOD                         [!IF "node:exists(NvMCommon/NvMMainFunctionPeriod)"!](([!"NvMCommon/NvMMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define NVM_USE_BLOCK_ID_CHECK                           [!IF "node:exists(NvMCommon/NvMUseBlockIdCheck)"!][!IF "NvMCommon/NvMUseBlockIdCheck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define NVM_SAFE_BSW_CHECKS                              [!IF "node:exists(NvMCommon/NvMSafeBswChecks)"!][!IF "NvMCommon/NvMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define NVM_CSM_RETRY_COUNTER                            [!IF "node:exists(NvMCommon/NvMCsmRetryCounter)"!](([!"NvMCommon/NvMCsmRetryCounter"!]u))[!ELSE!](0u)[!ENDIF!]
# define NVM_NUM_OF_BLOCK_DESCRIPTOR                      ([!"num:i(count(NvMBlockDescriptor/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(NvMBlockDescriptor)"!][!//
[!LOOP "NvMBlockDescriptor/*"!][!//
[!IF "node:exists(NvMNvramBlockIdentifier)"!][!//
# define NvMConf_NvMBlockDescriptor_[!"@name"!] ([!"NvMNvramBlockIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* NVM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: NvM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
