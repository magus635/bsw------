/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
#if defined COMM_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CODE_OPEN
# undef COMM_START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CODE_OPEN
#  error Using COMM_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CODE_OPEN
# undef COMM_STOP_SEC_CODE
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_16_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_16_OPEN
#  error Using COMM_STOP_SEC_CONST_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_16_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_32_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_32_OPEN
#  error Using COMM_STOP_SEC_CONST_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_32_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_64_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_64_OPEN
#  error Using COMM_STOP_SEC_CONST_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_64_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_8_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_8_OPEN
#  error Using COMM_STOP_SEC_CONST_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_8_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_CONST_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef COMM_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_CONST_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef COMM_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_16_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_16_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_32_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_32_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_64_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_64_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_8_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_8_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_CLEARED_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_16_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_16_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_32_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_32_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_64_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_64_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_8_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_8_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_CLEARED_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_FAST_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_FAST_NO_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_FAST_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_16_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_16_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_32_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_32_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_64_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_64_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_8_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_8_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_CLEARED_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_16_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_16_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_32_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_32_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_64_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_64_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_8_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_8_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_16_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_32_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_64_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_8_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_NO_INIT_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_16_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_16
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_16_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_16
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_32_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_32
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_32_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_32
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_64 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_64_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_64
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_64_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_64_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_64
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_8_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_8
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_8_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_8
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_BOOLEAN is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_BOOLEAN_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN
# undef MEMMAP_ERROR

#elif defined COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define COMM_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE_NO_INIT"
# pragma clang section data = ".MSR_VAR_SAVED_ZONE_INIT"
# undef COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef COMM_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
#  error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef COMM_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using ComM_START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define ComM_CODE_OPEN
# undef ComM_START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined ComM_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using ComM_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef ComM_CODE_OPEN
#  error Using ComM_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef ComM_CODE_OPEN
# undef ComM_STOP_SEC_CODE
# undef MEMMAP_ERROR

#elif defined ComM_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using ComM_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define ComM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef ComM_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using ComM_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef ComM_CONST_UNSPECIFIED_OPEN
#  error Using ComM_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef ComM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef ComM_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using ComM_START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define ComM_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef ComM_START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using ComM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef ComM_VAR_INIT_UNSPECIFIED_OPEN
#  error Using ComM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef ComM_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef ComM_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_START_SEC_VAR_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using ComM_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define ComM_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef ComM_START_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef ComM_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Using ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef ComM_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using ComM_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define ComM_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef ComM_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef ComM_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Using ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef ComM_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#endif

#ifdef COMM_START_SEC_CODE
# error Using COMM_START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CODE
# error Using COMM_STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_16
# error Using COMM_START_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_16
# error Using COMM_STOP_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_32
# error Using COMM_START_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_32
# error Using COMM_STOP_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_64
# error Using COMM_START_SEC_CONST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_64
# error Using COMM_STOP_SEC_CONST_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_8
# error Using COMM_START_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_8
# error Using COMM_STOP_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_BOOLEAN
# error Using COMM_START_SEC_CONST_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_BOOLEAN
# error Using COMM_STOP_SEC_CONST_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_CONST_UNSPECIFIED
# error Using COMM_START_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_CONST_UNSPECIFIED
# error Using COMM_STOP_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_16
# error Using COMM_START_SEC_VAR_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_16
# error Using COMM_STOP_SEC_VAR_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_32
# error Using COMM_START_SEC_VAR_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_32
# error Using COMM_STOP_SEC_VAR_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_64
# error Using COMM_START_SEC_VAR_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_64
# error Using COMM_STOP_SEC_VAR_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_8
# error Using COMM_START_SEC_VAR_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_8
# error Using COMM_STOP_SEC_VAR_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_BOOLEAN
# error Using COMM_START_SEC_VAR_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_BOOLEAN
# error Using COMM_STOP_SEC_VAR_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_CLEARED_UNSPECIFIED
# error Using COMM_START_SEC_VAR_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_16
# error Using COMM_START_SEC_VAR_FAST_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_16
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_32
# error Using COMM_START_SEC_VAR_FAST_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_32
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_64
# error Using COMM_START_SEC_VAR_FAST_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_64
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_8
# error Using COMM_START_SEC_VAR_FAST_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_8
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_BOOLEAN
# error Using COMM_START_SEC_VAR_FAST_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# error Using COMM_START_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_FAST_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_16
# error Using COMM_START_SEC_VAR_FAST_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_16
# error Using COMM_STOP_SEC_VAR_FAST_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_32
# error Using COMM_START_SEC_VAR_FAST_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_32
# error Using COMM_STOP_SEC_VAR_FAST_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_64
# error Using COMM_START_SEC_VAR_FAST_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_64
# error Using COMM_STOP_SEC_VAR_FAST_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_8
# error Using COMM_START_SEC_VAR_FAST_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_8
# error Using COMM_STOP_SEC_VAR_FAST_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_FAST_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_FAST_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_FAST_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_16
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_16
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_32
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_32
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_64
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_64
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_8
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_8
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_FAST_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_16
# error Using COMM_START_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_16
# error Using COMM_STOP_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_32
# error Using COMM_START_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_32
# error Using COMM_STOP_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_64
# error Using COMM_START_SEC_VAR_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_64
# error Using COMM_STOP_SEC_VAR_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_8
# error Using COMM_START_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_8
# error Using COMM_STOP_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_16
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_32
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_64
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_8
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# error Using COMM_START_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_NOCACHE_CLEARED_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_16
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_16
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_32
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_32
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_64
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_64
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_8
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_8
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_NOCACHE_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_16
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_32
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_64
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_8
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# error Using COMM_START_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_NOCACHE_SAVED_ZONE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_16
# error Using COMM_START_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_16
# error Using COMM_STOP_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_32
# error Using COMM_START_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_32
# error Using COMM_STOP_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_64
# error Using COMM_START_SEC_VAR_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_64
# error Using COMM_STOP_SEC_VAR_NO_INIT_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_8
# error Using COMM_START_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_8
# error Using COMM_STOP_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_BOOLEAN
# error Using COMM_START_SEC_VAR_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN
# error Using COMM_STOP_SEC_VAR_NO_INIT_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_16
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_16
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_32
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_32
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_64
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_64
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_64 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_8
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_8
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_BOOLEAN
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_BOOLEAN is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# error Using COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# error Using COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_START_SEC_CODE
# error Using ComM_START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_STOP_SEC_CODE
# error Using ComM_STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_START_SEC_CONST_UNSPECIFIED
# error Using ComM_START_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_STOP_SEC_CONST_UNSPECIFIED
# error Using ComM_STOP_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_START_SEC_VAR_INIT_UNSPECIFIED
# error Using ComM_START_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_STOP_SEC_VAR_INIT_UNSPECIFIED
# error Using ComM_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_START_SEC_VAR_NOINIT_UNSPECIFIED
# error Using ComM_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# error Using ComM_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using ComM_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using ComM_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in ComM_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
