"""Tests for P4-2 Batch 2 MICROSAR CSL EB templates (ComM & CanIf) and parity audit."""

import re
from pathlib import Path
import shutil
import subprocess

from lxml import etree
import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.generator import CodeGenerator, audit_project_templates


_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
_TEMPLATE_PACK = _REPO_ROOT / "template_packs" / "davinci"
_SA5_TEMPLATES = Path(r"D:\ARM\bsw\StartApplication5\templates")
_MOTOR_ECUC = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Config\ECUC")
_MOTOR_GENDATA = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Appl\GenData")
_SA5_DAVINCI = Path(r"D:\ARM\bsw\StartApplication5\modules\davinci")
_REAL_DPA = Path("/Users/qlwang/Desktop/test3/StartApplication1/StartApplication1.dpa")
_REAL_GENDATA = Path("/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData")


def _c(parent, short_name: str, def_ref: str) -> EcucContainerValue:
    c = EcucContainerValue(
        short_name=short_name,
        definition_ref=def_ref,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    if isinstance(parent, EcucModuleConfiguration):
        parent.add_container(c)
    else:
        parent.add_sub_container(c)
    return c


def _p(c: EcucContainerValue, name: str, val, dest_type: str = "ECUC-INTEGER-PARAM-DEF") -> None:
    c.set_parameter_value(name, val, f"{c.definition_ref}/{name}")
    c.parameter_values[name].dest_type = dest_type


def _r(c: EcucContainerValue, name: str, val_ref: str) -> None:
    c.set_reference_value(name, val_ref, f"{c.definition_ref}/{name}")


def _write_stubs(inc_dir: Path) -> None:
    inc_dir.mkdir(parents=True, exist_ok=True)
    (inc_dir / "Std_Types.h").write_text(
        "#ifndef STD_TYPES_H\n"
        "#define STD_TYPES_H\n"
        "typedef unsigned char boolean;\n"
        "typedef unsigned char uint8;\n"
        "typedef unsigned short uint16;\n"
        "typedef unsigned long uint32;\n"
        "typedef signed long sint32;\n"
        "typedef unsigned long uint8_least;\n"
        "typedef unsigned long uint16_least;\n"
        "typedef uint8 Std_ReturnType;\n"
        "#ifndef TRUE\n#define TRUE ((boolean)1u)\n#endif\n"
        "#ifndef FALSE\n#define FALSE ((boolean)0u)\n#endif\n"
        "#ifndef STD_ON\n#define STD_ON 1u\n#endif\n"
        "#ifndef STD_OFF\n#define STD_OFF 0u\n#endif\n"
        "#ifndef NULL_PTR\n#define NULL_PTR ((void*)0)\n#endif\n"
        "#define AUTOMATIC\n"
        "#define LOCAL_INLINE static inline\n"
        "#define CONST(t, m) const t\n"
        "#define VAR(t, m) t\n"
        "#define P2CONST(t, a, m) const t *\n"
        "#define P2VAR(t, a, m) t *\n"
        "#define P2FUNC(r, m, fn) r (*fn)\n"
        "#define FUNC(r, m) r\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "ComStack_Types.h").write_text(
        "#ifndef COMSTACK_TYPES_H\n"
        "#define COMSTACK_TYPES_H\n"
        '#include "Std_Types.h"\n'
        "typedef uint8 PduIdType;\n"
        "typedef uint16 PduLengthType;\n"
        "typedef uint8 NetworkHandleType;\n"
        "typedef uint16 PNCHandleType;\n"
        "typedef struct { uint8 *SduDataPtr; PduLengthType SduLength; } PduInfoType;\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "Can.h").write_text('#ifndef CAN_H\n#define CAN_H\n#include "ComStack_Types.h"\n#endif\n', encoding="utf-8")
    (inc_dir / "CanIf_Types.h").write_text(
        "#ifndef CANIF_TYPES_H\n"
        "#define CANIF_TYPES_H\n"
        '#include "ComStack_Types.h"\n'
        "typedef enum { CANIF_CS_UNINIT = 0 } CanIf_ControllerModeType;\n"
        "typedef enum { CANIF_GET_OFFLINE = 0 } CanIf_PduGetModeType;\n"
        "typedef enum { CANIF_TxBasicCANMailbox = 0, CANIF_RxBasicCANMailbox } CanIf_MailBoxTypeType;\n"
        "typedef enum { CanIf_SimpleRxIndicationLayout = 0, CanIf_AdvancedRxIndicationLayout } CanIf_RxIndicationLayoutType;\n"
        "typedef void (*CanIf_BusOffNotificationFctType)(uint8 ControllerId);\n"
        "typedef void (*CanIf_CtrlModeIndicationFctType)(uint8 ControllerId, CanIf_ControllerModeType ControllerMode);\n"
        "typedef void (*CanIf_TrcvModeIndicationFctType)(uint8 TransceiverId, uint8 TransceiverMode);\n"
        "typedef void (*CanIf_SimpleRxIndicationFctType)(PduIdType RxPduId, const PduInfoType *PduInfoPtr);\n"
        "typedef union { CanIf_SimpleRxIndicationFctType eSimpleRxIndicationType; } CanIf_RxIndicationFctType;\n"
        "typedef void (*CanIf_TxConfirmationFctType)(PduIdType TxPduId);\n"
        "typedef uint8 CanIf_TxBufferPrioByCanIdBaseType;\n"
        "typedef struct { uint32 CanId; uint8 Sdu[8]; uint8 Length; } CanIf_TxPrioByCanIdType;\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "CanIf_MemMap.h").write_text("/* stub memmap */\n", encoding="utf-8")
    (inc_dir / "CanTp_Cfg.h").write_text(
        "#ifndef CANTP_CFG_H\n#define CANTP_CFG_H\n"
        "#define CanTpConf_CanTpRxNPdu_RxNPdu_0 0u\n"
        "#define CanTpConf_CanTpTxFcNPdu_TxFcNPdu_0 0u\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "CanTp_Cbk.h").write_text(
        "#ifndef CANTP_CBK_H\n#define CANTP_CBK_H\n"
        '#include "ComStack_Types.h"\n'
        "void CanTp_RxIndication(PduIdType id, const PduInfoType *info);\n"
        "void CanTp_TxConfirmation(PduIdType id);\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "PduR_Cfg.h").write_text(
        "#ifndef PDUR_CFG_H\n#define PDUR_CFG_H\n"
        "#define PduRConf_PduRSrcPdu_Src_0 0u\n"
        "#define PduRConf_PduRDestPdu_Dest_0 0u\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "PduR_CanIf.h").write_text(
        "#ifndef PDUR_CANIF_H\n#define PDUR_CANIF_H\n"
        '#include "ComStack_Types.h"\n'
        "void PduR_CanIfRxIndication(PduIdType id, const PduInfoType *info);\n"
        "void PduR_CanIfTxConfirmation(PduIdType id);\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "CanSM_Cbk.h").write_text(
        "#ifndef CANSM_CBK_H\n#define CANSM_CBK_H\n"
        '#include "CanIf_Types.h"\n'
        "void CanSM_ControllerBusOff(uint8 ctrl);\n"
        "void CanSM_ControllerModeIndication(uint8 ctrl, CanIf_ControllerModeType mode);\n"
        "void CanSM_TransceiverModeIndication(uint8 trcv, uint8 mode);\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "Rte_ComM_Type.h").write_text(
        "#ifndef RTE_COMM_TYPE_H\n#define RTE_COMM_TYPE_H\n"
        '#include "Std_Types.h"\n'
        "typedef uint8 ComM_ModeType;\n"
        "typedef uint8 ComM_InhibitionStatusType;\n"
        "typedef uint8 Rte_ModeType_ComMMode;\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "ComM_Types.h").write_text(
        "#ifndef COMM_TYPES_H\n#define COMM_TYPES_H\n"
        '#include "ComStack_Types.h"\n'
        '#include "ComM_GenTypes.h"\n'
        "#define COMM_BUS_TYPE_CAN 0u\n"
        "#define COMM_BUS_TYPE_LIN 3u\n"
        "#define COMM_FULL_COM_NETWORK_REQUESTED 2u\n"
        "#define COMM_FULL_COM_READY_SLEEP 3u\n"
        "#define COMM_GATEWAY_TYPE_NONE 2u\n"
        "typedef uint8 ComM_BusType;\n"
        "typedef uint8 ComM_StateType;\n"
        "typedef uint8 ComM_PncModeType;\n"
        "typedef uint8 ComM_InitStatusType;\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "Com_Types.h").write_text("/* stub Com_Types */\n", encoding="utf-8")
    (inc_dir / "Os.h").write_text("/* stub Os */\n", encoding="utf-8")
    (inc_dir / "Det.h").write_text("/* stub Det */\n", encoding="utf-8")
    (inc_dir / "Rte_ComM.h").write_text("/* stub Rte_ComM */\n", encoding="utf-8")
    (inc_dir / "CanSM_ComM.h").write_text(
        "#ifndef CANSM_COMM_H\n#define CANSM_COMM_H\n"
        '#include "ComStack_Types.h"\n'
        '#include "Rte_ComM_Type.h"\n'
        "Std_ReturnType CanSM_GetCurrentComMode(NetworkHandleType Channel, ComM_ModeType *ComMode);\n"
        "Std_ReturnType CanSM_RequestComMode(NetworkHandleType Channel, ComM_ModeType ComMode);\n#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "CanSM.h").write_text("/* stub CanSM */\n", encoding="utf-8")
    (inc_dir / "LinSM.h").write_text(
        '#include "ComStack_Types.h"\n'
        '#include "Rte_ComM_Type.h"\n'
        'Std_ReturnType LinSM_GetCurrentComMode(NetworkHandleType Channel, ComM_ModeType *ComMode);\n'
        'Std_ReturnType LinSM_RequestComMode(NetworkHandleType Channel, ComM_ModeType ComMode);\n',
        encoding="utf-8",
    )
    (inc_dir / "ComM_MemMap.h").write_text("/* stub ComM memmap */\n", encoding="utf-8")


def _clang_check(c_files, include_dirs) -> None:
    clang_bin = shutil.which("clang")
    if not clang_bin:
        pytest.skip("clang not found in PATH")
    cmd = [clang_bin, "--target=armv8r-none-eabi", "-fsyntax-only", "-Wall", "-Wextra", "-Werror"]
    cmd.extend(f"-I{d}" for d in include_dirs)
    for cf in c_files:
        proc = subprocess.run(cmd + [str(cf)], capture_output=True, text=True)
        assert proc.returncode == 0, f"clang failed for {cf}:\n{proc.stderr}"


def test_canif_csl_generation_and_clang(tmp_path):
    stubs = tmp_path / "stubs"
    _write_stubs(stubs)

    ecuc_def = EcucModuleDef("EcuC", definition_ref="/MICROSAR/EcuC")
    ecuc_cfg = EcucModuleConfiguration("EcuC", definition_ref="/MICROSAR/EcuC")
    pcoll = _c(ecuc_cfg, "EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    ep_rx_tp = _c(pcoll, "Pdu_RxTp", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    ep_rx_com = _c(pcoll, "Pdu_RxCom", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    ep_tx_tp = _c(pcoll, "Pdu_TxTp", "/MICROSAR/EcuC/EcucPduCollection/Pdu")
    ep_tx_com = _c(pcoll, "Pdu_TxCom", "/MICROSAR/EcuC/EcucPduCollection/Pdu")

    trcv_def = EcucModuleDef("CanTrcv", definition_ref="/MICROSAR/CanTrcv")
    trcv_cfg = EcucModuleConfiguration("CanTrcv", definition_ref="/MICROSAR/CanTrcv")
    cpi = _c(trcv_cfg, "CommonPublishedInformation", "/MICROSAR/CanTrcv/CommonPublishedInformation")
    _p(cpi, "VendorId", 30)
    _p(cpi, "VendorApiInfix", "Tle9255", "ECUC-STRING-PARAM-DEF")

    cantp_def = EcucModuleDef("CanTp", definition_ref="/MICROSAR/CanTp")
    cantp_cfg = EcucModuleConfiguration("CanTp", definition_ref="/MICROSAR/CanTp")
    tpcfg = _c(cantp_cfg, "CanTpConfig", "/MICROSAR/CanTp/CanTpConfig")
    tpch = _c(tpcfg, "TPCH_0", "/MICROSAR/CanTp/CanTpConfig/CanTpChannel")
    tprxns = _c(tpch, "RxNSdu_0", "/MICROSAR/CanTp/CanTpConfig/CanTpChannel/CanTpRxNSdu")
    tp_rx_npdu = _c(tprxns, "RxNPdu_0", "/MICROSAR/CanTp/CanTpConfig/CanTpChannel/CanTpRxNSdu/CanTpRxNPdu")
    _r(tp_rx_npdu, "CanTpRxNPduRef", ep_rx_tp.get_path())
    tp_txfc = _c(tprxns, "TxFcNPdu_0", "/MICROSAR/CanTp/CanTpConfig/CanTpChannel/CanTpRxNSdu/CanTpTxFcNPdu")
    _r(tp_txfc, "CanTpTxFcNPduRef", ep_tx_tp.get_path())

    pdur_def = EcucModuleDef("PduR", definition_ref="/MICROSAR/PduR")
    pdur_cfg = EcucModuleConfiguration("PduR", definition_ref="/MICROSAR/PduR")
    prt = _c(pdur_cfg, "PduRRoutingTables", "/MICROSAR/PduR/PduRRoutingTables")
    prtab = _c(prt, "PduRRoutingTable", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable")
    pr_path_rx = _c(prtab, "PathRx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    pr_src = _c(pr_path_rx, "Src_0", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _r(pr_src, "PduRSrcPduRef", ep_rx_com.get_path())
    pr_path_tx = _c(prtab, "PathTx", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    pr_dst = _c(pr_path_tx, "Dest_0", "/MICROSAR/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRDestPdu")
    _r(pr_dst, "PduRDestPduRef", ep_tx_com.get_path())

    canif_def = EcucModuleDef("CanIf", definition_ref="/MICROSAR/CanIf")
    canif_cfg = EcucModuleConfiguration("CanIf", definition_ref="/MICROSAR/CanIf")
    priv = _c(canif_cfg, "CanIfPrivateCfg", "/MICROSAR/CanIf/CanIfPrivateCfg")
    _p(priv, "CanIfPrivateDlcCheck", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(priv, "CanIfTransceiverHandling", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(priv, "CanIfSupportExtendedIds", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(priv, "CanIfTxBufferPrioByCanIdSupport", True, "ECUC-BOOLEAN-PARAM-DEF")

    pub = _c(canif_cfg, "CanIfPublicCfg", "/MICROSAR/CanIf/CanIfPublicCfg")
    _p(pub, "CanIfPublicDevErrorDetect", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(pub, "CanIfPublicTxBuffering", True, "ECUC-BOOLEAN-PARAM-DEF")

    disp = _c(canif_cfg, "CanIfDispatchCfg", "/MICROSAR/CanIf/CanIfDispatchCfg")
    _p(disp, "CanIfDispatchUserCtrlBusOffName", "CanSM_ControllerBusOff", "ECUC-STRING-PARAM-DEF")
    _p(disp, "CanIfDispatchUserCtrlModeIndicationName", "CanSM_ControllerModeIndication", "ECUC-STRING-PARAM-DEF")
    _p(disp, "CanIfDispatchUserTrcvModeIndicationName", "CanSM_TransceiverModeIndication", "ECUC-STRING-PARAM-DEF")

    cdrv = _c(canif_cfg, "CanIfCtrlDrvCfg_0", "/MICROSAR/CanIf/CanIfCtrlDrvCfg")
    _p(cdrv, "CanIfCtrlDrvTxCancellation", False, "ECUC-BOOLEAN-PARAM-DEF")
    ctrl = _c(cdrv, "CT_Motor", "/MICROSAR/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg")
    _p(ctrl, "CanIfCtrlId", 0)

    tdrv = _c(canif_cfg, "CanIfTrcvDrvCfg_0", "/MICROSAR/CanIf/CanIfTrcvDrvCfg")
    trcv = _c(tdrv, "Trcv_0", "/MICROSAR/CanIf/CanIfTrcvDrvCfg/CanIfTrcvCfg")
    _p(trcv, "CanIfTrcvId", 0)

    init = _c(canif_cfg, "CanIfInitCfg", "/MICROSAR/CanIf/CanIfInitCfg")
    hoh = _c(init, "CanIfInitHohCfg", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg")
    hth = _c(hoh, "Hth_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg")
    _r(hth, "CanIfHthCanCtrlIdRef", ctrl.get_path())
    hrh = _c(hoh, "Hrh_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg")
    _r(hrh, "CanIfHrhCanCtrlIdRef", ctrl.get_path())

    buf = _c(init, "Buf_0", "/MICROSAR/CanIf/CanIfInitCfg/CanIfBufferCfg")
    _r(buf, "CanIfBufferHthRef", hth.get_path())

    rx0 = _c(init, "Rx_Tp", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _p(rx0, "CanIfRxPduId", 0)
    _p(rx0, "CanIfRxPduCanId", 0x7EC)
    _p(rx0, "CanIfRxPduDlc", 8)
    _p(rx0, "CanIfRxPduUserRxIndicationUL", "CAN_TP", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx0, "CanIfRxPduUserRxIndicationName", "CanTp_RxIndication", "ECUC-STRING-PARAM-DEF")
    _r(rx0, "CanIfRxPduRef", ep_rx_tp.get_path())

    rx1 = _c(init, "Rx_Com", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _p(rx1, "CanIfRxPduId", 1)
    _p(rx1, "CanIfRxPduCanId", 0x185)
    _p(rx1, "CanIfRxPduDlc", 8)
    _p(rx1, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx1, "CanIfRxPduUserRxIndicationName", "PduR_CanIfRxIndication", "ECUC-STRING-PARAM-DEF")
    _r(rx1, "CanIfRxPduRef", ep_rx_com.get_path())

    tx0 = _c(init, "Tx_Tp", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _p(tx0, "CanIfTxPduId", 0)
    _p(tx0, "CanIfTxPduCanId", 0x7DF)
    _p(tx0, "CanIfTxPduDlc", 8)
    _p(tx0, "CanIfTxPduTruncation", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(tx0, "CanIfTxPduUserTxConfirmationUL", "CAN_TP", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx0, "CanIfTxPduUserTxConfirmationName", "CanTp_TxConfirmation", "ECUC-STRING-PARAM-DEF")
    _r(tx0, "CanIfTxPduBufferRef", buf.get_path())
    _r(tx0, "CanIfTxPduRef", ep_tx_tp.get_path())

    tx1 = _c(init, "Tx_Com", "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
    _p(tx1, "CanIfTxPduId", 1)
    _p(tx1, "CanIfTxPduCanId", 0x224)
    _p(tx1, "CanIfTxPduDlc", 8)
    _p(tx1, "CanIfTxPduTruncation", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(tx1, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx1, "CanIfTxPduUserTxConfirmationName", "PduR_CanIfTxConfirmation", "ECUC-STRING-PARAM-DEF")
    _r(tx1, "CanIfTxPduBufferRef", buf.get_path())
    _r(tx1, "CanIfTxPduRef", ep_tx_com.get_path())

    out_dir = tmp_path / "canif_out"
    gen = CodeGenerator(
        canif_def,
        canif_cfg,
        project_template_dir=_TEMPLATE_PACK,
        all_configurations={
            "CanIf": (canif_def, canif_cfg),
            "CanTrcv": (trcv_def, trcv_cfg),
            "CanTp": (cantp_def, cantp_cfg),
            "PduR": (pdur_def, pdur_cfg),
            "EcuC": (ecuc_def, ecuc_cfg),
        },
    )
    assert gen.generate_all(out_dir, force=True) is True

    inc_dir = out_dir / "CanIf" / "include"
    src_dir = out_dir / "CanIf" / "src"
    assert {p.name for p in inc_dir.iterdir()} == {"CanIf_Can.h", "CanIf_CanTrcv.h", "CanIf_Cfg.h"}
    assert {p.name for p in src_dir.iterdir()} == {"CanIf_Lcfg.c", "CanIf_PBcfg.c"}

    for p in list(inc_dir.iterdir()) + list(src_dir.iterdir()):
        txt = p.read_text(encoding="utf-8")
        assert "[!" not in txt and "!]" not in txt, f"Unexpanded tag in {p.name}"

    lcfg_c = (src_dir / "CanIf_Lcfg.c").read_text(encoding="utf-8")
    assert "CanTpConf_CanTpRxNPdu_RxNPdu_0" in lcfg_c
    assert "CanTpConf_CanTpTxFcNPdu_TxFcNPdu_0" in lcfg_c
    assert "PduRConf_PduRSrcPdu_Src_0" in lcfg_c
    assert "PduRConf_PduRDestPdu_Dest_0" in lcfg_c

    _clang_check([src_dir / "CanIf_Lcfg.c", src_dir / "CanIf_PBcfg.c"], [inc_dir, stubs])


def test_canif_precompile_range_and_shared_cantp_callback(tmp_path):
    def create(parent, definition, name=None, **parameters):
        container = _c(parent, name or definition, f"{parent.definition_ref}/{definition}")
        for parameter, value in parameters.items():
            _p(container, parameter, value)
        return container

    canif_def = EcucModuleDef("CanIf", definition_ref="/MICROSAR/CanIf")
    canif = EcucModuleConfiguration("CanIf", "/MICROSAR/CanIf")
    ecuc_def = EcucModuleDef("EcuC", definition_ref="/MICROSAR/EcuC")
    ecuc = EcucModuleConfiguration("EcuC", "/MICROSAR/EcuC")
    cantp_def = EcucModuleDef("CanTp", definition_ref="/MICROSAR/CanTp")
    cantp = EcucModuleConfiguration("CanTp", "/MICROSAR/CanTp")
    vset_def = EcucModuleDef("vSet", definition_ref="/MICROSAR/vSet")
    vset = EcucModuleConfiguration("vSet", "/MICROSAR/vSet")
    modules = {
        "CanIf": (canif_def, canif),
        "EcuC": (ecuc_def, ecuc),
        "CanTp": (cantp_def, cantp),
        "vSet": (vset_def, vset),
    }
    collection = create(ecuc, "EcucPduCollection")
    rx_pdu = create(collection, "Pdu", "RxFrame")
    range_pdu = create(collection, "Pdu", "RangeFrame")
    tx_pdu = create(collection, "Pdu", "TxFrame")
    channel = create(create(cantp, "CanTpConfig"), "CanTpChannel")
    receiver = create(channel, "CanTpRxNSdu")
    transmitter = create(channel, "CanTpTxNSdu")
    rx_npdu = create(receiver, "CanTpRxNPdu", "RxData", CanTpRxNPduId=0)
    rx_fc = create(transmitter, "CanTpRxFcNPdu", "FlowControl", CanTpRxFcNPduId=0)
    rx_range = create(receiver, "CanTpRxNPdu", "RangeData", CanTpRxNPduId=1)
    tx_npdu = create(transmitter, "CanTpTxNPdu")
    _r(rx_npdu, "CanTpRxNPduRef", rx_pdu.get_path())
    _r(rx_fc, "CanTpRxFcNPduRef", rx_pdu.get_path())
    _r(rx_range, "CanTpRxNPduRef", range_pdu.get_path())
    _r(tx_npdu, "CanTpTxNPduRef", tx_pdu.get_path())

    create(canif, "CanIfPublicCfg", CanIfPublicTxBuffering=True, CanIfPublicHandleTypeEnum="UINT8")
    create(canif, "CanIfPrivateCfg", CanIfPrivateSoftwareFilterType="LINEAR",
           CanIfSupportExtendedIds=True, CanIfTxBufferPrioByCanIdSupport=True)
    create(canif, "CanIfDispatchCfg", CanIfDispatchUserCtrlBusOffUL="CAN_SM",
           CanIfDispatchUserCtrlBusOffName="CanSM_ControllerBusOff",
           CanIfDispatchUserCtrlModeIndicationUL="CAN_SM",
           CanIfDispatchUserCtrlModeIndicationName="CanSM_ControllerModeIndication")
    driver = create(canif, "CanIfCtrlDrvCfg", CanIfCtrlDrvArVersion="CAN_DRV_EQC_AR_431")
    controller = create(driver, "CanIfCtrlCfg", CanIfCtrlId=0)
    init = create(canif, "CanIfInitCfg")
    hoh = create(init, "CanIfInitHohCfg")
    hrh = create(hoh, "CanIfHrhCfg", CanIfHrhSoftwareFilter=True)
    hth = create(hoh, "CanIfHthCfg")
    buffer = create(init, "CanIfBufferCfg", CanIfTxBufferHandlingType="PRIO_BY_CANID")
    _r(hrh, "CanIfHrhCanCtrlIdRef", controller.get_path())
    _r(hrh, "CanIfHrhIdSymRef", "/ActiveEcuC/Can/CanConfigSet/Hrh")
    _r(hth, "CanIfHthCanCtrlIdRef", controller.get_path())
    _r(hth, "CanIfHthIdSymRef", "/ActiveEcuC/Can/CanConfigSet/Hth")
    _r(buffer, "CanIfBufferHthRef", hth.get_path())
    exact = create(init, "CanIfRxPduCfg", "Exact", CanIfRxPduCanId=0x510, CanIfRxPduDlc=8,
                   CanIfRxPduCanIdType="STANDARD_CAN", CanIfRxPduUserRxIndicationUL="CAN_TP",
                   CanIfRxPduUserRxIndicationName="CanTp_RxIndication")
    ranged = create(init, "CanIfRxPduCfg", "Ranged", CanIfRxPduDlc=8,
                    CanIfRxPduCanIdType="STANDARD_CAN", CanIfRxPduUserRxIndicationUL="CAN_TP",
                    CanIfRxPduUserRxIndicationName="CanTp_RxIndication")
    create(ranged, "CanIfRxPduCanIdRange", CanIfRxPduCanIdRangeLowerCanId=0x400,
           CanIfRxPduCanIdRangeUpperCanId=0x43F)
    for item, pdu in ((exact, rx_pdu), (ranged, range_pdu)):
        _r(item, "CanIfRxPduHrhIdRef", hrh.get_path())
        _r(item, "CanIfRxPduRef", pdu.get_path())
    tx = create(init, "CanIfTxPduCfg", CanIfTxPduCanId=0x120, CanIfTxPduDlc=8,
                CanIfTxPduCanIdType="STANDARD_CAN", CanIfTxPduUserTxConfirmationUL="CAN_TP",
                CanIfTxPduUserTxConfirmationName="CanTp_TxConfirmation")
    _r(tx, "CanIfTxPduBufferRef", buffer.get_path())
    _r(tx, "CanIfTxPduRef", tx_pdu.get_path())

    out_dir = tmp_path / "canif_range_out"
    gen = CodeGenerator(
        canif_def,
        canif,
        project_template_dir=_TEMPLATE_PACK,
        all_configurations=modules,
    )
    assert gen.generate_all(out_dir, force=True) is True, gen.last_errors

    lcfg_c = (out_dir / "CanIf" / "src" / "CanIf_Lcfg.c").read_text(encoding="utf-8")
    assert "0x6000043Fu" in lcfg_c and "0x0400u" in lcfg_c
    assert "CanTpConf_CanTpRxNPdu_RangeData" in lcfg_c
    assert "CanTpConf_CanTpRxNPdu_RxData" in lcfg_c
    assert "CANIF_RxBasicCANMailbox" in lcfg_c
    assert "1u  /* RxPduId */" in lcfg_c
    assert "0u  /* /ActiveEcuC/Can/CanConfigSet/Hth */" in lcfg_c

    _p(rx_fc, "CanTpRxFcNPduId", 2)
    gen_err = CodeGenerator(
        canif_def,
        canif,
        project_template_dir=_TEMPLATE_PACK,
        all_configurations=modules,
    )
    assert gen_err.generate_all(tmp_path / "canif_err_out", force=True) is False
    assert any("requires one CanTp Rx API handle" in e for e in gen_err.last_errors)


def test_canif_startapplication_motor_parity(tmp_path):
    import re
    from lxml import etree
    from autosar_configurator.core.parser.arxml_parser import ArxmlParser

    ecuc_dir = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Config\ECUC")
    ref_dir = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Appl\GenData")
    if not ecuc_dir.exists() or not ref_dir.exists():
        pytest.skip("StartApplication_Motor reference project not available")

    parser = ArxmlParser()
    mod_names = {"CanIf", "Can", "CanTrcv", "CanTp", "PduR", "CanNm", "CanSM", "EcuC", "vSet"}
    all_cfgs = {}
    for p in sorted(ecuc_dir.glob("*.arxml")):
        try:
            ms = parser.parse_all_module_configurations(etree.parse(str(p)).getroot())
        except Exception:
            continue
        for m in ms:
            if m.short_name in mod_names:
                all_cfgs[m.short_name] = (EcucModuleDef(m.short_name, definition_ref=m.definition_ref), m)

    canif_def, canif_cfg = all_cfgs["CanIf"]
    gen = CodeGenerator(
        canif_def,
        canif_cfg,
        project_template_dir=_TEMPLATE_PACK,
        all_configurations=all_cfgs,
    )
    assert gen.generate_all(tmp_path, force=True) is True, gen.last_errors

    def _norm_tokens(txt: str):
        no_cmt = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
        res = []
        for line in no_cmt.splitlines():
            s = re.sub(r"\s+", " ", line).strip()
            s = re.sub(r"\s+([,;\)\]}])", r"\1", s)
            s = re.sub(r"([\(\[{])\s+", r"\1", s)
            if s:
                res.append(s)
        return res

    gen_files = {p.name: p for p in (tmp_path / "CanIf").rglob("*") if p.is_file()}
    assert set(gen_files.keys()) == {"CanIf_Can.h", "CanIf_CanTrcv.h", "CanIf_Cfg.h", "CanIf_Lcfg.c", "CanIf_PBcfg.c"}
    for fn, gp in gen_files.items():
        g_txt = gp.read_text(encoding="utf-8")
        r_txt = (ref_dir / fn).read_text(encoding="utf-8")
        assert "[!" not in g_txt and "!]" not in g_txt, f"Unexpanded EB tag in {fn}"
        assert _norm_tokens(g_txt) == _norm_tokens(r_txt), f"Mismatch in {fn}"


def test_canif_wrapped_bswmd_tree(tmp_path):
    """Ensure CanIf templates handle BSWMD-wrapped single-instance containers."""
    def _cdef(parent, name: str, upper: int = 1):
        prefix = parent.definition_ref
        cdef = EcucContainerDef(
            short_name=name,
            definition_ref=f"{prefix}/{name}",
            lower_multiplicity=0,
            upper_multiplicity=upper,
        )
        if isinstance(parent, EcucModuleDef):
            parent.add_container(cdef)
        else:
            parent.add_sub_container(cdef)
        return cdef

    canif_def = EcucModuleDef("CanIf", definition_ref="/AUTOSAR/EcucDefs/CanIf")
    _cdef(canif_def, "CanIfPublicCfg", upper=1)
    _cdef(canif_def, "CanIfPrivateCfg", upper=1)
    _cdef(canif_def, "CanIfDispatchCfg", upper=1)
    ctrl_drv_def = _cdef(canif_def, "CanIfCtrlDrvCfg", upper=-1)
    _cdef(ctrl_drv_def, "CanIfCtrlCfg", upper=-1)
    trcv_drv_def = _cdef(canif_def, "CanIfTrcvDrvCfg", upper=-1)
    _cdef(trcv_drv_def, "CanIfTrcvCfg", upper=-1)

    init_def = _cdef(canif_def, "CanIfInitCfg", upper=1)
    init_def.add_sub_container(
        EcucContainerDef(
            short_name="CanIfInitRefCfgSet",
            definition_ref=f"{init_def.definition_ref}/CanIfInitRefCfgSet",
            lower_multiplicity=1,
            upper_multiplicity=1,
        )
    )
    hoh_def = _cdef(init_def, "CanIfInitHohCfg", upper=1)
    _cdef(hoh_def, "CanIfHrhCfg", upper=-1)
    _cdef(hoh_def, "CanIfHthCfg", upper=-1)
    _cdef(init_def, "CanIfBufferCfg", upper=-1)
    rx_def = _cdef(init_def, "CanIfRxPduCfg", upper=-1)
    range_def = _cdef(rx_def, "CanIfRxPduCanIdRange", upper=1)
    range_def.parameters["CanIfRxPduCanIdRangeLowerCanId"] = EcucParameterDef(
        short_name="CanIfRxPduCanIdRangeLowerCanId",
        param_type=EcucParameterType.INTEGER,
        definition_ref=f"{range_def.definition_ref}/CanIfRxPduCanIdRangeLowerCanId",
    )
    range_def.parameters["CanIfRxPduCanIdRangeUpperCanId"] = EcucParameterDef(
        short_name="CanIfRxPduCanIdRangeUpperCanId",
        param_type=EcucParameterType.INTEGER,
        definition_ref=f"{range_def.definition_ref}/CanIfRxPduCanIdRangeUpperCanId",
    )
    _cdef(init_def, "CanIfTxPduCfg", upper=-1)

    canif = EcucModuleConfiguration("CanIf", "/MICROSAR/CanIf")
    pub = _c(canif, "CanIfPublicCfg", "/MICROSAR/CanIf/CanIfPublicCfg")
    _p(pub, "CanIfPublicTxBuffering", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(pub, "CanIfPublicHandleTypeEnum", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    priv = _c(canif, "CanIfPrivateCfg", "/MICROSAR/CanIf/CanIfPrivateCfg")
    _p(priv, "CanIfPrivateSoftwareFilterType", "LINEAR", "ECUC-ENUMERATION-PARAM-DEF")
    _p(priv, "CanIfSupportExtendedIds", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(priv, "CanIfTxBufferPrioByCanIdSupport", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(priv, "CanIfTransceiverHandling", True, "ECUC-BOOLEAN-PARAM-DEF")
    disp = _c(canif, "CanIfDispatchCfg", "/MICROSAR/CanIf/CanIfDispatchCfg")
    _p(disp, "CanIfDispatchUserCtrlBusOffUL", "CAN_SM", "ECUC-ENUMERATION-PARAM-DEF")
    _p(disp, "CanIfDispatchUserCtrlBusOffName", "CanSM_ControllerBusOff", "ECUC-FUNCTION-NAME-DEF")
    _p(disp, "CanIfDispatchUserCtrlModeIndicationUL", "CAN_SM", "ECUC-ENUMERATION-PARAM-DEF")
    _p(disp, "CanIfDispatchUserCtrlModeIndicationName", "CanSM_ControllerModeIndication", "ECUC-FUNCTION-NAME-DEF")

    drv = _c(canif, "CanIfCtrlDrvCfg_Wrapped", "/MICROSAR/CanIf/CanIfCtrlDrvCfg")
    _p(drv, "CanIfCtrlDrvArVersion", "CAN_DRV_EQC_AR_431", "ECUC-ENUMERATION-PARAM-DEF")
    ctrl = _c(drv, "CT_Wrapped", "/MICROSAR/CanIf/CanIfCtrlDrvCfg/CanIfCtrlCfg")
    _p(ctrl, "CanIfCtrlId", 0)

    trcv_drv = _c(canif, "CanIfTrcvDrvCfg_U12", "/MICROSAR/CanIf/CanIfTrcvDrvCfg")
    trcv = _c(trcv_drv, "CanIfTrcvCfg", "/MICROSAR/CanIf/CanIfTrcvDrvCfg/CanIfTrcvCfg")
    _p(trcv, "CanIfTrcvId", 0)
    _r(trcv, "CanIfTrcvCanTrcvRef", "/ActiveEcuC/CanTrcv/CanTrcvConfigSet/CanTrcvChannel_0")

    trcv_def = EcucModuleDef(
        "CanTrcv",
        definition_ref="/AUTOSAR/EcucDefs/CanTrcv",
        ar_path="/MICROSAR/CanTrcv_Tle9255/CanTrcv",
    )
    trcv_cfg = EcucModuleConfiguration("CanTrcv", definition_ref="/MICROSAR/CanTrcv_Tle9255/CanTrcv")
    trcv_cs = _c(trcv_cfg, "CanTrcvConfigSet", "/MICROSAR/CanTrcv_Tle9255/CanTrcv/CanTrcvConfigSet")
    _c(trcv_cs, "CanTrcvChannel_0", "/MICROSAR/CanTrcv_Tle9255/CanTrcv/CanTrcvConfigSet/CanTrcvChannel")

    init = _c(canif, "CanIfInitCfg", "/MICROSAR/CanIf/CanIfInitCfg")
    hoh = _c(init, "CanIfInitHohCfg", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg")
    hrh = _c(hoh, "HRH_Wrapped", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHrhCfg")
    _p(hrh, "CanIfHrhSoftwareFilter", True, "ECUC-BOOLEAN-PARAM-DEF")
    _r(hrh, "CanIfHrhCanCtrlIdRef", ctrl.get_path())
    _r(hrh, "CanIfHrhIdSymRef", "/ActiveEcuC/Can/CanConfigSet/HRH_Wrapped")
    hth = _c(hoh, "HTH_Wrapped", "/MICROSAR/CanIf/CanIfInitCfg/CanIfInitHohCfg/CanIfHthCfg")
    _r(hth, "CanIfHthCanCtrlIdRef", ctrl.get_path())
    _r(hth, "CanIfHthIdSymRef", "/ActiveEcuC/Can/CanConfigSet/HTH_Wrapped")
    buf = _c(init, "BUF_Wrapped", "/MICROSAR/CanIf/CanIfInitCfg/CanIfBufferCfg")
    _p(buf, "CanIfTxBufferHandlingType", "PRIO_BY_CANID", "ECUC-ENUMERATION-PARAM-DEF")
    _r(buf, "CanIfBufferHthRef", hth.get_path())

    rx1 = _c(init, "Rx_Exact", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _p(rx1, "CanIfRxPduCanId", 0x123)
    _p(rx1, "CanIfRxPduDlc", 8)
    _p(rx1, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx1, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx1, "CanIfRxPduUserRxIndicationName", "PduR_CanIfRxIndication", "ECUC-FUNCTION-NAME-DEF")
    _r(rx1, "CanIfRxPduHrhIdRef", hrh.get_path())

    rx2 = _c(init, "Rx_Range", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg")
    _p(rx2, "CanIfRxPduDlc", 8)
    _p(rx2, "CanIfRxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx2, "CanIfRxPduUserRxIndicationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx2, "CanIfRxPduUserRxIndicationName", "PduR_CanIfRxIndication", "ECUC-FUNCTION-NAME-DEF")
    _r(rx2, "CanIfRxPduHrhIdRef", hrh.get_path())
    rx2_rng = _c(rx2, "CanIfRxPduCanIdRange", "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg/CanIfRxPduCanIdRange")
    _p(rx2_rng, "CanIfRxPduCanIdRangeLowerCanId", 0x300)
    _p(rx2_rng, "CanIfRxPduCanIdRangeUpperCanId", 0x31F)

    for idx, (name, cid) in enumerate((("Tx_A", 0x224), ("Tx_B", 0x225))):
        tx = _c(init, name, "/MICROSAR/CanIf/CanIfInitCfg/CanIfTxPduCfg")
        _p(tx, "CanIfTxPduCanId", cid)
        _p(tx, "CanIfTxPduDlc", 8)
        _p(tx, "CanIfTxPduCanIdType", "STANDARD_CAN", "ECUC-ENUMERATION-PARAM-DEF")
        _p(tx, "CanIfTxPduUserTxConfirmationUL", "PDUR", "ECUC-ENUMERATION-PARAM-DEF")
        _p(tx, "CanIfTxPduUserTxConfirmationName", "PduR_CanIfTxConfirmation", "ECUC-FUNCTION-NAME-DEF")
        _r(tx, "CanIfTxPduBufferRef", buf.get_path())

    gen = CodeGenerator(
        canif_def,
        canif,
        project_template_dir=_TEMPLATE_PACK,
        all_configurations={"CanIf": (canif_def, canif), "CanTrcv": (trcv_def, trcv_cfg)},
    )
    assert gen.generate_all(tmp_path, force=True) is True, gen.last_errors

    can_trcv_h = (tmp_path / "CanIf" / "include" / "CanIf_CanTrcv.h").read_text(encoding="utf-8")
    cfg_h = (tmp_path / "CanIf" / "include" / "CanIf_Cfg.h").read_text(encoding="utf-8")
    lcfg_c = (tmp_path / "CanIf" / "src" / "CanIf_Lcfg.c").read_text(encoding="utf-8")
    assert '#include "CanTrcv_30_Tle9255.h"' in can_trcv_h
    assert "#define CanTrcv_SetOpMode" in cfg_h and "CanTrcv_30_Tle9255_SetOpMode" in cfg_h
    assert "CanIf_30_Tle9255_TrcvModeIndication" in cfg_h
    assert "CanIf_MailBoxConfig[2]" in lcfg_c
    assert "CanIf_RxPduConfig[2]" in lcfg_c
    assert "CanIf_TxPduConfig[2]" in lcfg_c
    assert "CanIf_TxPduQueueIndex[2]" in lcfg_c
    assert "0x0123u" in lcfg_c
    assert "0x0300u" in lcfg_c and "0x6000031Fu" in lcfg_c
    assert "0x0224u" in lcfg_c and "0x0225u" in lcfg_c
    assert "CANIF_RxBasicCANMailbox" in lcfg_c
    assert "CANIF_TxBasicCANMailbox" in lcfg_c


def test_comm_csl_generation_and_clang(tmp_path):
    if not (_SA5_TEMPLATES / "ComM").exists():
        pytest.skip("StartApplication5 ComM templates not available")
    stubs = tmp_path / "stubs"
    _write_stubs(stubs)

    for num_ch in (1, 2):
        out_dir = tmp_path / f"comm_{num_ch}"
        comm_def = EcucModuleDef("ComM", definition_ref="/MICROSAR/ComM")
        comm_cfg = EcucModuleConfiguration("ComM", definition_ref="/MICROSAR/ComM")
        gen_c = _c(comm_cfg, "ComMGeneral", "/MICROSAR/ComM/ComMGeneral")
        _p(gen_c, "ComMDevErrorDetect", True, "ECUC-BOOLEAN-PARAM-DEF")
        _p(gen_c, "ComMModeLimitationEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
        _p(gen_c, "ComMEcuGroupClassification", 3)

        cs = _c(comm_cfg, "ComMConfigSet", "/MICROSAR/ComM/ComMConfigSet")
        usr = _c(cs, "Usr_0", "/MICROSAR/ComM/ComMConfigSet/ComMUser")
        _p(usr, "ComMUserIdentifier", 0)
        for ch_idx in range(num_ch):
            ch = _c(cs, f"Ch_{ch_idx}", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
            _p(ch, "ComMChannelId", ch_idx)

        gen = CodeGenerator(
            comm_def,
            comm_cfg,
            project_template_dir=_SA5_TEMPLATES,
            all_configurations={"ComM": (comm_def, comm_cfg)},
        )
        assert gen.generate_all(out_dir, force=True) is True

        inc_dir = out_dir / "ComM" / "include"
        src_dir = out_dir / "ComM" / "src"
        assert {p.name for p in inc_dir.iterdir()} == {
            "ComM_GenTypes.h",
            "ComM_Lcfg.h",
            "ComM_Cfg.h",
            "ComM_Private_Cfg.h",
        }
        assert {p.name for p in src_dir.iterdir()} == {"ComM_Lcfg.c"}

        for p in list(inc_dir.iterdir()) + list(src_dir.iterdir()):
            txt = p.read_text(encoding="utf-8")
            assert "[!" not in txt and "!]" not in txt, f"Unexpanded tag in {p.name}"

        cfg_h = (inc_dir / "ComM_Cfg.h").read_text(encoding="utf-8")
        lcfg_c = (src_dir / "ComM_Lcfg.c").read_text(encoding="utf-8")
        assert "ComMConf_ComMChannel_Ch_0 0u" in cfg_h
        assert "ComMChannel_0;" in cfg_h
        assert "0x03;" in lcfg_c
        assert "ComM_MainFunction_0(void)" in lcfg_c
        if num_ch == 2:
            assert "ComMChannel_1;" in cfg_h
            assert "ComM_MainFunction_1(void)" in lcfg_c

        _clang_check([src_dir / "ComM_Lcfg.c"], [inc_dir, stubs])


def test_comm_user_request_bytes_and_bus_dispatch(tmp_path):
    if not (_SA5_TEMPLATES / "ComM").exists():
        pytest.skip("StartApplication5 ComM templates not available")
    stubs = tmp_path / "stubs"
    _write_stubs(stubs)
    definition = EcucModuleDef("ComM", definition_ref="/MICROSAR/ComM")
    configuration = EcucModuleConfiguration("ComM", definition_ref=definition.definition_ref)
    general = _c(configuration, "ComMGeneral", f"{definition.definition_ref}/ComMGeneral")
    _p(general, "ComMEcuGroupClassification", 3)
    _p(general, "ComMSynchronousWakeUp", True, "ECUC-BOOLEAN-PARAM-DEF")
    config = _c(configuration, "ComMConfigSet", f"{definition.definition_ref}/ComMConfigSet")
    users = []
    for handle in range(9):
        user = _c(config, f"User{handle}", f"{config.definition_ref}/ComMUser")
        _p(user, "ComMUserIdentifier", handle)
        users.append(user)

    for handle, bus, mode, attachments in ((0, "CAN", "FULL", reversed(users)), (1, "LIN", "NONE", users[:1])):
        channel = _c(config, bus, f"{config.definition_ref}/ComMChannel")
        _p(channel, "ComMChannelId", handle)
        _p(channel, "ComMBusType", f"COMM_BUS_TYPE_{bus}", "ECUC-ENUMERATION-PARAM-DEF")
        network = _c(channel, "Nm", f"{channel.definition_ref}/ComMNetworkManagement")
        _p(network, "ComMNmVariant", mode, "ECUC-ENUMERATION-PARAM-DEF")
        for user in attachments:
            link = _c(channel, user.short_name, f"{channel.definition_ref}/ComMUserPerChannel")
            _r(link, "ComMUserChannel", user.get_path())

    generator = CodeGenerator(definition, configuration, project_template_dir=_SA5_TEMPLATES)
    assert generator.generate_all(tmp_path), generator.last_error
    source = tmp_path / "ComM/src/ComM_Lcfg.c"
    includes = tmp_path / "ComM/include"
    result = source.read_text(encoding="utf-8")
    norm_result = "\n".join(_comm_norm_tokens(result))
    assert "CanSM_GetCurrentComMode, CanSM_RequestComMode" in norm_result
    assert "LinSM_GetCurrentComMode, LinSM_RequestComMode" in norm_result
    assert "ComM_ChannelPb[2] = {\n{ 2u, 0u },\n{ 3u, 2u }" in norm_result
    assert "ComM_User[9] = {\n{ FALSE, 2u, 0u },\n{ FALSE, 3u, 2u }" in norm_result
    # User0 uses the second CAN request byte and the first LIN request byte.
    assert "ComM_UserByteMask[10] = {\n{ 0u, 0xFEu, 0x01u, 1u },\n{ 1u, 0xFEu, 0x01u, 2u },\n{ 0u, 0x7Fu, 0x80u, 0u }" in norm_result
    assert "ComM_UserReqFullCom[3]" in result
    assert "ComM_EcuMWakeUpIndicated[1]" in result
    assert "ComM_NmStartUpIndicated[1]" in result
    assert "ComM_ECUGroupClassInit = 0x0;" in result
    _clang_check([source], [includes, stubs])


def test_real_startapplication_comm_canif_parity():
    if not _REAL_DPA.exists() or not _REAL_GENDATA.exists():
        pytest.skip("Read-only StartApplication1 reference project not available")

    tpl_dir = _SA5_TEMPLATES if _SA5_TEMPLATES.exists() else _TEMPLATE_PACK
    rep = audit_project_templates(
        _REAL_DPA,
        ref_gendata_dir=_REAL_GENDATA,
        template_pack_dir=tpl_dir,
        include_platform_gen=False,
        include_rte_phase2_3=False,
    )
    by_mod = {m.module_name: m for m in rep.module_results}
    canif = by_mod["CanIf"]
    comm = by_mod["ComM"]

    assert canif.status == "OK" and not canif.unexpanded_files
    assert canif.matched_ref_count == 5
    assert canif.define_ref_total > 0 and canif.define_match_total / canif.define_ref_total >= 0.95
    assert canif.sym_match_total == canif.sym_ref_total

    assert comm.status == "OK" and not comm.unexpanded_files
    assert comm.matched_ref_count == 5
    assert comm.define_ref_total > 0 and comm.define_match_total / comm.define_ref_total >= 0.95
    assert comm.sym_match_total == comm.sym_ref_total


def _comm_norm_tokens(text: str):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for raw in text.splitlines():
        s = re.sub(r"//.*", "", raw).strip()
        if not s:
            continue
        if "Generated at:" in raw or "Configuration Tool:" in raw:
            continue
        out.append(re.sub(r"\s+", " ", s))
    return out


def test_comm_startapplication_motor_parity(tmp_path):
    if not (_SA5_TEMPLATES / "ComM").exists() or not _MOTOR_ECUC.exists() or not _MOTOR_GENDATA.exists():
        pytest.skip("StartApplication_Motor or StartApplication5 ComM templates not available")

    parser = ArxmlParser()
    configs = {}
    for p in sorted(_MOTOR_ECUC.glob("*.arxml")):
        try:
            root = etree.parse(str(p)).getroot()
            for mod_cfg in parser.parse_all_module_configurations(root):
                if mod_cfg.short_name:
                    configs[mod_cfg.short_name] = mod_cfg
        except Exception:
            pass

    def _load_bswmd(mod_name: str) -> EcucModuleDef:
        cfg_dir = _SA5_DAVINCI / mod_name / "config"
        if cfg_dir.exists():
            for cand in sorted(cfg_dir.glob("*.arxml")):
                if cand.name.endswith("_Pre.arxml") or cand.name.endswith("_Rec.arxml"):
                    continue
                try:
                    mdef = EcucDefParser().parse_module_def_file(cand)
                    if mdef is not None:
                        return mdef
                except Exception:
                    pass
        return EcucModuleDef(short_name=mod_name, definition_ref=f"/AUTOSAR/EcucDefs/{mod_name}")

    files = ["ComM_Cfg.h", "ComM_GenTypes.h", "ComM_Lcfg.h", "ComM_Private_Cfg.h", "ComM_Lcfg.c"]
    for label, use_real_def in (("real_def", True), ("empty_def", False)):
        all_cfgs = {
            mod: (
                _load_bswmd(mod) if use_real_def else EcucModuleDef(short_name=mod, definition_ref=f"/AUTOSAR/EcucDefs/{mod}"),
                cfg,
            )
            for mod, cfg in configs.items()
        }
        comm_def, comm_cfg = all_cfgs["ComM"]
        out_dir = tmp_path / label
        gen = CodeGenerator(
            comm_def,
            comm_cfg,
            project_template_dir=_SA5_TEMPLATES,
            all_configurations=all_cfgs,
        )
        assert gen.generate_all(out_dir) is True, gen.last_errors
        for fname in files:
            matches = list(out_dir.rglob(fname))
            assert len(matches) == 1
            gen_txt = matches[0].read_text(encoding="utf-8")
            ref_txt = (_MOTOR_GENDATA / fname).read_text(encoding="utf-8")
            assert not re.search(r"\[!.*?!\]", gen_txt)
            assert _comm_norm_tokens(gen_txt) == _comm_norm_tokens(ref_txt), f"Mismatch in {fname} ({label})"


def test_comm_wrapped_bswmd_tree(tmp_path):
    if not (_SA5_TEMPLATES / "ComM").exists():
        pytest.skip("StartApplication5 ComM templates not available")

    def _build_comm_def(pnc_default: bool = False) -> EcucModuleDef:
        mdef = EcucModuleDef("ComM", definition_ref="/Vendor/Wrapped/ComM")
        gen_def = EcucContainerDef("ComMGeneral", definition_ref="/Vendor/Wrapped/ComM/ComMGeneral", lower_multiplicity=1, upper_multiplicity=1)
        gen_def.add_parameter(EcucParameterDef("ComMDevErrorDetect", EcucParameterType.BOOLEAN, default_value=True))
        gen_def.add_parameter(EcucParameterDef("ComMEcuGroupClassification", EcucParameterType.INTEGER, default_value=3))
        gen_def.add_parameter(EcucParameterDef("ComMModeLimitationEnabled", EcucParameterType.BOOLEAN, default_value=True))
        gen_def.add_parameter(EcucParameterDef("ComMPncSupport", EcucParameterType.BOOLEAN, default_value=pnc_default))
        sub_gen = EcucContainerDef("ComMGeneration", definition_ref="/Vendor/Wrapped/ComM/ComMGeneral/ComMGeneration", lower_multiplicity=1, upper_multiplicity=1)
        gen_def.add_sub_container(sub_gen)
        mdef.add_container(gen_def)

        cs_def = EcucContainerDef("ComMConfigSet", definition_ref="/Vendor/Wrapped/ComM/ComMConfigSet", lower_multiplicity=1, upper_multiplicity=1)
        ch_def = EcucContainerDef("ComMChannel", definition_ref="/Vendor/Wrapped/ComM/ComMConfigSet/ComMChannel", lower_multiplicity=1, upper_multiplicity=-1)
        ch_def.add_parameter(EcucParameterDef("ComMChannelId", EcucParameterType.INTEGER))
        ch_def.add_parameter(EcucParameterDef("ComMBusType", EcucParameterType.ENUMERATION, default_value="COMM_BUS_TYPE_CAN"))
        ch_def.add_parameter(EcucParameterDef("ComMMainFunctionPeriod", EcucParameterType.FLOAT, default_value=0.02))
        nm_def = EcucContainerDef("ComMNetworkManagement", definition_ref="/Vendor/Wrapped/ComM/ComMConfigSet/ComMChannel/ComMNetworkManagement", lower_multiplicity=1, upper_multiplicity=1)
        nm_def.add_parameter(EcucParameterDef("ComMNmVariant", EcucParameterType.ENUMERATION, default_value="NONE"))
        ch_def.add_sub_container(nm_def)
        upc_def = EcucContainerDef("ComMUserPerChannel", definition_ref="/Vendor/Wrapped/ComM/ComMConfigSet/ComMChannel/ComMUserPerChannel", lower_multiplicity=0, upper_multiplicity=-1)
        ch_def.add_sub_container(upc_def)
        usr_def = EcucContainerDef("ComMUser", definition_ref="/Vendor/Wrapped/ComM/ComMConfigSet/ComMUser", lower_multiplicity=1, upper_multiplicity=-1)
        usr_def.add_parameter(EcucParameterDef("ComMUserIdentifier", EcucParameterType.INTEGER))
        cs_def.add_sub_container(ch_def)
        cs_def.add_sub_container(usr_def)
        mdef.add_container(cs_def)
        return mdef

    vset_def = EcucModuleDef("vSet", definition_ref="/Vendor/Wrapped/vSet")
    vset_gen_def = EcucContainerDef("vSetGeneral", definition_ref="/Vendor/Wrapped/vSet/vSetGeneral", lower_multiplicity=1, upper_multiplicity=1)
    vset_plat_def = EcucContainerDef("vSetPlatform", definition_ref="/Vendor/Wrapped/vSet/vSetGeneral/vSetPlatform", lower_multiplicity=1, upper_multiplicity=1)
    vset_gen_def.add_sub_container(vset_plat_def)
    vset_def.add_container(vset_gen_def)
    vset_cfg = EcucModuleConfiguration("vSet", definition_ref=vset_def.definition_ref)
    vset_gen = _c(vset_cfg, "vSetGeneral", vset_gen_def.definition_ref)
    vset_plat = _c(vset_gen, "vSetPlatform", vset_plat_def.definition_ref)
    _p(vset_plat, "vSetCpuByteOrder", "LOW_BYTE_FIRST", "ECUC-ENUMERATION-PARAM-DEF")

    ecuc_def = EcucModuleDef("EcuC", definition_ref="/Vendor/Wrapped/EcuC")
    ecuc_gen_def = EcucContainerDef("EcucGeneral", definition_ref="/Vendor/Wrapped/EcuC/EcucGeneral", lower_multiplicity=1, upper_multiplicity=1)
    ecuc_def.add_container(ecuc_gen_def)
    ecuc_cfg = EcucModuleConfiguration("EcuC", definition_ref=ecuc_def.definition_ref)
    _c(ecuc_cfg, "EcucGeneral", ecuc_gen_def.definition_ref)

    dcm_def = EcucModuleDef("Dcm", definition_ref="/Vendor/Wrapped/Dcm")
    dcm_cfg = EcucModuleConfiguration("Dcm", definition_ref=dcm_def.definition_ref)

    comm_def = _build_comm_def(pnc_default=False)
    comm_cfg = EcucModuleConfiguration("ComM", definition_ref=comm_def.definition_ref)
    gen_c = _c(comm_cfg, "ComMGeneral", f"{comm_def.definition_ref}/ComMGeneral")
    _c(gen_c, "ComMGeneration", f"{comm_def.definition_ref}/ComMGeneral/ComMGeneration")
    cs = _c(comm_cfg, "ComMConfigSet", f"{comm_def.definition_ref}/ComMConfigSet")
    usr = _c(cs, "Usr0", f"{comm_def.definition_ref}/ComMConfigSet/ComMUser")
    _p(usr, "ComMUserIdentifier", 0)
    ch = _c(cs, "Ch0", f"{comm_def.definition_ref}/ComMConfigSet/ComMChannel")
    _p(ch, "ComMChannelId", 0)
    _c(ch, "Nm", f"{comm_def.definition_ref}/ComMConfigSet/ComMChannel/ComMNetworkManagement")
    upc = _c(ch, "Upc0", f"{comm_def.definition_ref}/ComMConfigSet/ComMChannel/ComMUserPerChannel")
    _r(upc, "ComMUserChannel", usr.get_path())

    all_cfgs = {
        "ComM": (comm_def, comm_cfg),
        "vSet": (vset_def, vset_cfg),
        "EcuC": (ecuc_def, ecuc_cfg),
        "Dcm": (dcm_def, dcm_cfg),
    }
    gen = CodeGenerator(comm_def, comm_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    ok_dir = tmp_path / "wrapped_ok"
    assert gen.generate_all(ok_dir) is True, gen.last_errors
    lcfg_c = (ok_dir / "ComM" / "src" / "ComM_Lcfg.c").read_text(encoding="utf-8")
    assert "ComM_Channel[1]" in lcfg_c
    assert "ComM_User[1]" in lcfg_c
    assert "ComM_UserReqFullCom[1]" in lcfg_c
    for p in (ok_dir / "ComM").rglob("*"):
        if p.is_file():
            assert not re.search(r"\[!.*?!\]", p.read_text(encoding="utf-8"))

    # Enabling ComMPncSupport must trigger explicit validation error
    comm_cfg_pnc = EcucModuleConfiguration("ComM", definition_ref=comm_def.definition_ref)
    gen_pnc = _c(comm_cfg_pnc, "ComMGeneral", f"{comm_def.definition_ref}/ComMGeneral")
    _p(gen_pnc, "ComMPncSupport", True, "ECUC-BOOLEAN-PARAM-DEF")
    cs_pnc = _c(comm_cfg_pnc, "ComMConfigSet", f"{comm_def.definition_ref}/ComMConfigSet")
    u_pnc = _c(cs_pnc, "Usr0", f"{comm_def.definition_ref}/ComMConfigSet/ComMUser")
    _p(u_pnc, "ComMUserIdentifier", 0)
    c_pnc = _c(cs_pnc, "Ch0", f"{comm_def.definition_ref}/ComMConfigSet/ComMChannel")
    _p(c_pnc, "ComMChannelId", 0)
    all_cfgs["ComM"] = (comm_def, comm_cfg_pnc)
    gen_fail = CodeGenerator(comm_def, comm_cfg_pnc, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen_fail.generate_all(tmp_path / "wrapped_fail") is False
    assert any("ComMPncSupport" in err for err in gen_fail.last_errors)
