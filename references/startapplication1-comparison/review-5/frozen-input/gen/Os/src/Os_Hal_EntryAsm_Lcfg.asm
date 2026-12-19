#include "Os_Cfg.h"
#if defined(OS_CFG_COMPILER_IAR)
# include "Os_Hal_Entry_IAR.inc"
#elif defined(OS_CFG_COMPILER_ARM6) || defined(OS_CFG_COMPILER_ARM)
# include "Os_Hal_Entry_ARM6.inc"
#else
# include "Os_Hal_Entry.inc"
#endif

  OS_HAL_ASM_ARM_CODE
  OS_HAL_ASM_CODE_SECTION(OS_CODE)
  OS_HAL_ASM_IMPORT(Os_Hal_IrqHandler2)
  OS_HAL_ASM_EXPORT(Os_Hal_IrqHandler1)
  OS_HAL_ASM_FUNCTION_BEGIN(Os_Hal_IrqHandler1)
  Os_Hal_IsrEntry_Interrupt_Gic_ASIMD Os_Hal_IrqHandler2
  OS_HAL_ASM_FUNCTION_END(Os_Hal_IrqHandler1)

  OS_HAL_ASM_IMPORT(_start)
  OS_HAL_ASM_CODE_SECTION(OS_EXCVEC_CORE0_CODE)
  OS_HAL_ASM_EXPORT(OsCfg_Hal_Core_OsCore0_ExceptionTable)
  OS_HAL_ASM_DEFINE_LABEL(OsCfg_Hal_Core_OsCore0_ExceptionTable)
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]

  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_0_Address)
  OS_HAL_ASM_DEFINE_WORD(_start)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_1_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UndefinedInstructionExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_2_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledSysCallExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_3_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_PrefetchAbortExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_4_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_DataAbortExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_5_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_6_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_IrqHandler1)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_0_Exception_7_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledExceptionEntry)

  OS_HAL_ASM_CODE_SECTION(OS_EXCVEC_CORE1_CODE)
  OS_HAL_ASM_EXPORT(OsCfg_Hal_Core_OsCore1_ExceptionTable)
  OS_HAL_ASM_DEFINE_LABEL(OsCfg_Hal_Core_OsCore1_ExceptionTable)
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]
  ldr pc,[pc,#0x18]

  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_0_Address)
  OS_HAL_ASM_DEFINE_WORD(_start)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_1_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UndefinedInstructionExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_2_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledSysCallExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_3_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_PrefetchAbortExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_4_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_DataAbortExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_5_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledExceptionEntry)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_6_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_IrqHandler1)
  OS_HAL_ASM_DEFINE_LABEL(Os_Hal_Core_1_Exception_7_Address)
  OS_HAL_ASM_DEFINE_WORD(Os_Hal_UnhandledExceptionEntry)

  OS_HAL_ASM_MODULE_END
