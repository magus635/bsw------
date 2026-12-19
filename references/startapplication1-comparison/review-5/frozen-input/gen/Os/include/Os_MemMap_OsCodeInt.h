#ifdef OS_START_SEC_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CODE_OPEN
# pragma clang section text = ".OS_CODE"
# undef OS_START_SEC_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CODE_OPEN
#  error Section OS_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_CODE
# undef MEMMAP_ERROR
#endif

