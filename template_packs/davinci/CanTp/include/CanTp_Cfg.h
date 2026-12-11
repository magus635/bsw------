[!SELECT "as:modconf('CanTp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTp_Cfg.h
 *            Module: CanTp
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with GeneratorMsr .jar)
 *********************************************************************************************************************/

#if !defined (CANTP_CFG_H)
# define CANTP_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "ComStack_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define CANTP_CFG_MAJOR_VERSION                    (7u)
# define CANTP_CFG_MINOR_VERSION                    (0u)

# define CANTP_CHANGE_PARAMETER_API                    [!IF "node:exists(CanTpGeneral/CanTpChangeParameterApi)"!][!IF "CanTpGeneral/CanTpChangeParameterApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_DEV_ERROR_DETECT                        [!IF "(not(node:exists(CanTpGeneral/CanTpDevErrorDetect)) or (CanTpGeneral/CanTpDevErrorDetect = 'true')) or (not(node:exists(CanTpGeneral/CanTpSafeBswChecks)) or (CanTpGeneral/CanTpSafeBswChecks = 'true'))"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_DEV_ERROR_REPORT                        [!IF "not(node:exists(CanTpGeneral/CanTpDevErrorDetect)) or (CanTpGeneral/CanTpDevErrorDetect = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_NUM_OF_CHANNELS                         ([!"num:i(count(CanTpConfig/CanTpChannel/*))"!]u)
# define CANTP_PADDING_BYTE                            [!IF "node:exists(CanTpGeneral/CanTpPaddingByte)"!](([!"CanTpGeneral/CanTpPaddingByte"!]u))[!ELSE!](204u)[!ENDIF!]
# define CANTP_READ_PARAMETER_API                      [!IF "node:exists(CanTpGeneral/CanTpReadParameterApi)"!][!IF "CanTpGeneral/CanTpReadParameterApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_VERSION_INFO_API                        [!IF "node:exists(CanTpGeneral/CanTpVersionInfoApi)"!][!IF "CanTpGeneral/CanTpVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_SUPPORT_MULTI_PARTITION                 [!IF "node:exists(CanTpGeneral/CanTpSupportMultiPartition)"!][!IF "CanTpGeneral/CanTpSupportMultiPartition = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_PADDING_ACTIVE                          [!IF "node:exists(CanTpGeneral/CanTpPaddingActive)"!][!IF "CanTpGeneral/CanTpPaddingActive = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_HAVE_PADDING_BYTE                       [!IF "node:exists(CanTpGeneral/CanTpHavePaddingByte)"!][!IF "CanTpGeneral/CanTpHavePaddingByte = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_DYNAMIC_CHANNEL_ASSIGNMENT              [!IF "node:exists(CanTpGeneral/CanTpDynamicChannelAssignment)"!][!IF "CanTpGeneral/CanTpDynamicChannelAssignment = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_SPLIT_MAIN_FUNCTION              [!IF "node:exists(CanTpGeneral/CanTpEnableSplitMainFunction)"!][!IF "CanTpGeneral/CanTpEnableSplitMainFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_OPTIMIZE_SINGLE_RX_BUFFER               [!IF "node:exists(CanTpGeneral/CanTpOptimizeSingleRxBuffer)"!][!IF "CanTpGeneral/CanTpOptimizeSingleRxBuffer = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_SUPPORT_STANDARD_ADDRESSING             [!IF "node:exists(CanTpGeneral/CanTpSupportStandardAddressing)"!][!IF "CanTpGeneral/CanTpSupportStandardAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORT_EXTENDED_ADDRESSING             [!IF "node:exists(CanTpGeneral/CanTpSupportExtendedAddressing)"!][!IF "CanTpGeneral/CanTpSupportExtendedAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORT_MIXED11_ADDRESSING              [!IF "node:exists(CanTpGeneral/CanTpSupportMixed11Addressing)"!][!IF "CanTpGeneral/CanTpSupportMixed11Addressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORT_MIXED29_ADDRESSING              [!IF "node:exists(CanTpGeneral/CanTpSupportMixed29Addressing)"!][!IF "CanTpGeneral/CanTpSupportMixed29Addressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORT_NORMAL_FIXED_ADDRESSING         [!IF "node:exists(CanTpGeneral/CanTpSupportNormalFixedAddressing)"!][!IF "CanTpGeneral/CanTpSupportNormalFixedAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORT_CUSTOM_ADDRESSING               [!IF "node:exists(CanTpGeneral/CanTpSupportCustomAddressing)"!][!IF "CanTpGeneral/CanTpSupportCustomAddressing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ONLY_NOTIFY_INFORMED_APPL               [!IF "node:exists(CanTpGeneral/CanTpOnlyNotifyInformedAppl)"!][!IF "CanTpGeneral/CanTpOnlyNotifyInformedAppl = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_RC                                      [!IF "node:exists(CanTpGeneral/CanTpRc)"!][!IF "CanTpGeneral/CanTpRc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_TC                                      [!IF "node:exists(CanTpGeneral/CanTpTc)"!][!IF "CanTpGeneral/CanTpTc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_SYNCHRONOUS_TRANSMIT             [!IF "node:exists(CanTpGeneral/CanTpEnableSynchronousTransmit)"!][!IF "CanTpGeneral/CanTpEnableSynchronousTransmit = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_CONSTANT_BS                      [!IF "node:exists(CanTpGeneral/CanTpEnableConstantBS)"!][!IF "CanTpGeneral/CanTpEnableConstantBS = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_USE_ONLY_FIRST_FC                       [!IF "node:exists(CanTpGeneral/CanTpUseOnlyFirstFc)"!][!IF "CanTpGeneral/CanTpUseOnlyFirstFc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_TRANSMIT_QUEUE                   [!IF "node:exists(CanTpGeneral/CanTpEnableTransmitQueue)"!][!IF "CanTpGeneral/CanTpEnableTransmitQueue = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_SUPPORT_LONG_FIRST_FRAMES               [!IF "node:exists(CanTpGeneral/CanTpSupportLongFirstFrames)"!][!IF "CanTpGeneral/CanTpSupportLongFirstFrames = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_FLEXIBLE_DATA_RATE_SUPPORT              [!IF "node:exists(CanTpGeneral/CanTpFlexibleDataRateSupport)"!][!IF "CanTpGeneral/CanTpFlexibleDataRateSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_REJECT_FC_WITH_RESERVED_ST_MIN          [!IF "node:exists(CanTpGeneral/CanTpRejectFcWithReservedStMin)"!][!IF "CanTpGeneral/CanTpRejectFcWithReservedStMin = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_DCM_REQUEST_DETECT               [!IF "node:exists(CanTpGeneral/CanTpEnableDcmRequestDetect)"!][!IF "CanTpGeneral/CanTpEnableDcmRequestDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_SAFE_BSW_CHECKS                         [!IF "node:exists(CanTpGeneral/CanTpSafeBswChecks)"!][!IF "CanTpGeneral/CanTpSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define CANTP_SUPPORTED_LOWER_LAYERS                  [!IF "node:exists(CanTpGeneral/CanTpSupportedLowerLayers)"!][!"CanTpGeneral/CanTpSupportedLowerLayers"!][!ELSE!]CANTP_LOWER_LAYER_CANIF[!ENDIF!]
# define CANTP_GENERIC_CONNECTION_SUPPORT              [!IF "node:exists(CanTpGeneral/CanTpGenericConnectionSupport)"!][!IF "CanTpGeneral/CanTpGenericConnectionSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_DYN_ID_SUPPORT                          [!IF "node:exists(CanTpGeneral/CanTpDynIdSupport)"!][!IF "CanTpGeneral/CanTpDynIdSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define CANTP_ENABLE_NON_STRICT_LENGTH_CHECK          [!IF "node:exists(CanTpGeneral/CanTpEnableNonStrictLengthCheck)"!][!IF "CanTpGeneral/CanTpEnableNonStrictLengthCheck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]

#endif /* CANTP_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: CanTp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
