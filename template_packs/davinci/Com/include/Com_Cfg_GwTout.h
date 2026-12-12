[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_GWTOUT_H)
# define COM_CFG_GWTOUT_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwTimeoutInfoType, COM_CODE) Com_GetSizeOfGwTimeoutInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfGwTimeoutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfGwTimeoutInfo(Com_GwTimeoutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfGwTimeoutInfoType, COM_CODE) Com_GetTxPduInfoIdxOfGwTimeoutInfo(Com_GwTimeoutInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfGwTimeoutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfGwTimeoutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwTimeoutInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfGwTimeoutInfoType, COM_CODE) Com_GetSizeOfGwTimeoutInfo(void)
{
  return (Com_SizeOfGwTimeoutInfoType) Com_GetSizeOfGwTimeoutInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfGwTimeoutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfGwTimeoutInfo(Com_GwTimeoutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ComTimerInfoIdxOfGwTimeoutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfGwTimeoutInfoType, COM_CODE) Com_GetTxPduInfoIdxOfGwTimeoutInfo(Com_GwTimeoutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfGwTimeoutInfoType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasGwTimeoutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfGwTimeoutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfGwTimeoutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfGwTimeoutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
