/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: vLinkGen_Lcfg.h
 *            Module: vLinkGen
 *         Generator: AUTOSAR BSW Configurator (EB Template - audited via davinci-jar-to-eb-template)
 *********************************************************************************************************************/

#ifndef VLINKGEN_LCFG_H
# define VLINKGEN_LCFG_H

/**********************************************************************************************************************
 *  INCLUDES
 *********************************************************************************************************************/

# include "Std_Types.h"
# include "vLinkGen_Cfg.h"

/**********************************************************************************************************************
 *  GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL FUNCTION MACROS
 *********************************************************************************************************************/

/**********************************************************************************************************************
 *  GLOBAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/

/*! Definition of a generic memory area to be initialized. */
typedef struct
{
  /*! Start address of the memory area. */
  uint32 Start;
  /*! End address of the memory area. */
  uint32 End;
  /*! Core ID to perform the initialization. */
  uint32 Core;
  /*! ECC alignment of memory area in bytes. */
  uint32 Alignment;
} vLinkGen_MemArea;

/*! Definition of a generic initialization set. */
typedef struct
{
  /*! Number of memory areas in this set. */
  uint32 Num;
  /*! Table of generic memory areas. */
  const vLinkGen_MemArea *Areas;
} vLinkGen_MemAreaSet;

/*! Definition of a RAM memory area to be initialized with concrete data from ROM. */
typedef struct
{
  /*! Start address of the RAM memory area. */
  uint32 Start;
  /*! End address of the RAM memory area. */
  uint32 End;
  /*! Start address of the ROM memory area containing the init data. */
  uint32 Romstart;
  /*! End address of the ROM memory area containing the init data. */
  uint32 Romend;
  /*! Core ID to perform the initialization. */
  uint32 Core;
  /*! ECC alignment of memory area in bytes. */
  uint32 Alignment;
} vLinkGen_RamMemArea;

/*! Definition of a ROM to RAM initialization set. */
typedef struct
{
  /*! Number of memory areas in this set. */
  uint32 Num;
  /*! Table of ROM to RAM memory areas. */
  const vLinkGen_RamMemArea *Areas;
} vLinkGen_RamMemAreaSet;

/**********************************************************************************************************************
 *  GLOBAL DATA PROTOTYPES
 *********************************************************************************************************************/

/* Extern declarations of start/limit address labels. */
extern uint8 _MSR_PBCFG_VAR_CLEARED_LIMIT[]; 
extern uint8 _MSR_PBCFG_VAR_CLEARED_START[]; 
extern uint8 _MSR_PBCFG_VAR_INIT_LIMIT[]; 
extern uint8 _MSR_PBCFG_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _MSR_PBCFG_VAR_INIT_ROM_START[]; 
extern uint8 _MSR_PBCFG_VAR_INIT_START[]; 
extern uint8 _MSR_VAR_CLEARED_LIMIT[]; 
extern uint8 _MSR_VAR_CLEARED_START[]; 
extern uint8 _MSR_VAR_INIT_LIMIT[]; 
extern uint8 _MSR_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _MSR_VAR_INIT_ROM_START[]; 
extern uint8 _MSR_VAR_INIT_START[]; 
extern uint8 _MSR_VAR_POWER_ON_CLEARED_LIMIT[]; 
extern uint8 _MSR_VAR_POWER_ON_CLEARED_START[]; 
extern uint8 _MSR_VAR_POWER_ON_INIT_LIMIT[]; 
extern uint8 _MSR_VAR_POWER_ON_INIT_ROM_LIMIT[]; 
extern uint8 _MSR_VAR_POWER_ON_INIT_ROM_START[]; 
extern uint8 _MSR_VAR_POWER_ON_INIT_START[]; 
extern uint8 _MSR_VAR_SAVED_ZONE_INIT_LIMIT[]; 
extern uint8 _MSR_VAR_SAVED_ZONE_INIT_ROM_LIMIT[]; 
extern uint8 _MSR_VAR_SAVED_ZONE_INIT_ROM_START[]; 
extern uint8 _MSR_VAR_SAVED_ZONE_INIT_START[]; 
extern uint8 _OS_DATA_CORE0_VAR_INIT_LIMIT[]; 
extern uint8 _OS_DATA_CORE0_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_DATA_CORE0_VAR_INIT_ROM_START[]; 
extern uint8 _OS_DATA_CORE0_VAR_INIT_START[]; 
extern uint8 _OS_DATA_CORE0_VAR_ZERO_INIT_LIMIT[]; 
extern uint8 _OS_DATA_CORE0_VAR_ZERO_INIT_START[]; 
extern uint8 _OS_DATA_CORE1_VAR_INIT_LIMIT[]; 
extern uint8 _OS_DATA_CORE1_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_DATA_CORE1_VAR_INIT_ROM_START[]; 
extern uint8 _OS_DATA_CORE1_VAR_INIT_START[]; 
extern uint8 _OS_DATA_CORE1_VAR_ZERO_INIT_LIMIT[]; 
extern uint8 _OS_DATA_CORE1_VAR_ZERO_INIT_START[]; 
extern uint8 _OS_DATA_SHARED_VAR_INIT_LIMIT[]; 
extern uint8 _OS_DATA_SHARED_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_DATA_SHARED_VAR_INIT_ROM_START[]; 
extern uint8 _OS_DATA_SHARED_VAR_INIT_START[]; 
extern uint8 _OS_GLOBALSHARED_VAR_INIT_LIMIT[]; 
extern uint8 _OS_GLOBALSHARED_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_GLOBALSHARED_VAR_INIT_ROM_START[]; 
extern uint8 _OS_GLOBALSHARED_VAR_INIT_START[]; 
extern uint8 _OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_LIMIT[]; 
extern uint8 _OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_ROM_LIMIT[]; 
extern uint8 _OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_ROM_START[]; 
extern uint8 _OS_GLOBALSHARED_VAR_SAVED_ZONE_INIT_START[]; 
extern uint8 _OS_GLOBALSHARED_VAR_ZERO_INIT_LIMIT[]; 
extern uint8 _OS_GLOBALSHARED_VAR_ZERO_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_INIT_ROM_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_ROM_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_ROM_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_SAVED_ZONE_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_ZERO_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core0_VAR_ZERO_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_INIT_ROM_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_INIT_ROM_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_ROM_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_ROM_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_SAVED_ZONE_INIT_START[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_ZERO_INIT_LIMIT[]; 
extern uint8 _OS_OsApplication_Trusted_Core1_VAR_ZERO_INIT_START[]; 
extern uint8 _VX1000_LIMIT[]; 
extern uint8 _VX1000_START[]; 
extern uint8 _bss_LIMIT[]; 
extern uint8 _bss_START[]; 
extern uint8 _data_LIMIT[]; 
extern uint8 _data_ROM_LIMIT[]; 
extern uint8 _data_ROM_START[]; 
extern uint8 _data_START[]; 
extern uint8 _sbss_LIMIT[]; 
extern uint8 _sbss_START[]; 
extern uint8 _sdata_LIMIT[]; 
extern uint8 _sdata_ROM_LIMIT[]; 
extern uint8 _sdata_ROM_START[]; 
extern uint8 _sdata_START[]; 
extern uint8 _zbss_LIMIT[]; 
extern uint8 _zbss_START[]; 
extern uint8 _zdata_LIMIT[]; 
extern uint8 _zdata_ROM_LIMIT[]; 
extern uint8 _zdata_ROM_START[]; 
extern uint8 _zdata_START[]; 

/* Extern declarations of initialization tables. */
extern const vLinkGen_MemArea vLinkGen_ZeroInit_Early_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_Early_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_HardReset_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_HardReset_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_One_Blocks[VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_One_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_PowerOn_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_Three_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_Two_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS]; 
extern const vLinkGen_MemArea vLinkGen_ZeroInit_Zero_Groups[VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_HardReset_Groups[VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_One_Groups[VLINKGEN_CFG_NUM_INIT_ONE_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_PowerOn_Groups[VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_Three_Groups[VLINKGEN_CFG_NUM_INIT_THREE_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_Two_Groups[VLINKGEN_CFG_NUM_INIT_TWO_GROUPS]; 
extern const vLinkGen_RamMemArea vLinkGen_Init_Zero_Groups[VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS]; 

/* Extern declarations of initialization structures. */
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Early_BlocksSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Early_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_HardReset_BlocksSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_HardReset_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_One_BlocksSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_One_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_PowerOn_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Three_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Two_GroupsSet; 
extern const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Zero_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_HardReset_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_One_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_PowerOn_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_Three_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_Two_GroupsSet; 
extern const vLinkGen_RamMemAreaSet vLinkGen_Init_Zero_GroupsSet; 

/**********************************************************************************************************************
 *  GLOBAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/

#endif /* VLINKGEN_LCFG_H */

/**********************************************************************************************************************
 *  END OF FILE: vLinkGen_Lcfg.h
 *********************************************************************************************************************/
