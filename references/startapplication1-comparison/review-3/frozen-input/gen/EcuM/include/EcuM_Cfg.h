/**********************************************************************************************************************
 *  COPYRIGHT
 *  -------------------------------------------------------------------------------------------------------------------
 *  \verbatim
 *  This file is part of the AUTOSAR BSW Configurator generated output.
 *  \endverbatim
 *  -------------------------------------------------------------------------------------------------------------------
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: EcuM_Cfg.h
 *            Module: EcuM
 *         Generator: AUTOSAR BSW Configurator (EB Template)
 *********************************************************************************************************************/

#if !defined(ECUM_CFG_H)
#define ECUM_CFG_H

/**********************************************************************************************************************
 *  PRE-COMPILE Switches
 *********************************************************************************************************************/
/* pre-compile switches for development error detection and reporting */
#ifndef ECUM_DEV_ERROR_DETECT
#define ECUM_DEV_ERROR_DETECT STD_ON
#endif
#ifndef ECUM_DEV_ERROR_REPORT
#define ECUM_DEV_ERROR_REPORT STD_ON
#endif

/* pre-compile switches for EcuM configuration */
# define ECUM_SCHM_START_INITIALIZATION                               (STD_ON)
# define ECUM_DEFERRED_BSWM_NOTIFICATION                              (STD_OFF)
# define ECUM_NONCHANNEL_WAKEUP_RUN                                   (STD_OFF)
#define ECUM_SLAVE_CORE_HANDLING (STD_ON)
# define ECUM_BSW_ERROR_HOOK                                          (STD_ON)

/* pre-compile switches for APIs */
# define ECUM_VERSION_INFO_API                                        (STD_OFF)

# define ECUM_ENABLE_DEF_BEHAVIOR                                     (STD_OFF)
# define ECUM_RESET_LOOP_DETECTION                                    (STD_OFF)
# define ECUM_ALARM_CLOCK_PRESENT                                     (STD_OFF)
# define ECUM_MODE_HANDLING                                           (STD_OFF)

# define ECUM_FIXED_BEHAVIOR                                          (STD_OFF)
# define ECUM_SUPPORT_RTE                                             (STD_OFF)
# define ECUM_SUPPORT_RTE_MODE_SWITCH                                 (STD_OFF)
# define ECUM_SUPPORT_RTE_MODE_SWITCH_ACK                             (STD_OFF)
# define ECUM_INCLUDE_NVRAM_MGR                                       (STD_OFF)
# define ECUM_SUPPORT_DEM                                             (STD_OFF)
# define ECUM_SUPPORT_COMM                                            (STD_OFF)

#ifndef ECUM_USE_DUMMY_STATEMENT
#define ECUM_USE_DUMMY_STATEMENT STD_ON /* /MICROSAR/vSet/vSetGeneral/vSetDummyStatementKind */
#endif
#ifndef ECUM_DUMMY_STATEMENT
#define ECUM_DUMMY_STATEMENT(v) (v)=(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */
#endif
#ifndef ECUM_DUMMY_STATEMENT_CONST
#define ECUM_DUMMY_STATEMENT_CONST(v) (void)(v) /* PRQA S 3453 */ /* MD_MSR_FctLikeMacro */
#endif
#ifndef ECUM_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define ECUM_ATOMIC_BIT_ACCESS_IN_BITFIELD STD_OFF /* /MICROSAR/EcuC/EcucGeneral/AtomicBitAccessInBitfield */
#endif
#ifndef ECUM_ATOMIC_VARIABLE_ACCESS
#define ECUM_ATOMIC_VARIABLE_ACCESS 32u /* /MICROSAR/EcuC/EcucGeneral/AtomicVariableAccess */
#endif
#ifndef ECUM_PROCESSOR_TONGXIN_THA6206
#define ECUM_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef ECUM_COMP_LLVMHIGHTEC
#define ECUM_COMP_LLVMHIGHTEC
#endif
#ifndef ECUM_GEN_GENERATOR_MSR
#define ECUM_GEN_GENERATOR_MSR
#endif
#ifndef ECUM_CPUTYPE_BITORDER_LSB2MSB
#define ECUM_CPUTYPE_BITORDER_LSB2MSB /* /MICROSAR/vSet/vSetPlatform/vSetBitOrder */
#endif
#ifndef ECUM_CONFIGURATION_VARIANT_PRECOMPILE
#define ECUM_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef ECUM_CONFIGURATION_VARIANT_LINKTIME
#define ECUM_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef ECUM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define ECUM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef ECUM_CONFIGURATION_VARIANT
#define ECUM_CONFIGURATION_VARIANT ECUM_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef ECUM_POSTBUILD_VARIANT_SUPPORT
#define ECUM_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif

/**********************************************************************************************************************
 *  PRE-COMPILE Counts and Switches
 *********************************************************************************************************************/
#define ECUM_RESETMODECOUNT                                           (4u)
#define ECUM_SHUTDOWNCAUSECOUNT                                       (4u)
#define ECUM_NUMBER_OF_CORES (2u)
#define ECUM_NUMBER_OF_OS_APPLICATIONS (2u)

#define ECUM_CORE_ID_STARTUP                                          OS_CORE_ID_MASTER
#define ECUM_CORE_ID_BSW OS_CORE_ID_MASTER
#define ECUM_OS_RESOURCE                                              OsResource

#define ECUM_BSWM_CONFIG_POINTER                                      BswM_Config_Ptr
#define ECUM_SCHM_CONFIG_POINTER                                      

typedef volatile uint32 EcuM_CoreStatusType;
typedef EcuM_CoreStatusType *EcuM_CoreStatusArrayType;

#define EcuM_SetCoreStatusValue(partitionIdx, value)                  (*EcuM_GetCoreStatus(partitionIdx) = value)
#define EcuM_GetCoreStatusValue(partitionIdx)                         (*EcuM_GetCoreStatus(partitionIdx))

# if (STD_ON == ECUM_DEV_ERROR_DETECT)
#  define EcuM_Det_ReportError(EcuM_FunctionId, EcuM_ErrorCode)       ((void)Det_ReportError((ECUM_MODULE_ID), (ECUM_INSTANCE_ID), (EcuM_FunctionId), (EcuM_ErrorCode)))
# else
#  define EcuM_Det_ReportError(EcuM_FunctionId, EcuM_ErrorCode)
# endif


/**********************************************************************************************************************
 *  ComStackLib Configuration Defines
 *********************************************************************************************************************/
#define ECUM_PBCONFIG                                                                               STD_OFF
#define ECUM_LTCONFIGIDXOFPBCONFIG                                                                  STD_OFF
#define ECUM_PCCONFIGIDXOFPBCONFIG                                                                  STD_OFF
#define ECUM_ALARMCLOCKTIMEOUT STD_OFF
#define ECUM_COMMCHANNELREFS                                                                        STD_ON
#define ECUM_CHANNELOFCOMMCHANNELREFS                                                               STD_ON
#define ECUM_COMMPNCREFS STD_OFF
#define ECUM_PNCOFCOMMPNCREFS STD_OFF
#define ECUM_CORESTATUS STD_ON
#define ECUM_DEFAULTAPPMODE                                                                         STD_ON
#define ECUM_DEFAULTSHUTDOWNMODE                                                                    STD_ON
#define ECUM_DEFAULTSHUTDOWNTARGET                                                                  STD_ON
#define ECUM_DRIVERINITONE                                                                          STD_ON
#define ECUM_FUNCTIONOFDRIVERINITONE                                                                STD_ON
#define ECUM_DRIVERRESTARTLIST STD_OFF
#define ECUM_FUNCTIONOFDRIVERRESTARTLIST STD_OFF
#define ECUM_FINALMAGICNUMBER                                                                       STD_OFF
#define ECUM_FLEXUSER STD_OFF
#define ECUM_ALARMCLOCKIDOFFLEXUSER STD_OFF
#define ECUM_GODOWNALLOWEDOFFLEXUSER STD_OFF
#define ECUM_MODULEIDOFFLEXUSER STD_OFF
#define ECUM_SETCLOCKALLOWEDOFFLEXUSER STD_OFF
#define ECUM_GENERATORCOMPATIBILITYVERSION                                                          STD_ON
#define ECUM_INITDATAHASHCODE                                                                       STD_OFF
#define ECUM_MAXWAKEUPSOURCECOUNT                                                                   STD_ON
#define ECUM_MODULESTATE                                                                            STD_ON
#define ECUM_NORMALMCUMODE                                                                          STD_ON
#define ECUM_PARTITIONDATA STD_ON
#define ECUM_APPLICATIONOFPARTITIONDATA STD_ON
#define ECUM_BSWMPARTITIONOFPARTITIONDATA STD_OFF
#define ECUM_ECUMPARTITIONOFPARTITIONDATA STD_ON
#define ECUM_RESOURCEOFPARTITIONDATA STD_OFF
#define ECUM_SIZEOFCOMMCHANNELREFS                                                                  STD_ON
#define ECUM_SIZEOFCORESTATUS STD_ON
#define ECUM_SIZEOFDRIVERINITONE                                                                    STD_ON
#define ECUM_SIZEOFPARTITIONDATA STD_ON
#define ECUM_SIZEOFWAKEUPSOURCELIST STD_ON
#define ECUM_SLEEPMODELIST                                                                          STD_OFF
#define ECUM_MCUMODEOFSLEEPMODELIST                                                                 STD_OFF
#define ECUM_POLLINGOFSLEEPMODELIST STD_OFF
#define ECUM_VALIDOFSLEEPMODELIST STD_OFF
#define ECUM_WAKEUPSOURCEOFSLEEPMODELIST                                                            STD_OFF
#define ECUM_VALIDATIONTIMEOUTTABLE STD_OFF
#define ECUM_WAKEUPSOURCELIST STD_ON
#define ECUM_CHECKWAKEUPTIMEOFWAKEUPSOURCELIST STD_OFF
#define ECUM_COMMCHANNELREFSENDIDXOFWAKEUPSOURCELIST                                                STD_ON
#define ECUM_COMMCHANNELREFSSTARTIDXOFWAKEUPSOURCELIST                                              STD_ON
#define ECUM_COMMCHANNELREFSUSEDOFWAKEUPSOURCELIST                                                  STD_ON
#define ECUM_COMMPNCREFSENDIDXOFWAKEUPSOURCELIST STD_OFF
#define ECUM_COMMPNCREFSSTARTIDXOFWAKEUPSOURCELIST STD_OFF
#define ECUM_COMMPNCREFSUSEDOFWAKEUPSOURCELIST STD_OFF
#define ECUM_POLLINGOFWAKEUPSOURCELIST STD_OFF
#define ECUM_REASONOFWAKEUPSOURCELIST STD_OFF
#define ECUM_VALIDOFWAKEUPSOURCELIST STD_OFF
#define ECUM_VALIDATIONTIMEOFWAKEUPSOURCELIST STD_OFF
#define ECUM_PCCONFIG                                                                               STD_ON
#define ECUM_COMMCHANNELREFSOFPCCONFIG                                                              STD_ON
#define ECUM_CORESTATUSOFPCCONFIG STD_ON
#define ECUM_DEFAULTAPPMODEOFPCCONFIG                                                               STD_ON
#define ECUM_DEFAULTSHUTDOWNMODEOFPCCONFIG                                                          STD_ON
#define ECUM_DEFAULTSHUTDOWNTARGETOFPCCONFIG                                                        STD_ON
#define ECUM_DRIVERINITONEOFPCCONFIG                                                                STD_ON
#define ECUM_FINALMAGICNUMBEROFPCCONFIG                                                             STD_OFF
#define ECUM_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG                                                STD_ON
#define ECUM_INITDATAHASHCODEOFPCCONFIG                                                             STD_OFF
#define ECUM_MAXWAKEUPSOURCECOUNTOFPCCONFIG                                                         STD_ON
#define ECUM_MODULESTATEOFPCCONFIG                                                                  STD_ON
#define ECUM_NORMALMCUMODEOFPCCONFIG                                                                STD_ON
#define ECUM_PARTITIONDATAOFPCCONFIG STD_ON
#define ECUM_SIZEOFCOMMCHANNELREFSOFPCCONFIG                                                        STD_ON
#define ECUM_SIZEOFCORESTATUSOFPCCONFIG STD_ON
#define ECUM_SIZEOFDRIVERINITONEOFPCCONFIG                                                          STD_ON
#define ECUM_SIZEOFPARTITIONDATAOFPCCONFIG STD_ON
#define ECUM_SIZEOFWAKEUPSOURCELISTOFPCCONFIG STD_ON
#define ECUM_WAKEUPSOURCELISTOFPCCONFIG STD_ON

#define ECUM_NO_COMMCHANNELREFSENDIDXOFWAKEUPSOURCELIST 255u
#define ECUM_NO_COMMCHANNELREFSSTARTIDXOFWAKEUPSOURCELIST 255u

#define ECUM_ISDEF_CHANNELOFCOMMCHANNELREFS                                                         STD_ON
#define ECUM_ISDEF_CORESTATUS                                                                       STD_OFF
#define ECUM_ISDEF_FUNCTIONOFDRIVERINITONE                                                          STD_OFF
#define ECUM_ISDEF_APPLICATIONOFPARTITIONDATA                                                       STD_OFF
#define ECUM_ISDEF_ECUMPARTITIONOFPARTITIONDATA STD_ON
#define ECUM_ISDEF_COMMCHANNELREFSENDIDXOFWAKEUPSOURCELIST                                          STD_OFF
#define ECUM_ISDEF_COMMCHANNELREFSSTARTIDXOFWAKEUPSOURCELIST                                        STD_OFF
#define ECUM_ISDEF_COMMCHANNELREFSUSEDOFWAKEUPSOURCELIST                                            STD_OFF
#define ECUM_ISDEF_COMMCHANNELREFSOFPCCONFIG                                                        STD_ON
#define ECUM_ISDEF_CORESTATUSOFPCCONFIG STD_ON
#define ECUM_ISDEF_DRIVERINITONEOFPCCONFIG                                                          STD_ON
#define ECUM_ISDEF_MODULESTATEOFPCCONFIG                                                            STD_ON
#define ECUM_ISDEF_PARTITIONDATAOFPCCONFIG STD_ON
#define ECUM_ISDEF_WAKEUPSOURCELISTOFPCCONFIG STD_ON

#define ECUM_EQ2_CHANNELOFCOMMCHANNELREFS                                                           ComMConf_ComMChannel_CN_MotorDomain_7dbd6036
#define ECUM_EQ2_CORESTATUS
#define ECUM_EQ2_FUNCTIONOFDRIVERINITONE
#define ECUM_EQ2_APPLICATIONOFPARTITIONDATA
#define ECUM_EQ2_ECUMPARTITIONOFPARTITIONDATA TRUE
#define ECUM_EQ2_COMMCHANNELREFSENDIDXOFWAKEUPSOURCELIST
#define ECUM_EQ2_COMMCHANNELREFSSTARTIDXOFWAKEUPSOURCELIST
#define ECUM_EQ2_COMMCHANNELREFSUSEDOFWAKEUPSOURCELIST
#define ECUM_EQ2_COMMCHANNELREFSOFPCCONFIG                                                          EcuM_ComMChannelRefs
#define ECUM_EQ2_CORESTATUSOFPCCONFIG                                                               EcuM_CoreStatus
#define ECUM_EQ2_DRIVERINITONEOFPCCONFIG                                                            EcuM_DriverInitOne
#define ECUM_EQ2_MODULESTATEOFPCCONFIG                                                              (&(EcuM_ModuleState))
#define ECUM_EQ2_PARTITIONDATAOFPCCONFIG                                                            EcuM_PartitionData
#define ECUM_EQ2_WAKEUPSOURCELISTOFPCCONFIG                                                         EcuM_WakeupSourceList

#define EcuM_Config_Ptr                                                                             NULL_PTR
#define EcuM_Config                                                                                 NULL_PTR

#define ECUM_CHECK_INIT_POINTER                                                                     STD_OFF
#define ECUM_FINAL_MAGIC_NUMBER                                                                     0x0A1Eu
#define ECUM_INDIVIDUAL_POSTBUILD                                                                   STD_OFF
#define ECUM_INIT_DATA                                                                              ECUM_CONST
#define ECUM_INIT_DATA_HASH_CODE                                                                    1797910197
#define ECUM_USE_ECUM_BSW_ERROR_HOOK                                                                STD_OFF
#define ECUM_USE_INIT_POINTER                                                                       STD_OFF


/**********************************************************************************************************************
 *  GLOBAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/
typedef P2FUNC ( void, ECUM_CODE, EcuM_DriverFuncType)( void );

typedef uint8 EcuM_SizeOfComMChannelRefsType;
typedef uint8 EcuM_SizeOfCoreStatusType;
typedef uint8 EcuM_SizeOfDriverInitOneType;
typedef uint8 EcuM_SizeOfPartitionDataType;
typedef uint8 EcuM_SizeOfWakeupSourceListType;

typedef uint8_least EcuM_ComMChannelRefsIterType;
typedef uint8_least EcuM_CoreStatusIterType;
typedef uint8_least EcuM_DriverInitOneIterType;
typedef uint8_least EcuM_PartitionDataIterType;
typedef uint8_least EcuM_WakeupSourceListIterType;

typedef uint8 EcuM_ChannelOfComMChannelRefsType;
typedef uint32 EcuM_DefaultAppModeType;
typedef uint8 EcuM_DefaultShutdownModeType;
typedef uint16 EcuM_GeneratorCompatibilityVersionType;
typedef uint8 EcuM_MaxWakeupSourceCountType;
typedef uint32 EcuM_NormalMcuModeType;
typedef uint8 EcuM_ApplicationOfPartitionDataType;
typedef boolean EcuM_EcuMPartitionOfPartitionDataType;
typedef uint8 EcuM_ComMChannelRefsEndIdxOfWakeupSourceListType;
typedef uint8 EcuM_ComMChannelRefsStartIdxOfWakeupSourceListType;
typedef boolean EcuM_ComMChannelRefsUsedOfWakeupSourceListType;

typedef struct sEcuM_ComMChannelRefsType
{
  uint8 EcuM_ComMChannelRefsNeverUsed;
} EcuM_ComMChannelRefsType;

typedef struct sEcuM_DriverInitOneType
{
  EcuM_DriverFuncType FunctionOfDriverInitOne;
} EcuM_DriverInitOneType;



typedef struct sEcuM_PartitionDataType
{
  EcuM_ApplicationOfPartitionDataType ApplicationOfPartitionData;
} EcuM_PartitionDataType;

typedef struct sEcuM_WakeupSourceListType
{

  EcuM_ComMChannelRefsEndIdxOfWakeupSourceListType ComMChannelRefsEndIdxOfWakeupSourceList;
  EcuM_ComMChannelRefsStartIdxOfWakeupSourceListType ComMChannelRefsStartIdxOfWakeupSourceList;
} EcuM_WakeupSourceListType;

typedef P2CONST(EcuM_ComMChannelRefsType, TYPEDEF, ECUM_CONST) EcuM_ComMChannelRefsPtrType;
typedef P2CONST(EcuM_CoreStatusArrayType, TYPEDEF, ECUM_CONST) EcuM_CoreStatusPtrType;
typedef P2CONST(EcuM_DriverInitOneType, TYPEDEF, ECUM_CONST) EcuM_DriverInitOnePtrType;
typedef P2VAR(EcuM_StateType, TYPEDEF, ECUM_VAR_NO_INIT) EcuM_ModuleStatePtrType;
typedef P2CONST(EcuM_PartitionDataType, TYPEDEF, ECUM_CONST) EcuM_PartitionDataPtrType;
typedef P2CONST(EcuM_WakeupSourceListType, TYPEDEF, ECUM_CONST) EcuM_WakeupSourceListPtrType;
typedef P2CONST(EcuM_DefaultAppModeType, TYPEDEF, ECUM_CONST) EcuM_DefaultAppModeOfPCConfigPtrType;
typedef P2CONST(EcuM_StateType, TYPEDEF, ECUM_CONST) EcuM_DefaultShutdownTargetOfPCConfigPtrType;
typedef P2CONST(EcuM_NormalMcuModeType, TYPEDEF, ECUM_CONST) EcuM_NormalMcuModeOfPCConfigPtrType;

typedef struct sEcuM_PCConfigType
{
  uint8 EcuM_PCConfigNeverUsed;
} EcuM_PCConfigType;

typedef EcuM_PCConfigType EcuM_PbConfigType;

#endif /* ECUM_CFG_H */

