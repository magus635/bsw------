/* AUTOSAR BSW Configurator generated Memory Mapping header (no include guard by design) */
#ifndef MICROSAR_DISABLE_MEMMAP
# define MEMMAP_ERROR
#if defined CANTRCV_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CODE is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CODE_OPEN
# pragma clang section text = ".MSR_CODE"
# undef CANTRCV_START_SEC_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CODE_OPEN
#  error Using CANTRCV_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CODE_OPEN
# pragma clang section text = ""
# undef CANTRCV_STOP_SEC_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_APPL_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_APPL_CODE is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_APPL_CODE_OPEN
# pragma clang section text = ".MSR_CODE"
# undef CANTRCV_START_SEC_APPL_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_APPL_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_APPL_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_APPL_CODE_OPEN
#  error Using CANTRCV_STOP_SEC_APPL_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_APPL_CODE_OPEN
# pragma clang section text = ""
# undef CANTRCV_STOP_SEC_APPL_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_STARTUP_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_STARTUP_CODE is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_STARTUP_CODE_OPEN
# pragma clang section text = ".MSR_CODE"
# undef CANTRCV_START_SEC_STARTUP_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_STARTUP_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_STARTUP_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_STARTUP_CODE_OPEN
#  error Using CANTRCV_STOP_SEC_STARTUP_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_STARTUP_CODE_OPEN
# pragma clang section text = ""
# undef CANTRCV_STOP_SEC_STARTUP_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_RAM_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_RAM_CODE is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_RAM_CODE_OPEN
# pragma clang section text = ".MSR_CODE"
# undef CANTRCV_START_SEC_RAM_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_RAM_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_RAM_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_RAM_CODE_OPEN
#  error Using CANTRCV_STOP_SEC_RAM_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_RAM_CODE_OPEN
# pragma clang section text = ""
# undef CANTRCV_STOP_SEC_RAM_CODE
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_8_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_8_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_8_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_16_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_16_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_16_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_32_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_32_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_32_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_64 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_64_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_64_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_64_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_8BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_8BIT_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_8BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_8BIT_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_8BIT_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_8BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_16BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_16BIT_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_16BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_16BIT_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_16BIT_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_16BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_32BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_32BIT_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_32BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_32BIT_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_32BIT_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_32BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CANTRCV_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_CONST_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_CONST_PBCFG is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_CONST_PBCFG_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef CANTRCV_START_SEC_CONST_PBCFG
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_CONST_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_CONST_PBCFG_OPEN
#  error Using CANTRCV_STOP_SEC_CONST_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_CONST_PBCFG_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_CONST_PBCFG
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_PBCFG is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_PBCFG_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef CANTRCV_START_SEC_PBCFG
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_PBCFG_OPEN
#  error Using CANTRCV_STOP_SEC_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_PBCFG_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_PBCFG
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_PBCFG_ROOT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_PBCFG_ROOT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_PBCFG_ROOT_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef CANTRCV_START_SEC_PBCFG_ROOT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_PBCFG_ROOT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_PBCFG_ROOT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_PBCFG_ROOT_OPEN
#  error Using CANTRCV_STOP_SEC_PBCFG_ROOT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_PBCFG_ROOT_OPEN
# pragma clang section rodata = ""
# undef CANTRCV_STOP_SEC_PBCFG_ROOT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_8_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_16_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_32_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_64 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_64_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_64_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_8BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_8BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_8BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_8BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_8BIT_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_8BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_16BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_16BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_16BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_16BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_16BIT_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_16BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_32BIT
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_32BIT is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_32BIT
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_32BIT is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_32BIT_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_32BIT is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_64 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_64_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_64_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_64_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NO_INIT_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOCACHE_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOCACHE_NO_INIT_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOCACHE_NO_INIT_8_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOCACHE_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOCACHE_NO_INIT_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOCACHE_NO_INIT_16_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOCACHE_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOCACHE_NO_INIT_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOCACHE_NO_INIT_32_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CANTRCV_START_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_NOCACHE_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_NOCACHE_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_8_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_8_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_16_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_16_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_32_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_32_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_64 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_64_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_64_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_64_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_BOOLEAN_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_CLEARED_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_CLEARED_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_CLEARED"
# undef CANTRCV_START_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_CLEARED_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_CLEARED_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_CLEARED_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_CLEARED_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_8_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_8_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_16_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_16_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_32_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_32_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_64
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_64 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_64_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_64
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_64 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_64_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_64 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_64_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_64
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_BOOLEAN_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_BOOLEAN_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_INIT_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_ZERO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_ZERO_INIT_8 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_ZERO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CANTRCV_START_SEC_VAR_ZERO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_ZERO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_ZERO_INIT_8_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_ZERO_INIT_8_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_ZERO_INIT_8
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_ZERO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_ZERO_INIT_16 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_ZERO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CANTRCV_START_SEC_VAR_ZERO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_ZERO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_ZERO_INIT_16_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_ZERO_INIT_16_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_ZERO_INIT_16
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_ZERO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_ZERO_INIT_32 is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_ZERO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CANTRCV_START_SEC_VAR_ZERO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_ZERO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_ZERO_INIT_32_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_ZERO_INIT_32_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_ZERO_INIT_32
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_ZERO_INIT_BOOLEAN
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_ZERO_INIT_BOOLEAN is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CANTRCV_START_SEC_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_ZERO_INIT_BOOLEAN
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_BOOLEAN is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_ZERO_INIT_BOOLEAN_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_BOOLEAN is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CANTRCV_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_SAVED_ZONE"
# undef CANTRCV_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
#  error Using CANTRCV_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_VAR_SAVED_ZONE0_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CANTRCV_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CANTRCV_START_SEC_APPL_DATA
# ifdef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_START_SEC_APPL_DATA is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CANTRCV_APPL_DATA_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CANTRCV_START_SEC_APPL_DATA
# undef MEMMAP_ERROR
#elif defined CANTRCV_STOP_SEC_APPL_DATA
# ifndef MEMMAP_SECTION_OPEN
#  error Using CANTRCV_STOP_SEC_APPL_DATA is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CANTRCV_APPL_DATA_OPEN
#  error Using CANTRCV_STOP_SEC_APPL_DATA is not possible as the corresponding memory section has not been opened.
# endif
# undef CANTRCV_APPL_DATA_OPEN
# pragma clang section data = ""
# undef CANTRCV_STOP_SEC_APPL_DATA
# undef MEMMAP_ERROR
#elif defined CanTrcv_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_START_SEC_CODE is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CanTrcv_CODE_OPEN
# pragma clang section text = ".MSR_CODE"
# undef CanTrcv_START_SEC_CODE
# undef MEMMAP_ERROR
#elif defined CanTrcv_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CanTrcv_CODE_OPEN
#  error Using CanTrcv_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef CanTrcv_CODE_OPEN
# pragma clang section text = ""
# undef CanTrcv_STOP_SEC_CODE
# undef MEMMAP_ERROR
#elif defined CanTrcv_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CanTrcv_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef CanTrcv_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CanTrcv_CONST_UNSPECIFIED_OPEN
#  error Using CanTrcv_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CanTrcv_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef CanTrcv_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_START_SEC_VAR_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CanTrcv_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NOINIT"
# undef CanTrcv_START_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CanTrcv_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CanTrcv_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CanTrcv_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CanTrcv_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section data = ".MSR_VAR_INIT"
# undef CanTrcv_START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CanTrcv_VAR_INIT_UNSPECIFIED_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CanTrcv_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section data = ""
# undef CanTrcv_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened.
# endif
# define MEMMAP_SECTION_OPEN
# define CanTrcv_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_ZERO_INIT"
# undef CanTrcv_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#elif defined CanTrcv_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef CanTrcv_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Using CanTrcv_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef CanTrcv_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# undef CanTrcv_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif /* section match */
#ifdef MEMMAP_ERROR
# error "Error in CanTrcv_MemMap.h: MemMap section not mapped"
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
