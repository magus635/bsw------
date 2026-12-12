[!SELECT "as:modconf('VTTSpi')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTSpi_Cfg.h
 *            Module: VTTSpi
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTSPI_CFG_H)
# define VTTSPI_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTSPI_CFG_MAJOR_VERSION                    (3u)
# define VTTSPI_CFG_MINOR_VERSION                    (6u)

# define VTTSPI_SPI_MAX_CHANNEL                           [!IF "node:exists(SpiDriver/SpiMaxChannel)"!](([!"SpiDriver/SpiMaxChannel"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTSPI_SPI_MAX_JOB                               [!IF "node:exists(SpiDriver/SpiMaxJob)"!](([!"SpiDriver/SpiMaxJob"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTSPI_SPI_MAX_SEQUENCE                          [!IF "node:exists(SpiDriver/SpiMaxSequence)"!](([!"SpiDriver/SpiMaxSequence"!]u))[!ELSE!](0u)[!ENDIF!]
# define VTTSPI_SPI_CANCEL_API                            [!IF "node:exists(SpiGeneral/SpiCancelApi)"!][!IF "SpiGeneral/SpiCancelApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_SPI_CHANNEL_BUFFERS_ALLOWED               [!IF "node:exists(SpiGeneral/SpiChannelBuffersAllowed)"!](([!"SpiGeneral/SpiChannelBuffersAllowed"!]u))[!ELSE!](2u)[!ENDIF!]
# define VTTSPI_SPI_DEV_ERROR_DETECT                      [!IF "node:exists(SpiGeneral/SpiDevErrorDetect)"!][!IF "SpiGeneral/SpiDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_SPI_HW_STATUS_API                         [!IF "node:exists(SpiGeneral/SpiHwStatusApi)"!][!IF "SpiGeneral/SpiHwStatusApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_SPI_INTERRUPTIBLE_SEQ_ALLOWED             [!IF "node:exists(SpiGeneral/SpiInterruptibleSeqAllowed)"!][!IF "SpiGeneral/SpiInterruptibleSeqAllowed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_SPI_LEVEL_DELIVERED                       [!IF "node:exists(SpiGeneral/SpiLevelDelivered)"!](([!"SpiGeneral/SpiLevelDelivered"!]u))[!ELSE!](2u)[!ENDIF!]
# define VTTSPI_SPI_SUPPORT_CONCURRENT_SYNC_TRANSMIT      [!IF "node:exists(SpiGeneral/SpiSupportConcurrentSyncTransmit)"!][!IF "SpiGeneral/SpiSupportConcurrentSyncTransmit = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTSPI_SPI_VERSION_INFO_API                      [!IF "node:exists(SpiGeneral/SpiVersionInfoApi)"!][!IF "SpiGeneral/SpiVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTSPI_SPI_MAIN_FUNCTION_PERIOD                  [!IF "node:exists(SpiGeneral/SpiMainFunctionPeriod)"!](([!"SpiGeneral/SpiMainFunctionPeriod"!]))[!ELSE!](0.01)[!ENDIF!]
# define VTTSPI_SPI_SAFE_BSW_CHECKS                       [!IF "node:exists(SpiGeneral/SpiSafeBswChecks)"!][!IF "SpiGeneral/SpiSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_HANDSHAKE                                 [!IF "node:exists(SpiGeneral/VTTSpiHandshake)"!][!IF "SpiGeneral/VTTSpiHandshake = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTSPI_TIMEOUT                                   [!IF "node:exists(SpiGeneral/VTTSpiTimeout)"!](([!"SpiGeneral/VTTSpiTimeout"!]u))[!ELSE!](1000000000u)[!ENDIF!]
# define VTTSPI_SPI_MAX_HW_UNIT                           [!IF "node:exists(SpiPublishedInformation/SpiMaxHwUnit)"!](([!"SpiPublishedInformation/SpiMaxHwUnit"!]u))[!ELSE!](12u)[!ENDIF!]
# define VTTSPI_NUM_OF_SPI_CHANNEL                        ([!"num:i(count(SpiDriver/SpiChannel/*))"!]u)
# define VTTSPI_NUM_OF_SPI_EXTERNAL_DEVICE                ([!"num:i(count(SpiDriver/SpiExternalDevice/*))"!]u)
# define VTTSPI_NUM_OF_SPI_JOB                            ([!"num:i(count(SpiDriver/SpiJob/*))"!]u)
# define VTTSPI_NUM_OF_SPI_SEQUENCE                       ([!"num:i(count(SpiDriver/SpiSequence/*))"!]u)

/* Symbolic Name Values */
[!IF "node:exists(SpiDriver/SpiChannel)"!][!//
[!LOOP "SpiDriver/SpiChannel/*"!][!//
[!IF "node:exists(SpiChannelId)"!][!//
# define VTTSpiConf_SpiChannel_[!"@name"!] ([!"SpiChannelId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SpiDriver/SpiJob)"!][!//
[!LOOP "SpiDriver/SpiJob/*"!][!//
[!IF "node:exists(SpiJobId)"!][!//
# define VTTSpiConf_SpiJob_[!"@name"!] ([!"SpiJobId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//
[!IF "node:exists(SpiDriver/SpiSequence)"!][!//
[!LOOP "SpiDriver/SpiSequence/*"!][!//
[!IF "node:exists(SpiSequenceId)"!][!//
# define VTTSpiConf_SpiSequence_[!"@name"!] ([!"SpiSequenceId"!]u)
[!ENDIF!][!//
[!ENDLOOP!][!//
[!ENDIF!][!//

#endif /* VTTSPI_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTSpi_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
