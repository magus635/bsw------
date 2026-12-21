#ifndef OS_HAL_LCFG_H
# define OS_HAL_LCFG_H
# include "Std_Types.h"
# include "Os_Cfg.h"
# include "Os_Types.h"
#define OS_CORE_ID_0 OS_CORE_ID_0
#define OS_CORE_ID_1 OS_CORE_ID_1
typedef enum
{
  OS_CORE_ID_MASTER = 0,
  OS_CORE_ID_0 = 0,
  OS_CORE_ID_1 = 1,
  OS_COREID_COUNT = 2
} CoreIdType;
typedef uint32 Os_Hal_AddressType;
typedef uint32 Os_Hal_StackType;
#define OS_HAL_STACK_FILL_PATTERN (Os_Hal_StackType) 0xAAAAAAAAuL
#endif /* OS_HAL_LCFG_H */
