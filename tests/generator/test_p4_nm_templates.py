"""Tests for pure EB Template Nm code generator and Java DaVinci parity."""

import difflib
import hashlib
import re
import shutil
import subprocess
from pathlib import Path

from lxml import etree
import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.generator import CodeGenerator


_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
_SA5_TEMPLATES = Path(r"D:\ARM\bsw\StartApplication5\templates")
_SA5_CONFIG = Path(r"D:\ARM\bsw\StartApplication5\config")
_P5_ROOT = Path(r"D:\ARM\bsw\project5\StartApplication")
_P5_TEMPLATES = _P5_ROOT / "templates"
_P5_CONFIG = _P5_ROOT / "config"
_REF_DAVINCI = Path(r"D:\ARM\bsw\temp1\davinci")
_NM_BSWMD = Path(r"D:\Auto_ToolAndFirmware\ConfigureTool\CBD2401366_D01\Components\Nm\BSWMD\Nm_bswmd.arxml")


def _c(parent, short_name: str, def_ref: str, dest_type: str = "ECUC-PARAM-CONF-CONTAINER-DEF") -> EcucContainerValue:
    c = EcucContainerValue(
        short_name=short_name,
        definition_ref=def_ref,
        def_dest_type=dest_type,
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


def _write_nm_stubs(inc_dir: Path) -> None:
    inc_dir.mkdir(parents=True, exist_ok=True)
    (inc_dir / "Std_Types.h").write_text(
        "#ifndef STD_TYPES_H\n"
        "#define STD_TYPES_H\n"
        "typedef unsigned char boolean;\n"
        "typedef unsigned char uint8;\n"
        "typedef unsigned short uint16;\n"
        "typedef unsigned long uint32;\n"
        "typedef unsigned long uint8_least;\n"
        "typedef uint8 Std_ReturnType;\n"
        "#define TRUE ((boolean)1u)\n"
        "#define FALSE ((boolean)0u)\n"
        "#define STD_ON 1u\n"
        "#define STD_OFF 0u\n"
        "#define NULL_PTR ((void*)0)\n"
        "#define AUTOMATIC\n"
        "#define CONST(t, m) const t\n"
        "#define VAR(t, m) t\n"
        "#define P2CONST(t, a, m) const t *\n"
        "#define P2VAR(t, a, m) t *\n"
        "#define P2FUNC(r, m, fn) r (*fn)\n"
        "#define CONSTP2CONST(t, a, m) const t * const\n"
        "#define CONSTP2VAR(t, a, m) t * const\n"
        "#define FUNC(r, m) r\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "ComStack_Types.h").write_text(
        "#ifndef COMSTACK_TYPES_H\n"
        "#define COMSTACK_TYPES_H\n"
        '#include "Std_Types.h"\n'
        "typedef uint16 PduLengthType;\n"
        "typedef uint8 NetworkHandleType;\n"
        "typedef uint16 PNCHandleType;\n"
        "typedef struct { uint8 *SduDataPtr; PduLengthType SduLength; } PduInfoType;\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "NmStack_Types.h").write_text(
        "#ifndef NMSTACK_TYPES_H\n"
        "#define NMSTACK_TYPES_H\n"
        "typedef enum { NM_STATE_UNINIT = 0 } Nm_StateType;\n"
        "typedef enum { NM_MODE_BUS_SLEEP = 0 } Nm_ModeType;\n"
        "#define NM_STATE_NUMBER_OF_STATES 6u\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "ComM.h").write_text(
        "#ifndef COMM_H\n#define COMM_H\n"
        "#define ComMConf_ComMChannel_CN_CAN_fe6ecc87 0u\n"
        "#define ComMConf_ComMChannel_ComMChannel_ETH 2u\n"
        "#define ComMConf_ComMChannel_ComMCh_0 0u\n"
        "#define ComMConf_ComMChannel_ComMCh_1 1u\n"
        "#define ComMConf_ComMChannel_ComMCh_2 2u\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "Com.h").write_text(
        "#ifndef COM_H\n#define COM_H\n"
        '#include "ComStack_Types.h"\n'
        "typedef uint16 Com_SignalIdType;\n"
        "#define ComConf_ComSignal_SigNmState_Ch0 7u\n"
        "#endif\n",
        encoding="utf-8",
    )
    (inc_dir / "Os.h").write_text("/* stub Os.h */\n", encoding="utf-8")
    (inc_dir / "Nm_MemMap.h").write_text("/* stub Nm_MemMap.h */\n", encoding="utf-8")
    (inc_dir / "Nm_Cbk.h").write_text('#include "Nm_Cfg.h"\n', encoding="utf-8")
    (inc_dir / "User_NmCbk.h").write_text(
        '#include "ComStack_Types.h"\n'
        "void App_NmStateChange(NetworkHandleType nmNetworkHandle);\n"
        "void App_NmPduRxInd(NetworkHandleType nmNetworkHandle, const PduInfoType *pduInfo);\n"
        "void App_NmTxTimeout(NetworkHandleType nmNetworkHandle);\n"
        "void App_NmCarWakeUp(NetworkHandleType nmNetworkHandle);\n",
        encoding="utf-8",
    )
    for bus in ("CanNm", "UdpNm", "FrNm", "LinNm", "J1939Nm"):
        (inc_dir / f"{bus}.h").write_text(
            f"#ifndef {bus.upper()}_H\n#define {bus.upper()}_H\n"
            '#include "ComStack_Types.h"\n#include "NmStack_Types.h"\n'
            f"Std_ReturnType {bus}_PassiveStartUp(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_NetworkRequest(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_NetworkRelease(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_SetUserData(NetworkHandleType nmChannelHandle, const uint8 *nmUserDataPtr);\n"
            f"Std_ReturnType {bus}_GetUserData(NetworkHandleType nmChannelHandle, uint8 *nmUserDataPtr);\n"
            f"Std_ReturnType {bus}_GetPduData(NetworkHandleType nmChannelHandle, uint8 *nmPduDataPtr);\n"
            f"Std_ReturnType {bus}_GetNodeIdentifier(NetworkHandleType nmChannelHandle, uint8 *nmNodeIdPtr);\n"
            f"Std_ReturnType {bus}_GetLocalNodeIdentifier(NetworkHandleType nmChannelHandle, uint8 *nmNodeIdPtr);\n"
            f"Std_ReturnType {bus}_RepeatMessageRequest(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_CheckRemoteSleepIndication(NetworkHandleType nmChannelHandle, boolean *nmRemoteSleepIndPtr);\n"
            f"Std_ReturnType {bus}_RequestBusSynchronization(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_SetSleepReadyBit(NetworkHandleType nmChannelHandle, boolean nmSleepReadyBit);\n"
            f"Std_ReturnType {bus}_RequestSynchronizedPncShutdown(NetworkHandleType nmChannelHandle, PNCHandleType pncId);\n"
            f"Std_ReturnType {bus}_DisableCommunication(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_EnableCommunication(NetworkHandleType nmChannelHandle);\n"
            f"Std_ReturnType {bus}_GetState(NetworkHandleType nmChannelHandle, Nm_StateType *nmStatePtr, Nm_ModeType *nmModePtr);\n"
            "#endif\n",
            encoding="utf-8",
        )


def _clang_check(c_files, include_dirs) -> None:
    clang_bin = shutil.which("clang")
    if not clang_bin:
        return
    cmd = [clang_bin, "--target=armv8r-none-eabi", "-fsyntax-only", "-Wall", "-Wextra"]
    cmd.extend(f"-I{d}" for d in include_dirs)
    for cf in c_files:
        proc = subprocess.run(cmd + [str(cf)], capture_output=True, text=True)
        if proc.returncode != 0 and "license" in proc.stderr.lower():
            return
        assert proc.returncode == 0, f"clang failed for {cf}:\n{proc.stderr}"


def _norm_code_lines(text: str):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for line in text.splitlines():
        s = re.sub(r"\s+", " ", line).strip()
        if s:
            out.append(s)
    return out


def _build_minimal_nm_project(variant: str = "VARIANT-PRE-COMPILE"):
    ecuc_def = EcucModuleDef("EcuC", definition_ref="/MICROSAR/EcuC")
    ecuc_cfg = EcucModuleConfiguration("EcuC", definition_ref="/MICROSAR/EcuC")
    ecuc_gen = _c(ecuc_cfg, "EcucGeneral", "/MICROSAR/EcuC/EcucGeneral")
    _p(ecuc_gen, "AtomicBitAccessInBitfield", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ecuc_gen, "AtomicVariableAccess", "Atomic32BitAccess", "ECUC-ENUMERATION-PARAM-DEF")

    vset_def = EcucModuleDef("vSet", definition_ref="/MICROSAR/vSet")
    vset_cfg = EcucModuleConfiguration("vSet", definition_ref="/MICROSAR/vSet")
    vgen = _c(vset_cfg, "vSetGeneral", "/MICROSAR/vSet/vSetGeneral")
    _p(vgen, "vSetDummyStatementKind", "SelfAssignment", "ECUC-ENUMERATION-PARAM-DEF")
    vplat = _c(vset_cfg, "vSetPlatform", "/MICROSAR/vSet/vSetPlatform")
    _p(vplat, "vSetBitOrder", "LSB_to_MSB", "ECUC-ENUMERATION-PARAM-DEF")

    comm_def = EcucModuleDef("ComM", definition_ref="/MICROSAR/ComM")
    comm_cfg = EcucModuleConfiguration("ComM", definition_ref="/MICROSAR/ComM")
    comm_set = _c(comm_cfg, "ComMConfigSet", "/MICROSAR/ComM/ComMConfigSet")

    nm_def = EcucModuleDef("Nm", definition_ref="/MICROSAR/Nm")
    nm_cfg = EcucModuleConfiguration("Nm", definition_ref="/MICROSAR/Nm")
    nm_cfg.implementation_config_variant = variant
    g_cfg = _c(nm_cfg, "NmGlobalConfig", "/MICROSAR/Nm/NmGlobalConfig")
    g_prop = _c(g_cfg, "NmGlobalProperties", "/MICROSAR/Nm/NmGlobalConfig/NmGlobalProperties")
    _p(g_prop, "NmCycletimeMainFunction", 0.01, "ECUC-FLOAT-PARAM-DEF")
    _p(g_prop, "NmDevErrorDetect", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_prop, "NmVersionInfoApi", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_prop, "NmSafeBswChecks", True, "ECUC-BOOLEAN-PARAM-DEF")
    g_feat = _c(g_cfg, "NmGlobalFeatures", "/MICROSAR/Nm/NmGlobalConfig/NmGlobalFeatures")
    for bname in (
        "NmMacroLayerEnabled", "NmComControlEnabled", "NmComUserDataSupport",
        "NmNodeDetectionEnabled", "NmNodeIdEnabled", "NmUserDataEnabled",
        "NmRuntimeMeasurementSupport", "NmSynchronizedPncShutdownEnabled",
        "NmCoordinatorSupportEnabled", "NmBusSynchronizationEnabled",
        "NmCoordinatorSyncSupport", "NmCoordinatorRequestChannelsInBusSleep",
        "NmCoordinatorPassiveStartUpForwarding", "NmPduRxIndicationEnabled",
        "NmBusNmSpecificPduRxIndicationEnabled", "NmRemoteSleepIndEnabled",
        "NmRepeatMsgIndEnabled", "NmStateChangeIndEnabled", "NmCarWakeUpRxEnabled",
    ):
        _p(g_feat, bname, False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmSynchronizationTimeoutTime", 0.0, "ECUC-FLOAT-PARAM-DEF")

    return ecuc_def, ecuc_cfg, vset_def, vset_cfg, comm_def, comm_cfg, comm_set, nm_def, nm_cfg, g_prop, g_feat


def test_nm_pure_eb_templates_structure_and_no_python_generator():
    gen_dir = _REPO_ROOT / "autosar_configurator" / "generator"
    assert not (gen_dir / "nm.py").exists()
    assert not (_REPO_ROOT / "template_packs" / "davinci" / "Nm").exists()
    assert not Path(r"D:\ARM\bsw\StartApplication5\modules\davinci\Nm\templates").exists()

    expected_files = [
        "Nm_Common.m",
        "include/Nm_Cfg.h",
        "src/Nm_Cfg.c",
        "src/Nm_Lcfg.c",
    ]
    sa5_nm = _SA5_TEMPLATES / "Nm"
    p5_nm = _P5_TEMPLATES / "Nm"
    sa5_actual = sorted(p.relative_to(sa5_nm).as_posix() for p in sa5_nm.rglob("*") if p.is_file())
    p5_actual = sorted(p.relative_to(p5_nm).as_posix() for p in p5_nm.rglob("*") if p.is_file())
    assert sa5_actual == expected_files
    assert p5_actual == expected_files

    for rel in expected_files:
        h_sa5 = hashlib.sha256((sa5_nm / rel).read_bytes()).hexdigest()
        h_p5 = hashlib.sha256((p5_nm / rel).read_bytes()).hexdigest()
        assert h_sa5 == h_p5, f"Template mismatch between StartApplication5 and project5: {rel}"


@pytest.mark.parametrize("use_real_def", [True, False], ids=["real_def", "empty_def"])
def test_nm_project5_full_parity_vs_java_davinci(tmp_path, use_real_def):
    if not _P5_CONFIG.exists() or not _REF_DAVINCI.exists() or not _NM_BSWMD.exists():
        pytest.skip("project5/temp1 reference artifacts not available")

    nm_def = (
        EcucDefParser().parse_module_def_file(_NM_BSWMD)
        if use_real_def
        else EcucModuleDef("Nm", definition_ref="/MICROSAR/Nm")
    )
    parser = ArxmlParser()
    all_cfgs = {}
    for mod_name in ("Nm", "ComM", "CanNm", "UdpNm", "EcuC", "vSet"):
        p = _P5_CONFIG / f"{mod_name}.arxml"
        if p.exists():
            mdef = nm_def if mod_name == "Nm" else EcucModuleDef(mod_name, definition_ref=f"/MICROSAR/{mod_name}")
            root = etree.parse(str(p)).getroot()
            for cfg in parser.parse_all_module_configurations(root):
                all_cfgs[mod_name] = (mdef, cfg)

    gen = CodeGenerator(
        nm_def,
        all_cfgs["Nm"][1],
        project_template_dir=_SA5_TEMPLATES,
        all_configurations=all_cfgs,
        project_root=_P5_ROOT,
    )
    assert gen.generate_all(tmp_path), gen.last_errors

    nm_out = tmp_path / "Nm"
    gen_files = sorted(p.relative_to(nm_out).as_posix() for p in nm_out.rglob("*") if p.is_file())
    assert gen_files == ["include/Nm_Cfg.h", "src/Nm_Cfg.c", "src/Nm_Lcfg.c"]

    for rel_gen, ref_name in (
        ("include/Nm_Cfg.h", "Nm_Cfg.h"),
        ("src/Nm_Cfg.c", "Nm_Cfg.c"),
        ("src/Nm_Lcfg.c", "Nm_Lcfg.c"),
    ):
        g_lines = _norm_code_lines((nm_out / rel_gen).read_text(encoding="utf-8"))
        r_lines = _norm_code_lines((_REF_DAVINCI / ref_name).read_text(encoding="utf-8"))
        diff = list(difflib.unified_diff(r_lines, g_lines, fromfile=ref_name, tofile=rel_gen, lineterm=""))
        assert diff == [], f"Parity diff in {rel_gen}:\n" + "\n".join(diff[:40])

    stubs = tmp_path / "stubs"
    _write_nm_stubs(stubs)
    _clang_check([nm_out / "src/Nm_Cfg.c", nm_out / "src/Nm_Lcfg.c"], [nm_out / "include", stubs])


def test_nm_zero_channel_startapplication5_graceful(tmp_path):
    if not (_SA5_CONFIG / "Nm.arxml").exists() or not _NM_BSWMD.exists():
        pytest.skip("StartApplication5 config or Nm BSWMD not available")

    nm_def = EcucDefParser().parse_module_def_file(_NM_BSWMD)
    parser = ArxmlParser()
    all_cfgs = {}
    for mod_name in ("Nm", "ComM", "EcuC", "vSet"):
        p = _SA5_CONFIG / f"{mod_name}.arxml"
        if p.exists():
            mdef = nm_def if mod_name == "Nm" else EcucModuleDef(mod_name, definition_ref=f"/MICROSAR/{mod_name}")
            root = etree.parse(str(p)).getroot()
            for cfg in parser.parse_all_module_configurations(root):
                all_cfgs[mod_name] = (mdef, cfg)

    gen = CodeGenerator(
        nm_def,
        all_cfgs["Nm"][1],
        project_template_dir=_SA5_TEMPLATES,
        all_configurations=all_cfgs,
    )
    assert gen.generate_all(tmp_path), gen.last_errors

    cfg_h = (tmp_path / "Nm/include/Nm_Cfg.h").read_text(encoding="utf-8")
    cfg_c = (tmp_path / "Nm/src/Nm_Cfg.c").read_text(encoding="utf-8")
    assert "#define NM_NM_CHANNELS_PC                              0u" in cfg_h
    assert "#define NM_BUSNMS_PC                                   0u" in cfg_h
    assert re.search(r"#define NM_CHANNELCONFIG\s+STD_OFF", cfg_h)
    assert re.search(r"#define NM_NMFUNCTIONTABLE\s+STD_OFF", cfg_h)
    assert re.search(r"#define NM_SYSTONMCHIND\s+STD_OFF", cfg_h)
    assert "[0]" not in cfg_h and "[0]" not in cfg_c

    stubs = tmp_path / "stubs"
    _write_nm_stubs(stubs)
    _clang_check([tmp_path / "Nm/src/Nm_Cfg.c", tmp_path / "Nm/src/Nm_Lcfg.c"], [tmp_path / "Nm/include", stubs])


def test_nm_macro_layer_and_contiguous_single_channel(tmp_path):
    ecuc_def, ecuc_cfg, vset_def, vset_cfg, comm_def, comm_cfg, comm_set, nm_def, nm_cfg, _gp, g_feat = (
        _build_minimal_nm_project()
    )
    cm0 = _c(comm_set, "ComMCh_0", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
    _p(cm0, "ComMChannelId", 0)
    _p(cm0, "ComMBusType", "COMM_BUS_TYPE_CAN", "ECUC-ENUMERATION-PARAM-DEF")

    ch0 = _c(nm_cfg, "NmCh_0", "/MICROSAR/Nm/NmChannelConfig")
    _p(ch0, "NmChannelId", 0)
    _p(ch0, "NmPassiveModeEnabled", False, "ECUC-BOOLEAN-PARAM-DEF")
    _r(ch0, "NmComMChannelRef", cm0.get_path())
    bt0 = _c(ch0, "NmBusType", "/MICROSAR/Nm/NmChannelConfig/NmBusType", "ECUC-CHOICE-CONTAINER-DEF")
    std0 = _c(bt0, "NmStandardBusNmConfig", "/MICROSAR/Nm/NmChannelConfig/NmBusType/NmStandardBusNmConfig")
    _p(std0, "NmStandardBusType", "NM_BUSNM_CANNM", "ECUC-ENUMERATION-PARAM-DEF")

    # 1. Contiguous single-channel without MacroLayer -> no SysToNmChInd
    all_cfgs = {"EcuC": (ecuc_def, ecuc_cfg), "vSet": (vset_def, vset_cfg), "ComM": (comm_def, comm_cfg), "Nm": (nm_def, nm_cfg)}
    out_std = tmp_path / "std"
    gen = CodeGenerator(nm_def, nm_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen.generate_all(out_std), gen.last_errors
    cfg_h_std = (out_std / "Nm/include/Nm_Cfg.h").read_text(encoding="utf-8")
    assert re.search(r"#define NM_SYSTONMCHIND\s+STD_OFF", cfg_h_std)
    assert "#define NM_SYS_CHANNELS_PC                             1u" in cfg_h_std
    assert "#define NM_NM_CHANNELS_PC                              1u" in cfg_h_std

    # 2. MacroLayer ON + CarWakeUpCallback -> tables deactivated & prefix emitted
    _p(g_feat, "NmMacroLayerEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmCarWakeUpRxEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmCarWakeUpCallback", "App_NmCarWakeUp", "ECUC-FUNCTION-NAME-DEF")
    out_mac = tmp_path / "mac"
    gen2 = CodeGenerator(nm_def, nm_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen2.generate_all(out_mac), gen2.last_errors
    cfg_h_mac = (out_mac / "Nm/include/Nm_Cfg.h").read_text(encoding="utf-8")
    assert '#include "CanNm.h"' in cfg_h_mac
    assert "#define NM_MACRO_LAYER_ENABLED                         STD_ON" in cfg_h_mac
    assert "#define NM_BUSNM_TYPE_PREFIX                           CanNm" in cfg_h_mac
    assert "#define UL_Nm_CarWakeUpIndication                      App_NmCarWakeUp" in cfg_h_mac
    assert re.search(r"#define NM_CHANNELCONFIG\s+STD_OFF", cfg_h_mac)
    assert re.search(r"#define NM_NMFUNCTIONTABLE\s+STD_OFF", cfg_h_mac)
    assert re.search(r"#define NM_CARWAKEUPCALLBACKFCTPTR\s+STD_OFF", cfg_h_mac)
    assert re.search(r"#define NM_INITIALIZED\s+STD_OFF", cfg_h_mac)
    assert re.search(r"#define NM_POSTINITIALIZED\s+STD_OFF", cfg_h_mac)


def test_nm_coordinator_passive_state_report_and_linktime(tmp_path):
    ecuc_def, ecuc_cfg, vset_def, vset_cfg, comm_def, comm_cfg, comm_set, nm_def, nm_cfg, _gp, g_feat = (
        _build_minimal_nm_project()
    )
    cm0 = _c(comm_set, "ComMCh_0", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
    _p(cm0, "ComMChannelId", 0)
    _p(cm0, "ComMBusType", "COMM_BUS_TYPE_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    cm2 = _c(comm_set, "ComMCh_2", "/MICROSAR/ComM/ComMConfigSet/ComMChannel")
    _p(cm2, "ComMChannelId", 2)
    _p(cm2, "ComMBusType", "COMM_BUS_TYPE_ETH", "ECUC-ENUMERATION-PARAM-DEF")

    # CanNm: 0.75 + 1.0 = 1.75s, UdpNm: 0.25 + 0.5 = 0.75s, GlobalCoordinatorTime = 2.5s
    # Expected timers @ 0.01s cycle: ch0 -> (2500 - 1750)/10 + 1 = 76; ch2 -> (2500 - 750)/10 + 1 = 176
    cannm_def = EcucModuleDef("CanNm", definition_ref="/MICROSAR/CanNm")
    cannm_cfg = EcucModuleConfiguration("CanNm", definition_ref="/MICROSAR/CanNm")
    cng = _c(cannm_cfg, "CanNmGlobalConfig", "/MICROSAR/CanNm/CanNmGlobalConfig")
    cnch = _c(cng, "CanNmChannelConfig", "/MICROSAR/CanNm/CanNmGlobalConfig/CanNmChannelConfig")
    _p(cnch, "CanNmWaitBusSleepTime", 0.75, "ECUC-FLOAT-PARAM-DEF")
    _p(cnch, "CanNmTimeoutTime", 1.0, "ECUC-FLOAT-PARAM-DEF")
    _r(cnch, "CanNmComMNetworkHandleRef", cm0.get_path())

    udpnm_def = EcucModuleDef("UdpNm", definition_ref="/MICROSAR/UdpNm")
    udpnm_cfg = EcucModuleConfiguration("UdpNm", definition_ref="/MICROSAR/UdpNm")
    ung = _c(udpnm_cfg, "UdpNmGlobalConfig", "/MICROSAR/UdpNm/UdpNmGlobalConfig")
    unch = _c(ung, "UdpNmChannelConfig", "/MICROSAR/UdpNm/UdpNmGlobalConfig/UdpNmChannelConfig")
    _p(unch, "UdpNmWaitBusSleepTime", 0.25, "ECUC-FLOAT-PARAM-DEF")
    _p(unch, "UdpNmTimeoutTime", 0.5, "ECUC-FLOAT-PARAM-DEF")
    _r(unch, "UdpNmComMNetworkHandleRef", cm2.get_path())

    com_def = EcucModuleDef("Com", definition_ref="/MICROSAR/Com")
    com_cfg = EcucModuleConfiguration("Com", definition_ref="/MICROSAR/Com")
    cset = _c(com_cfg, "ComConfig", "/MICROSAR/Com/ComConfig")
    sig0 = _c(cset, "SigNmState_Ch0", "/MICROSAR/Com/ComConfig/ComSignal")

    _p(g_feat, "NmCoordinatorSupportEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmGlobalCoordinatorTime", 2.5, "ECUC-FLOAT-PARAM-DEF")
    _p(g_feat, "NmCoordinatorSyncSupport", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmSynchronizationTimeoutTime", 0.5, "ECUC-FLOAT-PARAM-DEF")
    _p(g_feat, "NmBusNmSpecificPduRxIndicationEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmStateChangeIndEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(g_feat, "NmStateChangeIndCallback", "App_NmStateChange", "ECUC-FUNCTION-NAME-DEF")
    _p(g_feat, "NmCallbacksPrototypeHeader", "User_NmCbk.h", "ECUC-STRING-PARAM-DEF")

    # Insert ch2 before ch0 to verify ascending sort by NmChannelId
    ch2 = _c(nm_cfg, "NmCh_2", "/MICROSAR/Nm/NmChannelConfig")
    _p(ch2, "NmChannelId", 2)
    _p(ch2, "NmCoordClusterIndex", 0)
    _p(ch2, "NmActiveCoordinator", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch2, "NmChannelSleepMaster", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch2, "NmSynchronizingNetwork", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch2, "NmPassiveModeEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch2, "NmStateReportEnabled", False, "ECUC-BOOLEAN-PARAM-DEF")
    _r(ch2, "NmComMChannelRef", cm2.get_path())
    bt2 = _c(ch2, "NmBusType", "/MICROSAR/Nm/NmChannelConfig/NmBusType", "ECUC-CHOICE-CONTAINER-DEF")
    std2 = _c(bt2, "NmStandardBusNmConfig", "/MICROSAR/Nm/NmChannelConfig/NmBusType/NmStandardBusNmConfig")
    _p(std2, "NmStandardBusType", "NM_BUSNM_UDPNM", "ECUC-ENUMERATION-PARAM-DEF")

    ch0 = _c(nm_cfg, "NmCh_0", "/MICROSAR/Nm/NmChannelConfig")
    _p(ch0, "NmChannelId", 0)
    _p(ch0, "NmCoordClusterIndex", 0)
    _p(ch0, "NmActiveCoordinator", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch0, "NmChannelSleepMaster", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch0, "NmSynchronizingNetwork", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch0, "NmPassiveModeEnabled", False, "ECUC-BOOLEAN-PARAM-DEF")
    _p(ch0, "NmStateReportEnabled", True, "ECUC-BOOLEAN-PARAM-DEF")
    _r(ch0, "NmStateReportSignalRef", sig0.get_path())
    _r(ch0, "NmComMChannelRef", cm0.get_path())
    bt0 = _c(ch0, "CAN_Bus", "/MICROSAR/Nm/NmChannelConfig/NmBusType", "ECUC-CHOICE-CONTAINER-DEF")
    std0 = _c(bt0, "NmStandardBusNmConfig", "/MICROSAR/Nm/NmChannelConfig/NmBusType/NmStandardBusNmConfig")
    _p(std0, "NmStandardBusType", "NM_BUSNM_CANNM", "ECUC-ENUMERATION-PARAM-DEF")
    _p(std0, "NmStandardBusNmPduRxIndication", "App_NmPduRxInd", "ECUC-FUNCTION-NAME-DEF")

    all_cfgs = {
        "EcuC": (ecuc_def, ecuc_cfg),
        "vSet": (vset_def, vset_cfg),
        "ComM": (comm_def, comm_cfg),
        "CanNm": (cannm_def, cannm_cfg),
        "UdpNm": (udpnm_def, udpnm_cfg),
        "Com": (com_def, com_cfg),
        "Nm": (nm_def, nm_cfg),
    }

    out_pc = tmp_path / "pc"
    gen = CodeGenerator(nm_def, nm_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen.generate_all(out_pc), gen.last_errors

    cfg_h = (out_pc / "Nm/include/Nm_Cfg.h").read_text(encoding="utf-8")
    cfg_c = (out_pc / "Nm/src/Nm_Cfg.c").read_text(encoding="utf-8")
    assert '#include "Com.h"' in cfg_h
    assert '#include "User_NmCbk.h"' in cfg_h
    assert "#define NM_COORDINATOR_SUPPORT_ENABLED                 STD_ON" in cfg_h
    assert "#define NM_SYNCHRONIZATION_TIMEOUT_TIME                50u" in cfg_h
    assert "#define NM_COORD_PC                                    1u" in cfg_h
    assert "#define NM_STATE_CHANGE_REPORT_ENABLED                 STD_ON" in cfg_h
    assert "#define UL_Nm_StateChangeNotification                  App_NmStateChange" in cfg_h
    assert "#define Nm_CanNm_PduRxIndication( nmNetworkHandle, pduInfo ) Nm_BusNmSpecificPduRxIndication( (nmNetworkHandle), (pduInfo) )" in cfg_h
    assert "#define NM_OPTIMIZE_NO_PASSIVE_COORD                   STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_NO_SYNC_CHANNEL                    STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_ALL_SYNC_CHANNEL                   STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_NO_PASSIVE_CHANNEL                 STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_NO_SLEEP_MASTER                    STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_ALL_SLEEP_MASTER                   STD_OFF" in cfg_h
    assert "#define NM_OPTIMIZE_ALL_SHUTDOWN_DELAY_TIMER_ARE_ONE   STD_OFF" in cfg_h
    assert "Nm_ChannelActiveTimer[2]" in cfg_c
    assert "Nm_ChannelRequested[2]" in cfg_c
    assert "Nm_ChannelState[2]" in cfg_c
    assert "Nm_CoordinatorState[1]" in cfg_c
    # Row 0 (CanNm): 76uL, cluster 0u, TRUE, ch0, FALSE, ft 0u, passive FALSE, report TRUE, sync TRUE, part 0u, sig 7, App_NmPduRxInd
    assert "76uL, 0u, TRUE, ComMConf_ComMChannel_ComMCh_0, FALSE," in cfg_c
    assert "ComConf_ComSignal_SigNmState_Ch0, App_NmPduRxInd" in cfg_c
    # Row 1 (UdpNm, all-passive, NodeId/UserData OFF -> 5 active cols): NetworkRequest/Release/SetSleepReadyBit are NULL_PTR
    assert "176uL, 0u, FALSE, ComMConf_ComMChannel_ComMCh_2, TRUE," in cfg_c
    assert "UdpNm_GetState, NULL_PTR, NULL_PTR, NULL_PTR, UdpNm_PassiveStartUp" in cfg_c

    stubs = tmp_path / "stubs"
    _write_nm_stubs(stubs)
    _clang_check([out_pc / "Nm/src/Nm_Cfg.c", out_pc / "Nm/src/Nm_Lcfg.c"], [out_pc / "Nm/include", stubs])

    # Also verify VARIANT-LINK-TIME routes LTBLOCK into Nm_Lcfg.c instead of Nm_Cfg.c
    nm_cfg.implementation_config_variant = "VARIANT-LINK-TIME"
    out_lt = tmp_path / "lt"
    gen_lt = CodeGenerator(nm_def, nm_cfg, project_template_dir=_SA5_TEMPLATES, all_configurations=all_cfgs)
    assert gen_lt.generate_all(out_lt), gen_lt.last_errors
    lt_h = (out_lt / "Nm/include/Nm_Cfg.h").read_text(encoding="utf-8")
    lt_cfg_c = (out_lt / "Nm/src/Nm_Cfg.c").read_text(encoding="utf-8")
    lt_lcfg_c = (out_lt / "Nm/src/Nm_Lcfg.c").read_text(encoding="utf-8")
    assert "#define NM_CONFIGURATION_VARIANT NM_CONFIGURATION_VARIANT_LINKTIME" in lt_h
    assert "#define NM_LTCONFIG                                                                                 STD_ON" in lt_h
    assert "Nm_ChannelConfig[2]" not in lt_cfg_c
    assert "Nm_ChannelConfig[2]" in lt_lcfg_c
    _clang_check([out_lt / "Nm/src/Nm_Cfg.c", out_lt / "Nm/src/Nm_Lcfg.c"], [out_lt / "Nm/include", stubs])
