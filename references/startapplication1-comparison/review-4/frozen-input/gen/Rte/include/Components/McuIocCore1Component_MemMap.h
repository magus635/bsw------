/* Deliberately re-entrant. Each inclusion maps one component section. */
#ifdef McuIocCore1Component_START_SEC_CODE
# undef McuIocCore1Component_START_SEC_CODE
# define START_SEC_CODE
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_START_SEC_CONST_UNSPECIFIED
# undef McuIocCore1Component_START_SEC_CONST_UNSPECIFIED
# define START_SEC_CONST_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_START_SEC_VAR_NOINIT_UNSPECIFIED
# undef McuIocCore1Component_START_SEC_VAR_NOINIT_UNSPECIFIED
# define OS_START_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_START_SEC_VAR_INIT_UNSPECIFIED
# undef McuIocCore1Component_START_SEC_VAR_INIT_UNSPECIFIED
# define OS_START_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef McuIocCore1Component_START_SEC_VAR_ZERO_INIT_UNSPECIFIED
# define OS_START_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_STOP_SEC_CODE
# undef McuIocCore1Component_STOP_SEC_CODE
# define STOP_SEC_CODE
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_STOP_SEC_CONST_UNSPECIFIED
# undef McuIocCore1Component_STOP_SEC_CONST_UNSPECIFIED
# define STOP_SEC_CONST
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# undef McuIocCore1Component_STOP_SEC_VAR_NOINIT_UNSPECIFIED
# define OS_STOP_SEC_SystemApplication_OsCore1_VAR_NOINIT_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_STOP_SEC_VAR_INIT_UNSPECIFIED
# undef McuIocCore1Component_STOP_SEC_VAR_INIT_UNSPECIFIED
# define OS_STOP_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# include "MemMap.h"
#endif

#ifdef McuIocCore1Component_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# undef McuIocCore1Component_STOP_SEC_VAR_ZERO_INIT_UNSPECIFIED
# define OS_STOP_SEC_SystemApplication_OsCore1_VAR_UNSPECIFIED
# include "MemMap.h"
#endif

