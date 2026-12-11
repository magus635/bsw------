[!AUTOSPACING!][!//
[!CODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_Types.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_TYPES_H)
# define COM_TYPES_H

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
# include "ComStack_Types.h"

/**********************************************************************************************************************
  GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
#if !defined (COM_LOCAL_INLINE)
# define COM_LOCAL_INLINE LOCAL_INLINE
#endif

/**********************************************************************************************************************
  GLOBAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
typedef P2FUNC(void, COM_APPL_CODE, ComNotificationType) (void);
typedef P2FUNC(boolean, COM_APPL_CODE, ComRxIPduCalloutType) (PduIdType PduId, P2CONST(PduInfoType, AUTOMATIC, COM_APPL_DATA) PduInfoPtr);
typedef P2FUNC(boolean, COM_APPL_CODE, ComTxIPduCalloutType) (PduIdType PduId, P2VAR(PduInfoType, AUTOMATIC, COM_APPL_DATA) PduInfoPtr);

typedef struct
{
  P2VAR(uint32, AUTOMATIC, COM_APPL_VAR) ptrToCache;
  uint32 cacheIndex;
  uint32 cacheMaxSize;
  uint32 numberOfElementsRead;
  boolean overflowOccurred;
} ComCacheType;

typedef struct
{
  P2VAR(void, AUTOMATIC, AUTOMATIC) dataPtr;
  PduLengthType dataLength;
} ComDataTypeVar;

typedef struct
{
  P2CONST(void, AUTOMATIC, AUTOMATIC) dataPtr;
  PduLengthType dataLength;
} ComDataTypeConst;

typedef uint16 Com_SignalIdType;

typedef uint16 Com_SignalGroupIdType;

typedef uint16 Com_IpduGroupIdType;

#endif  /* COM_TYPES_H */
/**********************************************************************************************************************
  END OF FILE: Com_Types.h
**********************************************************************************************************************/
[!ENDCODE!]