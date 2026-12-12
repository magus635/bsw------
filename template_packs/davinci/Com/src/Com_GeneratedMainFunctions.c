[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'ecuc'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_GeneratedMainFunctions.c
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#define V_IL_ASRCOMCFG5_MAINFUNCTION_SOURCE

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "Com_Lcfg.h"
#include "Com_MainFunctions.h"
#include "SchM_Com.h"

/**********************************************************************************************************************
  GLOBAL FUNCTIONS
**********************************************************************************************************************/
#define COM_START_SEC_CODE
#include "Com_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

FUNC(void, COM_CODE) Com_MainFunctionRx_[!"$g_MainRx"!](void)
{
  Com_MainFunctionRxStructIterType id = ComConf_ComMainFunctionRx_[!"$g_MainRx"!];
  Com_MainFunctionRxInternal(id);
}

FUNC(void, COM_CODE) Com_MainFunctionTx_[!"$g_MainTx"!](void)
{
  Com_MainFunctionTxStructIterType id = ComConf_ComMainFunctionTx_[!"$g_MainTx"!];
  Com_MainFunctionTxInternal(id);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

/**********************************************************************************************************************
  END OF FILE: Com_GeneratedMainFunctions.c
**********************************************************************************************************************/
[!ENDCODE!]