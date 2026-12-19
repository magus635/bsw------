/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
# undef MEMMAP_ERROR
#if defined PORT_START_SEC_CODE_ASIL_D_GLOBAL
# ifdef MEMMAP_SECTION_OPEN
#  error Using PORT_START_SEC_CODE_ASIL_D_GLOBAL is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define PORT_CODE_ASIL_D_GLOBAL_OPEN
# undef PORT_START_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#elif defined PORT_STOP_SEC_CODE_ASIL_D_GLOBAL
# ifndef MEMMAP_SECTION_OPEN
#  error Using PORT_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef PORT_CODE_ASIL_D_GLOBAL_OPEN
#  error Using PORT_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as the corresponding memory section has not been opened.
# endif
# undef PORT_CODE_ASIL_D_GLOBAL_OPEN
# undef PORT_STOP_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#elif defined PORT_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifdef MEMMAP_SECTION_OPEN
#  error Using PORT_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define PORT_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef PORT_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#elif defined PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# ifndef MEMMAP_SECTION_OPEN
#  error Using PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef PORT_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
#  error Using PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as the corresponding memory section has not been opened.
# endif
# undef PORT_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# undef MEMMAP_ERROR

#endif

#ifdef PORT_START_SEC_CODE_ASIL_D_GLOBAL
# error Using PORT_START_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef PORT_STOP_SEC_CODE_ASIL_D_GLOBAL
# error Using PORT_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef PORT_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using PORT_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE
# error Using PORT_STOP_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in Port_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
