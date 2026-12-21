/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vBrs_Lcfg.c
 *            Module: vBRS
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#define VBRS_LCFG_SOURCE

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/

#include "vBrs_Lcfg.h"

#if (BRSHW_SOURCECODE_TEMPLATE_VERSION >= 0x0103u)
/*******************************************************************************
 Logical to phyiscal core assingment
*******************************************************************************/
extern Brs_AddressOfConstType BRSHW_DEFINE_STARTUP_STACK(0);
extern Brs_AddressOfConstType BRSHW_DEFINE_EXCVEC(0);
extern Brs_AddressOfConstType BRSHW_DEFINE_INTVEC(0);
extern Brs_AddressOfConstType BRSHW_DEFINE_STARTUP_STACK(1);
extern Brs_AddressOfConstType BRSHW_DEFINE_EXCVEC(1);
extern Brs_AddressOfConstType BRSHW_DEFINE_INTVEC(1);

const uint32 BrsMain_CoreConfig_Size = 2;

/* See BrsMain_Types.h for declaration of BrsMain_CoreConfig.
   Information is mainly used for StartupStack pointer initialization in StartupCode and
   call of BrsHw_ExceptionTable_Init() in main().
   For MultiCore setups, the information is mainly based on the actual OS configuration */

const brsMain_CoreType BrsMain_CoreConfig[2u] =
{
  {
    /* .LogicalCoreId        = */ 0u,
    /* .PhysicalCoreId       = */ 0u,
    /* .StartupStackEndLabel = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_STARTUP_STACK(0)),
    /* .StartupStackSize     = */ 1024u,
    /* .CoreIsAsr            = */ ASR,
    /* .ExcVecLabel          = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_EXCVEC(0)),
    /* .IntVecLabel          = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_INTVEC(0))
  },
  {
    /* .LogicalCoreId        = */ 1u,
    /* .PhysicalCoreId       = */ 1u,
    /* .StartupStackEndLabel = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_STARTUP_STACK(1)),
    /* .StartupStackSize     = */ 1024u,
    /* .CoreIsAsr            = */ ASR,
    /* .ExcVecLabel          = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_EXCVEC(1)),
    /* .IntVecLabel          = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_INTVEC(1))
  }
};
#endif /*BRSHW_SOURCECODE_TEMPLATE_VERSION>=0x0103u*/
