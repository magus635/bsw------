/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#if defined START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CODE_OPEN
# undef START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CODE_OPEN
#  error Using STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CODE_OPEN
# undef STOP_SEC_CODE
# undef MEMMAP_ERROR

#elif defined START_SEC_CODE_FAST
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CODE_FAST is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CODE_OPEN
# undef START_SEC_CODE_FAST
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CODE_FAST
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CODE_FAST is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CODE_OPEN
#  error Using STOP_SEC_CODE_FAST is not possible as the corresponding memory section has not been opened.
# endif
# undef CODE_OPEN
# undef STOP_SEC_CODE_FAST
# undef MEMMAP_ERROR

#elif defined START_SEC_CODE_ISR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CODE_ISR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CODE_OPEN
# undef START_SEC_CODE_ISR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CODE_ISR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CODE_ISR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CODE_OPEN
#  error Using STOP_SEC_CODE_ISR is not possible as the corresponding memory section has not been opened.
# endif
# undef CODE_OPEN
# undef STOP_SEC_CODE_ISR
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_64
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_16
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_32
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_64
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_8
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_FAST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_FAST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_FAST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_FAST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_FAST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_PBCFG is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef START_SEC_CONST_PBCFG
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_PBCFG
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_PBCFG_GLOBALROOT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_PBCFG_GLOBALROOT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define CONST_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef START_SEC_PBCFG_GLOBALROOT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_PBCFG_GLOBALROOT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_PBCFG_GLOBALROOT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CONST_OPEN
#  error Using STOP_SEC_PBCFG_GLOBALROOT is not possible as the corresponding memory section has not been opened.
# endif
# undef CONST_OPEN
# pragma clang section rodata = ""
# undef STOP_SEC_PBCFG_GLOBALROOT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NOINIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NOINIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NOINIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NOINIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NOINIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NOINIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NOINIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NOINIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NOINIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NOINIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NOINIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NOINIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_ZERO_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_ZERO_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_ZERO_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_ZERO_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_ZERO_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_ZERO_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_ZERO_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_ZERO_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_ZERO_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_ZERO_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_ZERO_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_ZERO_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NOINIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NOINIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NOINIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NOINIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NOINIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NOINIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NOINIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NOINIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NOINIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NOINIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NOINIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NOINIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_ZERO_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_ZERO_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_ZERO_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOINIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOINIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOINIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOINIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOINIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOINIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOINIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOINIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOINIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOINIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOINIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOINIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOINIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOINIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOINIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOINIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOINIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOINIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOINIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOINIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOINIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_PTR
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_PTR is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_PTR
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_PTR is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_PTR is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_PTR
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_PBCFG is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_PBCFG_VAR_NO_INIT"
# pragma clang section data = ".MSR_PBCFG_VAR"
# undef START_SEC_VAR_PBCFG
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_PBCFG
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_ZERO_INIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_ZERO_INIT_16BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_ZERO_INIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_ZERO_INIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_ZERO_INIT_32BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_ZERO_INIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_ZERO_INIT_64BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_ZERO_INIT_64BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_ZERO_INIT_64BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_64BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_64BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_ZERO_INIT_64BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_ZERO_INIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_ZERO_INIT_8BIT is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_ZERO_INIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR

#elif defined START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define VAR_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef VAR_OPEN
#  error Using STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef VAR_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#endif
#ifdef MEMMAP_ERROR
# include "Os_MemMap.h"
#endif

#ifdef START_SEC_CODE
# error Using START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CODE
# error Using STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CODE_FAST
# error Using START_SEC_CODE_FAST is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CODE_FAST
# error Using STOP_SEC_CODE_FAST is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CODE_ISR
# error Using START_SEC_CODE_ISR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CODE_ISR
# error Using STOP_SEC_CODE_ISR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST
# error Using START_SEC_CONST is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST
# error Using STOP_SEC_CONST is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_16
# error Using START_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_16
# error Using STOP_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_16BIT
# error Using START_SEC_CONST_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_16BIT
# error Using STOP_SEC_CONST_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_32
# error Using START_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_32
# error Using STOP_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_32BIT
# error Using START_SEC_CONST_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_32BIT
# error Using STOP_SEC_CONST_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_64
# error Using START_SEC_CONST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_64
# error Using STOP_SEC_CONST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_64BIT
# error Using START_SEC_CONST_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_64BIT
# error Using STOP_SEC_CONST_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_8
# error Using START_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_8
# error Using STOP_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_8BIT
# error Using START_SEC_CONST_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_8BIT
# error Using STOP_SEC_CONST_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_16
# error Using START_SEC_CONST_FAST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_16
# error Using STOP_SEC_CONST_FAST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_16BIT
# error Using START_SEC_CONST_FAST_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_16BIT
# error Using STOP_SEC_CONST_FAST_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_32
# error Using START_SEC_CONST_FAST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_32
# error Using STOP_SEC_CONST_FAST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_32BIT
# error Using START_SEC_CONST_FAST_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_32BIT
# error Using STOP_SEC_CONST_FAST_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_64
# error Using START_SEC_CONST_FAST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_64
# error Using STOP_SEC_CONST_FAST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_64BIT
# error Using START_SEC_CONST_FAST_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_64BIT
# error Using STOP_SEC_CONST_FAST_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_8
# error Using START_SEC_CONST_FAST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_8
# error Using STOP_SEC_CONST_FAST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_8BIT
# error Using START_SEC_CONST_FAST_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_8BIT
# error Using STOP_SEC_CONST_FAST_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_PTR
# error Using START_SEC_CONST_FAST_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_PTR
# error Using STOP_SEC_CONST_FAST_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_FAST_UNSPECIFIED
# error Using START_SEC_CONST_FAST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_FAST_UNSPECIFIED
# error Using STOP_SEC_CONST_FAST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_PBCFG
# error Using START_SEC_CONST_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_PBCFG
# error Using STOP_SEC_CONST_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_PTR
# error Using START_SEC_CONST_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_PTR
# error Using STOP_SEC_CONST_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_CONST_UNSPECIFIED
# error Using START_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_CONST_UNSPECIFIED
# error Using STOP_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_PBCFG_GLOBALROOT
# error Using START_SEC_PBCFG_GLOBALROOT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_PBCFG_GLOBALROOT
# error Using STOP_SEC_PBCFG_GLOBALROOT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR
# error Using START_SEC_VAR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR
# error Using STOP_SEC_VAR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_16
# error Using START_SEC_VAR_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_16
# error Using STOP_SEC_VAR_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_32
# error Using START_SEC_VAR_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_32
# error Using STOP_SEC_VAR_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_64
# error Using START_SEC_VAR_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_64
# error Using STOP_SEC_VAR_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_8
# error Using START_SEC_VAR_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_8
# error Using STOP_SEC_VAR_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_PTR
# error Using START_SEC_VAR_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_PTR
# error Using STOP_SEC_VAR_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_CLEARED_UNSPECIFIED
# error Using START_SEC_VAR_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_CLEARED_UNSPECIFIED
# error Using STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_16
# error Using START_SEC_VAR_FAST_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_16
# error Using STOP_SEC_VAR_FAST_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_32
# error Using START_SEC_VAR_FAST_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_32
# error Using STOP_SEC_VAR_FAST_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_64
# error Using START_SEC_VAR_FAST_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_64
# error Using STOP_SEC_VAR_FAST_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_8
# error Using START_SEC_VAR_FAST_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_8
# error Using STOP_SEC_VAR_FAST_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_PTR
# error Using START_SEC_VAR_FAST_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_PTR
# error Using STOP_SEC_VAR_FAST_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# error Using START_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# error Using STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_16
# error Using START_SEC_VAR_FAST_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_16
# error Using STOP_SEC_VAR_FAST_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_16BIT
# error Using START_SEC_VAR_FAST_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_16BIT
# error Using STOP_SEC_VAR_FAST_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_32
# error Using START_SEC_VAR_FAST_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_32
# error Using STOP_SEC_VAR_FAST_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_32BIT
# error Using START_SEC_VAR_FAST_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_32BIT
# error Using STOP_SEC_VAR_FAST_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_64
# error Using START_SEC_VAR_FAST_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_64
# error Using STOP_SEC_VAR_FAST_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_64BIT
# error Using START_SEC_VAR_FAST_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_64BIT
# error Using STOP_SEC_VAR_FAST_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_8
# error Using START_SEC_VAR_FAST_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_8
# error Using STOP_SEC_VAR_FAST_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_8BIT
# error Using START_SEC_VAR_FAST_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_8BIT
# error Using STOP_SEC_VAR_FAST_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_PTR
# error Using START_SEC_VAR_FAST_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_PTR
# error Using STOP_SEC_VAR_FAST_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_INIT_UNSPECIFIED
# error Using START_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NOINIT_16BIT
# error Using START_SEC_VAR_FAST_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NOINIT_16BIT
# error Using STOP_SEC_VAR_FAST_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NOINIT_32BIT
# error Using START_SEC_VAR_FAST_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NOINIT_32BIT
# error Using STOP_SEC_VAR_FAST_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NOINIT_64BIT
# error Using START_SEC_VAR_FAST_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NOINIT_64BIT
# error Using STOP_SEC_VAR_FAST_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NOINIT_8BIT
# error Using START_SEC_VAR_FAST_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NOINIT_8BIT
# error Using STOP_SEC_VAR_FAST_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# error Using START_SEC_VAR_FAST_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED
# error Using STOP_SEC_VAR_FAST_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_16
# error Using START_SEC_VAR_FAST_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_16
# error Using STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_32
# error Using START_SEC_VAR_FAST_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_32
# error Using STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_64
# error Using START_SEC_VAR_FAST_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_64
# error Using STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_8
# error Using START_SEC_VAR_FAST_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_8
# error Using STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_PTR
# error Using START_SEC_VAR_FAST_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_PTR
# error Using STOP_SEC_VAR_FAST_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_ZERO_INIT_16BIT
# error Using START_SEC_VAR_FAST_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_ZERO_INIT_16BIT
# error Using STOP_SEC_VAR_FAST_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_ZERO_INIT_32BIT
# error Using START_SEC_VAR_FAST_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_ZERO_INIT_32BIT
# error Using STOP_SEC_VAR_FAST_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_ZERO_INIT_64BIT
# error Using START_SEC_VAR_FAST_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_ZERO_INIT_64BIT
# error Using STOP_SEC_VAR_FAST_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_ZERO_INIT_8BIT
# error Using START_SEC_VAR_FAST_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_ZERO_INIT_8BIT
# error Using STOP_SEC_VAR_FAST_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_FAST_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_16
# error Using START_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_16
# error Using STOP_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_16BIT
# error Using START_SEC_VAR_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_16BIT
# error Using STOP_SEC_VAR_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_32
# error Using START_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_32
# error Using STOP_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_32BIT
# error Using START_SEC_VAR_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_32BIT
# error Using STOP_SEC_VAR_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_64
# error Using START_SEC_VAR_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_64
# error Using STOP_SEC_VAR_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_64BIT
# error Using START_SEC_VAR_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_64BIT
# error Using STOP_SEC_VAR_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_8
# error Using START_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_8
# error Using STOP_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_8BIT
# error Using START_SEC_VAR_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_8BIT
# error Using STOP_SEC_VAR_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_PTR
# error Using START_SEC_VAR_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_PTR
# error Using STOP_SEC_VAR_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_INIT_UNSPECIFIED
# error Using START_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_16
# error Using START_SEC_VAR_NOCACHE_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_16
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_32
# error Using START_SEC_VAR_NOCACHE_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_32
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_64
# error Using START_SEC_VAR_NOCACHE_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_64
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_8
# error Using START_SEC_VAR_NOCACHE_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_8
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_PTR
# error Using START_SEC_VAR_NOCACHE_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_PTR
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# error Using START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# error Using STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_16
# error Using START_SEC_VAR_NOCACHE_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_16
# error Using STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_16BIT
# error Using START_SEC_VAR_NOCACHE_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_16BIT
# error Using STOP_SEC_VAR_NOCACHE_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_32
# error Using START_SEC_VAR_NOCACHE_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_32
# error Using STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_32BIT
# error Using START_SEC_VAR_NOCACHE_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_32BIT
# error Using STOP_SEC_VAR_NOCACHE_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_64
# error Using START_SEC_VAR_NOCACHE_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_64
# error Using STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_64BIT
# error Using START_SEC_VAR_NOCACHE_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_64BIT
# error Using STOP_SEC_VAR_NOCACHE_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_8
# error Using START_SEC_VAR_NOCACHE_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_8
# error Using STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_8BIT
# error Using START_SEC_VAR_NOCACHE_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_8BIT
# error Using STOP_SEC_VAR_NOCACHE_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_PTR
# error Using START_SEC_VAR_NOCACHE_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_PTR
# error Using STOP_SEC_VAR_NOCACHE_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# error Using START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NOINIT_16BIT
# error Using START_SEC_VAR_NOCACHE_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NOINIT_16BIT
# error Using STOP_SEC_VAR_NOCACHE_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NOINIT_32BIT
# error Using START_SEC_VAR_NOCACHE_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NOINIT_32BIT
# error Using STOP_SEC_VAR_NOCACHE_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NOINIT_64BIT
# error Using START_SEC_VAR_NOCACHE_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NOINIT_64BIT
# error Using STOP_SEC_VAR_NOCACHE_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NOINIT_8BIT
# error Using START_SEC_VAR_NOCACHE_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NOINIT_8BIT
# error Using STOP_SEC_VAR_NOCACHE_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# error Using START_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NOCACHE_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_16
# error Using START_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_16
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_32
# error Using START_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_32
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_64
# error Using START_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_64
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_8
# error Using START_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_8
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_PTR
# error Using START_SEC_VAR_NOCACHE_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_PTR
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# error Using START_SEC_VAR_NOCACHE_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT
# error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# error Using START_SEC_VAR_NOCACHE_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT
# error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# error Using START_SEC_VAR_NOCACHE_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT
# error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# error Using START_SEC_VAR_NOCACHE_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT
# error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOINIT_16BIT
# error Using START_SEC_VAR_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOINIT_16BIT
# error Using STOP_SEC_VAR_NOINIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOINIT_32BIT
# error Using START_SEC_VAR_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOINIT_32BIT
# error Using STOP_SEC_VAR_NOINIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOINIT_64BIT
# error Using START_SEC_VAR_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOINIT_64BIT
# error Using STOP_SEC_VAR_NOINIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOINIT_8BIT
# error Using START_SEC_VAR_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOINIT_8BIT
# error Using STOP_SEC_VAR_NOINIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NOINIT_UNSPECIFIED
# error Using START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NOINIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_16
# error Using START_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_16
# error Using STOP_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_32
# error Using START_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_32
# error Using STOP_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_64
# error Using START_SEC_VAR_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_64
# error Using STOP_SEC_VAR_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_8
# error Using START_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_8
# error Using STOP_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_PTR
# error Using START_SEC_VAR_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_PTR
# error Using STOP_SEC_VAR_NO_INIT_PTR is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_PBCFG
# error Using START_SEC_VAR_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_PBCFG
# error Using STOP_SEC_VAR_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_ZERO_INIT_16BIT
# error Using START_SEC_VAR_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_ZERO_INIT_16BIT
# error Using STOP_SEC_VAR_ZERO_INIT_16BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_ZERO_INIT_32BIT
# error Using START_SEC_VAR_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_ZERO_INIT_32BIT
# error Using STOP_SEC_VAR_ZERO_INIT_32BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_ZERO_INIT_64BIT
# error Using START_SEC_VAR_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_ZERO_INIT_64BIT
# error Using STOP_SEC_VAR_ZERO_INIT_64BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_ZERO_INIT_8BIT
# error Using START_SEC_VAR_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_ZERO_INIT_8BIT
# error Using STOP_SEC_VAR_ZERO_INIT_8BIT is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
