/* Memory mapping is deliberately re-evaluated for each inclusion. */
#ifndef MICROSAR_DISABLE_MEMMAP
#define MEMMAP_ERROR
#if defined DCM_START_SEC_APPL_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_APPL_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_APPL_CODE_OPEN
# undef DCM_START_SEC_APPL_CODE
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_APPL_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_APPL_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_APPL_CODE_OPEN
#  error Using DCM_STOP_SEC_APPL_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_APPL_CODE_OPEN
# undef DCM_STOP_SEC_APPL_CODE
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CALIB_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CALIB_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CALIB_16_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CALIB_16
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CALIB_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CALIB_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CALIB_16_OPEN
#  error Using DCM_STOP_SEC_CALIB_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CALIB_16_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CALIB_16
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CALIB_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CALIB_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CALIB_32_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CALIB_32
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CALIB_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CALIB_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CALIB_32_OPEN
#  error Using DCM_STOP_SEC_CALIB_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CALIB_32_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CALIB_32
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CALIB_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CALIB_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CALIB_8_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CALIB_8
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CALIB_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CALIB_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CALIB_8_OPEN
#  error Using DCM_STOP_SEC_CALIB_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CALIB_8_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CALIB_8
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CALIB_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CALIB_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CALIB_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CALIB_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CALIB_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CALIB_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CALIB_UNSPECIFIED_OPEN
#  error Using DCM_STOP_SEC_CALIB_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CALIB_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CALIB_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CALLOUT_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CALLOUT_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CALLOUT_CODE_OPEN
# undef DCM_START_SEC_CALLOUT_CODE
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CALLOUT_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CALLOUT_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CALLOUT_CODE_OPEN
#  error Using DCM_STOP_SEC_CALLOUT_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CALLOUT_CODE_OPEN
# undef DCM_STOP_SEC_CALLOUT_CODE
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CODE_OPEN
# undef DCM_START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CODE_OPEN
#  error Using DCM_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CODE_OPEN
# undef DCM_STOP_SEC_CODE
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CONST_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CONST_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CONST_16_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CONST_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CONST_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CONST_16_OPEN
#  error Using DCM_STOP_SEC_CONST_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CONST_16_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CONST_16
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CONST_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CONST_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CONST_32_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CONST_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CONST_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CONST_32_OPEN
#  error Using DCM_STOP_SEC_CONST_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CONST_32_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CONST_32
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CONST_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CONST_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CONST_8_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CONST_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CONST_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CONST_8_OPEN
#  error Using DCM_STOP_SEC_CONST_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CONST_8_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CONST_8
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef DCM_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_CONST_UNSPECIFIED_OPEN
#  error Using DCM_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_PBCFG is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_PBCFG_OPEN
# pragma clang section rodata = ".MSR_PBCFG_CONST"
# undef DCM_START_SEC_PBCFG
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_PBCFG_OPEN
#  error Using DCM_STOP_SEC_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_PBCFG_OPEN
# pragma clang section rodata = ""
# undef DCM_STOP_SEC_PBCFG
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_INIT_16_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_INIT_16
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_INIT_32_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_INIT_32
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_INIT_8_OPEN
#  error Using DCM_STOP_SEC_VAR_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_INIT_8
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_NO_INIT_16
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_NO_INIT_16 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_NO_INIT_16
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_16 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_NO_INIT_16_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_16 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_NO_INIT_16_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_NO_INIT_16
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_NO_INIT_32
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_NO_INIT_32 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_NO_INIT_32
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_32 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_NO_INIT_32_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_32 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_NO_INIT_32_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_NO_INIT_32
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_NO_INIT_8
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_NO_INIT_8 is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_NO_INIT_8
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_8 is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_NO_INIT_8_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_8 is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_NO_INIT_8_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_NO_INIT_8
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".MSR_VAR_NO_INIT"
# pragma clang section data = ".MSR_VAR_INIT"
# undef DCM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_NO_INIT_UNSPECIFIED_OPEN
#  error Using DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_NO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined DCM_START_SEC_VAR_PBCFG
# ifdef MEMMAP_SECTION_OPEN
#  error Using DCM_START_SEC_VAR_PBCFG is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define DCM_VAR_PBCFG_OPEN
# pragma clang section bss = ".MSR_PBCFG_VAR_NO_INIT"
# pragma clang section data = ".MSR_PBCFG_VAR"
# undef DCM_START_SEC_VAR_PBCFG
# undef MEMMAP_ERROR

#elif defined DCM_STOP_SEC_VAR_PBCFG
# ifndef MEMMAP_SECTION_OPEN
#  error Using DCM_STOP_SEC_VAR_PBCFG is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef DCM_VAR_PBCFG_OPEN
#  error Using DCM_STOP_SEC_VAR_PBCFG is not possible as the corresponding memory section has not been opened.
# endif
# undef DCM_VAR_PBCFG_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef DCM_STOP_SEC_VAR_PBCFG
# undef MEMMAP_ERROR

#elif defined Dcm_START_SEC_CODE
# ifdef MEMMAP_SECTION_OPEN
#  error Using Dcm_START_SEC_CODE is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define Dcm_CODE_OPEN
# undef Dcm_START_SEC_CODE
# undef MEMMAP_ERROR

#elif defined Dcm_STOP_SEC_CODE
# ifndef MEMMAP_SECTION_OPEN
#  error Using Dcm_STOP_SEC_CODE is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef Dcm_CODE_OPEN
#  error Using Dcm_STOP_SEC_CODE is not possible as the corresponding memory section has not been opened.
# endif
# undef Dcm_CODE_OPEN
# undef Dcm_STOP_SEC_CODE
# undef MEMMAP_ERROR

#elif defined Dcm_START_SEC_CONST_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using Dcm_START_SEC_CONST_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define Dcm_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".MSR_CONST"
# undef Dcm_START_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_STOP_SEC_CONST_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using Dcm_STOP_SEC_CONST_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef Dcm_CONST_UNSPECIFIED_OPEN
#  error Using Dcm_STOP_SEC_CONST_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef Dcm_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef Dcm_STOP_SEC_CONST_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_START_SEC_VAR_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using Dcm_START_SEC_VAR_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define Dcm_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef Dcm_START_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef Dcm_VAR_INIT_UNSPECIFIED_OPEN
#  error Using Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef Dcm_VAR_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_START_SEC_VAR_NOINIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using Dcm_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define Dcm_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_CORE0_VAR_NOINIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef Dcm_START_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef Dcm_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Using Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef Dcm_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifdef MEMMAP_SECTION_OPEN
#  error Using Dcm_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as a memory section has already been opened. Nesting is not supported.
# endif
# define MEMMAP_SECTION_OPEN
# define Dcm_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# pragma clang section data = ".OS_CORE0_VAR"
# undef Dcm_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#elif defined Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# ifndef MEMMAP_SECTION_OPEN
#  error Using Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as no memory section has been opened.
# endif
# undef MEMMAP_SECTION_OPEN
# ifndef Dcm_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Using Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as the corresponding memory section has not been opened.
# endif
# undef Dcm_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR

#endif

#ifdef DCM_START_SEC_APPL_CODE
# error Using DCM_START_SEC_APPL_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_APPL_CODE
# error Using DCM_STOP_SEC_APPL_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CALIB_16
# error Using DCM_START_SEC_CALIB_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CALIB_16
# error Using DCM_STOP_SEC_CALIB_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CALIB_32
# error Using DCM_START_SEC_CALIB_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CALIB_32
# error Using DCM_STOP_SEC_CALIB_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CALIB_8
# error Using DCM_START_SEC_CALIB_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CALIB_8
# error Using DCM_STOP_SEC_CALIB_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CALIB_UNSPECIFIED
# error Using DCM_START_SEC_CALIB_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CALIB_UNSPECIFIED
# error Using DCM_STOP_SEC_CALIB_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CALLOUT_CODE
# error Using DCM_START_SEC_CALLOUT_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CALLOUT_CODE
# error Using DCM_STOP_SEC_CALLOUT_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CODE
# error Using DCM_START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CODE
# error Using DCM_STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CONST_16
# error Using DCM_START_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CONST_16
# error Using DCM_STOP_SEC_CONST_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CONST_32
# error Using DCM_START_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CONST_32
# error Using DCM_STOP_SEC_CONST_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CONST_8
# error Using DCM_START_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CONST_8
# error Using DCM_STOP_SEC_CONST_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_CONST_UNSPECIFIED
# error Using DCM_START_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_CONST_UNSPECIFIED
# error Using DCM_STOP_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_PBCFG
# error Using DCM_START_SEC_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_PBCFG
# error Using DCM_STOP_SEC_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_INIT_16
# error Using DCM_START_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_INIT_16
# error Using DCM_STOP_SEC_VAR_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_INIT_32
# error Using DCM_START_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_INIT_32
# error Using DCM_STOP_SEC_VAR_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_INIT_8
# error Using DCM_START_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_INIT_8
# error Using DCM_STOP_SEC_VAR_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_NO_INIT_16
# error Using DCM_START_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_NO_INIT_16
# error Using DCM_STOP_SEC_VAR_NO_INIT_16 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_NO_INIT_32
# error Using DCM_START_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_NO_INIT_32
# error Using DCM_STOP_SEC_VAR_NO_INIT_32 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_NO_INIT_8
# error Using DCM_START_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_NO_INIT_8
# error Using DCM_STOP_SEC_VAR_NO_INIT_8 is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using DCM_START_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
# error Using DCM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_START_SEC_VAR_PBCFG
# error Using DCM_START_SEC_VAR_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef DCM_STOP_SEC_VAR_PBCFG
# error Using DCM_STOP_SEC_VAR_PBCFG is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_START_SEC_CODE
# error Using Dcm_START_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_STOP_SEC_CODE
# error Using Dcm_STOP_SEC_CODE is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_START_SEC_CONST_UNSPECIFIED
# error Using Dcm_START_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_STOP_SEC_CONST_UNSPECIFIED
# error Using Dcm_STOP_SEC_CONST_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_START_SEC_VAR_INIT_UNSPECIFIED
# error Using Dcm_START_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED
# error Using Dcm_STOP_SEC_VAR_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_START_SEC_VAR_NOINIT_UNSPECIFIED
# error Using Dcm_START_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# error Using Dcm_STOP_SEC_VAR_NOINIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using Dcm_START_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# error Using Dcm_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED is not possible as multiple memory allocation keywords are defined. Include the MemMap separately for each one.
#endif
#ifdef MEMMAP_ERROR
# error No MemMap section found in Dcm_MemMap.h. Check your section define for validity.
#endif
#endif /* MICROSAR_DISABLE_MEMMAP */
