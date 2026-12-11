[!INCLUDE "../PduR_Common.m"!][!CALL "PduR_InitModel"!][!//
/**********************************************************************************************************************
 *  FILE DESCRIPTION
 *  -------------------------------------------------------------------------------------------------------------------
 *              File: PduR_Lcfg.h
 *   Generation Time: [!"$g_GenTime"!]
 *            Module: PduR
 *         Generator: AUTOSAR Configurator EB Template Engine
 *********************************************************************************************************************/


#if !defined (PDUR_LCFG_H)
# define PDUR_LCFG_H

/**********************************************************************************************************************
 * MISRA JUSTIFICATION
 *********************************************************************************************************************/

/**********************************************************************************************************************
 * INCLUDES
 *********************************************************************************************************************/
# include "PduR_Types.h"
# include "PduR_Cfg.h"
# include "Os.h"
# include "PduR_PBcfg.h"

/* include headers with symbolic name values */
/* \trace SPEC-2020167 */

[!LOOP "text:split($g_ModuleHeaders, '~')"!][!//
#include "[!"."!]"
[!ENDLOOP!][!//



/**********************************************************************************************************************
 * GLOBAL CONSTANT MACROS
 *********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  PduRPCDataSwitches  PduR Data Switches  (PRE_COMPILE)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
#define PDUR_APPLICATIONID2DESTAPPLICATIONMANAGERROM                                                STD_OFF  /**< the struct is deactivated because all elements are deactivated in all variants. */
#define PDUR_DESTAPPLICATIONMANAGERROMIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                  STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_DESTAPPLICATIONMANAGERROMUSEDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                 STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_INVALIDHNDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                                    STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_PARTITIONCONFIGIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                            STD_OFF  /**< the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_BMTXBUFFERARRAYRAM                                                                     STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINDROM                                                                       STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferIndRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERROMIDXOFBMTXBUFFERINDROM                                                     STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferIndRom.BmTxBufferRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINSTANCERAM                                                                  STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferInstanceRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_BMTXBUFFERARRAYRAMREADIDXOFBMTXBUFFERINSTANCERAM                                       STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferInstanceRam.BmTxBufferArrayRamReadIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_BMTXBUFFERINSTANCEROM                                                                  STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferInstanceRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERROMIDXOFBMTXBUFFERINSTANCEROM                                                STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferInstanceRom.BmTxBufferRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERMETADATAARRAYRAM                                                             STD_OFF  /**< the array is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_BMTXBUFFERRAM                                                                          STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_ALLOCATEDOFBMTXBUFFERRAM                                                               STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRam.Allocated' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERARRAYRAMWRITEIDXOFBMTXBUFFERRAM                                              STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRam.BmTxBufferArrayRamWriteIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_RXLENGTHOFBMTXBUFFERRAM                                                                STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRam.RxLength' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERROM                                                                          STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERARRAYRAMENDIDXOFBMTXBUFFERROM                                                STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferArrayRamEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERARRAYRAMLENGTHOFBMTXBUFFERROM                                                STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferArrayRamLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERARRAYRAMSTARTIDXOFBMTXBUFFERROM                                              STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferArrayRamStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINSTANCEROMENDIDXOFBMTXBUFFERROM                                             STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferInstanceRomEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINSTANCEROMSTARTIDXOFBMTXBUFFERROM                                           STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferInstanceRomStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERMETADATAARRAYRAMENDIDXOFBMTXBUFFERROM                                        STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferMetaDataArrayRamEndIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERMETADATAARRAYRAMLENGTHOFBMTXBUFFERROM                                        STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferMetaDataArrayRamLength' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERMETADATAARRAYRAMSTARTIDXOFBMTXBUFFERROM                                      STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferMetaDataArrayRamStartIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERMETADATAARRAYRAMUSEDOFBMTXBUFFERROM                                          STD_OFF  /**< Deactivateable: 'PduR_BmTxBufferRom.BmTxBufferMetaDataArrayRamUsed' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_CONFIGID                                                                               STD_ON
#define PDUR_DEFERREDEVENTCACHEARRAYRAM                                                             STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheArrayRam' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_RMGDESTROMIDXOFDEFERREDEVENTCACHEARRAYRAM                                              STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheArrayRam.RmGDestRomIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHERAM                                                                  STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRam' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEARRAYRAMREADIDXOFDEFERREDEVENTCACHERAM                               STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRam.DeferredEventCacheArrayRamReadIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEARRAYRAMWRITEIDXOFDEFERREDEVENTCACHERAM                              STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRam.DeferredEventCacheArrayRamWriteIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEROM                                                                  STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRom' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEARRAYRAMENDIDXOFDEFERREDEVENTCACHEROM                                STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRom.DeferredEventCacheArrayRamEndIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEARRAYRAMLENGTHOFDEFERREDEVENTCACHEROM                                STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRom.DeferredEventCacheArrayRamLength' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEARRAYRAMSTARTIDXOFDEFERREDEVENTCACHEROM                              STD_OFF  /**< Deactivateable: 'PduR_DeferredEventCacheRom.DeferredEventCacheArrayRamStartIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DESTAPPLICATIONMANAGERROM                                                              STD_ON
#define PDUR_INITIALIZEDIDXOFDESTAPPLICATIONMANAGERROM                                              STD_ON
#define PDUR_INITIALIZEDPARTITIONIDXOFDESTAPPLICATIONMANAGERROM                                     STD_ON
#define PDUR_RMGDESTROMENDIDXOFDESTAPPLICATIONMANAGERROM                                            STD_ON
#define PDUR_RMGDESTROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                                          STD_ON
#define PDUR_RMGDESTROMUSEDOFDESTAPPLICATIONMANAGERROM                                              STD_ON
#define PDUR_SRCAPPLICATIONROMENDIDXOFDESTAPPLICATIONMANAGERROM                                     STD_ON
#define PDUR_SRCAPPLICATIONROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                                   STD_ON
#define PDUR_EXCLUSIVEAREAROM                                                                       STD_ON
#define PDUR_LOCKOFEXCLUSIVEAREAROM                                                                 STD_ON
#define PDUR_UNLOCKOFEXCLUSIVEAREAROM                                                               STD_ON
#define PDUR_FINALMAGICNUMBER                                                                       STD_OFF  /**< Deactivateable: 'PduR_FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define PDUR_FMFIFOELEMENTRAM                                                                       STD_OFF  /**< Deactivateable: 'PduR_FmFifoElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_BMTXBUFFERROMIDXOFFMFIFOELEMENTRAM                                                     STD_OFF  /**< Deactivateable: 'PduR_FmFifoElementRam.BmTxBufferRomIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_RMDESTROMIDXOFFMFIFOELEMENTRAM                                                         STD_OFF  /**< Deactivateable: 'PduR_FmFifoElementRam.RmDestRomIdx' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_FMFIFORAM                                                                              STD_OFF  /**< Deactivateable: 'PduR_FmFifoRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_FILLLEVELOFFMFIFORAM                                                                   STD_OFF  /**< Deactivateable: 'PduR_FmFifoRam.FillLevel' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_FMFIFOELEMENTRAMREADIDXOFFMFIFORAM                                                     STD_OFF  /**< Deactivateable: 'PduR_FmFifoRam.FmFifoElementRamReadIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_FMFIFOELEMENTRAMWRITEIDXOFFMFIFORAM                                                    STD_OFF  /**< Deactivateable: 'PduR_FmFifoRam.FmFifoElementRamWriteIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_FMFIFOROM                                                                              STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_BMTXBUFFERINDROMENDIDXOFFMFIFOROM                                                      STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.BmTxBufferIndRomEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINDROMLENGTHOFFMFIFOROM                                                      STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.BmTxBufferIndRomLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_BMTXBUFFERINDROMSTARTIDXOFFMFIFOROM                                                    STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.BmTxBufferIndRomStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_FMFIFOELEMENTRAMENDIDXOFFMFIFOROM                                                      STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.FmFifoElementRamEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_FMFIFOELEMENTRAMLENGTHOFFMFIFOROM                                                      STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.FmFifoElementRamLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_FMFIFOELEMENTRAMSTARTIDXOFFMFIFOROM                                                    STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.FmFifoElementRamStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_LOCKROMIDXOFFMFIFOROM                                                                  STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.LockRomIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_LOCKROMUSEDOFFMFIFOROM                                                                 STD_OFF  /**< Deactivateable: 'PduR_FmFifoRom.LockRomUsed' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_GENERALPROPERTIESROM                                                                   STD_ON
#define PDUR_SPINLOCKRETRYCOUNTEROFGENERALPROPERTIESROM                                             STD_ON
#define PDUR_INITDATAHASHCODE                                                                       STD_OFF  /**< Deactivateable: 'PduR_InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define PDUR_INITIALIZEDRAM                                                                         STD_ON
#define PDUR_INTERFACEFIFOQUEUEARRAYRAM                                                             STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEELEMENTRAM                                                           STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_ACTUALLENGTHOFINTERFACEFIFOQUEUEELEMENTRAM                                             STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueElementRam.ActualLength' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEMETADATAARRAYRAM                                                     STD_OFF  /**< the array is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_INTERFACEFIFOQUEUERAM                                                                  STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_FIFOFULLOFINTERFACEFIFOQUEUERAM                                                        STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRam.FifoFull' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEELEMENTRAMREADIDXOFINTERFACEFIFOQUEUERAM                             STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRam.InterfaceFifoQueueElementRamReadIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_INTERFACEFIFOQUEUEELEMENTRAMWRITEIDXOFINTERFACEFIFOQUEUERAM                            STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRam.InterfaceFifoQueueElementRamWriteIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_INTERFACEFIFOQUEUEROM                                                                  STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_INTERFACEFIFOQUEUEARRAYRAMENDIDXOFINTERFACEFIFOQUEUEROM                                STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueArrayRamEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEARRAYRAMSTARTIDXOFINTERFACEFIFOQUEUEROM                              STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueArrayRamStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEELEMENTRAMENDIDXOFINTERFACEFIFOQUEUEROM                              STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueElementRamEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEELEMENTRAMSTARTIDXOFINTERFACEFIFOQUEUEROM                            STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueElementRamStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEMETADATAARRAYRAMENDIDXOFINTERFACEFIFOQUEUEROM                        STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueMetaDataArrayRamEndIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_INTERFACEFIFOQUEUEMETADATAARRAYRAMSTARTIDXOFINTERFACEFIFOQUEUEROM                      STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueMetaDataArrayRamStartIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_INTERFACEFIFOQUEUEMETADATAARRAYRAMUSEDOFINTERFACEFIFOQUEUEROM                          STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.InterfaceFifoQueueMetaDataArrayRamUsed' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_MAXMETADATALENGTHOFINTERFACEFIFOQUEUEROM                                               STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.MaxMetaDataLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_MAXPDULENGTHOFINTERFACEFIFOQUEUEROM                                                    STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.MaxPduLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMDESTROMIDXOFINTERFACEFIFOQUEUEROM                                                    STD_OFF  /**< Deactivateable: 'PduR_InterfaceFifoQueueRom.RmDestRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_LOCKROM                                                                                STD_ON
#define PDUR_EXCLUSIVEAREAROMIDXOFLOCKROM                                                           STD_ON
#define PDUR_EXCLUSIVEAREAROMUSEDOFLOCKROM                                                          STD_ON
#define PDUR_SPINLOCKRAMIDXOFLOCKROM                                                                STD_OFF  /**< Deactivateable: 'PduR_LockRom.SpinlockRamIdx' Reason: 'the optional indirection is deactivated because SpinlockRamUsedOfLockRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_SPINLOCKRAMPARTITIONIDXOFLOCKROM                                                       STD_OFF  /**< Deactivateable: 'PduR_LockRom.SpinlockRamPartitionIdx' Reason: 'the optional indirection is deactivated because SpinlockRamUsedOfLockRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_SPINLOCKRAMUSEDOFLOCKROM                                                               STD_OFF  /**< Deactivateable: 'PduR_LockRom.SpinlockRamUsed' Reason: 'the optional indirection is deactivated because SpinlockRamUsedOfLockRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_MCQBUFFERARRAYRAM                                                                      STD_OFF  /**< Deactivateable: 'PduR_McQBufferArrayRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERRAM                                                                           STD_OFF  /**< Deactivateable: 'PduR_McQBufferRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMPENDINGREADIDXOFMCQBUFFERRAM                                          STD_OFF  /**< Deactivateable: 'PduR_McQBufferRam.McQBufferArrayRamPendingReadIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMPENDINGWRITEIDXOFMCQBUFFERRAM                                         STD_OFF  /**< Deactivateable: 'PduR_McQBufferRam.McQBufferArrayRamPendingWriteIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMREADIDXOFMCQBUFFERRAM                                                 STD_OFF  /**< Deactivateable: 'PduR_McQBufferRam.McQBufferArrayRamReadIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMWRITEIDXOFMCQBUFFERRAM                                                STD_OFF  /**< Deactivateable: 'PduR_McQBufferRam.McQBufferArrayRamWriteIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERROM                                                                           STD_OFF  /**< Deactivateable: 'PduR_McQBufferRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMENDIDXOFMCQBUFFERROM                                                  STD_OFF  /**< Deactivateable: 'PduR_McQBufferRom.McQBufferArrayRamEndIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMLENGTHOFMCQBUFFERROM                                                  STD_OFF  /**< Deactivateable: 'PduR_McQBufferRom.McQBufferArrayRamLength' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERARRAYRAMSTARTIDXOFMCQBUFFERROM                                                STD_OFF  /**< Deactivateable: 'PduR_McQBufferRom.McQBufferArrayRamStartIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MMROM                                                                                  STD_ON
#define PDUR_CANCELRECEIVESUPPORTEDOFMMROM                                                          STD_ON
#define PDUR_CHANGEPARAMETERSUPPORTEDOFMMROM                                                        STD_ON
#define PDUR_IFCANCELTRANSMITSUPPORTEDOFMMROM                                                       STD_ON
#define PDUR_LOIFCANCELTRANSMITFCTPTROFMMROM                                                        STD_ON
#define PDUR_LOIFOFMMROM                                                                            STD_ON
#define PDUR_LOIFTRANSMITFCTPTROFMMROM                                                              STD_ON
#define PDUR_LOTPCANCELRECEIVEFCTPTROFMMROM                                                         STD_ON
#define PDUR_LOTPCANCELTRANSMITFCTPTROFMMROM                                                        STD_ON
#define PDUR_LOTPCHANGEPARAMETERFCTPTROFMMROM                                                       STD_ON
#define PDUR_LOTPOFMMROM                                                                            STD_ON
#define PDUR_LOTPTRANSMITFCTPTROFMMROM                                                              STD_ON
#define PDUR_TPCANCELTRANSMITSUPPORTEDOFMMROM                                                       STD_ON
#define PDUR_UPIFOFMMROM                                                                            STD_ON
#define PDUR_UPIFRXINDICATIONFCTPTROFMMROM                                                          STD_ON
#define PDUR_UPIFTRIGGERTRANSMITFCTPTROFMMROM                                                       STD_ON
#define PDUR_UPIFTXCONFIRMATIONFCTPTROFMMROM                                                        STD_ON
#define PDUR_UPTPCOPYRXDATAFCTPTROFMMROM                                                            STD_ON
#define PDUR_UPTPCOPYTXDATAFCTPTROFMMROM                                                            STD_ON
#define PDUR_UPTPOFMMROM                                                                            STD_ON
#define PDUR_UPTPSTARTOFRECEPTIONFCTPTROFMMROM                                                      STD_ON
#define PDUR_UPTPTPRXINDICATIONFCTPTROFMMROM                                                        STD_ON
#define PDUR_UPTPTPTXCONFIRMATIONFCTPTROFMMROM                                                      STD_ON
#define PDUR_PARTITIONIDENTIFIERS                                                                   STD_ON
#define PDUR_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                             STD_ON
#define PDUR_PARTITIONSNVOFPARTITIONIDENTIFIERS                                                     STD_ON
#define PDUR_RMBUFFEREDIFPROPERTIESRAM                                                              STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_IFSMSTATEOFRMBUFFEREDIFPROPERTIESRAM                                                   STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRam.IfSmState' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMBUFFEREDIFPROPERTIESROM                                                              STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_FMFIFOROMIDXOFRMBUFFEREDIFPROPERTIESROM                                                STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.FmFifoRomIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_FMFIFOROMUSEDOFRMBUFFEREDIFPROPERTIESROM                                               STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.FmFifoRomUsed' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_INTERFACEFIFOQUEUEROMIDXOFRMBUFFEREDIFPROPERTIESROM                                    STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.InterfaceFifoQueueRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_INTERFACEFIFOQUEUEROMUSEDOFRMBUFFEREDIFPROPERTIESROM                                   STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.InterfaceFifoQueueRomUsed' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_QUEUETYPEOFRMBUFFEREDIFPROPERTIESROM                                                   STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.QueueType' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_SINGLEBUFFERROMIDXOFRMBUFFEREDIFPROPERTIESROM                                          STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.SingleBufferRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERROMUSEDOFRMBUFFEREDIFPROPERTIESROM                                         STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.SingleBufferRomUsed' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMBUFFEREDTPPROPERTIESRAM                                                              STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_FMFIFOELEMENTRAMIDXOFRMBUFFEREDTPPROPERTIESRAM                                         STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRam.FmFifoElementRamIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_TPRXSMSTATEOFRMBUFFEREDTPPROPERTIESRAM                                                 STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRam.TpRxSmState' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMBUFFEREDTPPROPERTIESROM                                                              STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_FMFIFOROMIDXOFRMBUFFEREDTPPROPERTIESROM                                                STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRom.FmFifoRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_QUEUEDDESTCNTOFRMBUFFEREDTPPROPERTIESROM                                               STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRom.QueuedDestCnt' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_TPTHRESHOLDOFRMBUFFEREDTPPROPERTIESROM                                                 STD_OFF  /**< Deactivateable: 'PduR_RmBufferedTpPropertiesRom.TpThreshold' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMDESTROM                                                                              STD_ON
#define PDUR_BSWMPDURPRETRANSMITCALLBACKOFRMDESTROM                                                 STD_ON
#define PDUR_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                                   STD_ON
#define PDUR_QUEUEDOFRMDESTROM                                                                      STD_ON
#define PDUR_RMDESTRPGROMIDXOFRMDESTROM                                                             STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMDESTRPGROMPARTITIONIDXOFRMDESTROM                                                    STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMDESTRPGROMUSEDOFRMDESTROM                                                            STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMGDESTROMIDXOFRMDESTROM                                                               STD_ON
#define PDUR_RMSRCROMIDXOFRMDESTROM                                                                 STD_ON
#define PDUR_ROUTINGTYPEOFRMDESTROM                                                                 STD_ON
#define PDUR_RMDESTRPGRAM                                                                           STD_OFF  /**< the struct is deactivated because all elements should be deactivated in all variants. */
#define PDUR_ENABLEDCNTOFRMDESTRPGRAM                                                               STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMDESTRPGROM                                                                           STD_OFF  /**< the struct is deactivated because all elements are deactivated in all variants. */
#define PDUR_INITIALENABLEDCNTOFRMDESTRPGROM                                                        STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMDESTROMIDXOFRMDESTRPGROM                                                             STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMDESTROMUSEDOFRMDESTRPGROM                                                            STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMDESTRPGROMIND                                                                        STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMGDESTNTO1INFORAM                                                                     STD_OFF  /**< the struct is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMDESTROMIDXOFRMGDESTNTO1INFORAM                                                       STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_TRANSMISSIONACTIVEOFRMGDESTNTO1INFORAM                                                 STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMGDESTNTO1INFOROM                                                                     STD_OFF  /**< the struct is deactivated because all elements are deactivated in all variants. */
#define PDUR_EXPECTTXCONFIRMATIONOFRMGDESTNTO1INFOROM                                               STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMGDESTQUEUEDTPRAM                                                                     STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_BMTXBUFFERINSTANCEROMIDXOFRMGDESTQUEUEDTPRAM                                           STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRam.BmTxBufferInstanceRomIdx' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_INTRANSMISSIONCONTEXTOFRMGDESTQUEUEDTPRAM                                              STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRam.InTransmissionContext' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_TPTXINSTSMSTATEOFRMGDESTQUEUEDTPRAM                                                    STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRam.TpTxInstSmState' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMGDESTQUEUEDTPROM                                                                     STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_FMFIFOROMIDXOFRMGDESTQUEUEDTPROM                                                       STD_OFF  /**< Deactivateable: 'PduR_RmGDestQueuedTpRom.FmFifoRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_RMGDESTROM                                                                             STD_ON
#define PDUR_DESTAPPLICATIONMANAGERROMIDXOFRMGDESTROM                                               STD_ON
#define PDUR_DESTHNDOFRMGDESTROM                                                                    STD_ON
#define PDUR_DIRECTIONOFRMGDESTROM                                                                  STD_ON
#define PDUR_LOCKROMIDXOFRMGDESTROM                                                                 STD_ON
#define PDUR_METADATALENGTHOFRMGDESTROM                                                             STD_ON
#define PDUR_MMROMIDXOFRMGDESTROM                                                                   STD_ON
#define PDUR_PDULENGTHOFRMGDESTROM                                                                  STD_ON
#define PDUR_PDURDESTPDUPROCESSINGOFRMGDESTROM                                                      STD_ON
#define PDUR_RMBUFFEREDIFPROPERTIESROMIDXOFRMGDESTROM                                               STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmBufferedIfPropertiesRomIdx' Reason: 'the optional indirection is deactivated because RmBufferedIfPropertiesRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMBUFFEREDIFPROPERTIESROMPARTITIONIDXOFRMGDESTROM                                      STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmBufferedIfPropertiesRomPartitionIdx' Reason: 'the optional indirection is deactivated because RmBufferedIfPropertiesRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMBUFFEREDIFPROPERTIESROMUSEDOFRMGDESTROM                                              STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmBufferedIfPropertiesRomUsed' Reason: 'the optional indirection is deactivated because RmBufferedIfPropertiesRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMDESTROMIDXOFRMGDESTROM                                                               STD_ON
#define PDUR_RMGDESTNTO1INFOROMIDXOFRMGDESTROM                                                      STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMGDESTNTO1INFOROMPARTITIONIDXOFRMGDESTROM                                             STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMGDESTNTO1INFOROMUSEDOFRMGDESTROM                                                     STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMGDESTQUEUEDTPROMIDXOFRMGDESTROM                                                      STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmGDestQueuedTpRomIdx' Reason: 'the optional indirection is deactivated because RmGDestQueuedTpRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMGDESTQUEUEDTPROMPARTITIONIDXOFRMGDESTROM                                             STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmGDestQueuedTpRomPartitionIdx' Reason: 'the optional indirection is deactivated because RmGDestQueuedTpRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMGDESTQUEUEDTPROMUSEDOFRMGDESTROM                                                     STD_OFF  /**< Deactivateable: 'PduR_RmGDestRom.RmGDestQueuedTpRomUsed' Reason: 'the optional indirection is deactivated because RmGDestQueuedTpRomUsedOfRmGDestRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_TXIF2UPIDXOFRMGDESTROM                                                                 STD_ON
#define PDUR_RMSRCROM                                                                               STD_ON
#define PDUR_DESTAPPLICATIONMANAGERROMIDXOFRMSRCROM                                                 STD_ON
#define PDUR_DIRECTIONOFRMSRCROM                                                                    STD_ON
#define PDUR_IFOFRMSRCROM                                                                           STD_ON
#define PDUR_LOCKROMIDXOFRMSRCROM                                                                   STD_ON
#define PDUR_MMROMIDXOFRMSRCROM                                                                     STD_ON
#define PDUR_RMBUFFEREDTPPROPERTIESROMIDXOFRMSRCROM                                                 STD_OFF  /**< Deactivateable: 'PduR_RmSrcRom.RmBufferedTpPropertiesRomIdx' Reason: 'the optional indirection is deactivated because RmBufferedTpPropertiesRomUsedOfRmSrcRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMBUFFEREDTPPROPERTIESROMPARTITIONIDXOFRMSRCROM                                        STD_OFF  /**< Deactivateable: 'PduR_RmSrcRom.RmBufferedTpPropertiesRomPartitionIdx' Reason: 'the optional indirection is deactivated because RmBufferedTpPropertiesRomUsedOfRmSrcRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMBUFFEREDTPPROPERTIESROMUSEDOFRMSRCROM                                                STD_OFF  /**< Deactivateable: 'PduR_RmSrcRom.RmBufferedTpPropertiesRomUsed' Reason: 'the optional indirection is deactivated because RmBufferedTpPropertiesRomUsedOfRmSrcRom is always 'FALSE' and the target of the indirection is of the Configuration Class 'PRE_COMPILE'.' */
#define PDUR_RMDESTROMENDIDXOFRMSRCROM                                                              STD_ON
#define PDUR_RMDESTROMLENGTHOFRMSRCROM                                                              STD_ON
#define PDUR_RMDESTROMSTARTIDXOFRMSRCROM                                                            STD_ON
#define PDUR_SRCHNDOFRMSRCROM                                                                       STD_ON
#define PDUR_TPOFRMSRCROM                                                                           STD_ON
#define PDUR_TRIGGERTRANSMITSUPPORTEDOFRMSRCROM                                                     STD_ON
#define PDUR_TXCONFIRMATIONSUPPORTEDOFRMSRCROM                                                      STD_ON
#define PDUR_RPGEXTIDROM                                                                            STD_OFF  /**< the struct is deactivated because all elements are deactivated in all variants. */
#define PDUR_INVALIDHNDOFRPGEXTIDROM                                                                STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RPGROMIDXOFRPGEXTIDROM                                                                 STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RPGROMPARTITIONIDXOFRPGEXTIDROM                                                        STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RPGROMUSEDOFRPGEXTIDROM                                                                STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RPGRAM                                                                                 STD_OFF  /**< the struct is deactivated because all elements should be deactivated in all variants. */
#define PDUR_ENABLEDOFRPGRAM                                                                        STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RPGROM                                                                                 STD_OFF  /**< the struct is deactivated because all elements are deactivated in all variants. */
#define PDUR_ENABLEDATINITOFRPGROM                                                                  STD_OFF  /**< the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_RMDESTRPGROMINDENDIDXOFRPGROM                                                          STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMDESTRPGROMINDSTARTIDXOFRPGROM                                                        STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RMDESTRPGROMINDUSEDOFRPGROM                                                            STD_OFF  /**< All indirection targets are deactivated in all variants. */
#define PDUR_RXIF2DEST                                                                              [!"$g_SwRxIf2Dest"!]
#define PDUR_BSWMPDURRXINDICATIONCALLBACKOFRXIF2DEST                                                [!"$g_SwRxIf2Dest"!]
#define PDUR_INVALIDHNDOFRXIF2DEST                                                                  STD_OFF  /**< the value of PduR_InvalidHndOfRxIf2Dest is always 'false' due to this, the array is deactivated. */
#define PDUR_RMSRCROMIDXOFRXIF2DEST                                                                 [!"$g_SwRxIf2Dest"!]
#define PDUR_RXTP2DEST                                                                              [!"$g_SwRxTp2Dest"!]
#define PDUR_BSWMPDURTPRXINDICATIONCALLBACKOFRXTP2DEST                                              [!"$g_SwRxTp2Dest"!]
#define PDUR_BSWMPDURTPSTARTOFRECEPTIONCALLBACKOFRXTP2DEST                                          [!"$g_SwRxTp2Dest"!]
#define PDUR_INVALIDHNDOFRXTP2DEST                                                                  STD_OFF  /**< the value of PduR_InvalidHndOfRxTp2Dest is always 'false' due to this, the array is deactivated. */
#define PDUR_RMSRCROMIDXOFRXTP2DEST                                                                 [!"$g_SwRxTp2Dest"!]
#define PDUR_RXTP2SRC                                                                               [!"$g_SwRxTp2Src"!]
#define PDUR_INVALIDHNDOFRXTP2SRC                                                                   STD_OFF  /**< the value of PduR_InvalidHndOfRxTp2Src is always 'false' due to this, the array is deactivated. */
#define PDUR_RMDESTROMIDXOFRXTP2SRC                                                                 [!"$g_SwRxTp2Src"!]
#define PDUR_SINGLEBUFFERARRAYRAM                                                                   STD_OFF  /**< Deactivateable: 'PduR_SingleBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERINITVALUESROM                                                              STD_OFF  /**< Deactivateable: 'PduR_SingleBufferInitValuesRom' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERMETADATAARRAYRAM                                                           STD_OFF  /**< the array is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE */
#define PDUR_SINGLEBUFFERRAM                                                                        STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.' */
#define PDUR_ACTUALLENGTHOFSINGLEBUFFERRAM                                                          STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRam.ActualLength' Reason: 'the structure element is deactivated because the size is 0 in all variants and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERROM                                                                        STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_RMDESTROMIDXOFSINGLEBUFFERROM                                                          STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.RmDestRomIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERARRAYRAMENDIDXOFSINGLEBUFFERROM                                            STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferArrayRamEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERARRAYRAMLENGTHOFSINGLEBUFFERROM                                            STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferArrayRamLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERARRAYRAMSTARTIDXOFSINGLEBUFFERROM                                          STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferArrayRamStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERINITVALUESROMENDIDXOFSINGLEBUFFERROM                                       STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferInitValuesRomEndIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERINITVALUESROMLENGTHOFSINGLEBUFFERROM                                       STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferInitValuesRomLength' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERINITVALUESROMSTARTIDXOFSINGLEBUFFERROM                                     STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferInitValuesRomStartIdx' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE' */
#define PDUR_SINGLEBUFFERMETADATAARRAYRAMENDIDXOFSINGLEBUFFERROM                                    STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferMetaDataArrayRamEndIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_SINGLEBUFFERMETADATAARRAYRAMLENGTHOFSINGLEBUFFERROM                                    STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferMetaDataArrayRamLength' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_SINGLEBUFFERMETADATAARRAYRAMSTARTIDXOFSINGLEBUFFERROM                                  STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferMetaDataArrayRamStartIdx' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_SINGLEBUFFERMETADATAARRAYRAMUSEDOFSINGLEBUFFERROM                                      STD_OFF  /**< Deactivateable: 'PduR_SingleBufferRom.SingleBufferMetaDataArrayRamUsed' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_SIZEOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                                          STD_ON
#define PDUR_SIZEOFBMTXBUFFERARRAYRAM                                                               STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferArrayRam' Reason: 'Deactivateable: 'BmTxBufferArrayRam' Reason: 'Deactivateable: 'PduR_BmTxBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFBMTXBUFFERINDROM                                                                 STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferIndRom' Reason: 'Deactivateable: 'BmTxBufferIndRom' Reason: 'Deactivateable: 'PduR_BmTxBufferIndRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFBMTXBUFFERINSTANCERAM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferInstanceRam' Reason: 'Deactivateable: 'BmTxBufferInstanceRam' Reason: 'Deactivateable: 'PduR_BmTxBufferInstanceRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFBMTXBUFFERINSTANCEROM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferInstanceRom' Reason: 'Deactivateable: 'BmTxBufferInstanceRom' Reason: 'Deactivateable: 'PduR_BmTxBufferInstanceRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFBMTXBUFFERMETADATAARRAYRAM                                                       STD_ON
#define PDUR_SIZEOFBMTXBUFFERRAM                                                                    STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferRam' Reason: 'Deactivateable: 'BmTxBufferRam' Reason: 'Deactivateable: 'PduR_BmTxBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFBMTXBUFFERROM                                                                    STD_OFF  /**< Deactivateable: 'PduR_SizeOfBmTxBufferRom' Reason: 'Deactivateable: 'BmTxBufferRom' Reason: 'Deactivateable: 'PduR_BmTxBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHEARRAYRAM                                                       STD_OFF  /**< Deactivateable: 'PduR_SizeOfDeferredEventCacheArrayRam' Reason: 'Deactivateable: 'DeferredEventCacheArrayRam' Reason: 'Deactivateable: 'PduR_DeferredEventCacheArrayRam' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHERAM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfDeferredEventCacheRam' Reason: 'Deactivateable: 'DeferredEventCacheRam' Reason: 'Deactivateable: 'PduR_DeferredEventCacheRam' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHEROM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfDeferredEventCacheRom' Reason: 'Deactivateable: 'DeferredEventCacheRom' Reason: 'Deactivateable: 'PduR_DeferredEventCacheRom' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDESTAPPLICATIONMANAGERROM                                                        STD_ON
#define PDUR_SIZEOFEXCLUSIVEAREAROM                                                                 STD_ON
#define PDUR_SIZEOFFMFIFOELEMENTRAM                                                                 STD_OFF  /**< Deactivateable: 'PduR_SizeOfFmFifoElementRam' Reason: 'Deactivateable: 'FmFifoElementRam' Reason: 'Deactivateable: 'PduR_FmFifoElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFFMFIFORAM                                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfFmFifoRam' Reason: 'Deactivateable: 'FmFifoRam' Reason: 'Deactivateable: 'PduR_FmFifoRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFFMFIFOROM                                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfFmFifoRom' Reason: 'Deactivateable: 'FmFifoRom' Reason: 'Deactivateable: 'PduR_FmFifoRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFGENERALPROPERTIESROM                                                             STD_ON
#define PDUR_SIZEOFINITIALIZEDRAM                                                                   STD_ON
#define PDUR_SIZEOFINTERFACEFIFOQUEUEARRAYRAM                                                       STD_OFF  /**< Deactivateable: 'PduR_SizeOfInterfaceFifoQueueArrayRam' Reason: 'Deactivateable: 'InterfaceFifoQueueArrayRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEELEMENTRAM                                                     STD_OFF  /**< Deactivateable: 'PduR_SizeOfInterfaceFifoQueueElementRam' Reason: 'Deactivateable: 'InterfaceFifoQueueElementRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEMETADATAARRAYRAM                                               STD_ON
#define PDUR_SIZEOFINTERFACEFIFOQUEUERAM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfInterfaceFifoQueueRam' Reason: 'Deactivateable: 'InterfaceFifoQueueRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEROM                                                            STD_OFF  /**< Deactivateable: 'PduR_SizeOfInterfaceFifoQueueRom' Reason: 'Deactivateable: 'InterfaceFifoQueueRom' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFLOCKROM                                                                          STD_ON
#define PDUR_SIZEOFMCQBUFFERARRAYRAM                                                                STD_OFF  /**< Deactivateable: 'PduR_SizeOfMcQBufferArrayRam' Reason: 'Deactivateable: 'McQBufferArrayRam' Reason: 'Deactivateable: 'PduR_McQBufferArrayRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMCQBUFFERRAM                                                                     STD_OFF  /**< Deactivateable: 'PduR_SizeOfMcQBufferRam' Reason: 'Deactivateable: 'McQBufferRam' Reason: 'Deactivateable: 'PduR_McQBufferRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMCQBUFFERROM                                                                     STD_OFF  /**< Deactivateable: 'PduR_SizeOfMcQBufferRom' Reason: 'Deactivateable: 'McQBufferRom' Reason: 'Deactivateable: 'PduR_McQBufferRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMMROM                                                                            STD_ON
#define PDUR_SIZEOFPARTITIONIDENTIFIERS                                                             STD_ON
#define PDUR_SIZEOFRMBUFFEREDIFPROPERTIESRAM                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmBufferedIfPropertiesRam' Reason: 'Deactivateable: 'RmBufferedIfPropertiesRam' Reason: 'Deactivateable: 'PduR_RmBufferedIfPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMBUFFEREDIFPROPERTIESROM                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmBufferedIfPropertiesRom' Reason: 'Deactivateable: 'RmBufferedIfPropertiesRom' Reason: 'Deactivateable: 'PduR_RmBufferedIfPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMBUFFEREDTPPROPERTIESRAM                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmBufferedTpPropertiesRam' Reason: 'Deactivateable: 'RmBufferedTpPropertiesRam' Reason: 'Deactivateable: 'PduR_RmBufferedTpPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMBUFFEREDTPPROPERTIESROM                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmBufferedTpPropertiesRom' Reason: 'Deactivateable: 'RmBufferedTpPropertiesRom' Reason: 'Deactivateable: 'PduR_RmBufferedTpPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMDESTROM                                                                        STD_ON
#define PDUR_SIZEOFRMDESTRPGRAM                                                                     STD_ON
#define PDUR_SIZEOFRMDESTRPGROM                                                                     STD_ON
#define PDUR_SIZEOFRMDESTRPGROMIND                                                                  STD_ON
#define PDUR_SIZEOFRMGDESTNTO1INFORAM                                                               STD_ON
#define PDUR_SIZEOFRMGDESTNTO1INFOROM                                                               STD_ON
#define PDUR_SIZEOFRMGDESTQUEUEDTPRAM                                                               STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmGDestQueuedTpRam' Reason: 'Deactivateable: 'RmGDestQueuedTpRam' Reason: 'Deactivateable: 'PduR_RmGDestQueuedTpRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMGDESTQUEUEDTPROM                                                               STD_OFF  /**< Deactivateable: 'PduR_SizeOfRmGDestQueuedTpRom' Reason: 'Deactivateable: 'RmGDestQueuedTpRom' Reason: 'Deactivateable: 'PduR_RmGDestQueuedTpRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMGDESTROM                                                                       STD_ON
#define PDUR_SIZEOFRMSRCROM                                                                         STD_ON
#define PDUR_SIZEOFRPGEXTIDROM                                                                      STD_ON
#define PDUR_SIZEOFRPGRAM                                                                           STD_ON
#define PDUR_SIZEOFRPGROM                                                                           STD_ON
#define PDUR_SIZEOFRXIF2DEST                                                                        STD_ON
#define PDUR_SIZEOFRXTP2DEST                                                                        STD_ON
#define PDUR_SIZEOFRXTP2SRC                                                                         STD_ON
#define PDUR_SIZEOFSINGLEBUFFERARRAYRAM                                                             STD_OFF  /**< Deactivateable: 'PduR_SizeOfSingleBufferArrayRam' Reason: 'Deactivateable: 'SingleBufferArrayRam' Reason: 'Deactivateable: 'PduR_SingleBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFSINGLEBUFFERINITVALUESROM                                                        STD_OFF  /**< Deactivateable: 'PduR_SizeOfSingleBufferInitValuesRom' Reason: 'Deactivateable: 'SingleBufferInitValuesRom' Reason: 'Deactivateable: 'PduR_SingleBufferInitValuesRom' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFSINGLEBUFFERMETADATAARRAYRAM                                                     STD_ON
#define PDUR_SIZEOFSINGLEBUFFERRAM                                                                  STD_OFF  /**< Deactivateable: 'PduR_SizeOfSingleBufferRam' Reason: 'Deactivateable: 'SingleBufferRam' Reason: 'Deactivateable: 'PduR_SingleBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFSINGLEBUFFERROM                                                                  STD_OFF  /**< Deactivateable: 'PduR_SizeOfSingleBufferRom' Reason: 'Deactivateable: 'SingleBufferRom' Reason: 'Deactivateable: 'PduR_SingleBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFSPINLOCKCOUNTERRAM                                                               STD_OFF  /**< Deactivateable: 'PduR_SizeOfSpinlockCounterRam' Reason: 'Deactivateable: 'SpinlockCounterRam' Reason: 'Deactivateable: 'PduR_SpinlockCounterRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSPINLOCKRAM                                                                      STD_OFF  /**< Deactivateable: 'PduR_SizeOfSpinlockRam' Reason: 'Deactivateable: 'SpinlockRam' Reason: 'Deactivateable: 'PduR_SpinlockRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSPINLOCKROM                                                                      STD_OFF  /**< Deactivateable: 'PduR_SizeOfSpinlockRom' Reason: 'Deactivateable: 'SpinlockRom' Reason: 'Deactivateable: 'PduR_SpinlockRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSRCAPPLICATIONROM                                                                STD_ON
#define PDUR_SIZEOFTX2LO                                                                            STD_ON
#define PDUR_SIZEOFTXIF2UP                                                                          STD_ON
#define PDUR_SIZEOFTXTP2SRC                                                                         STD_ON
#define PDUR_SPINLOCKCOUNTERRAM                                                                     STD_OFF  /**< Deactivateable: 'PduR_SpinlockCounterRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SPINLOCKRAM                                                                            STD_OFF  /**< Deactivateable: 'PduR_SpinlockRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_LOCKVARIABLEOFSPINLOCKRAM                                                              STD_OFF  /**< Deactivateable: 'PduR_SpinlockRam.LockVariable' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SPINLOCKROM                                                                            STD_OFF  /**< Deactivateable: 'PduR_SpinlockRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SPINLOCKCOUNTERRAMENDIDXOFSPINLOCKROM                                                  STD_OFF  /**< Deactivateable: 'PduR_SpinlockRom.SpinlockCounterRamEndIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SPINLOCKCOUNTERRAMLENGTHOFSPINLOCKROM                                                  STD_OFF  /**< Deactivateable: 'PduR_SpinlockRom.SpinlockCounterRamLength' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SPINLOCKCOUNTERRAMSTARTIDXOFSPINLOCKROM                                                STD_OFF  /**< Deactivateable: 'PduR_SpinlockRom.SpinlockCounterRamStartIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_SRCAPPLICATIONROM                                                                      STD_ON
#define PDUR_DEFERREDEVENTCACHEROMIDXOFSRCAPPLICATIONROM                                            STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.DeferredEventCacheRomIdx' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DEFERREDEVENTCACHEROMPARTITIONIDXOFSRCAPPLICATIONROM                                   STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.DeferredEventCacheRomPartitionIdx' Reason: 'All indirection targets are deactivated in all variants.' */
#define PDUR_DEFERREDEVENTCACHEROMUSEDOFSRCAPPLICATIONROM                                           STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.DeferredEventCacheRomUsed' Reason: 'No Deferred Event Cache is configured' */
#define PDUR_DESTAPPLICATIONMANAGERROMDESTINATIONIDXOFSRCAPPLICATIONROM                             STD_ON
#define PDUR_DESTAPPLICATIONMANAGERROMSOURCEIDXOFSRCAPPLICATIONROM                                  STD_ON
#define PDUR_MCQBUFFERROMIDXOFSRCAPPLICATIONROM                                                     STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.McQBufferRomIdx' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_MCQBUFFERROMPARTITIONIDXOFSRCAPPLICATIONROM                                            STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.McQBufferRomPartitionIdx' Reason: 'All indirection targets are deactivated in all variants.' */
#define PDUR_MCQBUFFERROMUSEDOFSRCAPPLICATIONROM                                                    STD_OFF  /**< Deactivateable: 'PduR_SrcApplicationRom.McQBufferRomUsed' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'' */
#define PDUR_TX2LO                                                                                  [!"$g_SwTx2Lo"!]
#define PDUR_BSWMPDURTRANSMITCALLBACKOFTX2LO                                                        [!"$g_SwTx2Lo"!]
#define PDUR_CANCELTRANSMITUSEDOFTX2LO                                                              [!"$g_SwTx2Lo"!]
#define PDUR_INVALIDHNDOFTX2LO                                                                      STD_OFF  /**< the value of PduR_InvalidHndOfTx2Lo is always 'false' due to this, the array is deactivated. */
#define PDUR_RMSRCROMIDXOFTX2LO                                                                     [!"$g_SwTx2Lo"!]
#define PDUR_TXIF2UP                                                                                [!"$g_SwTxIf2Up"!]
#define PDUR_BSWMPDURTXCONFIRMATIONCALLBACKOFTXIF2UP                                                [!"$g_SwTxIf2Up"!]
#define PDUR_INVALIDHNDOFTXIF2UP                                                                    STD_OFF  /**< the value of PduR_InvalidHndOfTxIf2Up is always 'false' due to this, the array is deactivated. */
#define PDUR_RMGDESTROMIDXOFTXIF2UP                                                                 [!"$g_SwTxIf2Up"!]
#define PDUR_TXCONFIRMATIONUSEDOFTXIF2UP                                                            [!"$g_SwTxIf2Up"!]
#define PDUR_TXTP2SRC                                                                               [!"$g_SwTxTp2Src"!]
#define PDUR_BSWMPDURTPTXCONFIRMATIONCALLBACKOFTXTP2SRC                                             [!"$g_SwTxTp2Src"!]
#define PDUR_INVALIDHNDOFTXTP2SRC                                                                   STD_OFF  /**< the value of PduR_InvalidHndOfTxTp2Src is always 'false' due to this, the array is deactivated. */
#define PDUR_RMGDESTROMIDXOFTXTP2SRC                                                                [!"$g_SwTxTp2Src"!]
#define PDUR_PCCONFIG                                                                               STD_ON
#define PDUR_FINALMAGICNUMBEROFPCCONFIG                                                             STD_OFF  /**< Deactivateable: 'PduR_PCConfig.FinalMagicNumber' Reason: 'the module configuration does not support flashing of data.' */
#define PDUR_INITDATAHASHCODEOFPCCONFIG                                                             STD_OFF  /**< Deactivateable: 'PduR_PCConfig.InitDataHashCode' Reason: 'the module configuration does not support flashing of data.' */
#define PDUR_PCPARTITIONCONFIGOFPCCONFIG                                                            STD_ON
#define PDUR_PARTITIONIDENTIFIERSOFPCCONFIG                                                         STD_ON
#define PDUR_SIZEOFPARTITIONIDENTIFIERSOFPCCONFIG                                                   STD_ON
#define PDUR_PCPARTITIONCONFIG                                                                      STD_ON
#define PDUR_APPLICATIONID2DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                             STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_BMTXBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                          STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_CONFIGIDOFPCPARTITIONCONFIG                                                            STD_ON
#define PDUR_DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                                           STD_ON
#define PDUR_EXCLUSIVEAREAROMOFPCPARTITIONCONFIG                                                    STD_ON
#define PDUR_GENERALPROPERTIESROMOFPCPARTITIONCONFIG                                                STD_ON
#define PDUR_INITIALIZEDRAMOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_INTERFACEFIFOQUEUEMETADATAARRAYRAMOFPCPARTITIONCONFIG                                  STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_LOCKROMOFPCPARTITIONCONFIG                                                             STD_ON
#define PDUR_MMROMOFPCPARTITIONCONFIG                                                               STD_ON
#define PDUR_RMDESTROMOFPCPARTITIONCONFIG                                                           STD_ON
#define PDUR_RMDESTRPGRAMOFPCPARTITIONCONFIG                                                        STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMDESTRPGROMINDOFPCPARTITIONCONFIG                                                     STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMDESTRPGROMOFPCPARTITIONCONFIG                                                        STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMGDESTNTO1INFORAMOFPCPARTITIONCONFIG                                                  STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMGDESTNTO1INFOROMOFPCPARTITIONCONFIG                                                  STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RMGDESTROMOFPCPARTITIONCONFIG                                                          STD_ON
#define PDUR_RMSRCROMOFPCPARTITIONCONFIG                                                            STD_ON
#define PDUR_RPGEXTIDROMOFPCPARTITIONCONFIG                                                         STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RPGRAMOFPCPARTITIONCONFIG                                                              STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RPGROMOFPCPARTITIONCONFIG                                                              STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_RXIF2DESTOFPCPARTITIONCONFIG                                                           [!"$g_SwRxIf2Dest"!]
#define PDUR_RXTP2DESTOFPCPARTITIONCONFIG                                                           [!"$g_SwRxTp2Dest"!]
#define PDUR_RXTP2SRCOFPCPARTITIONCONFIG                                                            [!"$g_SwRxTp2Src"!]
#define PDUR_SINGLEBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                        STD_OFF  /**< the array is deactivated because all elements should be deactivated in all variants. */
#define PDUR_SIZEOFAPPLICATIONID2DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                       STD_ON
#define PDUR_SIZEOFBMTXBUFFERARRAYRAMOFPCPARTITIONCONFIG                                            STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferArrayRam' Reason: 'Deactivateable: 'BmTxBufferArrayRam' Reason: 'Deactivateable: 'PduR_BmTxBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFBMTXBUFFERINDROMOFPCPARTITIONCONFIG                                              STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferIndRom' Reason: 'Deactivateable: 'BmTxBufferIndRom' Reason: 'Deactivateable: 'PduR_BmTxBufferIndRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFBMTXBUFFERINSTANCERAMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferInstanceRam' Reason: 'Deactivateable: 'BmTxBufferInstanceRam' Reason: 'Deactivateable: 'PduR_BmTxBufferInstanceRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFBMTXBUFFERINSTANCEROMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferInstanceRom' Reason: 'Deactivateable: 'BmTxBufferInstanceRom' Reason: 'Deactivateable: 'PduR_BmTxBufferInstanceRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFBMTXBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                    STD_ON
#define PDUR_SIZEOFBMTXBUFFERRAMOFPCPARTITIONCONFIG                                                 STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferRam' Reason: 'Deactivateable: 'BmTxBufferRam' Reason: 'Deactivateable: 'PduR_BmTxBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFBMTXBUFFERROMOFPCPARTITIONCONFIG                                                 STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfBmTxBufferRom' Reason: 'Deactivateable: 'BmTxBufferRom' Reason: 'Deactivateable: 'PduR_BmTxBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHEARRAYRAMOFPCPARTITIONCONFIG                                    STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfDeferredEventCacheArrayRam' Reason: 'Deactivateable: 'DeferredEventCacheArrayRam' Reason: 'Deactivateable: 'PduR_DeferredEventCacheArrayRam' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHERAMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfDeferredEventCacheRam' Reason: 'Deactivateable: 'DeferredEventCacheRam' Reason: 'Deactivateable: 'PduR_DeferredEventCacheRam' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDEFERREDEVENTCACHEROMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfDeferredEventCacheRom' Reason: 'Deactivateable: 'DeferredEventCacheRom' Reason: 'Deactivateable: 'PduR_DeferredEventCacheRom' Reason: 'No Deferred Event Cache is configured''' */
#define PDUR_SIZEOFDESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                                     STD_ON
#define PDUR_SIZEOFEXCLUSIVEAREAROMOFPCPARTITIONCONFIG                                              STD_ON
#define PDUR_SIZEOFFMFIFOELEMENTRAMOFPCPARTITIONCONFIG                                              STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfFmFifoElementRam' Reason: 'Deactivateable: 'FmFifoElementRam' Reason: 'Deactivateable: 'PduR_FmFifoElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFFMFIFORAMOFPCPARTITIONCONFIG                                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfFmFifoRam' Reason: 'Deactivateable: 'FmFifoRam' Reason: 'Deactivateable: 'PduR_FmFifoRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFFMFIFOROMOFPCPARTITIONCONFIG                                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfFmFifoRom' Reason: 'Deactivateable: 'FmFifoRom' Reason: 'Deactivateable: 'PduR_FmFifoRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFGENERALPROPERTIESROMOFPCPARTITIONCONFIG                                          STD_ON
#define PDUR_SIZEOFINITIALIZEDRAMOFPCPARTITIONCONFIG                                                STD_ON
#define PDUR_SIZEOFINTERFACEFIFOQUEUEARRAYRAMOFPCPARTITIONCONFIG                                    STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfInterfaceFifoQueueArrayRam' Reason: 'Deactivateable: 'InterfaceFifoQueueArrayRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEELEMENTRAMOFPCPARTITIONCONFIG                                  STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfInterfaceFifoQueueElementRam' Reason: 'Deactivateable: 'InterfaceFifoQueueElementRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueElementRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEMETADATAARRAYRAMOFPCPARTITIONCONFIG                            STD_ON
#define PDUR_SIZEOFINTERFACEFIFOQUEUERAMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfInterfaceFifoQueueRam' Reason: 'Deactivateable: 'InterfaceFifoQueueRam' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFINTERFACEFIFOQUEUEROMOFPCPARTITIONCONFIG                                         STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfInterfaceFifoQueueRom' Reason: 'Deactivateable: 'InterfaceFifoQueueRom' Reason: 'Deactivateable: 'PduR_InterfaceFifoQueueRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFLOCKROMOFPCPARTITIONCONFIG                                                       STD_ON
#define PDUR_SIZEOFMCQBUFFERARRAYRAMOFPCPARTITIONCONFIG                                             STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfMcQBufferArrayRam' Reason: 'Deactivateable: 'McQBufferArrayRam' Reason: 'Deactivateable: 'PduR_McQBufferArrayRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMCQBUFFERRAMOFPCPARTITIONCONFIG                                                  STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfMcQBufferRam' Reason: 'Deactivateable: 'McQBufferRam' Reason: 'Deactivateable: 'PduR_McQBufferRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMCQBUFFERROMOFPCPARTITIONCONFIG                                                  STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfMcQBufferRom' Reason: 'Deactivateable: 'McQBufferRom' Reason: 'Deactivateable: 'PduR_McQBufferRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFMMROMOFPCPARTITIONCONFIG                                                         STD_ON
#define PDUR_SIZEOFRMBUFFEREDIFPROPERTIESRAMOFPCPARTITIONCONFIG                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmBufferedIfPropertiesRam' Reason: 'Deactivateable: 'RmBufferedIfPropertiesRam' Reason: 'Deactivateable: 'PduR_RmBufferedIfPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMBUFFEREDIFPROPERTIESROMOFPCPARTITIONCONFIG                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmBufferedIfPropertiesRom' Reason: 'Deactivateable: 'RmBufferedIfPropertiesRom' Reason: 'Deactivateable: 'PduR_RmBufferedIfPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMBUFFEREDTPPROPERTIESRAMOFPCPARTITIONCONFIG                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmBufferedTpPropertiesRam' Reason: 'Deactivateable: 'RmBufferedTpPropertiesRam' Reason: 'Deactivateable: 'PduR_RmBufferedTpPropertiesRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMBUFFEREDTPPROPERTIESROMOFPCPARTITIONCONFIG                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmBufferedTpPropertiesRom' Reason: 'Deactivateable: 'RmBufferedTpPropertiesRom' Reason: 'Deactivateable: 'PduR_RmBufferedTpPropertiesRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMDESTROMOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_SIZEOFRMDESTRPGRAMOFPCPARTITIONCONFIG                                                  STD_ON
#define PDUR_SIZEOFRMDESTRPGROMINDOFPCPARTITIONCONFIG                                               STD_ON
#define PDUR_SIZEOFRMDESTRPGROMOFPCPARTITIONCONFIG                                                  STD_ON
#define PDUR_SIZEOFRMGDESTNTO1INFORAMOFPCPARTITIONCONFIG                                            STD_ON
#define PDUR_SIZEOFRMGDESTNTO1INFOROMOFPCPARTITIONCONFIG                                            STD_ON
#define PDUR_SIZEOFRMGDESTQUEUEDTPRAMOFPCPARTITIONCONFIG                                            STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmGDestQueuedTpRam' Reason: 'Deactivateable: 'RmGDestQueuedTpRam' Reason: 'Deactivateable: 'PduR_RmGDestQueuedTpRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFRMGDESTQUEUEDTPROMOFPCPARTITIONCONFIG                                            STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfRmGDestQueuedTpRom' Reason: 'Deactivateable: 'RmGDestQueuedTpRom' Reason: 'Deactivateable: 'PduR_RmGDestQueuedTpRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFRMGDESTROMOFPCPARTITIONCONFIG                                                    STD_ON
#define PDUR_SIZEOFRMSRCROMOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_SIZEOFRPGEXTIDROMOFPCPARTITIONCONFIG                                                   STD_ON
#define PDUR_SIZEOFRPGRAMOFPCPARTITIONCONFIG                                                        STD_ON
#define PDUR_SIZEOFRPGROMOFPCPARTITIONCONFIG                                                        STD_ON
#define PDUR_SIZEOFRXIF2DESTOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_SIZEOFRXTP2DESTOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_SIZEOFRXTP2SRCOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_SIZEOFSINGLEBUFFERARRAYRAMOFPCPARTITIONCONFIG                                          STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSingleBufferArrayRam' Reason: 'Deactivateable: 'SingleBufferArrayRam' Reason: 'Deactivateable: 'PduR_SingleBufferArrayRam' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFSINGLEBUFFERINITVALUESROMOFPCPARTITIONCONFIG                                     STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSingleBufferInitValuesRom' Reason: 'Deactivateable: 'SingleBufferInitValuesRom' Reason: 'Deactivateable: 'PduR_SingleBufferInitValuesRom' Reason: 'the array is deactivated because the size is 0 and the piece of data is in the configuration class: PRE_COMPILE''' */
#define PDUR_SIZEOFSINGLEBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                  STD_ON
#define PDUR_SIZEOFSINGLEBUFFERRAMOFPCPARTITIONCONFIG                                               STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSingleBufferRam' Reason: 'Deactivateable: 'SingleBufferRam' Reason: 'Deactivateable: 'PduR_SingleBufferRam' Reason: 'the struct is deactivated because all elements are deactivated in all variants.''' */
#define PDUR_SIZEOFSINGLEBUFFERROMOFPCPARTITIONCONFIG                                               STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSingleBufferRom' Reason: 'Deactivateable: 'SingleBufferRom' Reason: 'Deactivateable: 'PduR_SingleBufferRom' Reason: 'the struct is deactivated because all elements are deactivated.''' */
#define PDUR_SIZEOFSPINLOCKCOUNTERRAMOFPCPARTITIONCONFIG                                            STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSpinlockCounterRam' Reason: 'Deactivateable: 'SpinlockCounterRam' Reason: 'Deactivateable: 'PduR_SpinlockCounterRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSPINLOCKRAMOFPCPARTITIONCONFIG                                                   STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSpinlockRam' Reason: 'Deactivateable: 'SpinlockRam' Reason: 'Deactivateable: 'PduR_SpinlockRam' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSPINLOCKROMOFPCPARTITIONCONFIG                                                   STD_OFF  /**< Deactivateable: 'PduR_PCPartitionConfig.SizeOfSpinlockRom' Reason: 'Deactivateable: 'SpinlockRom' Reason: 'Deactivateable: 'PduR_SpinlockRom' Reason: '/ActiveEcuC/PduR/PduRGeneral[0:PduRSupportMulticore] is configured to 'false'''' */
#define PDUR_SIZEOFSRCAPPLICATIONROMOFPCPARTITIONCONFIG                                             STD_ON
#define PDUR_SIZEOFTX2LOOFPCPARTITIONCONFIG                                                         STD_ON
#define PDUR_SIZEOFTXIF2UPOFPCPARTITIONCONFIG                                                       STD_ON
#define PDUR_SIZEOFTXTP2SRCOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_SRCAPPLICATIONROMOFPCPARTITIONCONFIG                                                   STD_ON
#define PDUR_TX2LOOFPCPARTITIONCONFIG                                                               [!"$g_SwTx2Lo"!]
#define PDUR_TXIF2UPOFPCPARTITIONCONFIG                                                             [!"$g_SwTxIf2Up"!]
#define PDUR_TXTP2SRCOFPCPARTITIONCONFIG                                                            [!"$g_SwTxTp2Src"!]
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCMinNumericValueDefines  PduR Min Numeric Value Defines (PRE_COMPILE)
  \brief  These defines are used to implement against the minimum value in numerical based data.
  \{
*/ 
#define PDUR_MIN_BMTXBUFFERMETADATAARRAYRAM                                                         0u
#define PDUR_MIN_INTERFACEFIFOQUEUEMETADATAARRAYRAM                                                 0u
#define PDUR_MIN_ENABLEDCNTOFRMDESTRPGRAM                                                           0u
#define PDUR_MIN_RMDESTROMIDXOFRMGDESTNTO1INFORAM                                                   0u
#define PDUR_MIN_SINGLEBUFFERMETADATAARRAYRAM                                                       0u
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCMaxNumericValueDefines  PduR Max Numeric Value Defines (PRE_COMPILE)
  \brief  These defines are used to implement against the maximum value in numerical based data.
  \{
*/ 
#define PDUR_MAX_BMTXBUFFERMETADATAARRAYRAM                                                         255u
#define PDUR_MAX_INTERFACEFIFOQUEUEMETADATAARRAYRAM                                                 255u
#define PDUR_MAX_ENABLEDCNTOFRMDESTRPGRAM                                                           65535u
#define PDUR_MAX_RMDESTROMIDXOFRMGDESTNTO1INFORAM                                                   255u
#define PDUR_MAX_SINGLEBUFFERMETADATAARRAYRAM                                                       255u
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCNoReferenceDefines  PduR No Reference Defines (PRE_COMPILE)
  \brief  These defines are used to indicate unused indexes in data relations.
  \{
*/ 
#define PDUR_NO_DESTAPPLICATIONMANAGERROMIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM               255u
#define PDUR_NO_INITIALIZEDPARTITIONIDXOFDESTAPPLICATIONMANAGERROM                                  255u
#define PDUR_NO_RMGDESTROMENDIDXOFDESTAPPLICATIONMANAGERROM                                         255u
#define PDUR_NO_RMGDESTROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                                       255u
#define PDUR_NO_EXCLUSIVEAREAROMIDXOFLOCKROM                                                        255u
#define PDUR_NO_RMDESTRPGROMIDXOFRMDESTROM                                                          255u
#define PDUR_NO_RMDESTRPGROMPARTITIONIDXOFRMDESTROM                                                 255u
#define PDUR_NO_INITIALENABLEDCNTOFRMDESTRPGROM                                                     255u
#define PDUR_NO_RMDESTROMIDXOFRMDESTRPGROM                                                          255u
#define PDUR_NO_RMDESTROMIDXOFRMGDESTNTO1INFORAM                                                    255u
#define PDUR_NO_DESTHNDOFRMGDESTROM                                                                 255u
#define PDUR_NO_RMGDESTNTO1INFOROMIDXOFRMGDESTROM                                                   255u
#define PDUR_NO_RMGDESTNTO1INFOROMPARTITIONIDXOFRMGDESTROM                                          255u
#define PDUR_NO_RPGROMIDXOFRPGEXTIDROM                                                              255u
#define PDUR_NO_RPGROMPARTITIONIDXOFRPGEXTIDROM                                                     255u
#define PDUR_NO_RMDESTRPGROMINDENDIDXOFRPGROM                                                       255u
#define PDUR_NO_RMDESTRPGROMINDSTARTIDXOFRPGROM                                                     255u
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCEnumExistsDefines  PduR Enum Exists Defines (PRE_COMPILE)
  \brief  These defines can be used to deactivate enumeration based code sequences if the enumeration value does not exist in the configuration data.
  \{
*/ 
#define PDUR_EXISTS_SINGLE_BUFFER_QUEUETYPEOFRMBUFFEREDIFPROPERTIESROM                              STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.QueueType' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_EXISTS_FIFO_QUEUETYPEOFRMBUFFEREDIFPROPERTIESROM                                       STD_OFF  /**< Deactivateable: 'PduR_RmBufferedIfPropertiesRom.QueueType' Reason: 'the struct is deactivated because all elements are deactivated.' */
#define PDUR_EXISTS_SHORTEN_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                    [!"$g_StratShorten"!]
#define PDUR_EXISTS_DISCARD_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                    [!"$g_StratDiscard"!]
#define PDUR_EXISTS_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                     [!"$g_StratIgnore"!]
#define PDUR_EXISTS_UNUSED_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                     [!"$g_StratUnused"!]
#define PDUR_EXISTS_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM                                 STD_ON
#define PDUR_EXISTS_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM                                 STD_ON
#define PDUR_EXISTS_IF_UNBUFFERED_UL_API_FWD_ROUTINGTYPEOFRMDESTROM                                 STD_OFF
#define PDUR_EXISTS_IF_NOBUFFER_GATEWAY_ROUTINGTYPEOFRMDESTROM                                      STD_OFF
#define PDUR_EXISTS_IF_BUFFERED_ROUTINGTYPEOFRMDESTROM                                              STD_OFF
#define PDUR_EXISTS_TP_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM                                 STD_ON
#define PDUR_EXISTS_TP_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM                                 STD_ON
#define PDUR_EXISTS_TP_BUFFERED_ROUTINGTYPEOFRMDESTROM                                              STD_OFF
#define PDUR_EXISTS_RX_DIRECTIONOFRMGDESTROM                                                        STD_ON
#define PDUR_EXISTS_TX_DIRECTIONOFRMGDESTROM                                                        STD_ON
#define PDUR_EXISTS_DEFERRED_PDURDESTPDUPROCESSINGOFRMGDESTROM                                      STD_OFF
#define PDUR_EXISTS_IMMEDIATE_PDURDESTPDUPROCESSINGOFRMGDESTROM                                     STD_ON
#define PDUR_EXISTS_RX_DIRECTIONOFRMSRCROM                                                          STD_ON
#define PDUR_EXISTS_TX_DIRECTIONOFRMSRCROM                                                          STD_ON
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCEnumDefines  PduR Enum Defines (PRE_COMPILE)
  \brief  These defines are the enumeration values of enumeration based CONST and VAR data.
  \{
*/ 
#define PDUR_SINGLE_BUFFER_QUEUETYPEOFRMBUFFEREDIFPROPERTIESROM                                     0x00u
#define PDUR_FIFO_QUEUETYPEOFRMBUFFEREDIFPROPERTIESROM                                              0x01u
#define PDUR_SHORTEN_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                           0x00u
#define PDUR_DISCARD_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                           0x01u
#define PDUR_IGNORE_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                            0x02u
#define PDUR_UNUSED_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                            0x03u
#define PDUR_IF_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM                                        0x00u
#define PDUR_IF_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM                                        0x01u
#define PDUR_TP_UNBUFFERED_RX_API_FWD_ROUTINGTYPEOFRMDESTROM                                        0x05u
#define PDUR_TP_UNBUFFERED_TX_API_FWD_ROUTINGTYPEOFRMDESTROM                                        0x06u
#define PDUR_RX_DIRECTIONOFRMGDESTROM                                                               0x00u
#define PDUR_TX_DIRECTIONOFRMGDESTROM                                                               0x01u
#define PDUR_DEFERRED_PDURDESTPDUPROCESSINGOFRMGDESTROM                                             0x00u
#define PDUR_IMMEDIATE_PDURDESTPDUPROCESSINGOFRMGDESTROM                                            0x01u
#define PDUR_RX_DIRECTIONOFRMSRCROM                                                                 0x00u
#define PDUR_TX_DIRECTIONOFRMSRCROM                                                                 0x01u
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCIsReducedToDefineDefines  PduR Is Reduced To Define Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define is STD_ON else STD_OFF.
  \{
*/ 
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM            STD_OFF
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMUSEDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM           STD_OFF
#define PDUR_ISDEF_INVALIDHNDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                              STD_OFF
#define PDUR_ISDEF_PARTITIONCONFIGIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                      STD_OFF
#define PDUR_ISDEF_INITIALIZEDIDXOFDESTAPPLICATIONMANAGERROM                                        STD_ON
#define PDUR_ISDEF_INITIALIZEDPARTITIONIDXOFDESTAPPLICATIONMANAGERROM                               STD_ON
#define PDUR_ISDEF_RMGDESTROMENDIDXOFDESTAPPLICATIONMANAGERROM                                      STD_ON
#define PDUR_ISDEF_RMGDESTROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                                    STD_ON
#define PDUR_ISDEF_RMGDESTROMUSEDOFDESTAPPLICATIONMANAGERROM                                        STD_ON
#define PDUR_ISDEF_SRCAPPLICATIONROMENDIDXOFDESTAPPLICATIONMANAGERROM                               STD_ON
#define PDUR_ISDEF_SRCAPPLICATIONROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                             STD_ON
#define PDUR_ISDEF_LOCKOFEXCLUSIVEAREAROM                                                           STD_OFF
#define PDUR_ISDEF_UNLOCKOFEXCLUSIVEAREAROM                                                         STD_OFF
#define PDUR_ISDEF_SPINLOCKRETRYCOUNTEROFGENERALPROPERTIESROM                                       STD_ON
#define PDUR_ISDEF_EXCLUSIVEAREAROMIDXOFLOCKROM                                                     STD_ON
#define PDUR_ISDEF_EXCLUSIVEAREAROMUSEDOFLOCKROM                                                    STD_ON
#define PDUR_ISDEF_CANCELRECEIVESUPPORTEDOFMMROM                                                    STD_ON
#define PDUR_ISDEF_CHANGEPARAMETERSUPPORTEDOFMMROM                                                  STD_ON
#define PDUR_ISDEF_IFCANCELTRANSMITSUPPORTEDOFMMROM                                                 STD_ON
#define PDUR_ISDEF_LOIFCANCELTRANSMITFCTPTROFMMROM                                                  STD_OFF
#define PDUR_ISDEF_LOIFOFMMROM                                                                      STD_OFF
#define PDUR_ISDEF_LOIFTRANSMITFCTPTROFMMROM                                                        STD_OFF
#define PDUR_ISDEF_LOTPCANCELRECEIVEFCTPTROFMMROM                                                   STD_OFF
#define PDUR_ISDEF_LOTPCANCELTRANSMITFCTPTROFMMROM                                                  STD_OFF
#define PDUR_ISDEF_LOTPCHANGEPARAMETERFCTPTROFMMROM                                                 STD_OFF
#define PDUR_ISDEF_LOTPOFMMROM                                                                      STD_OFF
#define PDUR_ISDEF_LOTPTRANSMITFCTPTROFMMROM                                                        STD_OFF
#define PDUR_ISDEF_TPCANCELTRANSMITSUPPORTEDOFMMROM                                                 STD_ON
#define PDUR_ISDEF_UPIFOFMMROM                                                                      STD_OFF
#define PDUR_ISDEF_UPIFRXINDICATIONFCTPTROFMMROM                                                    STD_OFF
#define PDUR_ISDEF_UPIFTRIGGERTRANSMITFCTPTROFMMROM                                                 STD_OFF
#define PDUR_ISDEF_UPIFTXCONFIRMATIONFCTPTROFMMROM                                                  STD_OFF
#define PDUR_ISDEF_UPTPCOPYRXDATAFCTPTROFMMROM                                                      STD_OFF
#define PDUR_ISDEF_UPTPCOPYTXDATAFCTPTROFMMROM                                                      STD_OFF
#define PDUR_ISDEF_UPTPOFMMROM                                                                      STD_OFF
#define PDUR_ISDEF_UPTPSTARTOFRECEPTIONFCTPTROFMMROM                                                STD_OFF
#define PDUR_ISDEF_UPTPTPRXINDICATIONFCTPTROFMMROM                                                  STD_OFF
#define PDUR_ISDEF_UPTPTPTXCONFIRMATIONFCTPTROFMMROM                                                STD_OFF
#define PDUR_ISDEF_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                       STD_OFF
#define PDUR_ISDEF_PARTITIONSNVOFPARTITIONIDENTIFIERS                                               STD_OFF
#define PDUR_ISDEF_BSWMPDURPRETRANSMITCALLBACKOFRMDESTROM                                           STD_ON
#define PDUR_ISDEF_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                             STD_OFF
#define PDUR_ISDEF_QUEUEDOFRMDESTROM                                                                STD_ON
#define PDUR_ISDEF_RMDESTRPGROMIDXOFRMDESTROM                                                       STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMPARTITIONIDXOFRMDESTROM                                              STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMUSEDOFRMDESTROM                                                      STD_OFF
#define PDUR_ISDEF_RMGDESTROMIDXOFRMDESTROM                                                         STD_OFF
#define PDUR_ISDEF_RMSRCROMIDXOFRMDESTROM                                                           STD_OFF
#define PDUR_ISDEF_ROUTINGTYPEOFRMDESTROM                                                           STD_OFF
#define PDUR_ISDEF_INITIALENABLEDCNTOFRMDESTRPGROM                                                  STD_OFF
#define PDUR_ISDEF_RMDESTROMIDXOFRMDESTRPGROM                                                       STD_OFF
#define PDUR_ISDEF_RMDESTROMUSEDOFRMDESTRPGROM                                                      STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMIND                                                                  STD_OFF
#define PDUR_ISDEF_EXPECTTXCONFIRMATIONOFRMGDESTNTO1INFOROM                                         STD_OFF
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMIDXOFRMGDESTROM                                         STD_ON
#define PDUR_ISDEF_DESTHNDOFRMGDESTROM                                                              STD_OFF
#define PDUR_ISDEF_DIRECTIONOFRMGDESTROM                                                            STD_OFF
#define PDUR_ISDEF_LOCKROMIDXOFRMGDESTROM                                                           STD_ON
#define PDUR_ISDEF_METADATALENGTHOFRMGDESTROM                                                       STD_ON
#define PDUR_ISDEF_MMROMIDXOFRMGDESTROM                                                             STD_OFF
#define PDUR_ISDEF_PDULENGTHOFRMGDESTROM                                                            STD_OFF
#define PDUR_ISDEF_PDURDESTPDUPROCESSINGOFRMGDESTROM                                                STD_ON
#define PDUR_ISDEF_RMDESTROMIDXOFRMGDESTROM                                                         STD_OFF
#define PDUR_ISDEF_RMGDESTNTO1INFOROMIDXOFRMGDESTROM                                                STD_OFF
#define PDUR_ISDEF_RMGDESTNTO1INFOROMPARTITIONIDXOFRMGDESTROM                                       STD_OFF
#define PDUR_ISDEF_RMGDESTNTO1INFOROMUSEDOFRMGDESTROM                                               STD_OFF
#define PDUR_ISDEF_TXIF2UPIDXOFRMGDESTROM                                                           STD_OFF
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMIDXOFRMSRCROM                                           STD_ON
#define PDUR_ISDEF_DIRECTIONOFRMSRCROM                                                              STD_OFF
#define PDUR_ISDEF_IFOFRMSRCROM                                                                     STD_OFF
#define PDUR_ISDEF_LOCKROMIDXOFRMSRCROM                                                             STD_ON
#define PDUR_ISDEF_MMROMIDXOFRMSRCROM                                                               STD_OFF
#define PDUR_ISDEF_RMDESTROMENDIDXOFRMSRCROM                                                        STD_OFF
#define PDUR_ISDEF_RMDESTROMLENGTHOFRMSRCROM                                                        STD_ON
#define PDUR_ISDEF_RMDESTROMSTARTIDXOFRMSRCROM                                                      STD_OFF
#define PDUR_ISDEF_SRCHNDOFRMSRCROM                                                                 STD_OFF
#define PDUR_ISDEF_TPOFRMSRCROM                                                                     STD_OFF
#define PDUR_ISDEF_TRIGGERTRANSMITSUPPORTEDOFRMSRCROM                                               [!"$g_RmSrcTrigIsDef"!]
#define PDUR_ISDEF_TXCONFIRMATIONSUPPORTEDOFRMSRCROM                                                [!"$g_RmSrcConfIsDef"!]
#define PDUR_ISDEF_INVALIDHNDOFRPGEXTIDROM                                                          STD_OFF
#define PDUR_ISDEF_RPGROMIDXOFRPGEXTIDROM                                                           STD_OFF
#define PDUR_ISDEF_RPGROMPARTITIONIDXOFRPGEXTIDROM                                                  STD_OFF
#define PDUR_ISDEF_RPGROMUSEDOFRPGEXTIDROM                                                          STD_OFF
#define PDUR_ISDEF_ENABLEDATINITOFRPGROM                                                            STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMINDENDIDXOFRPGROM                                                    STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMINDSTARTIDXOFRPGROM                                                  STD_OFF
#define PDUR_ISDEF_RMDESTRPGROMINDUSEDOFRPGROM                                                      STD_OFF
#define PDUR_ISDEF_BSWMPDURRXINDICATIONCALLBACKOFRXIF2DEST                                          STD_ON
#define PDUR_ISDEF_INVALIDHNDOFRXIF2DEST                                                            STD_OFF
#define PDUR_ISDEF_RMSRCROMIDXOFRXIF2DEST                                                           STD_OFF
#define PDUR_ISDEF_BSWMPDURTPRXINDICATIONCALLBACKOFRXTP2DEST                                        STD_ON
#define PDUR_ISDEF_BSWMPDURTPSTARTOFRECEPTIONCALLBACKOFRXTP2DEST                                    STD_ON
#define PDUR_ISDEF_INVALIDHNDOFRXTP2DEST                                                            STD_OFF
#define PDUR_ISDEF_RMSRCROMIDXOFRXTP2DEST                                                           STD_OFF
#define PDUR_ISDEF_INVALIDHNDOFRXTP2SRC                                                             STD_OFF
#define PDUR_ISDEF_RMDESTROMIDXOFRXTP2SRC                                                           STD_OFF
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMDESTINATIONIDXOFSRCAPPLICATIONROM                       STD_ON
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMSOURCEIDXOFSRCAPPLICATIONROM                            STD_ON
#define PDUR_ISDEF_BSWMPDURTRANSMITCALLBACKOFTX2LO                                                  STD_ON
#define PDUR_ISDEF_CANCELTRANSMITUSEDOFTX2LO                                                        STD_ON
#define PDUR_ISDEF_INVALIDHNDOFTX2LO                                                                STD_OFF
#define PDUR_ISDEF_RMSRCROMIDXOFTX2LO                                                               STD_OFF
#define PDUR_ISDEF_BSWMPDURTXCONFIRMATIONCALLBACKOFTXIF2UP                                          STD_ON
#define PDUR_ISDEF_INVALIDHNDOFTXIF2UP                                                              STD_OFF
#define PDUR_ISDEF_RMGDESTROMIDXOFTXIF2UP                                                           [!"$g_TxIf2UpIsDef"!]
#define PDUR_ISDEF_TXCONFIRMATIONUSEDOFTXIF2UP                                                      [!"$g_TxIfConfIsDef"!]
#define PDUR_ISDEF_BSWMPDURTPTXCONFIRMATIONCALLBACKOFTXTP2SRC                                       STD_ON
#define PDUR_ISDEF_INVALIDHNDOFTXTP2SRC                                                             STD_OFF
#define PDUR_ISDEF_RMGDESTROMIDXOFTXTP2SRC                                                          [!"$g_TxTp2SrcIsDef"!]
#define PDUR_ISDEF_PCPARTITIONCONFIGOFPCCONFIG                                                      STD_ON
#define PDUR_ISDEF_PARTITIONIDENTIFIERSOFPCCONFIG                                                   STD_ON
#define PDUR_ISDEF_APPLICATIONID2DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                       STD_ON
#define PDUR_ISDEF_BMTXBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                    STD_ON
#define PDUR_ISDEF_DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                                     STD_ON
#define PDUR_ISDEF_EXCLUSIVEAREAROMOFPCPARTITIONCONFIG                                              STD_ON
#define PDUR_ISDEF_GENERALPROPERTIESROMOFPCPARTITIONCONFIG                                          STD_ON
#define PDUR_ISDEF_INITIALIZEDRAMOFPCPARTITIONCONFIG                                                STD_ON
#define PDUR_ISDEF_INTERFACEFIFOQUEUEMETADATAARRAYRAMOFPCPARTITIONCONFIG                            STD_ON
#define PDUR_ISDEF_LOCKROMOFPCPARTITIONCONFIG                                                       STD_ON
#define PDUR_ISDEF_MMROMOFPCPARTITIONCONFIG                                                         STD_ON
#define PDUR_ISDEF_RMDESTROMOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_ISDEF_RMDESTRPGRAMOFPCPARTITIONCONFIG                                                  STD_ON
#define PDUR_ISDEF_RMDESTRPGROMINDOFPCPARTITIONCONFIG                                               STD_ON
#define PDUR_ISDEF_RMDESTRPGROMOFPCPARTITIONCONFIG                                                  STD_ON
#define PDUR_ISDEF_RMGDESTNTO1INFORAMOFPCPARTITIONCONFIG                                            STD_ON
#define PDUR_ISDEF_RMGDESTNTO1INFOROMOFPCPARTITIONCONFIG                                            STD_ON
#define PDUR_ISDEF_RMGDESTROMOFPCPARTITIONCONFIG                                                    STD_ON
#define PDUR_ISDEF_RMSRCROMOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_ISDEF_RPGEXTIDROMOFPCPARTITIONCONFIG                                                   STD_ON
#define PDUR_ISDEF_RPGRAMOFPCPARTITIONCONFIG                                                        STD_ON
#define PDUR_ISDEF_RPGROMOFPCPARTITIONCONFIG                                                        STD_ON
#define PDUR_ISDEF_RXIF2DESTOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_ISDEF_RXTP2DESTOFPCPARTITIONCONFIG                                                     STD_ON
#define PDUR_ISDEF_RXTP2SRCOFPCPARTITIONCONFIG                                                      STD_ON
#define PDUR_ISDEF_SINGLEBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                  STD_ON
#define PDUR_ISDEF_SRCAPPLICATIONROMOFPCPARTITIONCONFIG                                             STD_ON
#define PDUR_ISDEF_TX2LOOFPCPARTITIONCONFIG                                                         STD_ON
#define PDUR_ISDEF_TXIF2UPOFPCPARTITIONCONFIG                                                       STD_ON
#define PDUR_ISDEF_TXTP2SRCOFPCPARTITIONCONFIG                                                      STD_ON
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCEqualsAlwaysToDefines  PduR Equals Always To Defines (PRE_COMPILE)
  \brief  If all values in a CONST array or an element in a CONST array of structs are equal, the define contains the always equals value.
  \{
*/ 
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM              
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMUSEDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM             
#define PDUR_EQ2_INVALIDHNDOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                                
#define PDUR_EQ2_PARTITIONCONFIGIDXOFAPPLICATIONID2DESTAPPLICATIONMANAGERROM                        
#define PDUR_EQ2_INITIALIZEDIDXOFDESTAPPLICATIONMANAGERROM                                          0u
#define PDUR_EQ2_INITIALIZEDPARTITIONIDXOFDESTAPPLICATIONMANAGERROM                                 0u
#define PDUR_EQ2_RMGDESTROMENDIDXOFDESTAPPLICATIONMANAGERROM                                        [!"$g_RmGDestCount"!]u
#define PDUR_EQ2_RMGDESTROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                                      0u
#define PDUR_EQ2_RMGDESTROMUSEDOFDESTAPPLICATIONMANAGERROM                                          TRUE
#define PDUR_EQ2_SRCAPPLICATIONROMENDIDXOFDESTAPPLICATIONMANAGERROM                                 1u
#define PDUR_EQ2_SRCAPPLICATIONROMSTARTIDXOFDESTAPPLICATIONMANAGERROM                               0u
#define PDUR_EQ2_LOCKOFEXCLUSIVEAREAROM                                                             
#define PDUR_EQ2_UNLOCKOFEXCLUSIVEAREAROM                                                           
#define PDUR_EQ2_SPINLOCKRETRYCOUNTEROFGENERALPROPERTIESROM                                         [!"$g_SpinlockRetry"!]u
#define PDUR_EQ2_EXCLUSIVEAREAROMIDXOFLOCKROM                                                       0u
#define PDUR_EQ2_EXCLUSIVEAREAROMUSEDOFLOCKROM                                                      TRUE
#define PDUR_EQ2_CANCELRECEIVESUPPORTEDOFMMROM                                                      FALSE
#define PDUR_EQ2_CHANGEPARAMETERSUPPORTEDOFMMROM                                                    FALSE
#define PDUR_EQ2_IFCANCELTRANSMITSUPPORTEDOFMMROM                                                   FALSE
#define PDUR_EQ2_LOIFCANCELTRANSMITFCTPTROFMMROM                                                    
#define PDUR_EQ2_LOIFOFMMROM                                                                        
#define PDUR_EQ2_LOIFTRANSMITFCTPTROFMMROM                                                          
#define PDUR_EQ2_LOTPCANCELRECEIVEFCTPTROFMMROM                                                     
#define PDUR_EQ2_LOTPCANCELTRANSMITFCTPTROFMMROM                                                    
#define PDUR_EQ2_LOTPCHANGEPARAMETERFCTPTROFMMROM                                                   
#define PDUR_EQ2_LOTPOFMMROM                                                                        
#define PDUR_EQ2_LOTPTRANSMITFCTPTROFMMROM                                                          
#define PDUR_EQ2_TPCANCELTRANSMITSUPPORTEDOFMMROM                                                   FALSE
#define PDUR_EQ2_UPIFOFMMROM                                                                        
#define PDUR_EQ2_UPIFRXINDICATIONFCTPTROFMMROM                                                      
#define PDUR_EQ2_UPIFTRIGGERTRANSMITFCTPTROFMMROM                                                   
#define PDUR_EQ2_UPIFTXCONFIRMATIONFCTPTROFMMROM                                                    
#define PDUR_EQ2_UPTPCOPYRXDATAFCTPTROFMMROM                                                        
#define PDUR_EQ2_UPTPCOPYTXDATAFCTPTROFMMROM                                                        
#define PDUR_EQ2_UPTPOFMMROM                                                                        
#define PDUR_EQ2_UPTPSTARTOFRECEPTIONFCTPTROFMMROM                                                  
#define PDUR_EQ2_UPTPTPRXINDICATIONFCTPTROFMMROM                                                    
#define PDUR_EQ2_UPTPTPTXCONFIRMATIONFCTPTROFMMROM                                                  
#define PDUR_EQ2_PCPARTITIONCONFIGIDXOFPARTITIONIDENTIFIERS                                         
#define PDUR_EQ2_PARTITIONSNVOFPARTITIONIDENTIFIERS                                                 
#define PDUR_EQ2_BSWMPDURPRETRANSMITCALLBACKOFRMDESTROM                                             FALSE
#define PDUR_EQ2_PDULENGTHHANDLINGSTRATEGYOFRMDESTROM                                               
#define PDUR_EQ2_QUEUEDOFRMDESTROM                                                                  FALSE
#define PDUR_EQ2_RMDESTRPGROMIDXOFRMDESTROM                                                         
#define PDUR_EQ2_RMDESTRPGROMPARTITIONIDXOFRMDESTROM                                                
#define PDUR_EQ2_RMDESTRPGROMUSEDOFRMDESTROM                                                        
#define PDUR_EQ2_RMGDESTROMIDXOFRMDESTROM                                                           
#define PDUR_EQ2_RMSRCROMIDXOFRMDESTROM                                                             
#define PDUR_EQ2_ROUTINGTYPEOFRMDESTROM                                                             
#define PDUR_EQ2_INITIALENABLEDCNTOFRMDESTRPGROM                                                    
#define PDUR_EQ2_RMDESTROMIDXOFRMDESTRPGROM                                                         
#define PDUR_EQ2_RMDESTROMUSEDOFRMDESTRPGROM                                                        
#define PDUR_EQ2_RMDESTRPGROMIND                                                                    
#define PDUR_EQ2_EXPECTTXCONFIRMATIONOFRMGDESTNTO1INFOROM                                           
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMIDXOFRMGDESTROM                                           0u
#define PDUR_EQ2_DESTHNDOFRMGDESTROM                                                                
#define PDUR_EQ2_DIRECTIONOFRMGDESTROM                                                              
#define PDUR_EQ2_LOCKROMIDXOFRMGDESTROM                                                             0u
#define PDUR_EQ2_METADATALENGTHOFRMGDESTROM                                                         0u
#define PDUR_EQ2_MMROMIDXOFRMGDESTROM                                                               
#define PDUR_EQ2_PDULENGTHOFRMGDESTROM                                                              
#define PDUR_EQ2_PDURDESTPDUPROCESSINGOFRMGDESTROM                                                  PDUR_IMMEDIATE_PDURDESTPDUPROCESSINGOFRMGDESTROM
#define PDUR_EQ2_RMDESTROMIDXOFRMGDESTROM                                                           
#define PDUR_EQ2_RMGDESTNTO1INFOROMIDXOFRMGDESTROM                                                  
#define PDUR_EQ2_RMGDESTNTO1INFOROMPARTITIONIDXOFRMGDESTROM                                         
#define PDUR_EQ2_RMGDESTNTO1INFOROMUSEDOFRMGDESTROM                                                 
#define PDUR_EQ2_TXIF2UPIDXOFRMGDESTROM                                                             
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMIDXOFRMSRCROM                                             0u
#define PDUR_EQ2_DIRECTIONOFRMSRCROM                                                                
#define PDUR_EQ2_IFOFRMSRCROM                                                                       
#define PDUR_EQ2_LOCKROMIDXOFRMSRCROM                                                               0u
#define PDUR_EQ2_MMROMIDXOFRMSRCROM                                                                 
#define PDUR_EQ2_RMDESTROMENDIDXOFRMSRCROM                                                          
#define PDUR_EQ2_RMDESTROMLENGTHOFRMSRCROM                                                          1u
#define PDUR_EQ2_RMDESTROMSTARTIDXOFRMSRCROM                                                        
#define PDUR_EQ2_SRCHNDOFRMSRCROM                                                                   
#define PDUR_EQ2_TPOFRMSRCROM                                                                       
#define PDUR_EQ2_TRIGGERTRANSMITSUPPORTEDOFRMSRCROM                                                 [!"$g_RmSrcTrigEq2"!]
#define PDUR_EQ2_TXCONFIRMATIONSUPPORTEDOFRMSRCROM                                                  [!"$g_RmSrcConfEq2"!]
#define PDUR_EQ2_INVALIDHNDOFRPGEXTIDROM                                                            
#define PDUR_EQ2_RPGROMIDXOFRPGEXTIDROM                                                             
#define PDUR_EQ2_RPGROMPARTITIONIDXOFRPGEXTIDROM                                                    
#define PDUR_EQ2_RPGROMUSEDOFRPGEXTIDROM                                                            
#define PDUR_EQ2_ENABLEDATINITOFRPGROM                                                              
#define PDUR_EQ2_RMDESTRPGROMINDENDIDXOFRPGROM                                                      
#define PDUR_EQ2_RMDESTRPGROMINDSTARTIDXOFRPGROM                                                    
#define PDUR_EQ2_RMDESTRPGROMINDUSEDOFRPGROM                                                        
#define PDUR_EQ2_BSWMPDURRXINDICATIONCALLBACKOFRXIF2DEST                                            FALSE
#define PDUR_EQ2_INVALIDHNDOFRXIF2DEST                                                              
#define PDUR_EQ2_RMSRCROMIDXOFRXIF2DEST                                                             
#define PDUR_EQ2_BSWMPDURTPRXINDICATIONCALLBACKOFRXTP2DEST                                          FALSE
#define PDUR_EQ2_BSWMPDURTPSTARTOFRECEPTIONCALLBACKOFRXTP2DEST                                      FALSE
#define PDUR_EQ2_INVALIDHNDOFRXTP2DEST                                                              
#define PDUR_EQ2_RMSRCROMIDXOFRXTP2DEST                                                             
#define PDUR_EQ2_INVALIDHNDOFRXTP2SRC                                                               
#define PDUR_EQ2_RMDESTROMIDXOFRXTP2SRC                                                             
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMDESTINATIONIDXOFSRCAPPLICATIONROM                         0u
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMSOURCEIDXOFSRCAPPLICATIONROM                              0u
#define PDUR_EQ2_BSWMPDURTRANSMITCALLBACKOFTX2LO                                                    FALSE
#define PDUR_EQ2_CANCELTRANSMITUSEDOFTX2LO                                                          FALSE
#define PDUR_EQ2_INVALIDHNDOFTX2LO                                                                  
#define PDUR_EQ2_RMSRCROMIDXOFTX2LO                                                                 
#define PDUR_EQ2_BSWMPDURTXCONFIRMATIONCALLBACKOFTXIF2UP                                            FALSE
#define PDUR_EQ2_INVALIDHNDOFTXIF2UP                                                                
#define PDUR_EQ2_RMGDESTROMIDXOFTXIF2UP                                                             [!"$g_TxIf2UpEq2"!]
#define PDUR_EQ2_TXCONFIRMATIONUSEDOFTXIF2UP                                                        [!"$g_TxIfConfEq2"!]
#define PDUR_EQ2_BSWMPDURTPTXCONFIRMATIONCALLBACKOFTXTP2SRC                                         FALSE
#define PDUR_EQ2_INVALIDHNDOFTXTP2SRC                                                               
#define PDUR_EQ2_RMGDESTROMIDXOFTXTP2SRC                                                            [!"$g_TxTp2SrcEq2"!]
#define PDUR_EQ2_PCPARTITIONCONFIGOFPCCONFIG                                                        PduR_PCPartitionConfig
#define PDUR_EQ2_PARTITIONIDENTIFIERSOFPCCONFIG                                                     PduR_PartitionIdentifiers
#define PDUR_EQ2_APPLICATIONID2DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                         PduR_ApplicationId2DestApplicationManagerRom
#define PDUR_EQ2_BMTXBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                      PduR_BmTxBufferMetaDataArrayRam
#define PDUR_EQ2_DESTAPPLICATIONMANAGERROMOFPCPARTITIONCONFIG                                       PduR_DestApplicationManagerRom
#define PDUR_EQ2_EXCLUSIVEAREAROMOFPCPARTITIONCONFIG                                                PduR_ExclusiveAreaRom
#define PDUR_EQ2_GENERALPROPERTIESROMOFPCPARTITIONCONFIG                                            PduR_GeneralPropertiesRom
#define PDUR_EQ2_INITIALIZEDRAMOFPCPARTITIONCONFIG                                                  PduR_InitializedRam
#define PDUR_EQ2_INTERFACEFIFOQUEUEMETADATAARRAYRAMOFPCPARTITIONCONFIG                              PduR_InterfaceFifoQueueMetaDataArrayRam
#define PDUR_EQ2_LOCKROMOFPCPARTITIONCONFIG                                                         PduR_LockRom
#define PDUR_EQ2_MMROMOFPCPARTITIONCONFIG                                                           PduR_MmRom
#define PDUR_EQ2_RMDESTROMOFPCPARTITIONCONFIG                                                       PduR_RmDestRom
#define PDUR_EQ2_RMDESTRPGRAMOFPCPARTITIONCONFIG                                                    PduR_RmDestRpgRam
#define PDUR_EQ2_RMDESTRPGROMINDOFPCPARTITIONCONFIG                                                 PduR_RmDestRpgRomInd
#define PDUR_EQ2_RMDESTRPGROMOFPCPARTITIONCONFIG                                                    PduR_RmDestRpgRom
#define PDUR_EQ2_RMGDESTNTO1INFORAMOFPCPARTITIONCONFIG                                              PduR_RmGDestNto1InfoRam
#define PDUR_EQ2_RMGDESTNTO1INFOROMOFPCPARTITIONCONFIG                                              PduR_RmGDestNto1InfoRom
#define PDUR_EQ2_RMGDESTROMOFPCPARTITIONCONFIG                                                      PduR_RmGDestRom
#define PDUR_EQ2_RMSRCROMOFPCPARTITIONCONFIG                                                        PduR_RmSrcRom
#define PDUR_EQ2_RPGEXTIDROMOFPCPARTITIONCONFIG                                                     PduR_RpgExtIdRom
#define PDUR_EQ2_RPGRAMOFPCPARTITIONCONFIG                                                          PduR_RpgRam
#define PDUR_EQ2_RPGROMOFPCPARTITIONCONFIG                                                          PduR_RpgRom
#define PDUR_EQ2_RXIF2DESTOFPCPARTITIONCONFIG                                                       PduR_RxIf2Dest
#define PDUR_EQ2_RXTP2DESTOFPCPARTITIONCONFIG                                                       PduR_RxTp2Dest
#define PDUR_EQ2_RXTP2SRCOFPCPARTITIONCONFIG                                                        PduR_RxTp2Src
#define PDUR_EQ2_SINGLEBUFFERMETADATAARRAYRAMOFPCPARTITIONCONFIG                                    PduR_SingleBufferMetaDataArrayRam
#define PDUR_EQ2_SRCAPPLICATIONROMOFPCPARTITIONCONFIG                                               PduR_SrcApplicationRom
#define PDUR_EQ2_TX2LOOFPCPARTITIONCONFIG                                                           PduR_Tx2Lo
#define PDUR_EQ2_TXIF2UPOFPCPARTITIONCONFIG                                                         PduR_TxIf2Up
#define PDUR_EQ2_TXTP2SRCOFPCPARTITIONCONFIG                                                        PduR_TxTp2Src
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCSymbolicNonDereferenciateablePointers  PduR Symbolic Non Dereferenciateable Pointers (PRE_COMPILE)
  \brief  Symbolic non dereferenciateable pointers to be used if all values are optimized to a defined and to return a correct value for has macros in variants.
  \{
*/ 
#define PduR_ApplicationId2DestApplicationManagerRom                                                ((PduR_ApplicationId2DestApplicationManagerRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_BmTxBufferMetaDataArrayRam                                                             ((PduR_BmTxBufferMetaDataArrayRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_DestApplicationManagerRom                                                              ((PduR_DestApplicationManagerRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_GeneralPropertiesRom                                                                   ((PduR_GeneralPropertiesRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_InterfaceFifoQueueMetaDataArrayRam                                                     ((PduR_InterfaceFifoQueueMetaDataArrayRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_LockRom                                                                                ((PduR_LockRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RmDestRpgRam                                                                           ((PduR_RmDestRpgRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RmDestRpgRom                                                                           ((PduR_RmDestRpgRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RmDestRpgRomInd                                                                        ((PduR_RmDestRpgRomIndPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RmGDestNto1InfoRam                                                                     ((PduR_RmGDestNto1InfoRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RmGDestNto1InfoRom                                                                     ((PduR_RmGDestNto1InfoRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RpgExtIdRom                                                                            ((PduR_RpgExtIdRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RpgRam                                                                                 ((PduR_RpgRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RpgRom                                                                                 ((PduR_RpgRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RxIf2Dest                                                                              ((PduR_RxIf2DestPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_RxTp2Dest                                                                              ((PduR_RxTp2DestPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_SingleBufferMetaDataArrayRam                                                           ((PduR_SingleBufferMetaDataArrayRamPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_SrcApplicationRom                                                                      ((PduR_SrcApplicationRomPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_Tx2Lo                                                                                  ((PduR_Tx2LoPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_TxIf2Up                                                                                ((PduR_TxIf2UpPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
#define PduR_TxTp2Src                                                                               ((PduR_TxTp2SrcPtrType)(NULL_PTR))  /**< Non derefenciateable valid pointer */
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCSymbolicInitializationPointers  PduR Symbolic Initialization Pointers (PRE_COMPILE)
  \brief  Symbolic initialization pointers to be used in the call of a preinit or init function.
  \{
*/ 
#define PduR_Config_Ptr                                                                             NULL_PTR  /**< symbolic identifier which shall be used to initialize 'PduR' */
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCInitializationSymbols  PduR Initialization Symbols (PRE_COMPILE)
  \brief  Symbolic initialization pointers which may be used in the call of a preinit or init function. Please note, that the defined value can be a 'NULL_PTR' and the address operator is not usable.
  \{
*/ 
#define PduR_Config                                                                                 NULL_PTR  /**< symbolic identifier which could be used to initialize 'PduR */
/** 
  \}
*/ 

/** 
  \defgroup  PduRPCGeneral  PduR General (PRE_COMPILE)
  \brief  General constant defines not associated with a group of defines.
  \{
*/ 
#define PDUR_CHECK_INIT_POINTER                                                                     STD_OFF  /**< STD_ON if the init pointer shall not be used as NULL_PTR and a check shall validate this. */
#define PDUR_FINAL_MAGIC_NUMBER                                                                     0x331Eu  /**< the precompile constant to validate the size of the initialization structure at initialization time of PduR */
#define PDUR_INDIVIDUAL_POSTBUILD                                                                   STD_OFF  /**< the precompile constant to check, that the module is individual postbuildable. The module 'PduR' is not configured to be postbuild capable. */
#define PDUR_INIT_DATA                                                                              PDUR_CONST  /**< CompilerMemClassDefine for the initialization data. */
#define PDUR_INIT_DATA_HASH_CODE                                                                    -863935689  /**< the precompile constant to validate the initialization structure at initialization time of PduR with a hashcode. The seed value is '0x331Eu' */
#define PDUR_USE_ECUM_BSW_ERROR_HOOK                                                                STD_OFF  /**< STD_ON if the EcuM_BswErrorHook shall be called in the ConfigPtr check. */
#define PDUR_USE_INIT_POINTER                                                                       STD_OFF  /**< STD_ON if the init pointer PduR shall be used. */
#define PduR_PartitionIndexOfCSLForCommonSharedMemory                                               0u  /**< internal partition index of the ComStackLib for the partition CommonSharedMemory */
/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL CONSTANT MACROS
**********************************************************************************************************************/
/** 
  \defgroup  PduRLTDataSwitches  PduR Data Switches  (LINK)
  \brief  These defines are used to deactivate data and their processing.
  \{
*/ 
#define PDUR_LTCONFIG                                                                               STD_OFF  /**< Deactivateable: 'PduR_LTConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define PDUR_LTPARTITIONCONFIGOFLTCONFIG                                                            STD_OFF  /**< Deactivateable: 'PduR_LTConfig.LTPartitionConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
#define PDUR_LTPARTITIONCONFIG                                                                      STD_OFF  /**< Deactivateable: 'PduR_LTPartitionConfig' Reason: 'the module configuration is VARIANT_PRE_COMPILE.' */
/** 
  \}
*/ 




#define PDUR_MAX_TRIGGER_TRANSMIT_PDU_SIZE 1
#define PDUR_MAX_META_DATA_SIZE 1

/**********************************************************************************************************************
 * GLOBAL FUNCTION MACROS
 *********************************************************************************************************************/
/** 
  \defgroup  DataAccessMacros  Data Access Macros
  \brief  generated data access macros to abstract the generated data from the code to read and write CONST or VAR data.
  \{
*/ 
  /* PRQA S 3453 Macros_3453 */  /* MD_MSR_FctLikeMacro */
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL FUNCTION MACROS
**********************************************************************************************************************/
/** 
  \defgroup  PduRPCGetConstantDuplicatedRootDataMacros  PduR Get Constant Duplicated Root Data Macros (PRE_COMPILE)
  \brief  These macros can be used to read deduplicated by constance root data elements.
  \{
*/ 
#define PduR_GetPartitionIdentifiersOfPCConfig()                                                    PduR_PartitionIdentifiers  /**< the pointer to PduR_PartitionIdentifiers */
#define PduR_GetSizeOfPartitionIdentifiersOfPCConfig()                                              1u  /**< the number of accomplishable value elements in PduR_PartitionIdentifiers */
#define PduR_GetApplicationId2DestApplicationManagerRomOfPCPartitionConfig()                        PduR_ApplicationId2DestApplicationManagerRom  /**< the pointer to PduR_ApplicationId2DestApplicationManagerRom */
#define PduR_GetBmTxBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex)                       PduR_BmTxBufferMetaDataArrayRam  /**< the pointer to PduR_BmTxBufferMetaDataArrayRam */
#define PduR_GetConfigIdOfPCPartitionConfig(partitionIndex)                                         [!"$g_ConfigId"!]u  /**< DefinitionRef: /MICROSAR/PduR/PduRRoutingTables/PduRConfigurationId */
#define PduR_GetDestApplicationManagerRomOfPCPartitionConfig()                                      PduR_DestApplicationManagerRom  /**< the pointer to PduR_DestApplicationManagerRom */
#define PduR_GetExclusiveAreaRomOfPCPartitionConfig()                                               PduR_ExclusiveAreaRom  /**< the pointer to PduR_ExclusiveAreaRom */
#define PduR_GetGeneralPropertiesRomOfPCPartitionConfig()                                           PduR_GeneralPropertiesRom  /**< the pointer to PduR_GeneralPropertiesRom */
#define PduR_GetInitializedRamOfPCPartitionConfig(partitionIndex)                                   PduR_InitializedRam  /**< the pointer to PduR_InitializedRam */
#define PduR_GetInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(partitionIndex)               PduR_InterfaceFifoQueueMetaDataArrayRam  /**< the pointer to PduR_InterfaceFifoQueueMetaDataArrayRam */
#define PduR_GetLockRomOfPCPartitionConfig()                                                        PduR_LockRom  /**< the pointer to PduR_LockRom */
#define PduR_GetMmRomOfPCPartitionConfig()                                                          PduR_MmRom  /**< the pointer to PduR_MmRom */
#define PduR_GetRmDestRomOfPCPartitionConfig()                                                      PduR_RmDestRom  /**< the pointer to PduR_RmDestRom */
#define PduR_GetRmDestRpgRamOfPCPartitionConfig(partitionIndex)                                     PduR_RmDestRpgRam  /**< the pointer to PduR_RmDestRpgRam */
#define PduR_GetRmDestRpgRomIndOfPCPartitionConfig(partitionIndex)                                  PduR_RmDestRpgRomInd  /**< the pointer to PduR_RmDestRpgRomInd */
#define PduR_GetRmDestRpgRomOfPCPartitionConfig(partitionIndex)                                     PduR_RmDestRpgRom  /**< the pointer to PduR_RmDestRpgRom */
#define PduR_GetRmGDestNto1InfoRamOfPCPartitionConfig(partitionIndex)                               PduR_RmGDestNto1InfoRam  /**< the pointer to PduR_RmGDestNto1InfoRam */
#define PduR_GetRmGDestNto1InfoRomOfPCPartitionConfig(partitionIndex)                               PduR_RmGDestNto1InfoRom  /**< the pointer to PduR_RmGDestNto1InfoRom */
#define PduR_GetRmGDestRomOfPCPartitionConfig()                                                     PduR_RmGDestRom  /**< the pointer to PduR_RmGDestRom */
#define PduR_GetRmSrcRomOfPCPartitionConfig()                                                       PduR_RmSrcRom  /**< the pointer to PduR_RmSrcRom */
#define PduR_GetRpgExtIdRomOfPCPartitionConfig()                                                    PduR_RpgExtIdRom  /**< the pointer to PduR_RpgExtIdRom */
#define PduR_GetRpgRamOfPCPartitionConfig(partitionIndex)                                           PduR_RpgRam  /**< the pointer to PduR_RpgRam */
#define PduR_GetRpgRomOfPCPartitionConfig(partitionIndex)                                           PduR_RpgRom  /**< the pointer to PduR_RpgRom */
#define PduR_GetRxIf2DestOfPCPartitionConfig()                                                      PduR_RxIf2Dest  /**< the pointer to PduR_RxIf2Dest */
#define PduR_GetRxTp2DestOfPCPartitionConfig()                                                      PduR_RxTp2Dest  /**< the pointer to PduR_RxTp2Dest */
#define PduR_GetRxTp2SrcOfPCPartitionConfig()                                                       PduR_RxTp2Src  /**< the pointer to PduR_RxTp2Src */
#define PduR_GetSingleBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex)                     PduR_SingleBufferMetaDataArrayRam  /**< the pointer to PduR_SingleBufferMetaDataArrayRam */
#define PduR_GetSizeOfApplicationId2DestApplicationManagerRomOfPCPartitionConfig()                  0u  /**< the number of accomplishable value elements in PduR_ApplicationId2DestApplicationManagerRom */
#define PduR_GetSizeOfBmTxBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex)                 0u  /**< the number of accomplishable value elements in PduR_BmTxBufferMetaDataArrayRam */
#define PduR_GetSizeOfDestApplicationManagerRomOfPCPartitionConfig()                                1u  /**< the number of accomplishable value elements in PduR_DestApplicationManagerRom */
#define PduR_GetSizeOfExclusiveAreaRomOfPCPartitionConfig()                                         1u  /**< the number of accomplishable value elements in PduR_ExclusiveAreaRom */
#define PduR_GetSizeOfGeneralPropertiesRomOfPCPartitionConfig()                                     1u  /**< the number of accomplishable value elements in PduR_GeneralPropertiesRom */
#define PduR_GetSizeOfInitializedRamOfPCPartitionConfig(partitionIndex)                             1u  /**< the number of accomplishable value elements in PduR_InitializedRam */
#define PduR_GetSizeOfInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(partitionIndex)         0u  /**< the number of accomplishable value elements in PduR_InterfaceFifoQueueMetaDataArrayRam */
#define PduR_GetSizeOfLockRomOfPCPartitionConfig()                                                  1u  /**< the number of accomplishable value elements in PduR_LockRom */
#define PduR_GetSizeOfMmRomOfPCPartitionConfig()                                                    [!"$g_MmRomCount"!]u  /**< the number of accomplishable value elements in PduR_MmRom */
#define PduR_GetSizeOfRmDestRomOfPCPartitionConfig()                                                [!"$g_RmDestCount"!]u  /**< the number of accomplishable value elements in PduR_RmDestRom */
#define PduR_GetSizeOfRmDestRpgRamOfPCPartitionConfig(partitionIndex)                               0u  /**< the number of accomplishable value elements in PduR_RmDestRpgRam */
#define PduR_GetSizeOfRmDestRpgRomIndOfPCPartitionConfig(partitionIndex)                            0u  /**< the number of accomplishable value elements in PduR_RmDestRpgRomInd */
#define PduR_GetSizeOfRmDestRpgRomOfPCPartitionConfig(partitionIndex)                               0u  /**< the number of accomplishable value elements in PduR_RmDestRpgRom */
#define PduR_GetSizeOfRmGDestNto1InfoRamOfPCPartitionConfig(partitionIndex)                         0u  /**< the number of accomplishable value elements in PduR_RmGDestNto1InfoRam */
#define PduR_GetSizeOfRmGDestNto1InfoRomOfPCPartitionConfig(partitionIndex)                         0u  /**< the number of accomplishable value elements in PduR_RmGDestNto1InfoRom */
#define PduR_GetSizeOfRmGDestRomOfPCPartitionConfig()                                               [!"$g_RmGDestCount"!]u  /**< the number of accomplishable value elements in PduR_RmGDestRom */
#define PduR_GetSizeOfRmSrcRomOfPCPartitionConfig()                                                 [!"$g_RmSrcCount"!]u  /**< the number of accomplishable value elements in PduR_RmSrcRom */
#define PduR_GetSizeOfRpgExtIdRomOfPCPartitionConfig()                                              0u  /**< the number of accomplishable value elements in PduR_RpgExtIdRom */
#define PduR_GetSizeOfRpgRamOfPCPartitionConfig(partitionIndex)                                     0u  /**< the number of accomplishable value elements in PduR_RpgRam */
#define PduR_GetSizeOfRpgRomOfPCPartitionConfig(partitionIndex)                                     0u  /**< the number of accomplishable value elements in PduR_RpgRom */
#define PduR_GetSizeOfRxIf2DestOfPCPartitionConfig()                                                [!"$g_RxIfCount"!]u  /**< the number of accomplishable value elements in PduR_RxIf2Dest */
#define PduR_GetSizeOfRxTp2DestOfPCPartitionConfig()                                                [!"$g_RxTpCount"!]u  /**< the number of accomplishable value elements in PduR_RxTp2Dest */
#define PduR_GetSizeOfRxTp2SrcOfPCPartitionConfig()                                                 [!"$g_RxTp2SrcCount"!]u  /**< the number of accomplishable value elements in PduR_RxTp2Src */
#define PduR_GetSizeOfSingleBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex)               0u  /**< the number of accomplishable value elements in PduR_SingleBufferMetaDataArrayRam */
#define PduR_GetSizeOfSrcApplicationRomOfPCPartitionConfig()                                        1u  /**< the number of accomplishable value elements in PduR_SrcApplicationRom */
#define PduR_GetSizeOfTx2LoOfPCPartitionConfig()                                                    [!"$g_TxCount"!]u  /**< the number of accomplishable value elements in PduR_Tx2Lo */
#define PduR_GetSizeOfTxIf2UpOfPCPartitionConfig()                                                  [!"$g_TxIf2UpCount"!]u  /**< the number of accomplishable value elements in PduR_TxIf2Up */
#define PduR_GetSizeOfTxTp2SrcOfPCPartitionConfig()                                                 [!"$g_TxTp2SrcCount"!]u  /**< the number of accomplishable value elements in PduR_TxTp2Src */
#define PduR_GetSrcApplicationRomOfPCPartitionConfig()                                              PduR_SrcApplicationRom  /**< the pointer to PduR_SrcApplicationRom */
#define PduR_GetTx2LoOfPCPartitionConfig()                                                          PduR_Tx2Lo  /**< the pointer to PduR_Tx2Lo */
#define PduR_GetTxIf2UpOfPCPartitionConfig()                                                        PduR_TxIf2Up  /**< the pointer to PduR_TxIf2Up */
#define PduR_GetTxTp2SrcOfPCPartitionConfig()                                                       PduR_TxTp2Src  /**< the pointer to PduR_TxTp2Src */
/** 
  \}
*/ 

  /* PRQA L:Macros_3453 */
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL ACCESS FUNCTION MACROS
**********************************************************************************************************************/

/** 
  \defgroup  DataAccessMacros  Data Access Macros
  \brief  generated data access macros to abstract the generated data from the code to read and write CONST or VAR data.
  \{
*/ 
  /* PRQA S 3453 Macros_3453 */  /* MD_MSR_FctLikeMacro */
/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL FUNCTION MACROS
**********************************************************************************************************************/
  /* PRQA L:Macros_3453 */
/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL ACCESS FUNCTION MACROS
**********************************************************************************************************************/


#define PduR_IsPreInitialized()                     (PduR_PreInitialized != FALSE)
#define PduR_SetPreInitialized(Value)               (PduR_IsPreInitialized()) = (Value)

/**********************************************************************************************************************
 * GLOBAL DATA TYPES AND STRUCTURES
 *********************************************************************************************************************/

typedef P2FUNC(void, PDUR_CODE, PduR_LockFunctionType) (void);    /* PRQA S 1336 */ /* MD_PduR_1336 */

/* Communication Interface APIs */

typedef P2FUNC(Std_ReturnType, PDUR_APPL_CODE, PduR_TransmitFctPtrType) (PduIdType, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */
typedef P2FUNC(Std_ReturnType, PDUR_APPL_CODE, PduR_TriggerTransmitFctPtrType) (PduIdType, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */
typedef P2FUNC(void, PDUR_APPL_CODE, PduR_IfRxIndicationType) (PduIdType, P2CONST(PduInfoType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */
typedef P2FUNC(void, PDUR_APPL_CODE, PduR_IfTxConfirmationFctPtrType) (PduIdType);    /* PRQA S 1336 */ /* MD_PduR_1336 */

/* Transport Protocol APIs */
typedef P2FUNC(BufReq_ReturnType, PDUR_APPL_CODE, PduR_StartOfReceptionFctPtrType) (PduIdType, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA), PduLengthType, P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */

typedef P2FUNC(BufReq_ReturnType, PDUR_APPL_CODE, PduR_CopyRxDataFctPtrType) (PduIdType, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA), P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */

typedef P2FUNC(BufReq_ReturnType, PDUR_APPL_CODE, PduR_CopyTxDataFctPtrType) (PduIdType, P2VAR(PduInfoType, AUTOMATIC, PDUR_APPL_DATA), P2VAR(RetryInfoType, AUTOMATIC, PDUR_APPL_DATA), P2VAR(PduLengthType, AUTOMATIC, PDUR_APPL_DATA));    /* PRQA S 1336 */ /* MD_PduR_1336 */

typedef P2FUNC(void, PDUR_APPL_CODE, PduR_TpRxIndicationFctPtrType) (PduIdType, Std_ReturnType);    /* PRQA S 1336 */ /* MD_PduR_1336 */

typedef P2FUNC(void, PDUR_APPL_CODE, PduR_TpTxConfirmationFctPtrType) (PduIdType, Std_ReturnType);    /* PRQA S 1336 */ /* MD_PduR_1336 */


typedef P2FUNC(Std_ReturnType, PDUR_APPL_CODE, PduR_CancelTransmitFctPtrType)(PduIdType);    /* PRQA S 1336 */ /* MD_PduR_1336 */
typedef P2FUNC(Std_ReturnType, PDUR_APPL_CODE, PduR_CancelReceiveFctPtrType) (PduIdType);    /* PRQA S 1336 */ /* MD_PduR_1336 */
typedef P2FUNC(Std_ReturnType, PDUR_APPL_CODE, PduR_ChangeParameterFctPtrType) (PduIdType, TPParameterType, uint16);    /* PRQA S 1336 */ /* MD_PduR_1336 */


/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: SIZEOF DATA TYPES
**********************************************************************************************************************/
/** 
  \defgroup  PduRPCSizeOfTypes  PduR SizeOf Types (PRE_COMPILE)
  \brief  These type definitions are used for the SizeOf information.
  \{
*/ 
/**   \brief  value based type definition for PduR_SizeOfApplicationId2DestApplicationManagerRom */
typedef uint8 PduR_SizeOfApplicationId2DestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_SizeOfBmTxBufferMetaDataArrayRam */
typedef uint8 PduR_SizeOfBmTxBufferMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_SizeOfDestApplicationManagerRom */
typedef uint8 PduR_SizeOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_SizeOfExclusiveAreaRom */
typedef uint8 PduR_SizeOfExclusiveAreaRomType;

/**   \brief  value based type definition for PduR_SizeOfGeneralPropertiesRom */
typedef uint8 PduR_SizeOfGeneralPropertiesRomType;

/**   \brief  value based type definition for PduR_SizeOfInitializedRam */
typedef uint8 PduR_SizeOfInitializedRamType;

/**   \brief  value based type definition for PduR_SizeOfInterfaceFifoQueueMetaDataArrayRam */
typedef uint8 PduR_SizeOfInterfaceFifoQueueMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_SizeOfLockRom */
typedef uint8 PduR_SizeOfLockRomType;

/**   \brief  value based type definition for PduR_SizeOfMmRom */
typedef uint8 PduR_SizeOfMmRomType;

/**   \brief  value based type definition for PduR_SizeOfPartitionIdentifiers */
typedef uint8 PduR_SizeOfPartitionIdentifiersType;

/**   \brief  value based type definition for PduR_SizeOfRmDestRom */
typedef uint8 PduR_SizeOfRmDestRomType;

/**   \brief  value based type definition for PduR_SizeOfRmDestRpgRam */
typedef uint8 PduR_SizeOfRmDestRpgRamType;

/**   \brief  value based type definition for PduR_SizeOfRmDestRpgRom */
typedef uint8 PduR_SizeOfRmDestRpgRomType;

/**   \brief  value based type definition for PduR_SizeOfRmDestRpgRomInd */
typedef uint8 PduR_SizeOfRmDestRpgRomIndType;

/**   \brief  value based type definition for PduR_SizeOfRmGDestNto1InfoRam */
typedef uint8 PduR_SizeOfRmGDestNto1InfoRamType;

/**   \brief  value based type definition for PduR_SizeOfRmGDestNto1InfoRom */
typedef uint8 PduR_SizeOfRmGDestNto1InfoRomType;

/**   \brief  value based type definition for PduR_SizeOfRmGDestRom */
typedef uint8 PduR_SizeOfRmGDestRomType;

/**   \brief  value based type definition for PduR_SizeOfRmSrcRom */
typedef uint8 PduR_SizeOfRmSrcRomType;

/**   \brief  value based type definition for PduR_SizeOfRpgExtIdRom */
typedef uint8 PduR_SizeOfRpgExtIdRomType;

/**   \brief  value based type definition for PduR_SizeOfRpgRam */
typedef uint8 PduR_SizeOfRpgRamType;

/**   \brief  value based type definition for PduR_SizeOfRpgRom */
typedef uint8 PduR_SizeOfRpgRomType;

/**   \brief  value based type definition for PduR_SizeOfRxIf2Dest */
typedef uint8 PduR_SizeOfRxIf2DestType;

/**   \brief  value based type definition for PduR_SizeOfRxTp2Dest */
typedef uint8 PduR_SizeOfRxTp2DestType;

/**   \brief  value based type definition for PduR_SizeOfRxTp2Src */
typedef uint8 PduR_SizeOfRxTp2SrcType;

/**   \brief  value based type definition for PduR_SizeOfSingleBufferMetaDataArrayRam */
typedef uint8 PduR_SizeOfSingleBufferMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_SizeOfSrcApplicationRom */
typedef uint8 PduR_SizeOfSrcApplicationRomType;

/**   \brief  value based type definition for PduR_SizeOfTx2Lo */
typedef uint8 PduR_SizeOfTx2LoType;

/**   \brief  value based type definition for PduR_SizeOfTxIf2Up */
typedef uint8 PduR_SizeOfTxIf2UpType;

/**   \brief  value based type definition for PduR_SizeOfTxTp2Src */
typedef uint8 PduR_SizeOfTxTp2SrcType;

/** 
  \}
*/ 

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/** 
  \defgroup  PduRPCIterableTypes  PduR Iterable Types (PRE_COMPILE)
  \brief  These type definitions are used to iterate over an array with least processor cycles for variable access as possible.
  \{
*/ 
/**   \brief  type used to iterate PduR_ApplicationId2DestApplicationManagerRom */
typedef uint8_least PduR_ApplicationId2DestApplicationManagerRomIterType;

/**   \brief  type used to iterate PduR_BmTxBufferMetaDataArrayRam */
typedef uint8_least PduR_BmTxBufferMetaDataArrayRamIterType;

/**   \brief  type used to iterate PduR_DestApplicationManagerRom */
typedef uint8_least PduR_DestApplicationManagerRomIterType;

/**   \brief  type used to iterate PduR_ExclusiveAreaRom */
typedef uint8_least PduR_ExclusiveAreaRomIterType;

/**   \brief  type used to iterate PduR_GeneralPropertiesRom */
typedef uint8_least PduR_GeneralPropertiesRomIterType;

/**   \brief  type used to iterate PduR_InitializedRam */
typedef uint8_least PduR_InitializedRamIterType;

/**   \brief  type used to iterate PduR_InterfaceFifoQueueMetaDataArrayRam */
typedef uint8_least PduR_InterfaceFifoQueueMetaDataArrayRamIterType;

/**   \brief  type used to iterate PduR_LockRom */
typedef uint8_least PduR_LockRomIterType;

/**   \brief  type used to iterate PduR_MmRom */
typedef uint8_least PduR_MmRomIterType;

/**   \brief  type used to iterate PduR_PartitionIdentifiers */
typedef uint8_least PduR_PartitionIdentifiersIterType;

/**   \brief  type used to iterate PduR_RmDestRom */
typedef uint8_least PduR_RmDestRomIterType;

/**   \brief  type used to iterate PduR_RmDestRpgRom */
typedef uint8_least PduR_RmDestRpgRomIterType;

/**   \brief  type used to iterate PduR_RmDestRpgRomInd */
typedef uint8_least PduR_RmDestRpgRomIndIterType;

/**   \brief  type used to iterate PduR_RmGDestNto1InfoRom */
typedef uint8_least PduR_RmGDestNto1InfoRomIterType;

/**   \brief  type used to iterate PduR_RmGDestRom */
typedef uint8_least PduR_RmGDestRomIterType;

/**   \brief  type used to iterate PduR_RmSrcRom */
typedef uint8_least PduR_RmSrcRomIterType;

/**   \brief  type used to iterate PduR_RpgExtIdRom */
typedef uint8_least PduR_RpgExtIdRomIterType;

/**   \brief  type used to iterate PduR_RpgRom */
typedef uint8_least PduR_RpgRomIterType;

/**   \brief  type used to iterate PduR_RxIf2Dest */
typedef uint8_least PduR_RxIf2DestIterType;

/**   \brief  type used to iterate PduR_RxTp2Dest */
typedef uint8_least PduR_RxTp2DestIterType;

/**   \brief  type used to iterate PduR_RxTp2Src */
typedef uint8_least PduR_RxTp2SrcIterType;

/**   \brief  type used to iterate PduR_SingleBufferMetaDataArrayRam */
typedef uint8_least PduR_SingleBufferMetaDataArrayRamIterType;

/**   \brief  type used to iterate PduR_SrcApplicationRom */
typedef uint8_least PduR_SrcApplicationRomIterType;

/**   \brief  type used to iterate PduR_Tx2Lo */
typedef uint8_least PduR_Tx2LoIterType;

/**   \brief  type used to iterate PduR_TxIf2Up */
typedef uint8_least PduR_TxIf2UpIterType;

/**   \brief  type used to iterate PduR_TxTp2Src */
typedef uint8_least PduR_TxTp2SrcIterType;

/**   \brief  type used to iterate PduR_PCPartitionConfig */
typedef uint8_least PduR_PCPartitionConfigIterType;

/** 
  \}
*/ 

/** 
  \defgroup  PduRPCIterableTypesWithSizeRelations  PduR Iterable Types With Size Relations (PRE_COMPILE)
  \brief  These type definitions are used to iterate over a VAR based array with the same iterator as the related CONST array.
  \{
*/ 
/**   \brief  type used to iterate PduR_RmDestRpgRam */
typedef PduR_RmDestRpgRomIterType PduR_RmDestRpgRamIterType;

/**   \brief  type used to iterate PduR_RmGDestNto1InfoRam */
typedef PduR_RmGDestNto1InfoRomIterType PduR_RmGDestNto1InfoRamIterType;

/**   \brief  type used to iterate PduR_RpgRam */
typedef PduR_RpgRomIterType PduR_RpgRamIterType;

/** 
  \}
*/ 

/** 
  \defgroup  PduRPCValueTypes  PduR Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value based data representations.
  \{
*/ 
/**   \brief  value based type definition for PduR_DestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRom */
typedef uint8 PduR_DestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_DestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRom */
typedef boolean PduR_DestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_InvalidHndOfApplicationId2DestApplicationManagerRom */
typedef boolean PduR_InvalidHndOfApplicationId2DestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_PartitionConfigIdxOfApplicationId2DestApplicationManagerRom */
typedef uint8 PduR_PartitionConfigIdxOfApplicationId2DestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_BmTxBufferMetaDataArrayRam */
typedef uint8 PduR_BmTxBufferMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_ConfigId */
typedef [!"$g_ConfigIdType"!] PduR_ConfigIdType;

/**   \brief  value based type definition for PduR_InitializedIdxOfDestApplicationManagerRom */
typedef uint8 PduR_InitializedIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_InitializedPartitionIdxOfDestApplicationManagerRom */
typedef uint8 PduR_InitializedPartitionIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_RmGDestRomEndIdxOfDestApplicationManagerRom */
typedef uint8 PduR_RmGDestRomEndIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_RmGDestRomStartIdxOfDestApplicationManagerRom */
typedef uint8 PduR_RmGDestRomStartIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_RmGDestRomUsedOfDestApplicationManagerRom */
typedef boolean PduR_RmGDestRomUsedOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_SrcApplicationRomEndIdxOfDestApplicationManagerRom */
typedef uint8 PduR_SrcApplicationRomEndIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_SrcApplicationRomStartIdxOfDestApplicationManagerRom */
typedef uint8 PduR_SrcApplicationRomStartIdxOfDestApplicationManagerRomType;

/**   \brief  value based type definition for PduR_SpinlockRetryCounterOfGeneralPropertiesRom */
typedef uint32 PduR_SpinlockRetryCounterOfGeneralPropertiesRomType;

/**   \brief  value based type definition for PduR_InitializedRam */
typedef boolean PduR_InitializedRamType;

/**   \brief  value based type definition for PduR_InterfaceFifoQueueMetaDataArrayRam */
typedef uint8 PduR_InterfaceFifoQueueMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_ExclusiveAreaRomIdxOfLockRom */
typedef uint8 PduR_ExclusiveAreaRomIdxOfLockRomType;

/**   \brief  value based type definition for PduR_ExclusiveAreaRomUsedOfLockRom */
typedef boolean PduR_ExclusiveAreaRomUsedOfLockRomType;

/**   \brief  value based type definition for PduR_CancelReceiveSupportedOfMmRom */
typedef unsigned int PduR_CancelReceiveSupportedOfMmRomType;

/**   \brief  value based type definition for PduR_ChangeParameterSupportedOfMmRom */
typedef unsigned int PduR_ChangeParameterSupportedOfMmRomType;

/**   \brief  value based type definition for PduR_IfCancelTransmitSupportedOfMmRom */
typedef unsigned int PduR_IfCancelTransmitSupportedOfMmRomType;

/**   \brief  value based type definition for PduR_LoIfOfMmRom */
typedef unsigned int PduR_LoIfOfMmRomType;

/**   \brief  value based type definition for PduR_LoTpOfMmRom */
typedef unsigned int PduR_LoTpOfMmRomType;

/**   \brief  value based type definition for PduR_TpCancelTransmitSupportedOfMmRom */
typedef unsigned int PduR_TpCancelTransmitSupportedOfMmRomType;

/**   \brief  value based type definition for PduR_UpIfOfMmRom */
typedef unsigned int PduR_UpIfOfMmRomType;

/**   \brief  value based type definition for PduR_UpTpOfMmRom */
typedef unsigned int PduR_UpTpOfMmRomType;

/**   \brief  value based type definition for PduR_PCPartitionConfigIdxOfPartitionIdentifiers */
typedef uint8 PduR_PCPartitionConfigIdxOfPartitionIdentifiersType;

/**   \brief  value based type definition for PduR_BswMPduRPreTransmitCallbackOfRmDestRom */
typedef boolean PduR_BswMPduRPreTransmitCallbackOfRmDestRomType;

/**   \brief  value based type definition for PduR_PduLengthHandlingStrategyOfRmDestRom */
typedef uint8 PduR_PduLengthHandlingStrategyOfRmDestRomType;

/**   \brief  value based type definition for PduR_QueuedOfRmDestRom */
typedef boolean PduR_QueuedOfRmDestRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomIdxOfRmDestRom */
typedef uint8 PduR_RmDestRpgRomIdxOfRmDestRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomPartitionIdxOfRmDestRom */
typedef uint8 PduR_RmDestRpgRomPartitionIdxOfRmDestRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomUsedOfRmDestRom */
typedef boolean PduR_RmDestRpgRomUsedOfRmDestRomType;

/**   \brief  value based type definition for PduR_RmGDestRomIdxOfRmDestRom */
typedef uint8 PduR_RmGDestRomIdxOfRmDestRomType;

/**   \brief  value based type definition for PduR_RmSrcRomIdxOfRmDestRom */
typedef uint8 PduR_RmSrcRomIdxOfRmDestRomType;

/**   \brief  value based type definition for PduR_RoutingTypeOfRmDestRom */
typedef uint8 PduR_RoutingTypeOfRmDestRomType;

/**   \brief  value based type definition for PduR_EnabledCntOfRmDestRpgRam */
typedef uint16 PduR_EnabledCntOfRmDestRpgRamType;

/**   \brief  value based type definition for PduR_InitialEnabledCntOfRmDestRpgRom */
typedef uint8 PduR_InitialEnabledCntOfRmDestRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRomIdxOfRmDestRpgRom */
typedef uint8 PduR_RmDestRomIdxOfRmDestRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRomUsedOfRmDestRpgRom */
typedef boolean PduR_RmDestRomUsedOfRmDestRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomInd */
typedef uint8 PduR_RmDestRpgRomIndType;

/**   \brief  value based type definition for PduR_RmDestRomIdxOfRmGDestNto1InfoRam */
typedef uint8 PduR_RmDestRomIdxOfRmGDestNto1InfoRamType;

/**   \brief  value based type definition for PduR_TransmissionActiveOfRmGDestNto1InfoRam */
typedef boolean PduR_TransmissionActiveOfRmGDestNto1InfoRamType;

/**   \brief  value based type definition for PduR_ExpectTxConfirmationOfRmGDestNto1InfoRom */
typedef boolean PduR_ExpectTxConfirmationOfRmGDestNto1InfoRomType;

/**   \brief  value based type definition for PduR_DestApplicationManagerRomIdxOfRmGDestRom */
typedef uint8 PduR_DestApplicationManagerRomIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_DestHndOfRmGDestRom */
typedef [!"$g_PduHandleType"!] PduR_DestHndOfRmGDestRomType;

/**   \brief  value based type definition for PduR_DirectionOfRmGDestRom */
typedef uint8 PduR_DirectionOfRmGDestRomType;

/**   \brief  value based type definition for PduR_LockRomIdxOfRmGDestRom */
typedef uint8 PduR_LockRomIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_MetaDataLengthOfRmGDestRom */
typedef uint8 PduR_MetaDataLengthOfRmGDestRomType;

/**   \brief  value based type definition for PduR_MmRomIdxOfRmGDestRom */
typedef uint8 PduR_MmRomIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_PduLengthOfRmGDestRom */
typedef [!"$g_DestLengthType"!] PduR_PduLengthOfRmGDestRomType;

/**   \brief  value based type definition for PduR_PduRDestPduProcessingOfRmGDestRom */
typedef uint8 PduR_PduRDestPduProcessingOfRmGDestRomType;

/**   \brief  value based type definition for PduR_RmDestRomIdxOfRmGDestRom */
typedef uint8 PduR_RmDestRomIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_RmGDestNto1InfoRomIdxOfRmGDestRom */
typedef uint8 PduR_RmGDestNto1InfoRomIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_RmGDestNto1InfoRomPartitionIdxOfRmGDestRom */
typedef uint8 PduR_RmGDestNto1InfoRomPartitionIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_RmGDestNto1InfoRomUsedOfRmGDestRom */
typedef boolean PduR_RmGDestNto1InfoRomUsedOfRmGDestRomType;

/**   \brief  value based type definition for PduR_TxIf2UpIdxOfRmGDestRom */
typedef uint8 PduR_TxIf2UpIdxOfRmGDestRomType;

/**   \brief  value based type definition for PduR_DestApplicationManagerRomIdxOfRmSrcRom */
typedef uint8 PduR_DestApplicationManagerRomIdxOfRmSrcRomType;

/**   \brief  value based type definition for PduR_DirectionOfRmSrcRom */
typedef uint8 PduR_DirectionOfRmSrcRomType;

/**   \brief  value based type definition for PduR_IfOfRmSrcRom */
typedef boolean PduR_IfOfRmSrcRomType;

/**   \brief  value based type definition for PduR_LockRomIdxOfRmSrcRom */
typedef uint8 PduR_LockRomIdxOfRmSrcRomType;

/**   \brief  value based type definition for PduR_MmRomIdxOfRmSrcRom */
typedef uint8 PduR_MmRomIdxOfRmSrcRomType;

/**   \brief  value based type definition for PduR_RmDestRomEndIdxOfRmSrcRom */
typedef uint8 PduR_RmDestRomEndIdxOfRmSrcRomType;

/**   \brief  value based type definition for PduR_RmDestRomLengthOfRmSrcRom */
typedef uint8 PduR_RmDestRomLengthOfRmSrcRomType;

/**   \brief  value based type definition for PduR_RmDestRomStartIdxOfRmSrcRom */
typedef uint8 PduR_RmDestRomStartIdxOfRmSrcRomType;

/**   \brief  value based type definition for PduR_SrcHndOfRmSrcRom */
typedef [!"$g_PduHandleType"!] PduR_SrcHndOfRmSrcRomType;

/**   \brief  value based type definition for PduR_TpOfRmSrcRom */
typedef boolean PduR_TpOfRmSrcRomType;

/**   \brief  value based type definition for PduR_TriggerTransmitSupportedOfRmSrcRom */
typedef boolean PduR_TriggerTransmitSupportedOfRmSrcRomType;

/**   \brief  value based type definition for PduR_TxConfirmationSupportedOfRmSrcRom */
typedef boolean PduR_TxConfirmationSupportedOfRmSrcRomType;

/**   \brief  value based type definition for PduR_InvalidHndOfRpgExtIdRom */
typedef boolean PduR_InvalidHndOfRpgExtIdRomType;

/**   \brief  value based type definition for PduR_RpgRomIdxOfRpgExtIdRom */
typedef uint8 PduR_RpgRomIdxOfRpgExtIdRomType;

/**   \brief  value based type definition for PduR_RpgRomPartitionIdxOfRpgExtIdRom */
typedef uint8 PduR_RpgRomPartitionIdxOfRpgExtIdRomType;

/**   \brief  value based type definition for PduR_RpgRomUsedOfRpgExtIdRom */
typedef boolean PduR_RpgRomUsedOfRpgExtIdRomType;

/**   \brief  value based type definition for PduR_EnabledOfRpgRam */
typedef boolean PduR_EnabledOfRpgRamType;

/**   \brief  value based type definition for PduR_EnabledAtInitOfRpgRom */
typedef boolean PduR_EnabledAtInitOfRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomIndEndIdxOfRpgRom */
typedef uint8 PduR_RmDestRpgRomIndEndIdxOfRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomIndStartIdxOfRpgRom */
typedef uint8 PduR_RmDestRpgRomIndStartIdxOfRpgRomType;

/**   \brief  value based type definition for PduR_RmDestRpgRomIndUsedOfRpgRom */
typedef boolean PduR_RmDestRpgRomIndUsedOfRpgRomType;

/**   \brief  value based type definition for PduR_BswMPduRRxIndicationCallbackOfRxIf2Dest */
typedef boolean PduR_BswMPduRRxIndicationCallbackOfRxIf2DestType;

/**   \brief  value based type definition for PduR_InvalidHndOfRxIf2Dest */
typedef boolean PduR_InvalidHndOfRxIf2DestType;

/**   \brief  value based type definition for PduR_RmSrcRomIdxOfRxIf2Dest */
typedef uint8 PduR_RmSrcRomIdxOfRxIf2DestType;

/**   \brief  value based type definition for PduR_BswMPduRTpRxIndicationCallbackOfRxTp2Dest */
typedef boolean PduR_BswMPduRTpRxIndicationCallbackOfRxTp2DestType;

/**   \brief  value based type definition for PduR_BswMPduRTpStartOfReceptionCallbackOfRxTp2Dest */
typedef boolean PduR_BswMPduRTpStartOfReceptionCallbackOfRxTp2DestType;

/**   \brief  value based type definition for PduR_InvalidHndOfRxTp2Dest */
typedef boolean PduR_InvalidHndOfRxTp2DestType;

/**   \brief  value based type definition for PduR_RmSrcRomIdxOfRxTp2Dest */
typedef uint8 PduR_RmSrcRomIdxOfRxTp2DestType;

/**   \brief  value based type definition for PduR_InvalidHndOfRxTp2Src */
typedef boolean PduR_InvalidHndOfRxTp2SrcType;

/**   \brief  value based type definition for PduR_RmDestRomIdxOfRxTp2Src */
typedef uint8 PduR_RmDestRomIdxOfRxTp2SrcType;

/**   \brief  value based type definition for PduR_SingleBufferMetaDataArrayRam */
typedef uint8 PduR_SingleBufferMetaDataArrayRamType;

/**   \brief  value based type definition for PduR_DestApplicationManagerRomDestinationIdxOfSrcApplicationRom */
typedef uint8 PduR_DestApplicationManagerRomDestinationIdxOfSrcApplicationRomType;

/**   \brief  value based type definition for PduR_DestApplicationManagerRomSourceIdxOfSrcApplicationRom */
typedef uint8 PduR_DestApplicationManagerRomSourceIdxOfSrcApplicationRomType;

/**   \brief  value based type definition for PduR_BswMPduRTransmitCallbackOfTx2Lo */
typedef boolean PduR_BswMPduRTransmitCallbackOfTx2LoType;

/**   \brief  value based type definition for PduR_CancelTransmitUsedOfTx2Lo */
typedef boolean PduR_CancelTransmitUsedOfTx2LoType;

/**   \brief  value based type definition for PduR_InvalidHndOfTx2Lo */
typedef boolean PduR_InvalidHndOfTx2LoType;

/**   \brief  value based type definition for PduR_RmSrcRomIdxOfTx2Lo */
typedef uint8 PduR_RmSrcRomIdxOfTx2LoType;

/**   \brief  value based type definition for PduR_BswMPduRTxConfirmationCallbackOfTxIf2Up */
typedef boolean PduR_BswMPduRTxConfirmationCallbackOfTxIf2UpType;

/**   \brief  value based type definition for PduR_InvalidHndOfTxIf2Up */
typedef boolean PduR_InvalidHndOfTxIf2UpType;

/**   \brief  value based type definition for PduR_RmGDestRomIdxOfTxIf2Up */
typedef uint8 PduR_RmGDestRomIdxOfTxIf2UpType;

/**   \brief  value based type definition for PduR_TxConfirmationUsedOfTxIf2Up */
typedef boolean PduR_TxConfirmationUsedOfTxIf2UpType;

/**   \brief  value based type definition for PduR_BswMPduRTpTxConfirmationCallbackOfTxTp2Src */
typedef boolean PduR_BswMPduRTpTxConfirmationCallbackOfTxTp2SrcType;

/**   \brief  value based type definition for PduR_InvalidHndOfTxTp2Src */
typedef boolean PduR_InvalidHndOfTxTp2SrcType;

/**   \brief  value based type definition for PduR_RmGDestRomIdxOfTxTp2Src */
typedef uint8 PduR_RmGDestRomIdxOfTxTp2SrcType;

/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: SIZEOF DATA TYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL SIMPLE DATA TYPES AND STRUCTURES
**********************************************************************************************************************/


typedef uint8 PduR_MemIdxType;

#if(PDUR_MULTICORE == STD_ON)
typedef ApplicationType PduR_PartitionSNVOfPartitionIdentifiersType;
#else
typedef uint32 PduR_PartitionSNVOfPartitionIdentifiersType;
#endif

/*!
 * \spec
 * strong type invariant { $lengthOf(self.dataPtr) >= self.dataLength }
 * \endspec
 */
typedef struct
{
  uint8*        dataPtr;
  PduLengthType dataLength;
} PduType;

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/
/** 
  \defgroup  PduRPCStructTypes  PduR Struct Types (PRE_COMPILE)
  \brief  These type definitions are used for structured data representations.
  \{
*/ 
/**   \brief  type used in PduR_ApplicationId2DestApplicationManagerRom */
typedef struct sPduR_ApplicationId2DestApplicationManagerRomType
{
  uint8 PduR_ApplicationId2DestApplicationManagerRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_ApplicationId2DestApplicationManagerRomType;

/**   \brief  type used in PduR_DestApplicationManagerRom */
typedef struct sPduR_DestApplicationManagerRomType
{
  uint8 PduR_DestApplicationManagerRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_DestApplicationManagerRomType;

/**   \brief  type used in PduR_ExclusiveAreaRom */
typedef struct sPduR_ExclusiveAreaRomType
{
  PduR_LockFunctionType LockOfExclusiveAreaRom;  /**< Lock function */
  PduR_LockFunctionType UnlockOfExclusiveAreaRom;  /**< Unlock function */
} PduR_ExclusiveAreaRomType;

/**   \brief  type used in PduR_GeneralPropertiesRom */
typedef struct sPduR_GeneralPropertiesRomType
{
  uint8 PduR_GeneralPropertiesRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_GeneralPropertiesRomType;

/**   \brief  type used in PduR_LockRom */
typedef struct sPduR_LockRomType
{
  uint8 PduR_LockRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_LockRomType;

/**   \brief  type used in PduR_MmRom */
typedef struct sPduR_MmRomType
{
  PduR_LoIfOfMmRomType LoIfOfMmRom :1;  /**< Is the module a lower communication interface module. */
  PduR_LoTpOfMmRomType LoTpOfMmRom :1;  /**< Is the module a lower transport protocol module. */
  PduR_UpIfOfMmRomType UpIfOfMmRom :1;  /**< Is the module a upper communication interface module. */
  PduR_UpTpOfMmRomType UpTpOfMmRom :1;  /**< Is the module a upper transport protocol module. */
  PduR_CancelReceiveFctPtrType LoTpCancelReceiveFctPtrOfMmRom;  /**< Lower layer cancel receive function pointers. */
  PduR_CancelTransmitFctPtrType LoIfCancelTransmitFctPtrOfMmRom;  /**< Lower layer cancel transmit function pointers. */
  PduR_CancelTransmitFctPtrType LoTpCancelTransmitFctPtrOfMmRom;  /**< Lower layer cancel transmit function pointers. */
  PduR_ChangeParameterFctPtrType LoTpChangeParameterFctPtrOfMmRom;  /**< lower layer change parameter function pointers to change e.g. BS or STmin.. */
  PduR_CopyRxDataFctPtrType UpTpCopyRxDataFctPtrOfMmRom;  /**< Transport protocol CopyRxData function pointers */
  PduR_CopyTxDataFctPtrType UpTpCopyTxDataFctPtrOfMmRom;  /**< Transport protocol CopyTxData function pointers */
  PduR_IfRxIndicationType UpIfRxIndicationFctPtrOfMmRom;  /**< Upper layer communication interface Rx indication function pointers. */
  PduR_IfTxConfirmationFctPtrType UpIfTxConfirmationFctPtrOfMmRom;  /**< Upper layer communication interface Tx confimation function pointers */
  PduR_StartOfReceptionFctPtrType UpTpStartOfReceptionFctPtrOfMmRom;  /**< Transport protocol StartOfReception function pointers */
  PduR_TpRxIndicationFctPtrType UpTpTpRxIndicationFctPtrOfMmRom;  /**< Transport protocol TpRxIndication function pointers */
  PduR_TpTxConfirmationFctPtrType UpTpTpTxConfirmationFctPtrOfMmRom;  /**< Transport protocol TpTxConfimation function pointers */
  PduR_TransmitFctPtrType LoIfTransmitFctPtrOfMmRom;  /**< Lower layer If transmit function pointers */
  PduR_TransmitFctPtrType LoTpTransmitFctPtrOfMmRom;  /**< Lower layer Tp transmit function pointers */
  PduR_TriggerTransmitFctPtrType UpIfTriggerTransmitFctPtrOfMmRom;  /**< Upper layer trigger transmit function pointers */
} PduR_MmRomType;

/**   \brief  type used in PduR_PartitionIdentifiers */
typedef struct sPduR_PartitionIdentifiersType
{
  PduR_PartitionSNVOfPartitionIdentifiersType PartitionSNVOfPartitionIdentifiers;
} PduR_PartitionIdentifiersType;

/**   \brief  type used in PduR_RmDestRom */
typedef struct sPduR_RmDestRomType
{
  PduR_PduLengthHandlingStrategyOfRmDestRomType PduLengthHandlingStrategyOfRmDestRom;  /**< The strategy how larger than configured If Pdus are handled. */
  PduR_RmGDestRomIdxOfRmDestRomType RmGDestRomIdxOfRmDestRom;  /**< the index of the 1:1 relation pointing to PduR_RmGDestRom */
  PduR_RmSrcRomIdxOfRmDestRomType RmSrcRomIdxOfRmDestRom;  /**< the index of the 1:1 relation pointing to PduR_RmSrcRom */
  PduR_RoutingTypeOfRmDestRomType RoutingTypeOfRmDestRom;  /**< Type of the Routing (API Forwarding, Gateway). */
} PduR_RmDestRomType;

/**   \brief  type used in PduR_RmDestRpgRam */
typedef struct sPduR_RmDestRpgRamType
{
  uint8 PduR_RmDestRpgRamNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RmDestRpgRamType;

/**   \brief  type used in PduR_RmDestRpgRom */
typedef struct sPduR_RmDestRpgRomType
{
  uint8 PduR_RmDestRpgRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RmDestRpgRomType;

/**   \brief  type used in PduR_RmGDestNto1InfoRam */
typedef struct sPduR_RmGDestNto1InfoRamType
{
  uint8 PduR_RmGDestNto1InfoRamNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RmGDestNto1InfoRamType;

/**   \brief  type used in PduR_RmGDestNto1InfoRom */
typedef struct sPduR_RmGDestNto1InfoRomType
{
  uint8 PduR_RmGDestNto1InfoRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RmGDestNto1InfoRomType;

/**   \brief  type used in PduR_RmGDestRom */
typedef struct sPduR_RmGDestRomType
{
  PduR_DestHndOfRmGDestRomType DestHndOfRmGDestRom;  /**< handle to be used as parameter for the StartOfReception, CopyRxData, Transmit or RxIndication function call. */
  PduR_DirectionOfRmGDestRomType DirectionOfRmGDestRom;  /**< Direction of this Pdu: Rx or Tx */
  PduR_MmRomIdxOfRmGDestRomType MmRomIdxOfRmGDestRom;  /**< the index of the 1:1 relation pointing to PduR_MmRom */
  PduR_PduLengthOfRmGDestRomType PduLengthOfRmGDestRom;  /**< Configured PduLength without the metadata. */
  PduR_RmDestRomIdxOfRmGDestRomType RmDestRomIdxOfRmGDestRom;  /**< the index of the 1:1 relation pointing to PduR_RmDestRom */
  PduR_TxIf2UpIdxOfRmGDestRomType TxIf2UpIdxOfRmGDestRom;  /**< TxIf2Up index. */
} PduR_RmGDestRomType;

/**   \brief  type used in PduR_RmSrcRom */
typedef struct sPduR_RmSrcRomType
{
  PduR_TpOfRmSrcRomType TpOfRmSrcRom;  /**< Is this Pdu a Tp Pdu. */
[!IF "$g_RmSrcHasTriggerField = 'true'"!][!//
  PduR_TriggerTransmitSupportedOfRmSrcRomType TriggerTransmitSupportedOfRmSrcRom;
[!ENDIF!][!//
[!IF "$g_RmSrcHasTxConfField = 'true'"!][!//
  PduR_TxConfirmationSupportedOfRmSrcRomType TxConfirmationSupportedOfRmSrcRom;
[!ENDIF!][!//
  PduR_DirectionOfRmSrcRomType DirectionOfRmSrcRom;  /**< Direction of this Pdu: Rx or Tx */
  PduR_MmRomIdxOfRmSrcRomType MmRomIdxOfRmSrcRom;  /**< the index of the 1:1 relation pointing to PduR_MmRom */
  PduR_RmDestRomStartIdxOfRmSrcRomType RmDestRomStartIdxOfRmSrcRom;  /**< the start index of the 1:n relation pointing to PduR_RmDestRom */
  PduR_SrcHndOfRmSrcRomType SrcHndOfRmSrcRom;  /**< handle to be used as parameter for the TxConfirmation or TriggerTransmit function call. */
} PduR_RmSrcRomType;

/**   \brief  type used in PduR_RpgExtIdRom */
typedef struct sPduR_RpgExtIdRomType
{
  uint8 PduR_RpgExtIdRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RpgExtIdRomType;

/**   \brief  type used in PduR_RpgRam */
typedef struct sPduR_RpgRamType
{
  uint8 PduR_RpgRamNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RpgRamType;

/**   \brief  type used in PduR_RpgRom */
typedef struct sPduR_RpgRomType
{
  uint8 PduR_RpgRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RpgRomType;

/**   \brief  type used in PduR_RxIf2Dest */
typedef struct sPduR_RxIf2DestType
{
  uint8 PduR_RxIf2DestNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RxIf2DestType;

/**   \brief  type used in PduR_RxTp2Dest */
typedef struct sPduR_RxTp2DestType
{
  uint8 PduR_RxTp2DestNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_RxTp2DestType;

/**   \brief  type used in PduR_RxTp2Src */
typedef struct sPduR_RxTp2SrcType
{
[!IF "num:i($g_RxTp2SrcCount) > 0"!][!//
  PduR_RmDestRomIdxOfRxTp2SrcType RmDestRomIdxOfRxTp2Src;  /**< the index of the 1:1 relation pointing to PduR_RmDestRom */
[!ELSE!][!//
  uint8 PduR_RxTp2SrcNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
[!ENDIF!][!//
} PduR_RxTp2SrcType;

/**   \brief  type used in PduR_SrcApplicationRom */
typedef struct sPduR_SrcApplicationRomType
{
  uint8 PduR_SrcApplicationRomNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_SrcApplicationRomType;

/**   \brief  type used in PduR_Tx2Lo */
typedef struct sPduR_Tx2LoType
{
  uint8 PduR_Tx2LoNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_Tx2LoType;

/**   \brief  type used in PduR_TxIf2Up */
typedef struct sPduR_TxIf2UpType
{
[!IF "$g_TxIf2UpMode = 'TABLE'"!][!//
  PduR_RmGDestRomIdxOfTxIf2UpType RmGDestRomIdxOfTxIf2Up;  /**< the index of the 1:1 relation pointing to PduR_RmGDestRom */
[!ELSE!][!//
  uint8 PduR_TxIf2UpNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
[!ENDIF!][!//
} PduR_TxIf2UpType;

/**   \brief  type used in PduR_TxTp2Src */
typedef struct sPduR_TxTp2SrcType
{
[!IF "$g_TxTp2SrcMode = 'TABLE'"!][!//
  PduR_RmGDestRomIdxOfTxTp2SrcType RmGDestRomIdxOfTxTp2Src;  /**< the index of the 1:1 relation pointing to PduR_RmGDestRom */
[!ELSE!][!//
  uint8 PduR_TxTp2SrcNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
[!ENDIF!][!//
} PduR_TxTp2SrcType;

/** 
  \}
*/ 

/** 
  \defgroup  PduRPCRootPointerTypes  PduR Root Pointer Types (PRE_COMPILE)
  \brief  These type definitions are used to point from the config root to symbol instances.
  \{
*/ 
/**   \brief  type used to point to PduR_ApplicationId2DestApplicationManagerRom */
typedef P2CONST(PduR_ApplicationId2DestApplicationManagerRomType, TYPEDEF, PDUR_CONST) PduR_ApplicationId2DestApplicationManagerRomPtrType;

/**   \brief  type used to point to PduR_BmTxBufferMetaDataArrayRam */
typedef P2VAR(PduR_BmTxBufferMetaDataArrayRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_BmTxBufferMetaDataArrayRamPtrType;

/**   \brief  type used to point to PduR_DestApplicationManagerRom */
typedef P2CONST(PduR_DestApplicationManagerRomType, TYPEDEF, PDUR_CONST) PduR_DestApplicationManagerRomPtrType;

/**   \brief  type used to point to PduR_ExclusiveAreaRom */
typedef P2CONST(PduR_ExclusiveAreaRomType, TYPEDEF, PDUR_CONST) PduR_ExclusiveAreaRomPtrType;

/**   \brief  type used to point to PduR_GeneralPropertiesRom */
typedef P2CONST(PduR_GeneralPropertiesRomType, TYPEDEF, PDUR_CONST) PduR_GeneralPropertiesRomPtrType;

/**   \brief  type used to point to PduR_InitializedRam */
typedef P2VAR(PduR_InitializedRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_InitializedRamPtrType;

/**   \brief  type used to point to PduR_InterfaceFifoQueueMetaDataArrayRam */
typedef P2VAR(PduR_InterfaceFifoQueueMetaDataArrayRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_InterfaceFifoQueueMetaDataArrayRamPtrType;

/**   \brief  type used to point to PduR_LockRom */
typedef P2CONST(PduR_LockRomType, TYPEDEF, PDUR_CONST) PduR_LockRomPtrType;

/**   \brief  type used to point to PduR_MmRom */
typedef P2CONST(PduR_MmRomType, TYPEDEF, PDUR_CONST) PduR_MmRomPtrType;

/**   \brief  type used to point to PduR_PartitionIdentifiers */
typedef P2CONST(PduR_PartitionIdentifiersType, TYPEDEF, PDUR_CONST) PduR_PartitionIdentifiersPtrType;

/**   \brief  type used to point to PduR_RmDestRom */
typedef P2CONST(PduR_RmDestRomType, TYPEDEF, PDUR_CONST) PduR_RmDestRomPtrType;

/**   \brief  type used to point to PduR_RmDestRpgRam */
typedef P2VAR(PduR_RmDestRpgRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_RmDestRpgRamPtrType;

/**   \brief  type used to point to PduR_RmDestRpgRom */
typedef P2CONST(PduR_RmDestRpgRomType, TYPEDEF, PDUR_CONST) PduR_RmDestRpgRomPtrType;

/**   \brief  type used to point to PduR_RmDestRpgRomInd */
typedef P2CONST(PduR_RmDestRpgRomIndType, TYPEDEF, PDUR_CONST) PduR_RmDestRpgRomIndPtrType;

/**   \brief  type used to point to PduR_RmGDestNto1InfoRam */
typedef P2VAR(PduR_RmGDestNto1InfoRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_RmGDestNto1InfoRamPtrType;

/**   \brief  type used to point to PduR_RmGDestNto1InfoRom */
typedef P2CONST(PduR_RmGDestNto1InfoRomType, TYPEDEF, PDUR_CONST) PduR_RmGDestNto1InfoRomPtrType;

/**   \brief  type used to point to PduR_RmGDestRom */
typedef P2CONST(PduR_RmGDestRomType, TYPEDEF, PDUR_CONST) PduR_RmGDestRomPtrType;

/**   \brief  type used to point to PduR_RmSrcRom */
typedef P2CONST(PduR_RmSrcRomType, TYPEDEF, PDUR_CONST) PduR_RmSrcRomPtrType;

/**   \brief  type used to point to PduR_RpgExtIdRom */
typedef P2CONST(PduR_RpgExtIdRomType, TYPEDEF, PDUR_CONST) PduR_RpgExtIdRomPtrType;

/**   \brief  type used to point to PduR_RpgRam */
typedef P2VAR(PduR_RpgRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_RpgRamPtrType;

/**   \brief  type used to point to PduR_RpgRom */
typedef P2CONST(PduR_RpgRomType, TYPEDEF, PDUR_CONST) PduR_RpgRomPtrType;

/**   \brief  type used to point to PduR_RxIf2Dest */
typedef P2CONST(PduR_RxIf2DestType, TYPEDEF, PDUR_CONST) PduR_RxIf2DestPtrType;

/**   \brief  type used to point to PduR_RxTp2Dest */
typedef P2CONST(PduR_RxTp2DestType, TYPEDEF, PDUR_CONST) PduR_RxTp2DestPtrType;

/**   \brief  type used to point to PduR_RxTp2Src */
typedef P2CONST(PduR_RxTp2SrcType, TYPEDEF, PDUR_CONST) PduR_RxTp2SrcPtrType;

/**   \brief  type used to point to PduR_SingleBufferMetaDataArrayRam */
typedef P2VAR(PduR_SingleBufferMetaDataArrayRamType, TYPEDEF, PDUR_VAR_NO_INIT) PduR_SingleBufferMetaDataArrayRamPtrType;

/**   \brief  type used to point to PduR_SrcApplicationRom */
typedef P2CONST(PduR_SrcApplicationRomType, TYPEDEF, PDUR_CONST) PduR_SrcApplicationRomPtrType;

/**   \brief  type used to point to PduR_Tx2Lo */
typedef P2CONST(PduR_Tx2LoType, TYPEDEF, PDUR_CONST) PduR_Tx2LoPtrType;

/**   \brief  type used to point to PduR_TxIf2Up */
typedef P2CONST(PduR_TxIf2UpType, TYPEDEF, PDUR_CONST) PduR_TxIf2UpPtrType;

/**   \brief  type used to point to PduR_TxTp2Src */
typedef P2CONST(PduR_TxTp2SrcType, TYPEDEF, PDUR_CONST) PduR_TxTp2SrcPtrType;

/** 
  \}
*/ 

/** 
  \defgroup  PduRPCPartitionRootPointer  PduR Partition Root Pointer (PRE_COMPILE)
  \brief  This type definitions are used for partition specific instance.
  \{
*/ 
/**   \brief  type used in PduR_PCPartitionConfig */
typedef struct sPduR_PCPartitionConfigType
{
  uint8 PduR_PCPartitionConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_PCPartitionConfigType;

/**   \brief  type used to point to PduR_PCPartitionConfig */
typedef P2CONST(PduR_PCPartitionConfigType, TYPEDEF, PDUR_CONST) PduR_PCPartitionConfigPtrType;

/** 
  \}
*/ 

/** 
  \defgroup  PduRPCRootValueTypes  PduR Root Value Types (PRE_COMPILE)
  \brief  These type definitions are used for value representations in root arrays.
  \{
*/ 
/**   \brief  type used in PduR_PCConfig */
typedef struct sPduR_PCConfigType
{
  uint8 PduR_PCConfigNeverUsed;  /**< dummy entry for the structure in the configuration variant precompile which is not used by the code. */
} PduR_PCConfigType;

typedef PduR_PCConfigType PduR_PBConfigType;  /**< A structure type is present for data in each configuration class. This typedef redefines the probably different name to the specified one. */

/** 
  \}
*/ 


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL COMPLEX DATA TYPES AND STRUCTURES
**********************************************************************************************************************/


/**********************************************************************************************************************
 * GLOBAL DATA PROTOTYPES
 *********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  PduR_ExclusiveAreaRom
**********************************************************************************************************************/
/** 
  \var    PduR_ExclusiveAreaRom
  \brief  PduR Exclusive Area Locks
  \details
  Element    Description
  Lock       Lock function
  Unlock     Unlock function
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_ExclusiveAreaRomType, PDUR_CONST) PduR_ExclusiveAreaRom[1];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  PduR_MmRom
**********************************************************************************************************************/
/** 
  \var    PduR_MmRom
  \brief  Module manager: Contains all function pointers of the bordering modules.
  \details
  Element                       Description
  LoIf                          Is the module a lower communication interface module.
  LoTp                          Is the module a lower transport protocol module.
  UpIf                          Is the module a upper communication interface module.
  UpTp                          Is the module a upper transport protocol module.
  LoTpCancelReceiveFctPtr       Lower layer cancel receive function pointers.
  LoIfCancelTransmitFctPtr      Lower layer cancel transmit function pointers.
  LoTpCancelTransmitFctPtr      Lower layer cancel transmit function pointers.
  LoTpChangeParameterFctPtr     lower layer change parameter function pointers to change e.g. BS or STmin..
  UpTpCopyRxDataFctPtr          Transport protocol CopyRxData function pointers
  UpTpCopyTxDataFctPtr          Transport protocol CopyTxData function pointers
  UpIfRxIndicationFctPtr        Upper layer communication interface Rx indication function pointers.
  UpIfTxConfirmationFctPtr      Upper layer communication interface Tx confimation function pointers
  UpTpStartOfReceptionFctPtr    Transport protocol StartOfReception function pointers
  UpTpTpRxIndicationFctPtr      Transport protocol TpRxIndication function pointers
  UpTpTpTxConfirmationFctPtr    Transport protocol TpTxConfimation function pointers
  LoIfTransmitFctPtr            Lower layer If transmit function pointers
  LoTpTransmitFctPtr            Lower layer Tp transmit function pointers
  UpIfTriggerTransmitFctPtr     Upper layer trigger transmit function pointers
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_MmRomType, PDUR_CONST) PduR_MmRom[[!"$g_MmRomCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  PduR_PartitionIdentifiers
**********************************************************************************************************************/
/** 
  \var    PduR_PartitionIdentifiers
  \brief  the partition context in Config
  \details
  Element         Description
  PartitionSNV
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_PartitionIdentifiersType, PDUR_CONST) PduR_PartitionIdentifiers[1];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  PduR_RmDestRom
**********************************************************************************************************************/
/** 
  \var    PduR_RmDestRom
  \brief  PduR RoutingPathManager destPdu Table
  \details
  Element                      Description
  PduLengthHandlingStrategy    The strategy how larger than configured If Pdus are handled.
  RmGDestRomIdx                the index of the 1:1 relation pointing to PduR_RmGDestRom
  RmSrcRomIdx                  the index of the 1:1 relation pointing to PduR_RmSrcRom
  RoutingType                  Type of the Routing (API Forwarding, Gateway).
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_RmDestRomType, PDUR_CONST) PduR_RmDestRom[[!"$g_RmDestCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  PduR_RmGDestRom
**********************************************************************************************************************/
/** 
  \var    PduR_RmGDestRom
  \brief  PduR RoutingPathManager global destPdu Table
  \details
  Element         Description
  DestHnd         handle to be used as parameter for the StartOfReception, CopyRxData, Transmit or RxIndication function call.
  Direction       Direction of this Pdu: Rx or Tx
  MmRomIdx        the index of the 1:1 relation pointing to PduR_MmRom
  PduLength       Configured PduLength without the metadata.
  RmDestRomIdx    the index of the 1:1 relation pointing to PduR_RmDestRom
  TxIf2UpIdx      TxIf2Up index.
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_RmGDestRomType, PDUR_CONST) PduR_RmGDestRom[[!"$g_RmGDestCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  PduR_RmSrcRom
**********************************************************************************************************************/
/** 
  \var    PduR_RmSrcRom
  \brief  PduR RoutiongManager SrcPdu Table
  \details
  Element              Description
  Tp                   Is this Pdu a Tp Pdu.
  Direction            Direction of this Pdu: Rx or Tx
  MmRomIdx             the index of the 1:1 relation pointing to PduR_MmRom
  RmDestRomStartIdx    the start index of the 1:n relation pointing to PduR_RmDestRom
  SrcHnd               handle to be used as parameter for the TxConfirmation or TriggerTransmit function call.
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_RmSrcRomType, PDUR_CONST) PduR_RmSrcRom[[!"$g_RmSrcCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!IF "num:i($g_RxTp2SrcCount) > 0"!][!//
/**********************************************************************************************************************
  PduR_RxTp2Src
**********************************************************************************************************************/
/** 
  \var    PduR_RxTp2Src
  \brief  This table contains all routing information to perform the ChangeParameter or CancelReceive handling. Used in ChangeParameter and CancelReceive APIs 	race SPEC-1024
  \details
  Element         Description
  RmDestRomIdx    the index of the 1:1 relation pointing to PduR_RmDestRom
*/ 
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_RxTp2SrcType, PDUR_CONST) PduR_RxTp2Src[[!"$g_RxTp2SrcCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

[!ENDIF!][!//
[!IF "$g_TxIf2UpMode = 'TABLE'"!][!//

/**********************************************************************************************************************
  PduR_TxIf2Up
**********************************************************************************************************************/
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_TxIf2UpType, PDUR_CONST) PduR_TxIf2Up[[!"$g_TxIf2UpCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//
[!IF "$g_TxTp2SrcMode = 'TABLE'"!][!//

/**********************************************************************************************************************
  PduR_TxTp2Src
**********************************************************************************************************************/
#define PDUR_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern CONST(PduR_TxTp2SrcType, PDUR_CONST) PduR_TxTp2Src[[!"$g_TxTp2SrcCount"!]];
#define PDUR_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  PduR_InitializedRam
**********************************************************************************************************************/
/** 
  \var    PduR_InitializedRam
  \brief  Initialized status of each partition the PduR runs on.
*/ 
#define PDUR_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
extern VAR(PduR_InitializedRamType, PDUR_VAR_NO_INIT) PduR_InitializedRam[1];
#define PDUR_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL DATA PROTOTYPES
**********************************************************************************************************************/


#define PDUR_START_SEC_VAR_CLEARED_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

#if(PDUR_USE_INIT_POINTER == STD_ON)
extern P2CONST(PduR_PBConfigType, PDUR_VAR_CLEARED, PDUR_PBCFG) PduR_ConfigDataPtr;
#endif

#define PDUR_STOP_SEC_VAR_CLEARED_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

#define PDUR_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

extern VAR(boolean, PDUR_VAR_NO_INIT) PduR_PreInitialized;

#define PDUR_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "PduR_MemMap.h"    /* PRQA S 5087 */        /* MD_MSR_MemMap */

/**********************************************************************************************************************
 * GLOBAL FUNCTION PROTOTYPES
 *********************************************************************************************************************/

/* VCA Disable RCH-21 : VCA_PDUR_FUNCTION_NOT_USED_AND_NO_ANALYSIS_ENTRY */

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL FUNCTION PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL SIZEOF INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/
#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSizeOfInlineFunctionPrototypes  SizeOf Inline Function Prototypes
  \brief  These inline functions are used to get SizeOf data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetSizeOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfBmTxBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSizeOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfExclusiveAreaRomType, PDUR_CODE) PduR_GetSizeOfExclusiveAreaRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfGeneralPropertiesRomType, PDUR_CODE) PduR_GetSizeOfGeneralPropertiesRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfInitializedRamType, PDUR_CODE) PduR_GetSizeOfInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfInterfaceFifoQueueMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfLockRomType, PDUR_CODE) PduR_GetSizeOfLockRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfMmRomType, PDUR_CODE) PduR_GetSizeOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfPartitionIdentifiersType, PDUR_CODE) PduR_GetSizeOfPartitionIdentifiers(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRomType, PDUR_CODE) PduR_GetSizeOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRamType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRomType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRomIndType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_GetSizeOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestNto1InfoRomType, PDUR_CODE) PduR_GetSizeOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestRomType, PDUR_CODE) PduR_GetSizeOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmSrcRomType, PDUR_CODE) PduR_GetSizeOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgExtIdRomType, PDUR_CODE) PduR_GetSizeOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgRamType, PDUR_CODE) PduR_GetSizeOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgRomType, PDUR_CODE) PduR_GetSizeOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxIf2DestType, PDUR_CODE) PduR_GetSizeOfRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxTp2DestType, PDUR_CODE) PduR_GetSizeOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxTp2SrcType, PDUR_CODE) PduR_GetSizeOfRxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfSingleBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfSrcApplicationRomType, PDUR_CODE) PduR_GetSizeOfSrcApplicationRom(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTx2LoType, PDUR_CODE) PduR_GetSizeOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTxIf2UpType, PDUR_CODE) PduR_GetSizeOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTxTp2SrcType, PDUR_CODE) PduR_GetSizeOfTxTp2Src(void);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/
#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetDataInlineFunctionPrototypes  Get Data Inline Function Prototypes
  \brief  These inline functions can be used to read CONST and VAR data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_IsDestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_IsInvalidHndOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PartitionConfigIdxOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetPartitionConfigIdxOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BmTxBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_LockFunctionType, PDUR_CODE) PduR_GetLockOfExclusiveAreaRom(PduR_ExclusiveAreaRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_LockFunctionType, PDUR_CODE) PduR_GetUnlockOfExclusiveAreaRom(PduR_ExclusiveAreaRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InitializedRamType, PDUR_CODE) PduR_IsInitializedRam(PduR_InitializedRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InterfaceFifoQueueMetaDataArrayRamType, PDUR_CODE) PduR_GetInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitFctPtrType, PDUR_CODE) PduR_GetLoIfCancelTransmitFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_LoIfOfMmRomType, PDUR_CODE) PduR_IsLoIfOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TransmitFctPtrType, PDUR_CODE) PduR_GetLoIfTransmitFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CancelReceiveFctPtrType, PDUR_CODE) PduR_GetLoTpCancelReceiveFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitFctPtrType, PDUR_CODE) PduR_GetLoTpCancelTransmitFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_ChangeParameterFctPtrType, PDUR_CODE) PduR_GetLoTpChangeParameterFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_LoTpOfMmRomType, PDUR_CODE) PduR_IsLoTpOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TransmitFctPtrType, PDUR_CODE) PduR_GetLoTpTransmitFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_UpIfOfMmRomType, PDUR_CODE) PduR_IsUpIfOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_IfRxIndicationType, PDUR_CODE) PduR_GetUpIfRxIndicationFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TriggerTransmitFctPtrType, PDUR_CODE) PduR_GetUpIfTriggerTransmitFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_IfTxConfirmationFctPtrType, PDUR_CODE) PduR_GetUpIfTxConfirmationFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CopyRxDataFctPtrType, PDUR_CODE) PduR_GetUpTpCopyRxDataFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CopyTxDataFctPtrType, PDUR_CODE) PduR_GetUpTpCopyTxDataFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_UpTpOfMmRomType, PDUR_CODE) PduR_IsUpTpOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_StartOfReceptionFctPtrType, PDUR_CODE) PduR_GetUpTpStartOfReceptionFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TpRxIndicationFctPtrType, PDUR_CODE) PduR_GetUpTpTpRxIndicationFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TpTxConfirmationFctPtrType, PDUR_CODE) PduR_GetUpTpTpTxConfirmationFctPtrOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PartitionSNVOfPartitionIdentifiersType, PDUR_CODE) PduR_GetPartitionSNVOfPartitionIdentifiers(PduR_PartitionIdentifiersIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PduLengthHandlingStrategyOfRmDestRomType, PDUR_CODE) PduR_GetPduLengthHandlingStrategyOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmDestRpgRomIdxOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomPartitionIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmDestRpgRomPartitionIdxOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomUsedOfRmDestRomType, PDUR_CODE) PduR_IsRmDestRpgRomUsedOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmGDestRomIdxOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RoutingTypeOfRmDestRomType, PDUR_CODE) PduR_GetRoutingTypeOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_EnabledCntOfRmDestRpgRamType, PDUR_CODE) PduR_GetEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InitialEnabledCntOfRmDestRpgRomType, PDUR_CODE) PduR_GetInitialEnabledCntOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmDestRpgRomType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomUsedOfRmDestRpgRomType, PDUR_CODE) PduR_IsRmDestRomUsedOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndType, PDUR_CODE) PduR_GetRmDestRpgRomInd(PduR_RmDestRpgRomIndIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_TransmissionActiveOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_IsTransmissionActiveOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_ExpectTxConfirmationOfRmGDestNto1InfoRomType, PDUR_CODE) PduR_IsExpectTxConfirmationOfRmGDestNto1InfoRom(PduR_RmGDestNto1InfoRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_DestHndOfRmGDestRomType, PDUR_CODE) PduR_GetDestHndOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DirectionOfRmGDestRomType, PDUR_CODE) PduR_GetDirectionOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_MmRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetMmRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PduLengthOfRmGDestRomType, PDUR_CODE) PduR_GetPduLengthOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmGDestNto1InfoRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomPartitionIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmGDestNto1InfoRomPartitionIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomUsedOfRmGDestRomType, PDUR_CODE) PduR_IsRmGDestNto1InfoRomUsedOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TxIf2UpIdxOfRmGDestRomType, PDUR_CODE) PduR_GetTxIf2UpIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DirectionOfRmSrcRomType, PDUR_CODE) PduR_GetDirectionOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_MmRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetMmRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomStartIdxOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomStartIdxOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_SrcHndOfRmSrcRomType, PDUR_CODE) PduR_GetSrcHndOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TpOfRmSrcRomType, PDUR_CODE) PduR_IsTpOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRpgExtIdRomType, PDUR_CODE) PduR_IsInvalidHndOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomIdxOfRpgExtIdRomType, PDUR_CODE) PduR_GetRpgRomIdxOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomPartitionIdxOfRpgExtIdRomType, PDUR_CODE) PduR_GetRpgRomPartitionIdxOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomUsedOfRpgExtIdRomType, PDUR_CODE) PduR_IsRpgRomUsedOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_EnabledOfRpgRamType, PDUR_CODE) PduR_IsEnabledOfRpgRam(PduR_RpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_EnabledAtInitOfRpgRomType, PDUR_CODE) PduR_IsEnabledAtInitOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndEndIdxOfRpgRomType, PDUR_CODE) PduR_GetRmDestRpgRomIndEndIdxOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndStartIdxOfRpgRomType, PDUR_CODE) PduR_GetRmDestRpgRomIndStartIdxOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndUsedOfRpgRomType, PDUR_CODE) PduR_IsRmDestRpgRomIndUsedOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxIf2DestType, PDUR_CODE) PduR_IsInvalidHndOfRxIf2Dest(PduR_RxIf2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxTp2DestType, PDUR_CODE) PduR_IsInvalidHndOfRxTp2Dest(PduR_RxTp2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxTp2SrcType, PDUR_CODE) PduR_IsInvalidHndOfRxTp2Src(PduR_RxTp2SrcIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRxTp2SrcType, PDUR_CODE) PduR_GetRmDestRomIdxOfRxTp2Src(PduR_RxTp2SrcIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_SingleBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTx2LoType, PDUR_CODE) PduR_IsInvalidHndOfTx2Lo(PduR_Tx2LoIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTxIf2UpType, PDUR_CODE) PduR_IsInvalidHndOfTxIf2Up(PduR_TxIf2UpIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTxTp2SrcType, PDUR_CODE) PduR_IsInvalidHndOfTxTp2Src(PduR_TxTp2SrcIterType Index);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetDeduplicatedInlineFunctionPrototypes  Get Deduplicated Inline Function Prototypes
  \brief  These inline functions  can be used to read deduplicated data elements.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_ConfigIdType, PDUR_CODE) PduR_GetConfigId(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InitializedIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetInitializedIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_InitializedPartitionIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetInitializedPartitionIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomEndIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetRmGDestRomEndIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomStartIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetRmGDestRomStartIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomUsedOfDestApplicationManagerRomType, PDUR_CODE) PduR_IsRmGDestRomUsedOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_SrcApplicationRomEndIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSrcApplicationRomEndIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_SrcApplicationRomStartIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSrcApplicationRomStartIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_SpinlockRetryCounterOfGeneralPropertiesRomType, PDUR_CODE) PduR_GetSpinlockRetryCounterOfGeneralPropertiesRom(PduR_GeneralPropertiesRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_ExclusiveAreaRomIdxOfLockRomType, PDUR_CODE) PduR_GetExclusiveAreaRomIdxOfLockRom(PduR_LockRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_ExclusiveAreaRomUsedOfLockRomType, PDUR_CODE) PduR_IsExclusiveAreaRomUsedOfLockRom(PduR_LockRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CancelReceiveSupportedOfMmRomType, PDUR_CODE) PduR_IsCancelReceiveSupportedOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_ChangeParameterSupportedOfMmRomType, PDUR_CODE) PduR_IsChangeParameterSupportedOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_IfCancelTransmitSupportedOfMmRomType, PDUR_CODE) PduR_IsIfCancelTransmitSupportedOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TpCancelTransmitSupportedOfMmRomType, PDUR_CODE) PduR_IsTpCancelTransmitSupportedOfMmRom(PduR_MmRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType, PDUR_CODE) PduR_GetPCPartitionConfigIdxOfPartitionIdentifiers(PduR_PartitionIdentifiersIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRPreTransmitCallbackOfRmDestRomType, PDUR_CODE) PduR_IsBswMPduRPreTransmitCallbackOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_QueuedOfRmDestRomType, PDUR_CODE) PduR_IsQueuedOfRmDestRom(PduR_RmDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_LockRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetLockRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_MetaDataLengthOfRmGDestRomType, PDUR_CODE) PduR_GetMetaDataLengthOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_PduRDestPduProcessingOfRmGDestRomType, PDUR_CODE) PduR_GetPduRDestPduProcessingOfRmGDestRom(PduR_RmGDestRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_IfOfRmSrcRomType, PDUR_CODE) PduR_IsIfOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_LockRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetLockRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomEndIdxOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomEndIdxOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomLengthOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomLengthOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TriggerTransmitSupportedOfRmSrcRomType, PDUR_CODE) PduR_IsTriggerTransmitSupportedOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TxConfirmationSupportedOfRmSrcRomType, PDUR_CODE) PduR_IsTxConfirmationSupportedOfRmSrcRom(PduR_RmSrcRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRRxIndicationCallbackOfRxIf2DestType, PDUR_CODE) PduR_IsBswMPduRRxIndicationCallbackOfRxIf2Dest(PduR_RxIf2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRxIf2DestType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRxIf2Dest(PduR_RxIf2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpRxIndicationCallbackOfRxTp2DestType, PDUR_CODE) PduR_IsBswMPduRTpRxIndicationCallbackOfRxTp2Dest(PduR_RxTp2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpStartOfReceptionCallbackOfRxTp2DestType, PDUR_CODE) PduR_IsBswMPduRTpStartOfReceptionCallbackOfRxTp2Dest(PduR_RxTp2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRxTp2DestType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRxTp2Dest(PduR_RxTp2DestIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomDestinationIdxOfSrcApplicationRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomDestinationIdxOfSrcApplicationRom(PduR_SrcApplicationRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomSourceIdxOfSrcApplicationRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomSourceIdxOfSrcApplicationRom(PduR_SrcApplicationRomIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTransmitCallbackOfTx2LoType, PDUR_CODE) PduR_IsBswMPduRTransmitCallbackOfTx2Lo(PduR_Tx2LoIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitUsedOfTx2LoType, PDUR_CODE) PduR_IsCancelTransmitUsedOfTx2Lo(PduR_Tx2LoIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfTx2LoType, PDUR_CODE) PduR_GetRmSrcRomIdxOfTx2Lo(PduR_Tx2LoIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTxConfirmationCallbackOfTxIf2UpType, PDUR_CODE) PduR_IsBswMPduRTxConfirmationCallbackOfTxIf2Up(PduR_TxIf2UpIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfTxIf2UpType, PDUR_CODE) PduR_GetRmGDestRomIdxOfTxIf2Up(PduR_TxIf2UpIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_TxConfirmationUsedOfTxIf2UpType, PDUR_CODE) PduR_IsTxConfirmationUsedOfTxIf2Up(PduR_TxIf2UpIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpTxConfirmationCallbackOfTxTp2SrcType, PDUR_CODE) PduR_IsBswMPduRTpTxConfirmationCallbackOfTxTp2Src(PduR_TxTp2SrcIterType Index);
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfTxTp2SrcType, PDUR_CODE) PduR_GetRmGDestRomIdxOfTxTp2Src(PduR_TxTp2SrcIterType Index);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSetDataInlineFunctionPrototypes  Set Data Inline Function Prototypes
  \brief  These inline functions can be used to write data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetInitializedRam(PduR_InitializedRamIterType Index, PduR_InitializedRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetTransmissionActiveOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_TransmissionActiveOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetEnabledOfRpgRam(PduR_RpgRamIterType Index, PduR_EnabledOfRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetAddressOfDataInlineFunctionPrototypes  Get Address Of Data Inline Function Prototypes
  \brief  These inline functions can be used to get the data by the address operator.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_BmTxBufferMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InitializedRamPtrType, PDUR_CODE) PduR_GetAddrInitializedRam(PduR_InitializedRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_InterfaceFifoQueueMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(PduR_SingleBufferMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCHasInlineFunctionPrototypes  Has Inline Function Prototypes
  \brief  These inline functions can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionConfigIdxOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasConfigId(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedPartitionIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomEndIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomStartIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomUsedOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomEndIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomStartIdxOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockOfExclusiveAreaRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUnlockOfExclusiveAreaRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasGeneralPropertiesRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSpinlockRetryCounterOfGeneralPropertiesRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomIdxOfLockRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomUsedOfLockRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasCancelReceiveSupportedOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasChangeParameterSupportedOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasIfCancelTransmitSupportedOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfCancelTransmitFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfTransmitFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpCancelReceiveFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpCancelTransmitFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpChangeParameterFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpTransmitFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTpCancelTransmitSupportedOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfRxIndicationFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfTriggerTransmitFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfTxConfirmationFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpCopyRxDataFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpCopyTxDataFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpStartOfReceptionFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpTpRxIndicationFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpTpTxConfirmationFctPtrOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionIdentifiers(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfigIdxOfPartitionIdentifiers(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionSNVOfPartitionIdentifiers(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRPreTransmitCallbackOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduLengthHandlingStrategyOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasQueuedOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIdxOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomPartitionIdxOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomUsedOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRoutingTypeOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledCntOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitialEnabledCntOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomUsedOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTransmissionActiveOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExpectTxConfirmationOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestHndOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDirectionOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMetaDataLengthOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduLengthOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduRDestPduProcessingOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomPartitionIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomUsedOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2UpIdxOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDirectionOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasIfOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomIdxOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomIdxOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomEndIdxOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomLengthOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomStartIdxOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcHndOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTpOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTriggerTransmitSupportedOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxConfirmationSupportedOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomIdxOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomPartitionIdxOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomUsedOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledAtInitOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndEndIdxOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndStartIdxOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndUsedOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRRxIndicationCallbackOfRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpRxIndicationCallbackOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpStartOfReceptionCallbackOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfApplicationId2DestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfDestApplicationManagerRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfExclusiveAreaRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfGeneralPropertiesRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfLockRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfMmRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfPartitionIdentifiers(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgExtIdRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxIf2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2Dest(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSrcApplicationRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomDestinationIdxOfSrcApplicationRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomSourceIdxOfSrcApplicationRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTransmitCallbackOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasCancelTransmitUsedOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfTx2Lo(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTxConfirmationCallbackOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxConfirmationUsedOfTxIf2Up(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpTxConfirmationCallbackOfTxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfTxTp2Src(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfigOfPCConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionIdentifiersOfPCConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfPartitionIdentifiersOfPCConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasApplicationId2DestApplicationManagerRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBmTxBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasConfigIdOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasGeneralPropertiesRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgExtIdRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxIf2DestOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2DestOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2SrcOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSingleBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfApplicationId2DestApplicationManagerRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfBmTxBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfDestApplicationManagerRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfExclusiveAreaRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfGeneralPropertiesRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInitializedRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfLockRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfMmRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomIndOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmSrcRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgExtIdRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxIf2DestOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2DestOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2SrcOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSingleBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSrcApplicationRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTx2LoOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxIf2UpOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxTp2SrcOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTx2LoOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2UpOfPCPartitionConfig(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxTp2SrcOfPCPartitionConfig(void);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCEsistsEnumInlineFunctionPrototypes  Esists Enum Inline Function Prototypes
  \brief  These inilne functions can be used to deactivate enumeration based code sequences if the enumeration value does not exist in the configuration data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsSINGLE_BUFFERQueueTypeOfRmBufferedIfPropertiesRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsFIFOQueueTypeOfRmBufferedIfPropertiesRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsSHORTENPduLengthHandlingStrategyOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsDISCARDPduLengthHandlingStrategyOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsIGNOREPduLengthHandlingStrategyOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsUNUSEDPduLengthHandlingStrategyOfRmDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsRXDirectionOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsTXDirectionOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsDEFERREDPduRDestPduProcessingOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsIMMEDIATEPduRDestPduProcessingOfRmGDestRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsRXDirectionOfRmSrcRom(void);
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsTXDirectionOfRmSrcRom(void);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCIncrementInlineFunctionPrototypes  Increment Inline Function Prototypes
  \brief  These inline functions can be used to increment VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCDecrementInlineFunctionPrototypes  Decrement Inline Function Prototypes
  \brief  These inline functions can be used to decrement VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCAddInlineFunctionPrototypes  Add Inline Function Prototypes
  \brief  These inline functions can be used to add VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSubstractInlineFunctionPrototypes  Substract Inline Function Prototypes
  \brief  These inline functions can be used to substract VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex);
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL SIZEOF INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL SIZEOF INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL INLINE FUNCTION PROTOTYPES
**********************************************************************************************************************/


/**********************************************************************************************************************
  GLOBAL INLINE FUNCTIONS
**********************************************************************************************************************/
/**********************************************************************************************************************
  CONFIGURATION CLASS: PRE_COMPILE
  SECTION: GLOBAL INLINE FUNCTIONS
**********************************************************************************************************************/
#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSizeOfInlineFunctions  PduR SizeOf Inline Functions (PRE_COMPILE)
  \brief  These inline functions are used to get SizeOf data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetSizeOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfApplicationId2DestApplicationManagerRomType) PduR_GetSizeOfApplicationId2DestApplicationManagerRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfBmTxBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfBmTxBufferMetaDataArrayRamType) PduR_GetSizeOfBmTxBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSizeOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfDestApplicationManagerRomType) PduR_GetSizeOfDestApplicationManagerRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfExclusiveAreaRomType, PDUR_CODE) PduR_GetSizeOfExclusiveAreaRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfExclusiveAreaRomType) PduR_GetSizeOfExclusiveAreaRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfGeneralPropertiesRomType, PDUR_CODE) PduR_GetSizeOfGeneralPropertiesRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfGeneralPropertiesRomType) PduR_GetSizeOfGeneralPropertiesRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfInitializedRamType, PDUR_CODE) PduR_GetSizeOfInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfInitializedRamType) PduR_GetSizeOfInitializedRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfInterfaceFifoQueueMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfInterfaceFifoQueueMetaDataArrayRamType) PduR_GetSizeOfInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfLockRomType, PDUR_CODE) PduR_GetSizeOfLockRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfLockRomType) PduR_GetSizeOfLockRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfMmRomType, PDUR_CODE) PduR_GetSizeOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfMmRomType) PduR_GetSizeOfMmRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfPartitionIdentifiersType, PDUR_CODE) PduR_GetSizeOfPartitionIdentifiers(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfPartitionIdentifiersType) PduR_GetSizeOfPartitionIdentifiersOfPCConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRomType, PDUR_CODE) PduR_GetSizeOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRmDestRomType) PduR_GetSizeOfRmDestRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRamType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRmDestRpgRamType) PduR_GetSizeOfRmDestRpgRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRomType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRmDestRpgRomType) PduR_GetSizeOfRmDestRpgRomOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmDestRpgRomIndType, PDUR_CODE) PduR_GetSizeOfRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRmDestRpgRomIndType) PduR_GetSizeOfRmDestRpgRomIndOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_GetSizeOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRmGDestNto1InfoRamType) PduR_GetSizeOfRmGDestNto1InfoRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestNto1InfoRomType, PDUR_CODE) PduR_GetSizeOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRmGDestNto1InfoRomType) PduR_GetSizeOfRmGDestNto1InfoRomOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmGDestRomType, PDUR_CODE) PduR_GetSizeOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRmGDestRomType) PduR_GetSizeOfRmGDestRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRmSrcRomType, PDUR_CODE) PduR_GetSizeOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRmSrcRomType) PduR_GetSizeOfRmSrcRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgExtIdRomType, PDUR_CODE) PduR_GetSizeOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRpgExtIdRomType) PduR_GetSizeOfRpgExtIdRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgRamType, PDUR_CODE) PduR_GetSizeOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRpgRamType) PduR_GetSizeOfRpgRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRpgRomType, PDUR_CODE) PduR_GetSizeOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfRpgRomType) PduR_GetSizeOfRpgRomOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxIf2DestType, PDUR_CODE) PduR_GetSizeOfRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRxIf2DestType) PduR_GetSizeOfRxIf2DestOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxTp2DestType, PDUR_CODE) PduR_GetSizeOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRxTp2DestType) PduR_GetSizeOfRxTp2DestOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfRxTp2SrcType, PDUR_CODE) PduR_GetSizeOfRxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfRxTp2SrcType) PduR_GetSizeOfRxTp2SrcOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfSingleBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSizeOfSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SizeOfSingleBufferMetaDataArrayRamType) PduR_GetSizeOfSingleBufferMetaDataArrayRamOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfSrcApplicationRomType, PDUR_CODE) PduR_GetSizeOfSrcApplicationRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfSrcApplicationRomType) PduR_GetSizeOfSrcApplicationRomOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTx2LoType, PDUR_CODE) PduR_GetSizeOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfTx2LoType) PduR_GetSizeOfTx2LoOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTxIf2UpType, PDUR_CODE) PduR_GetSizeOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfTxIf2UpType) PduR_GetSizeOfTxIf2UpOfPCPartitionConfig();
}
PDUR_LOCAL_INLINE FUNC(PduR_SizeOfTxTp2SrcType, PDUR_CODE) PduR_GetSizeOfTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (PduR_SizeOfTxTp2SrcType) PduR_GetSizeOfTxTp2SrcOfPCPartitionConfig();
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetDataInlineFunctions  PduR Get Data Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to read CONST and VAR data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_IsDestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_IsInvalidHndOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfApplicationId2DestApplicationManagerRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_PartitionConfigIdxOfApplicationId2DestApplicationManagerRomType, PDUR_CODE) PduR_GetPartitionConfigIdxOfApplicationId2DestApplicationManagerRom(PduR_ApplicationId2DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PartitionConfigIdxOfApplicationId2DestApplicationManagerRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_BmTxBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BmTxBufferMetaDataArrayRamType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_LockFunctionType, PDUR_CODE) PduR_GetLockOfExclusiveAreaRom(PduR_ExclusiveAreaRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LockFunctionType) (PduR_GetExclusiveAreaRomOfPCPartitionConfig()[(Index)].LockOfExclusiveAreaRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_LockFunctionType, PDUR_CODE) PduR_GetUnlockOfExclusiveAreaRom(PduR_ExclusiveAreaRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LockFunctionType) (PduR_GetExclusiveAreaRomOfPCPartitionConfig()[(Index)].UnlockOfExclusiveAreaRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_InitializedRamType, PDUR_CODE) PduR_IsInitializedRam(PduR_InitializedRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InitializedRamType) ((PduR_GetInitializedRamOfPCPartitionConfig(partitionIndex)[(Index)]) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InterfaceFifoQueueMetaDataArrayRamType, PDUR_CODE) PduR_GetInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InterfaceFifoQueueMetaDataArrayRamType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitFctPtrType, PDUR_CODE) PduR_GetLoIfCancelTransmitFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CancelTransmitFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoIfCancelTransmitFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_LoIfOfMmRomType, PDUR_CODE) PduR_IsLoIfOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LoIfOfMmRomType) ((PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoIfOfMmRom) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_TransmitFctPtrType, PDUR_CODE) PduR_GetLoIfTransmitFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TransmitFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoIfTransmitFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_CancelReceiveFctPtrType, PDUR_CODE) PduR_GetLoTpCancelReceiveFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CancelReceiveFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoTpCancelReceiveFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitFctPtrType, PDUR_CODE) PduR_GetLoTpCancelTransmitFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CancelTransmitFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoTpCancelTransmitFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_ChangeParameterFctPtrType, PDUR_CODE) PduR_GetLoTpChangeParameterFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ChangeParameterFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoTpChangeParameterFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_LoTpOfMmRomType, PDUR_CODE) PduR_IsLoTpOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LoTpOfMmRomType) ((PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoTpOfMmRom) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_TransmitFctPtrType, PDUR_CODE) PduR_GetLoTpTransmitFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TransmitFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].LoTpTransmitFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_UpIfOfMmRomType, PDUR_CODE) PduR_IsUpIfOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_UpIfOfMmRomType) ((PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpIfOfMmRom) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_IfRxIndicationType, PDUR_CODE) PduR_GetUpIfRxIndicationFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_IfRxIndicationType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpIfRxIndicationFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_TriggerTransmitFctPtrType, PDUR_CODE) PduR_GetUpIfTriggerTransmitFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TriggerTransmitFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpIfTriggerTransmitFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_IfTxConfirmationFctPtrType, PDUR_CODE) PduR_GetUpIfTxConfirmationFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_IfTxConfirmationFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpIfTxConfirmationFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_CopyRxDataFctPtrType, PDUR_CODE) PduR_GetUpTpCopyRxDataFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CopyRxDataFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpCopyRxDataFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_CopyTxDataFctPtrType, PDUR_CODE) PduR_GetUpTpCopyTxDataFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CopyTxDataFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpCopyTxDataFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_UpTpOfMmRomType, PDUR_CODE) PduR_IsUpTpOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_UpTpOfMmRomType) ((PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpOfMmRom) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_StartOfReceptionFctPtrType, PDUR_CODE) PduR_GetUpTpStartOfReceptionFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_StartOfReceptionFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpStartOfReceptionFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_TpRxIndicationFctPtrType, PDUR_CODE) PduR_GetUpTpTpRxIndicationFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TpRxIndicationFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpTpRxIndicationFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_TpTxConfirmationFctPtrType, PDUR_CODE) PduR_GetUpTpTpTxConfirmationFctPtrOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TpTxConfirmationFctPtrType) (PduR_GetMmRomOfPCPartitionConfig()[(Index)].UpTpTpTxConfirmationFctPtrOfMmRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_PartitionSNVOfPartitionIdentifiersType, PDUR_CODE) PduR_GetPartitionSNVOfPartitionIdentifiers(PduR_PartitionIdentifiersIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PartitionSNVOfPartitionIdentifiersType) (PduR_GetPartitionIdentifiersOfPCConfig()[(Index)].PartitionSNVOfPartitionIdentifiers);
}
PDUR_LOCAL_INLINE FUNC(PduR_PduLengthHandlingStrategyOfRmDestRomType, PDUR_CODE) PduR_GetPduLengthHandlingStrategyOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PduLengthHandlingStrategyOfRmDestRomType) (PduR_GetRmDestRomOfPCPartitionConfig()[(Index)].PduLengthHandlingStrategyOfRmDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmDestRpgRomIdxOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomIdxOfRmDestRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomPartitionIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmDestRpgRomPartitionIdxOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomPartitionIdxOfRmDestRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomUsedOfRmDestRomType, PDUR_CODE) PduR_IsRmDestRpgRomUsedOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomUsedOfRmDestRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmGDestRomIdxOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomIdxOfRmDestRomType) (PduR_GetRmDestRomOfPCPartitionConfig()[(Index)].RmGDestRomIdxOfRmDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRmDestRomType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmSrcRomIdxOfRmDestRomType) (PduR_GetRmDestRomOfPCPartitionConfig()[(Index)].RmSrcRomIdxOfRmDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RoutingTypeOfRmDestRomType, PDUR_CODE) PduR_GetRoutingTypeOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RoutingTypeOfRmDestRomType) (PduR_GetRmDestRomOfPCPartitionConfig()[(Index)].RoutingTypeOfRmDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_EnabledCntOfRmDestRpgRamType, PDUR_CODE) PduR_GetEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_EnabledCntOfRmDestRpgRamType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_InitialEnabledCntOfRmDestRpgRomType, PDUR_CODE) PduR_GetInitialEnabledCntOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InitialEnabledCntOfRmDestRpgRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmDestRpgRomType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomIdxOfRmDestRpgRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomUsedOfRmDestRpgRomType, PDUR_CODE) PduR_IsRmDestRomUsedOfRmDestRpgRom(PduR_RmDestRpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomUsedOfRmDestRpgRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndType, PDUR_CODE) PduR_GetRmDestRpgRomInd(PduR_RmDestRpgRomIndIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomIndType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomIdxOfRmGDestNto1InfoRamType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_TransmissionActiveOfRmGDestNto1InfoRamType, PDUR_CODE) PduR_IsTransmissionActiveOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TransmissionActiveOfRmGDestNto1InfoRamType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_ExpectTxConfirmationOfRmGDestNto1InfoRomType, PDUR_CODE) PduR_IsExpectTxConfirmationOfRmGDestNto1InfoRom(PduR_RmGDestNto1InfoRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ExpectTxConfirmationOfRmGDestNto1InfoRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_DestHndOfRmGDestRomType, PDUR_CODE) PduR_GetDestHndOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestHndOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].DestHndOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_DirectionOfRmGDestRomType, PDUR_CODE) PduR_GetDirectionOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DirectionOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].DirectionOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_MmRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetMmRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_MmRomIdxOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].MmRomIdxOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_PduLengthOfRmGDestRomType, PDUR_CODE) PduR_GetPduLengthOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PduLengthOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].PduLengthOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmDestRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomIdxOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].RmDestRomIdxOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmGDestNto1InfoRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestNto1InfoRomIdxOfRmGDestRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomPartitionIdxOfRmGDestRomType, PDUR_CODE) PduR_GetRmGDestNto1InfoRomPartitionIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestNto1InfoRomPartitionIdxOfRmGDestRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestNto1InfoRomUsedOfRmGDestRomType, PDUR_CODE) PduR_IsRmGDestNto1InfoRomUsedOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestNto1InfoRomUsedOfRmGDestRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_TxIf2UpIdxOfRmGDestRomType, PDUR_CODE) PduR_GetTxIf2UpIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TxIf2UpIdxOfRmGDestRomType) (PduR_GetRmGDestRomOfPCPartitionConfig()[(Index)].TxIf2UpIdxOfRmGDestRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_DirectionOfRmSrcRomType, PDUR_CODE) PduR_GetDirectionOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DirectionOfRmSrcRomType) (PduR_GetRmSrcRomOfPCPartitionConfig()[(Index)].DirectionOfRmSrcRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_MmRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetMmRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_MmRomIdxOfRmSrcRomType) (PduR_GetRmSrcRomOfPCPartitionConfig()[(Index)].MmRomIdxOfRmSrcRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomStartIdxOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomStartIdxOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomStartIdxOfRmSrcRomType) (PduR_GetRmSrcRomOfPCPartitionConfig()[(Index)].RmDestRomStartIdxOfRmSrcRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_SrcHndOfRmSrcRomType, PDUR_CODE) PduR_GetSrcHndOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SrcHndOfRmSrcRomType) (PduR_GetRmSrcRomOfPCPartitionConfig()[(Index)].SrcHndOfRmSrcRom);
}
PDUR_LOCAL_INLINE FUNC(PduR_TpOfRmSrcRomType, PDUR_CODE) PduR_IsTpOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TpOfRmSrcRomType) ((PduR_GetRmSrcRomOfPCPartitionConfig()[(Index)].TpOfRmSrcRom) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRpgExtIdRomType, PDUR_CODE) PduR_IsInvalidHndOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfRpgExtIdRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomIdxOfRpgExtIdRomType, PDUR_CODE) PduR_GetRpgRomIdxOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RpgRomIdxOfRpgExtIdRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomPartitionIdxOfRpgExtIdRomType, PDUR_CODE) PduR_GetRpgRomPartitionIdxOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RpgRomPartitionIdxOfRpgExtIdRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RpgRomUsedOfRpgExtIdRomType, PDUR_CODE) PduR_IsRpgRomUsedOfRpgExtIdRom(PduR_RpgExtIdRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RpgRomUsedOfRpgExtIdRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_EnabledOfRpgRamType, PDUR_CODE) PduR_IsEnabledOfRpgRam(PduR_RpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_EnabledOfRpgRamType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_EnabledAtInitOfRpgRomType, PDUR_CODE) PduR_IsEnabledAtInitOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_EnabledAtInitOfRpgRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndEndIdxOfRpgRomType, PDUR_CODE) PduR_GetRmDestRpgRomIndEndIdxOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomIndEndIdxOfRpgRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndStartIdxOfRpgRomType, PDUR_CODE) PduR_GetRmDestRpgRomIndStartIdxOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomIndStartIdxOfRpgRomType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRpgRomIndUsedOfRpgRomType, PDUR_CODE) PduR_IsRmDestRpgRomIndUsedOfRpgRom(PduR_RpgRomIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRpgRomIndUsedOfRpgRomType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxIf2DestType, PDUR_CODE) PduR_IsInvalidHndOfRxIf2Dest(PduR_RxIf2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfRxIf2DestType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxTp2DestType, PDUR_CODE) PduR_IsInvalidHndOfRxTp2Dest(PduR_RxTp2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfRxTp2DestType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfRxTp2SrcType, PDUR_CODE) PduR_IsInvalidHndOfRxTp2Src(PduR_RxTp2SrcIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfRxTp2SrcType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomIdxOfRxTp2SrcType, PDUR_CODE) PduR_GetRmDestRomIdxOfRxTp2Src(PduR_RxTp2SrcIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
[!IF "num:i($g_RxTp2SrcCount) > 0"!][!//
  return (PduR_RmDestRomIdxOfRxTp2SrcType) (PduR_GetRxTp2SrcOfPCPartitionConfig()[(Index)].RmDestRomIdxOfRxTp2Src);
[!ELSE!][!//
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomIdxOfRxTp2SrcType) 0u;
[!ENDIF!][!//
}
PDUR_LOCAL_INLINE FUNC(PduR_SingleBufferMetaDataArrayRamType, PDUR_CODE) PduR_GetSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SingleBufferMetaDataArrayRamType) (0u);
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTx2LoType, PDUR_CODE) PduR_IsInvalidHndOfTx2Lo(PduR_Tx2LoIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfTx2LoType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTxIf2UpType, PDUR_CODE) PduR_IsInvalidHndOfTxIf2Up(PduR_TxIf2UpIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfTxIf2UpType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_InvalidHndOfTxTp2SrcType, PDUR_CODE) PduR_IsInvalidHndOfTxTp2Src(PduR_TxTp2SrcIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InvalidHndOfTxTp2SrcType) ((FALSE) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetDeduplicatedInlineFunctions  PduR Get Deduplicated Inline Functions (PRE_COMPILE)
  \brief  These inline functions  can be used to read deduplicated data elements.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_ConfigIdType, PDUR_CODE) PduR_GetConfigId(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ConfigIdType) PduR_GetConfigIdOfPCPartitionConfig(partitionIndex);
}
PDUR_LOCAL_INLINE FUNC(PduR_InitializedIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetInitializedIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InitializedIdxOfDestApplicationManagerRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_InitializedPartitionIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetInitializedPartitionIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InitializedPartitionIdxOfDestApplicationManagerRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomEndIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetRmGDestRomEndIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomEndIdxOfDestApplicationManagerRomType) [!"$g_RmGDestCount"!]u;
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomStartIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetRmGDestRomStartIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomStartIdxOfDestApplicationManagerRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomUsedOfDestApplicationManagerRomType, PDUR_CODE) PduR_IsRmGDestRomUsedOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomUsedOfDestApplicationManagerRomType) (((TRUE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_SrcApplicationRomEndIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSrcApplicationRomEndIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SrcApplicationRomEndIdxOfDestApplicationManagerRomType) 1u;
}
PDUR_LOCAL_INLINE FUNC(PduR_SrcApplicationRomStartIdxOfDestApplicationManagerRomType, PDUR_CODE) PduR_GetSrcApplicationRomStartIdxOfDestApplicationManagerRom(PduR_DestApplicationManagerRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SrcApplicationRomStartIdxOfDestApplicationManagerRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_SpinlockRetryCounterOfGeneralPropertiesRomType, PDUR_CODE) PduR_GetSpinlockRetryCounterOfGeneralPropertiesRom(PduR_GeneralPropertiesRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SpinlockRetryCounterOfGeneralPropertiesRomType) [!"$g_SpinlockRetry"!]u;
}
PDUR_LOCAL_INLINE FUNC(PduR_ExclusiveAreaRomIdxOfLockRomType, PDUR_CODE) PduR_GetExclusiveAreaRomIdxOfLockRom(PduR_LockRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ExclusiveAreaRomIdxOfLockRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_ExclusiveAreaRomUsedOfLockRomType, PDUR_CODE) PduR_IsExclusiveAreaRomUsedOfLockRom(PduR_LockRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ExclusiveAreaRomUsedOfLockRomType) (((TRUE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_CancelReceiveSupportedOfMmRomType, PDUR_CODE) PduR_IsCancelReceiveSupportedOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CancelReceiveSupportedOfMmRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_ChangeParameterSupportedOfMmRomType, PDUR_CODE) PduR_IsChangeParameterSupportedOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_ChangeParameterSupportedOfMmRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_IfCancelTransmitSupportedOfMmRomType, PDUR_CODE) PduR_IsIfCancelTransmitSupportedOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_IfCancelTransmitSupportedOfMmRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_TpCancelTransmitSupportedOfMmRomType, PDUR_CODE) PduR_IsTpCancelTransmitSupportedOfMmRom(PduR_MmRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TpCancelTransmitSupportedOfMmRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType, PDUR_CODE) PduR_GetPCPartitionConfigIdxOfPartitionIdentifiers(PduR_PartitionIdentifiersIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PCPartitionConfigIdxOfPartitionIdentifiersType) ((PduR_PCPartitionConfigIdxOfPartitionIdentifiersType)((Index)));
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRPreTransmitCallbackOfRmDestRomType, PDUR_CODE) PduR_IsBswMPduRPreTransmitCallbackOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRPreTransmitCallbackOfRmDestRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_QueuedOfRmDestRomType, PDUR_CODE) PduR_IsQueuedOfRmDestRom(PduR_RmDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_QueuedOfRmDestRomType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomIdxOfRmGDestRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_LockRomIdxOfRmGDestRomType, PDUR_CODE) PduR_GetLockRomIdxOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LockRomIdxOfRmGDestRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_MetaDataLengthOfRmGDestRomType, PDUR_CODE) PduR_GetMetaDataLengthOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_MetaDataLengthOfRmGDestRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_PduRDestPduProcessingOfRmGDestRomType, PDUR_CODE) PduR_GetPduRDestPduProcessingOfRmGDestRom(PduR_RmGDestRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_PduRDestPduProcessingOfRmGDestRomType) PDUR_IMMEDIATE_PDURDESTPDUPROCESSINGOFRMGDESTROM;
}
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomIdxOfRmSrcRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_IfOfRmSrcRomType, PDUR_CODE) PduR_IsIfOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_IfOfRmSrcRomType) (((!(PduR_IsTpOfRmSrcRom(Index)))) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_LockRomIdxOfRmSrcRomType, PDUR_CODE) PduR_GetLockRomIdxOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_LockRomIdxOfRmSrcRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomEndIdxOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomEndIdxOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomEndIdxOfRmSrcRomType) ((PduR_RmDestRomEndIdxOfRmSrcRomType)((PduR_GetRmDestRomStartIdxOfRmSrcRom(Index) + 1u)));
}
PDUR_LOCAL_INLINE FUNC(PduR_RmDestRomLengthOfRmSrcRomType, PDUR_CODE) PduR_GetRmDestRomLengthOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmDestRomLengthOfRmSrcRomType) 1u;
}
PDUR_LOCAL_INLINE FUNC(PduR_TriggerTransmitSupportedOfRmSrcRomType, PDUR_CODE) PduR_IsTriggerTransmitSupportedOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TriggerTransmitSupportedOfRmSrcRomType) [!"$g_RmSrcTrigExpr"!];  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_TxConfirmationSupportedOfRmSrcRomType, PDUR_CODE) PduR_IsTxConfirmationSupportedOfRmSrcRom(PduR_RmSrcRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TxConfirmationSupportedOfRmSrcRomType) [!"$g_RmSrcConfExpr"!];  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRRxIndicationCallbackOfRxIf2DestType, PDUR_CODE) PduR_IsBswMPduRRxIndicationCallbackOfRxIf2Dest(PduR_RxIf2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRRxIndicationCallbackOfRxIf2DestType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRxIf2DestType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRxIf2Dest(PduR_RxIf2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmSrcRomIdxOfRxIf2DestType) ((PduR_RmSrcRomIdxOfRxIf2DestType)((Index)));
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpRxIndicationCallbackOfRxTp2DestType, PDUR_CODE) PduR_IsBswMPduRTpRxIndicationCallbackOfRxTp2Dest(PduR_RxTp2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRTpRxIndicationCallbackOfRxTp2DestType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpStartOfReceptionCallbackOfRxTp2DestType, PDUR_CODE) PduR_IsBswMPduRTpStartOfReceptionCallbackOfRxTp2Dest(PduR_RxTp2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRTpStartOfReceptionCallbackOfRxTp2DestType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfRxTp2DestType, PDUR_CODE) PduR_GetRmSrcRomIdxOfRxTp2Dest(PduR_RxTp2DestIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmSrcRomIdxOfRxTp2DestType) [!"$g_RxTp2DestExpr"!];
}
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomDestinationIdxOfSrcApplicationRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomDestinationIdxOfSrcApplicationRom(PduR_SrcApplicationRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomDestinationIdxOfSrcApplicationRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_DestApplicationManagerRomSourceIdxOfSrcApplicationRomType, PDUR_CODE) PduR_GetDestApplicationManagerRomSourceIdxOfSrcApplicationRom(PduR_SrcApplicationRomIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_DestApplicationManagerRomSourceIdxOfSrcApplicationRomType) 0u;
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTransmitCallbackOfTx2LoType, PDUR_CODE) PduR_IsBswMPduRTransmitCallbackOfTx2Lo(PduR_Tx2LoIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRTransmitCallbackOfTx2LoType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_CancelTransmitUsedOfTx2LoType, PDUR_CODE) PduR_IsCancelTransmitUsedOfTx2Lo(PduR_Tx2LoIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_CancelTransmitUsedOfTx2LoType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmSrcRomIdxOfTx2LoType, PDUR_CODE) PduR_GetRmSrcRomIdxOfTx2Lo(PduR_Tx2LoIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmSrcRomIdxOfTx2LoType) [!"$g_Tx2LoExpr"!];
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTxConfirmationCallbackOfTxIf2UpType, PDUR_CODE) PduR_IsBswMPduRTxConfirmationCallbackOfTxIf2Up(PduR_TxIf2UpIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRTxConfirmationCallbackOfTxIf2UpType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfTxIf2UpType, PDUR_CODE) PduR_GetRmGDestRomIdxOfTxIf2Up(PduR_TxIf2UpIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomIdxOfTxIf2UpType) [!"$g_TxIf2UpExpr"!];
}
PDUR_LOCAL_INLINE FUNC(PduR_TxConfirmationUsedOfTxIf2UpType, PDUR_CODE) PduR_IsTxConfirmationUsedOfTxIf2Up(PduR_TxIf2UpIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_TxConfirmationUsedOfTxIf2UpType) [!"$g_TxIfConfExpr"!];  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_BswMPduRTpTxConfirmationCallbackOfTxTp2SrcType, PDUR_CODE) PduR_IsBswMPduRTpTxConfirmationCallbackOfTxTp2Src(PduR_TxTp2SrcIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BswMPduRTpTxConfirmationCallbackOfTxTp2SrcType) (((FALSE)) != FALSE);  /* PRQA S 2995, 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(PduR_RmGDestRomIdxOfTxTp2SrcType, PDUR_CODE) PduR_GetRmGDestRomIdxOfTxTp2Src(PduR_TxTp2SrcIterType Index)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_RmGDestRomIdxOfTxTp2SrcType) [!"$g_TxTp2SrcExpr"!];
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSetDataInlineFunctions  PduR Set Data Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to write data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetInitializedRam(PduR_InitializedRamIterType Index, PduR_InitializedRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PduR_GetInitializedRamOfPCPartitionConfig(partitionIndex)[(Index)] = (Value);
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetTransmissionActiveOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_TransmissionActiveOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetEnabledOfRpgRam(PduR_RpgRamIterType Index, PduR_EnabledOfRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SetSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCGetAddressOfDataInlineFunctions  PduR Get Address Of Data Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to get the data by the address operator.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(PduR_BmTxBufferMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_BmTxBufferMetaDataArrayRamPtrType) (NULL_PTR);
}
PDUR_LOCAL_INLINE FUNC(PduR_InitializedRamPtrType, PDUR_CODE) PduR_GetAddrInitializedRam(PduR_InitializedRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InitializedRamPtrType) (&(PduR_GetInitializedRamOfPCPartitionConfig(partitionIndex)[(Index)]));
}
PDUR_LOCAL_INLINE FUNC(PduR_InterfaceFifoQueueMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_InterfaceFifoQueueMetaDataArrayRamPtrType) (NULL_PTR);
}
PDUR_LOCAL_INLINE FUNC(PduR_SingleBufferMetaDataArrayRamPtrType, PDUR_CODE) PduR_GetAddrSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  return (PduR_SingleBufferMetaDataArrayRamPtrType) (NULL_PTR);
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCHasInlineFunctions  PduR Has Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to detect at runtime a deactivated piece of information. TRUE in the CONFIGURATION_VARIANT PRE-COMPILE, TRUE or FALSE in the CONFIGURATION_VARIANT POST-BUILD.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomUsedOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionConfigIdxOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasConfigId(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedPartitionIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomEndIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomStartIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomUsedOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomEndIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomStartIdxOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockOfExclusiveAreaRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUnlockOfExclusiveAreaRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasGeneralPropertiesRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSpinlockRetryCounterOfGeneralPropertiesRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomIdxOfLockRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomUsedOfLockRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasCancelReceiveSupportedOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasChangeParameterSupportedOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasIfCancelTransmitSupportedOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfCancelTransmitFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoIfTransmitFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpCancelReceiveFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpCancelTransmitFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpChangeParameterFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLoTpTransmitFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTpCancelTransmitSupportedOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfRxIndicationFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfTriggerTransmitFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpIfTxConfirmationFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpCopyRxDataFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpCopyTxDataFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpStartOfReceptionFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpTpRxIndicationFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasUpTpTpTxConfirmationFctPtrOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionIdentifiers(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfigIdxOfPartitionIdentifiers(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionSNVOfPartitionIdentifiers(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRPreTransmitCallbackOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduLengthHandlingStrategyOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasQueuedOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIdxOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomPartitionIdxOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomUsedOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRoutingTypeOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledCntOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitialEnabledCntOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomUsedOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTransmissionActiveOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExpectTxConfirmationOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestHndOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDirectionOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMetaDataLengthOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduLengthOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPduRDestPduProcessingOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomPartitionIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomUsedOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2UpIdxOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomIdxOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDirectionOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasIfOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomIdxOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomIdxOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomEndIdxOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomLengthOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomStartIdxOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcHndOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTpOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTriggerTransmitSupportedOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxConfirmationSupportedOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomIdxOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomPartitionIdxOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomUsedOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasEnabledAtInitOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndEndIdxOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndStartIdxOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndUsedOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxIf2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRRxIndicationCallbackOfRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxIf2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxIf2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpRxIndicationCallbackOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpStartOfReceptionCallbackOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfRxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomIdxOfRxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfApplicationId2DestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfBmTxBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfDestApplicationManagerRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfExclusiveAreaRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfGeneralPropertiesRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInitializedRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInterfaceFifoQueueMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfLockRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfMmRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfPartitionIdentifiers(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomInd(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgExtIdRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxIf2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2Dest(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSingleBufferMetaDataArrayRam(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSrcApplicationRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomDestinationIdxOfSrcApplicationRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomSourceIdxOfSrcApplicationRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTx2Lo = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTransmitCallbackOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTx2Lo = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasCancelTransmitUsedOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTx2Lo = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomIdxOfTx2Lo(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTx2Lo = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxIf2Up = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTxConfirmationCallbackOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxIf2Up = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxIf2Up = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxConfirmationUsedOfTxIf2Up(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxIf2Up = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBswMPduRTpTxConfirmationCallbackOfTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInvalidHndOfTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomIdxOfTxTp2Src(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfigOfPCConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPartitionIdentifiersOfPCConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfPartitionIdentifiersOfPCConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasApplicationId2DestApplicationManagerRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasBmTxBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasConfigIdOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasDestApplicationManagerRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasExclusiveAreaRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasGeneralPropertiesRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInitializedRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasLockRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasMmRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomIndOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmDestRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestNto1InfoRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmGDestRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRmSrcRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgExtIdRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxIf2DestOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxIf2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2DestOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Dest = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasRxTp2SrcOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwRxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSingleBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfApplicationId2DestApplicationManagerRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfBmTxBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfDestApplicationManagerRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfExclusiveAreaRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfGeneralPropertiesRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInitializedRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfInterfaceFifoQueueMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfLockRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfMmRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomIndOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmDestRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestNto1InfoRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmGDestRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRmSrcRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgExtIdRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRpgRomOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxIf2DestOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2DestOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfRxTp2SrcOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSingleBufferMetaDataArrayRamOfPCPartitionConfig(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfSrcApplicationRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTx2LoOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxIf2UpOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSizeOfTxTp2SrcOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasSrcApplicationRomOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTx2LoOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTx2Lo = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxIf2UpOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxIf2Up = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_HasTxTp2SrcOfPCPartitionConfig(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) ([!IF "$g_SwTxTp2Src = 'STD_ON'"!]TRUE[!ELSE!]FALSE[!ENDIF!] != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCEsistsEnumInlineFunctions  PduR Esists Enum Inline Functions (PRE_COMPILE)
  \brief  These inilne functions can be used to deactivate enumeration based code sequences if the enumeration value does not exist in the configuration data.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsSINGLE_BUFFERQueueTypeOfRmBufferedIfPropertiesRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsFIFOQueueTypeOfRmBufferedIfPropertiesRom(PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */ /* lint -e{438} */
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsSHORTENPduLengthHandlingStrategyOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsDISCARDPduLengthHandlingStrategyOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsIGNOREPduLengthHandlingStrategyOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsUNUSEDPduLengthHandlingStrategyOfRmDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsRXDirectionOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsTXDirectionOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsDEFERREDPduRDestPduProcessingOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (FALSE != FALSE);   /* PRQA S 2996 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsIMMEDIATEPduRDestPduProcessingOfRmGDestRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsRXDirectionOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
PDUR_LOCAL_INLINE FUNC(boolean, PDUR_CODE) PduR_ExistsTXDirectionOfRmSrcRom(void)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  return (boolean) (TRUE != FALSE);   /* PRQA S 2995 */  /* MD_MSR_ConstantCondition */
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCIncrementInlineFunctions  PduR Increment Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to increment VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_IncSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCDecrementInlineFunctions  PduR Decrement Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to decrement VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_DecSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCAddInlineFunctions  PduR Add Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to add VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_AddSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

#define PDUR_START_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/** 
  \defgroup  PduRPCSubstractInlineFunctions  PduR Substract Inline Functions (PRE_COMPILE)
  \brief  These inline functions can be used to substract VAR data with numerical nature.
  \{
*/ 
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubBmTxBufferMetaDataArrayRam(PduR_BmTxBufferMetaDataArrayRamIterType Index, PduR_BmTxBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubInterfaceFifoQueueMetaDataArrayRam(PduR_InterfaceFifoQueueMetaDataArrayRamIterType Index, PduR_InterfaceFifoQueueMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubEnabledCntOfRmDestRpgRam(PduR_RmDestRpgRamIterType Index, PduR_EnabledCntOfRmDestRpgRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubRmDestRomIdxOfRmGDestNto1InfoRam(PduR_RmGDestNto1InfoRamIterType Index, PduR_RmDestRomIdxOfRmGDestNto1InfoRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
PDUR_LOCAL_INLINE FUNC(void, PDUR_CODE) PduR_SubSingleBufferMetaDataArrayRam(PduR_SingleBufferMetaDataArrayRamIterType Index, PduR_SingleBufferMetaDataArrayRamType Value, PduR_PCPartitionConfigIdxOfPartitionIdentifiersType partitionIndex)  /* PRQA S 3219 */  /* MD_MSR_Unreachable */
{
  PDUR_DUMMY_STATEMENT(Index);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(Value);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  PDUR_DUMMY_STATEMENT(partitionIndex);  /* PRQA S 3112, 1338, 2983 */  /* MD_MSR_DummyStmt */       /* lint -e{438} */
  
}
/** 
  \}
*/ 

#define PDUR_STOP_SEC_CODE
/*lint -save -esym(961, 19.1) */
#include "PduR_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */


/**********************************************************************************************************************
  CONFIGURATION CLASS: LINK
  SECTION: GLOBAL INLINE FUNCTIONS
**********************************************************************************************************************/

/**********************************************************************************************************************
  CONFIGURATION CLASS: POST_BUILD
  SECTION: GLOBAL INLINE FUNCTIONS
**********************************************************************************************************************/


/* VCA Enable : VCA_PDUR_FUNCTION_NOT_USED_AND_NO_ANALYSIS_ENTRY */

#endif  /* PDUR_LCFG_H */
/**********************************************************************************************************************
 * END OF FILE: PduR_Lcfg.h
 *********************************************************************************************************************/

