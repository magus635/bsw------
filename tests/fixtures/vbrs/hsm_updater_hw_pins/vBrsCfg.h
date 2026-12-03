#ifndef _VBRSCFG_H_
#define _VBRSCFG_H_

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#if !defined (BRS_INCLUDED_BY_ASM_FILE)
# include "Std_Types.h"
#endif

#if !defined (BRS_INCLUDED_BY_ASM_FILE)
/* TogglePin support enabled and Dio configured */
# include "Dio.h"
#endif

/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
#define BASIC_RUNTIME_SYSTEM_TYPE_MSR4

#define BRS_GENERATED_HW_CONFIG_VERSION 404U

/*******************************************************************************
 Standard BRS configuration
*******************************************************************************/
/*******************************************************************************
 Generic TestSuite Support
 *******************************************************************************/
/* Enable support of the Generic TestSuite connection.
   Via the define BRS_ENABLE_TESTSUITE_SUPPORT, the Generic TestSuite concept
   headerfile BrsTestsuite.h will be included and the Generic Testsuite init
   function BrsTestsuiteInit() will be called within BrsMain.c. */
/* Testsuite support is disabled (#define BRS_ENABLE_TESTSUITE_SUPPORT) */

/* Use the functionality of a blinking live-LED for the used EvalBoard. */
#define BRS_ENABLE_SUPPORT_LEDS
#if !defined (BRS_INCLUDED_BY_ASM_FILE)
# if defined (_BRSMAIN_C_) /* only to be used within BrsMain.c, to prevent multiply-defined-errors */
Dio_ChannelType BrsHw_DioChannel_ToggleLED = DioConf_DioChannel_GPT_TEST;
# endif
#endif

/* Use the functionality of a toggling pin for the used EvalBoard. */
#define BRS_ENABLE_SUPPORT_TOGGLE_CUSTOM_PIN
#if !defined (BRS_INCLUDED_BY_ASM_FILE)
# if defined (_BRSMAIN_C_) /* only to be used within BrsMain.c, to prevent multiply-defined-errors */
Dio_ChannelType BrsHw_DioChannel_ToggleCustomPin = DioConf_DioChannel_GPT_TEST;
# endif
#endif

/* Use the functionality of a toggling pin to trigger external watchdogs for the used EvalBoard. */
#define BRS_ENABLE_SUPPORT_TOGGLE_WD_PIN
#if !defined (BRS_INCLUDED_BY_ASM_FILE)
# if defined (_BRSMAIN_C_) /* only to be used within BrsMain.c, to prevent multiply-defined-errors */
Dio_ChannelType BrsHw_DioChannel_ToggleWdPin = DioConf_DioChannel_GPT_TEST;
# endif
#endif


/*******************************************************************************
 First execution instance of BRS
 *******************************************************************************/
/* Configure, if this executable is the first instance of the system.
   Set this parameter to enabled, if this instance should contain the
   brsStartupEntry and initialize the core.
   Only one single executable of a system with several executables should be the
   first instance. All other executables are starting with Brs_ApplicationEntry().
   E.g. in a FBL UseCase with standalone BM, the BM is the first executable and
   the FBL, Updater, MSR-Application are not.
   If there is only a single executable in the system, of course this application
   is also the first one. */
#define BRS_FIRST_EXECUTION_INSTANCE

/* Not a hypervisor guest execution instance of BRS within the system.
   (#define BRS_HYPERVISOR_GUEST_EXECUTION_INSTANCE) */

/*******************************************************************************
 Additional BRS support features
*******************************************************************************/
/* Enable support of SafeContext OS (used for OS partitioning UseCase). */
/* SafeContext support is disabled (#define BRS_ENABLE_SAFECTXSUPPORT) */

/* Enable support of MultiCore OS. */
#define BRS_ENABLE_OS_MULTICORESUPPORT

/* Switches to enable support of FlashBootLoader and to define the FBL Type. */
/* FlashBootLoader support is disabled (#define BRS_ENABLE_FBL_SUPPORT) */

/* Switch to enable support of Hardware Security Module (HSM). */
/* HSM support is disabled (#define BRS_ENABLE_HSM_SUPPORT) */

/* Switch to enable support of Hardware Security Module (HSM) Updater. */
#define BRS_ENABLE_HSM_UPDATER_SUPPORT

/* Switch to enable support of OS UseCase "Interrupt Only". */
/* OS UseCase "Interrupt Only" is disabled (#define BRS_ENABLE_OS_INTERRUPT_ONLY) */

/* Switch to enable Hypervisor support. */
/* Hypervisor support is disabled (#define BRS_ENABLE_HYPERVISOR_SUPPORT) */

/*******************************************************************************
 BRS hardware configuration constants
*******************************************************************************/
/* Frequency of the board specific external oscillator. */
/* Main Oscillator Clock (MHz) */
#define BRS_OSC_CLK 25

/* Frequency, used for PLL calculation (normally used as CPU core clock). */
/* Timebase Clock (MHz) */
#define BRS_TIMEBASE_CLOCK 400

/* Frequency of the controller peripherals, at least for the default timer, used by the OS.
   This frequency value is used to calculate the proper value of the TicksPerBase value inside
   the OS configuration.
   If the frequencies for communication peripherals differ from this peripheral clock,
   they could be configured within the depending communictaion channel configuration
   (e.g. vBRSHwConfig/vBRSDriverHandlingCAN/vBRSDriverHandlingCAN_Clock). */
/* Peripheral Clock (MHz) */
#define BRS_PERIPH_CLOCK 25

/*******************************************************************************
 BRS software modules
*******************************************************************************/
/* Enable the handling of Ports configuration inside BrsHw. */
#define BRS_ENABLE_PORT
/* Enable the handling of Watchdog configuration inside BrsHw. */
#define BRS_ENABLE_WATCHDOG
/* Enable the handling of PLL and Clocks configuration inside BrsHw. */
#define BRS_ENABLE_PLLCLOCKS
/* Prefer the initialization of PLL and Watchdog, previous to memory
   initialization.
   This will cause the depending init calls, previous to init stage One,
   inside the callout BrsMain_MemoryInit_StageOne_Hook() of
   BrsMain_Callout_Stubs.c. */
#define BRS_ENABLE_PREFER_PLL_WATCHDOG_INIT

/*******************************************************************************
 Tested Derivative: Tongxin THA6206
*******************************************************************************/
#define BRS_DERIVATIVE_Tongxin_THA6206

/*******************************************************************************
 CPU Core
 possible values are:
 BRS_CPU_CORE_ARC_EM22FS: DesignWare ARC EM22FS
 BRS_CPU_CORE_ARC_EM4: DesignWare ARC EM4
 BRS_CPU_CORE_ARC_EM6: DesignWare ARC EM6
 BRS_CPU_CORE_CORTEX_M0: Arm Cortex M0
 BRS_CPU_CORE_CORTEX_M0PLUS: Arm Cortex M0+
 BRS_CPU_CORE_CORTEX_M3: Arm Cortex M3
 BRS_CPU_CORE_CORTEX_M33: Arm Cortex M33
 BRS_CPU_CORE_CORTEX_M4: Arm Cortex M4
 BRS_CPU_CORE_CORTEX_M4F: Arm Cortex M4F
 BRS_CPU_CORE_CORTEX_M7: Arm Cortex M7
 BRS_CPU_CORE_CORTEX_R4: Arm Cortex R4
 BRS_CPU_CORE_CORTEX_R4F: Arm Cortex R4F
 BRS_CPU_CORE_CORTEX_R5: ARM Cortex R5
 BRS_CPU_CORE_CORTEX_R52: Arm Cortex R52
 BRS_CPU_CORE_CORTEX_R5F: Arm Cortex R5F
 BRS_CPU_CORE_CORTEX_R7: ARM Cortex R7
 BRS_CPU_CORE_E200Z0: NXP/ST PowerPC RISC Core e200z0
 BRS_CPU_CORE_E200Z210: NXP/ST PowerPC RISC Core e200z210
 BRS_CPU_CORE_E200Z215: NXP/ST PowerPC RISC Core e200z215
 BRS_CPU_CORE_E200Z225: NXP/ST PowerPC RISC Core e200z225
 BRS_CPU_CORE_E200Z410: NXP/ST PowerPC RISC Core e200z410
 BRS_CPU_CORE_E200Z420: NXP/ST PowerPC RISC Core e200z420
 BRS_CPU_CORE_E200Z425: NXP/ST PowerPC RISC Core e200z425
 BRS_CPU_CORE_E200Z710: NXP/ST PowerPC RISC Core e200z710
 BRS_CPU_CORE_E200Z720: NXP/ST PowerPC RISC Core e200z720
 BRS_CPU_CORE_E200Z726: NXP/ST PowerPC RISC Core e200z726
 BRS_CPU_CORE_E200Z759: NXP/ST PowerPC RISC Core e200z759
 BRS_CPU_CORE_G3K: Renesas G3K
 BRS_CPU_CORE_G3KH: Renesas G3KH
 BRS_CPU_CORE_G3M: Renesas G3M
 BRS_CPU_CORE_G4KH: Renesas G4KH
 BRS_CPU_CORE_G4MH: Renesas G4MH
 BRS_CPU_CORE_OTHER: Generic value for cores with no specific value
 BRS_CPU_CORE_RISCV32: RiscV RV32I
 BRS_CPU_CORE_TC161: Infineon TriCore Aurix Core
 BRS_CPU_CORE_TC162: Infineon TriCore AurixPlus Core
 BRS_CPU_CORE_TC18: Infineon TriCore Aurix 3G (TC4xx)
*******************************************************************************/
#define BRS_CPU_CORE_CORTEX_R52

/*******************************************************************************
 CPU Max Frequency (MHz)
*******************************************************************************/
/* Configure the maximum frequency of this derivative.
   This value is used to validate the vBRS PLL configuration. */
#define BRS_CPU_MAX_FREQUENCY 400

/*******************************************************************************
 CPU Core Amount (number of cores)
*******************************************************************************/
/* Configure the amount of cores, available on this derivative. */
#define BRS_CPU_CORE_AMOUNT 2

/*******************************************************************************
 Instruction Set
 possible values are:
 BRS_INSTRUCTION_SET_THUMB: Thumb Mode for Arm core controllers
 BRS_INSTRUCTION_SET_ARM: Arm Mode for Arm core controllers
 BRS_INSTRUCTION_SET_VLE: Vle Mode for PPC core controllers
 BRS_INSTRUCTION_SET_BOOKE: Book-E Mode for PPC core controllers
 BRS_INSTRUCTION_SET_RV32I: RISC-V RV32I base integer instruction set
*******************************************************************************/
/* Select the platform dependent Instruction Set for compile/link of the project.
   Note: not all platforms are supporting different instruction sets. */
#define BRS_INSTRUCTION_SET_ARM

/*******************************************************************************
 Floating Point Unit (FPU)
*******************************************************************************/
/* Enable FPU usage on the controller. This has effect on the compiler/linker
   options.
   Note: not all platforms are supporting enabling/disabling of FPU usage. */
#define BRS_FPU_USED

/*******************************************************************************
 Init Patterns
*******************************************************************************/
/* Switch to enable 64-Bit mode for memory init pattern. 
  64-bit mode is disabled, all init patterns will be interpreted as 32-bit integers
   (#define BRS_ENABLE_64BIT_INIT_PATTERN) */

/* Switch to disable the memory init globally in Brs_ApplicationEntry().
   (#define BRS_DISABLE_MEMORY_INIT_GLOBALLY) */

/* Configure the init pattern for the Brs_MemoryZeroInit() call within
   Brs_ApplicationEntry().
   This value is for the blocks, configured with "Init Policy" = ZERO_INIT and
   a "Init Stage" from ZERO up to THREE within the vLinkGen configuration.
   The pattern must be 32-bit aligned. Default value is 0x0. */
#define BRS_INIT_PATTERN_BLOCKS (0x0UL)

/* Configure the init pattern for the Brs_MemoryZeroInit() call within
   Brs_ApplicationEntry().
   This value is for the blocks, configured with "Init Policy" = ZERO_INIT and
   the "Init Stage" HARD_RESET_ONLY within the vLinkGen configuration.
   The pattern must be 32-bit aligned. Default value is 0x0. */
#define BRS_INIT_PATTERN_HARDRESET_BLOCKS (0x0UL)

/* Configure the init pattern for the Brs_MemoryZeroInit() call within
   Brs_ApplicationEntry().
   This value is for the groups, configured with "Init Policy" = ZERO_INIT and
   a "Init Stage" from ZERO up to THREE within the vLinkGen configuration.
   The pattern must be 32-bit aligned. Default value is 0x0. */
#define BRS_INIT_PATTERN_AREAS (0x0UL)

/* Configure the init pattern for the Brs_MemoryZeroInit() call within
   Brs_ApplicationEntry().
   This value is for the groups, configured with "Init Policy" = ZERO_INIT and
   the "Init Stage" HARD_RESET_ONLY within the vLinkGen configuration.
   The pattern must be 32-bit aligned. Default value is 0x0. */
#define BRS_INIT_PATTERN_HARDRESET_AREAS (0x0UL)

#endif /*_VBRSCFG_H_*/

