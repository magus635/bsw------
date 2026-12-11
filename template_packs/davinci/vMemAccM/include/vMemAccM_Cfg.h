[!SELECT "as:modconf('vMemAccM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vMemAccM_Cfg.h
 *            Module: vMemAccM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VMEMACCM_CFG_H)
# define VMEMACCM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "vMemAccM_vMemCfg.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VMEMACCM_CFG_MAJOR_VERSION                    (7u)
# define VMEMACCM_CFG_MINOR_VERSION                    (5u)

# define VMEMACCM_VERSION_INFO_API                        [!IF "node:exists(vMemAccMGeneral/vMemAccMVersionInfoApi)"!][!IF "vMemAccMGeneral/vMemAccMVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VMEMACCM_COMPARE_API                             [!IF "node:exists(vMemAccMGeneral/vMemAccMCompareApi)"!][!IF "vMemAccMGeneral/vMemAccMCompareApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VMEMACCM_USE_DOWNLOADABLE_VMEM                   [!IF "node:exists(vMemAccMGeneral/vMemAccMUseDownloadableVMem)"!][!IF "vMemAccMGeneral/vMemAccMUseDownloadableVMem = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VMEMACCM_MINIMAL_SYNC                            [!IF "node:exists(vMemAccMGeneral/vMemAccMMinimalSync)"!][!IF "vMemAccMGeneral/vMemAccMMinimalSync = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VMEMACCM_DEV_ERROR_DETECT                        [!IF "node:exists(vMemAccMGeneral/vMemAccMDevErrorDetect)"!][!IF "vMemAccMGeneral/vMemAccMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VMEMACCM_DEV_ERROR_REPORT                        [!IF "node:exists(vMemAccMGeneral/vMemAccMDevErrorDetect)"!][!IF "vMemAccMGeneral/vMemAccMDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VMEMACCM_MAIN_FUNCTION_PERIOD                    [!IF "node:exists(vMemAccMGeneral/vMemAccMMainFunctionPeriod)"!](([!"vMemAccMGeneral/vMemAccMMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define VMEMACCM_MAIN_FUNCTION_TRIGGERING                [!IF "node:exists(vMemAccMGeneral/vMemAccMMainFunctionTriggering)"!][!"vMemAccMGeneral/vMemAccMMainFunctionTriggering"!][!ELSE!]FixedCycleTime[!ENDIF!]
# define VMEMACCM_SAFE_BSW_CHECKS                         [!IF "node:exists(vMemAccMGeneral/vMemAccMSafeBswChecks)"!][!IF "vMemAccMGeneral/vMemAccMSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VMEMACCM_MULTI_PARTITION_USECASE                 [!IF "node:exists(vMemAccMMultiPartitionConfiguration/vMemAccMMultiPartitionUsecase)"!][!"vMemAccMMultiPartitionConfiguration/vMemAccMMultiPartitionUsecase"!][!ELSE!]SynchronizeMultipleNVRAMAccessors[!ENDIF!]
# define VMEMACCM_MASTER_PARTITION_ID                     [!IF "node:exists(vMemAccMMultiPartitionConfiguration/vMemAccMMasterPartitionConfiguration/vMemAccMMasterPartitionId)"!](([!"vMemAccMMultiPartitionConfiguration/vMemAccMMasterPartitionConfiguration/vMemAccMMasterPartitionId"!]u))[!ELSE!](0u)[!ENDIF!]
# define VMEMACCM_NUM_OF_ADDRESS_AREA_CONFIGURATION       ([!"num:i(count(vMemAccMAddressAreaConfiguration/*))"!]u)
# define VMEMACCM_NUM_OF_PARTITION_CONFIGURATION          ([!"num:i(count(vMemAccMMultiPartitionConfiguration/vMemAccMPartitionConfiguration/*))"!]u)
# define VMEMACCM_NUM_OF_SYNCHRONIZATION_GROUP_CONFIGURATION ([!"num:i(count(vMemAccMSynchronizationGroupConfiguration/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(vMemAccMAddressAreaConfiguration)"!][!//
[!LOOP "vMemAccMAddressAreaConfiguration/*"!][!//
[!IF "node:exists(vMemAccMAddressAreaId)"!][!//
# define vMemAccMConf_vMemAccMAddressAreaConfiguration_[!"@name"!] ([!"vMemAccMAddressAreaId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(vMemAccMMultiPartitionConfiguration/vMemAccMPartitionConfiguration)"!][!//
[!LOOP "vMemAccMMultiPartitionConfiguration/vMemAccMPartitionConfiguration/*"!][!//
[!IF "node:exists(vMemAccMPartitionId)"!][!//
# define vMemAccMConf_vMemAccMPartitionConfiguration_[!"@name"!] ([!"vMemAccMPartitionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(vMemAccMSynchronizationGroupConfiguration)"!][!//
[!LOOP "vMemAccMSynchronizationGroupConfiguration/*"!][!//
[!IF "node:exists(vMemAccMSynchronizationGroupId)"!][!//
# define vMemAccMConf_vMemAccMSynchronizationGroupConfiguration_[!"@name"!] ([!"vMemAccMSynchronizationGroupId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VMEMACCM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vMemAccM_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
