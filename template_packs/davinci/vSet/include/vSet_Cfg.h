[!SELECT "as:modconf('vSet')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vSet_Cfg.h
 *            Module: vSet
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VSET_CFG_H)
# define VSET_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VSET_CFG_MAJOR_VERSION                    (1u)
# define VSET_CFG_MINOR_VERSION                    (0u)

# define VSET_DUMMY_STATEMENT_KIND                        [!IF "node:exists(vSetGeneral/vSetDummyStatementKind)"!][!"vSetGeneral/vSetDummyStatementKind"!][!ELSE!]None[!ENDIF!]
# define VSET_BYTE_ORDER                                  [!IF "node:exists(vSetPlatform/vSetByteOrder)"!][!"vSetPlatform/vSetByteOrder"!][!ELSE!]BIG_ENDIAN[!ENDIF!]
# define VSET_BIT_ORDER                                   [!IF "node:exists(vSetPlatform/vSetBitOrder)"!][!"vSetPlatform/vSetBitOrder"!][!ELSE!]LSB_to_MSB[!ENDIF!]
# define VSET_CPU_TYPE                                    [!IF "node:exists(vSetPlatform/vSetCPUType)"!][!"vSetPlatform/vSetCPUType"!][!ELSE!]CPU8Bit[!ENDIF!]
# define VSET_SIZE_OF_ENUM                                [!IF "node:exists(vSetPlatform/vSetSizeOfEnum)"!][!"vSetPlatform/vSetSizeOfEnum"!][!ELSE!]Size8Bit[!ENDIF!]
# define VSET_SIZE_OF_INT                                 [!IF "node:exists(vSetPlatform/vSetSizeOfInt)"!][!"vSetPlatform/vSetSizeOfInt"!][!ELSE!]Size16Bit[!ENDIF!]
# define VSET_SIZE_OF_ROM_POINTER                         [!IF "node:exists(vSetPlatform/vSetSizeOfROMPointer)"!][!"vSetPlatform/vSetSizeOfROMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VSET_SIZE_OF_RAM_POINTER                         [!IF "node:exists(vSetPlatform/vSetSizeOfRAMPointer)"!][!"vSetPlatform/vSetSizeOfRAMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VSET_PB_CALIBRATION_VIRTUAL_START_ADDRESS        [!IF "node:exists(vSetCalibration/vSetPBCalibrationVirtualStartAddress)"!](([!"vSetCalibration/vSetPBCalibrationVirtualStartAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VSET_NUM_OF_INIT_FUNCTION                        ([!"num:i(count(vSetBswInitialization/vSetInitFunction/*))"!]u)

#endif /* VSET_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vSet_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
