"""End-to-end tests for the opt-in MemMap EB file plan and project metadata."""
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator import CodeGenerator
from autosar_configurator.generator.platform_gen import generate_platform_artifacts


def _inputs(root: Path):
    pack = root / "templates/MemMap"
    pack.mkdir(parents=True)
    managers = {}
    for name in ("MemMap", "Demo"):
        ref = f"/Test/{name}"
        managers[name] = SimpleNamespace(
            module_def=EcucModuleDef(name, definition_ref=ref),
            configuration=EcucModuleConfiguration(short_name=name, definition_ref=ref),
        )
    project = SimpleNamespace(
        path=root / "Demo.dpa", module_managers=managers, format_version=8,
        active_variant="Default", packages={}, directories=None,
    )
    cfg = {n: (m.module_def, m.configuration) for n, m in managers.items()}
    generator = CodeGenerator(
        *cfg["MemMap"], project_root=root, project_template_dir=pack.parent,
        all_configurations=cfg, variant_name="Default", ecu_resources={},
    )
    return pack, generator, project


@pytest.mark.parametrize("flat", [False, True])
def test_memmap_batch_groups_records_and_honours_project_input(tmp_path, flat):
    pack, generator, project = _inputs(tmp_path)
    system = tmp_path / "system"
    system.mkdir()
    (system / "internal.arxml").write_text(
        """<AUTOSAR xmlns="http://autosar.org/schema/r4.0"><AR-PACKAGES>
           <AR-PACKAGE><SHORT-NAME>Test</SHORT-NAME><ELEMENTS>
           <SW-ADDR-METHOD><SHORT-NAME>Flash</SHORT-NAME><SECTION-TYPE>CONST</SECTION-TYPE>
           </SW-ADDR-METHOD><BSW-IMPLEMENTATION><SHORT-NAME>Demo_Impl</SHORT-NAME>
           <RESOURCE-CONSUMPTION><SHORT-NAME>RAM</SHORT-NAME><MEMORY-SECTIONS>
           <MEMORY-SECTION><SHORT-NAME>Internal</SHORT-NAME><SYMBOL>CALIB</SYMBOL>
           <SW-ADDRMETHOD-REF>/Test/Flash</SW-ADDRMETHOD-REF></MEMORY-SECTION>
           </MEMORY-SECTIONS></RESOURCE-CONSUMPTION></BSW-IMPLEMENTATION>
           </ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>""", encoding="utf-8"
    )
    pkg = tmp_path / "modules/davinci/Demo"
    pkg.mkdir(parents=True)
    (pkg / "module.json").write_text(json.dumps({
        "module": "Demo", "definition": "/Test/Demo",
        "origin": {"implementation": {"memory_sections": [{"short_name": "DemoVar"}]}},
    }), encoding="utf-8")
    (tmp_path / "preamble.h").write_text("/* pre */", encoding="utf-8")
    (pack / "MemMap_Files.m").write_text(
        """@PreConfig|preamble.h
[!LOOP "packages/*[active='true']/sections/*"!]
Demo_MemMap.h|[!"short_name"!]
[!ENDLOOP!]
[!LOOP "implementations/*/sections/*"!]
Demo_MemMap.h|[!"symbol"!]
[!ENDLOOP!]
[!LOOP "methods/*"!]
MemMap_Common.h|[!"ref"!]:[!"sectionType"!]
[!ENDLOOP!]""", encoding="utf-8"
    )
    (pack / "MemMap_Render.m").write_text(
        """[!"$PreConfig"!] [!"$FileName"!] [!"$Records"!]\n""", encoding="utf-8"
    )
    target = tmp_path / "out"
    inc = target / ("include" if flat else "MemMap/include")
    assert generator.generate_all(target, flat=flat), generator.last_error
    assert generator.memmap_batch_generated
    assert (inc / "Demo_MemMap.h").read_text() == "/* pre */ Demo_MemMap.h DemoVar CALIB\n"
    assert (inc / "MemMap_Common.h").read_text() == "/* pre */ MemMap_Common.h /Test/Flash:CONST\n"
    report = generate_platform_artifacts(project, target, flat=flat, include_vbrs=False, include_comstack=False)
    assert not report.generated_files
    assert len(report.unchanged_files) == 2
    assert not (inc / "Rte_MemMap.h").exists()


@pytest.mark.parametrize("plan", [
    "../outside.h|a", "drv/bad.h|a", "Demo.h|a\ndemo.h|b", "Demo.h|a\nDemo.h|@other",
    "Demo.h|@os\nDemo.h|b", "@PreConfig|../outside.h", "MemMap_Cfg.h|duplicate",
    "missing_separator", "A.h|a\nB.h|fail",
])
def test_bad_memmap_plan_never_partially_writes(tmp_path, plan):
    pack, generator, _ = _inputs(tmp_path)
    (pack / "MemMap_Files.m").write_text(plan, encoding="utf-8")
    (pack / "MemMap_Render.m").write_text(
        """[!IF "$Records='fail'"!][!ERROR "deliberate failure"!][!ENDIF!][!"$FileName"!]\n""",
        encoding="utf-8",
    )
    (pack / "MemMap_Cfg.h").write_text("#define CFG 1\n", encoding="utf-8")
    out = tmp_path / "out"
    original = out / "include/A.h"
    original.parent.mkdir(parents=True)
    original.write_text("unchanged", encoding="utf-8")
    assert not generator.generate_all(out, flat=True)
    assert generator.last_status == "failed"
    assert generator.last_errors and not generator.memmap_batch_generated
    assert list(out.rglob("*.h")) == [original]
    assert original.read_text() == "unchanged"
    assert not (out / "outside.h").exists()


def test_saved_compiler_shared_between_batch_and_platform(tmp_path):
    from autosar_configurator.core.memmap.config import MemoryMapConfig, config_path, save_config

    pack, generator, project = _inputs(tmp_path)
    (pack / "MemMap_Files.m").write_text('Demo.h|[!"$Compiler"!]\n')
    (pack / "MemMap_Render.m").write_text('[!"$Compiler"!] [!"$Records"!]\n')
    for key in ("ads", "ghs"):
        save_config(MemoryMapConfig(options={"compiler": key}), config_path(tmp_path))
        assert generator.generate_all(tmp_path / "out"), generator.last_error
        assert (tmp_path / "out/MemMap/include/Demo.h").read_text().strip() == f"{key} {key}"
        result = generate_platform_artifacts(project, tmp_path / "out", include_comstack=False)
        assert result.unchanged_files and not result.generated_files
    with pytest.raises(ValueError, match="conflicts"):
        generate_platform_artifacts(project, tmp_path / "conflict", compiler="ads")
    config_path(tmp_path).write_text("{invalid")
    assert not generator.generate_all(tmp_path / "invalid")
    assert "memorymap.json" in generator.last_error
    assert not (tmp_path / "invalid").exists()
