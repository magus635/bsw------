[!SELECT "as:modconf('NvM')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: NvM_Private_Cfg.h
 *            Module: NvM
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (NVM_PRIVATE_CFG_H)
# define NVM_PRIVATE_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "NvM_Cfg.h"
# include "NvM_Types.h"
# include "MemIf.h"
# include "Crc.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define NVM_BLOCK_NATIVE                                 0x00u
# define NVM_BLOCK_REDUNDANT                              0x01u
# define NVM_BLOCK_DATASET                                0x02u
# define NVM_BLOCK_DATA_INTEGRITY_OFF                     (0u)
# define NVM_BLOCK_CRC_8_ON                               (1u)
# define NVM_BLOCK_CRC_16_ON                              (2u)
# define NVM_BLOCK_CRC_32_ON                              (3u)
# define NVM_BLOCK_MAC_ON                                 (4u)
# define NVM_CALC_RAM_BLOCK_CRC_ON                        (1u)
# define NVM_CALC_RAM_BLOCK_CRC_OFF                       (0u)
# define NVM_BLOCK_WRITE_PROT_ON                          (1u)
# define NVM_BLOCK_WRITE_PROT_OFF                         (0u)
# define NVM_BLOCK_WRITE_BLOCK_ONCE_ON                    (1u)
# define NVM_BLOCK_WRITE_BLOCK_ONCE_OFF                   (0u)
# define NVM_RESISTANT_TO_CHANGED_SW_ON                   (1u)
# define NVM_RESISTANT_TO_CHANGED_SW_OFF                  (0u)
# define NVM_SELECT_BLOCK_FOR_READALL_ON                  (1u)
# define NVM_SELECT_BLOCK_FOR_READALL_OFF                 (0u)
# define NVM_SELECT_BLOCK_FOR_PRE_READALL_ON              (1u)
# define NVM_SELECT_BLOCK_FOR_PRE_READALL_OFF             (0u)
# define NVM_SELECT_BLOCK_FOR_WRITEALL_ON                 (1u)
# define NVM_SELECT_BLOCK_FOR_WRITEALL_OFF                (0u)
# define NVM_INVOKE_CALLBACKS_FOR_READALL_ON              (1u)
# define NVM_INVOKE_CALLBACKS_FOR_READALL_OFF             (0u)
# define NVM_INVOKE_CALLBACKS_FOR_WRITEALL_ON             (1u)
# define NVM_INVOKE_CALLBACKS_FOR_WRITEALL_OFF            (0u)
# define NVM_BLOCK_USE_SET_RAM_BLOCK_STATUS_ON            (1u)
# define NVM_BLOCK_USE_SET_RAM_BLOCK_STATUS_OFF           (0u)
# define NVM_BLOCK_CHECK_LOSS_OF_REDUNDANCY_ON            (1u)
# define NVM_BLOCK_CHECK_LOSS_OF_REDUNDANCY_OFF           (0u)
# define NVM_BLOCK_NOTIFY_BSWM_ON                         (1u)
# define NVM_BLOCK_NOTIFY_BSWM_OFF                        (0u)

#endif /* NVM_PRIVATE_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: NvM_Private_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
