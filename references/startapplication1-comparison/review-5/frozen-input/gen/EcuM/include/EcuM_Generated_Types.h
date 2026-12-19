/**********************************************************************************************************************
 *  COPYRIGHT
 *  -------------------------------------------------------------------------------------------------------------------
 *  \verbatim
 *  This file is part of the AUTOSAR BSW Configurator generated output.
 *  \endverbatim
 *  -------------------------------------------------------------------------------------------------------------------
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EcuM_Generated_Types.h
 *            Module: EcuM
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(ECUM_GENERATEDTYPES_H)
#define ECUM_GENERATEDTYPES_H

/**********************************************************************************************************************
 * INCLUDES
 *********************************************************************************************************************/

# include "Rte_EcuM_Type.h"
# include "Std_Types.h"

/**********************************************************************************************************************
 * GLOBAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/
/*! This type is a bit mask of wakeup sources. */
 typedef uint32 EcuM_WakeupSourceType;

/* Wakeup Source Symbolic Name Values */
#define EcuMConf_EcuMWakeupSource_ECUM_WKSOURCE_POWER (0u)
#define EcuMConf_EcuMWakeupSource_ECUM_WKSOURCE_RESET (1u)
#define EcuMConf_EcuMWakeupSource_ECUM_WKSOURCE_INTERNAL_RESET (2u)
#define EcuMConf_EcuMWakeupSource_ECUM_WKSOURCE_INTERNAL_WDG (3u)
#define EcuMConf_EcuMWakeupSource_ECUM_WKSOURCE_EXTERNAL_WDG (4u)
#define EcuMConf_EcuMWakeupSource_CN_MotorDomain_7dbd6036 (5u)

/* Wakeup Source Bitmasks */
#define ECUM_WKSOURCE_NONE                    (EcuM_WakeupSourceType)(0x00000000u)
#define ECUM_WKSOURCE_ALL_SOURCES             (EcuM_WakeupSourceType)(~((EcuM_WakeupSourceType)0x00UL))
#define ECUM_WKSOURCE_POWER (EcuM_WakeupSourceType)(1u)
#define ECUM_WKSOURCE_RESET (EcuM_WakeupSourceType)(2u)
#define ECUM_WKSOURCE_INTERNAL_RESET (EcuM_WakeupSourceType)(4u)
#define ECUM_WKSOURCE_INTERNAL_WDG (EcuM_WakeupSourceType)(8u)
#define ECUM_WKSOURCE_EXTERNAL_WDG (EcuM_WakeupSourceType)(16u)
#define ECUM_WKSOURCE_CN_MotorDomain_7dbd6036 (EcuM_WakeupSourceType)(32u)

/* ------------------------------------- Range of EcuM_StateType ------------------------------------------------- */
#define ECUM_SUBSTATE_MASK                                  (0x0Fu)
#define ECUM_STATE_STARTUP                                  (0x10u)
#define ECUM_STATE_STARTUP_ONE                              (0x11u)
#define ECUM_STATE_STARTUP_TWO                              (0x12u)
#define ECUM_STATE_WAKEUP                                   (0x20u)
#define ECUM_STATE_WAKEUP_ONE                               (0x21u)
#define ECUM_STATE_WAKEUP_VALIDATION                        (0x22u)
#define ECUM_STATE_WAKEUP_REACTION                          (0x23u)
#define ECUM_STATE_WAKEUP_TWO                               (0x24u)
#define ECUM_STATE_WAKEUP_WAKESLEEP                         (0x25u)
#define ECUM_STATE_WAKEUP_TTII                              (0x26u)
#define ECUM_STATE_RUN                                      (0x30u)
#define ECUM_STATE_APP_RUN                                  (0x32u)
#define ECUM_STATE_APP_POST_RUN                             (0x33u)
#define ECUM_STATE_SHUTDOWN                                 (0x40u)
#define ECUM_STATE_PREP_SHUTDOWN                            (0x44u)
#define ECUM_STATE_GO_SLEEP                                 (0x49u)
#define ECUM_STATE_GO_OFF_ONE                               (0x4Du)
#define ECUM_STATE_GO_OFF_TWO                               (0x4Eu)
#define ECUM_STATE_ERROR                                    (0xFFu)

typedef uint8 EcuM_WakeupStateType;

/* Wakeup States */
#define ECUM_WKSTATUS_NONE                                  (0u)
#define ECUM_WKSTATUS_PENDING                               (1u)
#define ECUM_WKSTATUS_VALIDATED                             (2u)
#define ECUM_WKSTATUS_EXPIRED                               (3u)
#define ECUM_WKSTATUS_CHECKWAKEUP                           (5u)
#define ECUM_WKSTATUS_ENABLED                               (6u)

/* Run Status */
#define ECUM_RUNSTATUS_UNKNOWN                              (0u)
#define ECUM_RUNSTATUS_REQUESTED                            (1u)
#define ECUM_RUNSTATUS_RELEASED                             (2u)

typedef uint8 EcuM_RunStatusType;
typedef EcuM_ModeType EcuM_ResetType;

#endif /* ECUM_GENERATEDTYPES_H */

