#ifndef RTE_ECUM_TYPE_H
# define RTE_ECUM_TYPE_H
# ifdef __cplusplus
extern "C"
{
# endif
# include "Rte_Type.h"

# ifndef RTE_CORE
#  ifndef ECUM_BOOT_TARGET_APP
#   define ECUM_BOOT_TARGET_APP (0U)
#  endif
#  ifndef ECUM_BOOT_TARGET_OEM_BOOTLOADER
#   define ECUM_BOOT_TARGET_OEM_BOOTLOADER (1U)
#  endif
#  ifndef ECUM_BOOT_TARGET_SYS_BOOTLOADER
#   define ECUM_BOOT_TARGET_SYS_BOOTLOADER (2U)
#  endif
#  ifndef EcuMConf_EcuMResetMode_ECUM_RESET_IO
#   define EcuMConf_EcuMResetMode_ECUM_RESET_IO (2U)
#  endif
#  ifndef EcuMConf_EcuMResetMode_ECUM_RESET_MCU
#   define EcuMConf_EcuMResetMode_ECUM_RESET_MCU (0U)
#  endif
#  ifndef EcuMConf_EcuMResetMode_ECUM_RESET_WAKEUP
#   define EcuMConf_EcuMResetMode_ECUM_RESET_WAKEUP (3U)
#  endif
#  ifndef EcuMConf_EcuMResetMode_ECUM_RESET_WDG
#   define EcuMConf_EcuMResetMode_ECUM_RESET_WDG (1U)
#  endif
#  ifndef EcuMConf_EcuMShutdownCause_ECUM_CAUSE_UNKNOWN
#   define EcuMConf_EcuMShutdownCause_ECUM_CAUSE_UNKNOWN (0U)
#  endif
#  ifndef EcuMConf_EcuMShutdownCause_ECUM_CAUSE_DCM
#   define EcuMConf_EcuMShutdownCause_ECUM_CAUSE_DCM (3U)
#  endif
#  ifndef EcuMConf_EcuMShutdownCause_ECUM_CAUSE_ECU_STATE
#   define EcuMConf_EcuMShutdownCause_ECUM_CAUSE_ECU_STATE (1U)
#  endif
#  ifndef EcuMConf_EcuMShutdownCause_ECUM_CAUSE_WDGM
#   define EcuMConf_EcuMShutdownCause_ECUM_CAUSE_WDGM (2U)
#  endif
#  ifndef ECUM_STATE_SLEEP
#   define ECUM_STATE_SLEEP (80U)
#  endif
#  ifndef ECUM_STATE_OFF
#   define ECUM_STATE_OFF (128U)
#  endif
#  ifndef ECUM_STATE_RESET
#   define ECUM_STATE_RESET (144U)
#  endif
# endif /* !RTE_CORE */

# ifdef __cplusplus
}
# endif
#endif /* RTE_ECUM_TYPE_H */
