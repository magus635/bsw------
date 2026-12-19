/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_RxDlMon.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_RXDLMON_H)
# define COM_CFG_RXDLMON_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoReplaceSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduDmStateType, COM_CODE) Com_GetSizeOfRxPduDmState(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoType, COM_CODE) Com_GetSizeOfRxTOutInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetReportingRxTimeoutNotificationInd(Com_ReportingRxTimeoutNotificationIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndType, COM_CODE) Com_GetRxAccessInfoReplaceSigInd(Com_RxAccessInfoReplaceSigIndIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduDmStateType, COM_CODE) Com_GetRxPduDmState(Com_RxPduDmStateIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType, COM_CODE) Com_IsRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfRxTOutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxTOutInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType, COM_CODE) Com_IsReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxTOutInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxPduDmState(Com_RxPduDmStateIterType Index, Com_RxPduDmStateType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduDmState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxTOutInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingRxTimeoutNotificationInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoReplaceSigInd(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduDmState(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetSizeOfReportingRxTimeoutNotificationInd(void)
{
  return (Com_SizeOfReportingRxTimeoutNotificationIndType) Com_GetSizeOfReportingRxTimeoutNotificationIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxAccessInfoReplaceSigIndType, COM_CODE) Com_GetSizeOfRxAccessInfoReplaceSigInd(void)
{
  return (Com_SizeOfRxAccessInfoReplaceSigIndType) Com_GetSizeOfRxAccessInfoReplaceSigIndOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxPduDmStateType, COM_CODE) Com_GetSizeOfRxPduDmState(void)
{
  return (Com_SizeOfRxPduDmStateType) Com_GetSizeOfRxPduDmStateOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxTOutInfoType, COM_CODE) Com_GetSizeOfRxTOutInfo(void)
{
  return (Com_SizeOfRxTOutInfoType) Com_GetSizeOfRxTOutInfoOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndType, COM_CODE) Com_GetReportingRxTimeoutNotificationInd(Com_ReportingRxTimeoutNotificationIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxTimeoutNotificationIndType) (Com_GetReportingRxTimeoutNotificationIndOfPCConfig()[(Index)]);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndType, COM_CODE) Com_GetRxAccessInfoReplaceSigInd(Com_RxAccessInfoReplaceSigIndIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxPduDmStateType, COM_CODE) Com_GetRxPduDmState(Com_RxPduDmStateIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduDmStateType) (Com_GetRxPduDmStateOfPCConfig()[(Index)]);
}
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfoType) (Com_GetRxTOutInfoOfPCConfig()[(Index)].ReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo);
}
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfoType) (Com_GetRxTOutInfoOfPCConfig()[(Index)].ReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndEndIdxOfRxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType, COM_CODE) Com_GetRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndStartIdxOfRxTOutInfoType) (0u);
}
COM_LOCAL_INLINE FUNC(Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType, COM_CODE) Com_IsRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxAccessInfoReplaceSigIndUsedOfRxTOutInfoType) ((FALSE) != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ComTimerInfoIdxOfRxTOutInfoType, COM_CODE) Com_GetComTimerInfoIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ComTimerInfoIdxOfRxTOutInfoType) ((Com_ComTimerInfoIdxOfRxTOutInfoType)((Index)));
}
COM_LOCAL_INLINE FUNC(Com_MainFunctionRxStructIdxOfRxTOutInfoType, COM_CODE) Com_GetMainFunctionRxStructIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MainFunctionRxStructIdxOfRxTOutInfoType) 0u;
}
COM_LOCAL_INLINE FUNC(Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType, COM_CODE) Com_IsReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ReportingRxTimeoutNotificationIndUsedOfRxTOutInfoType) (((TRUE)) != FALSE);
}
COM_LOCAL_INLINE FUNC(Com_RxPduInfoIdxOfRxTOutInfoType, COM_CODE) Com_GetRxPduInfoIdxOfRxTOutInfo(Com_RxTOutInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_RxPduInfoIdxOfRxTOutInfoType) ((Com_RxPduInfoIdxOfRxTOutInfoType)((Index)));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetRxPduDmState(Com_RxPduDmStateIterType Index, Com_RxPduDmStateType Value)
{
  Com_GetRxPduDmStateOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigInd(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduDmState(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasComTimerInfoIdxOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMainFunctionRxStructIdxOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndEndIdxOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndStartIdxOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReportingRxTimeoutNotificationIndUsedOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndEndIdxOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndStartIdxOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxAccessInfoReplaceSigIndUsedOfRxTOutInfo(void)
{
  return (boolean) (FALSE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxPduInfoIdxOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReportingRxTimeoutNotificationInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxAccessInfoReplaceSigInd(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxPduDmState(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxTOutInfo(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_RXDLMON_H */
