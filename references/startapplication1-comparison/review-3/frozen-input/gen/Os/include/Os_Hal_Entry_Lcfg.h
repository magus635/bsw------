#ifndef OS_HAL_ENTRY_LCFG_H
# define OS_HAL_ENTRY_LCFG_H
# include "Std_Types.h"
# include "Os_Hal_Core_Types.h"
# include "Os_Hal_Compiler.h"
#define OS_START_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_ExceptionTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore0_ExceptionTable[8];
#define OS_STOP_SEC_EXCVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_VectorTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore0_VectorTable[992];
#define OS_STOP_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_VectorTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore0_FiqVectorTable[32];
#define OS_STOP_SEC_INTVEC_CORE0_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_ExceptionTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore1_ExceptionTable[8];
#define OS_STOP_SEC_EXCVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_VectorTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore1_VectorTable[992];
#define OS_STOP_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
extern CONST(Os_Hal_VectorTableEntryType, OS_CONST) OsCfg_Hal_Core_OsCore1_FiqVectorTable[32];
#define OS_STOP_SEC_INTVEC_CORE1_CONST_UNSPECIFIED
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CODE
#include "Os_MemMap_OsSections.h"
extern uint8 _OS_INTVEC_CODE_START[];
extern uint8 _OS_INTVEC_CODE_END[];
#define OS_STOP_SEC_INTVEC_CODE
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_EXCVEC_CORE0_CODE
#include "Os_MemMap_OsSections.h"
extern uint8 _OS_EXCVEC_CORE0_CODE_START[];
extern uint8 _OS_EXCVEC_CORE0_CODE_END[];
#define OS_STOP_SEC_EXCVEC_CORE0_CODE
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE0_CODE
#include "Os_MemMap_OsSections.h"
extern uint8 _OS_INTVEC_CORE0_CODE_START[];
extern uint8 _OS_INTVEC_CORE0_CODE_END[];
#define OS_STOP_SEC_INTVEC_CORE0_CODE
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_EXCVEC_CORE1_CODE
#include "Os_MemMap_OsSections.h"
extern uint8 _OS_EXCVEC_CORE1_CODE_START[];
extern uint8 _OS_EXCVEC_CORE1_CODE_END[];
#define OS_STOP_SEC_EXCVEC_CORE1_CODE
#include "Os_MemMap_OsSections.h"
#define OS_START_SEC_INTVEC_CORE1_CODE
#include "Os_MemMap_OsSections.h"
extern uint8 _OS_INTVEC_CORE1_CODE_START[];
extern uint8 _OS_INTVEC_CORE1_CODE_END[];
#define OS_STOP_SEC_INTVEC_CORE1_CODE
#include "Os_MemMap_OsSections.h"
#endif /* OS_HAL_ENTRY_LCFG_H */
