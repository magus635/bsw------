"""Tests for vLinkGen 2.13/2.19, vBrsCfg.h vs vBRS_Cfg.h, and 64-bit mode startup contracts."""
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition
from autosar_configurator.core.hardware.memory_regions import LOCAL, MemoryRegionDef
from autosar_configurator.core.memmap import linkfile
from autosar_configurator.core.memmap import plan as pl
from autosar_configurator.core.memmap.config import config_path, save_config
from autosar_configurator.core.memmap.init_tables import build_init_tables
from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator.generator import CodeGenerator
from autosar_configurator.generator.startup_inputs import validate_vlinkgen_startup_contract
from tests.core.test_vlinkgen_init_tables import _tha6206_chip_windows, _tha6206_config
from tests.ui.test_memory_map_config_tab import _open, _project, no_question  # noqa: F401
from tests.ui.test_memory_map_generate_tab import confirm  # noqa: F401


def _make_vlinkgen_project(tmp_path: Path, *, mode_64bit: bool = False):
    ws = WorkspaceManager()
    project = ws.create_project("ContractProj", tmp_path / "ContractProj.dpa", format_version=8)
    mdef = EcucModuleDef("vLinkGen", definition_ref="/MICROSAR/vLinkGen")
    mgr = project.add_module(mdef, tmp_path / "config" / "vLinkGen.arxml")
    gen_c = EcucContainerValue(
        short_name="vLinkGenGeneral",
        definition_ref="/MICROSAR/vLinkGen/vLinkGenGeneral",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    gen_c.set_parameter_value(
        "vLinkGen64BitMemoryMode",
        mode_64bit,
        "/MICROSAR/vLinkGen/vLinkGenGeneral/vLinkGen64BitMemoryMode",
    )
    gen_c.parameter_values["vLinkGen64BitMemoryMode"].dest_type = "ECUC-BOOLEAN-PARAM-DEF"
    mgr.configuration.add_container(gen_c)
    return project


def _write_conflicting_vlinkgen_213_overlay(proj_dir: Path) -> Path:
    cfg_h = proj_dir / "templates" / "vLinkGen" / "include" / "vLinkGen_Cfg.h"
    cfg_h.parent.mkdir(parents=True, exist_ok=True)
    cfg_h.write_text(
        "#if !defined (VLINKGEN_CFG_H)\n"
        "# define VLINKGEN_CFG_H\n"
        "# define VLINKGEN_CFG_MAJOR_VERSION                    (2u)\n"
        "# define VLINKGEN_CFG_MINOR_VERSION                    (13u)\n"
        "#endif\n",
        encoding="utf-8",
    )
    return cfg_h


def test_validate_vlinkgen_startup_contract_disabled_allows_project_overlays(tmp_path):
    project = _make_vlinkgen_project(tmp_path, mode_64bit=True)
    _write_conflicting_vlinkgen_213_overlay(tmp_path)
    vbrs_h = tmp_path / "templates" / "vBRS" / "include" / "vBRS_Cfg.h"
    vbrs_h.parent.mkdir(parents=True, exist_ok=True)
    vbrs_h.write_text("#define VBRS_CFG_H\n", encoding="utf-8")

    assert validate_vlinkgen_startup_contract(project, generate_init_tables=False) == []


def test_validate_vlinkgen_startup_contract_catches_vbrs_vlinkgen_and_64bit_conflicts(tmp_path):
    project = _make_vlinkgen_project(tmp_path, mode_64bit=True)
    _write_conflicting_vlinkgen_213_overlay(tmp_path)
    vbrs_inc = tmp_path / "templates" / "vBRS" / "include"
    vbrs_src = tmp_path / "templates" / "vBRS" / "src"
    vbrs_inc.mkdir(parents=True, exist_ok=True)
    vbrs_src.mkdir(parents=True, exist_ok=True)
    (vbrs_inc / "vBRS_Cfg.h").write_text("#define VBRS_CFG_H\n", encoding="utf-8")
    (vbrs_src / "vBRS_Cfg.c").write_text("/* c */\n", encoding="utf-8")

    errs = validate_vlinkgen_startup_contract(project, generate_init_tables=True)
    assert len(errs) == 3
    joined = "\n".join(errs)
    assert "vLinkGen64BitMemoryMode=true" in joined
    assert "vBrsCfg.h" in joined and "vBRS_Cfg.h" in joined
    assert "vLinkGen_Cfg.h" in joined and "VLINKGEN_CFG_H" in joined and "2.13" in joined


def test_validate_contract_allows_standard_vbrs_pack_and_refuses_64bit_in_build_init_tables(tmp_path):
    project = _make_vlinkgen_project(tmp_path, mode_64bit=False)
    vbrs_pack = tmp_path / "templates" / "vBRS"
    (vbrs_pack / "include").mkdir(parents=True, exist_ok=True)
    (vbrs_pack / "include" / "vBrsCfg.h.tpl").write_text("#define VBRS_OK 1\n", encoding="utf-8")
    (vbrs_pack / "outputs.json").write_text(
        json.dumps({"outputs": [{"template": "include/vBrsCfg.h.tpl", "output": "vBrsCfg.h", "rel_dir": "include"}]}),
        encoding="utf-8",
    )
    assert validate_vlinkgen_startup_contract(project, generate_init_tables=True) == []

    windows = _tha6206_chip_windows()
    windows[0] = MemoryRegionDef("CPUXATCM", 0x0, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=0)
    cfg = _tha6206_config()
    plan = pl.build_plan(cfg, [], windows, [])

    res64 = build_init_tables(plan, cfg, windows, cores=[0, 1], memory_mode_64bit=True)
    assert res64.refused and res64.files == []
    assert any("64" in r and "uint32" in r for r in res64.refusals)

    res_bad_hdr = build_init_tables(plan, cfg, windows, cores=[0, 1], brs_cfg_header="dir/vBrsCfg.h")
    assert res_bad_hdr.refused and res_bad_hdr.files == []

    res_custom_hdr = build_init_tables(plan, cfg, windows, cores=[0, 1], brs_cfg_header="vBRS_Cfg.h")
    assert not res_custom_hdr.refused
    cfg_h = next(f.text for f in res_custom_hdr.files if f.file_name == "vLinkGen_Cfg.h")
    assert '# include "vBRS_Cfg.h"' in cfg_h


def test_code_generator_refuses_vlinkgen_overlay_only_when_init_tables_enabled(tmp_path):
    project = _make_vlinkgen_project(tmp_path, mode_64bit=False)
    _write_conflicting_vlinkgen_213_overlay(tmp_path)
    mgr = project.module_managers["vLinkGen"]

    out_ok = tmp_path / "gen_ok"
    gen1 = CodeGenerator(
        mgr.module_def,
        mgr.configuration,
        project_template_dir=tmp_path / "templates",
        project_root=tmp_path,
        ecu_resources={},
    )
    assert gen1.generate_all(out_ok) is True
    assert (out_ok / "vLinkGen" / "include" / "vLinkGen_Cfg.h").is_file()

    # Enabling generate_init_tables in memorymap.json blocks conflicting vLinkGen_Cfg.h EB output.
    mmap_cfg = _tha6206_config()
    mmap_cfg.options[linkfile.GENERATE_INIT_TABLES_OPTION] = True
    save_config(config_path(tmp_path), mmap_cfg)

    out_blocked = tmp_path / "gen_blocked"
    gen2 = CodeGenerator(
        mgr.module_def,
        mgr.configuration,
        project_template_dir=tmp_path / "templates",
        project_root=tmp_path,
        ecu_resources={},
    )
    assert gen2.generate_all(out_blocked) is False
    assert gen2.last_status == "failed"
    assert "generate_init_tables" in (gen2.last_error or "")
    assert not out_blocked.exists()


def test_memory_map_tab_blocks_init_tables_on_startup_contract_conflict(qtbot, tmp_path, no_question, confirm):
    windows = _tha6206_chip_windows()
    project = _project(tmp_path)
    project.chip_database = ChipDatabase()
    project.chip_database.register_chip(ChipDefinition(name=project.selected_chip, memory_regions=windows))
    vlg_mdef = EcucModuleDef("vLinkGen", definition_ref="/MICROSAR/vLinkGen")
    vlg_cfg = EcucModuleConfiguration("vLinkGen", definition_ref="/MICROSAR/vLinkGen")
    project.module_managers = {"vLinkGen": SimpleNamespace(module_def=vlg_mdef, configuration=vlg_cfg)}

    _write_conflicting_vlinkgen_213_overlay(tmp_path)
    vbrs_h = tmp_path / "templates" / "vBRS" / "include" / "vBRS_Cfg.h"
    vbrs_h.parent.mkdir(parents=True, exist_ok=True)
    vbrs_h.write_text("#define VBRS_CFG_H\n", encoding="utf-8")

    tab = _open(qtbot, tmp_path, windows, project).config_tab
    tab.session.config = _tha6206_config()
    tab.init_tables_check.setChecked(True)
    shown = confirm(True)

    assert tab.generate_linker_file() is None
    assert shown == []
    assert not (tmp_path / "IntegrationProject").exists()
    assert "启动契约冲突" in tab.message_label.text()
    joined = "\n".join(tab.messages())
    assert "vBrsCfg.h" in joined and "vLinkGen_Cfg.h" in joined
