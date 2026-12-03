"""Unit tests for Task 6.1 (outputs.json manifest + atomic refusal) and Task 6.2 (chip/memmap builtins)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from autosar_configurator.core.hardware.chip_database import ChipDefinition
from autosar_configurator.core.memmap.config import ExecRegion, MemoryMapConfig, STACK
from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator.eb_template_engine import EBTemplateEngine
from autosar_configurator.generator.generator import CodeGenerator


def _minimal_vbrs_module():
    mod_def = EcucModuleDef(short_name="vBRS", definition_ref="/MICROSAR/vBRS")
    cfg = EcucModuleConfiguration(short_name="vBRS", definition_ref="/MICROSAR/vBRS")
    return mod_def, cfg


def _sample_chip(*, include_core_type: bool = True, include_freq: bool = True) -> ChipDefinition:
    meta = {
        "vector_derivative_id": "Tongxin_THA6206",
        "vector_derivative_description": "Tongxin THA6206",
        "cores": {"count": 2, "master": "CORE0", "available": ["CORE0", "CORE1"]},
    }
    if include_core_type:
        meta["core_type"] = "CORTEX_R52"
    if include_freq:
        meta["cpu_frequency"] = 400000000
    return ChipDefinition(
        name="THA6206_LFBGA292",
        family="THA6",
        package="LFBGA292",
        description="THA6206 Series",
        metadata=meta,
    )


def _sample_memmap() -> MemoryMapConfig:
    return MemoryMapConfig(
        chip="THA6206_LFBGA292",
        regions=[
            ExecRegion(name="STACK_C0", memory="CPU0DTCM", window="CPU0DTCM", kind=STACK, order=0, size=1024),
            ExecRegion(name="STACK_C1", memory="CPU1DTCM", window="CPU1DTCM", kind=STACK, order=0, size=2048),
            ExecRegion(name="NO_SIZE_STACK", memory="CPU0DTCM", window="CPU0DTCM", kind=STACK, order=1, size=None),
        ],
    )


class TestOutputsManifest:
    def test_explicit_output_names_and_rel_dirs(self, tmp_path: Path):
        pack_dir = tmp_path / "pack"
        (pack_dir / "include").mkdir(parents=True)
        (pack_dir / "src").mkdir(parents=True)
        (pack_dir / "include" / "vBrsCfg.h.tpl").write_text(
            "[!AUTOSPACING!]/* hdr */\n#define TEST_CFG 1\n", encoding="utf-8"
        )
        (pack_dir / "src" / "vBrs_Lcfg.c.tpl").write_text(
            "[!AUTOSPACING!]/* src */\nint x = 1;\n", encoding="utf-8"
        )
        (pack_dir / "Makefile.config.generated.tpl").write_text(
            "[!AUTOSPACING!]VERSION = 404\n", encoding="utf-8"
        )
        (pack_dir / "outputs.json").write_text(
            json.dumps(
                {
                    "outputs": [
                        {"template": "include/vBrsCfg.h.tpl", "output": "vBrsCfg.h", "rel_dir": "include"},
                        {"template": "src/vBrs_Lcfg.c.tpl", "output": "vBrs_Lcfg.c", "rel_dir": "src"},
                        {
                            "template": "Makefile.config.generated.tpl",
                            "output": "Makefile.config.generated",
                            "rel_dir": ".",
                        },
                    ]
                }
            ),
            encoding="utf-8",
        )

        mod_def, cfg = _minimal_vbrs_module()
        out_dir = tmp_path / "out"
        gen = CodeGenerator(mod_def, cfg, package_template_dir=pack_dir)
        assert gen.generate_all(out_dir, flat=True) is True
        assert gen.last_status == "generated"
        assert (out_dir / "include" / "vBrsCfg.h").read_text(encoding="utf-8").strip().endswith("#define TEST_CFG 1")
        assert (out_dir / "src" / "vBrs_Lcfg.c").read_text(encoding="utf-8").strip().endswith("int x = 1;")
        assert (out_dir / "Makefile.config.generated").read_text(encoding="utf-8").strip() == "VERSION = 404"
        assert not (out_dir / "outputs.json").exists()

    def test_pack_not_selected_generates_nothing(self, tmp_path: Path):
        mod_def, cfg = _minimal_vbrs_module()
        out_dir = tmp_path / "out"
        gen = CodeGenerator(mod_def, cfg)
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "skipped"
        assert not out_dir.exists()

    def test_manifest_rejects_path_traversal(self, tmp_path: Path):
        pack_dir = tmp_path / "pack"
        pack_dir.mkdir()
        (tmp_path / "outside.tpl").write_text("[!AUTOSPACING!]evil\n", encoding="utf-8")
        (pack_dir / "good.tpl").write_text("[!AUTOSPACING!]ok\n", encoding="utf-8")
        (pack_dir / "outputs.json").write_text(
            json.dumps(
                {
                    "outputs": [
                        {"template": "../outside.tpl", "output": "vBrsCfg.h", "rel_dir": "include"},
                        {"template": "good.tpl", "output": "../escape.h", "rel_dir": "include"},
                        {"template": "good.tpl", "output": "ok.h", "rel_dir": "../escape"},
                    ]
                }
            ),
            encoding="utf-8",
        )
        mod_def, cfg = _minimal_vbrs_module()
        gen = CodeGenerator(mod_def, cfg, package_template_dir=pack_dir)
        assert gen._discover_template_types("vBRS") == []

    def test_atomic_refusal_writes_zero_files_on_error(self, tmp_path: Path):
        pack_dir = tmp_path / "pack"
        pack_dir.mkdir()
        (pack_dir / "a_first.tpl").write_text("[!AUTOSPACING!]FIRST_OK = 1\n", encoding="utf-8")
        (pack_dir / "z_fail.tpl").write_text(
            '[!AUTOSPACING!][!ERROR "Missing required region STACK_C1"!]\n', encoding="utf-8"
        )
        (pack_dir / "outputs.json").write_text(
            json.dumps(
                {
                    "outputs": [
                        {"template": "a_first.tpl", "output": "A_First.txt", "rel_dir": "."},
                        {"template": "z_fail.tpl", "output": "Z_Fail.txt", "rel_dir": "."},
                    ]
                }
            ),
            encoding="utf-8",
        )
        mod_def, cfg = _minimal_vbrs_module()
        out_dir = tmp_path / "out"
        gen = CodeGenerator(mod_def, cfg, package_template_dir=pack_dir)
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "failed"
        assert gen.last_error and "STACK_C1" in gen.last_error
        assert not out_dir.exists() or list(out_dir.rglob("*")) == []

    def test_fingerprint_stability_with_manifest(self, tmp_path: Path):
        pack_dir = tmp_path / "pack"
        pack_dir.mkdir()
        tpl = pack_dir / "vBrsCfg.h.tpl"
        tpl.write_text("[!AUTOSPACING!]#define A 1\n", encoding="utf-8")
        (pack_dir / "outputs.json").write_text(
            json.dumps({"outputs": [{"template": "vBrsCfg.h.tpl", "output": "vBrsCfg.h", "rel_dir": "include"}]}),
            encoding="utf-8",
        )
        mod_def, cfg = _minimal_vbrs_module()
        gen = CodeGenerator(mod_def, cfg, package_template_dir=pack_dir)
        t_types = gen._discover_template_types("vBRS")
        fp1 = gen._calculate_fingerprint(template_types=t_types)
        fp2 = gen._calculate_fingerprint(template_types=t_types)
        assert fp1 == fp2

        tpl.write_text("[!AUTOSPACING!]#define A 2\n", encoding="utf-8")
        fp3 = gen._calculate_fingerprint(template_types=t_types)
        assert fp3 != fp1


class TestChipAndMemmapBuiltins:
    def test_chip_has_and_get_present_and_absent(self):
        mod_def, cfg = _minimal_vbrs_module()
        chip = _sample_chip(include_core_type=True, include_freq=True)
        engine = EBTemplateEngine(strict=False)
        tpl = (
            "[!AUTOSPACING!]"
            "id=[!\"chip:get('vector_derivative_id')\"!]|"
            "desc=[!\"chip:get('vector_derivative_description')\"!]|"
            "core=[!\"chip:get('core_type')\"!]|"
            "freq=[!\"chip:get('cpu_frequency')\"!]|"
            "cnt=[!\"chip:get('core_count')\"!]|"
            "has_core=[!IF \"chip:has('core_type')\"!]yes[!ELSE!]no[!ENDIF!]|"
            "has_missing=[!IF \"chip:has('nonexistent')\"!]yes[!ELSE!]no[!ENDIF!]"
        )
        out = engine.render(
            tpl,
            {"module_def": mod_def, "configuration": cfg, "chip_definition": chip},
        )
        assert out == "id=Tongxin_THA6206|desc=Tongxin THA6206|core=CORTEX_R52|freq=400000000|cnt=2|has_core=yes|has_missing=no"

    def test_chip_missing_never_invents_defaults(self):
        mod_def, cfg = _minimal_vbrs_module()
        incomplete = _sample_chip(include_core_type=False, include_freq=False)
        engine = EBTemplateEngine(strict=False)
        tpl = (
            "[!AUTOSPACING!]"
            "core=[!IF \"chip:has('core_type')\"!]yes[!ELSE!]no[!ENDIF!]|"
            "freq=[!IF \"chip:has('cpu_frequency')\"!]yes[!ELSE!]no[!ENDIF!]|"
            "raw=[!\"chip:get('core_type')\"!]"
        )
        out = engine.render(
            tpl,
            {"module_def": mod_def, "configuration": cfg, "chip_definition": incomplete},
        )
        assert out == "core=no|freq=no|raw="

        out_none = engine.render(tpl, {"module_def": mod_def, "configuration": cfg})
        assert out_none == "core=no|freq=no|raw="

    def test_memmap_has_region_and_region_size(self):
        mod_def, cfg = _minimal_vbrs_module()
        mm = _sample_memmap()
        engine = EBTemplateEngine(strict=False)
        tpl = (
            "[!AUTOSPACING!]"
            "c0=[!IF \"memmap:has-region('STACK_C0')\"!][!\"memmap:region-size('STACK_C0')\"!][!ELSE!]MISSING[!ENDIF!]|"
            "c1=[!IF \"memmap:has-region('STACK_C1')\"!][!\"memmap:region-size('STACK_C1')\"!][!ELSE!]MISSING[!ENDIF!]|"
            "c2=[!IF \"memmap:has-region('STACK_C2')\"!][!\"memmap:region-size('STACK_C2')\"!][!ELSE!]MISSING[!ENDIF!]|"
            "nosz=[!IF \"memmap:has-region('NO_SIZE_STACK')\"!]YES[!ELSE!]MISSING[!ENDIF!]"
        )
        out = engine.render(
            tpl,
            {"module_def": mod_def, "configuration": cfg, "memory_map_config": mm},
        )
        assert out == "c0=1024|c1=2048|c2=MISSING|nosz=MISSING"

        out_none = engine.render(tpl, {"module_def": mod_def, "configuration": cfg})
        assert out_none == "c0=MISSING|c1=MISSING|c2=MISSING|nosz=MISSING"

