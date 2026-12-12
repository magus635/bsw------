[!SELECT "as:modconf('VTTEcuC')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTEcuC_Cfg.h
 *            Module: VTTEcuC
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTECUC_CFG_H)
# define VTTECUC_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTECUC_CFG_MAJOR_VERSION                    (7u)
# define VTTECUC_CFG_MINOR_VERSION                    (0u)

# define VTTECUC_PDU_ID_TYPE_ENUM                         [!IF "node:exists(EcucPduCollection/PduIdTypeEnum)"!][!"EcucPduCollection/PduIdTypeEnum"!][!ELSE!]UINT8[!ENDIF!]
# define VTTECUC_PDU_LENGTH_TYPE_ENUM                     [!IF "node:exists(EcucPduCollection/PduLengthTypeEnum)"!][!"EcucPduCollection/PduLengthTypeEnum"!][!ELSE!]UINT8[!ENDIF!]
# define VTTECUC_CPU_TYPE                                 [!IF "node:exists(EcucGeneral/CPUType)"!][!"EcucGeneral/CPUType"!][!ELSE!]CPU8Bit[!ENDIF!]
# define VTTECUC_BYTE_ORDER                               [!IF "node:exists(EcucGeneral/ByteOrder)"!][!"EcucGeneral/ByteOrder"!][!ELSE!]BIG_ENDIAN[!ENDIF!]
# define VTTECUC_BIT_ORDER                                [!IF "node:exists(EcucGeneral/BitOrder)"!][!"EcucGeneral/BitOrder"!][!ELSE!]LSB_to_MSB[!ENDIF!]
# define VTTECUC_ATOMIC_BIT_ACCESS_IN_BITFIELD            [!IF "node:exists(EcucGeneral/AtomicBitAccessInBitfield)"!][!IF "EcucGeneral/AtomicBitAccessInBitfield = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTECUC_ATOMIC_VARIABLE_ACCESS                   [!IF "node:exists(EcucGeneral/AtomicVariableAccess)"!][!"EcucGeneral/AtomicVariableAccess"!][!ELSE!]Atomic8BitAccess[!ENDIF!]
# define VTTECUC_SIZE_OF_ENUM                             [!IF "node:exists(EcucGeneral/SizeOfEnum)"!][!"EcucGeneral/SizeOfEnum"!][!ELSE!]Size8Bit[!ENDIF!]
# define VTTECUC_SIZE_OF_INT                              [!IF "node:exists(EcucGeneral/SizeOfInt)"!][!"EcucGeneral/SizeOfInt"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTECUC_SIZE_OF_ROM_POINTER                      [!IF "node:exists(EcucGeneral/SizeOfROMPointer)"!][!"EcucGeneral/SizeOfROMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTECUC_SIZE_OF_RAM_POINTER                      [!IF "node:exists(EcucGeneral/SizeOfRAMPointer)"!][!"EcucGeneral/SizeOfRAMPointer"!][!ELSE!]Size16Bit[!ENDIF!]
# define VTTECUC_BIT_FIELD_DATA_TYPE                      [!IF "node:exists(EcucGeneral/BitFieldDataType)"!][!"EcucGeneral/BitFieldDataType"!][!ELSE!]INT[!ENDIF!]
# define VTTECUC_STRUCT_ALIGNMENT                         [!IF "node:exists(EcucGeneral/StructAlignment)"!][!"EcucGeneral/StructAlignment"!][!ELSE!]Auto[!ENDIF!]
# define VTTECUC_ARRAY_ALIGNMENT                          [!IF "node:exists(EcucGeneral/ArrayAlignment)"!][!"EcucGeneral/ArrayAlignment"!][!ELSE!]Auto[!ENDIF!]
# define VTTECUC_STRUCT_IN_ARRAY_ALIGNMENT                [!IF "node:exists(EcucGeneral/StructInArrayAlignment)"!][!"EcucGeneral/StructInArrayAlignment"!][!ELSE!]Auto[!ENDIF!]
# define VTTECUC_DUMMY_FUNCTION                           [!IF "node:exists(EcucGeneral/DummyFunction)"!][!IF "EcucGeneral/DummyFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTECUC_DUMMY_STATEMENT                          [!IF "node:exists(EcucGeneral/DummyStatement)"!][!IF "EcucGeneral/DummyStatement = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTECUC_DUMMY_STATEMENT_KIND                     [!IF "node:exists(EcucGeneral/DummyStatementKind)"!][!"EcucGeneral/DummyStatementKind"!][!ELSE!]None[!ENDIF!]
# define VTTECUC_CONDITIONAL_GENERATING                   [!IF "node:exists(EcucGeneral/ConditionalGenerating)"!][!IF "EcucGeneral/ConditionalGenerating = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTECUC_ECUC_BSW_IMPLEMENTATION_CODE_TYPE        [!IF "node:exists(EcucGeneral/EcucBswImplementationCodeType)"!][!"EcucGeneral/EcucBswImplementationCodeType"!][!ELSE!]EcuCSourceCode[!ENDIF!]
# define VTTECUC_ECU_C_USE_STD_RETURN_TYPE_FOR_RTE        [!IF "node:exists(EcucGeneral/EcuCUseStdReturnTypeForRte)"!][!IF "EcucGeneral/EcuCUseStdReturnTypeForRte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTECUC_ALIGNMENT_FILL_PATTERN                   [!IF "node:exists(EcucGeneral/PostbuildLoadable/AlignmentFillPattern)"!](([!"EcucGeneral/PostbuildLoadable/AlignmentFillPattern"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTECUC_PBROM_START_ADDRESS                      [!IF "node:exists(EcucGeneral/PostbuildLoadable/PBROMStartAddress)"!](([!"EcucGeneral/PostbuildLoadable/PBROMStartAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTECUC_PBRAM_START_ADDRESS                      [!IF "node:exists(EcucGeneral/PostbuildLoadable/PBRAMStartAddress)"!](([!"EcucGeneral/PostbuildLoadable/PBRAMStartAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTECUC_PBROM_END_ADDRESS                        [!IF "node:exists(EcucGeneral/PostbuildLoadable/PBROMEndAddress)"!](([!"EcucGeneral/PostbuildLoadable/PBROMEndAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTECUC_PBRAM_END_ADDRESS                        [!IF "node:exists(EcucGeneral/PostbuildLoadable/PBRAMEndAddress)"!](([!"EcucGeneral/PostbuildLoadable/PBRAMEndAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTECUC_NUM_OF_META_DATA_TYPE                    ([!"num:i(count(EcucConfigSet/EcucPduCollection/MetaDataType/*))"!]u)
# define VTTECUC_NUM_OF_ECUC_CORE_DEFINITION              ([!"num:i(count(EcucHardware/EcucCoreDefinition/*))"!]u)
# define VTTECUC_NUM_OF_ECUC_PARTITION                    ([!"num:i(count(EcucPartitionCollection/EcucPartition/*))"!]u)
# define VTTECUC_NUM_OF_PDU                               ([!"num:i(count(EcucPduCollection/Pdu/*))"!]u)
# define VTTECUC_NUM_OF_INDIVIDUAL_POST_BUILD_LOADABLE_MODULE ([!"num:i(count(EcucGeneral/PostbuildLoadable/IndividualPostBuildLoadableModule/*))"!]u)
# define VTTECUC_NUM_OF_GLOBAL_INITIALIZATION_STRUCTURE   ([!"num:i(count(EcucGeneral/PostbuildLoadable/GlobalInitializationStructure/*))"!]u)
# define VTTECUC_NUM_OF_INIT_FUNCTION                     ([!"num:i(count(EcucGeneral/BswInitialization/InitFunction/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(EcucHardware/EcucCoreDefinition)"!][!//
[!LOOP "EcucHardware/EcucCoreDefinition/*"!][!//
[!IF "node:exists(EcucCoreId)"!][!//
# define VTTEcuCConf_EcucCoreDefinition_[!"@name"!] ([!"EcucCoreId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTECUC_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTEcuC_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
