#if !defined (CANNM_CFG_H)
# define CANNM_CFG_H

#include "ComStack_Types.h"
#include "NmStack_Types.h"

#define CANNM_NUMBER_OF_CANNM_CHANNELS                                                             0u







#define CANNM_BUS_LOAD_REDUCTION_ENABLED                                                           STD_OFF
#define CANNM_IMMEDIATE_TXCONF_ENABLED                                                             STD_OFF
#define CANNM_USER_DATA_ENABLED                                                                    STD_OFF
#define CANNM_PASSIVE_MODE_ENABLED                                                                 STD_OFF
#define CANNM_VERSION_INFO_API                                                                     STD_OFF
#define CANNM_DISABLE_TX_ERR_REPORT                                                                STD_OFF
#define CANNM_PDU_RX_INDICATION_ENABLED                                                            STD_OFF
#define CANNM_STATE_CHANGE_IND_ENABLED                                                             STD_OFF
#define CANNM_REMOTE_SLEEP_IND_ENABLED                                                             STD_OFF
#define CANNM_BUS_SYNCHRONIZATION_ENABLED                                                          STD_OFF
#define CANNM_COM_USER_DATA_SUPPORT                                                                STD_OFF
#define CANNM_COORDINATOR_SYNC_SUPPORT                                                             STD_OFF
#define CANNM_RUNTIME_MEASUREMENT_SUPPORT                                                          STD_OFF
#define CANNM_RUNTIME_ERROR_REPORT                                                                 STD_ON
#define CANNM_PDUR_CANNM_TXCONFIRMATION                                                            STD_OFF
#define CANNM_CAR_WUP_RX_FEATURE_ENABLED                                                           STD_OFF
#define CANNM_CAR_WUP_FILTER_FEATURE_ENABLED                                                       STD_OFF
#define CANNM_IMMEDIATE_NM_TX_FEATURE_ENABLED                                                      STD_OFF
#define CANNM_ACTIVE_WUP_BIT_FEATURE_ENABLED                                                       STD_OFF
#define CANNM_PN_FEATURE_ENABLED                        STD_OFF
#define CANNM_PN_ERA_CALC_FEATURE_ENABLED               STD_OFF
#define CANNM_PN_EIRA_CALC_FEATURE_ENABLED              STD_OFF
#define CANNM_PN_TX_TIMEOUT_EXCEPTION_FEATURE_ENABLED   STD_OFF
#define CANNM_BUSNM_SPECIFIC_PDU_RX_INDICATION_ENABLED                                             STD_OFF
#define CANNM_ALLOW_TRIGGERED_MSG_TRANSMISSION                                                     STD_OFF

#define CANNM_SYNC_SHUTDOWN_FEATURE_TX_ENABLED          STD_OFF
#define CANNM_SYNC_SHUTDOWN_FEATURE_RX_ENABLED          STD_OFF
#define CANNM_PNSR_MSG_TIMEOUT_TICK_EQ_ONE              STD_OFF
#define CANNM_PNC_ID_COUNTING_START_FROM_PNC_VECTOR     STD_OFF

#define CANNM_EXPECTED_GENERATOR_COMPATIBILITY_VERSION  0x1200u

#define CANNM_INVALID_CHANNEL  0xFFu

#define CANNM_PDU_OFF          0xFFu
#define CANNM_PDU_BYTE_0       0x00u
#define CANNM_PDU_BYTE_1       0x01u

#if ( CANNM_PN_EIRA_CALC_FEATURE_ENABLED == STD_ON ) || ( CANNM_PN_ERA_CALC_FEATURE_ENABLED == STD_ON )
# define CANNM_PN_CALC_FEATURE_ENABLED
#endif

#if defined (CANNM_ISDEF_PNEIRACALCENABLED)
#else
# define CANNM_ISDEF_PNEIRACALCENABLED                     STD_ON
#endif

#if defined (CANNM_ISDEF_PNINFOLENGTH)
#else
# define CANNM_ISDEF_PNINFOLENGTH                          STD_ON
#endif

#define CANNM_CANIF_RANGE_CONFIG_DLC_CHECK

#ifndef CANNM_DEV_ERROR_DETECT
#define CANNM_DEV_ERROR_DETECT                                                                     STD_ON
#endif
#ifndef CANNM_DEV_ERROR_REPORT
#define CANNM_DEV_ERROR_REPORT                                                                     STD_ON
#endif
#ifndef CANNM_USE_DUMMY_STATEMENT
#define CANNM_USE_DUMMY_STATEMENT                                                                  STD_ON
#endif
#ifndef CANNM_DUMMY_STATEMENT
#define CANNM_DUMMY_STATEMENT(v)                                                                   (v)=(v)
#endif
#ifndef CANNM_DUMMY_STATEMENT_CONST
#define CANNM_DUMMY_STATEMENT_CONST(v)                                                             (void)(v)
#endif
#ifndef CANNM_ATOMIC_BIT_ACCESS_IN_BITFIELD
#define CANNM_ATOMIC_BIT_ACCESS_IN_BITFIELD                                                        STD_OFF
#endif
#ifndef CANNM_ATOMIC_VARIABLE_ACCESS
#define CANNM_ATOMIC_VARIABLE_ACCESS                                                               32u
#endif
#ifndef CANNM_PROCESSOR_TONGXIN_THA6206
#define CANNM_PROCESSOR_TONGXIN_THA6206
#endif
#ifndef CANNM_COMP_LLVMHIGHTEC
#define CANNM_COMP_LLVMHIGHTEC
#endif
#ifndef CANNM_GEN_GENERATOR_MSR
#define CANNM_GEN_GENERATOR_MSR
#endif
#ifndef CANNM_CPUTYPE_BITORDER_LSB2MSB
#define CANNM_CPUTYPE_BITORDER_LSB2MSB
#endif
#ifndef CANNM_CONFIGURATION_VARIANT_PRECOMPILE
#define CANNM_CONFIGURATION_VARIANT_PRECOMPILE 1
#endif
#ifndef CANNM_CONFIGURATION_VARIANT_LINKTIME
#define CANNM_CONFIGURATION_VARIANT_LINKTIME 2
#endif
#ifndef CANNM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE
#define CANNM_CONFIGURATION_VARIANT_POSTBUILD_LOADABLE 3
#endif
#ifndef CANNM_CONFIGURATION_VARIANT
#define CANNM_CONFIGURATION_VARIANT CANNM_CONFIGURATION_VARIANT_PRECOMPILE
#endif
#ifndef CANNM_POSTBUILD_VARIANT_SUPPORT
#define CANNM_POSTBUILD_VARIANT_SUPPORT STD_OFF
#endif

/* CSL data presence */
#define CANNM_CHANNELCONFIG                                                                        STD_OFF
#define CANNM_ACTIVEPNCCOORDINATORCHANNELOFCHANNELCONFIG                                            STD_OFF
#define CANNM_ACTIVEWAKEUPBITENABLEDOFCHANNELCONFIG                                                STD_OFF
#define CANNM_ALLMESSAGESKEEPAWAKEOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_BUSLOADREDUCTIONACTIVEOFCHANNELCONFIG                                                STD_OFF
#define CANNM_CARWAKEUPBITMASKOFCHANNELCONFIG                                                      STD_OFF
#define CANNM_CARWAKEUPBYTEPOSITIONOFCHANNELCONFIG                                                 STD_OFF
#define CANNM_CARWAKEUPFILTERENABLEDOFCHANNELCONFIG                                                STD_OFF
#define CANNM_CARWAKEUPFILTERNODEIDOFCHANNELCONFIG                                                 STD_OFF
#define CANNM_CARWAKEUPRXENABLEDOFCHANNELCONFIG                                                    STD_OFF
#define CANNM_CHANNELIDOFCHANNELCONFIG                                                             STD_OFF
#define CANNM_COMCONTROLENABLEDOFCHANNELCONFIG                                                     STD_OFF
#define CANNM_CRIBITALWAYSENABLEDOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_ERRORWAITBUSSLEEPTIMEOFCHANNELCONFIG                                                  STD_OFF
#define CANNM_IMMEDIATENMCYCLETIMEOFCHANNELCONFIG                                                  STD_OFF
#define CANNM_IMMEDIATENMTRANSMISSIONSOFCHANNELCONFIG                                              STD_OFF
#define CANNM_IMMEDIATERESTARTENABLEDOFCHANNELCONFIG                                               STD_OFF
#define CANNM_MSGCYCLETIMEOFCHANNELCONFIG                                                          STD_OFF
#define CANNM_MSGTIMEOUTTIMEOFCHANNELCONFIG                                                        STD_OFF
#define CANNM_NODEDETECTIONENABLEDOFCHANNELCONFIG                                                  STD_OFF
#define CANNM_NODEIDENABLEDOFCHANNELCONFIG                                                         STD_OFF
#define CANNM_PDUCBVPOSITIONOFCHANNELCONFIG                                                        STD_OFF
#define CANNM_PDUNIDPOSITIONOFCHANNELCONFIG                                                        STD_OFF
#define CANNM_PNCALLTXTIMEOUTEXCEPTIONOFCHANNELCONFIG                                               STD_OFF
#define CANNM_PNERACALCENABLEDOFCHANNELCONFIG                                                       STD_OFF
#define CANNM_PNERARXPDUIDOFCHANNELCONFIG                                                           STD_OFF
#define CANNM_PNHANDLEMULTIPLENETWORKREQUESTOFCHANNELCONFIG                                         STD_OFF
#define CANNM_REMOTESLEEPINDTIMEOFCHANNELCONFIG                                                    STD_OFF
#define CANNM_REPEATMESSAGETIMEOFCHANNELCONFIG                                                     STD_OFF
#define CANNM_REPEATMSGINDENABLEDOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_RETRYFIRSTMESSAGEREQUESTOFCHANNELCONFIG                                              STD_OFF
#define CANNM_SYNCHRONIZEDPNCSHUTDOWNENABLEDOFCHANNELCONFIG                                         STD_OFF
#define CANNM_TIMEOUTTIMEOFCHANNELCONFIG                                                           STD_OFF
#define CANNM_WAITBUSSLEEPTIMEOFCHANNELCONFIG                                                      STD_OFF
#define CANNM_COMMSTATE                                                                            STD_OFF
#define CANNM_COORDREADYTOSLEEPSTATE                                                               STD_OFF
#define CANNM_FINALMAGICNUMBER                                                                      STD_OFF
#define CANNM_GENERATORCOMPATIBILITYVERSION                                                         STD_OFF
#define CANNM_IMMEDIATENMMSGCOUNT                                                                  STD_OFF
#define CANNM_IMMEDIATERESTARTFAILED                                                               STD_OFF
#define CANNM_INITDATAHASHCODE                                                                      STD_OFF
#define CANNM_MODULEINITIALIZED                                                                    STD_ON
#define CANNM_MSGCONFIRMATIONFLAG                                                                  STD_OFF
#define CANNM_MSGINDICATIONFLAG                                                                    STD_OFF
#define CANNM_MSGREQUEST                                                                           STD_OFF
#define CANNM_MSGTIMEOUTTIMER                                                                      STD_OFF
#define CANNM_MSGTIMER                                                                             STD_OFF
#define CANNM_NETWORKRESTARTFLAG                                                                   STD_OFF
#define CANNM_NMSTATE                                                                              STD_OFF
#define CANNM_PBCHANNELCONFIG                                                                      STD_OFF
#define CANNM_ALLOWTRIGGEREDMSGTRANSMISSIONOFPBCHANNELCONFIG                                       STD_OFF
#define CANNM_MSGCYCLEOFFSETOFPBCHANNELCONFIG                                                      STD_OFF
#define CANNM_MSGREDUCEDTIMEOFPBCHANNELCONFIG                                                      STD_OFF
#define CANNM_NODEIDOFPBCHANNELCONFIG                                                              STD_OFF
#define CANNM_PNENABLEDOFPBCHANNELCONFIG                                                            STD_OFF
#define CANNM_RXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                                 STD_OFF
#define CANNM_RXMESSAGEDATALENGTHOFPBCHANNELCONFIG                                                 STD_OFF
#define CANNM_RXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_RXMESSAGEDATAUSEDOFPBCHANNELCONFIG                                                   STD_OFF
#define CANNM_RXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                                STD_OFF
#define CANNM_RXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_RXMESSAGEDATA_CARWAKEUPBYTEIDXOFPBCHANNELCONFIG                                      STD_OFF
#define CANNM_RXMESSAGEDATA_CARWAKEUPBYTEUSEDOFPBCHANNELCONFIG                                     STD_OFF
#define CANNM_RXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                                STD_OFF
#define CANNM_RXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_RXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                        STD_OFF
#define CANNM_RXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG                                        STD_OFF
#define CANNM_RXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                      STD_OFF
#define CANNM_RXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_TXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                                 STD_OFF
#define CANNM_TXMESSAGEDATALENGTHOFPBCHANNELCONFIG                                                 STD_OFF
#define CANNM_TXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_TXMESSAGEDATAUSEDOFPBCHANNELCONFIG                                                   STD_OFF
#define CANNM_TXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                                STD_OFF
#define CANNM_TXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_TXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                                STD_OFF
#define CANNM_TXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG                                               STD_OFF
#define CANNM_TXMESSAGEDATA_PNFILTERMASKENDIDXOFPBCHANNELCONFIG                                     STD_OFF
#define CANNM_TXMESSAGEDATA_PNFILTERMASKSTARTIDXOFPBCHANNELCONFIG                                   STD_OFF
#define CANNM_TXMESSAGEDATA_PNFILTERMASKUSEDOFPBCHANNELCONFIG                                       STD_OFF
#define CANNM_TXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                        STD_OFF
#define CANNM_TXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG                                        STD_OFF
#define CANNM_TXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                      STD_OFF
#define CANNM_TXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_TXPDUIDOFPBCHANNELCONFIG                                                             STD_OFF
#define CANNM_TXUSERDATAPDUIDOFPBCHANNELCONFIG                                                     STD_OFF
#define CANNM_PBPNCCLUSTERCONFIGEXT                                                                 STD_OFF
#define CANNM_PDUIDTOCHINDEX                                                                        STD_OFF
#define CANNM_PNCLUSTERREQ                                                                          STD_OFF
#define CANNM_PNCLUSTERREQEXT                                                                       STD_OFF
#define CANNM_PNCLUSTERREQEXTNEW                                                                    STD_OFF
#define CANNM_PNCLUSTERREQNEW                                                                       STD_OFF
#define CANNM_PNCLUSTERRESETTIMER                                                                   STD_OFF
#define CANNM_PNCLUSTERRESETTIMEREXT                                                                STD_OFF
#define CANNM_PNEIRACALCENABLED                                                                     STD_OFF
#define CANNM_PNEIRARXPDUID                                                                         STD_OFF
#define CANNM_PNINFOBYTECONFIG                                                                      STD_OFF
#define CANNM_PNCLUSTERRESETTIMERENDIDXOFPNINFOBYTECONFIG                                           STD_OFF
#define CANNM_PNCLUSTERRESETTIMERSTARTIDXOFPNINFOBYTECONFIG                                         STD_OFF
#define CANNM_PNCLUSTERRESETTIMERUSEDOFPNINFOBYTECONFIG                                             STD_OFF
#define CANNM_PNFILTERMASKOFPNINFOBYTECONFIG                                                        STD_OFF
#define CANNM_PNINFOLENGTH                                                                          STD_OFF
#define CANNM_PNINFOOFFSET                                                                          STD_OFF
#define CANNM_PNMESSAGEFILTERDEACTIVATIONINDICATED                                                  STD_OFF
#define CANNM_PNMESSAGEFILTERENABLED                                                                STD_OFF
#define CANNM_PNRESETTIME                                                                           STD_OFF
#define CANNM_PNSYNCSHUTDOWNERRORREACTIONENABLED                                                    STD_OFF
#define CANNM_PNSYNCSHUTDOWNMESSAGETIMEOUTTIME                                                      STD_OFF
#define CANNM_PNSYNCSHUTDOWNRETRANSMISSIONDURATION                                                  STD_OFF
#define CANNM_PNSRMESSAGETRANSMISSIONONGOING                                                        STD_OFF
#define CANNM_REMOTESLEEPINDSTATE                                                                  STD_OFF
#define CANNM_REMOTESLEEPTIMER                                                                     STD_OFF
#define CANNM_REPEATMSGBITINDFLAG                                                                  STD_OFF
#define CANNM_REPEATMSGREQFLAG                                                                     STD_OFF
#define CANNM_REPEATMSGTIMER                                                                       STD_OFF
#define CANNM_RETRYFIRSTMESSAGEREQUESTFLAG                                                         STD_OFF
#define CANNM_RXMESSAGEDATA                                                                        STD_OFF
#define CANNM_SIZEOFCHANNELCONFIG                                                                  STD_OFF
#define CANNM_SIZEOFCOMMSTATE                                                                      STD_OFF
#define CANNM_SIZEOFCOORDREADYTOSLEEPSTATE                                                         STD_OFF
#define CANNM_SIZEOFIMMEDIATENMMSGCOUNT                                                            STD_OFF
#define CANNM_SIZEOFIMMEDIATERESTARTFAILED                                                         STD_OFF
#define CANNM_SIZEOFMSGCONFIRMATIONFLAG                                                            STD_OFF
#define CANNM_SIZEOFMSGINDICATIONFLAG                                                              STD_OFF
#define CANNM_SIZEOFMSGREQUEST                                                                     STD_OFF
#define CANNM_SIZEOFMSGTIMEOUTTIMER                                                                STD_OFF
#define CANNM_SIZEOFMSGTIMER                                                                       STD_OFF
#define CANNM_SIZEOFNETWORKRESTARTFLAG                                                             STD_OFF
#define CANNM_SIZEOFNMSTATE                                                                        STD_OFF
#define CANNM_SIZEOFPBCHANNELCONFIG                                                                STD_OFF
#define CANNM_SIZEOFPBPNCCLUSTERCONFIGEXT                                                           STD_OFF
#define CANNM_SIZEOFPDUIDTOCHINDEX                                                                  STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQ                                                                    STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQEXT                                                                 STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQEXTNEW                                                              STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQNEW                                                                 STD_OFF
#define CANNM_SIZEOFPNINFOBYTECONFIG                                                                STD_OFF
#define CANNM_SIZEOFPNMESSAGEFILTERDEACTIVATIONINDICATED                                            STD_OFF
#define CANNM_SIZEOFPNMESSAGEFILTERENABLED                                                          STD_OFF
#define CANNM_SIZEOFPNSRMESSAGETRANSMISSIONONGOING                                                  STD_OFF
#define CANNM_SIZEOFREMOTESLEEPINDSTATE                                                            STD_OFF
#define CANNM_SIZEOFREMOTESLEEPTIMER                                                               STD_OFF
#define CANNM_SIZEOFREPEATMSGBITINDFLAG                                                            STD_OFF
#define CANNM_SIZEOFREPEATMSGREQFLAG                                                               STD_OFF
#define CANNM_SIZEOFREPEATMSGTIMER                                                                 STD_OFF
#define CANNM_SIZEOFRETRYFIRSTMESSAGEREQUESTFLAG                                                   STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQ                                                              STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQEXT                                                           STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQNEW                                                           STD_OFF
#define CANNM_SIZEOFSYSTONMCHIND                                                                   STD_ON
#define CANNM_SIZEOFTIMEOUTTIMER                                                                   STD_OFF
#define CANNM_SIZEOFTXCONTROLSTATE                                                                 STD_OFF
#define CANNM_SIZEOFTXCONTROLSTATEREQUEST                                                          STD_OFF
#define CANNM_SIZEOFTXMESSAGEDATA                                                                  STD_OFF
#define CANNM_SIZEOFWAITBUSSLEEPTIMER                                                              STD_OFF
#define CANNM_SYNCPNCSHUTDOWNREQ                                                                    STD_OFF
#define CANNM_SYNCPNCSHUTDOWNREQEXT                                                                 STD_OFF
#define CANNM_SYNCPNCSHUTDOWNREQNEW                                                                 STD_OFF
#define CANNM_SYSTONMCHIND                                                                         STD_ON
#define CANNM_TIMEOUTTIMER                                                                         STD_OFF
#define CANNM_TXCONTROLSTATE                                                                       STD_OFF
#define CANNM_TXCONTROLSTATEREQUEST                                                                STD_OFF
#define CANNM_TXMESSAGEDATA                                                                        STD_OFF
#define CANNM_WAITBUSSLEEPTIMER                                                                    STD_OFF
#define CANNM_PCCONFIG                                                                              STD_ON
#define CANNM_CHANNELCONFIGOFPCCONFIG                                                              STD_OFF
#define CANNM_COMMSTATEOFPCCONFIG                                                                  STD_OFF
#define CANNM_COORDREADYTOSLEEPSTATEOFPCCONFIG                                                     STD_OFF
#define CANNM_FINALMAGICNUMBEROFPCCONFIG                                                            STD_OFF
#define CANNM_GENERATORCOMPATIBILITYVERSIONOFPCCONFIG                                               STD_OFF
#define CANNM_INITDATAHASHCODEOFPCCONFIG                                                            STD_OFF
#define CANNM_MODULEINITIALIZEDOFPCCONFIG                                                          STD_ON
#define CANNM_MSGCONFIRMATIONFLAGOFPCCONFIG                                                        STD_OFF
#define CANNM_MSGINDICATIONFLAGOFPCCONFIG                                                          STD_OFF
#define CANNM_MSGREQUESTOFPCCONFIG                                                                 STD_OFF
#define CANNM_MSGTIMEOUTTIMEROFPCCONFIG                                                            STD_OFF
#define CANNM_MSGTIMEROFPCCONFIG                                                                   STD_OFF
#define CANNM_NETWORKRESTARTFLAGOFPCCONFIG                                                         STD_OFF
#define CANNM_NMSTATEOFPCCONFIG                                                                    STD_OFF
#define CANNM_PBCHANNELCONFIGOFPCCONFIG                                                            STD_OFF
#define CANNM_PNEIRACALCENABLEDOFPCCONFIG                                                           STD_OFF
#define CANNM_PNEIRARXPDUIDOFPCCONFIG                                                               STD_OFF
#define CANNM_PNINFOLENGTHOFPCCONFIG                                                                STD_OFF
#define CANNM_PNINFOOFFSETOFPCCONFIG                                                                STD_OFF
#define CANNM_PNRESETTIMEOFPCCONFIG                                                                 STD_OFF
#define CANNM_PNSYNCSHUTDOWNERRORREACTIONENABLEDOFPCCONFIG                                          STD_OFF
#define CANNM_PNSYNCSHUTDOWNMESSAGETIMEOUTTIMEOFPCCONFIG                                            STD_OFF
#define CANNM_PNSYNCSHUTDOWNRETRANSMISSIONDURATIONOFPCCONFIG                                        STD_OFF
#define CANNM_REPEATMSGTIMEROFPCCONFIG                                                             STD_OFF
#define CANNM_RXMESSAGEDATAOFPCCONFIG                                                              STD_OFF
#define CANNM_SIZEOFCHANNELCONFIGOFPCCONFIG                                                        STD_OFF
#define CANNM_SIZEOFCOMMSTATEOFPCCONFIG                                                            STD_OFF
#define CANNM_SIZEOFCOORDREADYTOSLEEPSTATEOFPCCONFIG                                               STD_OFF
#define CANNM_SIZEOFIMMEDIATENMMSGCOUNTOFPCCONFIG                                                  STD_OFF
#define CANNM_SIZEOFIMMEDIATERESTARTFAILEDOFPCCONFIG                                               STD_OFF
#define CANNM_SIZEOFMSGCONFIRMATIONFLAGOFPCCONFIG                                                  STD_OFF
#define CANNM_SIZEOFMSGINDICATIONFLAGOFPCCONFIG                                                    STD_OFF
#define CANNM_SIZEOFMSGREQUESTOFPCCONFIG                                                           STD_OFF
#define CANNM_SIZEOFMSGTIMEOUTTIMEROFPCCONFIG                                                      STD_OFF
#define CANNM_SIZEOFMSGTIMEROFPCCONFIG                                                             STD_OFF
#define CANNM_SIZEOFNETWORKRESTARTFLAGOFPCCONFIG                                                   STD_OFF
#define CANNM_SIZEOFNMSTATEOFPCCONFIG                                                              STD_OFF
#define CANNM_SIZEOFPBCHANNELCONFIGOFPCCONFIG                                                      STD_OFF
#define CANNM_SIZEOFPBPNCCLUSTERCONFIGEXTOFPCCONFIG                                                 STD_OFF
#define CANNM_SIZEOFPDUIDTOCHINDEXOFPCCONFIG                                                        STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQEXTNEWOFPCCONFIG                                                    STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQEXTOFPCCONFIG                                                       STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQNEWOFPCCONFIG                                                       STD_OFF
#define CANNM_SIZEOFPNCLUSTERREQOFPCCONFIG                                                          STD_OFF
#define CANNM_SIZEOFPNINFOBYTECONFIGOFPCCONFIG                                                      STD_OFF
#define CANNM_SIZEOFPNMESSAGEFILTERDEACTIVATIONINDICATEDOFPCCONFIG                                  STD_OFF
#define CANNM_SIZEOFPNMESSAGEFILTERENABLEDOFPCCONFIG                                                STD_OFF
#define CANNM_SIZEOFPNSRMESSAGETRANSMISSIONONGOINGOFPCCONFIG                                        STD_OFF
#define CANNM_SIZEOFREMOTESLEEPINDSTATEOFPCCONFIG                                                  STD_OFF
#define CANNM_SIZEOFREMOTESLEEPTIMEROFPCCONFIG                                                     STD_OFF
#define CANNM_SIZEOFREPEATMSGBITINDFLAGOFPCCONFIG                                                  STD_OFF
#define CANNM_SIZEOFREPEATMSGREQFLAGOFPCCONFIG                                                     STD_OFF
#define CANNM_SIZEOFREPEATMSGTIMEROFPCCONFIG                                                       STD_OFF
#define CANNM_SIZEOFRETRYFIRSTMESSAGEREQUESTFLAGOFPCCONFIG                                         STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQEXTOFPCCONFIG                                                 STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQNEWOFPCCONFIG                                                 STD_OFF
#define CANNM_SIZEOFSYNCPNCSHUTDOWNREQOFPCCONFIG                                                    STD_OFF
#define CANNM_SIZEOFSYSTONMCHINDOFPCCONFIG                                                         STD_ON
#define CANNM_SIZEOFTIMEOUTTIMEROFPCCONFIG                                                         STD_OFF
#define CANNM_SIZEOFTXCONTROLSTATEOFPCCONFIG                                                       STD_OFF
#define CANNM_SIZEOFTXCONTROLSTATEREQUESTOFPCCONFIG                                                STD_OFF
#define CANNM_SIZEOFTXMESSAGEDATAOFPCCONFIG                                                        STD_OFF
#define CANNM_SIZEOFWAITBUSSLEEPTIMEROFPCCONFIG                                                    STD_OFF
#define CANNM_SYSTONMCHINDOFPCCONFIG                                                               STD_ON
#define CANNM_TIMEOUTTIMEROFPCCONFIG                                                               STD_OFF
#define CANNM_TXCONTROLSTATEOFPCCONFIG                                                             STD_OFF
#define CANNM_TXCONTROLSTATEREQUESTOFPCCONFIG                                                      STD_OFF
#define CANNM_TXMESSAGEDATAOFPCCONFIG                                                              STD_OFF
#define CANNM_WAITBUSSLEEPTIMEROFPCCONFIG                                                          STD_OFF

#define CANNM_MIN_COMMSTATE                                                                         0u
#define CANNM_MIN_COORDREADYTOSLEEPSTATE                                                            0u
#define CANNM_MIN_MSGREQUEST                                                                        0u
#define CANNM_MIN_MSGTIMEOUTTIMER                                                                   0u
#define CANNM_MIN_MSGTIMER                                                                          0u
#define CANNM_MIN_NETWORKRESTARTFLAG                                                                0u
#define CANNM_MIN_NMSTATE                                                                           0u
#define CANNM_MIN_REPEATMSGTIMER                                                                    0u
#define CANNM_MIN_RXMESSAGEDATA                                                                     0u
#define CANNM_MIN_TIMEOUTTIMER                                                                      0u
#define CANNM_MIN_TXCONTROLSTATE                                                                    0u
#define CANNM_MIN_TXCONTROLSTATEREQUEST                                                             0u
#define CANNM_MIN_TXMESSAGEDATA                                                                     0u
#define CANNM_MIN_WAITBUSSLEEPTIMER                                                                 0u

#define CANNM_MAX_COMMSTATE                                                                         255u
#define CANNM_MAX_COORDREADYTOSLEEPSTATE                                                            255u
#define CANNM_MAX_MSGREQUEST                                                                        255u
#define CANNM_MAX_MSGTIMEOUTTIMER                                                                   65535u
#define CANNM_MAX_MSGTIMER                                                                          65535u
#define CANNM_MAX_NETWORKRESTARTFLAG                                                                255u
#define CANNM_MAX_NMSTATE                                                                           255u
#define CANNM_MAX_REPEATMSGTIMER                                                                    65535u
#define CANNM_MAX_RXMESSAGEDATA                                                                     255u
#define CANNM_MAX_TIMEOUTTIMER                                                                      65535u
#define CANNM_MAX_TXCONTROLSTATE                                                                    255u
#define CANNM_MAX_TXCONTROLSTATEREQUEST                                                             255u
#define CANNM_MAX_TXMESSAGEDATA                                                                     255u
#define CANNM_MAX_WAITBUSSLEEPTIMER                                                                 65535u

#define CANNM_NO_RXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                              255u
#define CANNM_NO_RXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                            255u
#define CANNM_NO_RXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                             255u
#define CANNM_NO_RXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                             255u
#define CANNM_NO_RXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                     255u
#define CANNM_NO_RXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                   255u
#define CANNM_NO_TXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                              255u
#define CANNM_NO_TXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                            255u
#define CANNM_NO_TXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                             255u
#define CANNM_NO_TXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                             255u
#define CANNM_NO_TXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                     255u
#define CANNM_NO_TXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                   255u
#define CANNM_NO_TXPDUIDOFPBCHANNELCONFIG                                                          255u
#define CANNM_NO_TXUSERDATAPDUIDOFPBCHANNELCONFIG                                                  255u
#define CANNM_NO_SYSTONMCHIND                                                                       255u

#define CANNM_ISDEF_CHANNELIDOFCHANNELCONFIG                                                        STD_OFF
#define CANNM_ISDEF_MSGCYCLETIMEOFCHANNELCONFIG                                                     STD_OFF
#define CANNM_ISDEF_MSGTIMEOUTTIMEOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_ISDEF_NODEIDENABLEDOFCHANNELCONFIG                                                    STD_OFF
#define CANNM_ISDEF_PDUCBVPOSITIONOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_ISDEF_PDUNIDPOSITIONOFCHANNELCONFIG                                                   STD_OFF
#define CANNM_ISDEF_REMOTESLEEPINDTIMEOFCHANNELCONFIG                                               STD_OFF
#define CANNM_ISDEF_REPEATMESSAGETIMEOFCHANNELCONFIG                                                STD_OFF
#define CANNM_ISDEF_TIMEOUTTIMEOFCHANNELCONFIG                                                      STD_OFF
#define CANNM_ISDEF_WAITBUSSLEEPTIMEOFCHANNELCONFIG                                                 STD_OFF
#define CANNM_ISDEF_MSGCYCLEOFFSETOFPBCHANNELCONFIG                                                 STD_OFF
#define CANNM_ISDEF_NODEIDOFPBCHANNELCONFIG                                                         STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                            STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATALENGTHOFPBCHANNELCONFIG                                            STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATAUSEDOFPBCHANNELCONFIG                                              STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                           STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                           STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                   STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG                                   STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                 STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG                                     STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATAENDIDXOFPBCHANNELCONFIG                                            STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATALENGTHOFPBCHANNELCONFIG                                            STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATAUSEDOFPBCHANNELCONFIG                                              STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG                                           STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG                                           STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG                                          STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG                                   STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG                                   STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG                                 STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG                                     STD_OFF
#define CANNM_ISDEF_TXPDUIDOFPBCHANNELCONFIG                                                        STD_OFF
#define CANNM_ISDEF_TXUSERDATAPDUIDOFPBCHANNELCONFIG                                                STD_OFF
#define CANNM_ISDEF_SYSTONMCHIND                                                                    STD_OFF
/* Pre-compile config pointers */
#define CANNM_ISDEF_CHANNELCONFIGOFPCCONFIG                                                        STD_OFF
#define CANNM_ISDEF_COMMSTATEOFPCCONFIG                                                            STD_OFF
#define CANNM_ISDEF_COORDREADYTOSLEEPSTATEOFPCCONFIG                                               STD_OFF
#define CANNM_ISDEF_MODULEINITIALIZEDOFPCCONFIG                                                    STD_ON
#define CANNM_ISDEF_MSGCONFIRMATIONFLAGOFPCCONFIG                                                  STD_OFF
#define CANNM_ISDEF_MSGINDICATIONFLAGOFPCCONFIG                                                    STD_OFF
#define CANNM_ISDEF_MSGREQUESTOFPCCONFIG                                                           STD_OFF
#define CANNM_ISDEF_MSGTIMEOUTTIMEROFPCCONFIG                                                      STD_OFF
#define CANNM_ISDEF_MSGTIMEROFPCCONFIG                                                             STD_OFF
#define CANNM_ISDEF_NETWORKRESTARTFLAGOFPCCONFIG                                                   STD_OFF
#define CANNM_ISDEF_NMSTATEOFPCCONFIG                                                              STD_OFF
#define CANNM_ISDEF_PBCHANNELCONFIGOFPCCONFIG                                                      STD_OFF
#define CANNM_ISDEF_REPEATMSGTIMEROFPCCONFIG                                                       STD_OFF
#define CANNM_ISDEF_RXMESSAGEDATAOFPCCONFIG                                                        STD_OFF
#define CANNM_ISDEF_SYSTONMCHINDOFPCCONFIG                                                         STD_ON
#define CANNM_ISDEF_TIMEOUTTIMEROFPCCONFIG                                                         STD_OFF
#define CANNM_ISDEF_TXCONTROLSTATEOFPCCONFIG                                                       STD_OFF
#define CANNM_ISDEF_TXCONTROLSTATEREQUESTOFPCCONFIG                                                STD_OFF
#define CANNM_ISDEF_TXMESSAGEDATAOFPCCONFIG                                                        STD_OFF
#define CANNM_ISDEF_WAITBUSSLEEPTIMEROFPCCONFIG                                                    STD_OFF

#define CANNM_EQ2_CHANNELIDOFCHANNELCONFIG
#define CANNM_EQ2_MSGCYCLETIMEOFCHANNELCONFIG
#define CANNM_EQ2_MSGTIMEOUTTIMEOFCHANNELCONFIG
#define CANNM_EQ2_NODEIDENABLEDOFCHANNELCONFIG
#define CANNM_EQ2_PDUCBVPOSITIONOFCHANNELCONFIG
#define CANNM_EQ2_PDUNIDPOSITIONOFCHANNELCONFIG
#define CANNM_EQ2_REMOTESLEEPINDTIMEOFCHANNELCONFIG
#define CANNM_EQ2_REPEATMESSAGETIMEOFCHANNELCONFIG
#define CANNM_EQ2_TIMEOUTTIMEOFCHANNELCONFIG
#define CANNM_EQ2_WAITBUSSLEEPTIMEOFCHANNELCONFIG
#define CANNM_EQ2_MSGCYCLEOFFSETOFPBCHANNELCONFIG
#define CANNM_EQ2_NODEIDOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATAENDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATALENGTHOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATAUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_RXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATAENDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATALENGTHOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATAUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_CBVUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_NIDUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_USERDATALENGTHOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG
#define CANNM_EQ2_TXMESSAGEDATA_USERDATAUSEDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXPDUIDOFPBCHANNELCONFIG
#define CANNM_EQ2_TXUSERDATAPDUIDOFPBCHANNELCONFIG
#define CANNM_EQ2_SYSTONMCHIND
/* Constant accessors */
#define CANNM_EQ2_CHANNELCONFIGOFPCCONFIG                                                           CanNm_ChannelConfig
#define CANNM_EQ2_COMMSTATEOFPCCONFIG                                                               CanNm_CommState.raw
#define CANNM_EQ2_COORDREADYTOSLEEPSTATEOFPCCONFIG                                                  CanNm_CoordReadyToSleepState.raw
#define CANNM_EQ2_MODULEINITIALIZEDOFPCCONFIG                                                       (&(CanNm_ModuleInitialized))
#define CANNM_EQ2_MSGCONFIRMATIONFLAGOFPCCONFIG                                                     CanNm_MsgConfirmationFlag.raw
#define CANNM_EQ2_MSGINDICATIONFLAGOFPCCONFIG                                                       CanNm_MsgIndicationFlag.raw
#define CANNM_EQ2_MSGREQUESTOFPCCONFIG                                                              CanNm_MsgRequest.raw
#define CANNM_EQ2_MSGTIMEOUTTIMEROFPCCONFIG                                                         CanNm_MsgTimeoutTimer.raw
#define CANNM_EQ2_MSGTIMEROFPCCONFIG                                                                CanNm_MsgTimer.raw
#define CANNM_EQ2_NETWORKRESTARTFLAGOFPCCONFIG                                                      CanNm_NetworkRestartFlag.raw
#define CANNM_EQ2_NMSTATEOFPCCONFIG                                                                 CanNm_NmState.raw
#define CANNM_EQ2_PBCHANNELCONFIGOFPCCONFIG                                                         CanNm_PbChannelConfig
#define CANNM_EQ2_REPEATMSGTIMEROFPCCONFIG                                                          CanNm_RepeatMsgTimer.raw
#define CANNM_EQ2_RXMESSAGEDATAOFPCCONFIG                                                           CanNm_RxMessageData
#define CANNM_EQ2_SYSTONMCHINDOFPCCONFIG                                                            CanNm_SysToNmChInd
#define CANNM_EQ2_TIMEOUTTIMEROFPCCONFIG                                                            CanNm_TimeoutTimer.raw
#define CANNM_EQ2_TXCONTROLSTATEOFPCCONFIG                                                          CanNm_TxControlState.raw
#define CANNM_EQ2_TXCONTROLSTATEREQUESTOFPCCONFIG                                                   CanNm_TxControlStateRequest.raw
#define CANNM_EQ2_TXMESSAGEDATAOFPCCONFIG                                                           CanNm_TxMessageData
#define CANNM_EQ2_WAITBUSSLEEPTIMEROFPCCONFIG                                                       CanNm_WaitBusSleepTimer.raw

#define CanNm_Config_Ptr                                                                            NULL_PTR

#define CanNm_Config                                                                                NULL_PTR

#define CANNM_CHECK_INIT_POINTER                                                                    STD_OFF
#define CANNM_FINAL_MAGIC_NUMBER                                                                    0x1F1Eu
#define CANNM_INDIVIDUAL_POSTBUILD                                                                  STD_OFF
#define CANNM_INIT_DATA                                                                             CANNM_CONST
#define CANNM_INIT_DATA_HASH_CODE                                                                   305197115
#define CANNM_USE_ECUM_BSW_ERROR_HOOK                                                               STD_OFF
#define CANNM_USE_INIT_POINTER                                                                      STD_OFF

#define CANNM_PBCONFIG                                                                              STD_OFF
#define CANNM_LTCONFIGIDXOFPBCONFIG                                                                 STD_OFF
#define CANNM_PCCONFIGIDXOFPBCONFIG                                                                 STD_OFF

#define CanNm_GetChannelConfigOfPCConfig()                                                          ((CanNm_ChannelConfigType *)NULL_PTR)
#define CanNm_GetCommStateOfPCConfig()                                                              ((CanNm_CommStateType *)NULL_PTR)
#define CanNm_GetCoordReadyToSleepStateOfPCConfig()                                                 ((CanNm_CoordReadyToSleepStateType *)NULL_PTR)
#define CanNm_GetModuleInitializedOfPCConfig()                                                      (&(CanNm_ModuleInitialized))
#define CanNm_GetMsgConfirmationFlagOfPCConfig()                                                    ((CanNm_MsgConfirmationFlagType *)NULL_PTR)
#define CanNm_GetMsgIndicationFlagOfPCConfig()                                                      ((CanNm_MsgIndicationFlagType *)NULL_PTR)
#define CanNm_GetMsgRequestOfPCConfig()                                                             ((CanNm_MsgRequestType *)NULL_PTR)
#define CanNm_GetMsgTimeoutTimerOfPCConfig()                                                        ((CanNm_MsgTimeoutTimerType *)NULL_PTR)
#define CanNm_GetMsgTimerOfPCConfig()                                                               ((CanNm_MsgTimerType *)NULL_PTR)
#define CanNm_GetNetworkRestartFlagOfPCConfig()                                                     ((CanNm_NetworkRestartFlagType *)NULL_PTR)
#define CanNm_GetNmStateOfPCConfig()                                                                ((CanNm_NmStateType *)NULL_PTR)
#define CanNm_GetPbChannelConfigOfPCConfig()                                                        ((CanNm_PbChannelConfigType *)NULL_PTR)
#define CanNm_GetRepeatMsgTimerOfPCConfig()                                                         ((CanNm_RepeatMsgTimerType *)NULL_PTR)
#define CanNm_GetRxMessageDataOfPCConfig()                                                          ((CanNm_RxMessageDataType *)NULL_PTR)
#define CanNm_GetSizeOfChannelConfigOfPCConfig()                                                   0u
#define CanNm_GetSizeOfPbChannelConfigOfPCConfig()                                                 0u
#define CanNm_GetSizeOfSysToNmChIndOfPCConfig()                                                    1u
#define CanNm_GetSizeOfTxMessageDataOfPCConfig()                                                   0u
#define CanNm_GetSysToNmChIndOfPCConfig()                                                           CanNm_SysToNmChInd
#define CanNm_GetTimeoutTimerOfPCConfig()                                                           ((CanNm_TimeoutTimerType *)NULL_PTR)
#define CanNm_GetTxControlStateOfPCConfig()                                                         ((CanNm_TxControlStateType *)NULL_PTR)
#define CanNm_GetTxControlStateRequestOfPCConfig()                                                  ((CanNm_TxControlStateRequestType *)NULL_PTR)
#define CanNm_GetTxMessageDataOfPCConfig()                                                          ((CanNm_TxMessageDataType *)NULL_PTR)
#define CanNm_GetWaitBusSleepTimerOfPCConfig()                                                      ((CanNm_WaitBusSleepTimerType *)NULL_PTR)

#define CanNm_GetSizeOfCommStateOfPCConfig()                                                        CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfCoordReadyToSleepStateOfPCConfig()                                           CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfMsgConfirmationFlagOfPCConfig()                                              CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfMsgIndicationFlagOfPCConfig()                                                CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfMsgRequestOfPCConfig()                                                       CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfMsgTimeoutTimerOfPCConfig()                                                  CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfMsgTimerOfPCConfig()                                                         CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfNetworkRestartFlagOfPCConfig()                                               CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfNmStateOfPCConfig()                                                          CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfRepeatMsgTimerOfPCConfig()                                                   CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfTimeoutTimerOfPCConfig()                                                     CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfTxControlStateOfPCConfig()                                                   CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfTxControlStateRequestOfPCConfig()                                            CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfWaitBusSleepTimerOfPCConfig()                                                CanNm_GetSizeOfChannelConfigOfPCConfig()

#define CanNm_GetChannelIdOfChannelConfig(Index)                                                    0u
#define CanNm_GetMsgCycleTimeOfChannelConfig(Index)                                                 0u
#define CanNm_GetMsgTimeoutTimeOfChannelConfig(Index)                                               0u
#define CanNm_IsNodeIdEnabledOfChannelConfig(Index)                                                 (FALSE != FALSE)
#define CanNm_GetPduCbvPositionOfChannelConfig(Index)                                               0u
#define CanNm_GetPduNidPositionOfChannelConfig(Index)                                               0u
#define CanNm_GetRemoteSleepIndTimeOfChannelConfig(Index)                                           0u
#define CanNm_GetRepeatMessageTimeOfChannelConfig(Index)                                            0u
#define CanNm_GetTimeoutTimeOfChannelConfig(Index)                                                  0u
#define CanNm_GetWaitBusSleepTimeOfChannelConfig(Index)                                             0u
#define CanNm_GetCommState(Index)                                                                   (CanNm_GetCommStateOfPCConfig()[(Index)])
#define CanNm_GetCoordReadyToSleepState(Index)                                                      (CanNm_GetCoordReadyToSleepStateOfPCConfig()[(Index)])
#define CanNm_IsModuleInitialized()                                                                 (((*(CanNm_GetModuleInitializedOfPCConfig()))) != FALSE)
#define CanNm_IsMsgConfirmationFlag(Index)                                                          ((CanNm_GetMsgConfirmationFlagOfPCConfig()[(Index)]) != FALSE)
#define CanNm_IsMsgIndicationFlag(Index)                                                            ((CanNm_GetMsgIndicationFlagOfPCConfig()[(Index)]) != FALSE)
#define CanNm_GetMsgRequest(Index)                                                                  (CanNm_GetMsgRequestOfPCConfig()[(Index)])
#define CanNm_GetMsgTimeoutTimer(Index)                                                             (CanNm_GetMsgTimeoutTimerOfPCConfig()[(Index)])
#define CanNm_GetMsgTimer(Index)                                                                    (CanNm_GetMsgTimerOfPCConfig()[(Index)])
#define CanNm_GetNetworkRestartFlag(Index)                                                          (CanNm_GetNetworkRestartFlagOfPCConfig()[(Index)])
#define CanNm_GetNmState(Index)                                                                     (CanNm_GetNmStateOfPCConfig()[(Index)])
#define CanNm_GetMsgCycleOffsetOfPbChannelConfig(Index)                                             0u
#define CanNm_GetNodeIdOfPbChannelConfig(Index)                                                     0u
#define CanNm_GetRxMessageDataEndIdxOfPbChannelConfig(Index)                                        CANNM_NO_RXMESSAGEDATAENDIDXOFPBCHANNELCONFIG
#define CanNm_GetRxMessageDataLengthOfPbChannelConfig(Index)                                        0u
#define CanNm_GetRxMessageDataStartIdxOfPbChannelConfig(Index)                                      CANNM_NO_RXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG
#define CanNm_GetRxMessageData_CBVIdxOfPbChannelConfig(Index)                                       CANNM_NO_RXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG
#define CanNm_GetRxMessageData_NIDIdxOfPbChannelConfig(Index)                                       CANNM_NO_RXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG
#define CanNm_GetRxMessageData_UserDataEndIdxOfPbChannelConfig(Index)                               CANNM_NO_RXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG
#define CanNm_GetRxMessageData_UserDataLengthOfPbChannelConfig(Index)                               0u
#define CanNm_GetRxMessageData_UserDataStartIdxOfPbChannelConfig(Index)                             CANNM_NO_RXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageDataEndIdxOfPbChannelConfig(Index)                                        CANNM_NO_TXMESSAGEDATAENDIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageDataLengthOfPbChannelConfig(Index)                                        0u
#define CanNm_GetTxMessageDataStartIdxOfPbChannelConfig(Index)                                      CANNM_NO_TXMESSAGEDATASTARTIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageData_CBVIdxOfPbChannelConfig(Index)                                       CANNM_NO_TXMESSAGEDATA_CBVIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageData_NIDIdxOfPbChannelConfig(Index)                                       CANNM_NO_TXMESSAGEDATA_NIDIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageData_UserDataEndIdxOfPbChannelConfig(Index)                               CANNM_NO_TXMESSAGEDATA_USERDATAENDIDXOFPBCHANNELCONFIG
#define CanNm_GetTxMessageData_UserDataLengthOfPbChannelConfig(Index)                               0u
#define CanNm_GetTxMessageData_UserDataStartIdxOfPbChannelConfig(Index)                             CANNM_NO_TXMESSAGEDATA_USERDATASTARTIDXOFPBCHANNELCONFIG
#define CanNm_GetTxPduIdOfPbChannelConfig(Index)                                                    0u
#define CanNm_GetTxUserDataPduIdOfPbChannelConfig(Index)                                            0u
#define CanNm_GetRepeatMsgTimer(Index)                                                              (CanNm_GetRepeatMsgTimerOfPCConfig()[(Index)])
#define CanNm_GetRxMessageData(Index)                                                               (CanNm_GetRxMessageDataOfPCConfig()[(Index)])
#define CanNm_GetSysToNmChInd(Index)                                                                (CanNm_GetSysToNmChIndOfPCConfig()[(Index)])
#define CanNm_GetTimeoutTimer(Index)                                                                (CanNm_GetTimeoutTimerOfPCConfig()[(Index)])
#define CanNm_GetTxControlState(Index)                                                              (CanNm_GetTxControlStateOfPCConfig()[(Index)])
#define CanNm_GetTxControlStateRequest(Index)                                                       (CanNm_GetTxControlStateRequestOfPCConfig()[(Index)])
#define CanNm_GetTxMessageData(Index)                                                               (CanNm_GetTxMessageDataOfPCConfig()[(Index)])
#define CanNm_GetWaitBusSleepTimer(Index)                                                           (CanNm_GetWaitBusSleepTimerOfPCConfig()[(Index)])

#define CanNm_IsRxMessageDataUsedOfPbChannelConfig(Index)                                           (FALSE != FALSE)
#define CanNm_IsRxMessageData_CBVUsedOfPbChannelConfig(Index)                                       (FALSE != FALSE)
#define CanNm_IsRxMessageData_NIDUsedOfPbChannelConfig(Index)                                       (FALSE != FALSE)
#define CanNm_IsRxMessageData_UserDataUsedOfPbChannelConfig(Index)                                  (FALSE != FALSE)
#define CanNm_IsTxMessageDataUsedOfPbChannelConfig(Index)                                           (FALSE != FALSE)
#define CanNm_IsTxMessageData_CBVUsedOfPbChannelConfig(Index)                                       (FALSE != FALSE)
#define CanNm_IsTxMessageData_NIDUsedOfPbChannelConfig(Index)                                       (FALSE != FALSE)
#define CanNm_IsTxMessageData_UserDataUsedOfPbChannelConfig(Index)                                  (FALSE != FALSE)
#define CanNm_GetSizeOfChannelConfig()                                                              CanNm_GetSizeOfChannelConfigOfPCConfig()
#define CanNm_GetSizeOfCommState()                                                                  CanNm_GetSizeOfCommStateOfPCConfig()
#define CanNm_GetSizeOfCoordReadyToSleepState()                                                     CanNm_GetSizeOfCoordReadyToSleepStateOfPCConfig()
#define CanNm_GetSizeOfMsgConfirmationFlag()                                                        CanNm_GetSizeOfMsgConfirmationFlagOfPCConfig()
#define CanNm_GetSizeOfMsgIndicationFlag()                                                          CanNm_GetSizeOfMsgIndicationFlagOfPCConfig()
#define CanNm_GetSizeOfMsgRequest()                                                                 CanNm_GetSizeOfMsgRequestOfPCConfig()
#define CanNm_GetSizeOfMsgTimeoutTimer()                                                            CanNm_GetSizeOfMsgTimeoutTimerOfPCConfig()
#define CanNm_GetSizeOfMsgTimer()                                                                   CanNm_GetSizeOfMsgTimerOfPCConfig()
#define CanNm_GetSizeOfNetworkRestartFlag()                                                         CanNm_GetSizeOfNetworkRestartFlagOfPCConfig()
#define CanNm_GetSizeOfNmState()                                                                    CanNm_GetSizeOfNmStateOfPCConfig()
#define CanNm_GetSizeOfPbChannelConfig()                                                            CanNm_GetSizeOfPbChannelConfigOfPCConfig()
#define CanNm_GetSizeOfRepeatMsgTimer()                                                             CanNm_GetSizeOfRepeatMsgTimerOfPCConfig()
#define CanNm_GetSizeOfSysToNmChInd()                                                               CanNm_GetSizeOfSysToNmChIndOfPCConfig()
#define CanNm_GetSizeOfTimeoutTimer()                                                               CanNm_GetSizeOfTimeoutTimerOfPCConfig()
#define CanNm_GetSizeOfTxControlState()                                                             CanNm_GetSizeOfTxControlStateOfPCConfig()
#define CanNm_GetSizeOfTxControlStateRequest()                                                      CanNm_GetSizeOfTxControlStateRequestOfPCConfig()
#define CanNm_GetSizeOfTxMessageData()                                                              CanNm_GetSizeOfTxMessageDataOfPCConfig()
#define CanNm_GetSizeOfWaitBusSleepTimer()                                                          CanNm_GetSizeOfWaitBusSleepTimerOfPCConfig()

#define CanNm_SetCommState(Index, Value)                                                            CanNm_GetCommStateOfPCConfig()[(Index)] = (Value)
#define CanNm_SetCoordReadyToSleepState(Index, Value)                                               CanNm_GetCoordReadyToSleepStateOfPCConfig()[(Index)] = (Value)
#define CanNm_SetModuleInitialized(Value)                                                           (*(CanNm_GetModuleInitializedOfPCConfig())) = (Value)
#define CanNm_SetMsgConfirmationFlag(Index, Value)                                                  CanNm_GetMsgConfirmationFlagOfPCConfig()[(Index)] = (Value)
#define CanNm_SetMsgIndicationFlag(Index, Value)                                                    CanNm_GetMsgIndicationFlagOfPCConfig()[(Index)] = (Value)
#define CanNm_SetMsgRequest(Index, Value)                                                           CanNm_GetMsgRequestOfPCConfig()[(Index)] = (Value)
#define CanNm_SetMsgTimeoutTimer(Index, Value)                                                      CanNm_GetMsgTimeoutTimerOfPCConfig()[(Index)] = (Value)
#define CanNm_SetMsgTimer(Index, Value)                                                             CanNm_GetMsgTimerOfPCConfig()[(Index)] = (Value)
#define CanNm_SetNetworkRestartFlag(Index, Value)                                                   CanNm_GetNetworkRestartFlagOfPCConfig()[(Index)] = (Value)
#define CanNm_SetNmState(Index, Value)                                                              CanNm_GetNmStateOfPCConfig()[(Index)] = (Value)
#define CanNm_SetRepeatMsgTimer(Index, Value)                                                       CanNm_GetRepeatMsgTimerOfPCConfig()[(Index)] = (Value)
#define CanNm_SetRxMessageData(Index, Value)                                                        CanNm_GetRxMessageDataOfPCConfig()[(Index)] = (Value)
#define CanNm_SetTimeoutTimer(Index, Value)                                                         CanNm_GetTimeoutTimerOfPCConfig()[(Index)] = (Value)
#define CanNm_SetTxControlState(Index, Value)                                                       CanNm_GetTxControlStateOfPCConfig()[(Index)] = (Value)
#define CanNm_SetTxControlStateRequest(Index, Value)                                                CanNm_GetTxControlStateRequestOfPCConfig()[(Index)] = (Value)
#define CanNm_SetTxMessageData(Index, Value)                                                        CanNm_GetTxMessageDataOfPCConfig()[(Index)] = (Value)
#define CanNm_SetWaitBusSleepTimer(Index, Value)                                                    CanNm_GetWaitBusSleepTimerOfPCConfig()[(Index)] = (Value)

#define CanNm_GetAddrNmState(Index)                                                                 (&CanNm_GetNmState(Index))
#define CanNm_GetAddrRxMessageData(Index)                                                           (&CanNm_GetRxMessageData(Index))
#define CanNm_GetAddrTxMessageData(Index)                                                           (&CanNm_GetTxMessageData(Index))

#define CanNm_HasChannelConfig()                                                                   (FALSE != FALSE)
#define CanNm_HasChannelIdOfChannelConfig()                                                        (FALSE != FALSE)
#define CanNm_HasMsgCycleTimeOfChannelConfig()                                                     (FALSE != FALSE)
#define CanNm_HasMsgTimeoutTimeOfChannelConfig()                                                   (FALSE != FALSE)
#define CanNm_HasNodeIdEnabledOfChannelConfig()                                                    (FALSE != FALSE)
#define CanNm_HasPduCbvPositionOfChannelConfig()                                                   (FALSE != FALSE)
#define CanNm_HasPduNidPositionOfChannelConfig()                                                   (FALSE != FALSE)
#define CanNm_HasRemoteSleepIndTimeOfChannelConfig()                                               (FALSE != FALSE)
#define CanNm_HasRepeatMessageTimeOfChannelConfig()                                                (FALSE != FALSE)
#define CanNm_HasTimeoutTimeOfChannelConfig()                                                      (FALSE != FALSE)
#define CanNm_HasWaitBusSleepTimeOfChannelConfig()                                                 (FALSE != FALSE)
#define CanNm_HasCommState()                                                                       (FALSE != FALSE)
#define CanNm_HasCoordReadyToSleepState()                                                          (FALSE != FALSE)
#define CanNm_HasModuleInitialized()                                                               (TRUE != FALSE)
#define CanNm_HasMsgConfirmationFlag()                                                             (FALSE != FALSE)
#define CanNm_HasMsgIndicationFlag()                                                               (FALSE != FALSE)
#define CanNm_HasMsgRequest()                                                                      (FALSE != FALSE)
#define CanNm_HasMsgTimeoutTimer()                                                                 (FALSE != FALSE)
#define CanNm_HasMsgTimer()                                                                        (FALSE != FALSE)
#define CanNm_HasNetworkRestartFlag()                                                              (FALSE != FALSE)
#define CanNm_HasNmState()                                                                         (FALSE != FALSE)
#define CanNm_HasPbChannelConfig()                                                                 (FALSE != FALSE)
#define CanNm_HasMsgCycleOffsetOfPbChannelConfig()                                                 (FALSE != FALSE)
#define CanNm_HasNodeIdOfPbChannelConfig()                                                         (FALSE != FALSE)
#define CanNm_HasRxMessageDataEndIdxOfPbChannelConfig()                                            (FALSE != FALSE)
#define CanNm_HasRxMessageDataLengthOfPbChannelConfig()                                            (FALSE != FALSE)
#define CanNm_HasRxMessageDataStartIdxOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasRxMessageDataUsedOfPbChannelConfig()                                              (FALSE != FALSE)
#define CanNm_HasRxMessageData_CBVIdxOfPbChannelConfig()                                           (FALSE != FALSE)
#define CanNm_HasRxMessageData_CBVUsedOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasRxMessageData_NIDIdxOfPbChannelConfig()                                           (FALSE != FALSE)
#define CanNm_HasRxMessageData_NIDUsedOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasRxMessageData_UserDataEndIdxOfPbChannelConfig()                                   (FALSE != FALSE)
#define CanNm_HasRxMessageData_UserDataLengthOfPbChannelConfig()                                   (FALSE != FALSE)
#define CanNm_HasRxMessageData_UserDataStartIdxOfPbChannelConfig()                                 (FALSE != FALSE)
#define CanNm_HasRxMessageData_UserDataUsedOfPbChannelConfig()                                     (FALSE != FALSE)
#define CanNm_HasTxMessageDataEndIdxOfPbChannelConfig()                                            (FALSE != FALSE)
#define CanNm_HasTxMessageDataLengthOfPbChannelConfig()                                            (FALSE != FALSE)
#define CanNm_HasTxMessageDataStartIdxOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasTxMessageDataUsedOfPbChannelConfig()                                              (FALSE != FALSE)
#define CanNm_HasTxMessageData_CBVIdxOfPbChannelConfig()                                           (FALSE != FALSE)
#define CanNm_HasTxMessageData_CBVUsedOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasTxMessageData_NIDIdxOfPbChannelConfig()                                           (FALSE != FALSE)
#define CanNm_HasTxMessageData_NIDUsedOfPbChannelConfig()                                          (FALSE != FALSE)
#define CanNm_HasTxMessageData_UserDataEndIdxOfPbChannelConfig()                                   (FALSE != FALSE)
#define CanNm_HasTxMessageData_UserDataLengthOfPbChannelConfig()                                   (FALSE != FALSE)
#define CanNm_HasTxMessageData_UserDataStartIdxOfPbChannelConfig()                                 (FALSE != FALSE)
#define CanNm_HasTxMessageData_UserDataUsedOfPbChannelConfig()                                     (FALSE != FALSE)
#define CanNm_HasTxPduIdOfPbChannelConfig()                                                        (FALSE != FALSE)
#define CanNm_HasTxUserDataPduIdOfPbChannelConfig()                                                (FALSE != FALSE)
#define CanNm_HasRepeatMsgTimer()                                                                  (FALSE != FALSE)
#define CanNm_HasRxMessageData()                                                                   (FALSE != FALSE)
#define CanNm_HasSizeOfChannelConfig()                                                             (FALSE != FALSE)
#define CanNm_HasSizeOfCommState()                                                                 (FALSE != FALSE)
#define CanNm_HasSizeOfCoordReadyToSleepState()                                                    (FALSE != FALSE)
#define CanNm_HasSizeOfMsgConfirmationFlag()                                                       (FALSE != FALSE)
#define CanNm_HasSizeOfMsgIndicationFlag()                                                         (FALSE != FALSE)
#define CanNm_HasSizeOfMsgRequest()                                                                (FALSE != FALSE)
#define CanNm_HasSizeOfMsgTimeoutTimer()                                                           (FALSE != FALSE)
#define CanNm_HasSizeOfMsgTimer()                                                                  (FALSE != FALSE)
#define CanNm_HasSizeOfNetworkRestartFlag()                                                        (FALSE != FALSE)
#define CanNm_HasSizeOfNmState()                                                                   (FALSE != FALSE)
#define CanNm_HasSizeOfPbChannelConfig()                                                           (FALSE != FALSE)
#define CanNm_HasSizeOfRepeatMsgTimer()                                                            (FALSE != FALSE)
#define CanNm_HasSizeOfSysToNmChInd()                                                              (TRUE != FALSE)
#define CanNm_HasSizeOfTimeoutTimer()                                                              (FALSE != FALSE)
#define CanNm_HasSizeOfTxControlState()                                                            (FALSE != FALSE)
#define CanNm_HasSizeOfTxControlStateRequest()                                                     (FALSE != FALSE)
#define CanNm_HasSizeOfTxMessageData()                                                             (FALSE != FALSE)
#define CanNm_HasSizeOfWaitBusSleepTimer()                                                         (FALSE != FALSE)
#define CanNm_HasSysToNmChInd()                                                                    (TRUE != FALSE)
#define CanNm_HasTimeoutTimer()                                                                    (FALSE != FALSE)
#define CanNm_HasTxControlState()                                                                  (FALSE != FALSE)
#define CanNm_HasTxControlStateRequest()                                                           (FALSE != FALSE)
#define CanNm_HasTxMessageData()                                                                   (FALSE != FALSE)
#define CanNm_HasWaitBusSleepTimer()                                                               (FALSE != FALSE)
#define CanNm_HasPCConfig()                                                                         (TRUE != FALSE)
#define CanNm_HasChannelConfigOfPCConfig()                                                         (FALSE != FALSE)
#define CanNm_HasCommStateOfPCConfig()                                                             (FALSE != FALSE)
#define CanNm_HasCoordReadyToSleepStateOfPCConfig()                                                (FALSE != FALSE)
#define CanNm_HasModuleInitializedOfPCConfig()                                                     (TRUE != FALSE)
#define CanNm_HasMsgConfirmationFlagOfPCConfig()                                                   (FALSE != FALSE)
#define CanNm_HasMsgIndicationFlagOfPCConfig()                                                     (FALSE != FALSE)
#define CanNm_HasMsgRequestOfPCConfig()                                                            (FALSE != FALSE)
#define CanNm_HasMsgTimeoutTimerOfPCConfig()                                                       (FALSE != FALSE)
#define CanNm_HasMsgTimerOfPCConfig()                                                              (FALSE != FALSE)
#define CanNm_HasNetworkRestartFlagOfPCConfig()                                                    (FALSE != FALSE)
#define CanNm_HasNmStateOfPCConfig()                                                               (FALSE != FALSE)
#define CanNm_HasPbChannelConfigOfPCConfig()                                                       (FALSE != FALSE)
#define CanNm_HasRepeatMsgTimerOfPCConfig()                                                        (FALSE != FALSE)
#define CanNm_HasRxMessageDataOfPCConfig()                                                         (FALSE != FALSE)
#define CanNm_HasSizeOfChannelConfigOfPCConfig()                                                   (FALSE != FALSE)
#define CanNm_HasSizeOfCommStateOfPCConfig()                                                       (FALSE != FALSE)
#define CanNm_HasSizeOfCoordReadyToSleepStateOfPCConfig()                                          (FALSE != FALSE)
#define CanNm_HasSizeOfMsgConfirmationFlagOfPCConfig()                                             (FALSE != FALSE)
#define CanNm_HasSizeOfMsgIndicationFlagOfPCConfig()                                               (FALSE != FALSE)
#define CanNm_HasSizeOfMsgRequestOfPCConfig()                                                      (FALSE != FALSE)
#define CanNm_HasSizeOfMsgTimeoutTimerOfPCConfig()                                                 (FALSE != FALSE)
#define CanNm_HasSizeOfMsgTimerOfPCConfig()                                                        (FALSE != FALSE)
#define CanNm_HasSizeOfNetworkRestartFlagOfPCConfig()                                              (FALSE != FALSE)
#define CanNm_HasSizeOfNmStateOfPCConfig()                                                         (FALSE != FALSE)
#define CanNm_HasSizeOfPbChannelConfigOfPCConfig()                                                 (FALSE != FALSE)
#define CanNm_HasSizeOfRepeatMsgTimerOfPCConfig()                                                  (FALSE != FALSE)
#define CanNm_HasSizeOfSysToNmChIndOfPCConfig()                                                    (TRUE != FALSE)
#define CanNm_HasSizeOfTimeoutTimerOfPCConfig()                                                    (FALSE != FALSE)
#define CanNm_HasSizeOfTxControlStateOfPCConfig()                                                  (FALSE != FALSE)
#define CanNm_HasSizeOfTxControlStateRequestOfPCConfig()                                           (FALSE != FALSE)
#define CanNm_HasSizeOfTxMessageDataOfPCConfig()                                                   (FALSE != FALSE)
#define CanNm_HasSizeOfWaitBusSleepTimerOfPCConfig()                                               (FALSE != FALSE)
#define CanNm_HasSysToNmChIndOfPCConfig()                                                          (TRUE != FALSE)
#define CanNm_HasTimeoutTimerOfPCConfig()                                                          (FALSE != FALSE)
#define CanNm_HasTxControlStateOfPCConfig()                                                        (FALSE != FALSE)
#define CanNm_HasTxControlStateRequestOfPCConfig()                                                 (FALSE != FALSE)
#define CanNm_HasTxMessageDataOfPCConfig()                                                         (FALSE != FALSE)
#define CanNm_HasWaitBusSleepTimerOfPCConfig()                                                     (FALSE != FALSE)

#define CanNm_IncCommState(Index)                                                                   CanNm_GetCommState(Index)++
#define CanNm_IncCoordReadyToSleepState(Index)                                                      CanNm_GetCoordReadyToSleepState(Index)++
#define CanNm_IncMsgRequest(Index)                                                                  CanNm_GetMsgRequest(Index)++
#define CanNm_IncMsgTimeoutTimer(Index)                                                             CanNm_GetMsgTimeoutTimer(Index)++
#define CanNm_IncMsgTimer(Index)                                                                    CanNm_GetMsgTimer(Index)++
#define CanNm_IncNetworkRestartFlag(Index)                                                          CanNm_GetNetworkRestartFlag(Index)++
#define CanNm_IncNmState(Index)                                                                     CanNm_GetNmState(Index)++
#define CanNm_IncRepeatMsgTimer(Index)                                                              CanNm_GetRepeatMsgTimer(Index)++
#define CanNm_IncRxMessageData(Index)                                                               CanNm_GetRxMessageData(Index)++
#define CanNm_IncTimeoutTimer(Index)                                                                CanNm_GetTimeoutTimer(Index)++
#define CanNm_IncTxControlState(Index)                                                              CanNm_GetTxControlState(Index)++
#define CanNm_IncTxControlStateRequest(Index)                                                       CanNm_GetTxControlStateRequest(Index)++
#define CanNm_IncTxMessageData(Index)                                                               CanNm_GetTxMessageData(Index)++
#define CanNm_IncWaitBusSleepTimer(Index)                                                           CanNm_GetWaitBusSleepTimer(Index)++

#define CanNm_DecCommState(Index)                                                                   CanNm_GetCommState(Index)--
#define CanNm_DecCoordReadyToSleepState(Index)                                                      CanNm_GetCoordReadyToSleepState(Index)--
#define CanNm_DecMsgRequest(Index)                                                                  CanNm_GetMsgRequest(Index)--
#define CanNm_DecMsgTimeoutTimer(Index)                                                             CanNm_GetMsgTimeoutTimer(Index)--
#define CanNm_DecMsgTimer(Index)                                                                    CanNm_GetMsgTimer(Index)--
#define CanNm_DecNetworkRestartFlag(Index)                                                          CanNm_GetNetworkRestartFlag(Index)--
#define CanNm_DecNmState(Index)                                                                     CanNm_GetNmState(Index)--
#define CanNm_DecRepeatMsgTimer(Index)                                                              CanNm_GetRepeatMsgTimer(Index)--
#define CanNm_DecRxMessageData(Index)                                                               CanNm_GetRxMessageData(Index)--
#define CanNm_DecTimeoutTimer(Index)                                                                CanNm_GetTimeoutTimer(Index)--
#define CanNm_DecTxControlState(Index)                                                              CanNm_GetTxControlState(Index)--
#define CanNm_DecTxControlStateRequest(Index)                                                       CanNm_GetTxControlStateRequest(Index)--
#define CanNm_DecTxMessageData(Index)                                                               CanNm_GetTxMessageData(Index)--
#define CanNm_DecWaitBusSleepTimer(Index)                                                           CanNm_GetWaitBusSleepTimer(Index)--

#define CanNm_AddCommState(Index, Value)                                                            CanNm_SetCommState(Index, (CanNm_GetCommState(Index) + Value))
#define CanNm_AddCoordReadyToSleepState(Index, Value)                                               CanNm_SetCoordReadyToSleepState(Index, (CanNm_GetCoordReadyToSleepState(Index) + Value))
#define CanNm_AddMsgRequest(Index, Value)                                                           CanNm_SetMsgRequest(Index, (CanNm_GetMsgRequest(Index) + Value))
#define CanNm_AddMsgTimeoutTimer(Index, Value)                                                      CanNm_SetMsgTimeoutTimer(Index, (CanNm_GetMsgTimeoutTimer(Index) + Value))
#define CanNm_AddMsgTimer(Index, Value)                                                             CanNm_SetMsgTimer(Index, (CanNm_GetMsgTimer(Index) + Value))
#define CanNm_AddNetworkRestartFlag(Index, Value)                                                   CanNm_SetNetworkRestartFlag(Index, (CanNm_GetNetworkRestartFlag(Index) + Value))
#define CanNm_AddNmState(Index, Value)                                                              CanNm_SetNmState(Index, (CanNm_GetNmState(Index) + Value))
#define CanNm_AddRepeatMsgTimer(Index, Value)                                                       CanNm_SetRepeatMsgTimer(Index, (CanNm_GetRepeatMsgTimer(Index) + Value))
#define CanNm_AddRxMessageData(Index, Value)                                                        CanNm_SetRxMessageData(Index, (CanNm_GetRxMessageData(Index) + Value))
#define CanNm_AddTimeoutTimer(Index, Value)                                                         CanNm_SetTimeoutTimer(Index, (CanNm_GetTimeoutTimer(Index) + Value))
#define CanNm_AddTxControlState(Index, Value)                                                       CanNm_SetTxControlState(Index, (CanNm_GetTxControlState(Index) + Value))
#define CanNm_AddTxControlStateRequest(Index, Value)                                                CanNm_SetTxControlStateRequest(Index, (CanNm_GetTxControlStateRequest(Index) + Value))
#define CanNm_AddTxMessageData(Index, Value)                                                        CanNm_SetTxMessageData(Index, (CanNm_GetTxMessageData(Index) + Value))
#define CanNm_AddWaitBusSleepTimer(Index, Value)                                                    CanNm_SetWaitBusSleepTimer(Index, (CanNm_GetWaitBusSleepTimer(Index) + Value))

#define CanNm_SubCommState(Index, Value)                                                            CanNm_SetCommState(Index, (CanNm_GetCommState(Index) - Value))
#define CanNm_SubCoordReadyToSleepState(Index, Value)                                               CanNm_SetCoordReadyToSleepState(Index, (CanNm_GetCoordReadyToSleepState(Index) - Value))
#define CanNm_SubMsgRequest(Index, Value)                                                           CanNm_SetMsgRequest(Index, (CanNm_GetMsgRequest(Index) - Value))
#define CanNm_SubMsgTimeoutTimer(Index, Value)                                                      CanNm_SetMsgTimeoutTimer(Index, (CanNm_GetMsgTimeoutTimer(Index) - Value))
#define CanNm_SubMsgTimer(Index, Value)                                                             CanNm_SetMsgTimer(Index, (CanNm_GetMsgTimer(Index) - Value))
#define CanNm_SubNetworkRestartFlag(Index, Value)                                                   CanNm_SetNetworkRestartFlag(Index, (CanNm_GetNetworkRestartFlag(Index) - Value))
#define CanNm_SubNmState(Index, Value)                                                              CanNm_SetNmState(Index, (CanNm_GetNmState(Index) - Value))
#define CanNm_SubRepeatMsgTimer(Index, Value)                                                       CanNm_SetRepeatMsgTimer(Index, (CanNm_GetRepeatMsgTimer(Index) - Value))
#define CanNm_SubRxMessageData(Index, Value)                                                        CanNm_SetRxMessageData(Index, (CanNm_GetRxMessageData(Index) - Value))
#define CanNm_SubTimeoutTimer(Index, Value)                                                         CanNm_SetTimeoutTimer(Index, (CanNm_GetTimeoutTimer(Index) - Value))
#define CanNm_SubTxControlState(Index, Value)                                                       CanNm_SetTxControlState(Index, (CanNm_GetTxControlState(Index) - Value))
#define CanNm_SubTxControlStateRequest(Index, Value)                                                CanNm_SetTxControlStateRequest(Index, (CanNm_GetTxControlStateRequest(Index) - Value))
#define CanNm_SubTxMessageData(Index, Value)                                                        CanNm_SetTxMessageData(Index, (CanNm_GetTxMessageData(Index) - Value))
#define CanNm_SubWaitBusSleepTimer(Index, Value)                                                    CanNm_SetWaitBusSleepTimer(Index, (CanNm_GetWaitBusSleepTimer(Index) - Value))

#if ( CANNM_SYNCHRONIZEDPNCSHUTDOWNENABLEDOFCHANNELCONFIG == STD_ON )
# define CANNM_MAX_PN_INFO_LENGTH                          0u
#endif

/* CSL size, index and data types */
typedef uint8 CanNm_SizeOfChannelConfigType;

typedef uint8 CanNm_SizeOfCommStateType;

typedef uint8 CanNm_SizeOfCoordReadyToSleepStateType;

typedef uint8 CanNm_SizeOfMsgConfirmationFlagType;

typedef uint8 CanNm_SizeOfMsgIndicationFlagType;

typedef uint8 CanNm_SizeOfMsgRequestType;

typedef uint8 CanNm_SizeOfMsgTimeoutTimerType;

typedef uint8 CanNm_SizeOfMsgTimerType;

typedef uint8 CanNm_SizeOfNetworkRestartFlagType;

typedef uint8 CanNm_SizeOfNmStateType;

typedef uint8 CanNm_SizeOfPbChannelConfigType;

typedef uint8 CanNm_SizeOfRepeatMsgTimerType;

typedef uint8 CanNm_SizeOfSysToNmChIndType;

typedef uint8 CanNm_SizeOfTimeoutTimerType;

typedef uint8 CanNm_SizeOfTxControlStateType;

typedef uint8 CanNm_SizeOfTxControlStateRequestType;

typedef uint8 CanNm_SizeOfTxMessageDataType;

typedef uint8 CanNm_SizeOfWaitBusSleepTimerType;

typedef uint8_least CanNm_ChannelConfigIterType;

typedef uint8_least CanNm_PbChannelConfigIterType;

typedef uint8_least CanNm_RxMessageDataIterType;

typedef uint8_least CanNm_SysToNmChIndIterType;

typedef uint8_least CanNm_TxMessageDataIterType;

typedef CanNm_ChannelConfigIterType CanNm_CommStateIterType;

typedef CanNm_ChannelConfigIterType CanNm_CoordReadyToSleepStateIterType;

typedef CanNm_ChannelConfigIterType CanNm_MsgConfirmationFlagIterType;

typedef CanNm_ChannelConfigIterType CanNm_MsgIndicationFlagIterType;

typedef CanNm_ChannelConfigIterType CanNm_MsgRequestIterType;

typedef CanNm_ChannelConfigIterType CanNm_MsgTimeoutTimerIterType;

typedef CanNm_ChannelConfigIterType CanNm_MsgTimerIterType;

typedef CanNm_ChannelConfigIterType CanNm_NetworkRestartFlagIterType;

typedef CanNm_ChannelConfigIterType CanNm_NmStateIterType;

typedef CanNm_ChannelConfigIterType CanNm_RepeatMsgTimerIterType;

typedef CanNm_ChannelConfigIterType CanNm_TimeoutTimerIterType;

typedef CanNm_ChannelConfigIterType CanNm_TxControlStateIterType;

typedef CanNm_ChannelConfigIterType CanNm_TxControlStateRequestIterType;

typedef CanNm_ChannelConfigIterType CanNm_WaitBusSleepTimerIterType;

typedef uint8 CanNm_ChannelIdOfChannelConfigType;

typedef uint8 CanNm_MsgCycleTimeOfChannelConfigType;

typedef uint8 CanNm_MsgTimeoutTimeOfChannelConfigType;

typedef boolean CanNm_NodeIdEnabledOfChannelConfigType;

typedef uint8 CanNm_PduCbvPositionOfChannelConfigType;

typedef uint8 CanNm_PduNidPositionOfChannelConfigType;

typedef uint8 CanNm_RemoteSleepIndTimeOfChannelConfigType;

typedef uint8 CanNm_RepeatMessageTimeOfChannelConfigType;

typedef uint8 CanNm_TimeoutTimeOfChannelConfigType;

typedef uint8 CanNm_WaitBusSleepTimeOfChannelConfigType;

typedef uint8 CanNm_CommStateType;

typedef uint8 CanNm_CoordReadyToSleepStateType;

typedef boolean CanNm_ModuleInitializedType;

typedef boolean CanNm_MsgConfirmationFlagType;

typedef boolean CanNm_MsgIndicationFlagType;

typedef uint8 CanNm_MsgRequestType;

typedef uint16 CanNm_MsgTimeoutTimerType;

typedef uint16 CanNm_MsgTimerType;

typedef uint8 CanNm_NetworkRestartFlagType;

typedef uint8 CanNm_NmStateType;

typedef uint8 CanNm_MsgCycleOffsetOfPbChannelConfigType;

typedef uint8 CanNm_NodeIdOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageDataEndIdxOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageDataLengthOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageDataStartIdxOfPbChannelConfigType;

typedef boolean CanNm_RxMessageDataUsedOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageData_CBVIdxOfPbChannelConfigType;

typedef boolean CanNm_RxMessageData_CBVUsedOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageData_NIDIdxOfPbChannelConfigType;

typedef boolean CanNm_RxMessageData_NIDUsedOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageData_UserDataEndIdxOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageData_UserDataLengthOfPbChannelConfigType;

typedef uint8 CanNm_RxMessageData_UserDataStartIdxOfPbChannelConfigType;

typedef boolean CanNm_RxMessageData_UserDataUsedOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageDataEndIdxOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageDataLengthOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageDataStartIdxOfPbChannelConfigType;

typedef boolean CanNm_TxMessageDataUsedOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageData_CBVIdxOfPbChannelConfigType;

typedef boolean CanNm_TxMessageData_CBVUsedOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageData_NIDIdxOfPbChannelConfigType;

typedef boolean CanNm_TxMessageData_NIDUsedOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageData_UserDataEndIdxOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageData_UserDataLengthOfPbChannelConfigType;

typedef uint8 CanNm_TxMessageData_UserDataStartIdxOfPbChannelConfigType;

typedef boolean CanNm_TxMessageData_UserDataUsedOfPbChannelConfigType;

typedef uint8 CanNm_TxPduIdOfPbChannelConfigType;

typedef uint8 CanNm_TxUserDataPduIdOfPbChannelConfigType;

typedef uint16 CanNm_RepeatMsgTimerType;

typedef uint8 CanNm_RxMessageDataType;

typedef uint8 CanNm_SysToNmChIndType;

typedef uint16 CanNm_TimeoutTimerType;

typedef uint8 CanNm_TxControlStateType;

typedef uint8 CanNm_TxControlStateRequestType;

typedef uint8 CanNm_TxMessageDataType;

typedef uint16 CanNm_WaitBusSleepTimerType;




























typedef struct sCanNm_ChannelConfigType
{
  uint8 CanNm_ChannelConfigNeverUsed;
} CanNm_ChannelConfigType;


typedef struct sCanNm_PbChannelConfigType
{
  uint8 CanNm_PbChannelConfigNeverUsed;
} CanNm_PbChannelConfigType;



typedef P2CONST(CanNm_ChannelConfigType, TYPEDEF, CANNM_CONST) CanNm_ChannelConfigPtrType;

typedef P2VAR(CanNm_CommStateType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_CommStatePtrType;

typedef P2VAR(CanNm_CoordReadyToSleepStateType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_CoordReadyToSleepStatePtrType;

typedef P2VAR(CanNm_ModuleInitializedType, TYPEDEF, CANNM_VAR_CLEARED) CanNm_ModuleInitializedPtrType;

typedef P2VAR(CanNm_MsgConfirmationFlagType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_MsgConfirmationFlagPtrType;

typedef P2VAR(CanNm_MsgIndicationFlagType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_MsgIndicationFlagPtrType;

typedef P2VAR(CanNm_MsgRequestType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_MsgRequestPtrType;

typedef P2VAR(CanNm_MsgTimeoutTimerType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_MsgTimeoutTimerPtrType;

typedef P2VAR(CanNm_MsgTimerType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_MsgTimerPtrType;

typedef P2VAR(CanNm_NetworkRestartFlagType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_NetworkRestartFlagPtrType;

typedef P2VAR(CanNm_NmStateType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_NmStatePtrType;

typedef P2CONST(CanNm_PbChannelConfigType, TYPEDEF, CANNM_CONST) CanNm_PbChannelConfigPtrType;

typedef P2VAR(CanNm_RepeatMsgTimerType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_RepeatMsgTimerPtrType;

typedef P2VAR(CanNm_RxMessageDataType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_RxMessageDataPtrType;

typedef P2CONST(CanNm_SysToNmChIndType, TYPEDEF, CANNM_CONST) CanNm_SysToNmChIndPtrType;

typedef P2VAR(CanNm_TimeoutTimerType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_TimeoutTimerPtrType;

typedef P2VAR(CanNm_TxControlStateType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_TxControlStatePtrType;

typedef P2VAR(CanNm_TxControlStateRequestType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_TxControlStateRequestPtrType;

typedef P2VAR(CanNm_TxMessageDataType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_TxMessageDataPtrType;

typedef P2VAR(CanNm_WaitBusSleepTimerType, TYPEDEF, CANNM_VAR_NO_INIT) CanNm_WaitBusSleepTimerPtrType;

typedef struct sCanNm_PCConfigType
{
  uint8 CanNm_PCConfigNeverUsed;
} CanNm_PCConfigType;

typedef CanNm_PCConfigType CanNm_ConfigType;





#define CANNM_START_SEC_CONST_8
#include "CanNm_MemMap.h"
extern CONST(CanNm_SysToNmChIndType, CANNM_CONST) CanNm_SysToNmChInd[1];

#define CANNM_STOP_SEC_CONST_8
#include "CanNm_MemMap.h"






#define CANNM_START_SEC_VAR_CLEARED_8
#include "CanNm_MemMap.h"
extern VAR(CanNm_ModuleInitializedType, CANNM_VAR_CLEARED) CanNm_ModuleInitialized;

#define CANNM_STOP_SEC_VAR_CLEARED_8
#include "CanNm_MemMap.h"





















#endif
