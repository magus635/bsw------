#define OS_SCHEDULER_LCFG_SOURCE
#include "Std_Types.h"
#include "Os_Scheduler_Cfg.h"
#include "Os_Scheduler_Lcfg.h"
#include "Os_Scheduler.h"
#include "Os_BitArray.h"
#include "Os_Common.h"
#include "Os_Deque.h"

#define OS_START_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SchedulerType, OS_VAR_NOINIT) OsCfg_Scheduler_OsCore0_Dyn;
OS_LOCAL VAR(Os_BitArrayType, OS_VAR_NOINIT) OsCfg_Scheduler_OsCore0_BitArray_Dyn;
OS_LOCAL OS_BITARRAY_DECLARE(OsCfg_Scheduler_OsCore0_BitField_Dyn, OS_CFG_NUM_TASKQUEUES, OS_VAR_NOINIT);
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue0_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes0_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE0_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue1_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes1_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE1_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue2_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes2_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE2_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue3_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes3_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE3_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue4_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes4_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE4_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue5_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes5_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE5_OSCORE0_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue6_OsCore0_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes6_OsCore0_Dyn[OS_CFG_NUM_TASKQUEUE6_OSCORE0_SLOTS];
#define OS_STOP_SEC_CORE0_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL VAR(Os_SchedulerType, OS_VAR_NOINIT) OsCfg_Scheduler_OsCore1_Dyn;
OS_LOCAL VAR(Os_BitArrayType, OS_VAR_NOINIT) OsCfg_Scheduler_OsCore1_BitArray_Dyn;
OS_LOCAL OS_BITARRAY_DECLARE(OsCfg_Scheduler_OsCore1_BitField_Dyn, OS_CFG_NUM_TASKQUEUES, OS_VAR_NOINIT);
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue0_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes0_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE0_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue1_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes1_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE1_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue2_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes2_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE2_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue3_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes3_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE3_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue4_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes4_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE4_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue5_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes5_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE5_OSCORE1_SLOTS];
OS_LOCAL VAR(Os_DequeType, OS_VAR_NOINIT) OsCfg_TaskQueue6_OsCore1_Dyn;
OS_LOCAL VAR(Os_DequeNodeType, OS_VAR_NOINIT)
  OsCfg_TaskQueueNodes6_OsCore1_Dyn[OS_CFG_NUM_TASKQUEUE6_OSCORE1_SLOTS];
#define OS_STOP_SEC_CORE1_VAR_NOINIT_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_DequeConfigType, OS_CONST) OsCfg_Scheduler_OsCore0_TaskQueues[OS_CFG_NUM_TASKQUEUES] =
{
  {
    &OsCfg_TaskQueue0_OsCore0_Dyn,
    OsCfg_TaskQueueNodes0_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE0_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue1_OsCore0_Dyn,
    OsCfg_TaskQueueNodes1_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE1_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue2_OsCore0_Dyn,
    OsCfg_TaskQueueNodes2_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE2_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue3_OsCore0_Dyn,
    OsCfg_TaskQueueNodes3_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE3_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue4_OsCore0_Dyn,
    OsCfg_TaskQueueNodes4_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE4_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue5_OsCore0_Dyn,
    OsCfg_TaskQueueNodes5_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE5_OSCORE0_SLOTS
  },
  {
    &OsCfg_TaskQueue6_OsCore0_Dyn,
    OsCfg_TaskQueueNodes6_OsCore0_Dyn,
    OS_CFG_NUM_TASKQUEUE6_OSCORE0_SLOTS
  }
};
CONST(Os_SchedulerConfigType, OS_CONST) OsCfg_Scheduler_OsCore0 =
{
  {
    &OsCfg_Scheduler_OsCore0_BitArray_Dyn,
    OsCfg_Scheduler_OsCore0_BitField_Dyn,
    (uint16)OS_BITARRAY_SIZE(OS_CFG_NUM_TASKQUEUES),
    (uint16)OS_BITARRAY_LENGTH(OS_CFG_NUM_TASKQUEUES),
  },
  &OsCfg_Scheduler_OsCore0_Dyn,
  OsCfg_Scheduler_OsCore0_TaskQueues,
  OS_CFG_NUM_TASKQUEUES
};
#define OS_STOP_SEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
OS_LOCAL CONST(Os_DequeConfigType, OS_CONST) OsCfg_Scheduler_OsCore1_TaskQueues[OS_CFG_NUM_TASKQUEUES] =
{
  {
    &OsCfg_TaskQueue0_OsCore1_Dyn,
    OsCfg_TaskQueueNodes0_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE0_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue1_OsCore1_Dyn,
    OsCfg_TaskQueueNodes1_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE1_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue2_OsCore1_Dyn,
    OsCfg_TaskQueueNodes2_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE2_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue3_OsCore1_Dyn,
    OsCfg_TaskQueueNodes3_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE3_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue4_OsCore1_Dyn,
    OsCfg_TaskQueueNodes4_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE4_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue5_OsCore1_Dyn,
    OsCfg_TaskQueueNodes5_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE5_OSCORE1_SLOTS
  },
  {
    &OsCfg_TaskQueue6_OsCore1_Dyn,
    OsCfg_TaskQueueNodes6_OsCore1_Dyn,
    OS_CFG_NUM_TASKQUEUE6_OSCORE1_SLOTS
  }
};
CONST(Os_SchedulerConfigType, OS_CONST) OsCfg_Scheduler_OsCore1 =
{
  {
    &OsCfg_Scheduler_OsCore1_BitArray_Dyn,
    OsCfg_Scheduler_OsCore1_BitField_Dyn,
    (uint16)OS_BITARRAY_SIZE(OS_CFG_NUM_TASKQUEUES),
    (uint16)OS_BITARRAY_LENGTH(OS_CFG_NUM_TASKQUEUES),
  },
  &OsCfg_Scheduler_OsCore1_Dyn,
  OsCfg_Scheduler_OsCore1_TaskQueues,
  OS_CFG_NUM_TASKQUEUES
};
#define OS_STOP_SEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
