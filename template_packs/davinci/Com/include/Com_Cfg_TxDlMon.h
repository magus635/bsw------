[!AUTOSPACING!][!//
[!CODE!][!//
/* Generated from ECUC by the Com EB templates. */

#if !defined (COM_CFG_TXDLMON_H)
# define COM_CFG_TXDLMON_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingTxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingTxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTOutInfoType, COM_CODE) Com_GetSizeOfTxTOutInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndType, COM_CODE) Com_GetReportingTxTimeoutNotificationInd(Com_ReportingTxTimeoutNotificationIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfTxTOutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ModeOfTxTOutInfoType, COM_CODE) Com_GetModeOfTxTOutInfo(Com_TxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfoType, COM_CODE) Com_GetReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfoType, COM_CODE) Com_GetReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndUsedOfTxTOutInfoType, COM_CODE) Com_IsReportingTxTimeoutNotificationIndUsedOfTxTOutInfo(Com_TxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxTOutInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingTxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasModeOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndUsedOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxTOutInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALModeOfTxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNONEModeOfTxTOutInfo(void);

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingTxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingTxTimeoutNotificationInd(void)
{
  return (Com_SizeOfReportingTxTimeoutNotificationIndType) Com_GetSizeOfReportingTxTimeoutNotificationIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxTOutInfoType, COM_CODE) Com_GetSizeOfTxTOutInfo(void)
{
  return (Com_SizeOfTxTOutInfoType) Com_GetSizeOfTxTOutInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndType, COM_CODE) Com_GetReportingTxTimeoutNotificationInd(Com_ReportingTxTimeoutNotificationIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxTimeoutNotificationIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfTxTOutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ComTimerInfoIdxOfTxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ModeOfTxTOutInfoType, COM_CODE) Com_GetModeOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ModeOfTxTOutInfoType) (0x00u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfoType, COM_CODE) Com_GetReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfoType, COM_CODE) Com_GetReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_ReportingTxTimeoutNotificationIndUsedOfTxTOutInfoType, COM_CODE) Com_IsReportingTxTimeoutNotificationIndUsedOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingTxTimeoutNotificationIndUsedOfTxTOutInfoType) ((FALSE) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_TxPduInfoIdxOfTxTOutInfoType, COM_CODE) Com_GetTxPduInfoIdxOfTxTOutInfo(Com_TxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_TxPduInfoIdxOfTxTOutInfoType) (0u);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationInd(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingTxTimeoutNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasModeOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndEndIdxOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndStartIdxOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingTxTimeoutNotificationIndUsedOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxPduInfoIdxOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#define COM_START_SEC_CODE

#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNORMALModeOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNONEModeOfTxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE

#include "Com_MemMap.h"

#endif
[!ENDCODE!]
