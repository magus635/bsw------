/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
#if defined BASETIMER_START_SEC_CODE_ASIL_D_GLOBAL
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CODE_ASIL_D_GLOBAL is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CODE_ASIL_D_GLOBAL_OPEN
# undef BASETIMER_START_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CODE_ASIL_D_GLOBAL_OPEN
#  error Using BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CODE_ASIL_D_GLOBAL_OPEN
# undef BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONST_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONST_ASIL_D_CORE0_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONST_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONST_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONST_ASIL_D_CORE1_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONST_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONST_ASIL_D_CORE2_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONST_ASIL_D_CORE2_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONST_ASIL_D_CORE2_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONST_ASIL_D_CORE3_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONST_ASIL_D_CORE3_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONST_ASIL_D_CORE3_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_CONST_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef BASETIMER_START_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_CONST_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_CONST_ASIL_D_GLOBAL_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#elif defined BASETIMER_START_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifdef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_START_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define BASETIMER_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef BASETIMER_START_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#elif defined BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifndef MEMMAP_SECTION_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef BASETIMER_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
#  error Using BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as the corresponding memory section has not been opened.
# endif
# undef BASETIMER_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#endif

#ifdef BASETIMER_START_SEC_CODE_ASIL_D_GLOBAL
# error Using BASETIMER_START_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL
# error Using BASETIMER_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE2_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONST_ASIL_D_CORE3_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# error Using BASETIMER_START_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_CONST_ASIL_D_GLOBAL_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE1_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE2_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED
# error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_CORE3_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using BASETIMER_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using BASETIMER_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_START_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using BASETIMER_START_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using BASETIMER_STOP_SEC_VAR_INIT_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in Basetimer_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
