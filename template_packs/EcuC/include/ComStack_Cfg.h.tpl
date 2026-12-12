[!AUTOSPACING!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *  File:      ComStack_Cfg.h
 *  Module:    EcuC
 *  Generator: AUTOSAR BSW Configurator (EcuC template pack, rule-recovered from EcuC_AsrEcuC 9.00.00)
 *********************************************************************************************************************/

#if !defined (COMSTACK_CFG_H)
#define COMSTACK_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL FUNCTION MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/
[!IF "count(as:modconf('EcuC')/EcucPduCollection/*) > 0"!][!//
[!IF "node:value(as:modconf('EcuC')/EcucPduCollection/PduIdTypeEnum) = 'UINT16'"!][!//
typedef uint16 PduIdType;   /**< /ActiveEcuC/EcuC/EcucPduCollection[0:PduIdTypeEnum] */
[!ELSEIF "node:value(as:modconf('EcuC')/EcucPduCollection/PduIdTypeEnum) = 'UINT8'"!][!//
typedef uint8 PduIdType;   /**< /ActiveEcuC/EcuC/EcucPduCollection[0:PduIdTypeEnum] */
[!ELSE!][!//
[!ERROR!]EcucPduCollection/PduIdTypeEnum must be UINT8 or UINT16, got [!AUTOSPACING!][!"node:value(as:modconf('EcuC')/EcucPduCollection/PduIdTypeEnum)"!][!ENDERROR!][!//
[!ENDIF!][!//
[!IF "node:value(as:modconf('EcuC')/EcucPduCollection/PduLengthTypeEnum) = 'UINT32'"!][!//
typedef uint32 PduLengthType;   /**< /ActiveEcuC/EcuC/EcucPduCollection[0:PduLengthTypeEnum] */
[!ELSEIF "node:value(as:modconf('EcuC')/EcucPduCollection/PduLengthTypeEnum) = 'UINT16'"!][!//
typedef uint16 PduLengthType;   /**< /ActiveEcuC/EcuC/EcucPduCollection[0:PduLengthTypeEnum] */
[!ELSEIF "node:value(as:modconf('EcuC')/EcucPduCollection/PduLengthTypeEnum) = 'UINT8'"!][!//
typedef uint8 PduLengthType;   /**< /ActiveEcuC/EcuC/EcucPduCollection[0:PduLengthTypeEnum] */
[!ELSE!][!//
[!ERROR!]EcucPduCollection/PduLengthTypeEnum must be UINT8, UINT16 or UINT32, got [!AUTOSPACING!][!"node:value(as:modconf('EcuC')/EcucPduCollection/PduLengthTypeEnum)"!][!ENDERROR!][!//
[!ENDIF!][!//
[!ENDIF!][!//

/**********************************************************************************************************************
 *  GLOBAL DATA PROTOTYPES
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/

#endif  /* COMSTACK_CFG_H */
