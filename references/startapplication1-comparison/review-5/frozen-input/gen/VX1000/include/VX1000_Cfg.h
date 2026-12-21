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

# define VX1000_CLOCK_TIMER_COUNTS_UP                     STD_ON
# define VX1000_CLOCK_TIMER_SIZE                          ((32u))
# define VX1000_DETECTION_TIMEOUT_US                      ((50000u))
# define VX1000_COLDSTART_TIMEOUT_MS                      ((15u))
# define VX1000_DETECTION                                 STD_ON
# define VX1000_PCIE_IS_EXCLUSIVE_FOR_VX                  STD_OFF
# define VX1000_PCIELINK_IS_SETUP_BY_ECU                  STD_OFF
# define VX1000_TARGET                                    VX1000_TARGET_ARM
# define VX1000_DERIVATIVE_CLASS                          VX1000_DERIVATIVE_ANY
# define VX1000_FORCE_NO_DAP_NO_TRIG                      STD_OFF
# define VX1000_DISABLE_INSTRUMENTATION                   STD_OFF
# define VX1000_CFG_VER_MAJOR                             ((2u))
# define VX1000_BSWMD_INTERFACE_VERSION                   ((1u))
# define VX1000_CFG_VER_MINOR                             ((1u))
# define VX1000_APPDRIVER_CONFIGVERSION                   ((0u))
# define VX1000_MEAS_CFG_ENABLE                           STD_OFF
# define VX1000_MAILBOX                                   STD_OFF
# define VX1000_MAILBOX_SLOTS                             (4u)
# define VX1000_MAILBOX_SLOT_DWORDS                       (16u)
# define VX1000_OVERLAY                                   STD_OFF
# define VX1000_MAILBOX_OVERLAY_CONTROL                   STD_OFF
# define VX1000_OVLENBL_SYNC_PAGESWITCH                   STD_OFF
# define VX1000_OVLENBL_USE_VX_EPK_TRANS                  STD_OFF
# define VX1000_OVLENBL_VALIDATE_PAGESW                   STD_OFF
# define VX1000_OVERLAY_VX_CONFIGURABLE                   STD_OFF
# define VX1000_MAILBOX_FLASH                             STD_OFF
# define VX1000_OLDA                                      STD_ON
# define VX1000_SUPPRESS_IPO_API                          STD_ON
# define VX1000_ENABLE_RADAR_API                          STD_OFF
# define VX1000_ENABLE_DAQ_STATUS_API                     STD_ON
# define VX1000_IGNORE_MBUF_EVENTMODE                     STD_OFF
# define VX1000_SUPPRESS_TRACE_SUPPORT                    STD_ON
# define VX1000_SUPPRESS_ITM_SUPPORT                      STD_OFF
# define VX1000_OLDA_OVERLOAD_DETECTION                   STD_ON
# define VX1000_MEMSYNC_TRIGGER_COUNT                     (0u)
# define VX1000_STIM                                      STD_ON
# define VX1000_STIM_BENCHMARK                            STD_OFF
# define VX1000_STIM_HISTOGRAM                            (0u)
# define VX1000_FLUSH_TRACE_FOR_STIM                      STD_ON
# define VX1000_STIM_BY_OLDA                              STD_ON
# define VX1000_NUM_OF_EVENT                              (3u)
# define VX1000_NUM_OF_MEMORY_CONFIGURATION               (1u)

#endif /* VX1000_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VX1000_Cfg.h
 *********************************************************************************************************************/
