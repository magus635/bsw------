"""Regression tests for lazy chip & memory map context resolution in CodeGenerator."""

import logging
from pathlib import Path

import pytest

from autosar_configurator.core.hardware.chip_database import ChipDefinition
from autosar_configurator.core.hardware.project_chip_store import ProjectChipStore
from autosar_configurator.core.memmap.config import (
    ExecRegion,
    MemoryMapConfig,
    STACK,
    config_path,
    save_config,
)
from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator.generator import CodeGenerator


def _make_gen(tmp_path: Path, *, selected_chip: str = "THA6206_LFBGA292") -> CodeGenerator:
    mod_def = EcucModuleDef(short_name="Can", definition_ref="/MICROSAR/Can")
    cfg = EcucModuleConfiguration(short_name="Can", definition_ref="/MICROSAR/Can")
    return CodeGenerator(
        mod_def,
        cfg,
        selected_chip=selected_chip,
        ecu_resources={},
        project_root=tmp_path,
    )


def test_resolve_chip_falls_back_to_builtin_without_warnings(tmp_path: Path, caplog):
    gen = _make_gen(tmp_path)
    with caplog.at_level(logging.WARNING):
        chip = gen._resolve_chip_definition()
        ctx = gen._prepare_context()

    assert chip is not None
    assert chip.name == "THA6206_LFBGA292"
    assert ctx["chip_definition"] is chip
    assert not [r for r in caplog.records if "Failed to resolve chip definition" in r.getMessage()]


def test_resolve_chip_prefers_project_local_copy_and_caches(tmp_path: Path, caplog):
    local_chip = ChipDefinition(
        name="THA6206_LFBGA292",
        family="THA6",
        package="LFBGA292",
        description="Project Local Override Copy",
    )
    ProjectChipStore(tmp_path).save(local_chip)

    gen = _make_gen(tmp_path)
    with caplog.at_level(logging.WARNING):
        c1 = gen._resolve_chip_definition()
        ctx1 = gen._prepare_context()
        ctx2 = gen._prepare_context()

    assert c1 is not None
    assert c1.description == "Project Local Override Copy"
    assert ctx1["chip_definition"] is c1
    assert ctx2["chip_definition"] is c1
    assert not [r for r in caplog.records if "Failed to resolve chip definition" in r.getMessage()]


@pytest.mark.parametrize("contents", ["name: [broken", "", "family: THA6"])
def test_strict_chip_resolution_rejects_corrupt_project_copy_even_after_fallback(tmp_path: Path, contents):
    store = ProjectChipStore(tmp_path)
    store.directory.mkdir(parents=True)
    store.path_for("THA6206_LFBGA292").write_text(contents, encoding="utf-8")

    gen = _make_gen(tmp_path)
    # Legacy callers may still resolve a library fallback, but generation must
    # not silently reuse that cached fallback after discovering a corrupt copy.
    assert gen._resolve_chip_definition() is not None
    with pytest.raises(ValueError, match="工程芯片文件"):
        gen._resolve_chip_definition(strict=True)


def test_strict_layout_resolution_rechecks_cached_absence(tmp_path):
    gen = _make_gen(tmp_path)
    assert gen._resolve_memory_map_config() is None
    path = config_path(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text("{broken")
    with pytest.raises(ValueError, match="memorymap.json"):
        gen._resolve_memory_map_config(strict=True)


def test_prepare_context_rejects_invalid_memory_map_config(tmp_path):
    gen = _make_gen(tmp_path)
    path = config_path(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text("{broken", encoding="utf-8")
    with pytest.raises(ValueError, match="memorymap.json"):
        gen._prepare_context()


def test_resolve_memory_map_config_absent_and_present_and_caches(tmp_path: Path, caplog):
    gen = _make_gen(tmp_path)
    with caplog.at_level(logging.WARNING):
        assert gen._resolve_memory_map_config() is None
    assert not [r for r in caplog.records if "Failed to load memory map config" in r.getMessage()]

    mm = MemoryMapConfig(
        chip="THA6206_LFBGA292",
        regions=[
            ExecRegion(
                name="STACK_C0",
                memory="CPU0DTCM",
                window="CPU0DTCM",
                kind=STACK,
                order=0,
                size=1024,
            )
        ],
    )
    save_config(mm, config_path(tmp_path))

    # Create a fresh CodeGenerator to read the newly saved config
    gen2 = _make_gen(tmp_path)
    with caplog.at_level(logging.WARNING):
        loaded1 = gen2._resolve_memory_map_config()
        ctx1 = gen2._prepare_context()
        ctx2 = gen2._prepare_context()

    assert loaded1 is not None
    assert loaded1.chip == "THA6206_LFBGA292"
    assert [r.name for r in loaded1.regions] == ["STACK_C0"]
    assert ctx1["memory_map_config"] is loaded1
    assert ctx2["memory_map_config"] is loaded1
    assert not [r for r in caplog.records if "Failed to load memory map config" in r.getMessage()]
