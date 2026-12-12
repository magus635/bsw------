[!SELECT "as:modconf('Xcp')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Xcp_Cfg.h
 *            Module: Xcp
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (__XCP_CFG_H__)
# define __XCP_CFG_H__

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define XCP_CFG_MAJOR_VERSION                    (7u)
# define XCP_CFG_MINOR_VERSION                    (0u)

# define XCP_CUSTOM_CRC                                   [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpCRC/XcpCustomCRC)"!][!IF "XcpCmdConfig/XcpStandard/XcpCRC/XcpCustomCRC = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_BLOCK_DOWNLOAD                               [!IF "node:exists(XcpCmdConfig/XcpCalibration/XcpBlockDownload)"!][!IF "XcpCmdConfig/XcpCalibration/XcpBlockDownload = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_DAQ_COMPLEMENTARY_CHANNEL                    STD_OFF
# define XCP_MAX_ODT_STIM                                 (0u)
# define XCP_DAQ_TIMESTAMP_FIXED                          STD_OFF
# define XCP_MAX_SECTOR                                   (0u)
# define XCP_READCCCONFIG                                 STD_OFF
# define XCP_ADDR_EXT_READCCCONFIG                        (0u)
# define XCP_DEV_ERROR_DETECT                             [!IF "node:exists(XcpGeneral/XcpDevErrorDetect)"!][!IF "XcpGeneral/XcpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define XCP_DEV_ERROR_REPORT                             [!IF "node:exists(XcpGeneral/XcpDevErrorDetect)"!][!IF "XcpGeneral/XcpDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define XCP_BOOTLOADER_DOWNLOAD                          [!IF "node:exists(XcpGeneral/XcpBootloaderDownload)"!][!IF "XcpGeneral/XcpBootloaderDownload = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_VERSION_INFO_API                             [!IF "node:exists(XcpGeneral/XcpVersionInfoApi)"!][!IF "XcpGeneral/XcpVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_BLOCK_UPLOAD                                 [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpBlockUpload)"!][!IF "XcpCmdConfig/XcpStandard/XcpBlockUpload = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SEED_KEY                                     [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpSeedKey)"!][!IF "XcpCmdConfig/XcpStandard/XcpSeedKey = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_GET_ID_GENERIC                               [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpGetIdGeneric)"!][!IF "XcpCmdConfig/XcpStandard/XcpGetIdGeneric = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_AUTOSAR_CRC_MODULE                           STD_OFF
# define XCP_MODIFY_BITS                                  [!IF "node:exists(XcpCmdConfig/XcpCalibration/XcpModifyBits)"!][!IF "XcpCmdConfig/XcpCalibration/XcpModifyBits = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SHORT_DOWNLOAD                               [!IF "node:exists(XcpCmdConfig/XcpCalibration/XcpShortDownload)"!][!IF "XcpCmdConfig/XcpCalibration/XcpShortDownload = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_BLOCK_DOWNLOAD_MIN_ST                        (0u)
# define XCP_STIM                                         STD_OFF
# define XCP_DAQ_PRESCALER                                STD_OFF
# define XCP_DAQ_OVERRUN_INDICATION                       STD_OFF
# define XCP_WRITE_DAQ_MULTIPLE                           [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpWriteDAQMultiple)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpWriteDAQMultiple = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_DAQ_RESUME                                   STD_OFF
# define XCP_DAQ_PROCESSOR_INFO                           STD_OFF
# define XCP_DAQ_RESOLUTION_INFO                          STD_OFF
# define XCP_MAX_DAQ                                      (0u)
# define XCP_MAX_ODT_DAQ                                  (0u)
# define XCP_MAX_ODT_ENTRIES                              [!IF "node:exists(XcpConfig/XcpDaqList/XcpMaxOdtEntries)"!](([!"XcpConfig/XcpDaqList/XcpMaxOdtEntries"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_DAQ_EVENT_INFO                               STD_OFF
# define XCP_MAX_EVENT                                    (0u)
# define XCP_DAQ_TIMESTAMP_TICKS_PER_UNIT                 (1
# define XCP_DAQ_GMTIMESTAMP_TICKS_PER_UNIT               (1
# define XCP_DAQ_HDR_ODT_DAQ                              STD_OFF
# define XCP_MAX_SEGMENT                                  (0u)
# define XCP_PAGE_INFO                                    STD_OFF
# define XCP_MAX_PAGES                                    (0u)
# define XCP_COPY_CAL_PAGE                                STD_OFF
# define XCP_PAGE_FREEZE                                  STD_OFF
# define XCP_PROGRAMMING_WRITE_PROTECTION                 [!IF "node:exists(XcpCmdConfig/XcpProgramming/XcpProgrammingWriteProtection)"!][!IF "XcpCmdConfig/XcpProgramming/XcpProgrammingWriteProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_PROGRAM_INFO                                 STD_OFF
# define XCP_AUTOSARVERSION                               (4u)
# define XCP_CANOE_EMU                                    STD_OFF
# define XCP_MAX_CTO_MIN                                  (8u)
# define XCP_MAX_DTO_MIN                                  (8u)
# define XCP_DAQ_LIST_NUMBER                              [!IF "node:exists(XcpConfig/XcpDaqList/XcpDaqListNumber)"!](([!"XcpConfig/XcpDaqList/XcpDaqListNumber"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_DAQ_LIST_TYPE                                [!IF "node:exists(XcpConfig/XcpDaqList/XcpDaqListType)"!][!"XcpConfig/XcpDaqList/XcpDaqListType"!][!ELSE!]DAQ[!ENDIF!]
# define XCP_MAX_ODT                                      [!IF "node:exists(XcpConfig/XcpDaqList/XcpMaxOdt)"!](([!"XcpConfig/XcpDaqList/XcpMaxOdt"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_ON_CAN_MAX_CTO                               [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMaxCto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMaxCto"!]u))[!ELSE!](8u)[!ENDIF!]
# define XCP_ON_CAN_MAX_DTO                               [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMaxDto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMaxDto"!]u))[!ELSE!](8u)[!ENDIF!]
# define XCP_ON_CAN_CONFIRMATION_TIMEOUT                  [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanConfirmationTimeout)"!](([!"XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanConfirmationTimeout"!]u))[!ELSE!](10u)[!ENDIF!]
# define XCP_ON_CAN_MULTI_CONNECTION_PROTECTION           [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMultiConnectionProtection)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanMultiConnectionProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_CAN_VARIABLE_DLC                          [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanVariableDlc)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnCan/XcpOnCanVariableDlc = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_PDU_MODE                                     [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnCan/XcpPduMode)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnCan/XcpPduMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_FR_MAX_CTO                                [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxCto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxCto"!]u))[!ELSE!](12u)[!ENDIF!]
# define XCP_ON_FR_MAX_DTO                                [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxDto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxDto"!]u))[!ELSE!](12u)[!ENDIF!]
# define XCP_ON_FR_CONFIRMATION_TIMEOUT                   [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrConfirmationTimeout)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrConfirmationTimeout"!]u))[!ELSE!](8u)[!ENDIF!]
# define XCP_ON_FR_READ_CC_CONFIG                         [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrReadCCConfig)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrReadCCConfig = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_FR_READ_CC_CONFIG_EXT_ADDR                [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrReadCCConfigExtAddr)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrReadCCConfigExtAddr"!]u))[!ELSE!](253u)[!ENDIF!]
# define XCP_ON_FR_NODE_ADDRESS                           [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrNodeAddress)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrNodeAddress"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_ON_FR_FRAME_ALIGNMENT                        [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrFrameAlignment)"!][!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrFrameAlignment"!][!ELSE!]Align8Bit[!ENDIF!]
# define XCP_ON_FR_SEQUENCE_COUNTER                       [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrSequenceCounter)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrSequenceCounter = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define XCP_ON_FR_FRAME_CONCATENATION                    [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrFrameConcatenation)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrFrameConcatenation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_FR_MAX_PDU                                [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxPDU)"!](([!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrMaxPDU"!]u))[!ELSE!](14u)[!ENDIF!]
# define XCP_ON_FR_TRANSMISSION_MODE                      [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrTransmissionMode)"!][!"XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrTransmissionMode"!][!ELSE!]Decoupled[!ENDIF!]
# define XCP_ON_FR_OPTIMIZED_COPY                         [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrOptimizedCopy)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnFr/XcpOnFrOptimizedCopy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_ETH_MAX_CTO                               [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMaxCto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMaxCto"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_ON_ETH_MAX_DTO                               [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMaxDto)"!](([!"XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMaxDto"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_ON_ETH_CONFIRMATION_TIMEOUT                  [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthConfirmationTimeout)"!](([!"XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthConfirmationTimeout"!]u))[!ELSE!](10u)[!ENDIF!]
# define XCP_ON_ETH_MULTI_CONNECTION_PROTECTION           [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMultiConnectionProtection)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthMultiConnectionProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_ETH_OPTIMIZED_COPY                        [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthOptimizedCopy)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthOptimizedCopy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_ETH_CONCATENATION_MODE                    [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthConcatenationMode)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthConcatenationMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_ETH_BURST_MODE                            [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthBurstMode)"!][!IF "XcpConfig/XcpTransportLayer/XcpOnEth/XcpOnEthBurstMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_BURST_SIZE                                   [!IF "node:exists(XcpConfig/XcpTransportLayer/XcpOnEth/XcpBurstSize)"!](([!"XcpConfig/XcpTransportLayer/XcpOnEth/XcpBurstSize"!]u))[!ELSE!](10u)[!ENDIF!]
# define XCP_OPEN_COMMAND_INTERFACE                       [!IF "node:exists(XcpCmdConfig/XcpOpenCommandInterface)"!][!IF "XcpCmdConfig/XcpOpenCommandInterface = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_COMMUNICATION_MODE_INFO                      [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpCommunicationModeInfo)"!][!IF "XcpCmdConfig/XcpStandard/XcpCommunicationModeInfo = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_MEMORY_READ_PROTECTION                       [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpMemoryReadProtection)"!][!IF "XcpCmdConfig/XcpStandard/XcpMemoryReadProtection = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_USER_DEFINED_COMMAND                         [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpUserDefinedCommand)"!][!IF "XcpCmdConfig/XcpStandard/XcpUserDefinedCommand = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_AUTOSARCRC_MODULE_SUPPORT                    [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpCRC/XcpAUTOSARCRCModuleSupport)"!][!IF "XcpCmdConfig/XcpStandard/XcpCRC/XcpAUTOSARCRCModuleSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_CRC_BLOCK_SIZE                               [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpCRC/XcpCRCBlockSize)"!](([!"XcpCmdConfig/XcpStandard/XcpCRC/XcpCRCBlockSize"!]u))[!ELSE!](256u)[!ENDIF!]
# define XCP_CRC_CALCULATION_METHOD                       [!IF "node:exists(XcpCmdConfig/XcpStandard/XcpCRC/XcpCRCCalculationMethod)"!][!"XcpCmdConfig/XcpStandard/XcpCRC/XcpCRCCalculationMethod"!][!ELSE!]ADD_12[!ENDIF!]
# define XCP_MIN_ST_FOR_BLOCK_DOWNLOAD                    [!IF "node:exists(XcpCmdConfig/XcpCalibration/XcpMIN_STForBlockDownload)"!](([!"XcpCmdConfig/XcpCalibration/XcpMIN_STForBlockDownload"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_FIXED_TIMESTAMP                              [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpFixedTimestamp)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpFixedTimestamp = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_GET_DAQ_EVENT_INFO                           [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpGetDAQEventInfo)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpGetDAQEventInfo = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_MAX_NUMBER_OF_ODT_DAQ                        [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtDaq)"!](([!"XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtDaq"!]u))[!ELSE!](123u)[!ENDIF!]
# define XCP_MAX_NUMBER_OF_ODT_ENTRIES                    [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtEntries)"!](([!"XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtEntries"!]u))[!ELSE!](1u)[!ENDIF!]
# define XCP_MAX_NUMBER_OF_ODT_STIM                       [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtStim)"!](([!"XcpCmdConfig/XcpDaqAndStim/XcpMaxNumberOfOdtStim"!]u))[!ELSE!](1u)[!ENDIF!]
# define XCP_OVERRUN_INDICATION                           [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpOverrunIndication)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpOverrunIndication = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define XCP_RESOLUTION_INFO                              [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpResolutionInfo)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpResolutionInfo = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_RESUME_MODE                                  [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpResumeMode)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpResumeMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SYNCHRONOUS_DATA_STIMULATION                 [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpSynchronousDataStimulation)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpSynchronousDataStimulation = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_DAQ_MESSAGE_HEADER                           [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpDAQMessageHeader)"!][!"XcpCmdConfig/XcpDaqAndStim/XcpDAQMessageHeader"!][!ELSE!]ODT[!ENDIF!]
# define XCP_COMPLEMENTARY_DAQ                            [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpComplementaryDAQ)"!][!IF "XcpCmdConfig/XcpDaqAndStim/XcpComplementaryDAQ = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_GM_TIMESTAMP_UNIT                            [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpTimeSync/XcpGMTimestampUnit)"!][!"XcpCmdConfig/XcpDaqAndStim/XcpTimeSync/XcpGMTimestampUnit"!][!ELSE!]TIMESTAMP_UNIT_1NS[!ENDIF!]
# define XCP_GM_TIMESTAMP_TICKS                           [!IF "node:exists(XcpCmdConfig/XcpDaqAndStim/XcpTimeSync/XcpGMTimestampTicks)"!](([!"XcpCmdConfig/XcpDaqAndStim/XcpTimeSync/XcpGMTimestampTicks"!]u))[!ELSE!](1u)[!ENDIF!]
# define XCP_MIN_ST_PGM                                   [!IF "node:exists(XcpCmdConfig/XcpProgramming/XcpMinStPgm)"!](([!"XcpCmdConfig/XcpProgramming/XcpMinStPgm"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_COPY_PAGE                                    [!IF "node:exists(XcpCmdConfig/XcpPageSwitching/XcpCopyPage)"!][!IF "XcpCmdConfig/XcpPageSwitching/XcpCopyPage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_FREEZE_MODE                                  [!IF "node:exists(XcpCmdConfig/XcpPageSwitching/XcpFreezeMode)"!][!IF "XcpCmdConfig/XcpPageSwitching/XcpFreezeMode = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_GENERAL_PAGING_INFO                          [!IF "node:exists(XcpCmdConfig/XcpPageSwitching/XcpGeneralPagingInfo)"!][!IF "XcpCmdConfig/XcpPageSwitching/XcpGeneralPagingInfo = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_EVENT_CODES                                  [!IF "node:exists(XcpCmdConfig/XcpAsynchMessage/XcpEventCodes)"!][!IF "XcpCmdConfig/XcpAsynchMessage/XcpEventCodes = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SERVICE_REQUEST_MESSAGE                      [!IF "node:exists(XcpCmdConfig/XcpAsynchMessage/XcpServiceRequestMessage)"!][!IF "XcpCmdConfig/XcpAsynchMessage/XcpServiceRequestMessage = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_DAQ_CONFIG_TYPE                              [!IF "node:exists(XcpGeneral/XcpDaqConfigType)"!][!"XcpGeneral/XcpDaqConfigType"!][!ELSE!]DAQ_DYNAMIC[!ENDIF!]
# define XCP_DAQ_COUNT                                    [!IF "node:exists(XcpGeneral/XcpDaqCount)"!](([!"XcpGeneral/XcpDaqCount"!]u))[!ELSE!](192u)[!ENDIF!]
# define XCP_IDENTIFICATION_FIELD_TYPE                    [!IF "node:exists(XcpGeneral/XcpIdentificationFieldType)"!][!"XcpGeneral/XcpIdentificationFieldType"!][!ELSE!]ABSOLUTE[!ENDIF!]
# define XCP_MAIN_FUNCTION_PERIOD                         [!IF "node:exists(XcpGeneral/XcpMainFunctionPeriod)"!](([!"XcpGeneral/XcpMainFunctionPeriod"!]))[!ELSE!](0.005)[!ENDIF!]
# define XCP_MAX_CTO                                      [!IF "node:exists(XcpGeneral/XcpMaxCto)"!](([!"XcpGeneral/XcpMaxCto"!]u))[!ELSE!](8u)[!ENDIF!]
# define XCP_MAX_DTO                                      [!IF "node:exists(XcpGeneral/XcpMaxDto)"!](([!"XcpGeneral/XcpMaxDto"!]u))[!ELSE!](8u)[!ENDIF!]
# define XCP_MAX_EVENT_CHANNEL                            [!IF "node:exists(XcpGeneral/XcpMaxEventChannel)"!](([!"XcpGeneral/XcpMaxEventChannel"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_MIN_DAQ                                      [!IF "node:exists(XcpGeneral/XcpMinDaq)"!](([!"XcpGeneral/XcpMinDaq"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_ODT_COUNT                                    [!IF "node:exists(XcpGeneral/XcpOdtCount)"!](([!"XcpGeneral/XcpOdtCount"!]u))[!ELSE!](192u)[!ENDIF!]
# define XCP_ODT_ENTRIES_COUNT                            [!IF "node:exists(XcpGeneral/XcpOdtEntriesCount)"!](([!"XcpGeneral/XcpOdtEntriesCount"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_ODT_ENTRY_SIZE_DAQ                           [!IF "node:exists(XcpGeneral/XcpOdtEntrySizeDaq)"!](([!"XcpGeneral/XcpOdtEntrySizeDaq"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_ODT_ENTRY_SIZE_STIM                          [!IF "node:exists(XcpGeneral/XcpOdtEntrySizeStim)"!](([!"XcpGeneral/XcpOdtEntrySizeStim"!]u))[!ELSE!](255u)[!ENDIF!]
# define XCP_ON_CAN_ENABLED                               [!IF "node:exists(XcpGeneral/XcpOnCanEnabled)"!][!IF "XcpGeneral/XcpOnCanEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_CDD_ENABLED                               [!IF "node:exists(XcpGeneral/XcpOnCddEnabled)"!][!IF "XcpGeneral/XcpOnCddEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_ETHERNET_ENABLED                          [!IF "node:exists(XcpGeneral/XcpOnEthernetEnabled)"!][!IF "XcpGeneral/XcpOnEthernetEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_ON_FLEX_RAY_ENABLED                          [!IF "node:exists(XcpGeneral/XcpOnFlexRayEnabled)"!][!IF "XcpGeneral/XcpOnFlexRayEnabled = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_PRESCALER_SUPPORTED                          [!IF "node:exists(XcpGeneral/XcpPrescalerSupported)"!][!IF "XcpGeneral/XcpPrescalerSupported = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SUPPRESS_TX_SUPPORT                          [!IF "node:exists(XcpGeneral/XcpSuppressTxSupport)"!][!IF "XcpGeneral/XcpSuppressTxSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_TIMESTAMP_TICKS                              [!IF "node:exists(XcpGeneral/XcpTimestampTicks)"!](([!"XcpGeneral/XcpTimestampTicks"!]u))[!ELSE!](1u)[!ENDIF!]
# define XCP_TIMESTAMP_TYPE                               [!IF "node:exists(XcpGeneral/XcpTimestampType)"!][!"XcpGeneral/XcpTimestampType"!][!ELSE!]TWO_BYTE[!ENDIF!]
# define XCP_TIMESTAMP_UNIT                               [!IF "node:exists(XcpGeneral/XcpTimestampUnit)"!][!"XcpGeneral/XcpTimestampUnit"!][!ELSE!]TIMESTAMP_UNIT_1MS[!ENDIF!]
# define XCP_CONTROL                                      [!IF "node:exists(XcpGeneral/XcpControl)"!][!IF "XcpGeneral/XcpControl = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_MULTI_CLIENT_SUPPORT                         [!IF "node:exists(XcpGeneral/XcpMultiClientSupport)"!][!IF "XcpGeneral/XcpMultiClientSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_RUNTIME_MEASUREMENT_SUPPORT                  [!IF "node:exists(XcpGeneral/XcpRuntimeMeasurementSupport)"!][!IF "XcpGeneral/XcpRuntimeMeasurementSupport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_SAFE_BSW_CHECKS                              [!IF "node:exists(XcpGeneral/XcpSafeBswChecks)"!][!IF "XcpGeneral/XcpSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define XCP_SESSION_STATUS_API                           [!IF "node:exists(XcpGeneral/XcpSessionStatusAPI)"!][!IF "XcpGeneral/XcpSessionStatusAPI = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_TYPE_SAFE_COPY                               [!IF "node:exists(XcpGeneral/XcpTypeSafeCopy)"!][!IF "XcpGeneral/XcpTypeSafeCopy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_DAQ_MEM_ACCESS_BY_APPLICATION                [!IF "node:exists(XcpGeneral/XcpDAQMemAccessByApplication)"!][!IF "XcpGeneral/XcpDAQMemAccessByApplication = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define XCP_TIMEOUT_T1                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT1)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT1"!]u))[!ELSE!](2000u)[!ENDIF!]
# define XCP_TIMEOUT_T2                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT2)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT2"!]u))[!ELSE!](10000u)[!ENDIF!]
# define XCP_TIMEOUT_T3                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT3)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT3"!]u))[!ELSE!](2000u)[!ENDIF!]
# define XCP_TIMEOUT_T4                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT4)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT4"!]u))[!ELSE!](2000u)[!ENDIF!]
# define XCP_TIMEOUT_T5                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT5)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT5"!]u))[!ELSE!](2000u)[!ENDIF!]
# define XCP_TIMEOUT_T6                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT6)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT6"!]u))[!ELSE!](2000u)[!ENDIF!]
# define XCP_TIMEOUT_T7                                   [!IF "node:exists(XcpGeneral/XcpA2L/XcpTimeoutT7)"!](([!"XcpGeneral/XcpA2L/XcpTimeoutT7"!]u))[!ELSE!](0u)[!ENDIF!]
# define XCP_NUM_OF_DTO                                   ([!"num:i(count(XcpConfig/XcpDaqList/XcpDto/*))"!]u)
# define XCP_NUM_OF_ODT                                   ([!"num:i(count(XcpConfig/XcpDaqList/XcpOdt/*))"!]u)
# define XCP_NUM_OF_EVENT_CHANNEL                         ([!"num:i(count(XcpConfig/XcpEventChannel/*))"!]u)
# define XCP_NUM_OF_CORE_DEFINITION                       ([!"num:i(count(XcpConfig/XcpCoreDefinition/*))"!]u)
# define XCP_NUM_OF_PDU                                   ([!"num:i(count(XcpConfig/XcpPdu/*))"!]u)
# define XCP_NUM_OF_SECTOR                                ([!"num:i(count(XcpCmdConfig/XcpProgramming/XcpSector/*))"!]u)

#endif /* __XCP_CFG_H__ */

/**********************************************************************************************************************
 *  END OF FILE: Xcp_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
