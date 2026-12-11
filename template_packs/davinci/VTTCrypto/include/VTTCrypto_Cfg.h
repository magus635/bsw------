[!SELECT "as:modconf('VTTCrypto')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTCrypto_Cfg.h
 *            Module: VTTCrypto
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTCRYPTO_CFG_H)
# define VTTCRYPTO_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTCRYPTO_CFG_MAJOR_VERSION                    (1u)
# define VTTCRYPTO_CFG_MINOR_VERSION                    (0u)

# define VTTCRYPTO_CRYPTO_VERSION_INFO_API                [!IF "node:exists(CryptoGeneral/CryptoVersionInfoApi)"!][!IF "CryptoGeneral/CryptoVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTCRYPTO_CRYPTO_MAIN_FUNCTION_PERIOD            [!IF "node:exists(CryptoGeneral/CryptoMainFunctionPeriod)"!](([!"CryptoGeneral/CryptoMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define VTTCRYPTO_CRYPTO_SUPPORT_SHE_KEY_UPDATE          [!IF "node:exists(CryptoGeneral/CryptoSupportSheKeyUpdate)"!][!IF "CryptoGeneral/CryptoSupportSheKeyUpdate = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTCRYPTO_CRYPTO_DEV_ERROR_DETECT                [!IF "node:exists(CryptoGeneral/CryptoDevErrorDetect)"!][!IF "CryptoGeneral/CryptoDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTCRYPTO_CRYPTO_SAFE_BSW_CHECKS                 [!IF "node:exists(CryptoGeneral/CryptoSafeBswChecks)"!][!IF "CryptoGeneral/CryptoSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTCRYPTO_CRYPTO_USE_V_STD_LIB                   [!IF "node:exists(CryptoGeneral/CryptoUseVStdLib)"!][!IF "CryptoGeneral/CryptoUseVStdLib = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTCRYPTO_CRYPTO_KEY_EXCHANGE_ALGORITHM          [!IF "node:exists(CryptoGeneral/CryptoKeyExchangePrimitves/CryptoKeyExchangeAlgorithm)"!][!"CryptoGeneral/CryptoKeyExchangePrimitves/CryptoKeyExchangeAlgorithm"!][!ELSE!]CRYPTO_KEY_EXCHANGE_ALGORITHM_X25519[!ENDIF!]
# define VTTCRYPTO_CRYPTO_KEY_DERIVE_ALGORITHM            [!IF "node:exists(CryptoGeneral/CryptoKeyDerivePrimitives/CryptoKeyDeriveAlgorithm)"!][!"CryptoGeneral/CryptoKeyDerivePrimitives/CryptoKeyDeriveAlgorithm"!][!ELSE!]CRYPTO_KDF_ALGO_SYM_NIST_800_108_CNT_MODE_SHA256[!ENDIF!]
# define VTTCRYPTO_NUM_OF_CRYPTO_DRIVER_OBJECT            ([!"num:i(count(CryptoDriverObjects/CryptoDriverObject/*))"!]u)
# define VTTCRYPTO_NUM_OF_CRYPTO_KEY_ELEMENT              ([!"num:i(count(CryptoKeyElements/CryptoKeyElement/*))"!]u)
# define VTTCRYPTO_NUM_OF_CRYPTO_KEY_TYPE                 ([!"num:i(count(CryptoKeyTypes/CryptoKeyType/*))"!]u)
# define VTTCRYPTO_NUM_OF_CRYPTO_KEY                      ([!"num:i(count(CryptoKeys/CryptoKey/*))"!]u)
# define VTTCRYPTO_NUM_OF_CRYPTO_PRIMITIVE                ([!"num:i(count(CryptoPrimitives/CryptoPrimitive/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(CryptoDriverObjects/CryptoDriverObject)"!][!//
[!LOOP "CryptoDriverObjects/CryptoDriverObject/*"!][!//
[!IF "node:exists(CryptoDriverObjectId)"!][!//
# define VTTCryptoConf_CryptoDriverObject_[!"@name"!] ([!"CryptoDriverObjectId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CryptoKeyElements/CryptoKeyElement)"!][!//
[!LOOP "CryptoKeyElements/CryptoKeyElement/*"!][!//
[!IF "node:exists(CryptoKeyElementId)"!][!//
# define VTTCryptoConf_CryptoKeyElement_[!"@name"!] ([!"CryptoKeyElementId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(CryptoKeys/CryptoKey)"!][!//
[!LOOP "CryptoKeys/CryptoKey/*"!][!//
[!IF "node:exists(CryptoKeyId)"!][!//
# define VTTCryptoConf_CryptoKey_[!"@name"!] ([!"CryptoKeyId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTCRYPTO_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTCrypto_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
