[!SELECT "as:modconf('Rtm')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Rtm_Cfg.h
 *            Module: Rtm
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (RTM_CFG_H)
# define RTM_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "Rtm_Cbk.h"
# include "SchM_Rtm.h"
# include "Os.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define RTM_CFG_MAJOR_VERSION                    (12u)
# define RTM_CFG_MINOR_VERSION                    (0u)

# define RTM_NUMBER_OF_TASKRESPONSETIME_PERCENTILES       0u
# define RTM_FIRST_LET_MP                                 0u
# define RTM_TIME_MEASUREMENT                             STD_ON
# define RTM_CTR_DIRECTION                                [!IF "node:exists(RtmGeneral/RtmCtrDirection)"!][!"RtmGeneral/RtmCtrDirection"!][!ELSE!]RTM_UP[!ENDIF!]
# define RTM_TIMER_OVERRUN_SUPPORT                        [!IF "node:exists(RtmGeneral/RtmTimerOverrunSupport)"!][!IF "RtmGeneral/RtmTimerOverrunSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTM_NUMBER_OF_ISRS                               1u
# define RTM_CPU_LOAD_CONTROL_OFF                         0x0u
# define RTM_CPU_LOAD_CONTROL_C_API                       0x1u
# define RTM_CPU_LOAD_CONTROL_XCP                         0x2u
# define RTM_CPU_LOAD_CONTROL_MODE                        [!IF "node:exists(RtmCpuLoadMeasurement/RtmCpuLoadControlMode)"!][!"RtmCpuLoadMeasurement/RtmCpuLoadControlMode"!][!ELSE!]C_API[!ENDIF!]
# define RTM_IS_ANY_CPU_LOAD_MP_SET_TO_AUTOSTART          STD_OFF
# define RTM_XCP_IS_PRESENT                               STD_OFF
# define RTM_NVM_IS_USED                                  STD_OFF
# define RTM_NVM_IS_USED_FOR_CPU_LOAD_HISTOGRAM           STD_OFF
# define RTM_NVM_IS_USED_FOR_TASK_RESPONSE_TIME           STD_OFF
# define RTM_NVM_IS_USED_FOR_TASK_STACK_USAGE             STD_OFF
# define RTM_NVM_IS_USED_FOR_RESULTS                      STD_OFF
# define RTM_NUMBER_OF_CPULOAD_PERCENTILES                [!IF "node:exists(RtmCpuLoadMeasurement/RtmNumberOfCpuLoadPercentiles)"!](([!"RtmCpuLoadMeasurement/RtmNumberOfCpuLoadPercentiles"!]u))[!ELSE!](10u)[!ENDIF!]
# define RTM_MULTI_INSTRUMENTATION                        STD_OFF
# define RTM_NUMBER_OF_MULTI_MPS                          (0x000000u)
# define RTM_CONTROL                                      [!IF "node:exists(RtmGeneral/RtmControl)"!][!IF "RtmGeneral/RtmControl = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTM_MEASUREMENT_MAX_VAL                          (0xFFFFFFFFu)
# define RTM_DEV_ERROR_DETECT                             [!IF "node:exists(RtmGeneral/RtmDevErrorDetect)"!][!IF "RtmGeneral/RtmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RTM_DEV_ERROR_REPORT                             [!IF "node:exists(RtmGeneral/RtmDevErrorDetect)"!][!IF "RtmGeneral/RtmDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RTM_NET_OR_FLAT_RUNTIME_SUPPORT                  STD_OFF
# define RTM_GROSS_EXECUTION_TIME_AVAILABLE               STD_OFF
# define RTM_FLAT_EXECUTION_TIME_AVAILABLE                STD_OFF
# define RTM_NET_EXECUTION_TIME_AVAILABLE                 STD_OFF
# define RTM_MEASUREMENT_CTR_FREQUENCY                    [!IF "node:exists(RtmGeneral/RtmMeasurementCtrFrequency)"!](([!"RtmGeneral/RtmMeasurementCtrFrequency"!]u))[!ELSE!](10000u)[!ENDIF!]
# define RTM_MAINFUNCTION_CYCLE_TIME                      [!IF "node:exists(RtmGeneral/RtmMainfunctionCycleTime)"!](([!"RtmGeneral/RtmMainfunctionCycleTime"!]))[!ELSE!](0.01)[!ENDIF!]
# define RTM_32_BIT_TIMER                                 [!IF "node:exists(RtmGeneral/Rtm32BitTimer)"!][!IF "RtmGeneral/Rtm32BitTimer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define RTM_USE_NESTING_COUNTER                          [!IF "node:exists(RtmGeneral/RtmUseNestingCounter)"!][!IF "RtmGeneral/RtmUseNestingCounter = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RTM_USED_CORE_MASK                               [!IF "node:exists(RtmGeneral/RtmUsedCoreMask)"!](([!"RtmGeneral/RtmUsedCoreMask"!]u))[!ELSE!](1u)[!ENDIF!]
# define RTM_SAFE_BSW_CHECKS                              [!IF "node:exists(RtmGeneral/RtmSafeBswChecks)"!][!IF "RtmGeneral/RtmSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define RTM_HYPERPERIOD                                  [!IF "node:exists(RtmCpuLoadMeasurement/RtmHyperperiod)"!](([!"RtmCpuLoadMeasurement/RtmHyperperiod"!]))[!ELSE!](0.1)[!ENDIF!]
# define RTM_NUM_OF_MEASUREMENT_POINT                     ([!"num:i(count(RtmMeasurementPoint/*))"!]u)
# define RTM_NUM_OF_CORE_DEFINITION                       ([!"num:i(count(RtmCoreDefinition/*))"!]u)
# define RTM_NUM_OF_MULTI_INSTRUMENT_MP                   ([!"num:i(count(RtmMultiInstrumentMP/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(RtmMeasurementPoint)"!][!//
[!LOOP "RtmMeasurementPoint/*"!][!//
[!IF "node:exists(RtmMeasurementId)"!][!//
# define RtmConf_RtmMeasurementPoint_[!"@name"!] ([!"RtmMeasurementId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(RtmCoreDefinition)"!][!//
[!LOOP "RtmCoreDefinition/*"!][!//
[!IF "node:exists(RtmCoreDefinitionId)"!][!//
# define RtmConf_RtmCoreDefinition_[!"@name"!] ([!"RtmCoreDefinitionId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(RtmMultiInstrumentMP)"!][!//
[!LOOP "RtmMultiInstrumentMP/*"!][!//
[!IF "node:exists(RtmMultiMeasurementId)"!][!//
# define RtmConf_RtmMultiInstrumentMP_[!"@name"!] ([!"RtmMultiMeasurementId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* RTM_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Rtm_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
