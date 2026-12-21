/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_Reporting.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_REPORTING_H)
# define COM_CFG_REPORTING_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfNotificationsType, COM_CODE) Com_GetSizeOfNotifications(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingType, COM_CODE) Com_GetSizeOfReporting(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfRxIPduCalloutsType, COM_CODE) Com_GetSizeOfRxIPduCallouts(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfTxIPduCalloutsType, COM_CODE) Com_GetSizeOfTxIPduCallouts(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(ComNotificationType, COM_CODE) Com_GetNotifications(Com_NotificationsIterType Index);
COM_LOCAL_INLINE FUNC(Com_MultiIndirection2FuncPtrIdxOfReportingType, COM_CODE) Com_GetMultiIndirection2FuncPtrIdxOfReporting(Com_ReportingIterType Index);
COM_LOCAL_INLINE FUNC(Com_MultiIndirection2FuncPtrOfReportingType, COM_CODE) Com_GetMultiIndirection2FuncPtrOfReporting(Com_ReportingIterType Index);
COM_LOCAL_INLINE FUNC(ComRxIPduCalloutType, COM_CODE) Com_GetRxIPduCallouts(Com_RxIPduCalloutsIterType Index);
COM_LOCAL_INLINE FUNC(ComTxIPduCalloutType, COM_CODE) Com_GetTxIPduCallouts(Com_TxIPduCalloutsIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasNotifications(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrIdxOfReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrOfReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxIPduCallouts(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfNotifications(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxIPduCallouts(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxIPduCallouts(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxIPduCallouts(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNotificationsMultiIndirection2FuncPtrOfReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfNotificationsType, COM_CODE) Com_GetSizeOfNotifications(void)
{
  return (Com_SizeOfNotificationsType) Com_GetSizeOfNotificationsOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfReportingType, COM_CODE) Com_GetSizeOfReporting(void)
{
  return (Com_SizeOfReportingType) Com_GetSizeOfReportingOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfRxIPduCalloutsType, COM_CODE) Com_GetSizeOfRxIPduCallouts(void)
{
  return (Com_SizeOfRxIPduCalloutsType) Com_GetSizeOfRxIPduCalloutsOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfTxIPduCalloutsType, COM_CODE) Com_GetSizeOfTxIPduCallouts(void)
{
  return (Com_SizeOfTxIPduCalloutsType) Com_GetSizeOfTxIPduCalloutsOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(ComNotificationType, COM_CODE) Com_GetNotifications(Com_NotificationsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (ComNotificationType) (Com_GetNotificationsOfPCConfig()[(Index)]);
}
COM_LOCAL_INLINE FUNC(Com_MultiIndirection2FuncPtrIdxOfReportingType, COM_CODE) Com_GetMultiIndirection2FuncPtrIdxOfReporting(Com_ReportingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MultiIndirection2FuncPtrIdxOfReportingType) (Com_GetReportingOfPCConfig()[(Index)].MultiIndirection2FuncPtrIdxOfReporting);
}
COM_LOCAL_INLINE FUNC(Com_MultiIndirection2FuncPtrOfReportingType, COM_CODE) Com_GetMultiIndirection2FuncPtrOfReporting(Com_ReportingIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_MultiIndirection2FuncPtrOfReportingType) (Com_GetReportingOfPCConfig()[(Index)].MultiIndirection2FuncPtrOfReporting);
}
COM_LOCAL_INLINE FUNC(ComRxIPduCalloutType, COM_CODE) Com_GetRxIPduCallouts(Com_RxIPduCalloutsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (ComRxIPduCalloutType) (Com_GetRxIPduCalloutsOfPCConfig()[(Index)]);
}
COM_LOCAL_INLINE FUNC(ComTxIPduCalloutType, COM_CODE) Com_GetTxIPduCallouts(Com_TxIPduCalloutsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (ComTxIPduCalloutType) (Com_GetTxIPduCalloutsOfPCConfig()[(Index)]);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasNotifications(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrIdxOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxIPduCallouts(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfNotifications(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfRxIPduCallouts(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfTxIPduCallouts(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasTxIPduCallouts(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNotificationsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_REPORTING_H */
