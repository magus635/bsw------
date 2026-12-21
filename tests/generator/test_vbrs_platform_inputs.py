"""Target-independent checks for the model-driven vBRS renderer."""

from types import SimpleNamespace

import pytest

from autosar_configurator.generator.platform_gen import render_vbrs_files
from tests.generator.test_vbrs_templates import (
    FIXTURE_ROOT,
    _build_user_os_and_ecuc,
    _load_vbrs_fixture_config,
    _sample_memmap,
)


@pytest.fixture
def project():
    modules = _build_user_os_and_ecuc([(3, 9, True), (5, 0, False)])
    modules["vBRS"] = _load_vbrs_fixture_config(FIXTURE_ROOT / "sample_default")
    layout = _sample_memmap(2048, 4096)
    layout.options.update(startup_core=9, startup_stack_regions={"9": "STACK_C1"})
    layout.chip = "NewChip"
    return SimpleNamespace(
        module_managers={name: SimpleNamespace(configuration=cfg) for name, (_, cfg) in modules.items()},
        memory_map_config=layout,
        chip_definition=SimpleNamespace(name="NewChip", metadata={
            "vector_derivative_id": "New_Derivative", "cpu_frequency": 180000000,
            "core_type": "NEW_CORE", "cores": {"count": 2, "available": ["CORE0", "CORE9"]},
        }),
    )


def test_sparse_mapping_asr_and_stack_sizes(project):
    files = render_vbrs_files(project)
    header = files["vBrsCfg.h"]
    assert "BRS_DERIVATIVE_New_Derivative" in header
    assert "BRS_CPU_CORE_NEW_CORE" in header
    assert "BRS_CPU_MAX_FREQUENCY 180" in header
    assert "BRS_CPU_CORE_9_USED = 1" in files["Makefile.config.generated"]
    first, second = files["vBrs_Lcfg.c"].split("/* .LogicalCoreId        = */ 5u,")
    assert "/* .LogicalCoreId        = */ 3u," in first
    assert "/* .PhysicalCoreId       = */ 9u," in first
    assert "/* .StartupStackSize     = */ 4096u," in first
    assert "/* .CoreIsAsr            = */ ASR," in first
    assert "/* .PhysicalCoreId       = */ 0u," in second
    assert "/* .StartupStackSize     = */ 2048u," in second
    assert "/* .CoreIsAsr            = */ NON_ASR," in second
    assert "BRS_DEFINE_ADDRESS_UNUSED" in second


@pytest.mark.parametrize("field", ["core_type", "vector_derivative_id", "cpu_frequency", "cores"])
def test_refuse_incomplete_chip(project, field):
    del project.chip_definition.metadata[field]
    with pytest.raises(ValueError, match=field):
        render_vbrs_files(project)


@pytest.mark.parametrize("field", [
    "vBRSOscClock", "vBRSTimebaseClock", "vBRSPeriphClock",
    "vBRSCompilerInstructionSet", "vBRSCompilerEnableFPU",
])
def test_no_silent_platform_defaults(project, field):
    cfg = project.module_managers["vBRS"].configuration
    hw = next(c for c in cfg.containers if c.short_name == "vBRSHwConfig")
    del hw.parameter_values[field]
    with pytest.raises(ValueError, match=field):
        render_vbrs_files(project)


def test_missing_stack(project):
    project.memory_map_config.regions.pop()
    with pytest.raises(ValueError, match="STACK_C1"):
        render_vbrs_files(project)


def test_duplicate_stack_rejected(project):
    project.memory_map_config.options["startup_stack_regions"] = {"9": "STACK_C0"}
    with pytest.raises(ValueError, match="STACK_C0"):
        render_vbrs_files(project)


def test_no_os_single_core_uses_boot_core_and_ram_vector(project):
    del project.module_managers["Os"]
    project.chip_definition.metadata["brs_hw_config_version"] = 555
    cfg = project.module_managers["vBRS"].configuration
    general = next(c for c in cfg.containers if c.short_name == "vBRSGeneral")
    for name, value in (("vBRSEnableMultiCoreSupport", False), ("vBRSExecutionInstance", "FBL"),
                        ("vBRSFblSupportExceptionTableInRam", True)):
        general.set_parameter_value(name, value, f"/MICROSAR/vBRS/vBRSGeneral/{name}")
    files = render_vbrs_files(project)
    assert "BRS_GENERATED_HW_CONFIG_VERSION 555U" in files["vBrsCfg.h"]
    source = files["vBrs_Lcfg.c"]
    assert "BRSHW_DEFINE_STARTUP_STACK(9)" in source
    assert "NON_ASR" in source
    assert "_Brs_ExcVectRam_START" in source


def test_chip_switch_and_stale_layout_refuse_before_any_write(project, tmp_path):
    from autosar_configurator.generator.platform_gen import generate_platform_artifacts

    out = tmp_path / "out"
    project.selected_chip = "AnotherChip"
    with pytest.raises(ValueError, match="AnotherChip"):
        generate_platform_artifacts(project, out)
    project.selected_chip = project.chip_definition.name
    project.memory_map_config.chip = "OldChip"
    with pytest.raises(ValueError, match="OldChip"):
        generate_platform_artifacts(project, out)
    assert not out.exists()


@pytest.mark.parametrize("contents", ["name: [broken", "name: OtherChip", "", "family: THA6"])
def test_project_startup_inputs_rejects_corrupt_local_chip(tmp_path, contents):
    from autosar_configurator.generator.startup_inputs import project_startup_inputs

    project_root = tmp_path / "project"
    (project_root / "chips").mkdir(parents=True)
    (project_root / "chips" / "THA6206_LFBGA292.yaml").write_text(
        contents, encoding="utf-8")
    project = SimpleNamespace(
        path=project_root / "project.dpa",
        selected_chip="THA6206_LFBGA292",
    )

    with pytest.raises(ValueError, match="工程芯片文件"):
        project_startup_inputs(project)


def test_startup_variant_isolated_from_base(project):
    project.active_variant = "Custom"
    cfg = project.module_managers["vBRS"].configuration
    hw = next(c for c in cfg.containers if c.short_name == "vBRSHwConfig")
    cfg.variant_overrides = {"Custom": {f"{hw.get_path()}.vBRSOscClock": 18000000}}
    assert "BRS_OSC_CLK 18" in render_vbrs_files(project)["vBrsCfg.h"]
    project.active_variant = "Default"
    assert "BRS_OSC_CLK 25" in render_vbrs_files(project)["vBrsCfg.h"]
