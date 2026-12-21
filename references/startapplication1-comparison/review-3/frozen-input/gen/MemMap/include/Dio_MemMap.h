/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
# undef MEMMAP_ERROR
#if defined DIO_START_SEC_CODE_ASIL_D_GLOBAL
# ifdef MEMMAP_SECTION_OPEN
#  error Using DIO_START_SEC_CODE_ASIL_D_GLOBAL is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DIO_CODE_ASIL_D_GLOBAL_OPEN
# undef DIO_START_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#elif defined DIO_STOP_SEC_CODE_ASIL_D_GLOBAL
# ifndef MEMMAP_SECTION_OPEN
#  error Using DIO_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DIO_CODE_ASIL_D_GLOBAL_OPEN
#  error Using DIO_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as the corresponding memory section has not been opened.
# endif
# undef DIO_CODE_ASIL_D_GLOBAL_OPEN
# undef DIO_STOP_SEC_CODE_ASIL_D_GLOBAL
# undef MEMMAP_ERROR

#endif

#ifdef DIO_START_SEC_CODE_ASIL_D_GLOBAL
# error Using DIO_START_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DIO_STOP_SEC_CODE_ASIL_D_GLOBAL
# error Using DIO_STOP_SEC_CODE_ASIL_D_GLOBAL is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in Dio_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
