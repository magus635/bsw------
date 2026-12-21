/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vLinkGen_Lcfg.c
 *            Module: vLinkGen
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#define VLINKGEN_LCFG_SOURCE

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/

#include "vLinkGen_Lcfg.h"

/**********************************************************************************************************************
 *  LOCAL CONSTANT MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  LOCAL FUNCTION MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  LOCAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  LOCAL DATA PROTOTYPES
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL DATA
 *********************************************************************************************************************/

/* Memory region blocks to be initialized with zeros in stage Early */
const vLinkGen_MemArea vLinkGen_ZeroInit_Early_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Memory region blocks to be initialized with zeros in stage One */
const vLinkGen_MemArea vLinkGen_ZeroInit_One_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Memory region blocks to be initialized with zeros in stage HardReset */
const vLinkGen_MemArea vLinkGen_ZeroInit_HardReset_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage Early */
const vLinkGen_MemArea vLinkGen_ZeroInit_Early_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage Zero */
const vLinkGen_MemArea vLinkGen_ZeroInit_Zero_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage One */
const vLinkGen_MemArea vLinkGen_ZeroInit_One_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS] =
{
  { /*  MSR_PBCFG_VAR_CLEARED  */ 
     /*  .Start  */ (uint32)_MSR_PBCFG_VAR_CLEARED_START, 
     /*  .End  */ (uint32)_MSR_PBCFG_VAR_CLEARED_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  MSR_VAR_CLEARED  */ 
     /*  .Start  */ (uint32)_MSR_VAR_CLEARED_START, 
     /*  .End  */ (uint32)_MSR_VAR_CLEARED_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_DATA_CORE0_VAR_ZERO_INIT  */ 
     /*  .Start  */ (uint32)_OS_DATA_CORE0_VAR_ZERO_INIT_START, 
     /*  .End  */ (uint32)_OS_DATA_CORE0_VAR_ZERO_INIT_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_DATA_CORE1_VAR_ZERO_INIT  */ 
     /*  .Start  */ (uint32)_OS_DATA_CORE1_VAR_ZERO_INIT_START, 
     /*  .End  */ (uint32)_OS_DATA_CORE1_VAR_ZERO_INIT_LIMIT, 
     /*  .Core  */ 1u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_GLOBALSHARED_VAR_ZERO_INIT  */ 
     /*  .Start  */ (uint32)_OS_GLOBALSHARED_VAR_ZERO_INIT_START, 
     /*  .End  */ (uint32)_OS_GLOBALSHARED_VAR_ZERO_INIT_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_OsApplication_Trusted_Core0_VAR_ZERO_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_ZERO_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_ZERO_INIT_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_OsApplication_Trusted_Core1_VAR_ZERO_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_ZERO_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_ZERO_INIT_LIMIT, 
     /*  .Core  */ 1u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  VX1000  */ 
     /*  .Start  */ (uint32)_VX1000_START, 
     /*  .End  */ (uint32)_VX1000_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  bss  */ 
     /*  .Start  */ (uint32)_bss_START, 
     /*  .End  */ (uint32)_bss_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  sbss  */ 
     /*  .Start  */ (uint32)_sbss_START, 
     /*  .End  */ (uint32)_sbss_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  zbss  */ 
     /*  .Start  */ (uint32)_zbss_START, 
     /*  .End  */ (uint32)_zbss_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage Two */
const vLinkGen_MemArea vLinkGen_ZeroInit_Two_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage Three */
const vLinkGen_MemArea vLinkGen_ZeroInit_Three_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage HardReset */
const vLinkGen_MemArea vLinkGen_ZeroInit_HardReset_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with zeros in stage PowerOn */
const vLinkGen_MemArea vLinkGen_ZeroInit_PowerOn_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS] =
{
  { /*  MSR_VAR_POWER_ON_CLEARED  */ 
     /*  .Start  */ (uint32)_MSR_VAR_POWER_ON_CLEARED_START, 
     /*  .End  */ (uint32)_MSR_VAR_POWER_ON_CLEARED_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  {
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage Zero */
const vLinkGen_RamMemArea vLinkGen_Init_Zero_Groups[VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage One */
const vLinkGen_RamMemArea vLinkGen_Init_One_Groups[VLINKGEN_CFG_NUM_INIT_ONE_GROUPS] =
{
  { /*  MSR_PBCFG_VAR_INIT  */ 
     /*  .Start  */ (uint32)_MSR_PBCFG_VAR_INIT_START, 
     /*  .End  */ (uint32)_MSR_PBCFG_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_MSR_PBCFG_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_MSR_PBCFG_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  MSR_VAR_INIT  */ 
     /*  .Start  */ (uint32)_MSR_VAR_INIT_START, 
     /*  .End  */ (uint32)_MSR_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_MSR_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_MSR_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  MSR_VAR_SAVED_ZONE_INIT  */ 
     /*  .Start  */ (uint32)_MSR_VAR_SAVED_ZONE_INIT_START, 
     /*  .End  */ (uint32)_MSR_VAR_SAVED_ZONE_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_MSR_VAR_SAVED_ZONE_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_MSR_VAR_SAVED_ZONE_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_DATA_CORE0_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_DATA_CORE0_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_DATA_CORE0_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_DATA_CORE0_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_DATA_CORE0_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_DATA_CORE1_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_DATA_CORE1_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_DATA_CORE1_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_DATA_CORE1_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_DATA_CORE1_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 1u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_DATA_SHARED_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_DATA_SHARED_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_DATA_SHARED_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_DATA_SHARED_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_DATA_SHARED_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_GLOBALSHARED_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_GLOBALSHARED_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_GLOBALSHARED_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_GLOBALSHARED_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_GLOBALSHARED_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT  */ 
     /*  .Start  */ (uint32)_OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_START, 
     /*  .End  */ (uint32)_OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_OsApplication_Trusted_Core0_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  OS_OsApplication_Trusted_Core1_VAR_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_INIT_ROM_LIMIT, 
     /*  .Core  */ 1u, 
     /*  .Alignment  */ 8u
  }, 
  { /*  OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT  */ 
     /*  .Start  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_START, 
     /*  .End  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_ROM_LIMIT, 
     /*  .Core  */ 1u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  data  */ 
     /*  .Start  */ (uint32)_data_START, 
     /*  .End  */ (uint32)_data_LIMIT, 
     /*  .Romstart  */ (uint32)_data_ROM_START, 
     /*  .Romend  */ (uint32)_data_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  sdata  */ 
     /*  .Start  */ (uint32)_sdata_START, 
     /*  .End  */ (uint32)_sdata_LIMIT, 
     /*  .Romstart  */ (uint32)_sdata_ROM_START, 
     /*  .Romend  */ (uint32)_sdata_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  { /*  zdata  */ 
     /*  .Start  */ (uint32)_zdata_START, 
     /*  .End  */ (uint32)_zdata_LIMIT, 
     /*  .Romstart  */ (uint32)_zdata_ROM_START, 
     /*  .Romend  */ (uint32)_zdata_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage Two */
const vLinkGen_RamMemArea vLinkGen_Init_Two_Groups[VLINKGEN_CFG_NUM_INIT_TWO_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage Three */
const vLinkGen_RamMemArea vLinkGen_Init_Three_Groups[VLINKGEN_CFG_NUM_INIT_THREE_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage HardReset */
const vLinkGen_RamMemArea vLinkGen_Init_HardReset_Groups[VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS] =
{
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Section groups to be initialized with concrete data in stage PowerOn */
const vLinkGen_RamMemArea vLinkGen_Init_PowerOn_Groups[VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS] =
{
  { /*  MSR_VAR_POWER_ON_INIT  */ 
     /*  .Start  */ (uint32)_MSR_VAR_POWER_ON_INIT_START, 
     /*  .End  */ (uint32)_MSR_VAR_POWER_ON_INIT_LIMIT, 
     /*  .Romstart  */ (uint32)_MSR_VAR_POWER_ON_INIT_ROM_START, 
     /*  .Romend  */ (uint32)_MSR_VAR_POWER_ON_INIT_ROM_LIMIT, 
     /*  .Core  */ 0u, 
     /*  .Alignment  */ 4u
  }, 
  {
    0u, 
    0u, 
    0u, 
    0u, 
    0u, 
    0u
  }
};

/* Memory region blocks to be initialized with zeros in stage Early */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Early_BlocksSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS, 
  vLinkGen_ZeroInit_Early_Blocks
};

/* Memory region blocks to be initialized with zeros in stage One */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_One_BlocksSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS, 
  vLinkGen_ZeroInit_One_Blocks
};

/* Memory region blocks to be initialized with zeros in stage HardReset */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_HardReset_BlocksSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS, 
  vLinkGen_ZeroInit_HardReset_Blocks
};

/* Section groups to be initialized with zeros in stage Early */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Early_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS, 
  vLinkGen_ZeroInit_Early_Groups
};

/* Section groups to be initialized with zeros in stage Zero */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Zero_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS, 
  vLinkGen_ZeroInit_Zero_Groups
};

/* Section groups to be initialized with zeros in stage One */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_One_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS, 
  vLinkGen_ZeroInit_One_Groups
};

/* Section groups to be initialized with zeros in stage Two */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Two_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS, 
  vLinkGen_ZeroInit_Two_Groups
};

/* Section groups to be initialized with zeros in stage Three */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Three_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS, 
  vLinkGen_ZeroInit_Three_Groups
};

/* Section groups to be initialized with zeros in stage HardReset */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_HardReset_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS, 
  vLinkGen_ZeroInit_HardReset_Groups
};

/* Section groups to be initialized with zeros in stage PowerOn */
const vLinkGen_MemAreaSet vLinkGen_ZeroInit_PowerOn_GroupsSet =
{
  VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS, 
  vLinkGen_ZeroInit_PowerOn_Groups
};

/* Section groups to be initialized with concrete data in stage Zero */
const vLinkGen_RamMemAreaSet vLinkGen_Init_Zero_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS, 
  vLinkGen_Init_Zero_Groups
};

/* Section groups to be initialized with concrete data in stage One */
const vLinkGen_RamMemAreaSet vLinkGen_Init_One_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_ONE_GROUPS, 
  vLinkGen_Init_One_Groups
};

/* Section groups to be initialized with concrete data in stage Two */
const vLinkGen_RamMemAreaSet vLinkGen_Init_Two_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_TWO_GROUPS, 
  vLinkGen_Init_Two_Groups
};

/* Section groups to be initialized with concrete data in stage Three */
const vLinkGen_RamMemAreaSet vLinkGen_Init_Three_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_THREE_GROUPS, 
  vLinkGen_Init_Three_Groups
};

/* Section groups to be initialized with concrete data in stage HardReset */
const vLinkGen_RamMemAreaSet vLinkGen_Init_HardReset_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS, 
  vLinkGen_Init_HardReset_Groups
};

/* Section groups to be initialized with concrete data in stage PowerOn */
const vLinkGen_RamMemAreaSet vLinkGen_Init_PowerOn_GroupsSet =
{
  VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS, 
  vLinkGen_Init_PowerOn_Groups
};

/**********************************************************************************************************************
 *  LOCAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  LOCAL FUNCTIONS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL FUNCTIONS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  END OF FILE: vLinkGen_Lcfg.c
 *********************************************************************************************************************/
