#ifdef OS_START_SEC_INTVEC_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CODE_OPEN
# pragma clang section text = ".OS_INTVEC_CODE"
# undef OS_START_SEC_INTVEC_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CODE_OPEN
#  error Section OS_INTVEC_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_INTVEC_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_INTVEC_CORE0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CORE0_CODE_OPEN
# pragma clang section text = ".OS_INTVEC_CORE0_CODE"
# undef OS_START_SEC_INTVEC_CORE0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CORE0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CORE0_CODE_OPEN
#  error Section OS_INTVEC_CORE0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CORE0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_INTVEC_CORE0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_EXCVEC_CORE0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_EXCVEC_CORE0_CODE_OPEN
# pragma clang section text = ".OS_EXCVEC_CORE0_CODE"
# undef OS_START_SEC_EXCVEC_CORE0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_EXCVEC_CORE0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_EXCVEC_CORE0_CODE_OPEN
#  error Section OS_EXCVEC_CORE0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_EXCVEC_CORE0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_EXCVEC_CORE0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_INTVEC_CORE1_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CORE1_CODE_OPEN
# pragma clang section text = ".OS_INTVEC_CORE1_CODE"
# undef OS_START_SEC_INTVEC_CORE1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CORE1_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CORE1_CODE_OPEN
#  error Section OS_INTVEC_CORE1_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CORE1_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_INTVEC_CORE1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_EXCVEC_CORE1_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_EXCVEC_CORE1_CODE_OPEN
# pragma clang section text = ".OS_EXCVEC_CORE1_CODE"
# undef OS_START_SEC_EXCVEC_CORE1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_EXCVEC_CORE1_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_EXCVEC_CORE1_CODE_OPEN
#  error Section OS_EXCVEC_CORE1_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_EXCVEC_CORE1_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_EXCVEC_CORE1_CODE
# undef MEMMAP_ERROR
#endif


#ifdef OS_START_SEC_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_CONST"
# undef OS_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CONST_UNSPECIFIED_OPEN
#  error Section OS_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_INTVEC_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_INTVEC_CONST"
# undef OS_START_SEC_INTVEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CONST_UNSPECIFIED_OPEN
#  error Section OS_INTVEC_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_INTVEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE0_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_CORE0_CONST"
# undef OS_START_SEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE0_CONST_UNSPECIFIED_OPEN
#  error Section OS_CORE0_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_INTVEC_CORE0_CONST"
# undef OS_START_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CORE0_CONST_UNSPECIFIED_OPEN
#  error Section OS_INTVEC_CORE0_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_EXCVEC_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_EXCVEC_CORE0_CONST"
# undef OS_START_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_EXCVEC_CORE0_CONST_UNSPECIFIED_OPEN
#  error Section OS_EXCVEC_CORE0_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_EXCVEC_CORE0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE1_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_CORE1_CONST"
# undef OS_START_SEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE1_CONST_UNSPECIFIED_OPEN
#  error Section OS_CORE1_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_INTVEC_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_INTVEC_CORE1_CONST"
# undef OS_START_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_INTVEC_CORE1_CONST_UNSPECIFIED_OPEN
#  error Section OS_INTVEC_CORE1_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_INTVEC_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_EXCVEC_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_EXCVEC_CORE1_CONST"
# undef OS_START_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_EXCVEC_CORE1_CONST_UNSPECIFIED_OPEN
#  error Section OS_EXCVEC_CORE1_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_EXCVEC_CORE1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif


#ifdef OS_START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_VAR_NOCACHE"
# undef OS_START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE0_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT"
# undef OS_START_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_CORESTATUS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef OS_START_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE0_VAR_FAST_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE0_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR_NOCACHE"
# undef OS_START_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_PUBLIC_CORE0_VAR_NOINIT"
# undef OS_START_SEC_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_PUBLIC_CORE0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_BARRIER_CORE0_VAR_NOCACHE_NOINIT"
# undef OS_START_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_BARRIER_CORE0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE1_VAR_NOINIT"
# pragma clang section data = ".OS_CORE1_VAR"
# undef OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE1_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT"
# undef OS_START_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_CORESTATUS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE1_VAR_NOINIT"
# pragma clang section data = ".OS_CORE1_VAR"
# undef OS_START_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE1_VAR_FAST_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE1_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_CORE1_VAR_NOCACHE"
# undef OS_START_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_PUBLIC_CORE1_VAR_NOINIT"
# undef OS_START_SEC_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_PUBLIC_CORE1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_BARRIER_CORE1_VAR_NOCACHE_NOINIT"
# undef OS_START_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_BARRIER_CORE1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT"
# undef OS_START_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef OS_STOP_SEC_CORESHARED_0X00000003_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

