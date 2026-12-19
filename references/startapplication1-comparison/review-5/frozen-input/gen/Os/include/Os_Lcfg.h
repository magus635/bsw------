#ifndef OS_LCFG_H
# define OS_LCFG_H
# include "Std_Types.h"
# include "Os_Cfg.h"
# include "Os_Types.h"
# include "Os_Types_Lcfg.h"
# include "Os_Hal_Lcfg.h"
# define OS_START_SEC_Default_Init_Task_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_DEFAULT_INIT_TASK_CODE) Os_Task_Default_Init_Task(void);
# define OS_STOP_SEC_Default_Init_Task_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_Default_Init_Task_Core1_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_DEFAULT_INIT_TASK_CORE1_CODE) Os_Task_Default_Init_Task_Core1(void);
# define OS_STOP_SEC_Default_Init_Task_Core1_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_Default_Init_Task_Core1_Trusted_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_DEFAULT_INIT_TASK_CORE1_TRUSTED_CODE) Os_Task_Default_Init_Task_Core1_Trusted(void);
# define OS_STOP_SEC_Default_Init_Task_Core1_Trusted_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_Default_Init_Task_Trusted_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_DEFAULT_INIT_TASK_TRUSTED_CODE) Os_Task_Default_Init_Task_Trusted(void);
# define OS_STOP_SEC_Default_Init_Task_Trusted_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_1000ms_Core0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_1000MS_CORE0_CODE) Os_Task_OsTask_1000ms_Core0(void);
# define OS_STOP_SEC_OsTask_1000ms_Core0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_100ms_Core0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_100MS_CORE0_CODE) Os_Task_OsTask_100ms_Core0(void);
# define OS_STOP_SEC_OsTask_100ms_Core0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_10ms_Core0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_10MS_CORE0_CODE) Os_Task_OsTask_10ms_Core0(void);
# define OS_STOP_SEC_OsTask_10ms_Core0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_10ms_Core1_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_10MS_CORE1_CODE) Os_Task_OsTask_10ms_Core1(void);
# define OS_STOP_SEC_OsTask_10ms_Core1_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_5ms_Core0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_5MS_CORE0_CODE) Os_Task_OsTask_5ms_Core0(void);
# define OS_STOP_SEC_OsTask_5ms_Core0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_ApplicationInit_Core0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_APPLICATIONINIT_CORE0_CODE) Os_Task_OsTask_ApplicationInit_Core0(void);
# define OS_STOP_SEC_OsTask_ApplicationInit_Core0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_OsTask_ApplicationInit_Core1_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_OSTASK_APPLICATIONINIT_CORE1_CODE) Os_Task_OsTask_ApplicationInit_Core1(void);
# define OS_STOP_SEC_OsTask_ApplicationInit_Core1_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_AoutUlPwm_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_AOUTULPWM_CODE) Os_Isr_AoutUlPwm(void);
# define OS_STOP_SEC_AoutUlPwm_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_CAN_CONTROLLER_02_RXFIFO_ISR_CODE) Os_Isr_CAN_CONTROLLER_02_RXFIFO_ISR(void);
# define OS_STOP_SEC_CAN_CONTROLLER_02_RXFIFO_ISR_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_CAN_CONTROLLER_02_RX_ISR_CODE) Os_Isr_CAN_CONTROLLER_02_RX_ISR(void);
# define OS_STOP_SEC_CAN_CONTROLLER_02_RX_ISR_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_CAN_CONTROLLER_02_TX_ISR_CODE) Os_Isr_CAN_CONTROLLER_02_TX_ISR(void);
# define OS_STOP_SEC_CAN_CONTROLLER_02_TX_ISR_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_E_Req1Fault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_E_REQ1FAULT_CODE) Os_Isr_E_Req1Fault(void);
# define OS_STOP_SEC_E_Req1Fault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_FastInterrupt_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_FASTINTERRUPT_CODE) Os_Isr_FastInterrupt(void);
# define OS_STOP_SEC_FastInterrupt_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_HvDcSerious_OVP_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_HVDCSERIOUS_OVP_CODE) Os_Isr_HvDcSerious_OVP(void);
# define OS_STOP_SEC_HvDcSerious_OVP_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_HvDc_OVP_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_HVDC_OVP_CODE) Os_Isr_HvDc_OVP(void);
# define OS_STOP_SEC_HvDc_OVP_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_SacRequest0_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_SACREQUEST0_CODE) Os_Isr_SacRequest0(void);
# define OS_STOP_SEC_SacRequest0_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_SbcInterTotalFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_SBCINTERTOTALFAULT_CODE) Os_Isr_SbcInterTotalFault(void);
# define OS_STOP_SEC_SbcInterTotalFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_SlowInterrupt_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_SLOWINTERRUPT_CODE) Os_Isr_SlowInterrupt(void);
# define OS_STOP_SEC_SlowInterrupt_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_ThreePhaseTotal_OCP_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_THREEPHASETOTAL_OCP_CODE) Os_Isr_ThreePhaseTotal_OCP(void);
# define OS_STOP_SEC_ThreePhaseTotal_OCP_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_TotalDownBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_TOTALDOWNBRGFAULT_CODE) Os_Isr_TotalDownBrgFault(void);
# define OS_STOP_SEC_TotalDownBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_TotalE_REQ_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_TOTALE_REQ_CODE) Os_Isr_TotalE_REQ(void);
# define OS_STOP_SEC_TotalE_REQ_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_TotalUpBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_TOTALUPBRGFAULT_CODE) Os_Isr_TotalUpBrgFault(void);
# define OS_STOP_SEC_TotalUpBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_U_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_U_PHASEDOWNBRGFAULT_CODE) Os_Isr_U_PhaseDownBrgFault(void);
# define OS_STOP_SEC_U_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_U_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_U_PHASEUPBRGFAULT_CODE) Os_Isr_U_PhaseUpBrgFault(void);
# define OS_STOP_SEC_U_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_V_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_V_PHASEDOWNBRGFAULT_CODE) Os_Isr_V_PhaseDownBrgFault(void);
# define OS_STOP_SEC_V_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_V_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_V_PHASEUPBRGFAULT_CODE) Os_Isr_V_PhaseUpBrgFault(void);
# define OS_STOP_SEC_V_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_W_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_W_PHASEDOWNBRGFAULT_CODE) Os_Isr_W_PhaseDownBrgFault(void);
# define OS_STOP_SEC_W_PhaseDownBrgFault_CODE
# include "Os_MemMap.h"
# define OS_START_SEC_W_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
extern FUNC(void, OS_W_PHASEUPBRGFAULT_CODE) Os_Isr_W_PhaseUpBrgFault(void);
# define OS_STOP_SEC_W_PhaseUpBrgFault_CODE
# include "Os_MemMap.h"
#endif /* OS_LCFG_H */
