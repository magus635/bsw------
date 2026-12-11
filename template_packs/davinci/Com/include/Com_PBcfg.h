[!AUTOSPACING!][!//
[!CODE!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: Com_PBcfg.h
 *            Module: Com
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/

#if !defined (COM_PBCFG_H)
# define COM_PBCFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Com_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
#define COM_PBCONFIG                                                                                STD_OFF
#define COM_LTCONFIGIDXOFPBCONFIG                                                                   STD_OFF
#define COM_PCCONFIGIDXOFPBCONFIG                                                                   STD_OFF

#define COM_ISDEF_LTCONFIGIDXOFPBCONFIG                                                             STD_OFF
#define COM_ISDEF_PCCONFIGIDXOFPBCONFIG                                                             STD_OFF

#define COM_EQ2_LTCONFIGIDXOFPBCONFIG
#define COM_EQ2_PCCONFIGIDXOFPBCONFIG

#define Com_GetLTConfigIdxOfPBConfig()                                                              0u
#define Com_GetPCConfigIdxOfPBConfig()                                                              0u

typedef uint8 Com_LTConfigIdxOfPBConfigType;
typedef uint8 Com_PCConfigIdxOfPBConfigType;
typedef struct sCom_PBConfigType
{
  uint8 Com_PBConfigNeverUsed;
} Com_PBConfigType;

#endif  /* COM_PBCFG_H */
/**********************************************************************************************************************
  END OF FILE: Com_PBcfg.h
**********************************************************************************************************************/
[!ENDCODE!]