[!SELECT "as:modconf('VTTEep')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTEep_Cfg.h
 *            Module: VTTEep
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTEEP_CFG_H)
# define VTTEEP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTEEP_CFG_MAJOR_VERSION                    (2u)
# define VTTEEP_CFG_MINOR_VERSION                    (6u)

# define VTTEEP_EEP_DEV_ERROR_DETECT                      [!IF "node:exists(EepGeneral/EepDevErrorDetect)"!][!IF "EepGeneral/EepDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTEEP_EEP_DRIVER_INDEX                          [!IF "node:exists(EepGeneral/EepDriverIndex)"!](([!"EepGeneral/EepDriverIndex"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTEEP_EEP_USE_INTERRUPTS                        [!IF "node:exists(EepGeneral/EepUseInterrupts)"!][!IF "EepGeneral/EepUseInterrupts = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTEEP_EEP_VERSION_INFO_API                      [!IF "node:exists(EepGeneral/EepVersionInfoApi)"!][!IF "EepGeneral/EepVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTEEP_EEP_WRITE_CYCLE_REDUCTION                 [!IF "node:exists(EepGeneral/EepWriteCycleReduction)"!][!IF "EepGeneral/EepWriteCycleReduction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTEEP_EEP_SAFE_BSW_CHECKS                       [!IF "node:exists(EepGeneral/EepSafeBswChecks)"!][!IF "EepGeneral/EepSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTEEP_EEP_BASE_ADDRESS                          [!IF "node:exists(EepInitConfiguration/EepBaseAddress)"!](([!"EepInitConfiguration/EepBaseAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTEEP_EEP_DEFAULT_MODE                          [!IF "node:exists(EepInitConfiguration/EepDefaultMode)"!][!"EepInitConfiguration/EepDefaultMode"!][!ELSE!]MEMIF_MODE_SLOW[!ENDIF!]
# define VTTEEP_EEP_FAST_READ_BLOCK_SIZE                  [!IF "node:exists(EepInitConfiguration/EepFastReadBlockSize)"!](([!"EepInitConfiguration/EepFastReadBlockSize"!]u))[!ELSE!](256u)[!ENDIF!]
# define VTTEEP_EEP_FAST_WRITE_BLOCK_SIZE                 [!IF "node:exists(EepInitConfiguration/EepFastWriteBlockSize)"!](([!"EepInitConfiguration/EepFastWriteBlockSize"!]u))[!ELSE!](256u)[!ENDIF!]
# define VTTEEP_EEP_JOB_CALL_CYCLE                        [!IF "node:exists(EepInitConfiguration/EepJobCallCycle)"!](([!"EepInitConfiguration/EepJobCallCycle"!]))[!ELSE!](0.01)[!ENDIF!]
# define VTTEEP_EEP_NORMAL_READ_BLOCK_SIZE                [!IF "node:exists(EepInitConfiguration/EepNormalReadBlockSize)"!](([!"EepInitConfiguration/EepNormalReadBlockSize"!]u))[!ELSE!](32u)[!ENDIF!]
# define VTTEEP_EEP_NORMAL_WRITE_BLOCK_SIZE               [!IF "node:exists(EepInitConfiguration/EepNormalWriteBlockSize)"!](([!"EepInitConfiguration/EepNormalWriteBlockSize"!]u))[!ELSE!](32u)[!ENDIF!]
# define VTTEEP_EEP_SIZE                                  [!IF "node:exists(EepInitConfiguration/EepSize)"!](([!"EepInitConfiguration/EepSize"!]u))[!ELSE!](4096u)[!ENDIF!]
# define VTTEEP_EEP_ALLOWED_WRITE_CYCLES                  [!IF "node:exists(EepPublishedInformation/EepAllowedWriteCycles)"!](([!"EepPublishedInformation/EepAllowedWriteCycles"!]u))[!ELSE!](50000u)[!ENDIF!]
# define VTTEEP_EEP_ERASE_TIME                            [!IF "node:exists(EepPublishedInformation/EepEraseTime)"!](([!"EepPublishedInformation/EepEraseTime"!]))[!ELSE!](20000.0)[!ENDIF!]
# define VTTEEP_EEP_ERASE_UNIT_SIZE                       [!IF "node:exists(EepPublishedInformation/EepEraseUnitSize)"!](([!"EepPublishedInformation/EepEraseUnitSize"!]u))[!ELSE!](4u)[!ENDIF!]
# define VTTEEP_EEP_ERASE_VALUE                           [!IF "node:exists(EepPublishedInformation/EepEraseValue)"!](([!"EepPublishedInformation/EepEraseValue"!]u))[!ELSE!](255u)[!ENDIF!]
# define VTTEEP_EEP_MINIMUM_ADDRESS_TYPE                  [!IF "node:exists(EepPublishedInformation/EepMinimumAddressType)"!](([!"EepPublishedInformation/EepMinimumAddressType"!]u))[!ELSE!](2u)[!ENDIF!]
# define VTTEEP_EEP_MINIMUM_LENGTH_TYPE                   [!IF "node:exists(EepPublishedInformation/EepMinimumLengthType)"!](([!"EepPublishedInformation/EepMinimumLengthType"!]u))[!ELSE!](2u)[!ENDIF!]
# define VTTEEP_EEP_READ_UNIT_SIZE                        [!IF "node:exists(EepPublishedInformation/EepReadUnitSize)"!](([!"EepPublishedInformation/EepReadUnitSize"!]u))[!ELSE!](1u)[!ENDIF!]
# define VTTEEP_EEP_SPECIFIED_ERASE_CYCLES                [!IF "node:exists(EepPublishedInformation/EepSpecifiedEraseCycles)"!](([!"EepPublishedInformation/EepSpecifiedEraseCycles"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTEEP_EEP_TOTAL_SIZE                            [!IF "node:exists(EepPublishedInformation/EepTotalSize)"!](([!"EepPublishedInformation/EepTotalSize"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTEEP_EEP_WRITE_TIME                            [!IF "node:exists(EepPublishedInformation/EepWriteTime)"!](([!"EepPublishedInformation/EepWriteTime"!]))[!ELSE!](0.0)[!ENDIF!]
# define VTTEEP_EEP_WRITE_UNIT_SIZE                       [!IF "node:exists(EepPublishedInformation/EepWriteUnitSize)"!](([!"EepPublishedInformation/EepWriteUnitSize"!]u))[!ELSE!](4u)[!ENDIF!]

#endif /* VTTEEP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTEep_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
