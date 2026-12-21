
#define CANTP_LCFG_SOURCE

#include "CanTp_Lcfg.h"
#if (CANTP_LOLAYER_CANIF == STD_ON)
# include "CanIf.h"
#endif
#include "PduR_CanTp.h"


#define CANTP_START_SEC_VAR_CLEARED_UNSPECIFIED
#include "CanTp_MemMap.h"
#if(CANTP_USE_INIT_POINTER == STD_ON)
P2CONST(CanTp_PBConfigType, CANTP_VAR_CLEARED, CANTP_PBCFG) CanTp_ConfigDataPtr = (P2CONST(CanTp_PBConfigType, CANTP_VAR_CLEARED, CANTP_PBCFG))NULL_PTR;
#endif
#define CANTP_STOP_SEC_VAR_CLEARED_UNSPECIFIED
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"
VAR(boolean, CANTP_VAR_NO_INIT) CanTp_PreInitialized;
#define CANTP_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"
CONST(CanTp_PartitionIdentifiersType, CANTP_CONST) CanTp_PartitionIdentifiers[1] = {
  {  CanTpSinglePartitionMemory, 0u }
};
#define CANTP_STOP_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"


#define CANTP_START_SEC_CONST_8
#include "CanTp_MemMap.h"
CONST(CanTp_RxPdu2RxSduIndType, CANTP_CONST) CanTp_RxPdu2RxSduInd[2] = {
  0u,
  1u
};
#define CANTP_STOP_SEC_CONST_8
#include "CanTp_MemMap.h"



#define CANTP_START_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"
CONST(CanTp_RxPduMapType, CANTP_CONST) CanTp_RxPduMap[2] = {
  { 1u, 0u, 1u, 0u, 0u },
  { 2u, 1u, CANTP_NO_RXPDU2TXSDUENDIDXOFRXPDUMAP, CANTP_NO_RXPDU2TXSDUPARTITIONIDXOFRXPDUMAP, CANTP_NO_RXPDU2TXSDUSTARTIDXOFRXPDUMAP }
};
#define CANTP_STOP_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"


#define CANTP_START_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"
CONST(CanTp_RxSduCfgType, CANTP_CONST) CanTp_RxSduCfg[2] = {
  { CanIfConf_CanIfTxPduCfg_MCU_DiagResp_0x7DF_Tp_oMotorDomain_0f32ae27_Tx, PduRConf_PduRSrcPdu_PduRSrcPdu_4a3b138c, CanTpConf_CanTpRxNPdu_CanTpRxNPdu_cb0b76e5, CanTpConf_CanTpTxFcNPdu_CanTpTxFcNPdu_cb0b76e5, 255u, 0u, CANTP_PHYSICAL_RXTATYPEOFRXSDUCFG, 0u, 0u, 0u },
  { CANTP_INVALID_HDL, PduRConf_PduRSrcPdu_PduRSrcPdu_6e369fe9, CanTpConf_CanTpRxNPdu_CanTpRxNPdu_dd82906e, CANTP_INVALID_HDL, 8u, 1u, CANTP_FUNCTIONAL_RXTATYPEOFRXSDUCFG, 15u, CANTP_NO_TXPDUMAPIDXOFRXSDUCFG, CANTP_NO_TXSDUCFGIDXOFRXSDUCFG }
};
#define CANTP_STOP_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"
CONST(CanTp_RxSduSnv2HdlType, CANTP_CONST) CanTp_RxSduSnv2Hdl[2] = {
  { 0u },
  { 1u }
};
#define CANTP_STOP_SEC_CONST_UNSPECIFIED
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_VAR_NO_INIT_8
#include "CanTp_MemMap.h"
VAR(CanTp_CalcBSType, CANTP_VAR_NO_INIT) CanTp_CalcBS[2];
#define CANTP_STOP_SEC_VAR_NO_INIT_8
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"
VAR(CanTp_RxStateType, CANTP_VAR_NO_INIT) CanTp_RxState[2];
#define CANTP_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"





#define CANTP_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"
VAR(CanTp_TxSemaphoreType, CANTP_VAR_NO_INIT) CanTp_TxSemaphores[1];
#define CANTP_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"

#define CANTP_START_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"
VAR(CanTp_TxStateType, CANTP_VAR_NO_INIT) CanTp_TxState[1];
#define CANTP_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
#include "CanTp_MemMap.h"

