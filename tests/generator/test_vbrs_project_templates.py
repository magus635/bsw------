"""Project overlay contract for the two-file vBRS template, independent of BRS link tables."""
from pathlib import Path
from types import SimpleNamespace

from lxml import etree
import pytest

from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator.generator import CodeGenerator
from autosar_configurator.generator.platform_gen import _vbrs_cores
from tests.generator.test_vbrs_templates import (
    FIXTURE_ROOT, _load_tha6206_chip, _load_vbrs_fixture_config, _sample_memmap,
)


def test_header_validation_before_writes(tmp_path):
    mod, cfg = _load_vbrs_fixture_config(FIXTURE_ROOT / "sample_default")
    pack = tmp_path / "templates/vBRS/include"
    pack.mkdir(parents=True)
    (pack / "vBRS_Cfg.h").write_text("unsafe fallback")
    gen = CodeGenerator(mod, cfg, project_template_dir=tmp_path / "templates")
    hw = next(c for c in cfg.containers if c.short_name == "vBRSHwConfig")
    del hw.parameter_values["vBRSCompilerInstructionSet"]
    assert not gen.generate_all(tmp_path / "gen")
    assert "vBRSCompilerInstructionSet" in gen.last_error
    assert not (tmp_path / "gen").exists()


@pytest.mark.parametrize("header", ["vBRS_Cfg.h", "vBRS_Custom.h"])
def test_local_chip_error_stops_project_overlay_before_render(tmp_path, header):
    mod, cfg = _load_vbrs_fixture_config(FIXTURE_ROOT / "sample_default")
    pack = tmp_path / "templates/vBRS/include"
    pack.mkdir(parents=True)
    (pack / header).write_text("/* generated */")
    chip = tmp_path / "chips/THA6206_LFBGA292.yaml"
    chip.parent.mkdir()
    chip.write_text("family: THA6")
    gen = CodeGenerator(mod, cfg, project_root=tmp_path, selected_chip=chip.stem,
                        project_template_dir=tmp_path / "templates", ecu_resources={})
    assert not gen.generate_all(tmp_path / "gen")
    assert str(chip) in gen.last_error
    assert not (tmp_path / "gen").exists()


def test_current_project_overlay_and_microsar_core_references(tmp_path):
    root = Path(__file__).resolve().parents[3] / "test3/StartApplication1"
    if not (root / "templates/vBRS/include/vBRS_Cfg.h").exists():
        pytest.skip("External StartApplication1 template project is unavailable")
    modules = {}
    for name in ("Os", "EcuC", "vBRS", "vBaseEnv"):
        xml = etree.parse(str(root / f"config/{name}.arxml")).getroot()
        cfg = ArxmlParser().parse_all_module_configurations(xml)[0]
        modules[name] = SimpleNamespace(configuration=cfg)
    project = SimpleNamespace(module_managers=modules)
    cores, mapped = _vbrs_cores(project, _sample_memmap(2048, 4096), True)
    assert mapped and cores == [(0, 0, True, 2048), (1, 1, True, 4096)]

    mod, _ = _load_vbrs_fixture_config(FIXTURE_ROOT / "sample_default")
    chip = _load_tha6206_chip()
    gen = CodeGenerator(
        mod, modules["vBRS"].configuration, project_root=root,
        project_template_dir=root / "templates", chip_definition=chip, selected_chip=chip.name,
        all_configurations={"vBaseEnv": (EcucModuleDef("vBaseEnv"), modules["vBaseEnv"].configuration)}, ecu_resources={},
    )
    chip.metadata["cpu_frequency"] = 120000000
    assert not gen.generate_all(tmp_path / "conflict")
    assert "120000000" in gen.last_error and "400000000" in gen.last_error
    assert not (tmp_path / "conflict").exists()
    chip.metadata["cpu_frequency"] = 400000000
    assert gen.generate_all(tmp_path / "gen"), gen.last_error
    out = tmp_path / "gen/vBRS"
    assert (out / "src/vBRS_Cfg.c").is_file()
    header = (out / "include/vBRS_Cfg.h").read_text()
    assert "VBRS_COMPILER_INSTRUCTION_SET" in header and "ARM" in header
    assert "((25000000u))" in header and "((400000000u))" in header
    assert not (out / "include/vBrsCfg.h").exists()
