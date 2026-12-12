[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_REPETITION_H)
# define COM_CFG_REPETITION_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRepCntType, COM_CODE) Com_GetSizeOfRepCnt(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRepCycleCntType, COM_CODE) Com_GetSizeOfRepCycleCnt(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRepetitionInfoType, COM_CODE) Com_GetSizeOfRepetitionInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RepCntType, COM_CODE) Com_GetRepCnt(Com_RepCntIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepCycleCntType, COM_CODE) Com_GetRepCycleCnt(Com_RepCycleCntIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepCntFalseOfRepetitionInfoType, COM_CODE) Com_GetRepCntFalseOfRepetitionInfo(Com_RepetitionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepCntTrueOfRepetitionInfoType, COM_CODE) Com_GetRepCntTrueOfRepetitionInfo(Com_RepetitionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepPeriodFalseOfRepetitionInfoType, COM_CODE) Com_GetRepPeriodFalseOfRepetitionInfo(Com_RepetitionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepPeriodTrueOfRepetitionInfoType, COM_CODE) Com_GetRepPeriodTrueOfRepetitionInfo(Com_RepetitionInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfRepetitionInfoType, COM_CODE) Com_GetTxPduInfoIdxOfRepetitionInfo(Com_RepetitionInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRepCnt(Com_RepCntIterType Index, Com_RepCntType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RepCntPtrType, COM_CODE) Com_GetAddrRepCnt(Com_RepCntIterType Index);
COM_LOCAL_INLINE FUNC(Com_RepCycleCntPtrType, COM_CODE) Com_GetAddrRepCycleCnt(Com_RepCycleCntIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCycleCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCntFalseOfRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCntTrueOfRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepPeriodFalseOfRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepPeriodTrueOfRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfRepetitionInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepCycleCnt(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepetitionInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRepCnt(Com_RepCntIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRepCycleCnt(Com_RepCycleCntIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRepCnt(Com_RepCntIterType Index);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRepCycleCnt(Com_RepCycleCntIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRepCnt(Com_RepCntIterType Index, Com_RepCntType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRepCnt(Com_RepCntIterType Index, Com_RepCntType Value);
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfRepCntType, COM_CODE) Com_GetSizeOfRepCnt(void)
{
  return (Com_SizeOfRepCntType) Com_GetSizeOfRepCntOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRepCycleCntType, COM_CODE) Com_GetSizeOfRepCycleCnt(void)
{
  return (Com_SizeOfRepCycleCntType) Com_GetSizeOfRepCycleCntOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRepetitionInfoType, COM_CODE) Com_GetSizeOfRepetitionInfo(void)
{
  return (Com_SizeOfRepetitionInfoType) Com_GetSizeOfRepetitionInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RepCntType, COM_CODE) Com_GetRepCnt(Com_RepCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCntType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepCycleCntType, COM_CODE) Com_GetRepCycleCnt(Com_RepCycleCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCycleCntType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepCntFalseOfRepetitionInfoType, COM_CODE) Com_GetRepCntFalseOfRepetitionInfo(Com_RepetitionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCntFalseOfRepetitionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepCntTrueOfRepetitionInfoType, COM_CODE) Com_GetRepCntTrueOfRepetitionInfo(Com_RepetitionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCntTrueOfRepetitionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepPeriodFalseOfRepetitionInfoType, COM_CODE) Com_GetRepPeriodFalseOfRepetitionInfo(Com_RepetitionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepPeriodFalseOfRepetitionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RepPeriodTrueOfRepetitionInfoType, COM_CODE) Com_GetRepPeriodTrueOfRepetitionInfo(Com_RepetitionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepPeriodTrueOfRepetitionInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfRepetitionInfoType, COM_CODE) Com_GetTxPduInfoIdxOfRepetitionInfo(Com_RepetitionInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfRepetitionInfoType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRepCnt(Com_RepCntIterType Index, Com_RepCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_RepCntPtrType, COM_CODE) Com_GetAddrRepCnt(Com_RepCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCntPtrType) (NULL_PTR);
}
COM_LOCAL_INLINE FUNC(Com_RepCycleCntPtrType, COM_CODE) Com_GetAddrRepCycleCnt(Com_RepCycleCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RepCycleCntPtrType) (NULL_PTR);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCnt(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCycleCnt(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCntFalseOfRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepCntTrueOfRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepPeriodFalseOfRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRepPeriodTrueOfRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfRepetitionInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepCnt(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepCycleCnt(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRepetitionInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRepCnt(Com_RepCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncRepCycleCnt(Com_RepCycleCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRepCnt(Com_RepCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecRepCycleCnt(Com_RepCycleCntIterType Index)
{
  COM_DUMMY_STATEMENT(Index);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRepCnt(Com_RepCntIterType Index, Com_RepCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRepCnt(Com_RepCntIterType Index, Com_RepCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}
COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubRepCycleCnt(Com_RepCycleCntIterType Index, Com_RepCycleCntType Value)
{
  COM_DUMMY_STATEMENT(Index);
  COM_DUMMY_STATEMENT(Value);

}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
