[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'ecuc'"!][!//
[!ENDNOCODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_Initialization.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_INITIALIZATION_H)
# define COM_CFG_INITIALIZATION_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InitializedType, COM_CODE) Com_IsInitialized(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetInitialized(Com_InitializedType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitialized(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_InitializedType, COM_CODE) Com_IsInitialized(void)
{
  return (Com_InitializedType) (((*(Com_GetInitializedOfPCConfig()))) != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetInitialized(Com_InitializedType Value)
{
  (*(Com_GetInitializedOfPCConfig())) = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasInitialized(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif  /* COM_CFG_INITIALIZATION_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg_Initialization.h
**********************************************************************************************************************/
[!ENDCODE!]