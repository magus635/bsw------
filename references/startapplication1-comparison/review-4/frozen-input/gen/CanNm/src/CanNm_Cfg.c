#define CANNM_CFG_SOURCE

#include "CanNm_Cfg.h"
#include "PduR_Cfg.h"
#include "CanIf_Cfg.h"
#include "Nm.h"





#define CANNM_START_SEC_CONST_8
#include "CanNm_MemMap.h"
CONST(CanNm_SysToNmChIndType, CANNM_CONST) CanNm_SysToNmChInd[1] = {
    CANNM_NO_SYSTONMCHIND
};


#define CANNM_STOP_SEC_CONST_8
#include "CanNm_MemMap.h"






#define CANNM_START_SEC_VAR_CLEARED_8
#include "CanNm_MemMap.h"
VAR(CanNm_ModuleInitializedType, CANNM_VAR_CLEARED) CanNm_ModuleInitialized = FALSE;

#define CANNM_STOP_SEC_VAR_CLEARED_8
#include "CanNm_MemMap.h"



















