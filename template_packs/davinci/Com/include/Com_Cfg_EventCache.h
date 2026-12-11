[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_EVENTCACHE_H)
# define COM_CFG_EVENTCACHE_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCEventCacheType, COM_CODE) Com_GetSizeOfCEventCache(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfVEventCacheType, COM_CODE) Com_GetSizeOfVEventCache(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_EventCacheArrayEndIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayEndIdxOfEventCache(Com_CEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayLengthOfEventCacheType, COM_CODE) Com_GetEventCacheArrayLengthOfEventCache(Com_CEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayStartIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayStartIdxOfEventCache(Com_CEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayReadIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayWriteIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayEndIdxOfEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayLengthOfEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayStartIdxOfEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfVEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasVEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayReadIdxOfEventCache(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayWriteIdxOfEventCache(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfCEventCacheType, COM_CODE) Com_GetSizeOfCEventCache(void)
{
  return (Com_SizeOfCEventCacheType) Com_GetSizeOfCEventCacheOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfVEventCacheType, COM_CODE) Com_GetSizeOfVEventCache(void)
{
  return (Com_SizeOfVEventCacheType) Com_GetSizeOfVEventCacheOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_EventCacheArrayEndIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayEndIdxOfEventCache(Com_CEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCacheArrayEndIdxOfEventCacheType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayLengthOfEventCacheType, COM_CODE) Com_GetEventCacheArrayLengthOfEventCache(Com_CEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCacheArrayLengthOfEventCacheType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayStartIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayStartIdxOfEventCache(Com_CEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCacheArrayStartIdxOfEventCacheType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayReadIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCacheArrayReadIdxOfEventCacheType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_EventCacheArrayWriteIdxOfEventCacheType, COM_CODE) Com_GetEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_EventCacheArrayWriteIdxOfEventCacheType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasCEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayEndIdxOfEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayLengthOfEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayStartIdxOfEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfCEventCache(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfVEventCache(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasVEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayReadIdxOfEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasEventCacheArrayWriteIdxOfEventCache(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubEventCacheArrayReadIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayReadIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubEventCacheArrayWriteIdxOfEventCache(Com_VEventCacheIterType Index, Com_EventCacheArrayWriteIdxOfEventCacheType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
