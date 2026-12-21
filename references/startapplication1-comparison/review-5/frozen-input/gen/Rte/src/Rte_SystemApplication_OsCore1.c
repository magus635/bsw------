/* RTE partition SystemApplication_OsCore1. The OS owns the task entry points. */
#define RTE_CORE
#include "Os.h"
#include "Rte_Type.h"
#include "Rte_Main.h"
#include "Rte_BswM.h"
#include "Rte_ComM.h"
#include "Rte_Dcm.h"
#include "Rte_Det.h"
#include "Rte_EcuM.h"
#include "Rte_McuComplexDrvComponent.h"
#include "Rte_McuFaultDetectionComponent.h"
#include "Rte_McuFsmComponent.h"
#include "Rte_McuIocCore0Component.h"
#include "Rte_McuIocCore1Component.h"
#include "Rte_McuOptCapabilityComponent.h"
#include "Rte_McuSafetyCheckComponent.h"
#include "Rte_McuSampleProcessingComponent.h"
#include "Rte_Os_OsCore0_swc.h"
#include "Rte_Os_OsCore1_swc.h"
#include "SchM_Adc.h"
#include "SchM_BswM.h"
#include "SchM_Can.h"
#include "SchM_CanIf.h"
#include "SchM_CanSM.h"
#include "SchM_CanTp.h"
#include "SchM_CanTrcv_30_Tle9255.h"
#include "SchM_Com.h"
#include "SchM_ComM.h"
#include "SchM_Dcm.h"
#include "SchM_Det.h"
#include "SchM_Dio.h"
#include "SchM_Dma.h"
#include "SchM_Dsadc.h"
#include "SchM_EcuM.h"
#include "SchM_Eth.h"
#include "SchM_Fls.h"
#include "SchM_Gpt.h"
#include "SchM_Icu.h"
#include "SchM_Lin.h"
#include "SchM_Mcu.h"
#include "SchM_Ocu.h"
#include "SchM_PduR.h"
#include "SchM_Port.h"
#include "SchM_Pwm.h"
#include "SchM_Spi.h"
#include "SchM_Uart.h"
#include "SchM_Wdg.h"
#include "Rte_Hook.h"
#include "Test_frame.h"
#include "Com.h"
#if defined(IL_ASRCOM_VERSION)
# define RTE_USE_COM_TXSIGNAL_RDACCESS
#endif

#if !defined (RTE_LOCAL)
# define RTE_LOCAL static
#endif
#if defined(osDisableGlobalKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)
# define Rte_DisableAllInterrupts() osDisableGlobalKM()
#else
# define Rte_DisableAllInterrupts() DisableAllInterrupts()
#endif
#if defined(osEnableGlobalKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)
# define Rte_EnableAllInterrupts() osEnableGlobalKM()
#else
# define Rte_EnableAllInterrupts() EnableAllInterrupts()
#endif
#if defined(osDisableLevelKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)
# define Rte_DisableOSInterrupts() osDisableLevelKM()
#else
# define Rte_DisableOSInterrupts() SuspendOSInterrupts()
#endif
#if defined(osEnableLevelKM) && !defined(RTE_DISABLE_ENHANCED_INTERRUPT_LOCK_API)
# define Rte_EnableOSInterrupts() osEnableLevelKM()
#else
# define Rte_EnableOSInterrupts() ResumeOSInterrupts()
#endif
#define RTE_COM_SENDSIGNALPROXY_NOCHANGE   (0U)
#define RTE_COM_SENDSIGNALPROXY_SEND       (1U)
#define RTE_COM_SENDSIGNALPROXY_INVALIDATE (2U)
#define RTE_START_SEC_CODE
#include "Rte_MemMap.h"
FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_BswM_ESH_Mode(BswM_ESH_Mode mode);
#define RTE_STOP_SEC_CODE
#include "Rte_MemMap.h"
#if defined OS_US2TICKS_SystemTimer_core0
# define RTE_USEC_SystemTimer_core0 OS_US2TICKS_SystemTimer_core0
#else
# define RTE_USEC_SystemTimer_core0(val) ((TickType)RTE_CONST_USEC_SystemTimer_core0_##val)
#endif
#if defined OS_MS2TICKS_SystemTimer_core0
# define RTE_MSEC_SystemTimer_core0 OS_MS2TICKS_SystemTimer_core0
#else
# define RTE_MSEC_SystemTimer_core0(val) ((TickType)RTE_CONST_MSEC_SystemTimer_core0_##val)
#endif
#if defined OS_SEC2TICKS_SystemTimer_core0
# define RTE_SEC_SystemTimer_core0 OS_SEC2TICKS_SystemTimer_core0
#else
# define RTE_SEC_SystemTimer_core0(val) ((TickType)RTE_CONST_SEC_SystemTimer_core0_##val)
#endif
#define RTE_CONST_MSEC_SystemTimer_core0_0U (0UL)
#define RTE_CONST_MSEC_SystemTimer_core0_100U (100UL)
#define RTE_CONST_MSEC_SystemTimer_core0_5U (5UL)
#define RTE_CONST_SEC_SystemTimer_core0_0U (0UL)
#define RTE_CONST_SEC_SystemTimer_core0_1U (1000UL)
#define RTE_TASK_TIMEOUT_EVENT_MASK   ((EventMaskType)0x01)
#define RTE_TASK_WAITPOINT_EVENT_MASK ((EventMaskType)0x02)
#define RTE_START_SEC_VAR_SystemApplication_OsCore1_ZERO_INIT_UNSPECIFIED
#include "Rte_MemMap.h"
#define RTE_STOP_SEC_VAR_SystemApplication_OsCore1_ZERO_INIT_UNSPECIFIED
#include "Rte_MemMap.h"

#define RTE_START_SEC_SYSTEMAPPLICATION_OSCORE1_CODE
#include "Rte_MemMap.h"
FUNC(void, RTE_CODE) Rte_InitMemory_SystemApplication_OsCore1(void)
{
}



#define RTE_STOP_SEC_SYSTEMAPPLICATION_OSCORE1_CODE
#include "Rte_MemMap.h"


#define RTE_START_SEC_OSTASK_10MS_CORE1_CODE
#include "Rte_MemMap.h"
TASK(OsTask_10ms_Core1)
{
EcuM_MainFunction();
  if (Rte_InitState == RTE_STATE_INIT)
  {
  AswIocMainfunction_Core1();
  }
  (void)TerminateTask();
}
#define RTE_STOP_SEC_OSTASK_10MS_CORE1_CODE
#include "Rte_MemMap.h"

#define RTE_START_SEC_OSTASK_APPLICATIONINIT_CORE1_CODE
#include "Rte_MemMap.h"
TASK(OsTask_ApplicationInit_Core1)
{
AswIocInit_Core1();
  HwFcnAndFsmInit();
  (void)TerminateTask();
}
#define RTE_STOP_SEC_OSTASK_APPLICATIONINIT_CORE1_CODE
#include "Rte_MemMap.h"

