/* AUTOSAR BSW Configurator generated EcuC configuration. */

#if !defined (COMSTACK_CFG_H)
#define COMSTACK_CFG_H

[!SELECT "as:modconf('EcuC')[1]"!][!//
[!IF "count(EcucPduCollection/*) > 0"!][!//
[!VAR "PduIdEnum" = "EcucPduCollection/PduIdTypeEnum"!][!//
[!VAR "PduLengthEnum" = "EcucPduCollection/PduLengthTypeEnum"!][!//
[!IF "not($PduIdEnum = 'UINT8' or $PduIdEnum = 'UINT16')"!][!//
[!ERROR!]EcucPduCollection/PduIdTypeEnum must be UINT8 or UINT16. The configured value is "[!"$PduIdEnum"!]".[!ENDERROR!][!//
[!ENDIF!][!//
[!IF "not($PduLengthEnum = 'UINT8' or $PduLengthEnum = 'UINT16' or $PduLengthEnum = 'UINT32')"!][!//
[!ERROR!]EcucPduCollection/PduLengthTypeEnum must be UINT8, UINT16 or UINT32. The configured value is "[!"$PduLengthEnum"!]".[!ENDERROR!][!//
[!ENDIF!][!//
typedef [!"text:tolower($PduIdEnum)"!] PduIdType;   /**< EcucPduCollection/PduIdTypeEnum */

typedef [!"text:tolower($PduLengthEnum)"!] PduLengthType;   /**< EcucPduCollection/PduLengthTypeEnum */

[!ENDIF!][!//
[!ENDSELECT!][!//
#endif  /* COMSTACK_CFG_H */
