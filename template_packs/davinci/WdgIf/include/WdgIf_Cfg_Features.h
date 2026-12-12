[!SELECT "as:modconf('WdgIf')[1]"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: WdgIf_Cfg_Features.h
 *            Module: WdgIf
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#if !defined (WDGIF_CFG_FEATURES_H)
# define WDGIF_CFG_FEATURES_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/
# include "Std_Types.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
# define WDGIF_CFG_MAJOR_VERSION                    (5u)
# define WDGIF_CFG_MINOR_VERSION                    (5u)

# define WDGIF_STATECOMBINER_USE_OS_SPIN_LOCK             [!IF "node:exists(WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerUseOsSpinlock)"!][!IF "WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerUseOsSpinlock = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGIF_VERSION_INFO_API                           [!IF "node:exists(WdgIfGeneral/WdgIfVersionInfoApi)"!][!IF "WdgIfGeneral/WdgIfVersionInfoApi = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGIF_DEV_ERROR_DETECT                           [!IF "node:exists(WdgIfGeneral/WdgIfDevErrorDetect)"!][!IF "WdgIfGeneral/WdgIfDevErrorDetect = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_ON[!ENDIF!]
# define WDGIF_USE_STATECOMBINER                          [!IF "node:exists(WdgIfGeneral/WdgIfUseStateCombiner)"!][!IF "WdgIfGeneral/WdgIfUseStateCombiner = 'true'"!]STD_ON[!ELSE!]STD_OFF[!ENDIF!][!ELSE!]STD_OFF[!ENDIF!]
# define WDGIF_STATE_COMBINER_SPINLOCK_ID                 [!IF "node:exists(WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerSpinlockID)"!](([!"WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerSpinlockID"!]u))[!ELSE!](0u)[!ENDIF!]
# define WDGIF_STATE_COMBINER_START_UP_SYNC_CYCLES        [!IF "node:exists(WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerStartUpSyncCycles)"!](([!"WdgIfStateCombiner/WdgIfStateCombinerGeneral/WdgIfStateCombinerStartUpSyncCycles"!]u))[!ELSE!](0u)[!ENDIF!]

#endif /* WDGIF_CFG_FEATURES_H */

/**********************************************************************************************************************
 *  END OF FILE: WdgIf_Cfg_Features.h
 *********************************************************************************************************************/
[!ENDSELECT!][!//
