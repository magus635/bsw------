[!SELECT "as:modconf('VX1000')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VX1000_Cfg.h
 *            Module: VX1000
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VX1000_CFG_H)
# define VX1000_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VX1000_CFG_MAJOR_VERSION                    (1u)
# define VX1000_CFG_MINOR_VERSION                    (0u)

# define VX1000_CLOCK_TIMER_COUNTS_UP                     [!IF "node:exists(VX1000Config/VX1000TimerSettings/VX1000_CLOCK_TIMER_COUNTS_UP)"!][!IF "VX1000Config/VX1000TimerSettings/VX1000_CLOCK_TIMER_COUNTS_UP = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_CLOCK_TIMER_SIZE                          [!IF "node:exists(VX1000Config/VX1000TimerSettings/VX1000_CLOCK_TIMER_SIZE)"!](([!"VX1000Config/VX1000TimerSettings/VX1000_CLOCK_TIMER_SIZE"!]u))[!ELSE!](32u)[!ENDIF!]
# define VX1000_DETECTION_TIMEOUT_US                      [!IF "node:exists(VX1000Config/VX1000ECUStartupConfiguration/VX1000_DETECTION_TIMEOUT_US)"!](([!"VX1000Config/VX1000ECUStartupConfiguration/VX1000_DETECTION_TIMEOUT_US"!]u))[!ELSE!](1000u)[!ENDIF!]
# define VX1000_COLDSTART_TIMEOUT_MS                      [!IF "node:exists(VX1000Config/VX1000ECUStartupConfiguration/VX1000_COLDSTART_TIMEOUT_MS)"!](([!"VX1000Config/VX1000ECUStartupConfiguration/VX1000_COLDSTART_TIMEOUT_MS"!]u))[!ELSE!](25u)[!ENDIF!]
# define VX1000_DETECTION                                 [!IF "node:exists(VX1000Config/VX1000ECUStartupConfiguration/VX1000_DETECTION)"!][!IF "VX1000Config/VX1000ECUStartupConfiguration/VX1000_DETECTION = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_PCIE_IS_EXCLUSIVE_FOR_VX                  [!IF "node:exists(VX1000Config/VX1000TargetInterface/VX1000PCIe/VX1000_PCIE_IS_EXCLUSIVE_FOR_VX)"!][!IF "VX1000Config/VX1000TargetInterface/VX1000PCIe/VX1000_PCIE_IS_EXCLUSIVE_FOR_VX = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_PCIELINK_IS_SETUP_BY_ECU                  [!IF "node:exists(VX1000Config/VX1000TargetInterface/VX1000PCIe/VX1000_PCIELINK_IS_SETUP_BY_ECU)"!][!IF "VX1000Config/VX1000TargetInterface/VX1000PCIe/VX1000_PCIELINK_IS_SETUP_BY_ECU = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_TARGET                                    [!IF "node:exists(VX1000Config/VX1000TargetConfiguration/VX1000_TARGET)"!][!"VX1000Config/VX1000TargetConfiguration/VX1000_TARGET"!][!ELSE!]VX1000_TARGET_ARM[!ENDIF!]
# define VX1000_DERIVATIVE_CLASS                          [!IF "node:exists(VX1000Config/VX1000TargetConfiguration/Infineon/VX1000_DERIVATIVE_CLASS)"!][!"VX1000Config/VX1000TargetConfiguration/Infineon/VX1000_DERIVATIVE_CLASS"!][!ELSE!]VX1000_DERIVATIVE_ANY[!ENDIF!]
# define VX1000_FORCE_NO_DAP_NO_TRIG                      [!IF "node:exists(VX1000Config/VX1000TargetConfiguration/Infineon/VX1000_FORCE_NO_DAP_NO_TRIG)"!][!IF "VX1000Config/VX1000TargetConfiguration/Infineon/VX1000_FORCE_NO_DAP_NO_TRIG = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_DISABLE_INSTRUMENTATION                   [!IF "node:exists(VX1000General/VX1000_DISABLE_INSTRUMENTATION)"!][!IF "VX1000General/VX1000_DISABLE_INSTRUMENTATION = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_CFG_VER_MAJOR                             [!IF "node:exists(VX1000General/VX1000_CFG_VER_MAJOR)"!](([!"VX1000General/VX1000_CFG_VER_MAJOR"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_BSWMD_INTERFACE_VERSION                   [!IF "node:exists(VX1000General/VX1000_BSWMD_INTERFACE_VERSION)"!](([!"VX1000General/VX1000_BSWMD_INTERFACE_VERSION"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_CFG_VER_MINOR                             [!IF "node:exists(VX1000General/VX1000_CFG_VER_MINOR)"!](([!"VX1000General/VX1000_CFG_VER_MINOR"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_APPDRIVER_CONFIGVERSION                   [!IF "node:exists(VX1000General/VX1000_APPDRIVER_CONFIGVERSION)"!](([!"VX1000General/VX1000_APPDRIVER_CONFIGVERSION"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_MEAS_CFG_ENABLE                           [!IF "node:exists(VX1000General/VX1000MeasurementAutomation/VX1000_MEAS_CFG_ENABLE)"!][!IF "VX1000General/VX1000MeasurementAutomation/VX1000_MEAS_CFG_ENABLE = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_MAILBOX                                   [!IF "node:exists(VX1000Features/VX1000Mailbox/VX1000_MAILBOX)"!][!IF "VX1000Features/VX1000Mailbox/VX1000_MAILBOX = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_MAILBOX_SLOTS                             [!IF "node:exists(VX1000Features/VX1000Mailbox/VX1000_MAILBOX_SLOTS)"!](([!"VX1000Features/VX1000Mailbox/VX1000_MAILBOX_SLOTS"!]u))[!ELSE!](4u)[!ENDIF!]
# define VX1000_MAILBOX_SLOT_DWORDS                       [!IF "node:exists(VX1000Features/VX1000Mailbox/VX1000_MAILBOX_SLOT_DWORDS)"!](([!"VX1000Features/VX1000Mailbox/VX1000_MAILBOX_SLOT_DWORDS"!]u))[!ELSE!](16u)[!ENDIF!]
# define VX1000_OVERLAY                                   [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000_OVERLAY)"!][!IF "VX1000Features/VX1000CalPag/VX1000_OVERLAY = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_MAILBOX_OVERLAY_CONTROL                   [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000_MAILBOX_OVERLAY_CONTROL)"!][!IF "VX1000Features/VX1000CalPag/VX1000_MAILBOX_OVERLAY_CONTROL = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OVLENBL_SYNC_PAGESWITCH                   [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_SYNC_PAGESWITCH)"!][!IF "VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_SYNC_PAGESWITCH = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OVLENBL_USE_VX_EPK_TRANS                  [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_USE_VX_EPK_TRANS)"!][!IF "VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_USE_VX_EPK_TRANS = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OVLENBL_VALIDATE_PAGESW                   [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_VALIDATE_PAGESW)"!][!IF "VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVLENBL_VALIDATE_PAGESW = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OVERLAY_VX_CONFIGURABLE                   [!IF "node:exists(VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVERLAY_VX_CONFIGURABLE)"!][!IF "VX1000Features/VX1000CalPag/VX1000PagByVX1000/VX1000_OVERLAY_VX_CONFIGURABLE = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_MAILBOX_FLASH                             [!IF "node:exists(VX1000Features/VX1000Programming/VX1000_MAILBOX_FLASH)"!][!IF "VX1000Features/VX1000Programming/VX1000_MAILBOX_FLASH = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OLDA                                      [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_OLDA)"!][!IF "VX1000Features/VX1000Daq/VX1000_OLDA = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_SUPPRESS_IPO_API                          [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_SUPPRESS_IPO_API)"!][!IF "VX1000Features/VX1000Daq/VX1000_SUPPRESS_IPO_API = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_ENABLE_RADAR_API                          [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_ENABLE_RADAR_API)"!][!IF "VX1000Features/VX1000Daq/VX1000_ENABLE_RADAR_API = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_ENABLE_DAQ_STATUS_API                     [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_ENABLE_DAQ_STATUS_API)"!][!IF "VX1000Features/VX1000Daq/VX1000_ENABLE_DAQ_STATUS_API = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_IGNORE_MBUF_EVENTMODE                     [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_IGNORE_MBUF_EVENTMODE)"!][!IF "VX1000Features/VX1000Daq/VX1000_IGNORE_MBUF_EVENTMODE = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_SUPPRESS_TRACE_SUPPORT                    [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_SUPPRESS_TRACE_SUPPORT)"!][!IF "VX1000Features/VX1000Daq/VX1000_SUPPRESS_TRACE_SUPPORT = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_SUPPRESS_ITM_SUPPORT                      [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_SUPPRESS_ITM_SUPPORT)"!][!IF "VX1000Features/VX1000Daq/VX1000_SUPPRESS_ITM_SUPPORT = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_OLDA_OVERLOAD_DETECTION                   [!IF "node:exists(VX1000Features/VX1000Daq/VX1000_OLDA_OVERLOAD_DETECTION)"!][!IF "VX1000Features/VX1000Daq/VX1000_OLDA_OVERLOAD_DETECTION = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_MEMSYNC_TRIGGER_COUNT                     [!IF "node:exists(VX1000Features/VX1000Daq/VX1000Memsync/VX1000_MEMSYNC_TRIGGER_COUNT)"!](([!"VX1000Features/VX1000Daq/VX1000Memsync/VX1000_MEMSYNC_TRIGGER_COUNT"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_STIM                                      [!IF "node:exists(VX1000Features/VX1000Stim/VX1000_STIM)"!][!IF "VX1000Features/VX1000Stim/VX1000_STIM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_STIM_BENCHMARK                            [!IF "node:exists(VX1000Features/VX1000Stim/VX1000_STIM_BENCHMARK)"!][!IF "VX1000Features/VX1000Stim/VX1000_STIM_BENCHMARK = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VX1000_STIM_HISTOGRAM                            [!IF "node:exists(VX1000Features/VX1000Stim/VX1000_STIM_HISTOGRAM)"!](([!"VX1000Features/VX1000Stim/VX1000_STIM_HISTOGRAM"!]u))[!ELSE!](0u)[!ENDIF!]
# define VX1000_FLUSH_TRACE_FOR_STIM                      [!IF "node:exists(VX1000Features/VX1000Stim/VX1000_FLUSH_TRACE_FOR_STIM)"!][!IF "VX1000Features/VX1000Stim/VX1000_FLUSH_TRACE_FOR_STIM = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_STIM_BY_OLDA                              [!IF "node:exists(VX1000Features/VX1000Stim/VX1000_STIM_BY_OLDA)"!][!IF "VX1000Features/VX1000Stim/VX1000_STIM_BY_OLDA = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VX1000_NUM_OF_EVENT                              ([!"num:i(count(VX1000Config/VX1000Events/VX1000Event/*))"!]u)
# define VX1000_NUM_OF_MEMORY_CONFIGURATION               ([!"num:i(count(VX1000Config/VX1000MemoryConfiguration/*))"!]u)

#endif /* VX1000_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VX1000_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
