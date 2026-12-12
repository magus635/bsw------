[!SELECT "as:modconf('vBaseEnv')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vBaseEnv_Cfg.h
 *            Module: vBaseEnv
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (VBASEENV_CFG_H)
# define VBASEENV_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define VBASEENV_CFG_MAJOR_VERSION                    (2u)
# define VBASEENV_CFG_MINOR_VERSION                    (9u)

# define VBASEENV_CAN__CLOCK                              [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvCan/vBaseEnvCan_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvCan/vBaseEnvCan_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_LIN__CLOCK                              [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvLin/vBaseEnvLin_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvLin/vBaseEnvLin_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_FLEXRAY__CLOCK                          [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvFlexray/vBaseEnvFlexray_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvFlexray/vBaseEnvFlexray_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_ETHERNET__CLOCK                         [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvEthernet/vBaseEnvEthernet_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvEthernet/vBaseEnvEthernet_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_HYPERBUS__CLOCK                         [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvHyperbus/vBaseEnvHyperbus_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvHyperbus/vBaseEnvHyperbus_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_I2C__CLOCK                              [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvI2c/vBaseEnvI2c_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvI2c/vBaseEnvI2c_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_SPI__CLOCK                              [!IF "node:exists(vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvSpi/vBaseEnvSpi_Clock)"!](([!"vBaseEnvGeneral/vBaseEnvPeripheralClocks/vBaseEnvSpi/vBaseEnvSpi_Clock"!]u))[!ELSE!](0u)[!ENDIF!]
# define VBASEENV_STACK_ALIGNMENT                         [!IF "node:exists(vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackAlignment)"!](([!"vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackAlignment"!]u))[!ELSE!](4u)[!ENDIF!]
# define VBASEENV_STACK_END_ALIGNMENT                     [!IF "node:exists(vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackEndAlignment)"!](([!"vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackEndAlignment"!]u))[!ELSE!](4u)[!ENDIF!]
# define VBASEENV_STACK_SIZE                              [!IF "node:exists(vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackSize)"!](([!"vBaseEnvGeneral/vBaseEnvStartupStackSettings/vBaseEnvStackSize"!]u))[!ELSE!](1024u)[!ENDIF!]
# define VBASEENV_NUM_OF_DERIVATIVE_INFORMATION           ([!"num:i(count(vBaseEnvGeneral/vBaseEnvDerivativeInformation/*))"!]u)
# define VBASEENV_NUM_OF_MEM_LAYOUT_HW_REGION             ([!"num:i(count(vBaseEnvGeneral/vBaseEnvMemLayoutHwRegion/*))"!]u)
# define VBASEENV_NUM_OF_CHANNEL                          ([!"num:i(count(vBaseEnvGeneral/vBaseEnvInterruptHandling/vBaseEnvCan/vBaseEnvChannel/*))"!]u)

#endif /* VBASEENV_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vBaseEnv_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
