[!SELECT "as:modconf('VTTAdc')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: VTTAdc_Cfg.h
 *            Module: VTTAdc
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VTTADC_CFG_H)
# define VTTADC_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VTTADC_CFG_MAJOR_VERSION                    (2u)
# define VTTADC_CFG_MINOR_VERSION                    (6u)

# define VTTADC_ADC_DE_INIT_API                           [!IF "node:exists(AdcGeneral/AdcDeInitApi)"!][!IF "AdcGeneral/AdcDeInitApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_DEV_ERROR_DETECT                      [!IF "node:exists(AdcGeneral/AdcDevErrorDetect)"!][!IF "AdcGeneral/AdcDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_ENABLE_LIMIT_CHECK                    [!IF "node:exists(AdcGeneral/AdcEnableLimitCheck)"!][!IF "AdcGeneral/AdcEnableLimitCheck = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_ENABLE_QUEUING                        [!IF "node:exists(AdcGeneral/AdcEnableQueuing)"!][!IF "AdcGeneral/AdcEnableQueuing = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_ENABLE_START_STOP_GROUP_API           [!IF "node:exists(AdcGeneral/AdcEnableStartStopGroupApi)"!][!IF "AdcGeneral/AdcEnableStartStopGroupApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_GRP_NOTIF_CAPABILITY                  [!IF "node:exists(AdcGeneral/AdcGrpNotifCapability)"!][!IF "AdcGeneral/AdcGrpNotifCapability = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_HW_TRIGGER_API                        [!IF "node:exists(AdcGeneral/AdcHwTriggerApi)"!][!IF "AdcGeneral/AdcHwTriggerApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_PRIORITY_IMPLEMENTATION               [!IF "node:exists(AdcGeneral/AdcPriorityImplementation)"!][!"AdcGeneral/AdcPriorityImplementation"!][!ELSE!]ADC_PRIORITY_HW[!ENDIF!]
# define VTTADC_ADC_READ_GROUP_API                        [!IF "node:exists(AdcGeneral/AdcReadGroupApi)"!][!IF "AdcGeneral/AdcReadGroupApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define VTTADC_ADC_RESULT_ALIGNMENT                      [!IF "node:exists(AdcGeneral/AdcResultAlignment)"!][!"AdcGeneral/AdcResultAlignment"!][!ELSE!]ADC_ALIGN_RIGHT[!ENDIF!]
# define VTTADC_ADC_VERSION_INFO_API                      [!IF "node:exists(AdcGeneral/AdcVersionInfoApi)"!][!IF "AdcGeneral/AdcVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_SAFE_BSW_CHECKS                       [!IF "node:exists(AdcGeneral/AdcSafeBswChecks)"!][!IF "AdcGeneral/AdcSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_CHANNEL_VALUE_SIGNED                  [!IF "node:exists(AdcPublishedInformation/AdcChannelValueSigned)"!][!IF "AdcPublishedInformation/AdcChannelValueSigned = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_GROUP_FIRST_CHANNEL_FIXED             [!IF "node:exists(AdcPublishedInformation/AdcGroupFirstChannelFixed)"!][!IF "AdcPublishedInformation/AdcGroupFirstChannelFixed = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define VTTADC_ADC_MAX_CHANNEL_RESOLUTION                [!IF "node:exists(AdcPublishedInformation/AdcMaxChannelResolution)"!](([!"AdcPublishedInformation/AdcMaxChannelResolution"!]u))[!ELSE!](32u)[!ENDIF!]
# define VTTADC_NUM_OF_ADC_HW_UNIT                        ([!"num:i(count(AdcConfigSet/AdcHwUnit/*))"!]u)

#endif /* VTTADC_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: VTTAdc_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
