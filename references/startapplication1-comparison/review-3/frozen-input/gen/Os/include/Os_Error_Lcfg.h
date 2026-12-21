#ifndef OS_ERROR_LCFG_H
# define OS_ERROR_LCFG_H
# include "Std_Types.h"
# include "Os_Error_Cfg.h"
# include "Os_Error_Types.h"
extern uint8 _OS_CODE_START[];
extern uint8 _OS_CODE_LIMIT[];
#define OS_START_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONSTP2CONST(Os_LinkerSectionLabelsType, OS_CONST, OS_CONST) OsCfg_OsCode_Sections[OS_CFG_NUM_OSCODE_SECTIONS + 1u];
#define OS_STOP_SEC_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#endif /* OS_ERROR_LCFG_H */
