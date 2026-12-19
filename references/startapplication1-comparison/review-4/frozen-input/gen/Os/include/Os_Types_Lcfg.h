#ifndef OS_TYPES_LCFG_H
# define OS_TYPES_LCFG_H
# include "Std_Types.h"
#define SystemApplication_OsCore0 SystemApplication_OsCore0
#define SystemApplication_OsCore1 SystemApplication_OsCore1
#define Default_Init_Task Default_Init_Task
#define Default_Init_Task_Core1 Default_Init_Task_Core1
#define Default_Init_Task_Core1_Trusted Default_Init_Task_Core1_Trusted
#define Default_Init_Task_Trusted Default_Init_Task_Trusted
#define IdleTask_OsCore0 IdleTask_OsCore0
#define IdleTask_OsCore1 IdleTask_OsCore1
#define OsTask_1000ms_Core0 OsTask_1000ms_Core0
#define OsTask_100ms_Core0 OsTask_100ms_Core0
#define OsTask_10ms_Core0 OsTask_10ms_Core0
#define OsTask_10ms_Core1 OsTask_10ms_Core1
#define OsTask_5ms_Core0 OsTask_5ms_Core0
#define OsTask_ApplicationInit_Core0 OsTask_ApplicationInit_Core0
#define OsTask_ApplicationInit_Core1 OsTask_ApplicationInit_Core1
#define CAN_02_RXFIFO_ISR CAN_02_RXFIFO_ISR
#define CAN_02_RX_ISR CAN_02_RX_ISR
#define CAN_02_TX_ISR CAN_02_TX_ISR
#define CounterIsr_SystemTimer_core0 CounterIsr_SystemTimer_core0
#define CounterIsr_SystemTimer_core1 CounterIsr_SystemTimer_core1
#define GTM_TIM0_INT0 GTM_TIM0_INT0
#define GTM_TIM0_INT2 GTM_TIM0_INT2
#define GTM_TIM0_INT4 GTM_TIM0_INT4
#define GTM_TIM1_INT0 GTM_TIM1_INT0
#define GTM_TIM1_INT1 GTM_TIM1_INT1
#define GTM_TIM1_INT3 GTM_TIM1_INT3
#define GTM_TIM1_INT4 GTM_TIM1_INT4
#define GTM_TIM1_INT6 GTM_TIM1_INT6
#define GTM_TIM2_INT1 GTM_TIM2_INT1
#define GTM_TIM2_INT3 GTM_TIM2_INT3
#define GTM_TIM2_INT4 GTM_TIM2_INT4
#define GTM_TIM2_INT5 GTM_TIM2_INT5
#define GTM_TOM0_INT3 GTM_TOM0_INT3
#define GTM_TOM0_INT7 GTM_TOM0_INT7
#define OGU0 OGU0
#define OGU1 OGU1
#define OGU2 OGU2
#define SAC_IntcRequest0 SAC_IntcRequest0
#define XSignalIsr_OsCore0 XSignalIsr_OsCore0
#define XSignalIsr_OsCore1 XSignalIsr_OsCore1
#define Rte_Al_TE_ASW_FSM_C0_FlipLedChannel Rte_Al_TE_ASW_FSM_C0_FlipLedChannel
#define Rte_Al_TE_CanTp_CanTp_MainFunction Rte_Al_TE_CanTp_CanTp_MainFunction
#define Rte_Al_TE_OsTask_100ms_Core0_0_100ms Rte_Al_TE_OsTask_100ms_Core0_0_100ms
#define SystemTimer_core0 SystemTimer_core0
#define SystemTimer_core1 SystemTimer_core1
#define MainScheduleTable_OsTask_10ms_Core0 MainScheduleTable_OsTask_10ms_Core0
#define MainScheduleTable_OsTask_10ms_Core1 MainScheduleTable_OsTask_10ms_Core1
#define OsResource OsResource

typedef uint32 Os_AppAccessMaskType;
typedef enum
{
  SystemApplication_OsCore0 = 0,
  SystemApplication_OsCore1 = 1,
  OS_APPID_COUNT = 2,
  INVALID_OSAPPLICATION = OS_APPID_COUNT
} ApplicationType;
typedef enum
{
  OS_TRUSTEDFUNCTIONID_COUNT = 0
} TrustedFunctionIndexType;
typedef enum
{
  OS_NONTRUSTEDFUNCTIONID_COUNT = 0
} Os_NonTrustedFunctionIndexType;
typedef enum
{
  OS_FASTTRUSTEDFUNCTIONID_COUNT = 0
} Os_FastTrustedFunctionIndexType;

typedef enum
{
  Default_Init_Task = 0,
  Default_Init_Task_Core1 = 1,
  Default_Init_Task_Core1_Trusted = 2,
  Default_Init_Task_Trusted = 3,
  IdleTask_OsCore0 = 4,
  IdleTask_OsCore1 = 5,
  OsTask_1000ms_Core0 = 6,
  OsTask_100ms_Core0 = 7,
  OsTask_10ms_Core0 = 8,
  OsTask_10ms_Core1 = 9,
  OsTask_5ms_Core0 = 10,
  OsTask_ApplicationInit_Core0 = 11,
  OsTask_ApplicationInit_Core1 = 12,
  OS_TASKID_COUNT = 13,
  INVALID_TASK = OS_TASKID_COUNT
} TaskType;

typedef enum
{
  CAN_02_RXFIFO_ISR = 0,
  CAN_02_RX_ISR = 1,
  CAN_02_TX_ISR = 2,
  CounterIsr_SystemTimer_core0 = 3,
  CounterIsr_SystemTimer_core1 = 4,
  GTM_TIM0_INT0 = 5,
  GTM_TIM0_INT2 = 6,
  GTM_TIM0_INT4 = 7,
  GTM_TIM1_INT0 = 8,
  GTM_TIM1_INT1 = 9,
  GTM_TIM1_INT3 = 10,
  GTM_TIM1_INT4 = 11,
  GTM_TIM1_INT6 = 12,
  GTM_TIM2_INT1 = 13,
  GTM_TIM2_INT3 = 14,
  GTM_TIM2_INT4 = 15,
  GTM_TIM2_INT5 = 16,
  GTM_TOM0_INT3 = 17,
  GTM_TOM0_INT7 = 18,
  OGU0 = 19,
  OGU1 = 20,
  OGU2 = 21,
  SAC_IntcRequest0 = 22,
  XSignalIsr_OsCore0 = 23,
  XSignalIsr_OsCore1 = 24,
  OS_ISRID_COUNT = 25,
  INVALID_ISR = OS_ISRID_COUNT
} ISRType;

typedef enum
{
  Rte_Al_TE_ASW_FSM_C0_FlipLedChannel = 0,
  Rte_Al_TE_CanTp_CanTp_MainFunction = 1,
  Rte_Al_TE_OsTask_100ms_Core0_0_100ms = 2,
  OS_ALARMID_COUNT = 3
} AlarmType;

typedef enum
{
  SystemTimer_core0 = 0,
  SystemTimer_core1 = 1,
  OS_COUNTERID_COUNT = 2
} CounterType;

typedef enum
{
  MainScheduleTable_OsTask_10ms_Core0 = 0,
  MainScheduleTable_OsTask_10ms_Core1 = 1,
  OS_SCHTID_COUNT = 2
} ScheduleTableType;

typedef enum
{
  OsResource = 0,
  OS_RESOURCEID_COUNT = 1
} ResourceType;
typedef enum
{
  OS_SPINLOCKID_COUNT = 0,
  INVALID_SPINLOCK = OS_SPINLOCKID_COUNT
} SpinlockIdType;
typedef enum
{
  OS_PERIPHERALID_COUNT = 0
} Os_PeripheralIdType;
typedef enum
{
  OS_BARRIERID_COUNT = 0
} Os_BarrierIdType;
typedef enum
{
  OS_TRACE_APPID_COUNT = 0,
  OS_TRACE_INVALID_APPLICATION = OS_TRACE_APPID_COUNT + 1
} Os_TraceAppIdType;
typedef enum
{
  OS_TRACE_THREADID_COUNT = 0,
  OS_TRACE_INVALID_THREAD = OS_TRACE_THREADID_COUNT + 1
} Os_TraceThreadIdType;
typedef enum
{
  OS_TRACE_NUMBER_OF_CONFIGURED_SPINLOCKS = 0,
  OS_TRACE_NUMBER_OF_ALL_SPINLOCKS = 0,
  OS_TRACE_INVALID_SPINLOCK = OS_TRACE_NUMBER_OF_ALL_SPINLOCKS + 1
} Os_TraceSpinlockIdType;
#endif /* OS_TYPES_LCFG_H */
