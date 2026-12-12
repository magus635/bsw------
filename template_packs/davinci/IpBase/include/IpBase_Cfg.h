[!SELECT "as:modconf('IpBase')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: IpBase_Cfg.h
 *            Module: IpBase
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (IPBASE_CFG_H)
# define IPBASE_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define IPBASE_CFG_MAJOR_VERSION                    (4u)
# define IPBASE_CFG_MINOR_VERSION                    (2u)

# define IPBASE_DEV_ERROR_REPORT                          [!IF "node:exists(IpBaseGeneral/IpBaseDevErrorReport)"!][!IF "IpBaseGeneral/IpBaseDevErrorReport = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPBASE_ENABLE_INLINE_FUNCTIONS                   [!IF "node:exists(IpBaseGeneral/IpBaseEnableInlineFunctions)"!][!IF "IpBaseGeneral/IpBaseEnableInlineFunctions = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IPBASE_ONE_STEP_CHECKSUM_COPY                    [!IF "node:exists(IpBaseGeneral/IpBaseOneStepChecksumCopy)"!][!IF "IpBaseGeneral/IpBaseOneStepChecksumCopy = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IPBASE_SIZE_OF_RAM_POINTER                       [!IF "node:exists(IpBaseGeneral/IpBaseSizeOfRamPointer)"!][!"IpBaseGeneral/IpBaseSizeOfRamPointer"!][!ELSE!]uint32[!ENDIF!]

#endif /* IPBASE_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: IpBase_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
