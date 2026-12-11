[!AUTOSPACING!][!//
[!INCLUDE "../Com_Common.m"!][!//
[!CODE!][!//
[!NOCODE!][!//
[!CALL "Com_InitModel", "scope" = "'reporting'"!][!//
[!VAR "_repSize" = "num:i(number(substring-before(substring-after($g_Sizes, '|Reporting='), '|')))"!][!//
[!VAR "_hasRep" = "num:i($_repSize) > 0"!][!//
[!VAR "_repSpecs" = "concat(
  'MultiIndirection2FuncPtrIdxOfReporting|Com_MultiIndirection2FuncPtrIdxOfReportingType|Com_GetMultiIndirection2FuncPtrIdxOfReporting|Com_ReportingIterType Index~',
  'MultiIndirection2FuncPtrOfReporting|Com_MultiIndirection2FuncPtrOfReportingType|Com_GetMultiIndirection2FuncPtrOfReporting|Com_ReportingIterType Index')"!][!//
[!CALL "Com_HasAnyInGroup", "specList" = "$_repSpecs", "wantInStruct" = "'false'"!][!VAR "_hasRepDedup" = "$g_Ret"!][!//
[!ENDNOCODE!][!//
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
[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_repSpecs", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(ComRxIPduCalloutType, COM_CODE) Com_GetRxIPduCallouts(Com_RxIPduCalloutsIterType Index);
COM_LOCAL_INLINE FUNC(ComTxIPduCalloutType, COM_CODE) Com_GetTxIPduCallouts(Com_TxIPduCalloutsIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasRepDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitProtoGroup", "specList" = "$_repSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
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
[!IF "$g_HasNotif = 'true'"!][!//
  return (ComNotificationType) (Com_GetNotificationsOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (ComNotificationType) (NULL_PTR);
[!ENDIF!][!//
}
[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_repSpecs", "wantInStruct" = "'true'"!][!//
COM_LOCAL_INLINE FUNC(ComRxIPduCalloutType, COM_CODE) Com_GetRxIPduCallouts(Com_RxIPduCalloutsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$g_HasRxCo = 'true'"!][!//
  return (ComRxIPduCalloutType) (Com_GetRxIPduCalloutsOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (ComRxIPduCalloutType) (NULL_PTR);
[!ENDIF!][!//
}
COM_LOCAL_INLINE FUNC(ComTxIPduCalloutType, COM_CODE) Com_GetTxIPduCallouts(Com_TxIPduCalloutsIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
[!IF "$g_HasTxCo = 'true'"!][!//
  return (ComTxIPduCalloutType) (Com_GetTxIPduCalloutsOfPCConfig()[(Index)]);
[!ELSE!][!//
  return (ComTxIPduCalloutType) (NULL_PTR);
[!ENDIF!][!//
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!IF "$_hasRepDedup = 'true'"!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

[!CALL "Com_EmitUnitBodyGroup", "specList" = "$_repSpecs", "wantInStruct" = "'false'"!][!//

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

[!ENDIF!][!//
#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasNotifications(void)
{
  return (boolean) ([!IF "$g_HasNotif = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasReporting(void)
{
  return (boolean) ([!IF "$_hasRep"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrIdxOfReporting(void)
{
  return (boolean) ([!IF "$_hasRep"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) ([!IF "$_hasRep"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasRxIPduCallouts(void)
{
  return (boolean) ([!IF "$g_HasRxCo = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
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
  return (boolean) ([!IF "$g_HasTxCo = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsNotificationsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) ([!IF "$g_HasNotif = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) ([!IF "$g_HasTxCo = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRxIPduCalloutsMultiIndirection2FuncPtrOfReporting(void)
{
  return (boolean) ([!IF "$g_HasRxCo = 'true'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif /* COM_CFG_REPORTING_H */
[!ENDCODE!][!//
