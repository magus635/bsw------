/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Cfg_ISRThreshold.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_CFG_ISRTHRESHOLD_H)
# define COM_CFG_ISRTHRESHOLD_H

# include "Com_Lcfg.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfISRThresholdInfoType, COM_CODE) Com_GetSizeOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(Com_SizeOfThresholdCounterType, COM_CODE) Com_GetSizeOfThresholdCounter(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ISRLockTypeOfISRThresholdInfoType, COM_CODE) Com_GetISRLockTypeOfISRThresholdInfo(Com_ISRThresholdInfoIterType Index);
COM_LOCAL_INLINE FUNC(Com_ThresholdCounterType, COM_CODE) Com_GetThresholdCounter(Com_ThresholdCounterIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ThresholdValueOfISRThresholdInfoType, COM_CODE) Com_GetThresholdValueOfISRThresholdInfo(Com_ISRThresholdInfoIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasISRLockTypeOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasThresholdValueOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfThresholdCounter(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasThresholdCounter(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRXISRLockTypeOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTXISRLockTypeOfISRThresholdInfo(void);
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBOTHISRLockTypeOfISRThresholdInfo(void);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncThresholdCounter(Com_ThresholdCounterIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecThresholdCounter(Com_ThresholdCounterIterType Index);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value);

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_SizeOfISRThresholdInfoType, COM_CODE) Com_GetSizeOfISRThresholdInfo(void)
{
  return (Com_SizeOfISRThresholdInfoType) Com_GetSizeOfISRThresholdInfoOfPCConfig();
}
COM_LOCAL_INLINE FUNC(Com_SizeOfThresholdCounterType, COM_CODE) Com_GetSizeOfThresholdCounter(void)
{
  return (Com_SizeOfThresholdCounterType) Com_GetSizeOfThresholdCounterOfPCConfig();
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ISRLockTypeOfISRThresholdInfoType, COM_CODE) Com_GetISRLockTypeOfISRThresholdInfo(Com_ISRThresholdInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ISRLockTypeOfISRThresholdInfoType) (Com_GetISRThresholdInfoOfPCConfig()[(Index)].ISRLockTypeOfISRThresholdInfo);
}
COM_LOCAL_INLINE FUNC(Com_ThresholdCounterType, COM_CODE) Com_GetThresholdCounter(Com_ThresholdCounterIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ThresholdCounterType) (Com_GetThresholdCounterOfPCConfig()[(Index)]);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(Com_ThresholdValueOfISRThresholdInfoType, COM_CODE) Com_GetThresholdValueOfISRThresholdInfo(Com_ISRThresholdInfoIterType Index)
{
  COM_DUMMY_STATEMENT(Index);
  return (Com_ThresholdValueOfISRThresholdInfoType) 1u;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SetThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value)
{
  Com_GetThresholdCounterOfPCConfig()[(Index)] = (Value);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasISRLockTypeOfISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasThresholdValueOfISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasSizeOfThresholdCounter(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_HasThresholdCounter(void)
{
  return (boolean) (TRUE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsRXISRLockTypeOfISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsTXISRLockTypeOfISRThresholdInfo(void)
{
  return (boolean) (TRUE != FALSE);
}
COM_LOCAL_INLINE FUNC(boolean, COM_CODE) Com_ExistsBOTHISRLockTypeOfISRThresholdInfo(void)
{
  return (boolean) (FALSE != FALSE);
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_IncThresholdCounter(Com_ThresholdCounterIterType Index)
{
  Com_GetThresholdCounterOfPCConfig()[(Index)]++;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_DecThresholdCounter(Com_ThresholdCounterIterType Index)
{
  Com_GetThresholdCounterOfPCConfig()[(Index)]--;
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_AddThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value)
{
  Com_SetThresholdCounter(Index, (Com_GetThresholdCounterOfPCConfig()[(Index)] + Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#define COM_START_SEC_CODE
#include "Com_MemMap.h"

COM_LOCAL_INLINE FUNC(void, COM_CODE) Com_SubThresholdCounter(Com_ThresholdCounterIterType Index, Com_ThresholdCounterType Value)
{
  Com_SetThresholdCounter(Index, (Com_GetThresholdCounterOfPCConfig()[(Index)] - Value));
}

#define COM_STOP_SEC_CODE
#include "Com_MemMap.h"

#endif  /* COM_CFG_ISRTHRESHOLD_H */
/**********************************************************************************************************************
  END OF FILE: Com_Cfg_ISRThreshold.h
**********************************************************************************************************************/
