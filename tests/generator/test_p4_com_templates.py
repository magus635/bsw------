"""Tests for P4-3 Com pure EB templates (Com_Common.m + 39 headers/sources) and parity audit."""

import re
from pathlib import Path

from lxml import etree
import pytest

from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.generator import CodeGenerator
from autosar_configurator.generator.eb.overlay_engine import OverlayEngine


_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
_TEMPLATE_PACK = _REPO_ROOT / "template_packs" / "davinci"
_SA5_TEMPLATES = Path(r"D:\ARM\bsw\StartApplication5\templates")
_SA5_DAVINCI = Path(r"D:\ARM\bsw\StartApplication5\modules\davinci")
_MOTOR_ECUC = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Config\ECUC")
_MOTOR_GENDATA = Path(r"D:\ARM\bsw\StartApplication_Motor\StartApplication\Appl\GenData")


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


def _norm_c_lines(text: str):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for raw in text.splitlines():
        if "Generated at:" in raw or "Configuration Tool:" in raw:
            continue
        s = re.sub(r"//.*", "", raw).strip()
        if not s:
            continue
        s = re.sub(r"\s+", " ", s)
        s = re.sub(r"\s+([,;\)\]])", r"\1", s)
        out.append(s)
    return out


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


def test_com_startapplication_motor_parity(tmp_path):
    if not (_SA5_TEMPLATES / "Com").exists() or not _MOTOR_ECUC.exists() or not _MOTOR_GENDATA.exists():
        pytest.skip("StartApplication_Motor or StartApplication5 Com templates not available")

    # Architecture guarantees: single Com_Common.m, pure EB in StartApplication5\templates\Com
    com_tpl_dir = _SA5_TEMPLATES / "Com"
    m_files = sorted(p.name for p in com_tpl_dir.glob("*.m"))
    assert m_files == ["Com_Common.m"]
    assert not (_TEMPLATE_PACK / "Com").exists()
    assert not (_SA5_DAVINCI / "Com" / "templates").exists()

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

    ref_files = sorted(
        p.name for p in _MOTOR_GENDATA.glob("Com_*")
        if p.is_file() and p.name != "Com_MemMap.h"
    )
    assert len(ref_files) == 39

    for label, use_real_def in (("real_def", True), ("empty_def", False)):
        all_cfgs = {
            mod: (
                _load_bswmd(mod) if use_real_def else EcucModuleDef(short_name=mod, definition_ref=f"/AUTOSAR/EcucDefs/{mod}"),
                cfg,
            )
            for mod, cfg in configs.items()
        }
        com_def, com_cfg = all_cfgs["Com"]
        out_dir = tmp_path / label
        gen = CodeGenerator(
            com_def,
            com_cfg,
            project_template_dir=_SA5_TEMPLATES,
            all_configurations=all_cfgs,
        )
        assert gen.generate_all(out_dir) is True, gen.last_errors
        gen_files = sorted(p for p in (out_dir / "Com").rglob("*") if p.is_file())
        assert sorted(p.name for p in gen_files) == ref_files
        for p in gen_files:
            gen_txt = p.read_text(encoding="utf-8")
            ref_txt = (_MOTOR_GENDATA / p.name).read_text(encoding="utf-8")
            assert not re.search(r"\[!.*?!\]", gen_txt), f"Unexpanded directive in {p.name} ({label})"
            assert _norm_c_lines(gen_txt) == _norm_c_lines(ref_txt), f"Mismatch in {p.name} ({label})"


def test_com_signal_groups_and_non_identity_pdur(tmp_path):
    if not (_SA5_TEMPLATES / "Com").exists():
        pytest.skip("StartApplication5 Com templates not available")

    def _add_com_tx_mode(tx_ipdu, sub_name: str, mode: str, period: float = 0.0, offset: float = 0.0):
        mt = _c(tx_ipdu, sub_name, f"/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu/ComTxIPdu/{sub_name}")
        cm = _c(mt, "ComTxMode", f"/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu/ComTxIPdu/{sub_name}/ComTxMode")
        _p(cm, "ComTxModeMode", mode, "ECUC-ENUMERATION-PARAM-DEF")
        _p(cm, "ComTxModeNumberOfRepetitions", 0)
        if mode in ("PERIODIC", "MIXED"):
            _p(cm, "ComTxModeTimePeriod", period, "ECUC-FLOAT-PARAM-DEF")
            _p(cm, "ComTxModeTimeOffset", offset, "ECUC-FLOAT-PARAM-DEF")

    # EcuC
    ecuc_def = EcucModuleDef("EcuC", definition_ref="/AUTOSAR/EcucDefs/EcuC")
    ecuc_cfg = EcucModuleConfiguration("EcuC", definition_ref=ecuc_def.definition_ref)
    eg = _c(ecuc_cfg, "EcucGeneral", "/AUTOSAR/EcucDefs/EcuC/EcucGeneral")
    _p(eg, "AtomicVariableAccess", "Atomic32BitAccess", "ECUC-ENUMERATION-PARAM-DEF")
    _p(eg, "AtomicBitAccessInBitfield", False, "ECUC-BOOLEAN-PARAM-DEF")
    pcoll = _c(ecuc_cfg, "EcucPduCollection", "/AUTOSAR/EcucDefs/EcuC/EcucPduCollection")
    ep_rx0 = _c(pcoll, "Pdu_Rx_Grouped", "/AUTOSAR/EcucDefs/EcuC/EcucPduCollection/Pdu")
    _p(ep_rx0, "PduLength", 8)
    ep_rx1 = _c(pcoll, "Pdu_Rx_Always", "/AUTOSAR/EcucDefs/EcuC/EcucPduCollection/Pdu")
    _p(ep_rx1, "PduLength", 4)
    ep_tx0 = _c(pcoll, "Pdu_Tx_Grouped", "/AUTOSAR/EcucDefs/EcuC/EcucPduCollection/Pdu")
    _p(ep_tx0, "PduLength", 8)
    ep_tx1 = _c(pcoll, "Pdu_Tx_Always", "/AUTOSAR/EcucDefs/EcuC/EcucPduCollection/Pdu")
    _p(ep_tx1, "PduLength", 8)

    # PduR (non-identity PduRSourcePduHandleId = 10, 20)
    pdur_def = EcucModuleDef("PduR", definition_ref="/AUTOSAR/EcucDefs/PduR")
    pdur_cfg = EcucModuleConfiguration("PduR", definition_ref=pdur_def.definition_ref)
    rtables = _c(pdur_cfg, "PduRRoutingTables", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables")
    rtable = _c(rtables, "PduRRoutingTable", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables/PduRRoutingTable")
    rpath_tx0 = _c(rtable, "Path_Tx0", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    rsrc_tx0 = _c(rpath_tx0, "Src_Tx0", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _p(rsrc_tx0, "PduRSourcePduHandleId", 10)
    _r(rsrc_tx0, "PduRSrcPduRef", ep_tx0.get_path())
    rpath_tx1 = _c(rtable, "Path_Tx1", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    rsrc_tx1 = _c(rpath_tx1, "Src_Tx1", "/AUTOSAR/EcucDefs/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _p(rsrc_tx1, "PduRSourcePduHandleId", 20)
    _r(rsrc_tx1, "PduRSrcPduRef", ep_tx1.get_path())

    com_def = EcucModuleDef("Com", definition_ref="/AUTOSAR/EcucDefs/Com")
    com_cfg = EcucModuleConfiguration("Com", definition_ref=com_def.definition_ref)

    pbsw = _c(pdur_cfg, "PduRBswModules_Com", "/AUTOSAR/EcucDefs/PduR/PduRBswModules")
    _r(pbsw, "PduRBswModuleRef", "/Com")
    _p(pbsw, "PduRCommunicationInterface", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(pbsw, "PduRTransportProtocol", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(pbsw, "PduRTxConfirmation", True, "ECUC-BOOLEAN-PARAM-DEF")

    # Com
    cgen = _c(com_cfg, "ComGeneral", "/AUTOSAR/EcucDefs/Com/ComGeneral")
    _p(cgen, "ComConfigurationUseDet", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(cgen, "ComSafeBswChecks", True, "ECUC-BOOLEAN-PARAM-DEF")
    cgen.add_multi_parameter_value("ComUserCbkHeaderFile", "Custom_ComCbk.h", "/AUTOSAR/EcucDefs/Com/ComGeneral/ComUserCbkHeaderFile", 0)
    copt = _c(com_cfg, "ComOptimization", "/AUTOSAR/EcucDefs/Com/ComOptimization")
    _p(copt, "ComRxProcessingISRLockThreshold", 1)
    _p(copt, "ComTxProcessingISRLockThreshold", 1)
    _p(copt, "ComIPduGroupISRLockThreshold", 1)

    ccfg = _c(com_cfg, "ComConfig", "/AUTOSAR/EcucDefs/Com/ComConfig")
    mf_rx = _c(ccfg, "ComMainFunctionRx", "/AUTOSAR/EcucDefs/Com/ComConfig/ComMainFunctionRx")
    _p(mf_rx, "ComMainFunctionRxHandleId", 0)
    _p(mf_rx, "ComMainRxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")
    mf_tx = _c(ccfg, "ComMainFunctionTx", "/AUTOSAR/EcucDefs/Com/ComConfig/ComMainFunctionTx")
    _p(mf_tx, "ComMainFunctionTxHandleId", 0)
    _p(mf_tx, "ComMainTxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")

    grp_rx = _c(ccfg, "Grp_Rx", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPduGroup")
    _p(grp_rx, "ComIPduGroupHandleId", 0)
    grp_tx = _c(ccfg, "Grp_Tx", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPduGroup")
    _p(grp_tx, "ComIPduGroupHandleId", 1)

    # Rx Signals: grouped LE (uint8), grouped BE (uint16), plus ungrouped Rx signal (uint32)
    rx_sig_always = _c(ccfg, "RxSig_Always", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignal")
    _p(rx_sig_always, "ComHandleId", 0)
    _p(rx_sig_always, "ComSignalType", "UINT32", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_sig_always, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_sig_always, "ComBitPosition", 0)
    _p(rx_sig_always, "ComBitSize", 32)
    _p(rx_sig_always, "ComSignalInitValue", 0)

    rx_sg = _c(ccfg, "RxSigGrp_0", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup")
    _p(rx_sg, "ComHandleId", 0)
    rx_gs_le = _c(rx_sg, "RxGS_LE8", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _p(rx_gs_le, "ComHandleId", 1)
    _p(rx_gs_le, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_gs_le, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_gs_le, "ComBitPosition", 0)
    _p(rx_gs_le, "ComBitSize", 8)
    _p(rx_gs_le, "ComSignalInitValue", 5)

    rx_gs_be = _c(rx_sg, "RxGS_BE16", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _p(rx_gs_be, "ComHandleId", 2)
    _p(rx_gs_be, "ComSignalType", "UINT16", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_gs_be, "ComSignalEndianness", "BIG_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(rx_gs_be, "ComBitPosition", 23)
    _p(rx_gs_be, "ComBitSize", 16)
    _p(rx_gs_be, "ComSignalInitValue", 0x1234)

    # Tx Signals: identical 8-byte zero-initialized payloads -> deduplicated TxPduInitValue (size = 8)
    tx_sig_always = _c(ccfg, "TxSig_Always", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignal")
    _p(tx_sig_always, "ComHandleId", 0)
    _p(tx_sig_always, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_sig_always, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_sig_always, "ComBitPosition", 0)
    _p(tx_sig_always, "ComBitSize", 8)
    _p(tx_sig_always, "ComSignalInitValue", 0xA5)
    _p(tx_sig_always, "ComTransferProperty", "TRIGGERED", "ECUC-ENUMERATION-PARAM-DEF")

    tx_sg = _c(ccfg, "TxSigGrp_0", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup")
    _p(tx_sg, "ComHandleId", 0)
    tx_gs0 = _c(tx_sg, "TxGS_LE8", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _p(tx_gs0, "ComHandleId", 1)
    _p(tx_gs0, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_gs0, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_gs0, "ComBitPosition", 0)
    _p(tx_gs0, "ComBitSize", 8)
    _p(tx_gs0, "ComSignalInitValue", 0xA5)
    _p(tx_gs0, "ComTransferProperty", "PENDING", "ECUC-ENUMERATION-PARAM-DEF")

    tx_gs1 = _c(tx_sg, "TxGS_BE16", "/AUTOSAR/EcucDefs/Com/ComConfig/ComSignalGroup/ComGroupSignal")
    _p(tx_gs1, "ComHandleId", 2)
    _p(tx_gs1, "ComSignalType", "UINT16", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_gs1, "ComSignalEndianness", "BIG_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
    _p(tx_gs1, "ComBitPosition", 23)
    _p(tx_gs1, "ComBitSize", 16)
    _p(tx_gs1, "ComSignalInitValue", 0)
    _p(tx_gs1, "ComTransferProperty", "PENDING", "ECUC-ENUMERATION-PARAM-DEF")

    # Rx IPDUs (1 grouped, 1 ungrouped always-active)
    pdu_rx0 = _c(ccfg, "ComIPdu_Rx_Grouped", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu")
    _p(pdu_rx0, "ComIPduHandleId", 0)
    _p(pdu_rx0, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_rx0, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_rx0, "ComIPduSignalProcessing", "DEFERRED", "ECUC-ENUMERATION-PARAM-DEF")
    _r(pdu_rx0, "ComPduIdRef", ep_rx0.get_path())
    _r(pdu_rx0, "ComIPduMainFunctionRef", mf_rx.get_path())
    _r(pdu_rx0, "ComIPduGroupRef", grp_rx.get_path())
    _r(pdu_rx0, "ComIPduSignalGroupRef", rx_sg.get_path())

    pdu_rx1 = _c(ccfg, "ComIPdu_Rx_Always", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu")
    _p(pdu_rx1, "ComIPduHandleId", 1)
    _p(pdu_rx1, "ComIPduDirection", "RECEIVE", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_rx1, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_rx1, "ComIPduSignalProcessing", "DEFERRED", "ECUC-ENUMERATION-PARAM-DEF")
    _r(pdu_rx1, "ComPduIdRef", ep_rx1.get_path())
    _r(pdu_rx1, "ComIPduMainFunctionRef", mf_rx.get_path())
    _r(pdu_rx1, "ComIPduSignalRef", rx_sig_always.get_path())

    # Tx IPDUs (1 grouped with MIXED/PERIODIC modes, 1 ungrouped always-active with DIRECT/NONE)
    pdu_tx0 = _c(ccfg, "ComIPdu_Tx_Grouped", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu")
    _p(pdu_tx0, "ComIPduHandleId", 0)
    _p(pdu_tx0, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_tx0, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_tx0, "ComIPduSignalProcessing", "DEFERRED", "ECUC-ENUMERATION-PARAM-DEF")
    _r(pdu_tx0, "ComPduIdRef", ep_tx0.get_path())
    _r(pdu_tx0, "ComIPduMainFunctionRef", mf_tx.get_path())
    _r(pdu_tx0, "ComIPduGroupRef", grp_tx.get_path())
    _r(pdu_tx0, "ComIPduSignalGroupRef", tx_sg.get_path())
    tx_ipdu0 = _c(pdu_tx0, "ComTxIPdu", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu/ComTxIPdu")
    _p(tx_ipdu0, "ComTxIPduUnusedAreasDefault", 0)
    _add_com_tx_mode(tx_ipdu0, "ComTxModeTrue", "MIXED", period=0.1, offset=0.02)
    _add_com_tx_mode(tx_ipdu0, "ComTxModeFalse", "PERIODIC", period=0.2, offset=0.0)

    pdu_tx1 = _c(ccfg, "ComIPdu_Tx_Always", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu")
    _p(pdu_tx1, "ComIPduHandleId", 1)
    _p(pdu_tx1, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_tx1, "ComIPduType", "NORMAL", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_tx1, "ComIPduSignalProcessing", "DEFERRED", "ECUC-ENUMERATION-PARAM-DEF")
    _r(pdu_tx1, "ComPduIdRef", ep_tx1.get_path())
    _r(pdu_tx1, "ComIPduMainFunctionRef", mf_tx.get_path())
    _r(pdu_tx1, "ComIPduSignalRef", tx_sig_always.get_path())
    tx_ipdu1 = _c(pdu_tx1, "ComTxIPdu", "/AUTOSAR/EcucDefs/Com/ComConfig/ComIPdu/ComTxIPdu")
    _p(tx_ipdu1, "ComTxIPduUnusedAreasDefault", 0)
    _add_com_tx_mode(tx_ipdu1, "ComTxModeTrue", "DIRECT")
    _add_com_tx_mode(tx_ipdu1, "ComTxModeFalse", "NONE")

    all_cfgs = {
        "Com": (com_def, com_cfg),
        "EcuC": (ecuc_def, ecuc_cfg),
        "PduR": (pdur_def, pdur_cfg),
    }
    gen = CodeGenerator(com_def, com_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    out_dir = tmp_path / "sg_pdur"
    assert gen.generate_all(out_dir) is True, gen.last_errors

    com_out = out_dir / "Com"
    for p in com_out.rglob("*"):
        if p.is_file():
            assert not re.search(r"\[!.*?!\]", p.read_text(encoding="utf-8")), f"Unexpanded directive in {p.name}"

    lcfg_c = (com_out / "src" / "Com_Lcfg.c").read_text(encoding="utf-8")
    lcfg_h = (com_out / "include" / "Com_Lcfg.h").read_text(encoding="utf-8")
    cfg_h = (com_out / "include" / "Com_Cfg.h").read_text(encoding="utf-8")
    ipdu_grp_h = (com_out / "include" / "Com_Cfg_IPduGroupHdlr.h").read_text(encoding="utf-8")
    tx_buf_h = (com_out / "include" / "Com_Cfg_TxBuffer.h").read_text(encoding="utf-8")
    deser_h = (com_out / "include" / "Com_Cfg_Deserializer.h").read_text(encoding="utf-8")
    ser_h = (com_out / "include" / "Com_Cfg_Serializer.h").read_text(encoding="utf-8")
    cbk_h = (com_out / "include" / "Com_Cbk.h").read_text(encoding="utf-8")

    # Signal groups & group signals (1-row Rx/TxSigGrpInfo tables constant-fold into Com_Lcfg.h)
    assert "#define Com_GetSizeOfRxSigGrpInfoOfPCConfig() 1u" in lcfg_h
    assert "#define Com_GetSizeOfTxSigGrpInfoOfPCConfig() 1u" in lcfg_h
    assert "#define Com_GetSizeOfTxGrpSigInfoOfPCConfig() 2u" in lcfg_h
    assert "Com_TxGrpSigInfo[2]" in lcfg_c
    assert "Com_TxSigGrpMask[" in lcfg_c
    # Always-active Rx and Tx PDUs & IPduGroupHdlr
    assert "#define Com_GetSizeOfAlwaysActiveRxComIPdusOfPCConfig() 1u" in lcfg_h
    assert "#define Com_GetSizeOfAlwaysActiveTxComIPdusOfPCConfig() 1u" in lcfg_h
    assert "#define COM_ALWAYSACTIVERXCOMIPDUS STD_ON" in lcfg_h
    assert "#define COM_ALWAYSACTIVETXCOMIPDUS STD_ON" in lcfg_h
    assert "Com_GetRxPduInfoIdxOfAlwaysActiveRxComIPdus" in ipdu_grp_h
    assert "Com_GetTxPduInfoIdxOfAlwaysActiveTxComIPdus" in ipdu_grp_h
    # Non-identity PduR source PDU handle IDs (10u and 20u) & Tx init-image deduplication
    assert "Com_TxPduInfo[2]" in lcfg_c
    assert "10u" in lcfg_c and "20u" in lcfg_c
    assert "Com_TxPduInitValue[8]" in lcfg_c and "0xA5u" in lcfg_c
    # Callback header, platform, endianness, and unit headers
    assert '#include "Custom_ComCbk.h"' in lcfg_c
    assert "#define ComConf_ComIPdu_ComIPdu_Rx_Grouped 0u" in cbk_h
    assert "COM_PROCESSOR_TONGXIN_THA6206" in cfg_h
    assert "#define COM_EXISTS_BIG_ENDIAN_SIGNALENDIANNESSOFDESERIALIZERINFO STD_ON" in lcfg_h
    assert "#define COM_EXISTS_LITTLE_ENDIAN_SIGNALENDIANNESSOFDESERIALIZERINFO STD_ON" in lcfg_h
    assert "#define COM_EXISTS_BIG_ENDIAN_SIGNALENDIANNESSOFSERIALIZERINFO STD_ON" in lcfg_h
    assert "#define COM_EXISTS_LITTLE_ENDIAN_SIGNALENDIANNESSOFSERIALIZERINFO STD_ON" in lcfg_h
    assert "Com_GetSizeOfTxSigGrpMask" in tx_buf_h
    assert "Com_GetSignalEndiannessOfDeserializerInfo" in deser_h
    assert "Com_GetSignalEndiannessOfSerializerInfo" in ser_h


def test_com_wrapped_bswmd_tree(tmp_path):
    if not (_SA5_TEMPLATES / "Com").exists():
        pytest.skip("StartApplication5 Com templates not available")

    def _build_com_def(metadata_default: bool = False) -> EcucModuleDef:
        mdef = EcucModuleDef("Com", definition_ref="/Vendor/Wrapped/Com")
        gen_def = EcucContainerDef("ComGeneral", definition_ref="/Vendor/Wrapped/Com/ComGeneral", lower_multiplicity=1, upper_multiplicity=1)
        gen_def.add_parameter(EcucParameterDef("ComMetaDataSupport", EcucParameterType.BOOLEAN, default_value=metadata_default))
        gen_def.add_parameter(EcucParameterDef("ComConfigurationUseDet", EcucParameterType.BOOLEAN, default_value=True))
        gen_def.add_parameter(EcucParameterDef("ComSafeBswChecks", EcucParameterType.BOOLEAN, default_value=True))
        mdef.add_container(gen_def)

        cfg_def = EcucContainerDef("ComConfig", definition_ref="/Vendor/Wrapped/Com/ComConfig", lower_multiplicity=1, upper_multiplicity=1)
        mfrx_def = EcucContainerDef("ComMainFunctionRx", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComMainFunctionRx", lower_multiplicity=1, upper_multiplicity=1)
        mfrx_def.add_parameter(EcucParameterDef("ComMainFunctionRxHandleId", EcucParameterType.INTEGER, default_value=0))
        mfrx_def.add_parameter(EcucParameterDef("ComMainRxTimeBase", EcucParameterType.FLOAT, default_value=0.01))
        mftx_def = EcucContainerDef("ComMainFunctionTx", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComMainFunctionTx", lower_multiplicity=1, upper_multiplicity=1)
        mftx_def.add_parameter(EcucParameterDef("ComMainFunctionTxHandleId", EcucParameterType.INTEGER, default_value=0))
        mftx_def.add_parameter(EcucParameterDef("ComMainTxTimeBase", EcucParameterType.FLOAT, default_value=0.01))
        sig_def = EcucContainerDef("ComSignal", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComSignal", lower_multiplicity=0, upper_multiplicity=-1)
        sig_def.add_parameter(EcucParameterDef("ComHandleId", EcucParameterType.INTEGER))
        sig_def.add_parameter(EcucParameterDef("ComSignalType", EcucParameterType.ENUMERATION, default_value="UINT8"))
        sig_def.add_parameter(EcucParameterDef("ComSignalEndianness", EcucParameterType.ENUMERATION, default_value="LITTLE_ENDIAN"))
        sig_def.add_parameter(EcucParameterDef("ComBitPosition", EcucParameterType.INTEGER, default_value=0))
        ipdu_def = EcucContainerDef("ComIPdu", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu", lower_multiplicity=0, upper_multiplicity=-1)
        ipdu_def.add_parameter(EcucParameterDef("ComIPduHandleId", EcucParameterType.INTEGER))
        ipdu_def.add_parameter(EcucParameterDef("ComIPduDirection", EcucParameterType.ENUMERATION))
        txi_def = EcucContainerDef("ComTxIPdu", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu/ComTxIPdu", lower_multiplicity=0, upper_multiplicity=1)
        mt_def = EcucContainerDef("ComTxModeTrue", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue", lower_multiplicity=0, upper_multiplicity=1)
        mf_def = EcucContainerDef("ComTxModeFalse", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeFalse", lower_multiplicity=0, upper_multiplicity=1)
        tm_t_def = EcucContainerDef("ComTxMode", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue/ComTxMode", lower_multiplicity=0, upper_multiplicity=1)
        tm_t_def.add_parameter(EcucParameterDef("ComTxModeMode", EcucParameterType.ENUMERATION, default_value="NONE"))
        tm_f_def = EcucContainerDef("ComTxMode", definition_ref="/Vendor/Wrapped/Com/ComConfig/ComIPdu/ComTxIPdu/ComTxModeFalse/ComTxMode", lower_multiplicity=0, upper_multiplicity=1)
        tm_f_def.add_parameter(EcucParameterDef("ComTxModeMode", EcucParameterType.ENUMERATION, default_value="NONE"))
        mt_def.add_sub_container(tm_t_def)
        mf_def.add_sub_container(tm_f_def)
        txi_def.add_sub_container(mt_def)
        txi_def.add_sub_container(mf_def)
        ipdu_def.add_sub_container(txi_def)
        cfg_def.add_sub_container(mfrx_def)
        cfg_def.add_sub_container(mftx_def)
        cfg_def.add_sub_container(sig_def)
        cfg_def.add_sub_container(ipdu_def)
        mdef.add_container(cfg_def)
        return mdef

    ecuc_def = EcucModuleDef("EcuC", definition_ref="/Vendor/Wrapped/EcuC")
    ecuc_cfg = EcucModuleConfiguration("EcuC", definition_ref=ecuc_def.definition_ref)
    _c(ecuc_cfg, "EcucGeneral", "/Vendor/Wrapped/EcuC/EcucGeneral")
    epcoll = _c(ecuc_cfg, "EcucPduCollection", "/Vendor/Wrapped/EcuC/EcucPduCollection")
    ep0 = _c(epcoll, "Pdu0", "/Vendor/Wrapped/EcuC/EcucPduCollection/Pdu")
    _p(ep0, "PduLength", 8)

    pdur_def = EcucModuleDef("PduR", definition_ref="/Vendor/Wrapped/PduR")
    pdur_cfg = EcucModuleConfiguration("PduR", definition_ref=pdur_def.definition_ref)
    rt = _c(pdur_cfg, "PduRRoutingTables", "/Vendor/Wrapped/PduR/PduRRoutingTables")
    rtb = _c(rt, "PduRRoutingTable", "/Vendor/Wrapped/PduR/PduRRoutingTables/PduRRoutingTable")
    rp = _c(rtb, "Path0", "/Vendor/Wrapped/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath")
    rsrc = _c(rp, "Src0", "/Vendor/Wrapped/PduR/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu")
    _p(rsrc, "PduRSourcePduHandleId", 0)
    _r(rsrc, "PduRSrcPduRef", ep0.get_path())
    pbsw = _c(pdur_cfg, "PduRBswModules", "/Vendor/Wrapped/PduR/PduRBswModules")
    _r(pbsw, "PduRBswModuleRef", "/Com")
    _p(pbsw, "PduRCommunicationInterface", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(pbsw, "PduRTransportProtocol", False, "ECUC-BOOLEAN-PARAM-DEF")

    def _build_com_cfg(mdef: EcucModuleDef, with_metadata: bool) -> EcucModuleConfiguration:
        cfg = EcucModuleConfiguration("Com", definition_ref=mdef.definition_ref)
        gen_c = _c(cfg, "ComGeneral", f"{mdef.definition_ref}/ComGeneral")
        if with_metadata:
            _p(gen_c, "ComMetaDataSupport", True, "ECUC-BOOLEAN-PARAM-DEF")
        cc = _c(cfg, "ComConfig", f"{mdef.definition_ref}/ComConfig")
        mfrx = _c(cc, "ComMainFunctionRx", f"{mdef.definition_ref}/ComConfig/ComMainFunctionRx")
        _p(mfrx, "ComMainFunctionRxHandleId", 0)
        _p(mfrx, "ComMainRxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")
        mftx = _c(cc, "ComMainFunctionTx", f"{mdef.definition_ref}/ComConfig/ComMainFunctionTx")
        _p(mftx, "ComMainFunctionTxHandleId", 0)
        _p(mftx, "ComMainTxTimeBase", 0.01, "ECUC-FLOAT-PARAM-DEF")
        sig = _c(cc, "TxSig0", f"{mdef.definition_ref}/ComConfig/ComSignal")
        _p(sig, "ComHandleId", 0)
        _p(sig, "ComSignalType", "UINT8", "ECUC-ENUMERATION-PARAM-DEF")
        _p(sig, "ComSignalEndianness", "LITTLE_ENDIAN", "ECUC-ENUMERATION-PARAM-DEF")
        _p(sig, "ComBitPosition", 0)
        _p(sig, "ComBitSize", 8)
        _p(sig, "ComSignalInitValue", 0)
        ipdu = _c(cc, "TxIpdu0", f"{mdef.definition_ref}/ComConfig/ComIPdu")
        _p(ipdu, "ComIPduHandleId", 0)
        _p(ipdu, "ComIPduDirection", "SEND", "ECUC-ENUMERATION-PARAM-DEF")
        _r(ipdu, "ComPduIdRef", ep0.get_path())
        _r(ipdu, "ComIPduMainFunctionRef", mftx.get_path())
        _r(ipdu, "ComIPduSignalRef", sig.get_path())
        txi = _c(ipdu, "ComTxIPdu", f"{mdef.definition_ref}/ComConfig/ComIPdu/ComTxIPdu")
        mt = _c(txi, "ComTxModeTrue", f"{mdef.definition_ref}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue")
        cmt = _c(mt, "ComTxMode", f"{mdef.definition_ref}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue/ComTxMode")
        _p(cmt, "ComTxModeMode", "DIRECT", "ECUC-ENUMERATION-PARAM-DEF")
        mf = _c(txi, "ComTxModeFalse", f"{mdef.definition_ref}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeFalse")
        cmf = _c(mf, "ComTxMode", f"{mdef.definition_ref}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeFalse/ComTxMode")
        _p(cmf, "ComTxModeMode", "NONE", "ECUC-ENUMERATION-PARAM-DEF")
        return cfg

    com_def = _build_com_def(metadata_default=False)
    com_cfg = _build_com_cfg(com_def, with_metadata=False)
    all_cfgs = {"Com": (com_def, com_cfg), "EcuC": (ecuc_def, ecuc_cfg), "PduR": (pdur_def, pdur_cfg)}

    gen_ok = CodeGenerator(com_def, com_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    ok_dir = tmp_path / "wrapped_ok"
    assert gen_ok.generate_all(ok_dir) is True, gen_ok.last_errors
    wrapped_lcfg_h = (ok_dir / "Com" / "include" / "Com_Lcfg.h").read_text(encoding="utf-8")
    wrapped_lcfg_c = (ok_dir / "Com" / "src" / "Com_Lcfg.c").read_text(encoding="utf-8")
    assert "#define Com_GetSizeOfTxPduInfoOfPCConfig() 1u" in wrapped_lcfg_h
    assert "#define Com_GetSizeOfTxSigInfoOfPCConfig() 1u" in wrapped_lcfg_h
    assert "Com_TxBuffer[8]" in wrapped_lcfg_c
    for p in (ok_dir / "Com").rglob("*"):
        if p.is_file():
            assert not re.search(r"\[!.*?!\]", p.read_text(encoding="utf-8")), f"Unexpanded directive in {p.name}"

    com_cfg_bad = _build_com_cfg(com_def, with_metadata=True)
    all_cfgs["Com"] = (com_def, com_cfg_bad)
    gen_fail = CodeGenerator(com_def, com_cfg_bad, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen_fail.generate_all(tmp_path / "wrapped_fail") is False
    assert any("metadata" in err.lower() for err in gen_fail.last_errors)


def test_overlay_empty_def_multi_parameter_values():
    empty_def = EcucModuleDef("Com", definition_ref="/AUTOSAR/EcucDefs/Com")
    cfg = EcucModuleConfiguration("Com", definition_ref="/AUTOSAR/EcucDefs/Com")
    gen_c = _c(cfg, "ComGeneral", "/AUTOSAR/EcucDefs/Com/ComGeneral")
    gen_c.add_multi_parameter_value("ComUserCbkHeaderFile", "A.h", "/AUTOSAR/EcucDefs/Com/ComGeneral/ComUserCbkHeaderFile", 0)
    gen_c.add_multi_parameter_value("ComUserCbkHeaderFile", "B.h", "/AUTOSAR/EcucDefs/Com/ComGeneral/ComUserCbkHeaderFile", 1)

    root_node = OverlayEngine(strict=False).build_configuration_tree(empty_def, cfg)
    gen_node = root_node.get_child("ComGeneral")
    assert gen_node is not None
    wrapper = gen_node.get_child("ComUserCbkHeaderFile")
    assert wrapper is not None and wrapper.is_wrapper is True
    assert [child.value for child in wrapper.children] == ["A.h", "B.h"]
