[!SELECT "as:modconf('Os')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Os_Cfg.h
 *            Module: Os
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (OS_CFG_H)
# define OS_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "Os_Hal_Cfg.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define OS_CFG_MAJOR_VERSION                    (2u)
# define OS_CFG_MINOR_VERSION                    (98u)

# define OS_NUMBER_OF_CORES                               [!IF "node:exists(OsOS/OsNumberOfCores)"!](([!"OsOS/OsNumberOfCores"!]u))[!ELSE!](1u)[!ENDIF!]
# define OS_SCALABILITY_CLASS                             [!IF "node:exists(OsOS/OsScalabilityClass)"!][!"OsOS/OsScalabilityClass"!][!ELSE!]SC1[!ENDIF!]
# define OS_STACK_MONITORING                              [!IF "node:exists(OsOS/OsStackMonitoring)"!][!IF "OsOS/OsStackMonitoring = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define OS_STATUS                                        [!IF "node:exists(OsOS/OsStatus)"!][!"OsOS/OsStatus"!][!ELSE!]EXTENDED[!ENDIF!]
# define OS_USE_ARTI                                      [!IF "node:exists(OsOS/OsUseArti)"!][!IF "OsOS/OsUseArti = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_USE_GET_SERVICE_ID                            [!IF "node:exists(OsOS/OsUseGetServiceId)"!][!IF "OsOS/OsUseGetServiceId = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_USE_PARAMETER_ACCESS                          [!IF "node:exists(OsOS/OsUseParameterAccess)"!][!IF "OsOS/OsUseParameterAccess = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_USE_RES_SCHEDULER                             [!IF "node:exists(OsOS/OsUseResScheduler)"!][!IF "OsOS/OsUseResScheduler = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_FORCIBLE_TERMINATION                          [!IF "node:exists(OsOS/OsForcibleTermination)"!][!IF "OsOS/OsForcibleTermination = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_GENERATE_CALLOUT_STUBS                        [!IF "node:exists(OsOS/OsGenerateCalloutStubs)"!][!IF "OsOS/OsGenerateCalloutStubs = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define OS_GENERATE_MEM_MAP                              [!IF "node:exists(OsOS/OsGenerateMemMap)"!][!"OsOS/OsGenerateMemMap"!][!ELSE!]COMPLETE[!ENDIF!]
# define OS_GENERATE_MEM_MAP_FOR_NEAR_ADDRESSING          [!IF "node:exists(OsOS/OsGenerateMemMapForNearAddressing)"!][!IF "OsOS/OsGenerateMemMapForNearAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define OS_GENERATE_MEM_MAP_FOR_THREADS                  [!IF "node:exists(OsOS/OsGenerateMemMapForThreads)"!][!IF "OsOS/OsGenerateMemMapForThreads = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_SERVICE_PROTECTION                            [!IF "node:exists(OsOS/OsServiceProtection)"!][!IF "OsOS/OsServiceProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_STACK_USAGE_MEASUREMENT                       [!IF "node:exists(OsOS/OsStackUsageMeasurement)"!][!IF "OsOS/OsStackUsageMeasurement = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_USE_X_SIGNAL_ASYNC_API_CALLS                  [!IF "node:exists(OsOS/OsUseXSignalAsyncApiCalls)"!][!IF "OsOS/OsUseXSignalAsyncApiCalls = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_FPU_USAGE                                     [!IF "node:exists(OsOS/OsFpuUsage)"!][!"OsOS/OsFpuUsage"!][!ELSE!]NONE[!ENDIF!]
# define OS_USE_CASE                                      [!IF "node:exists(OsOS/OsUseCase)"!][!"OsOS/OsUseCase"!][!ELSE!]STANDARD[!ENDIF!]
# define OS_ASSERTIONS                                    [!IF "node:exists(OsOS/OsDebug/OsAssertions)"!][!IF "OsOS/OsDebug/OsAssertions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_ORTI_DEBUG_SUPPORT                            [!IF "node:exists(OsOS/OsDebug/OsORTIDebugSupport)"!][!"OsOS/OsDebug/OsORTIDebugSupport"!][!ELSE!]ORTI_22_ADDITIONAL[!ENDIF!]
# define OS_ARTI_HOOKS                                    [!IF "node:exists(OsOS/OsDebug/OsArtiHooks)"!][!"OsOS/OsDebug/OsArtiHooks"!][!ELSE!]TASK[!ENDIF!]
# define OS_ERROR_HOOK                                    [!IF "node:exists(OsOS/OsHooks/OsErrorHook)"!][!IF "OsOS/OsHooks/OsErrorHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define OS_POST_TASK_HOOK                                [!IF "node:exists(OsOS/OsHooks/OsPostTaskHook)"!][!IF "OsOS/OsHooks/OsPostTaskHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_PRE_TASK_HOOK                                 [!IF "node:exists(OsOS/OsHooks/OsPreTaskHook)"!][!IF "OsOS/OsHooks/OsPreTaskHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_PROTECTION_HOOK                               [!IF "node:exists(OsOS/OsHooks/OsProtectionHook)"!][!IF "OsOS/OsHooks/OsProtectionHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_SHUTDOWN_HOOK                                 [!IF "node:exists(OsOS/OsHooks/OsShutdownHook)"!][!IF "OsOS/OsHooks/OsShutdownHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_STARTUP_HOOK                                  [!IF "node:exists(OsOS/OsHooks/OsStartupHook)"!][!IF "OsOS/OsHooks/OsStartupHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_PANIC_HOOK                                    [!IF "node:exists(OsOS/OsHooks/OsPanicHook)"!][!IF "OsOS/OsHooks/OsPanicHook = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define OS_KERNEL_VERSION                                [!IF "node:exists(OsPublishedInformation/OsKernelVersion)"!](([!"OsPublishedInformation/OsKernelVersion"!]u))[!ELSE!](0u)[!ENDIF!]
# define OS_VIRTUAL_MACHINE_ID                            [!IF "node:exists(OsVirtualization/OsVirtualMachineId)"!](([!"OsVirtualization/OsVirtualMachineId"!]u))[!ELSE!](0u)[!ENDIF!]
# define OS_NUM_OF_ALARM                                  ([!"num:i(count(OsAlarm/*))"!]u)
# define OS_NUM_OF_APP_MODE                               ([!"num:i(count(OsAppMode/*))"!]u)
# define OS_NUM_OF_APPLICATION                            ([!"num:i(count(OsApplication/*))"!]u)
# define OS_NUM_OF_BARRIER                                ([!"num:i(count(OsBarrier/*))"!]u)
# define OS_NUM_OF_CORE                                   ([!"num:i(count(OsCore/*))"!]u)
# define OS_NUM_OF_COUNTER                                ([!"num:i(count(OsCounter/*))"!]u)
# define OS_NUM_OF_EVENT                                  ([!"num:i(count(OsEvent/*))"!]u)
# define OS_NUM_OF_IOC_COMMUNICATION                      ([!"num:i(count(OsIoc/OsIocCommunication/*))"!]u)
# define OS_NUM_OF_ISR                                    ([!"num:i(count(OsIsr/*))"!]u)
# define OS_NUM_OF_MEMORY_REGION                          ([!"num:i(count(OsMemoryProtection/OsMemoryRegion/*))"!]u)
# define OS_NUM_OF_ACCESS_CHECK_REGION                    ([!"num:i(count(OsMemoryProtection/OsAccessCheckRegion/*))"!]u)
# define OS_NUM_OF_PERIPHERAL_REGION                      ([!"num:i(count(OsMemoryProtection/OsPeripheralRegion/*))"!]u)
# define OS_NUM_OF_STACK                                  ([!"num:i(count(OsOS/OsStackSummary/OsStack/*))"!]u)
# define OS_NUM_OF_MMU_TRANSLATION_STAGE                  ([!"num:i(count(OsOS/OsMmuSummary/OsMmuTranslationStage/*))"!]u)
# define OS_NUM_OF_DERIVATIVE_INFORMATION                 ([!"num:i(count(OsPublishedInformation/OsDerivativeInformation/*))"!]u)
# define OS_NUM_OF_RESOURCE                               ([!"num:i(count(OsResource/*))"!]u)
# define OS_NUM_OF_SCHEDULE_TABLE                         ([!"num:i(count(OsScheduleTable/*))"!]u)
# define OS_NUM_OF_SPINLOCK                               ([!"num:i(count(OsSpinlock/*))"!]u)
# define OS_NUM_OF_TASK                                   ([!"num:i(count(OsTask/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(OsApplication)"!][!//
[!LOOP "OsApplication/*"!][!//
[!IF "node:exists(OsAppMemoryProtectionIdentifier)"!][!//
# define OsConf_OsApplication_[!"@name"!] ([!"OsAppMemoryProtectionIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(OsIsr)"!][!//
[!LOOP "OsIsr/*"!][!//
[!IF "node:exists(OsIsrMemoryProtectionIdentifier)"!][!//
# define OsConf_OsIsr_[!"@name"!] ([!"OsIsrMemoryProtectionIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(OsMemoryProtection/OsMemoryRegion)"!][!//
[!LOOP "OsMemoryProtection/OsMemoryRegion/*"!][!//
[!IF "node:exists(OsMemoryRegionIdentifier)"!][!//
# define OsConf_OsMemoryRegion_[!"@name"!] ([!"OsMemoryRegionIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(OsTask)"!][!//
[!LOOP "OsTask/*"!][!//
[!IF "node:exists(OsTaskMemoryProtectionIdentifier)"!][!//
# define OsConf_OsTask_[!"@name"!] ([!"OsTaskMemoryProtectionIdentifier"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* OS_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Os_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
