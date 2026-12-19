/***************************************************************************************************
*
****************************************************************************************************/
/***************************************************************************************************
*   FileName             : Adc_PBCfg.c
*
*   Platform             : AUTOSAR
*
*   Peripheral           : SARADC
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

/*
*#Violation Summary
*#Adc_PBcfg_c_REF_1:MISRAC2012-Rule-20.1; 
* Justification:AUTOSAR imposes the specification of the sections in which certain parts 
* of the driver must be placed.
*
*#Adc_PBcfg_c_REF_2:MISRAC2012-Rule-10.5;
* Justification:Redundant cast is necessary to maintain the software structure and reduce the 
* complexity.
*
*#Adc_PBcfg_c_REF_3:MISRAC2012-Rule-2.5;
* Justification:The macros are reserved for upper layers.
*
*#Adc_PBcfg_c_REF_4:CertC-DLC06-C
* Justification:The Tresos-generated code does not use symbolic constants for buffer size 
* substitution.
*
*#Adc_PBcfg_c_REF_5:CWE-547
* Justification:The Tresos-generated code does not use symbolic constants for buffer size 
* substitution.
*
*/

/***************************************************************************************************
 *                               Include
 ***************************************************************************************************/
#include "Adc.h"


/****************************************************************************************************
**                          External Function Declarations                                         **
****************************************************************************************************/

/****************************************************************************************************
**                          Private Variable Definitions                                           **
****************************************************************************************************/

/****************************************************************************************************
**                          Global Variable Definitions                                            **
****************************************************************************************************/

/****************************************************************************************************
**                          Private Constant Definitions                                           **
****************************************************************************************************/

/* Configuration informations which mapped to Core0 */
/* #Violation: Adc_PBcfg_c_REF_3 */
#define ADC_START_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
/* #Violation: Adc_PBcfg_c_REF_1 */
#include "Adc_MemMap.h"

/* ADC0 Group "Adc_U" configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_GroupDefType Adc_ChsInHwUnit0GroupSyncConv[2] =
{
    /* Total number of channels assigned to the group 'GroupSyncConv' of HwUnit0 */
    1U,

    /* The channels assigned to the group 'GroupSyncConv' of HwUnit0 */
    0U
};
/* ADC1 Group "Adc_V" configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_GroupDefType Adc_ChsInHwUnit1Adc_syncgrop1[2] =
{
    /* Total number of channels assigned to the group 'Adc_syncgrop1' of HwUnit1 */
    1U,

    /* The channels assigned to the group 'Adc_syncgrop1' of HwUnit1 */
    0U
};
/* ADC2 Group "Adc_W" configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_GroupDefType Adc_ChsInHwUnit2Adcsyncgroup2[2] =
{
    /* Total number of channels assigned to the group 'Adcsyncgroup2' of HwUnit2 */
    1U,

    /* The channels assigned to the group 'Adcsyncgroup2' of HwUnit2 */
    0U
};

/* ADC Groups are arranged in the order of their trigger type ( HW/SW ) and
request sources (RS0 .. RS2) starting from SW trigger RS0 to SW trigger
RS2 and then HW trigger RS0 to HW trigger RS2. */
/* HW trigger configuration parameters for GroupSyncConv: channel 0 */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Saradc_GatingTriggerConfig Adc_HwUnit0Group0HwTrigConfig =
{
    /* Gating source */
    SARADC_GATINGSOURCE_GTM_TRIGGER0,
    /* Trigger source */
    SARADC_TRIGGERSOURCE_GTM_TRIGGER0,
    /* Start conversion after HW trigger request occurs */
    SARADC_GATINGMODE_ALWAYS,
    /* Trigger signal edge */
    /* #Violation: Adc_PBcfg_c_REF_2 */
    (Saradc_TriggerMode)ADC_HW_TRIG_RISING_EDGE,
    /* Not used timer trigger */
    {
        FALSE,
        0U,
        SARADC_TIMERMODE_STOP
    }
};
/* ADC HwUnit0 Group configuration */
static const Adc_GroupCfgType Adc_HwUnit0GrpCfg[ADC_CFG_GROUPS_HWUNIT_ADC0] =
{
    /* Group 'GroupSyncConv' */
    {
        /* Exists at least a sync channel under this group */
        TRUE,
        /* Number of ADC values to be acquired in streaming access mode */
        1U,
        /* Internal channel mask from group definition - derived from the tool */
        (uint16)0x80,
        /* Notification function pointer */
        NULL_PTR,
        /* Assignment of channels to a channel group */
        /* First element is the number of configured channels in the group */
        /* From Second element will give the channel ID */
        &Adc_ChsInHwUnit0GroupSyncConv[0U],
        /* Pointer to the HW trigger configuration parameters */
        &Adc_HwUnit0Group0HwTrigConfig,
        /* Disable result accumulation mode */
        0U,
        /* Group trigger source: SW or HW */
        ADC_TRIGG_SRC_HW,
        /* Group request queue: RS0 - RS2 */
        SARADC_REQUESTSOURCE_QUEUE0,
        /* Group access mode */
        ADC_ACCESS_MODE_STREAMING,
        /* Group conversion mode */
        ADC_CONV_MODE_ONESHOT,
        /* Buffer mode type - Configure streaming buffer as "linear buffer" or "ring buffer" */
        ADC_STREAM_BUFFER_LINEAR
    }
};
/* ADC HwUnit1 Group configuration */
static const Adc_GroupCfgType Adc_HwUnit1GrpCfg[ADC_CFG_GROUPS_HWUNIT_ADC1] =
{
    /* Group 'Adc_syncgrop1' */
    {
        /* No sync channel enable under this group */
        FALSE,
        /* Number of ADC values to be acquired in streaming access mode */
        1U,
        /* Internal channel mask from group definition - derived from the tool */
        (uint16)0x80,
        /* Notification function pointer */
        NULL_PTR,
        /* Assignment of channels to a channel group */
        /* First element is the number of configured channels in the group */
        /* From Second element will give the channel ID */
        &Adc_ChsInHwUnit1Adc_syncgrop1[0U],
        /* SW trigger */
        NULL_PTR,
        /* Disable result accumulation mode */
        0U,
        /* Group trigger source: SW or HW */
        ADC_TRIGG_SRC_SW,
        /* Group request queue: RS0 - RS2 */
        SARADC_REQUESTSOURCE_QUEUE0,
        /* Group access mode */
        ADC_ACCESS_MODE_SINGLE,
        /* Group conversion mode */
        ADC_CONV_MODE_ONESHOT,
        /* Buffer mode type - Configure streaming buffer as "linear buffer" or "ring buffer" */
        ADC_STREAM_BUFFER_LINEAR
    }
};
/* ADC HwUnit2 Group configuration */
static const Adc_GroupCfgType Adc_HwUnit2GrpCfg[ADC_CFG_GROUPS_HWUNIT_ADC2] =
{
    /* Group 'Adcsyncgroup2' */
    {
        /* No sync channel enable under this group */
        FALSE,
        /* Number of ADC values to be acquired in streaming access mode */
        1U,
        /* Internal channel mask from group definition - derived from the tool */
        (uint16)0x80,
        /* Notification function pointer */
        NULL_PTR,
        /* Assignment of channels to a channel group */
        /* First element is the number of configured channels in the group */
        /* From Second element will give the channel ID */
        &Adc_ChsInHwUnit2Adcsyncgroup2[0U],
        /* SW trigger */
        NULL_PTR,
        /* Disable result accumulation mode */
        0U,
        /* Group trigger source: SW or HW */
        ADC_TRIGG_SRC_SW,
        /* Group request queue: RS0 - RS2 */
        SARADC_REQUESTSOURCE_QUEUE0,
        /* Group access mode */
        ADC_ACCESS_MODE_SINGLE,
        /* Group conversion mode */
        ADC_CONV_MODE_ONESHOT,
        /* Buffer mode type - Configure streaming buffer as "linear buffer" or "ring buffer" */
        ADC_STREAM_BUFFER_LINEAR
    }
};



/* ADC 0 Channel configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_ChannelCfgType Adc_HwUnit0ChCfg[1] =
{
    /* Channel "AN7": channel ID - 0 */
    {
        /* Limit checking is not enabled for this channel */
        NULL_PTR,
        /* Channel7 configuration */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Over-write always */
            SARADC_OVERWRITEMODE,
            /* Dma is unused */
            FALSE,
            /* Conversion result align method */
            (boolean)ADC_RESULT_ALIGNMENT,
            /* Synchronize conversion is enabled */
            TRUE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        },
        /* Channel7 configuration for runtime */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Dma is unused */
            FALSE,
            /* Synchronize conversion is enabled */
            TRUE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        }
    }
};

/* ADC 1 Channel configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_ChannelCfgType Adc_HwUnit1ChCfg[1] =
{
    /* Channel "AN8": channel ID - 0 */
    {
        /* Limit checking is not enabled for this channel */
        NULL_PTR,
        /* Channel7 configuration */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Over-write always */
            SARADC_OVERWRITEMODE,
            /* Dma is unused */
            FALSE,
            /* Conversion result align method */
            (boolean)ADC_RESULT_ALIGNMENT,
            /* Synchronize conversion is unused */
            FALSE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        },
        /* Channel7 configuration for runtime */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Dma is unused */
            FALSE,
            /* Synchronize conversion is unused */
            FALSE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        }
    }
};

/* ADC 2 Channel configuration */
/* #Violation: Adc_PBcfg_c_REF_5 */
/* #Violation: Adc_PBcfg_c_REF_4 */
static const Adc_ChannelCfgType Adc_HwUnit2ChCfg[1] =
{
    /* Channel "AN23": channel ID - 0 */
    {
        /* Limit checking is not enabled for this channel */
        NULL_PTR,
        /* Channel7 configuration */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Over-write always */
            SARADC_OVERWRITEMODE,
            /* Dma is unused */
            FALSE,
            /* Conversion result align method */
            (boolean)ADC_RESULT_ALIGNMENT,
            /* Synchronize conversion is unused */
            FALSE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        },
        /* Channel7 configuration for runtime */
        {
            /* Channel ID */
            SARADC_CHANNELRESULT7,
            /* Dma is unused */
            FALSE,
            /* Synchronize conversion is unused */
            FALSE,
            /* Limit checking is not used for this channel */
            /* Less than the upper boundary, greater than the lower boundary is
            the threshold range */
            FALSE,
            /* Retain result out of range */
            TRUE,
            /* HDI not used */
            SARADC_HDI_OFF
        }
    }
};

/* ADC 0 hardware unit configuration */
static const Saradc_ModuleConfig Adc_HwUnit0HwCfg =
{
    /* Clock prescale */
    6U,
    /* Sample time */
    4U,
    /* Conversion Resolution */
    SARADC_RESOLUTION_12BIT,
    /* Synchronous conversion source - master or standalone */
    SARADC_CONVERTER_MASTER,
    /* Request queue configuration */
    {
        /* Request queue 0 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 1 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 2 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE,
        }
    }
};

/* ADC 1 hardware unit configuration */
static const Saradc_ModuleConfig Adc_HwUnit1HwCfg =
{
    /* Clock prescale */
    6U,
    /* Sample time */
    4U,
    /* Conversion Resolution */
    SARADC_RESOLUTION_12BIT,
    /* Synchronous conversion source - slave */
    SARADC_CONVERTER_SLAVE1,
    /* Request queue configuration */
    {
        /* Request queue 0 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 1 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 2 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE,
        }
    }
};

/* ADC 2 hardware unit configuration */
static const Saradc_ModuleConfig Adc_HwUnit2HwCfg =
{
    /* Clock prescale */
    6U,
    /* Sample time */
    4U,
    /* Conversion Resolution */
    SARADC_RESOLUTION_12BIT,
    /* Synchronous conversion source - slave */
    SARADC_CONVERTER_SLAVE1,
    /* Request queue configuration */
    {
        /* Request queue 0 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 1 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE
        },
        /* Request queue 2 */
        {
            /* Priority */
            SARADC_QUEUEPRIORITY_LOWEST,
            /* Start mode */
            SARADC_STARTMODE_CANCELINJECTREPEAT,
            /* Arbitration queue is enable */
            TRUE,
        }
    }
};


/* Slave HW unit ID configuration when sync group is used */
/* #Violation: Adc_PBcfg_c_REF_4 */
/* #Violation: Adc_PBcfg_c_REF_5 */
static const Adc_HwUnitType Adc_SyncGroupSlaveHwUnitMasterAdc0Core0[3] =
{
    /* Total number of all slaves */
    2,

    /* Slave HW unit IDs */
    1U,
    2U
};


/* ADC HwUnit configuration parameters of Core0 */
static const Adc_KernelConfigType Adc_HwUnitConfigSetCore0[ADC_MAX_HWUNIT_TO_CORE0] =
{
    /* ADC 0 configuration */
    {
        /* ADC HwUnit0 */
        ADC_HWUNIT_ADC0,
        /* Result handling method of the HW unit */
        ADC_RESULT_HANDLING_POLLING_MODE,
        /* Pointer to Adc Hw Unit configuration */
        &Adc_HwUnit0HwCfg,
        /* Pointer to the slave Hw units of sync group */
        &Adc_SyncGroupSlaveHwUnitMasterAdc0Core0[0],
        /* 1 channels */
        1U,
        /* Pointer to the array of channel configuration */
        &Adc_HwUnit0ChCfg[0U],
        /* Pointer to the array of group configuration */
        &Adc_HwUnit0GrpCfg[0U],
        /* Total number of configured groups */
        ADC_CFG_GROUPS_HWUNIT_ADC0,
        /* Index of group start position in ADC HwUnit0 in Core0 */
        0U
    },
    /* ADC 1 configuration */
    {
        /* ADC HwUnit1 */
        ADC_HWUNIT_ADC1,
        /* Result handling method of the HW unit */
        ADC_RESULT_HANDLING_POLLING_MODE,
        /* Pointer to Adc Hw Unit configuration */
        &Adc_HwUnit1HwCfg,
        /* Sync group slave or standalone */
        NULL_PTR,
        /* 1 channels */
        1U,
        /* Pointer to the array of channel configuration */
        &Adc_HwUnit1ChCfg[0U],
        /* Pointer to the array of group configuration */
        &Adc_HwUnit1GrpCfg[0U],
        /* Total number of configured groups */
        ADC_CFG_GROUPS_HWUNIT_ADC1,
        /* Index of group start position in ADC HwUnit1 in Core0 */
        1U
    },
    /* ADC 2 configuration */
    {
        /* ADC HwUnit2 */
        ADC_HWUNIT_ADC2,
        /* Result handling method of the HW unit */
        ADC_RESULT_HANDLING_POLLING_MODE,
        /* Pointer to Adc Hw Unit configuration */
        &Adc_HwUnit2HwCfg,
        /* Sync group slave or standalone */
        NULL_PTR,
        /* 1 channels */
        1U,
        /* Pointer to the array of channel configuration */
        &Adc_HwUnit2ChCfg[0U],
        /* Pointer to the array of group configuration */
        &Adc_HwUnit2GrpCfg[0U],
        /* Total number of configured groups */
        ADC_CFG_GROUPS_HWUNIT_ADC2,
        /* Index of group start position in ADC HwUnit2 in Core0 */
        2U
    }
};

/* Total ADC Hwunit number and configuration information in Core0 */
static const Adc_CoreConfigType Adc_ConfigSetCore0 =
{
    /* Maximum number of the ADC HwUnit allocated to the core0 */
    ADC_MAX_HWUNIT_TO_CORE0,
    /* ADC HwUnit configuration information of core0 */
    &Adc_HwUnitConfigSetCore0[0]
};
/* #Violation: Adc_PBcfg_c_REF_3 */
#define ADC_STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED
/* #Violation: Adc_PBcfg_c_REF_1 */
#include "Adc_MemMap.h"

/* #Violation: Adc_PBcfg_c_REF_3 */
#define ADC_START_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
/* #Violation: Adc_PBcfg_c_REF_1 */
#include "Adc_MemMap.h"

/****************************************************************************************************
**                          Global Constant Definitions                                            **
****************************************************************************************************/
/*
This array is used for mapping Adc hardware unit to the Core.
Array index is Adc hardware unit ->
First member in the array is index of Adc_HwUnitConfigSetCorex[x=0~4];
Second member in the array is Core ID that the HW unit is mapped to.
*/
static const Adc_HWUnitCoreMapType Adc_HwUnitToCoreMap[ADC_MAX_KERNELS] =
{
    /* ADC0 config info is assigned to Adc_HwUnitConfigSetCore0[0], and mapped to CORE0 */
    {0U, 0U},
    /* ADC1 config info is assigned to Adc_HwUnitConfigSetCore0[1], and mapped to CORE0 */
    {1U, 0U},
    /* ADC2 config info is assigned to Adc_HwUnitConfigSetCore0[2], and mapped to CORE0 */
    {2U, 0U},
    /* ADC3 is not used */
    {255U, 255U},
    /* ADC4 is not used */
    {255U, 255U},
    /* ADC5 is not used */
    {255U, 255U},
    /* ADC6 is not used */
    {255U, 255U},
    /* ADC7 is not used */
    {255U, 255U},
    /* ADC8 is not used */
    {255U, 255U},
    /* ADC9 is not used */
    {255U, 255U}
};


/*
ADC configuration data set
*/
const Adc_ConfigType Adc_ConfigSet[ADC_CONFIG_COUNT] =
{
    {
        {
            /* ADC configuration information of core0 */
            &Adc_ConfigSetCore0,
            /* No configuration information for core1 */
            NULL_PTR

        },
        /* Pointer to Adc HwUnit mapped to core configuration */
        &Adc_HwUnitToCoreMap[0]
    }
};
/* #Violation: Adc_PBcfg_c_REF_3 */
#define ADC_STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED
/* #Violation: Adc_PBcfg_c_REF_1 */
#include "Adc_MemMap.h"

/****************************************************************************************************
**                          End of File                                                            **
****************************************************************************************************/
