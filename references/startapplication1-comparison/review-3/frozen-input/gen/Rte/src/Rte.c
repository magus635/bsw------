/* Global RTE state, scheduling and BSW callbacks. */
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
#include "Com.h"
#if defined(IL_ASRCOM_VERSION)
# define RTE_USE_COM_TXSIGNAL_RDACCESS
#endif
#include "Rte_Cbk.h"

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
#define RTE_START_SEC_VAR_SystemApplication_OsCore0_NOCACHE_ZERO_INIT_8BIT
#include "Rte_MemMap.h"
volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) Rte_InitState = RTE_STATE_UNINIT;
volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) Rte_StartTiming_InitState = RTE_STATE_UNINIT;
#define RTE_STOP_SEC_VAR_SystemApplication_OsCore0_NOCACHE_ZERO_INIT_8BIT
#include "Rte_MemMap.h"
#define RTE_START_SEC_VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT
#include "Rte_MemMap.h"
volatile VAR(uint8, RTE_VAR_ZERO_INIT_NOCACHE) Rte_InitState_1 = RTE_STATE_UNINIT;
#define RTE_STOP_SEC_VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT
#include "Rte_MemMap.h"
#define RTE_START_SEC_CONST_UNSPECIFIED
#include "Rte_MemMap.h"
CONST(AswIoc_MotorStatusType, RTE_CONST) Rte_C_AswIoc_MotorStatusType_904495498C821C24C0A93E5FF5BD2DEA = {
  0U, 0U, 0U, 0U, 0U, 0U, 0U, 0U, 0U
};
CONST(AswOptCapability_OptCmdType, RTE_CONST) Rte_C_AswOptCapability_OptCmdType_EB217251699589E4AD0C3CB1DD923590 = {
  0U, 0U, 0U
};
#define RTE_STOP_SEC_CONST_UNSPECIFIED
#include "Rte_MemMap.h"
#define RTE_COM_SENDSIGNALPROXY_NOCHANGE   (0U)
#define RTE_COM_SENDSIGNALPROXY_SEND       (1U)
#define RTE_COM_SENDSIGNALPROXY_INVALIDATE (2U)
#define RTE_START_SEC_CODE
#include "Rte_MemMap.h"
FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_BswM_ESH_Mode(BswM_ESH_Mode mode);
#define RTE_STOP_SEC_CODE
#include "Rte_MemMap.h"
#define RTE_START_SEC_CODE
#include "Rte_MemMap.h"
FUNC(uint8, RTE_CODE) Rte_GetInternalModeIndex_BswM_ESH_Mode(BswM_ESH_Mode mode)
{
  uint8 ret;
if (mode == 0U)
  {
    ret = 3U;
  }
else if (mode == 1U)
  {
    ret = 1U;
  }
else if (mode == 2U)
  {
    ret = 0U;
  }
else if (mode == 3U)
  {
    ret = 4U;
  }
else if (mode == 4U)
  {
    ret = 2U;
  }
  else
  {
    ret = 5U;
  }
  return ret;
}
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

#define RTE_START_SEC_CODE
#include "Rte_MemMap.h"

FUNC(void, RTE_CODE) SchM_Start(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    Rte_InitState = RTE_STATE_SCHM_START;
  }
  if (id == OS_CORE_ID_1)
  {
    Rte_InitState_1 = RTE_STATE_SCHM_START;
  }
}

FUNC(void, RTE_CODE) SchM_Init(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    Rte_InitState = RTE_STATE_SCHM_INIT;
  }
  if (id == OS_CORE_ID_1)
  {
    Rte_InitState_1 = RTE_STATE_SCHM_INIT;
  }
}

FUNC(void, RTE_CODE) SchM_StartTiming(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    SchM_StartTimingCore0();
  }
  if (id == OS_CORE_ID_1)
  {
    SchM_StartTimingCore1();
  }
}

FUNC(void, RTE_CODE) SchM_StartTimingCore0(void)
{
  (void)SetRelAlarm(Rte_Al_TE_CanTp_CanTp_MainFunction, RTE_MSEC_SystemTimer_core0(0U) + (TickType)1U, RTE_MSEC_SystemTimer_core0(5U));
  (void)StartScheduleTableRel(MainScheduleTable_OsTask_10ms_Core0, (TickType)1U);
}

FUNC(void, RTE_CODE) SchM_StartTimingCore1(void)
{
  (void)StartScheduleTableRel(MainScheduleTable_OsTask_10ms_Core1, (TickType)1U);
}

FUNC(Std_ReturnType, RTE_CODE) Rte_Start(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    (void)ActivateTask(OsTask_ApplicationInit_Core0);
    (void)SetRelAlarm(Rte_Al_TE_ASW_FSM_C0_FlipLedChannel, RTE_SEC_SystemTimer_core0(0U) + (TickType)1U, RTE_SEC_SystemTimer_core0(1U));
    (void)SetRelAlarm(Rte_Al_TE_OsTask_100ms_Core0_0_100ms, RTE_MSEC_SystemTimer_core0(0U) + (TickType)1U, RTE_MSEC_SystemTimer_core0(100U));
    Rte_StartTiming_InitState = RTE_STATE_INIT;
    Rte_InitState = RTE_STATE_INIT;
  }
  if (id == OS_CORE_ID_1)
  {
    (void)ActivateTask(OsTask_ApplicationInit_Core1);
    Rte_InitState_1 = RTE_STATE_INIT;
  }
  return RTE_E_OK;
}

FUNC(Std_ReturnType, RTE_CODE) Rte_Stop(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    Rte_StartTiming_InitState = RTE_STATE_UNINIT;
    (void)CancelAlarm(Rte_Al_TE_ASW_FSM_C0_FlipLedChannel);
    (void)CancelAlarm(Rte_Al_TE_OsTask_100ms_Core0_0_100ms);
    Rte_InitState = RTE_STATE_SCHM_INIT;
  }
  if (id == OS_CORE_ID_1)
  {
    Rte_InitState_1 = RTE_STATE_SCHM_INIT;
  }
  return RTE_E_OK;
}

FUNC(void, RTE_CODE) SchM_Deinit(void)
{
  uint32 id = GetCoreID();
  if (id == OS_CORE_ID_0)
  {
    (void)CancelAlarm(Rte_Al_TE_CanTp_CanTp_MainFunction);
    (void)StopScheduleTable(MainScheduleTable_OsTask_10ms_Core0);
    Rte_InitState = RTE_STATE_UNINIT;
  }
  if (id == OS_CORE_ID_1)
  {
    (void)StopScheduleTable(MainScheduleTable_OsTask_10ms_Core1);
    Rte_InitState_1 = RTE_STATE_UNINIT;
  }
}

FUNC(void, RTE_CODE) Rte_InitMemory(void)
{
  uint32 id;
  id = GetCoreID();
if (id == OS_CORE_ID_0)
  {
    Rte_InitState = RTE_STATE_UNINIT;
    Rte_StartTiming_InitState = RTE_STATE_UNINIT;
    Rte_InitMemory_SystemApplication_OsCore0();
  }
else if (id == OS_CORE_ID_1)
  {
    Rte_InitState_1 = RTE_STATE_UNINIT;
    Rte_InitMemory_SystemApplication_OsCore1();
  }
}

/* Function-based scheduler locks. */
FUNC(void, RTE_CODE) SchM_Enter_Adc_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_DisableGroupNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_DisableGroupNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_DisableHwTrig(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_DisableHwTrig(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_EnableGroupNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_EnableGroupNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_EnableHwTrig(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_EnableHwTrig(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_Endinit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_Endinit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_GetGrpStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_GetGrpStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_GetStreamLastPtr(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_GetStreamLastPtr(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_PopQueue(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_PopQueue(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_PushQueue(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_PushQueue(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_ReadGroup(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_ReadGroup(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_ResultHandling(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_ResultHandling(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleNext(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleNext(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleStart(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleStart(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_ScheduleStop(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_ScheduleStop(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_StartGroup(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_StartGroup(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Adc_StopGroup(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Adc_StopGroup(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Can_DisableControllerInterrupts(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Can_DisableControllerInterrupts(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Can_EnableControllerInterrupts(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Can_EnableControllerInterrupts(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Can_TxProcessing(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Can_TxProcessing(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Can_WriteMsgObj(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Can_WriteMsgObj(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dio_FilpPin(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dio_FilpPin(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelCancel(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelCancel(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelResume(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelResume(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelShadowingUpdate(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelShadowingUpdate(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelStart(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelStart(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelSuspend(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelSuspend(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_ChannelUpdate(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_ChannelUpdate(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dma_GetChannelStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dma_GetChannelStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_GetChannelStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_GetChannelStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_GetStreamLastPointer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_GetStreamLastPointer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_ResultHandling(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_ResultHandling(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_StartConversion(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_StartConversion(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Dsadc_StopConversion(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Dsadc_StopConversion(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Eth_ETH_RAM_DATA_PROTECTION(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Eth_ETH_RAM_DATA_PROTECTION(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Eth_GetEgressTimeStamp(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Eth_GetEgressTimeStamp(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Eth_GetIngressTimeStamp(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Eth_GetIngressTimeStamp(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Eth_ProvideTxBuffer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Eth_ProvideTxBuffer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Eth_SetControllerMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Eth_SetControllerMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_BlankCheck(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_BlankCheck(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_BlankCheckSync(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_BlankCheckSync(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_CancelProtection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_CancelProtection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_Compare(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_Compare(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_CompareWordsSync(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_CompareWordsSync(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_Erase(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_Erase(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_EraseProtection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_EraseProtection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_Read(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_Read(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_ReadWordsSync(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_ReadWordsSync(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_StateProtection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_StateProtection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_Write(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_Write(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Fls_WriteProtection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Fls_WriteProtection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_GetPredefTimerValue(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_GetPredefTimerValue(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_StartTimer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_StartTimer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_Gpt_StopTimer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_Gpt_StopTimer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_ISRHandler(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_ISRHandler(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_SetMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_SetMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_StartTimer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_StartTimer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Gpt_StopTimer(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Gpt_StopTimer(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_DisableEdgeCount(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_DisableEdgeCount(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_DisableEdgeDetection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_DisableEdgeDetection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableEdgeCount(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableEdgeCount(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableEdgeDetection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableEdgeDetection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_EnableMultiEdgeDetection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_EnableMultiEdgeDetection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetDutyCycleValues(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetDutyCycleValues(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetInputState(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetInputState(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetTimeElapsed(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetTimeElapsed(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_GetTimestampIndex(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_GetTimestampIndex(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_Ram_Data_Protection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_Ram_Data_Protection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_ResetEdgeCount(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_ResetEdgeCount(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_StartSignalMeasurement(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_StartSignalMeasurement(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_StartTimestamp(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_StartTimestamp(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_StopSignalMeasurement(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_StopSignalMeasurement(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_StopTimestamp(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_StopTimestamp(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Icu_Tim_ISRHandler(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Icu_Tim_ISRHandler(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_ErrorHandle(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_ErrorHandle(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_GoToSleep(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_GoToSleep(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_GoToSleepInternal(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_GoToSleepInternal(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_SendFrame(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_SendFrame(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_Status(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_Status(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_WakeUp(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_WakeUp(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Lin_WakeUpInternal(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Lin_WakeUpInternal(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_ClearColdResetStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_ClearColdResetStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_DistributePllClock(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_DistributePllClock(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_InitClock(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_InitClock(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_InitRamSection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_InitRamSection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Interrupt_Control_Protection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Interrupt_Control_Protection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_PerformReset(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_PerformReset(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Ram_Data_Protection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Ram_Data_Protection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_Ram_Init_Protection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_Ram_Init_Protection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Mcu_SetMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Mcu_SetMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetAbsoluteThreshold(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetAbsoluteThreshold(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetPinAction(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetPinAction(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_SetRelativeThreshold(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_SetRelativeThreshold(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_StartChannel(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_StartChannel(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_Ocu_StopChannel(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_Ocu_StopChannel(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetAbsoluteThreshold(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetAbsoluteThreshold(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetPinAction(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetPinAction(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_SetRelativeThreshold(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_SetRelativeThreshold(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_StartChannel(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_StartChannel(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Ocu_StopChannel(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Ocu_StopChannel(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Port_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Port_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Port_RefreshPortDirection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Port_RefreshPortDirection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Port_SetPinDirection(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Port_SetPinDirection(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Port_SetPinMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Port_SetPinMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_DisableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_DisableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_EnableNotification(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_EnableNotification(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetDutyCycle(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetDutyCycle(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetOutputToIdle(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetOutputToIdle(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_Pwm_SetPeriodAndDuty(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_Pwm_SetPeriodAndDuty(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetDutyCycle(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetDutyCycle(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetOutputToIdle(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetOutputToIdle(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Pwm_SetPeriodAndDuty(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Pwm_SetPeriodAndDuty(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_AsyncTransmit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_AsyncTransmit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_ClrEventStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_ClrEventStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_GetStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_GetStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_IsrError(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_IsrError(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_MainFunction_Handling(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_MainFunction_Handling(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_ReadIB(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_ReadIB(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_SetAsyncMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_SetAsyncMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_SetupEB(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_SetupEB(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_SyncTransmit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_SyncTransmit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Spi_WriteIB(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Spi_WriteIB(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Uart_DeInit(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Uart_DeInit(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Uart_GetStatus(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Uart_GetStatus(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Uart_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Uart_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Uart_Read(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Uart_Read(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Uart_Write(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Uart_Write(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Wdg_ISRHandler(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Wdg_ISRHandler(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Wdg_Init(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Wdg_Init(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Wdg_SetMode(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Wdg_SetMode(void)
{
ResumeAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Enter_Wdg_SetTriggerCondition(void)
{
SuspendAllInterrupts();
}
FUNC(void, RTE_CODE) SchM_Exit_Wdg_SetTriggerCondition(void)
{
ResumeAllInterrupts();
}

#define RTE_STOP_SEC_CODE
#include "Rte_MemMap.h"
