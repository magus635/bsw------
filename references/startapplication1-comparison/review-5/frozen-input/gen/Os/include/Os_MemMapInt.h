
#ifdef OS_START_SEC_ERRORHOOK_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_ERRORHOOK_CODE_OPEN
# pragma clang section text = ".OS_ERRORHOOK_CODE"
# undef OS_START_SEC_ERRORHOOK_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_ERRORHOOK_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_ERRORHOOK_CODE_OPEN
#  error Section OS_ERRORHOOK_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_ERRORHOOK_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_ERRORHOOK_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OS_COREINITHOOK_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OS_COREINITHOOK_CODE_OPEN
# pragma clang section text = ".OS_OS_COREINITHOOK_CODE"
# undef OS_START_SEC_OS_COREINITHOOK_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OS_COREINITHOOK_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OS_COREINITHOOK_CODE_OPEN
#  error Section OS_OS_COREINITHOOK_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OS_COREINITHOOK_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OS_COREINITHOOK_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_AoutUlPwm_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_AoutUlPwm_CODE_OPEN
# pragma clang section text = ".OS_AoutUlPwm_CODE"
# undef OS_START_SEC_AoutUlPwm_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_AoutUlPwm_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_AoutUlPwm_CODE_OPEN
#  error Section OS_AoutUlPwm_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_AoutUlPwm_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_AoutUlPwm_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE_OPEN
# pragma clang section text = ".OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE"
# undef OS_START_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE_OPEN
#  error Section OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CAN_CONTROLLER_02_RX_ISR_CODE_OPEN
# pragma clang section text = ".OS_CAN_CONTROLLER_02_RX_ISR_CODE"
# undef OS_START_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CAN_CONTROLLER_02_RX_ISR_CODE_OPEN
#  error Section OS_CAN_CONTROLLER_02_RX_ISR_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_CAN_CONTROLLER_02_RX_ISR_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_CAN_CONTROLLER_02_TX_ISR_CODE_OPEN
# pragma clang section text = ".OS_CAN_CONTROLLER_02_TX_ISR_CODE"
# undef OS_START_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_CAN_CONTROLLER_02_TX_ISR_CODE_OPEN
#  error Section OS_CAN_CONTROLLER_02_TX_ISR_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_CAN_CONTROLLER_02_TX_ISR_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_Default_Init_Task_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_Default_Init_Task_CODE_OPEN
# pragma clang section text = ".OS_Default_Init_Task_CODE"
# undef OS_START_SEC_Default_Init_Task_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_Default_Init_Task_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_Default_Init_Task_CODE_OPEN
#  error Section OS_Default_Init_Task_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_Default_Init_Task_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_Default_Init_Task_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_Default_Init_Task_Core1_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_Default_Init_Task_Core1_CODE_OPEN
# pragma clang section text = ".OS_Default_Init_Task_Core1_CODE"
# undef OS_START_SEC_Default_Init_Task_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_Default_Init_Task_Core1_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_Default_Init_Task_Core1_CODE_OPEN
#  error Section OS_Default_Init_Task_Core1_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_Default_Init_Task_Core1_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_Default_Init_Task_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_Default_Init_Task_Core1_Trusted_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_Default_Init_Task_Core1_Trusted_CODE_OPEN
# pragma clang section text = ".OS_Default_Init_Task_Core1_Trusted_CODE"
# undef OS_START_SEC_Default_Init_Task_Core1_Trusted_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_Default_Init_Task_Core1_Trusted_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_Default_Init_Task_Core1_Trusted_CODE_OPEN
#  error Section OS_Default_Init_Task_Core1_Trusted_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_Default_Init_Task_Core1_Trusted_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_Default_Init_Task_Core1_Trusted_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_Default_Init_Task_Trusted_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_Default_Init_Task_Trusted_CODE_OPEN
# pragma clang section text = ".OS_Default_Init_Task_Trusted_CODE"
# undef OS_START_SEC_Default_Init_Task_Trusted_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_Default_Init_Task_Trusted_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_Default_Init_Task_Trusted_CODE_OPEN
#  error Section OS_Default_Init_Task_Trusted_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_Default_Init_Task_Trusted_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_Default_Init_Task_Trusted_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_E_Req1Fault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_E_Req1Fault_CODE_OPEN
# pragma clang section text = ".OS_E_Req1Fault_CODE"
# undef OS_START_SEC_E_Req1Fault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_E_Req1Fault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_E_Req1Fault_CODE_OPEN
#  error Section OS_E_Req1Fault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_E_Req1Fault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_E_Req1Fault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_FastInterrupt_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_FastInterrupt_CODE_OPEN
# pragma clang section text = ".OS_FastInterrupt_CODE"
# undef OS_START_SEC_FastInterrupt_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_FastInterrupt_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_FastInterrupt_CODE_OPEN
#  error Section OS_FastInterrupt_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_FastInterrupt_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_FastInterrupt_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_HvDcSerious_OVP_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_HvDcSerious_OVP_CODE_OPEN
# pragma clang section text = ".OS_HvDcSerious_OVP_CODE"
# undef OS_START_SEC_HvDcSerious_OVP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_HvDcSerious_OVP_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_HvDcSerious_OVP_CODE_OPEN
#  error Section OS_HvDcSerious_OVP_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_HvDcSerious_OVP_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_HvDcSerious_OVP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_HvDc_OVP_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_HvDc_OVP_CODE_OPEN
# pragma clang section text = ".OS_HvDc_OVP_CODE"
# undef OS_START_SEC_HvDc_OVP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_HvDc_OVP_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_HvDc_OVP_CODE_OPEN
#  error Section OS_HvDc_OVP_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_HvDc_OVP_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_HvDc_OVP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_1000ms_Core0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_1000ms_Core0_CODE_OPEN
# pragma clang section text = ".OS_OsTask_1000ms_Core0_CODE"
# undef OS_START_SEC_OsTask_1000ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_1000ms_Core0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_1000ms_Core0_CODE_OPEN
#  error Section OS_OsTask_1000ms_Core0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_1000ms_Core0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_1000ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_100ms_Core0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_100ms_Core0_CODE_OPEN
# pragma clang section text = ".OS_OsTask_100ms_Core0_CODE"
# undef OS_START_SEC_OsTask_100ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_100ms_Core0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_100ms_Core0_CODE_OPEN
#  error Section OS_OsTask_100ms_Core0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_100ms_Core0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_100ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_10ms_Core0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_10ms_Core0_CODE_OPEN
# pragma clang section text = ".OS_OsTask_10ms_Core0_CODE"
# undef OS_START_SEC_OsTask_10ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_10ms_Core0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_10ms_Core0_CODE_OPEN
#  error Section OS_OsTask_10ms_Core0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_10ms_Core0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_10ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_10ms_Core1_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_10ms_Core1_CODE_OPEN
# pragma clang section text = ".OS_OsTask_10ms_Core1_CODE"
# undef OS_START_SEC_OsTask_10ms_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_10ms_Core1_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_10ms_Core1_CODE_OPEN
#  error Section OS_OsTask_10ms_Core1_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_10ms_Core1_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_10ms_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_5ms_Core0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_5ms_Core0_CODE_OPEN
# pragma clang section text = ".OS_OsTask_5ms_Core0_CODE"
# undef OS_START_SEC_OsTask_5ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_5ms_Core0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_5ms_Core0_CODE_OPEN
#  error Section OS_OsTask_5ms_Core0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_5ms_Core0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_5ms_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_ApplicationInit_Core0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_ApplicationInit_Core0_CODE_OPEN
# pragma clang section text = ".OS_OsTask_ApplicationInit_Core0_CODE"
# undef OS_START_SEC_OsTask_ApplicationInit_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_ApplicationInit_Core0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_ApplicationInit_Core0_CODE_OPEN
#  error Section OS_OsTask_ApplicationInit_Core0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_ApplicationInit_Core0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_ApplicationInit_Core0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_OsTask_ApplicationInit_Core1_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_OsTask_ApplicationInit_Core1_CODE_OPEN
# pragma clang section text = ".OS_OsTask_ApplicationInit_Core1_CODE"
# undef OS_START_SEC_OsTask_ApplicationInit_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_OsTask_ApplicationInit_Core1_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_OsTask_ApplicationInit_Core1_CODE_OPEN
#  error Section OS_OsTask_ApplicationInit_Core1_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_OsTask_ApplicationInit_Core1_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_OsTask_ApplicationInit_Core1_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SacRequest0_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SacRequest0_CODE_OPEN
# pragma clang section text = ".OS_SacRequest0_CODE"
# undef OS_START_SEC_SacRequest0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SacRequest0_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SacRequest0_CODE_OPEN
#  error Section OS_SacRequest0_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_SacRequest0_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_SacRequest0_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SbcInterTotalFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SbcInterTotalFault_CODE_OPEN
# pragma clang section text = ".OS_SbcInterTotalFault_CODE"
# undef OS_START_SEC_SbcInterTotalFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SbcInterTotalFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SbcInterTotalFault_CODE_OPEN
#  error Section OS_SbcInterTotalFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_SbcInterTotalFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_SbcInterTotalFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SlowInterrupt_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SlowInterrupt_CODE_OPEN
# pragma clang section text = ".OS_SlowInterrupt_CODE"
# undef OS_START_SEC_SlowInterrupt_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SlowInterrupt_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SlowInterrupt_CODE_OPEN
#  error Section OS_SlowInterrupt_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_SlowInterrupt_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_SlowInterrupt_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_ThreePhaseTotal_OCP_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_ThreePhaseTotal_OCP_CODE_OPEN
# pragma clang section text = ".OS_ThreePhaseTotal_OCP_CODE"
# undef OS_START_SEC_ThreePhaseTotal_OCP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_ThreePhaseTotal_OCP_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_ThreePhaseTotal_OCP_CODE_OPEN
#  error Section OS_ThreePhaseTotal_OCP_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_ThreePhaseTotal_OCP_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_ThreePhaseTotal_OCP_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_TotalDownBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_TotalDownBrgFault_CODE_OPEN
# pragma clang section text = ".OS_TotalDownBrgFault_CODE"
# undef OS_START_SEC_TotalDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_TotalDownBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_TotalDownBrgFault_CODE_OPEN
#  error Section OS_TotalDownBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_TotalDownBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_TotalDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_TotalE_REQ_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_TotalE_REQ_CODE_OPEN
# pragma clang section text = ".OS_TotalE_REQ_CODE"
# undef OS_START_SEC_TotalE_REQ_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_TotalE_REQ_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_TotalE_REQ_CODE_OPEN
#  error Section OS_TotalE_REQ_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_TotalE_REQ_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_TotalE_REQ_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_TotalUpBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_TotalUpBrgFault_CODE_OPEN
# pragma clang section text = ".OS_TotalUpBrgFault_CODE"
# undef OS_START_SEC_TotalUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_TotalUpBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_TotalUpBrgFault_CODE_OPEN
#  error Section OS_TotalUpBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_TotalUpBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_TotalUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_U_PhaseDownBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_U_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ".OS_U_PhaseDownBrgFault_CODE"
# undef OS_START_SEC_U_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_U_PhaseDownBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_U_PhaseDownBrgFault_CODE_OPEN
#  error Section OS_U_PhaseDownBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_U_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_U_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_U_PhaseUpBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_U_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ".OS_U_PhaseUpBrgFault_CODE"
# undef OS_START_SEC_U_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_U_PhaseUpBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_U_PhaseUpBrgFault_CODE_OPEN
#  error Section OS_U_PhaseUpBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_U_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_U_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_V_PhaseDownBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_V_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ".OS_V_PhaseDownBrgFault_CODE"
# undef OS_START_SEC_V_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_V_PhaseDownBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_V_PhaseDownBrgFault_CODE_OPEN
#  error Section OS_V_PhaseDownBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_V_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_V_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_V_PhaseUpBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_V_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ".OS_V_PhaseUpBrgFault_CODE"
# undef OS_START_SEC_V_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_V_PhaseUpBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_V_PhaseUpBrgFault_CODE_OPEN
#  error Section OS_V_PhaseUpBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_V_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_V_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_W_PhaseDownBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_W_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ".OS_W_PhaseDownBrgFault_CODE"
# undef OS_START_SEC_W_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_W_PhaseDownBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_W_PhaseDownBrgFault_CODE_OPEN
#  error Section OS_W_PhaseDownBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_W_PhaseDownBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_W_PhaseDownBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_W_PhaseUpBrgFault_CODE
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_W_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ".OS_W_PhaseUpBrgFault_CODE"
# undef OS_START_SEC_W_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_W_PhaseUpBrgFault_CODE
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_W_PhaseUpBrgFault_CODE_OPEN
#  error Section OS_W_PhaseUpBrgFault_CODE is currently not opened and so cannot be closed.
# endif
# undef OS_W_PhaseUpBrgFault_CODE_OPEN
# pragma clang section text = ""
# undef OS_STOP_SEC_W_PhaseUpBrgFault_CODE
# undef MEMMAP_ERROR
#endif



#ifdef OS_START_SEC_GLOBALSHARED_CONST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_CONST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_8BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_8BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_16BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_16BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_32BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_32BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_FAST_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_CONST_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_FAST_8BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_FAST_16BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_FAST_32BIT_OPEN
#  error Section OS_GLOBALSHARED_CONST_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_CONST_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_GLOBALSHARED_CONST"
# undef OS_START_SEC_GLOBALSHARED_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_CONST_FAST_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_CONST_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_GLOBALSHARED_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_8BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_16BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_32BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_FAST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_FAST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_FAST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_FAST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore0_CONST"
# undef OS_START_SEC_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_8BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_16BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_32BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_FAST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_FAST_BOOLEAN_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_FAST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_FAST_8BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_FAST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_FAST_16BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_FAST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_FAST_32BIT_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ".OS_SystemApplication_OsCore1_CONST"
# undef OS_START_SEC_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED_OPEN
# pragma clang section rodata = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_CONST_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif


#ifdef OS_START_SEC_GLOBALSHARED_VAR_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOINIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOINIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOINIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOINIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_ZERO_INIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_ZERO_INIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_ZERO_INIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_NOINIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_NOINIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_NOINIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_GLOBALSHARED_VAR_NOCACHE"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_GLOBALSHARED_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore0_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore0_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_FAST_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT"
# pragma clang section data = ".OS_SystemApplication_OsCore1_VAR_NOCACHE"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_NOINIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_BOOLEAN
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_8BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_16BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_32BIT
# undef MEMMAP_ERROR
#endif

#ifdef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifdef OS_MEMMAP_SECTION_OPEN
#  error A MemMap section is already open. Nesting is not supported.
# endif
# define OS_MEMMAP_SECTION_OPEN
# define OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ".OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT"
# undef OS_START_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

#ifdef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# ifndef OS_MEMMAP_SECTION_OPEN
#  error No MemMap section is currently opened.
# endif
# undef OS_MEMMAP_SECTION_OPEN
# ifndef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
#  error Section OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED is currently not opened and so cannot be closed.
# endif
# undef OS_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED_OPEN
# pragma clang section bss = ""
# pragma clang section data = ""
# undef OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOCACHE_ZERO_INIT_UNSPECIFIED
# undef MEMMAP_ERROR
#endif

