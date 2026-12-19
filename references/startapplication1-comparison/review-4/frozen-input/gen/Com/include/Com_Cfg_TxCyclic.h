/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_TxCyclic.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_TXCYCLIC_H)
# define COM_CFG_TXCYCLIC_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCycleTimeCntType, COM_CODE) Com_GetSizeOfCycleTimeCnt(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfCyclicSendRequestType, COM_CODE) Com_GetSizeOfCyclicSendRequest(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CycleTimeCntType, COM_CODE) Com_GetCycleTimeCnt(Com_CycleTimeCntIterType Index);
COM_LOCAL_INLINE FUNC(Com_CyclicSendRequestType, COM_CODE) Com_IsCyclicSendRequest(Com_CyclicSendRequestIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCyclicSendRequest(Com_CyclicSendRequestIterType Index, Com_CyclicSendRequestType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCycleTimeCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCyclicSendRequest(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCycleTimeCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCyclicSendRequest(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncCycleTimeCnt(Com_CycleTimeCntIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecCycleTimeCnt(Com_CycleTimeCntIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCycleTimeCntType, COM_CODE) Com_GetSizeOfCycleTimeCnt(void)
{
  return (Com_SizeOfCycleTimeCntType) Com_GetSizeOfCycleTimeCntOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfCyclicSendRequestType, COM_CODE) Com_GetSizeOfCyclicSendRequest(void)
{
  return (Com_SizeOfCyclicSendRequestType) Com_GetSizeOfCyclicSendRequestOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_CycleTimeCntType, COM_CODE) Com_GetCycleTimeCnt(Com_CycleTimeCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CycleTimeCntType) (Com_GetCycleTimeCntOfPCConfig()[(Index)]);
}
COM_LOCAL_INLINE FUNC(Com_CyclicSendRequestType, COM_CODE) Com_IsCyclicSendRequest(Com_CyclicSendRequestIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_CyclicSendRequestType) ((Com_GetCyclicSendRequestOfPCConfig()[(Index)]) != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value)
{
  Com_GetCycleTimeCntOfPCConfig()[(Index)] = (Value);
}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetCyclicSendRequest(Com_CyclicSendRequestIterType Index, Com_CyclicSendRequestType Value)
{
  Com_GetCyclicSendRequestOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCycleTimeCnt(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCyclicSendRequest(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCycleTimeCnt(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCyclicSendRequest(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncCycleTimeCnt(Com_CycleTimeCntIterType Index)
{
  Com_GetCycleTimeCntOfPCConfig()[(Index)]++;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecCycleTimeCnt(Com_CycleTimeCntIterType Index)
{
  Com_GetCycleTimeCntOfPCConfig()[(Index)]--;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value)
{
  Com_SetCycleTimeCnt(Index, (Com_GetCycleTimeCntOfPCConfig()[(Index)] + Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubCycleTimeCnt(Com_CycleTimeCntIterType Index, Com_CycleTimeCntType Value)
{
  Com_SetCycleTimeCnt(Index, (Com_GetCycleTimeCntOfPCConfig()[(Index)] - Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif  /* COM_CFG_TXCYCLIC_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg_TxCyclic.h
**********************************************************************************************************************/
