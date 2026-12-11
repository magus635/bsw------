[!SELECT "as:modconf('VTTvSet')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTvSet_Cfg.h
 *            Module: VTTvSet
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTVSET_CFG_H)
# define VTTVSET_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTVSET_CFG_MAJOR_VERSION                    (1u)
# define VTTVSET_CFG_MINOR_VERSION                    (0u)

# define VTTVSET_V_SET_DUMMY_STATEMENT_KIND               [!IF "node:exists(vSetGeneral/vSetDummyStatementKind)"!][!"vSetGeneral/vSetDummyStatementKind"!][!ELSE!]None[!ENDIF!]
# define VTTVSET_V_SET_BYTE_ORDER                         [!IF "node:exists(vSetPlatform/vSetByteOrder)"!][!"vSetPlatform/vSetByteOrder"!][!ELSE!]BIG_ENDIAN[!ENDIF!]
# define VTTVSET_V_SET_BIT_ORDER                          [!IF "node:exists(vSetPlatform/vSetBitOrder)"!][!"vSetPlatform/vSetBitOrder"!][!ELSE!]LSB_to_MSB[!ENDIF!]
# define VTTVSET_V_SET_CPU_TYPE                           [!IF "node:exists(vSetPlatform/vSetCPUType)"!][!"vSetPlatform/vSetCPUType"!][!ELSE!]CPU8Bit[!ENDIF!]
# define VTTVSET_V_SET_SIZE_OF_ENUM                       [!IF "node:exists(vSetPlatform/vSetSizeOfEnum)"!][!"vSetPlatform/vSetSizeOfEnum"!][!ELSE!]Size8Bit[!ENDIF!]
# define VTTVSET_V_SET_SIZE_OF_INT                        [!IF "node:exists(vSetPlatform/vSetSizeOfInt)"!][!"vSetPlatform/vSetSizeOfInt"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTVSET_V_SET_SIZE_OF_ROM_POINTER                [!IF "node:exists(vSetPlatform/vSetSizeOfROMPointer)"!][!"vSetPlatform/vSetSizeOfROMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTVSET_V_SET_SIZE_OF_RAM_POINTER                [!IF "node:exists(vSetPlatform/vSetSizeOfRAMPointer)"!][!"vSetPlatform/vSetSizeOfRAMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTVSET_V_SET_PB_CALIBRATION_VIRTUAL_START_ADDRESS [!IF "node:exists(vSetCalibration/vSetPBCalibrationVirtualStartAddress)"!](([!"vSetCalibration/vSetPBCalibrationVirtualStartAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTVSET_NUM_OF_V_SET_INIT_FUNCTION               ([!"num:i(count(vSetBswInitialization/vSetInitFunction/*))"!]u)

#endif /* VTTVSET_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTvSet_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
