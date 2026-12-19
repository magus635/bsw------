/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
#if defined E2E_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using E2E_START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define E2E_CODE_OPEN
# undef E2E_START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined E2E_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using E2E_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef E2E_CODE_OPEN
#  error Using E2E_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef E2E_CODE_OPEN
# undef E2E_STOP_SEC_CODE
# undef MEMMAP_ERROR

#endif

#ifdef E2E_START_SEC_CODE
# error Using E2E_START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef E2E_STOP_SEC_CODE
# error Using E2E_STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in E2E_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
