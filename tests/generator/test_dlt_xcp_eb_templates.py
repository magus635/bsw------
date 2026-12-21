"""Run the real EB module packs against the portable Dlt / Xcp workspaces."""
from copy import deepcopy
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from lxml import etree
import pytest

from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.generator import CodeGenerator

ROOT = Path(__file__).resolve().parents[3]
EXAMPLES = ROOT / "Dlt_Xcp_Examples"
PROJECTS = [ROOT / "project5/StartApplication", ROOT / "StartApplication5"]
SCENARIOS = [
    ("CanMeasurement", "Xcp"),
    ("CanMeasurement", "Dlt"),
    ("TwoCanChannels", "Xcp"),
    ("PduRLogging", "Dlt"),
    ("PartitionedLogging", "Dlt"),
]


@lru_cache(maxsize=None)
def _load(name):
    d = EXAMPLES / name
    dpa = d / f"{name}.dpa"
    if not dpa.is_file():
        pytest.skip("External Dlt_Xcp_Examples workspace is not installed")
    result = {}
    for item in json.loads(dpa.read_text(encoding="utf-8"))["modules"]:
        mod = item["name"]
        definition = EcucDefParser().parse_module_def_file(
            d / "modules/davinci" / mod / "config" / f"{mod}.arxml")
        arxml = etree.parse(str(d / item["config_path"])).getroot()
        config, = ArxmlParser().parse_all_module_configurations(arxml)
        result[mod] = definition, config
    return result


def _configs(name):
    return {n: (definition, deepcopy(cfg)) for n, (definition, cfg) in _load(name).items()}


def _gen(configs, mod, project=PROJECTS[0]):
    if not project.is_dir():
        pytest.skip("External templates are not installed")
    return CodeGenerator(*configs[mod], all_configurations=configs,
                         project_template_dir=project / "templates", project_root=project,
                         variant_name="Default", project_variants=["Default"])


def _items(configs, module, definition):
    def visit(nodes):
        for node in nodes:
            if node.definition_ref.split("/")[-1] == definition:
                yield node
            yield from visit(node.sub_containers)
    return list(visit(configs[module][1].containers))


def _set(node, **values):
    for key, value in values.items():
        node.set_parameter_value(key, value, f"{node.definition_ref}/{key}")


def _digest(path):
    text = path.read_text(encoding="utf-8")
    assert "@@FILE" not in text and "[!" not in text
    text = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)
    token = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\w+|##|&&|\|\||<<|>>|==|!=|->|<=|>=|\+\+|--|[^\s]')
    lines = [" ".join(token.findall(s)) for s in text.splitlines() if s.strip()]
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


@pytest.mark.parametrize("project", PROJECTS, ids=["project5", "Motor"])
@pytest.mark.parametrize("name,module", SCENARIOS)
def test_generated_files_match_davinci(name, module, project, tmp_path):
    configs = _configs(name)
    gen = _gen(configs, module, project)
    info = gen.get_template_info(module)
    assert info and all(t["engine"] == "EB" for t in info)
    assert gen.generate_all(tmp_path), gen.last_error
    assert not gen.warnings
    expected = json.loads((EXAMPLES / "Vector_Comparison.json").read_text(encoding="utf-8"))
    directory = tmp_path / module
    outputs = {f.relative_to(directory).as_posix(): _digest(f)
               for f in directory.rglob("*") if f.is_file()}
    assert outputs == expected[name][module]


def test_can_tx_order_and_rx_handle_are_independent(tmp_path):
    configs = _configs("TwoCanChannels")
    tx = _items(configs, "Xcp", "XcpTxPdu")
    rx = _items(configs, "Xcp", "XcpRxPdu")
    for i in range(2):
        _set(tx[i], XcpTxPduId=1 - i)
        _set(rx[i], XcpRxPduId=1 - i)
    gen = _gen(configs, "Xcp")
    assert gen.generate_all(tmp_path, flat=True), gen.last_error
    header = (tmp_path / "include/CanXcp_Cfg.h").read_text()
    source = (tmp_path / "src/CanXcp_Lcfg.c").read_text()
    for i in range(2):
        assert f"XcpConf_XcpTxPdu_{tx[i].short_name} {i}" in header
        assert f"XcpConf_XcpRxPdu_{rx[i].short_name} {1-i}" in header
    assert source.index(rx[1].short_name) < source.index(rx[0].short_name)
    assert len(list((tmp_path / "McData").glob("CanXcp_*.a2l"))) == 2


def test_event_order_and_derived_daq_count(tmp_path):
    configs = _configs("CanMeasurement")
    event = _items(configs, "Xcp", "XcpEventChannel")[0]
    _set(event, XcpEventChannelMaxDaqList=4)
    _items(configs, "Xcp", "XcpConfig")[0].sub_containers.reverse()
    gen = _gen(configs, "Xcp")
    assert gen.generate_all(tmp_path), gen.last_error
    assert "XCP_MAX_DAQ (8U)" in (tmp_path / "Xcp/include/Xcp_Cfg.h").read_text()
    assert 'kXcpEventName_0[10] = "Event10ms"' in (tmp_path / "Xcp/src/Xcp_Lcfg.c").read_text()


def test_dlt_channels_sorted_and_time_conversion(tmp_path):
    configs = _configs("PduRLogging")
    channel, = _items(configs, "Dlt", "DltLogChannel")
    _set(channel, DltLogChannelId="UART", DltLogChannelBufferSize=4096,
         DltLogChannelTrafficShapingBandwidth=512000)
    _set(_items(configs, "Dlt", "DltGeneral")[0], DltMainFunctionCycleTime=0.02)
    gen = _gen(configs, "Dlt")
    assert gen.generate_all(tmp_path), gen.last_error
    source = (tmp_path / "Dlt/src/Dlt_Lcfg.c").read_text()
    assert "0x55415254u" in source and "0x1000u" in source
    assert "0x0500u" in source  # 512000 bits/s, 50 main functions/s.
    assert '"UART";' in source


@pytest.mark.parametrize("name,mod,container,key,value,message", [
    ("CanMeasurement", "Xcp", "XcpCoreDefinition", "XcpSendQueueSize", 35, "XcpSendQueueSize"),
    ("CanMeasurement", "Xcp", "XcpEventChannel", "XcpEventChannelNumber", 9, "contiguous"),
    ("CanMeasurement", "Xcp", "XcpDaqAndStim", "XcpMaxNumberOfOdtEntries", 1, "ODTs"),
    ("CanMeasurement", "Xcp", "XcpGeneral", "XcpOnCanEnabled", False, "enable flags"),
    ("CanMeasurement", "Xcp", "XcpOnCan", "XcpOnCanMaxCto", 65, "CTO and DTO"),
    ("CanMeasurement", "Dlt", "DltGeneral", "DltGeneralRxDataPathSupport", True, "over XCP"),
    ("CanMeasurement", "Dlt", "DltGeneral", "DltProtocolVersion", 2, "timestamp support"),
    ("PduRLogging", "Dlt", "DltSwc", "DltSwcSessionId", 4, "4096"),
    ("PduRLogging", "Dlt", "DltLogChannel", "DltLogChannelBufferSize", 32, "Insufficient"),
    ("PduRLogging", "Dlt", "DltLogChannel", "DltLogChannelId", "TOOLONG", "four bytes"),
    ("PduRLogging", "Dlt", "DltLogChannel", "DltLogChannelTrafficShapingBandwidth", 400, "traffic shaping"),
    ("PduRLogging", "Dlt", "DltSwcContext", "DltSwcApplicationId", "DET", "reserved"),
    ("PduRLogging", "Dlt", "DltRxPdu", "DltRxPduUsesTp", False, "needs TP"),
    ("PartitionedLogging", "Dlt", "DltLogChannel", "DltLogChannelId", "AUX1", "unique"),
])
def test_bad_configuration_preserves_previous_files(
        name, mod, container, key, value, message, tmp_path):
    configs = _configs(name)
    node = _items(configs, mod, container)[0]
    _set(node, **{key: value})
    old = tmp_path / mod / "include" / f"{mod}_Cfg.h"
    old.parent.mkdir(parents=True)
    old.write_bytes(b"previous version")
    gen = _gen(configs, mod)
    assert not gen.generate_all(tmp_path)
    assert message in gen.last_error
    assert old.read_bytes() == b"previous version"
    assert [f for f in tmp_path.rglob("*") if f.is_file()] == [old]


def test_missing_canif_reverse_link_fails(tmp_path):
    configs = _configs("CanMeasurement")
    canif = configs["CanIf"][1]
    target = next(x for x in _items(configs, "CanIf", "CanIfTxPduCfg") if x.short_name == "XcpCanTx")
    root = next(c for c in canif.containers if c.definition_ref.endswith("/CanIfInitCfg"))
    root.sub_containers.remove(target)
    gen = _gen(configs, "Xcp")
    assert not gen.generate_all(tmp_path)
    assert "CanIf Tx PDU" in gen.last_error
    assert not list(tmp_path.rglob("*"))


def test_dlt_link_time_moves_config_checks(tmp_path):
    configs = _configs("PduRLogging")
    configs["Dlt"][1].implementation_config_variant = "VARIANT-LINK-TIME"
    gen = _gen(configs, "Dlt")
    assert gen.generate_all(tmp_path), gen.last_error
    folder = tmp_path / "Dlt/include"
    public = (folder / "Dlt_Cfg.h").read_text()
    local = (folder / "Dlt_Lcfg.h").read_text()
    assert "DLT_CONFIGURATION_VARIANT DLT_CONFIGURATION_VARIANT_LINKTIME" in public
    assert "DLT_CHECK_INIT_POINTER" not in public
    assert "DLT_CHECK_INIT_POINTER STD_ON" in local
    assert "typedef void Dlt_ConfigType;" in local
