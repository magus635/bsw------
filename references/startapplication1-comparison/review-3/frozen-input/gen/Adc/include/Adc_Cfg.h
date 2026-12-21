/***************************************************************************************************
*
****************************************************************************************************/
/***************************************************************************************************
*   FileName             : Adc_Cfg.h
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
*#Adc_Cfg_h_REF_1:MISRAC2012-Rule-2.5;
* Justification: The macros are reserved for upper layers
*
*/

#ifndef ADC_CFG_H_
#define ADC_CFG_H_

/****************************************************************************************************
**                          Global Macro Definitions                                               **
****************************************************************************************************/
#define ADC_CFG_AR_RELEASE_MAJOR_VERSION                   (4U)
#define ADC_CFG_AR_RELEASE_MINOR_VERSION                   (4U)
#define ADC_CFG_AR_RELEASE_REVISION_VERSION                (0U)

#define ADC_CFG_SW_MAJOR_VERSION                           (1U)
#define ADC_CFG_SW_MINOR_VERSION                           (2U)
#define ADC_CFG_SW_PATCH_VERSION                           (0U)
#define ADC_CFG_VENDOR_ID                                  (175U)
#define ADC_CFG_MODULE_ID                                  (123U)

#define ADC_CONFIG_COUNT                                   (1U)
/*
Configuration: AdcSafetyDetect
- if Selected, Safety Error Check is Enabled 
- if Deselected, Safety Error Check is Disabled 
*/
#define ADC_SAFETY_ENABLE                                  (STD_ON)

/* Maximum resolution possible */
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_MAX_CHANNEL_RESOLUTION                         ((uint8)12)

/* ADC_CHANNEL_VALUESIGNED:  unsigned */
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_CHANNEL_VALUESIGNED                                    (STD_OFF)

/* 
  Information whether the first channel of an ADC Channel group can be
  configured (FALSE) or is fixed (TRUE) to a value determined by the ADC HW Unit 
*/
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_GROUP_FIRST_CHANNEL_FIXED                              (STD_OFF)

/*
Configuration: AdcDevErrorDetect
- if STD_ON, DET is Enabled 
- if STD_OFF,DET is Disabled 
*/
#define ADC_DEV_ERROR_DETECT                                       (STD_ON)

/* 
Configuration: AdcVersionInfoApi
- if STD_ON, VersionInfo API is Enabled 
- if STD_OFF, VersionInfo API is Disabled 
*/
#define ADC_VERSION_INFO_API                                       (STD_ON)

/* 
Configuration: AdcLowPowerStatesSupport
- if STD_ON, Power State API is Enabled 
- if STD_OFF, Power State API is Disabled 
*/
#define ADC_POWER_STATE_SUPPORTED                          (STD_OFF)

/* 
Configuration: AdcGroupResultHandlingImplementation
- Conversion result handling method
*/
#define ADC_RESULT_HANDLING_INTERRUPT_MODE                 (0U)
#define ADC_RESULT_HANDLING_POLLING_MODE                   (1U) 
#define ADC_RESULT_HANDLING_DMA_MODE                       (2U)

#define ADC_INTERRUPT_MODE_ENABLE                          (STD_OFF)
#define ADC_POLLING_MODE_ENABLE                            (STD_ON)
#define ADC_DMA_MODE_ENABLE                                (STD_OFF)

/* 
Configuration: AdcStartupCalibration
- if STD_ON, Adc_StartupCalibration is called in Adc_Init 
- if STD_OFF, Adc_StartupCalibration is not called in Adc_Init
*/
#define ADC_STARTUP_CALIBRATION                                    (STD_ON)

/*
Configuration: AdcDeInitApi
- if STD_ON, DeInit API is Enabled 
- if STD_OFF, DeInit API is Disabled 
*/
#define ADC_DEINIT_API                                             (STD_ON)

/* Configuration: AdcEnableStartStopGroupApi
Start/Stop Group conversion API configuration 
- if STD_ON, Start/Stop Group conversion API is Enabled 
- if STD_OFF, Start/Stop Group conversion API is Disabled 
*/
#define ADC_ENABLE_START_STOP_GROUP_API                            (STD_ON)

/* 
Configuration: AdcHwTriggerApi
- if STD_ON, Adc HW Trigger API is Enabled 
- if STD_OFF, Adc HW Trigger API is Disabled 
*/
#define ADC_HW_TRIGGER_API                                         (STD_ON)

/* 
Configuration: AdcReadGroupApi
- if STD_ON, Adc_ReadGroup API is Enabled 
- if STD_OFF, Adc_ReadGroup API is Disabled 
*/
#define ADC_READ_GROUP_API                                         (STD_ON)

/* 
Configuration: AdcGrpNotifCapability
- if STD_ON, Adc Notification capability is Enabled 
- if STD_OFF, Adc Notification capability is Disabled 
*/
#define ADC_GRP_NOTIF_CAPABILITY                                   (STD_ON)

/* 
Configuration: AdcEnableLimitCheck
- if STD_ON, Limit checking is Enabled
- if STD_OFF, Limit checking is Disabled 
*/
#define ADC_ENABLE_LIMIT_CHECK                                     (STD_ON)

/* 
Configuration: AdcSyncConvEnable
- if STD_ON, HW Sync group is Enabled
- if STD_OFF, HW Sync group is Disabled 
*/
#define ADC_HW_SYNC_CONV_GROUP_EN                                  (STD_ON)

/* 
Configuration: AdcResultAlignment
Determines the ADC result alignment
- ADC_ALIGN_LEFT: left alignment
- ADC_ALIGN_RIGHT: right alignment
*/
#define ADC_RESULT_ALIGNMENT                               (ADC_ALIGN_RIGHT)

/* 
Configuration: AdcPriorityImplementation
Determines the type of prioritization mechanism
- ADC_PRIORITY_HW, Hardware priority mechanism is available only
- ADC_PRIORITY_HW_SW, Hardware and software priority mechanism is available
- ADC_PRIORITY_NONE, priority mechanism is not available
*/
#define ADC_PRIORITY_IMPLEMENTATION                        (ADC_PRIORITY_NONE)

/*
  SWS_Adc_00522.
  Options for the Priority Mechanism supported in ADC Driver
*/
/* Priority mechanism is not available */
#define ADC_PRIORITY_NONE                                  (0U)
/* Hardware priority mechanism is available only */
#define ADC_PRIORITY_HW                                    (1U)
/* Hardware and software priority mechanism is available */
#define ADC_PRIORITY_HW_SW                                 (2U) 


/* 
Configuration: ADC_ENABLE_QUEUING
Determines, if the queuing mechanism is active in case of priority mechanism 
disabled.
Note: If priority mechanism is enabled, queuing mechanism is always active 
and the parameter ADC_ENABLE_QUEUING is not evaluated.
- if STD_ON, Queuing mechanism in no priority is Enabled 
- if STD_OFF, Queuing mechanism in no priority is Disabled 
*/
#define ADC_ENABLE_QUEUING                                         (STD_OFF)

/* Number of ADC Kernels in the selected microcontroller */
#define ADC_MAX_KERNELS                                    (10U)

/* Configuration Options: ADC_HWUNIT_ID */
#define ADC_HWUNIT_ADC0                                    (0)
#define ADC_HWUNIT_ADC1                                    (1)
#define ADC_HWUNIT_ADC2                                    (2)
#define ADC_HWUNIT_ADC3                                    (3)
#define ADC_HWUNIT_ADC8                                    (8)
#define ADC_HWUNIT_ADC8                                    (8)

/* Configuration: ADC_TOTAL_GROUPS_COREx(x=0~2) 
It is the configured groups of all HW unit in each core.
*/
/* Total configured groups number in Core0 */
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_TOTAL_GROUPS_CORE0                             (3U)
/* Total configured groups number in Core1 */
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_TOTAL_GROUPS_CORE1                             (0U)

/* 
It is the configured groups in each ADC HW unit.
*/
/* Configured groups for SARADC0 */
#define ADC_CFG_GROUPS_HWUNIT_ADC0                         (1U)
/* Configured groups for SARADC1 */
#define ADC_CFG_GROUPS_HWUNIT_ADC1                         (1U)
/* Configured groups for SARADC2 */
#define ADC_CFG_GROUPS_HWUNIT_ADC2                         (1U)
    
/* Macro indicating the total number of request sources used by the driver */
#define ADC_REQSRC_COUNT                                   (3U)

/* ADC HW unit mapped to Core0 */
#define ADC_MAX_HWUNIT_TO_CORE0                            (3U)
/* ADC HW unit mapped to Core1 */
#define ADC_MAX_HWUNIT_TO_CORE1                            (0U)

/* Interrupt enabled flag */
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC0                           (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC0_RS0                       (STD_ON)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC0_RS1                       (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC0_RS2                       (STD_OFF)

/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC1                           (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC1_RS0                       (STD_ON)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC1_RS1                       (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC1_RS2                       (STD_OFF)

/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC2                           (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC2_RS0                       (STD_ON)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC2_RS1                       (STD_OFF)
/* #Violation: Adc_Cfg_h_REF_1 */
#define ADC_HWUNIT_INT_EN_SARADC2_RS2                       (STD_OFF)


/* CHANNEL SYMBOLIC NAME */
/* Channel 'AN7', Pin is AN7: 
    Logical channel ID: 0 
    Hwunit ID: 0
    Physical Channel ID: 7 */
#ifndef AdcConf_AdcChannel_SignalName_AN7 /* to prevent double declaration */
/* #Violation: Adc_Cfg_h_REF_1 */
#define AdcConf_AdcChannel_SignalName_AN7              (0x07U)
#endif /* AdcConf_AdcChannel_SignalName_AN7 */

/* Channel 'AN8', Pin is AN15: 
    Logical channel ID: 0 
    Hwunit ID: 1
    Physical Channel ID: 7 */
#ifndef AdcConf_AdcChannel_SignalName_AN8 /* to prevent double declaration */
/* #Violation: Adc_Cfg_h_REF_1 */
#define AdcConf_AdcChannel_SignalName_AN8              (0x17U)
#endif /* AdcConf_AdcChannel_SignalName_AN8 */

/* Channel 'AN23', Pin is AN23: 
    Logical channel ID: 0 
    Hwunit ID: 2
    Physical Channel ID: 7 */
#ifndef AdcConf_AdcChannel_SignalName_AN23 /* to prevent double declaration */
/* #Violation: Adc_Cfg_h_REF_1 */
#define AdcConf_AdcChannel_SignalName_AN23              (0x27U)
#endif /* AdcConf_AdcChannel_SignalName_AN23 */


/* CHANNEL SYMBOLIC NAME */
/* ADC Channel 'AN7' ID in Adc_U: 0 */
#ifndef AdcConf_AdcChannel_AN7 /* to prevent double declaration */
#define AdcConf_AdcChannel_AN7              ((Adc_ChannelType)0)
#endif /* AdcConf_AdcChannel_AN7 */

/* ADC Channel 'AN8' ID in Adc_V: 0 */
#ifndef AdcConf_AdcChannel_AN8 /* to prevent double declaration */
#define AdcConf_AdcChannel_AN8              ((Adc_ChannelType)0)
#endif /* AdcConf_AdcChannel_AN8 */

/* ADC Channel 'AN23' ID in Adc_W: 0 */
#ifndef AdcConf_AdcChannel_AN23 /* to prevent double declaration */
#define AdcConf_AdcChannel_AN23              ((Adc_ChannelType)0)
#endif /* AdcConf_AdcChannel_AN23 */


/* GROUP SYMBOLIC NAME */
/* ADC Group 'GroupSyncConv' ID in Adc_U: 0 */
#ifndef AdcConf_AdcGroup_GroupSyncConv /* to prevent double declaration */
#define AdcConf_AdcGroup_GroupSyncConv                ((Adc_GroupType)0)
#endif /* AdcConf_AdcGroup_GroupSyncConv */

/* ADC Group 'Adc_syncgrop1' ID in Adc_V: 32 */
#ifndef AdcConf_AdcGroup_Adc_syncgrop1 /* to prevent double declaration */
#define AdcConf_AdcGroup_Adc_syncgrop1                ((Adc_GroupType)32)
#endif /* AdcConf_AdcGroup_Adc_syncgrop1 */

/* ADC Group 'Adcsyncgroup2' ID in Adc_W: 64 */
#ifndef AdcConf_AdcGroup_Adcsyncgroup2 /* to prevent double declaration */
#define AdcConf_AdcGroup_Adcsyncgroup2                ((Adc_GroupType)64)
#endif /* AdcConf_AdcGroup_Adcsyncgroup2 */

/****************************************************************************************************
**                          Global Variable Declarations                                           **
****************************************************************************************************/

/****************************************************************************************************
**                          Global Constant Declarations                                           **
****************************************************************************************************/

/****************************************************************************************************
**                          Global Inline Function Definitions                                     **
****************************************************************************************************/

/****************************************************************************************************
**                          Global Function Declarations                                           **
****************************************************************************************************/
#endif  /* ADC_CFG_H_ */

/****************************************************************************************************
**                          End of File                                                            **
****************************************************************************************************/
