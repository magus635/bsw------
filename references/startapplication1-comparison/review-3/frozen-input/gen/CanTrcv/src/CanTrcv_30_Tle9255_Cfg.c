

/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: CanTrcv_30_Tle9255_Cfg.c
 *            Module: CanTrcv
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

/* PRQA S 0777 EOF */ /* MD_MSR_Rule5.1 */
/* PRQA S 0779 EOF */ /* MD_MSR_Rule5.2 */

/**********************************************************************************************************************
  INCLUDES
**********************************************************************************************************************/
#include "CanTrcv_30_Tle9255.h"

/**********************************************************************************************************************
  VERSION DEFINES (Adapted with: ESCAN00086365)
**********************************************************************************************************************/
#if (DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_MAJOR_VERSION != 0x01u)
# error "CanTrcv_30_30_Tle9255_Cfg.c : Incompatible DRVTRANS_30_TLE9255_GENTOOL_CFG5_MAJOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_MINOR_VERSION != 0x01u)
# error "CanTrcv_30_30_Tle9255_Cfg.c : Incompatible DRVTRANS_30_TLE9255_GENTOOL_CFG5_MINOR_VERSION in generated File!"
#endif

#if (DRVTRANS_CAN_30_TLE9255_GENTOOL_CFG5_PATCH_VERSION != 0x00u)
# error "CanTrcv_30_30_Tle9255_Cfg.c : Incompatible DRVTRANS_30_TLE9255_GENTOOL_CFG5_PATCH_VERSION in generated File!"
#endif


/**********************************************************************************************************************
    ADDITIONAL (HW SPECIFIC)
**********************************************************************************************************************/



/**********************************************************************************************************************
  ComStackLib
**********************************************************************************************************************/
/**********************************************************************************************************************
  LOCAL DATA PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: LOCAL DATA TYPES AND STRUCTURES
**********************************************************************************************************************/


/**********************************************************************************************************************
  LOCAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: LOCAL DATA
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: LOCAL DATA
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
/**********************************************************************************************************************
  CanTrcv_30_Tle9255_ChannelUsed
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_ChannelUsedType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_ChannelUsed[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     ChannelUsed  */
  /* 0 */ TRUE
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_PnCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_PnCfg
  \details
  Element       Description
  Baudrate      Baudrate register
  CanId0        CAN identifier register 0 [Std: don't care, Ext: ID07..ID00]
  CanId1        CAN identifier register 1 [Std: don't care, Ext: ID15..ID08]
  CanId2        CAN identifier register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanId3        CAN identifier register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  CanIdMask0    CAN identifier mask register 0 [Std: don't care, Ext: ID07..ID00]
  CanIdMask1    CAN identifier mask register 1 [Std: don't care, Ext: ID15..ID08]
  CanIdMask2    CAN identifier mask register 2 [Std: ID05..ID00: Ext: ID23..ID16]
  CanIdMask3    CAN identifier mask register 3 [Std: ID10..ID06, Ext: ID28..ID24]
  DlcControl    DLC control register
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_PnCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnCfg[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    Baudrate                       CanId0                               CanId1  CanId2  CanId3  CanIdMask0                            CanIdMask1  CanIdMask2  CanIdMask3  DlcControl */
  { /* 0 */ 4u  /* (=500 KBit/s) */, 0x00u  /* (CanId = 0x00000000u) */, 0x00u, 0x00u, 0x00u, 0x00u  /* (MASK=0x00000000u) */, 0x00u, 0x00u, 0x00u, 0x08u }
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_PnPayloadCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_PnPayloadCfg
  \details
  Element      Description
  DataMask0    Data mask register 0
  DataMask1    Data mask register 1
  DataMask2    Data mask register 2
  DataMask3    Data mask register 3
  DataMask4    Data mask register 4
  DataMask5    Data mask register 5
  DataMask6    Data mask register 6
  DataMask7    Data mask register 7
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_PnPayloadCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_PnPayloadCfg[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    DataMask0  DataMask1  DataMask2  DataMask3  DataMask4  DataMask5  DataMask6  DataMask7 */
  { /* 0 */ 0x00u, 0x00u, 0x00u, 0x00u, 0x00u, 0x00u, 0x00u, 0x00u }
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_SpiChannelCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_SpiChannelCfg
  \details
  Element                 Description
  CanTrcvSpiChRWData_0
  CanTrcvSpiChRWData_1
  CanTrcvSpiChRWData_2
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_SpiChannelCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiChannelCfg[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanTrcvSpiChRWData_0             CanTrcvSpiChRWData_1             CanTrcvSpiChRWData_2            */
  { /* 0 */ SpiConf_SpiChannel_SpiChannel_0, SpiConf_SpiChannel_SpiChannel_1, SpiConf_SpiChannel_SpiChannel_2 }
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_SpiSequenceCfg
**********************************************************************************************************************/
/** 
  \var    CanTrcv_30_Tle9255_SpiSequenceCfg
  \details
  Element                   Description
  CanTrcvSeqRWDataLarge 
  CanTrcvSeqRWDataMedium
  CanTrcvSeqRWDataNormal
*/ 
#define CANTRCV_30_TLE9255_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_SpiSequenceCfgType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_SpiSequenceCfg[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
    /* Index    CanTrcvSeqRWDataLarge                  CanTrcvSeqRWDataMedium                  CanTrcvSeqRWDataNormal                 */
  { /* 0 */ SpiConf_SpiSequence_SEQ_RW_DATA_LARGE, SpiConf_SpiSequence_SEQ_RW_DATA_MEDIUM, SpiConf_SpiSequence_SEQ_RW_DATA_NORMAL }
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WakeupByBusUsed
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_WakeupByBusUsedType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupByBusUsed[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupByBusUsed  */
  /* 0 */ FALSE
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CanTrcv_30_Tle9255_WakeupSource
**********************************************************************************************************************/
#define CANTRCV_30_TLE9255_START_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
CONST(CanTrcv_30_Tle9255_WakeupSourceType, CANTRCV_30_TLE9255_CONST) CanTrcv_30_Tle9255_WakeupSource[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  /* Index     WakeupSource  */
  /* 0 */ 0x00u
};
#define CANTRCV_30_TLE9255_STOP_SEC_CONST_8BIT
/*lint -save -esym(961, 19.1) */
#include "MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA
**********************************************************************************************************************/
