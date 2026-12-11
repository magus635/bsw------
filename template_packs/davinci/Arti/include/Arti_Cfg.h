[!SELECT "as:modconf('Arti')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Arti_Cfg.h
 *            Module: Arti
 *         Generator: AUTOSAR BSW Configurator (EB Template - aligned with Arti.jar)
 *********************************************************************************************************************/

#ifndef ARTI_CFG_H
# define ARTI_CFG_H

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
/*! Configuration major version identification. */
# define ARTI_CFG_MAJOR_VERSION                    (1u)
/*! Configuration minor version identification. */
# define ARTI_CFG_MINOR_VERSION                    (2u)

/* Defines whether development error detection or reporting is enabled (STD_ON) or not (STD_OFF). */
# define ARTI_DEV_ERROR_DETECT                     [!IF "(not(node:exists(ArtiGeneral/ArtiDevErrorDetect)) or (ArtiGeneral/ArtiDevErrorDetect = 'true')) or (node:exists(ArtiGeneral/ArtiSafeBswChecks) and (ArtiGeneral/ArtiSafeBswChecks = 'true'))"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define ARTI_DEV_ERROR_REPORT                     [!IF "not(node:exists(ArtiGeneral/ArtiDevErrorDetect)) or (ArtiGeneral/ArtiDevErrorDetect = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define ARTI_SAFE_BSW_CHECKS                      [!IF "node:exists(ArtiGeneral/ArtiSafeBswChecks) and (ArtiGeneral/ArtiSafeBswChecks = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]
# define ARTI_ENABLE_VFB_TRACE_CLIENT              [!IF "node:exists(ArtiGeneral/ArtiEnableVfbTraceClient) and (ArtiGeneral/ArtiEnableVfbTraceClient = 'true')"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!]

/**********************************************************************************************************************
 *  GLOBAL FUNCTION MACROS
 *********************************************************************************************************************/

#endif /* ARTI_CFG_H */

/**********************************************************************************************************************
 *  END OF FILE: Arti_Cfg.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
