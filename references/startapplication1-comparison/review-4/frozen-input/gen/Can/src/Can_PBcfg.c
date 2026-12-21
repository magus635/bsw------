/**************************************************************************************************
*
***************************************************************************************************/
/**************************************************************************************************
*   FileName             : Can_PBCfg.c
*
*   Platform             : AUTOSAR
*
*   Peripheral           : MCAN
*
*   brief                : This file will generate by EB tresos or Configurator Tools.
*
*   Autosar Version      : 4.4.0
*
*   Build Version        : Cortex-R52+/THA6xxx
*
*   Copyright (c) 2024 Tongxin Micro Co., Ltd. All Rights Reserved.
*
****************************************************************************************************/

/***************************************************************************************************
*                               Include
***************************************************************************************************/
#include "ComStack_Types.h"
#include "Can_GeneralTypes.h"
#include "Can_Cfg.h"
#include "Can.h"
/***************************************************************************************************
*                               Local Macros
****************************************************************************************************/
/* Hardware object mapped to Core0 */
#define CAN_USED_HRH_MB_MAX_NUM_TO_CORE0             (1U)
#define CAN_USED_HTH_MB_MAX_NUM_TO_CORE0             (1U)

/***************************************************************************************************
*                               Local Variables
****************************************************************************************************/
/****************************************************************************************************
**                          Global Function Definitions                                            **
****************************************************************************************************/

/***************************************************************************************************
*                               Local Constants
****************************************************************************************************/
#define CAN_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
#include "Can_MemMap.h"
/***************************************************************************************************
*                        Hardware Filter Configurations
****************************************************************************************************/
static CONST(CanHwFilterType, CAN_CONST) Can_HwFilter_CfgSet[1U]=
{
    /* Controller Descriptor of CN_CAN3_1a6c13b2_Rx*/
    {
        CAN_FILTER_ID_TYPE_STANDARD,  /* FilterType */
        (uint8)0U,                    /* StandardFilterIndex,invalid when extended frames */
        (uint8)0U,                    /* ExtendedFilterIndex,invalid when standard frames */
        (uint32)0x0U,               /* CanHwFilterCode */
        (uint32)0x0U,               /* CanHwFilterMask */

        (uint8)CAN_FILTERELECFG_STORE_FIFO0,
        (uint8)CAN_FILTERTYPE_CLASSIC,
        (uint8)CAN_RX_FIFO0,
    },
};
/***************************************************************************************************
*                       Hardware Object(s) Configurations
****************************************************************************************************/
/**
* +---------------------------------------+---------+-------+-----------+
* |                                       | POLLING | MIXED | INTERRUPT |
* +---------------------------------------+---------+-------+-----------+
* | CanHardwareObjectUsesPolling  = TRUE  |   O     |  O    |    X      |
* | CanHardwareObjectUsesPolling  = FALSE |   O     |  X    |    X      |
* +---------------------------------------+---------+-------+-----------+
*/
static CONST(Can_HardwareObjectType, CAN_CONST) Can_HardwareObj_MBCfgSet[CAN_USED_HOH_MB_MAX_NUM] =
{
    /*CN_CAN3_90a9bc3b_Tx*/
    {
        (Can_HandleType)BASIC_CAN,   /*HandleType*/
        (uint16)4U,                 /*CanHwObjectCount*/
        (uint16)1U,                 /*CanHwFIFOThreshold*/
        CANID_TYPE_STANDARD,        /*CanFrameIdType*/
        (uint16)0U,                 /*Hardware Object ID*/
        (Can_ObjectType)CAN_TRANSMIT,/*Object_Type*/

        (boolean)FALSE,             /*Porcessing:INTERRUPT*/


        (uint8)0U,                  /* ControllerId - based on the order from CanController list */

        (uint8)0U,                  /* CanMainFuncRWPeriodRef handle reference is from CanMainFunctionRWPeriods_0 */
        NULL_PTR,    /* HwFilterPtr */

        0U,                 /* Tx Queue Elements Index,In case of mixed configurations where dedicated Tx Buffers are combined with a Tx FIFO
        or a Tx Queue, the Put and Get Indices indicate the number of the Tx Buffer starting with the first dedicated Tx Buffers. */
        (Can_MsgRamType)CAN_MSG_QUEUE, /* MsgRamType */
    },
    /*CN_CAN3_1a6c13b2_Rx*/
    {
        (Can_HandleType)BASIC_CAN,   /*HandleType*/
        (uint16)2U,                 /*CanHwObjectCount*/
        (uint16)1U,                 /*CanHwFIFOThreshold*/
        CANID_TYPE_STANDARD,        /*CanFrameIdType*/
        (uint16)1U,                 /*Hardware Object ID*/
        (Can_ObjectType)CAN_RECEIVE,/*Object_Type*/


        (boolean)FALSE,             /*Porcessing:INTERRUPT*/


        (uint8)0U,                  /* ControllerId - based on the order from CanController list */

        (uint8)0U,                  /* CanMainFuncRWPeriodRef handle reference is from CanMainFunctionRWPeriods_0 */
        &Can_HwFilter_CfgSet[0],    /* HwFilterPtr */

        0U, /* RxFIFO0 Elements Index,The starting Elements Index of each Controller's RxFIFO must be 0 */
        (Can_MsgRamType)CAN_MSG_FIFO0, /* MsgRamType */
    },
};
#define CAN_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
#include "Can_MemMap.h"
/***************************************************************************************************
*                       CAN CONTROLLER(s) OF CORE0 CONFIGURATIONS START
****************************************************************************************************/
#define CAN_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
#include "Can_MemMap.h"
/***************************************************************************************************
*                       HardwareObject Mapping List
****************************************************************************************************/
static const Can_HwHandleType Can_HohToCfgSetCore0[CAN_USED_HOH_MB_MAX_NUM_TO_CORE0] =
{
    0U,     /* The index of HardwareObject0(assigned to Core0) in HardwareObject list */
    1U,     /* The index of HardwareObject1(assigned to Core0) in HardwareObject list */

};

static const uint8 Can_RxFifoIndexToHwObjectId0[1U]=
{
    1U    /* The index of HardwareObject1 with FIFO (assigned to Core0 Controller0) in HardwareObject list */
};
static const uint8 CanTxBufferAndFIFOIndexToHwObjectId0[1U]=
{
    0U    /* The index of HardwareObject0 with buffer and FIFO (assigned to Core0 Controller0) in HardwareObject list */
};

/***************************************************************************************************
*                        CAN_CONTROLLER_02 Can Baudrate Configurations
****************************************************************************************************/
static CONST(Can_ControllerBaudrateType, CAN_CONST) Can_BaudrateCfgSet_Controller0[1U]=
{
    {
        (uint16)500U, /*ControllerBaudRate in kbps*/
        (uint16)0U, /*ControllerBaudRateConfigID */
        {
            (uint16)3U, /*ControllerSyncJumpWidth*/
            (uint16)4U, /*ControllerPRESDIV*/
            (uint8)10U, /*CanControllerPropSeg+CanControllerSeg1*/
            (uint8)3U, /*ControllerSeg2*/
        },
    },
};
/***************************************************************************************************
*                        Message RAM Configurations
****************************************************************************************************/
static CONST(Can_ControllerMsgRAMConfigType, CAN_CONST) Can_ControllerMsgRAMMapConfigCore0[CAN_USED_CONTROLLER_MAX_NUM_TO_CORE0]=
{
    {
        /* Start Address of each section within the Message RAM */
        {
            /* CAN_CONTROLLER_02 Message RAM Start Address :0xc0098000 */
            0xc0098000U,     /* Standard Filter List Start Address #1 */
            0x00000000U,     /* Extended Filter List Start Address #0 */
            0xc0098004U,     /* Rx FIFO 0 Start Address #2 */
            0x00000000U,     /* Rx FIFO 1 Start Address #0 */
            0x00000000U,     /* Rx Buffer Start Address #0 */
            0xc0098024U,     /* Tx Event FIFO Start Address #1 */
            0xc0098044U      /* Tx Buffers Start Address #0 */
            /* CAN_CONTROLLER_02 Message RAM End Address :0xc0098084 */
        },
        {
            (uint8)CAN_RXFIFOMODE_BLOCKING, /* Rx FIFO 0 operating mode */
            (uint8)CAN_RXFIFOMODE_BLOCKING, /* Rx FIFO 1 operating mode */
            0x1U,                    /* RxFIFO0Threshold */
            0x0U,                    /* RxFIFO1Threshold */
            (uint8)CAN_DATAFIELDSIZE_8,     /* RX FIFO 0 data field size */
            (uint8)CAN_DATAFIELDSIZE_8,     /* RX FIFO 1 data field size */
            (uint8)CAN_DATAFIELDSIZE_8,     /* Rx Buffer data field size */
            0x0U,                    /* Number of Dedicated Rx Buffer elements */
            0x2U,                    /* Number of Rx FIFO0 Elements */
            0x0U                     /* Number of Rx FIFO1 Elements */

        },
        {
            (uint8)CAN_TX_FIFO_OPERATION,   /* Tx FIFO/Queue Mode */
            (uint8)CAN_DATAFIELDSIZE_8,     /* Tx buffer data field size */
            0x0U,                    /* Number of Dedicated Tx Buffers */
            0x4U,                    /* Number of Tx Buffers used for Tx FIFO/Queue */
            0x4U,                    /* Number of Tx Event FIFO elements */
            0x0U                     /* Tx event FIFO water mark level */
        },
        {
            (uint8)CAN_REJECT_REMOTE,           /* SWS_Can_00237:reject the remote frames with standard id */
            (uint8)CAN_REJECT_REMOTE,           /* SWS_Can_00237:reject the remote frames with extended id */
            (uint8)CAN_NOMATCHINGFRAME_REJECT,  /* Reject the non-matching extended message ID */
            (uint8)CAN_NOMATCHINGFRAME_REJECT,  /* Reject the non-matching standard message ID */
            0x1U,                        /* Number of standard Message ID filters. */
            0x0U,                        /* Number of extended Message ID filters */
        },
        0U,                                   /* Total number of RX buffer used */
        1U,                                   /* Total number of RX FIFO used */
        1U,                                   /* Total number of Hth */
        NULL_PTR,
        &Can_RxFifoIndexToHwObjectId0[0],     /* Rx FIFO index list */
        &CanTxBufferAndFIFOIndexToHwObjectId0[0]   /* Hth index list */
    }
};
/***************************************************************************************************
*                        Can Controller(s) General Configurations
****************************************************************************************************/
static CONST(Can_ControllerConfigType, CAN_CONST) Can_ControllerCfgSetCore0[CAN_USED_CONTROLLER_MAX_NUM_TO_CORE0] =
{
    /*Can Controller0 Configuration*/
    {
        (Can_ProcessingType)CAN_INTERRUPT,      /*BusoffProcessing*/
        (boolean)TRUE,                    /*Activation*/
        (uint8)CAN_CONTROLLER_02,         /*PhysicalID*/
        (CAN_NODE*)CAN_CONTROLLER_02_BASE_ADDRESS,         /*Physical Address*/
        (uint8)0U,                        /*LogicalID*/
        (Can_ProcessingType)CAN_INTERRUPT,      /*RxProcessing*/
        (Can_ProcessingType)CAN_INTERRUPT,      /*TxProcessing*/
        (Can_InterruptStateType)CAN_INTERRUPT_ACTIVE,        /*InterruptState*/
        (uint8)0U,                            /*DefaultBaudrate*/
        &Can_BaudrateCfgSet_Controller0[0],   /*BaudrateCfg*/
        (uint8)1U,                              /*NumberofBaudrate*/
        &Can_ControllerMsgRAMMapConfigCore0[0]  /*MsgRAM map to Controller list*/
    },
};
/***************************************************************************************************
*                       Can Controller Usage Informations
****************************************************************************************************/
static const Can_CoreConfigType Can_CoreConfigCore0 =
{
    (Can_IdType)CAN_USED_CONTROLLER_MAX_NUM_TO_CORE0,       /* Maximum number of the Controller(assigned to the core0) */
    &Can_ControllerCfgSetCore0[0],                          /* Can configuration information of core0 */
    (Can_HwHandleType)CAN_USED_HRH_MB_MAX_NUM_TO_CORE0,     /* Maximum number of the HRH(assigned to the core0) */
    (Can_HwHandleType)CAN_USED_HTH_MB_MAX_NUM_TO_CORE0,     /* Maximum number of the HTH(assigned to the core0) */
    (Can_HwHandleType)CAN_USED_HOH_MB_MAX_NUM_TO_CORE0,     /* Maximum number of the HOH(assigned to the core0) */
    &Can_HohToCfgSetCore0[0]                                /* Hardware object index at Hardware Object Config Sets list */
};

#define CAN_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
#include "Can_MemMap.h"
/***************************************************************************************************
*                       CAN CONTROLLER(s) OF CORE0 CONFIGURATIONS STOP
****************************************************************************************************/

/***************************************************************************************************
*                       CAN CONTROLLER(s) OF CORE1 CONFIGURATIONS START
****************************************************************************************************/
/***************************************************************************************************
*                       CAN CONTROLLER(s) OF CORE1 CONFIGURATIONS STOP
****************************************************************************************************/


#define CAN_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
#include "Can_MemMap.h"
/***************************************************************************************************
*                       Can Controller Allocation Mapping List
****************************************************************************************************/
static const Mcal_CoreType Can_ControllerMapList[CAN_USED_CONTROLLER_MAX_NUM] =
{
    MCAL_CORE0    /* Controller<0>(assigned to Core<0>)*/

};

/***************************************************************************************************
*                       Can Controller Index Mapping List
*   CanControllerId                              Can_ControllerGlobalStatus_Corei/
*                                                Can_ControllerCfgSetCorei
*   +-----------------------+                    +-------+
*   | CanController0(Core0) |   -------------->  |   0   |
*   +-----------------------+                    +-------+
*   | CanController1(Core0) |   -------------->  |   1   |
*   +-----------------------+                    +-------+
*   | CanController2(Core1) |   -------------->  |   0   |
*   +-----------------------+                    +-------+
*   | CanController3(Core2) |   -------------->  |   0   |
*   +-----------------------+                    +-------+
****************************************************************************************************/
static const uint8 Can_ControllerToCoreMap[CAN_USED_CONTROLLER_MAX_NUM] =
{
    0U /* Controller<0>(assigned to Core0) in Controller list index <0> */
};

/***************************************************************************************************
*                       Hardware Object Status Mapping List
*
*   CanObjectId(CanHwObjectCount)                  Can_MBGlobalStatus_Corei
*   +-------------------------+                    +-------+
*   | ID0(CanHwObjectCount=1) |   -------------->  |   0   |
*   +-------------------------+                    +-------+
*   | ID1(CanHwObjectCount=3) |   -------------->  |   1   |
*   +-------------------------+                    +-------+
*   | ID2(CanHwObjectCount=1) |   ---------        |   2   |
*   +-------------------------+            |       +-------+
*   | ID3(CanHwObjectCount=2) |   ------   |       |   3   |
*   +-------------------------+         |  |       +-------+
*                                       |   ---->  |   4   | 
*                                       |          +-------+
*                                        ------->  |   5   | 
*                                                  +-------+
*   
****************************************************************************************************/
static const uint16 Can_HwObjectToCoreIndexMap[CAN_USED_HOH_MB_MAX_NUM] =
{
    0U, /* CanObjectId<0> CanHwObjectCount=4 in (assigned to Core0) Can_MBGlobalStatus_Corei index */
    4U /* CanObjectId<1> CanHwObjectCount=2 in (assigned to Core0) Can_MBGlobalStatus_Corei index */
};
/***************************************************************************************************
*                       Can Driver Configuration Set
****************************************************************************************************/
const Can_ConfigType Can_ConfigSet[CAN_CONFIG_COUNT] =
{
    {
        /* CanController Config Sets of all cores */
        {
            &Can_CoreConfigCore0,         /* Can Controller configuration of Core0 */
            NULL_PTR                      /* Can Controller configuration of Core1 */
        },
        &Can_HardwareObj_MBCfgSet[0],     /* Hardware Object Config Sets of all cores */
        &Can_ControllerToCoreMap[0],      /* Mapping can controller ID to global controller status of each core */
        &Can_HwObjectToCoreIndexMap[0],   /* Mapping hardware object ID to global mailbox status of each core */
        &Can_ControllerMapList[0]         /* Mapping can controller ID to CoreID */
    }
};
#define CAN_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
#include "Can_MemMap.h"

