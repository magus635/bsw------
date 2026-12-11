[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_CHECKUPDATEBIT_H)
# define COM_CFG_CHECKUPDATEBIT_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfUpdateBitInfoType, COM_CODE) Com_GetSizeOfUpdateBitInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_UbIdxOfUpdateBitInfoType, COM_CODE) Com_GetUbIdxOfUpdateBitInfo(Com_UpdateBitInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_UpdateBitMaskOfUpdateBitInfoType, COM_CODE) Com_GetUpdateBitMaskOfUpdateBitInfo(Com_UpdateBitInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfUpdateBitInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbIdxOfUpdateBitInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitMaskOfUpdateBitInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfUpdateBitInfoType, COM_CODE) Com_GetSizeOfUpdateBitInfo(void)
{
  return (Com_SizeOfUpdateBitInfoType) Com_GetSizeOfUpdateBitInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_UbIdxOfUpdateBitInfoType, COM_CODE) Com_GetUbIdxOfUpdateBitInfo(Com_UpdateBitInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UbIdxOfUpdateBitInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_UpdateBitMaskOfUpdateBitInfoType, COM_CODE) Com_GetUpdateBitMaskOfUpdateBitInfo(Com_UpdateBitInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_UpdateBitMaskOfUpdateBitInfoType) (0x00u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfUpdateBitInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUbIdxOfUpdateBitInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasUpdateBitMaskOfUpdateBitInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
