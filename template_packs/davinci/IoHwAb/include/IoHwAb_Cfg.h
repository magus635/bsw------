[!SELECT "as:modconf('IoHwAb')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: IoHwAb_Cfg.h
 *            Module: IoHwAb
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (IOHWAB_CFG_H)
# define IOHWAB_CFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"
# include "SchM_IoHwAb.h"
# include "Det.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define IOHWAB_CFG_MAJOR_VERSION                    (9u)
# define IOHWAB_CFG_MINOR_VERSION                    (0u)

# define IOHWAB_DEV_ERROR_DETECT                          [!IF "node:exists(IoHwAbGeneral/IoHwAbDevErrorDetect)"!][!IF "IoHwAbGeneral/IoHwAbDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IOHWAB_VERSION_INFO_API                          [!IF "node:exists(IoHwAbGeneral/IoHwAbVersionInfoApi)"!][!IF "IoHwAbGeneral/IoHwAbVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IOHWAB_USE_INIT_FUNCTION                         [!IF "node:exists(IoHwAbGeneral/IoHwAbUseInitFunction)"!][!IF "IoHwAbGeneral/IoHwAbUseInitFunction = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define IOHWAB_SAFE_BSW_CHECKS                           [!IF "node:exists(IoHwAbGeneral/IoHwAbSafeBswChecks)"!][!IF "IoHwAbGeneral/IoHwAbSafeBswChecks = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define IOHWAB_NUM_OF_TYPE_REFERENCE                     ([!"num:i(count(IoHwAbDatatypes/IoHwAbImplementationTypes/IoHwAbTypeReference/*))"!]u)
# define IOHWAB_NUM_OF_ARRAY                              ([!"num:i(count(IoHwAbDatatypes/IoHwAbImplementationTypes/IoHwAbArray/*))"!]u)
# define IOHWAB_NUM_OF_RECORD                             ([!"num:i(count(IoHwAbDatatypes/IoHwAbImplementationTypes/IoHwAbRecord/*))"!]u)
# define IOHWAB_NUM_OF_BASE_TYPE                          ([!"num:i(count(IoHwAbDatatypes/IoHwAbBaseType/*))"!]u)
# define IOHWAB_NUM_OF_RUNNABLE                           ([!"num:i(count(IoHwAbRunnable/*))"!]u)
# define IOHWAB_NUM_OF_SR_PORT_PROTOTYPE                  ([!"num:i(count(IoHwAbSRPortPrototype/*))"!]u)
# define IOHWAB_NUM_OF_CS_PORT_PROTOTYPE                  ([!"num:i(count(IoHwAbCSPortPrototype/*))"!]u)
# define IOHWAB_NUM_OF_SR_PORT_INTERFACE                  ([!"num:i(count(IoHwAbSRPortInterface/*))"!]u)
# define IOHWAB_NUM_OF_CS_PORT_INTERFACE                  ([!"num:i(count(IoHwAbCSPortInterface/*))"!]u)
# define IOHWAB_NUM_OF_SCHEDULABLE                        ([!"num:i(count(IoHwAbSchedulable/*))"!]u)

#endif /* IOHWAB_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: IoHwAb_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
