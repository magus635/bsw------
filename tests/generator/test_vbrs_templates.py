"""Parity, refusal, header, and fingerprint tests for template_packs/vBRS (Tasks 6.3-6.5)."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

from vbrs_reference import strip_file_header  # noqa: E402

from autosar_configurator.core.config_manager import ConfigurationManager  # noqa: E402
from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition  # noqa: E402
from autosar_configurator.core.memmap.config import ExecRegion, MemoryMapConfig, STACK  # noqa: E402
from autosar_configurator.core.model.configuration_model import (  # noqa: E402
    EcucContainerValue,
    EcucModuleConfiguration,
)
from autosar_configurator.core.model.definition_model import (  # noqa: E402
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.generator.generator import CodeGenerator  # noqa: E402

VBRS_PACK_DIR = REPO_ROOT / "tests" / "fixtures" / "vbrs_reference_pack"
FIXTURE_ROOT = REPO_ROOT / "tests" / "fixtures" / "vbrs"
CHIPS_DIR = REPO_ROOT / "autosar_configurator" / "data" / "chips"


def _build_vbrs_module_def() -> EcucModuleDef:
    """Self-contained vBRS ECUC module definition covering all template-read parameters."""
    mod = EcucModuleDef(short_name="vBRS", definition_ref="/MICROSAR/vBRS")

    def _p(name: str, ptype: EcucParameterType, parent: str, *, upper: int = 1, default=None):
        return EcucParameterDef(
            short_name=name,
            param_type=ptype,
            definition_ref=f"/MICROSAR/vBRS/{parent}/{name}",
            lower_multiplicity=0,
            upper_multiplicity=upper,
            default_value=default,
        )

    def _r(name: str, parent: str, dest: str):
        return EcucReferenceDef(
            short_name=name,
            definition_ref=f"/MICROSAR/vBRS/{parent}/{name}",
            destination_ref=dest,
            lower_multiplicity=0,
            upper_multiplicity=1,
        )

    general = EcucContainerDef(
        short_name="vBRSGeneral",
        definition_ref="/MICROSAR/vBRS/vBRSGeneral",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    for bname in (
        "vBRSEnableSupportLEDs",
        "vBRSEnableSupportToggleCustomPin",
        "vBRSEnableSupportToggleWdPin",
        "vBRSFirstInstance",
        "vBRSHypervisorGuest",
        "vBRSEnableSafeContextSupport",
        "vBRSEnableMultiCoreSupport",
        "vBRSFblSupportEcuMInit",
        "vBRSFblSupportExceptionTableInRam",
        "vBRSEnableEcuMStubGeneration",
    ):
        general.add_parameter(_p(bname, EcucParameterType.BOOLEAN, "vBRSGeneral"))
    general.add_parameter(_p("vBRSExecutionInstance", EcucParameterType.ENUMERATION, "vBRSGeneral"))
    general.add_parameter(_p("vBRSUserConfigFile", EcucParameterType.STRING, "vBRSGeneral"))
    for rname in (
        "vBRSToggleLEDDioChannel",
        "vBRSToggleCustomPinDioChannel",
        "vBRSToggleWdPinDioChannel",
    ):
        general.add_reference(
            _r(rname, "vBRSGeneral", "/AUTOSAR/EcucDefs/Dio/DioConfig/DioPort/DioChannel")
        )
    general.add_reference(
        _r(
            "vBRSVariantUsageOfvLinkGen",
            "vBRSGeneral",
            "/MICROSAR/vLinkGen/vLinkGenVariantHandling/vLinkGenVariant",
        )
    )
    mod.add_container(general)

    hw = EcucContainerDef(
        short_name="vBRSHwConfig",
        definition_ref="/MICROSAR/vBRS/vBRSHwConfig",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    for iname in ("vBRSOscClock", "vBRSTimebaseClock", "vBRSPeriphClock"):
        hw.add_parameter(_p(iname, EcucParameterType.INTEGER, "vBRSHwConfig"))
    for bname in (
        "vBRSCompilerEnableFPU",
        "vBRSEnablePortHandling",
        "vBRSEnableWatchdogHandling",
        "vBRSEnablePLLClocksHandling",
        "vBRSPreferPLLWatchdogInit",
    ):
        hw.add_parameter(_p(bname, EcucParameterType.BOOLEAN, "vBRSHwConfig"))
    hw.add_parameter(_p("vBRSCompilerInstructionSet", EcucParameterType.ENUMERATION, "vBRSHwConfig"))
    hw.add_parameter(_p("vBRSCompilerPath", EcucParameterType.STRING, "vBRSHwConfig"))
    hw.add_parameter(_p("vBRSProjectName", EcucParameterType.STRING, "vBRSHwConfig"))
    hw.add_parameter(
        _p("vBRSMakefileUserCode", EcucParameterType.MULTILINE_STRING, "vBRSHwConfig", upper=-1)
    )
    hw.add_reference(_r("vBRSEvaluationBoard", "vBRSHwConfig", "/MICROSAR/vBRS/vBRSHwConfig/vBRSEvalBoardInfo"))

    eval_info = EcucContainerDef(
        short_name="vBRSEvalBoardInfo",
        definition_ref="/MICROSAR/vBRS/vBRSHwConfig/vBRSEvalBoardInfo",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    eval_info.add_parameter(_p("vBRSEvalBoard", EcucParameterType.STRING, "vBRSHwConfig/vBRSEvalBoardInfo"))
    eval_info.add_parameter(
        _p("vBRSEvalBoardDescription", EcucParameterType.STRING, "vBRSHwConfig/vBRSEvalBoardInfo")
    )
    eval_info.add_parameter(
        _p("vBRSEvalBoardOscClock", EcucParameterType.INTEGER, "vBRSHwConfig/vBRSEvalBoardInfo")
    )
    hw.add_sub_container(eval_info)
    mod.add_container(hw)

    mem = EcucContainerDef(
        short_name="vBRSMemoryInit",
        definition_ref="/MICROSAR/vBRS/vBRSMemoryInit",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    mem.add_parameter(_p("vBRSInitEnable64BitInitPattern", EcucParameterType.BOOLEAN, "vBRSMemoryInit"))
    mem.add_parameter(_p("vBRSDisableMemoryInitGlobally", EcucParameterType.BOOLEAN, "vBRSMemoryInit"))
    for pname in (
        "vBRSInitPatternBlocks",
        "vBRSInitPatternHardResetBlocks",
        "vBRSInitPatternAreas",
        "vBRSInitPatternHardResetAreas",
    ):
        mem.add_parameter(_p(pname, EcucParameterType.INTEGER, "vBRSMemoryInit"))
    mod.add_container(mem)

    return mod


def _build_user_os_and_ecuc(
    cores: List[Tuple[int, int, bool]],
    *,
    os_use_case: str = "STANDARD",
) -> Dict[str, Tuple[EcucModuleDef, EcucModuleConfiguration]]:
    """Build user-style Os (OsCoreIdMappingConfig + OsApplicationCoreRef) + EcuC core defs."""
    ecuc_def = EcucModuleDef(short_name="EcuC", definition_ref="/AUTOSAR/EcucDefs/EcuC")
    hw_def = EcucContainerDef(
        short_name="EcucHardware", definition_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware"
    )
    core_def = EcucContainerDef(
        short_name="EcucCoreDefinition",
        definition_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition",
        upper_multiplicity=-1,
    )
    core_def.add_parameter(
        EcucParameterDef(
            short_name="EcucCoreId",
            param_type=EcucParameterType.INTEGER,
            definition_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition/EcucCoreId",
        )
    )
    hw_def.add_sub_container(core_def)
    ecuc_def.add_container(hw_def)

    ecuc_cfg = EcucModuleConfiguration(short_name="EcuC", definition_ref="/AUTOSAR/EcucDefs/EcuC")
    hw_val = EcucContainerValue(
        short_name="EcucHardware", definition_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware"
    )
    for log_id, _phys_id, _is_asr in cores:
        cval = EcucContainerValue(
            short_name=f"EcucCoreDefinition_{log_id}",
            definition_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition",
        )
        cval.set_parameter_value(
            "EcucCoreId",
            log_id,
            "/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition/EcucCoreId",
        )
        hw_val.add_sub_container(cval)
    ecuc_cfg.add_container(hw_val)

    os_def = EcucModuleDef(short_name="Os", definition_ref="/AUTOSAR/EcucDefs/Os")
    osos_def = EcucContainerDef(short_name="OsOS", definition_ref="/AUTOSAR/EcucDefs/Os/OsOS")
    osos_def.add_parameter(
        EcucParameterDef(
            short_name="OsUseCase",
            param_type=EcucParameterType.ENUMERATION,
            definition_ref="/AUTOSAR/EcucDefs/Os/OsOS/OsUseCase",
            lower_multiplicity=0,
        )
    )
    os_def.add_container(osos_def)

    map_def = EcucContainerDef(
        short_name="OsCoreIdMappingConfig",
        definition_ref="/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig",
        upper_multiplicity=-1,
    )
    map_def.add_reference(
        EcucReferenceDef(
            short_name="OsCoreId",
            definition_ref="/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig/OsCoreId",
            destination_ref="/AUTOSAR/EcucDefs/EcuC/EcucHardware/EcucCoreDefinition",
        )
    )
    map_def.add_parameter(
        EcucParameterDef(
            short_name="OsPhysicalCoreId",
            param_type=EcucParameterType.INTEGER,
            definition_ref="/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig/OsPhysicalCoreId",
        )
    )
    os_def.add_container(map_def)

    app_def = EcucContainerDef(
        short_name="OsApplication",
        definition_ref="/AUTOSAR/EcucDefs/Os/OsApplication",
        upper_multiplicity=-1,
    )
    app_def.add_reference(
        EcucReferenceDef(
            short_name="OsApplicationCoreRef",
            definition_ref="/AUTOSAR/EcucDefs/Os/OsApplication/OsApplicationCoreRef",
            destination_ref="/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig",
        )
    )
    os_def.add_container(app_def)

    os_cfg = EcucModuleConfiguration(short_name="Os", definition_ref="/AUTOSAR/EcucDefs/Os")
    osos_val = EcucContainerValue(short_name="OsOS", definition_ref="/AUTOSAR/EcucDefs/Os/OsOS")
    osos_val.set_parameter_value("OsUseCase", os_use_case, "/AUTOSAR/EcucDefs/Os/OsOS/OsUseCase")
    os_cfg.add_container(osos_val)

    for log_id, phys_id, is_asr in cores:
        map_name = f"OsCoreMap_{log_id}"
        mval = EcucContainerValue(
            short_name=map_name,
            definition_ref="/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig",
        )
        mval.set_reference_value(
            "OsCoreId",
            f"/EcuC/EcucHardware/EcucCoreDefinition_{log_id}",
            "/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig/OsCoreId",
        )
        mval.set_parameter_value(
            "OsPhysicalCoreId",
            phys_id,
            "/AUTOSAR/EcucDefs/Os/OsCoreIdMappingConfig/OsPhysicalCoreId",
        )
        os_cfg.add_container(mval)
        if is_asr:
            aval = EcucContainerValue(
                short_name=f"SystemApplication_Core{log_id}",
                definition_ref="/AUTOSAR/EcucDefs/Os/OsApplication",
            )
            aval.set_reference_value(
                "OsApplicationCoreRef",
                f"/Os/{map_name}",
                "/AUTOSAR/EcucDefs/Os/OsApplication/OsApplicationCoreRef",
            )
            os_cfg.add_container(aval)

    return {"EcuC": (ecuc_def, ecuc_cfg), "Os": (os_def, os_cfg)}


def _build_dio_stub() -> Tuple[EcucModuleDef, EcucModuleConfiguration]:
    dio_def = EcucModuleDef(short_name="Dio", definition_ref="/AUTOSAR/EcucDefs/Dio")
    cfg_def = EcucContainerDef(short_name="DioConfig", definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig")
    port_def = EcucContainerDef(
        short_name="DioPort",
        definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig/DioPort",
        upper_multiplicity=-1,
    )
    ch_def = EcucContainerDef(
        short_name="DioChannel",
        definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig/DioPort/DioChannel",
        upper_multiplicity=-1,
    )
    port_def.add_sub_container(ch_def)
    cfg_def.add_sub_container(port_def)
    dio_def.add_container(cfg_def)

    dio_cfg = EcucModuleConfiguration(short_name="Dio", definition_ref="/AUTOSAR/EcucDefs/Dio")
    cfg_val = EcucContainerValue(short_name="DioConfig", definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig")
    port_val = EcucContainerValue(
        short_name="DioPort_0", definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig/DioPort"
    )
    ch_val = EcucContainerValue(
        short_name="GPT_TEST", definition_ref="/AUTOSAR/EcucDefs/Dio/DioConfig/DioPort/DioChannel"
    )
    port_val.add_sub_container(ch_val)
    cfg_val.add_sub_container(port_val)
    dio_cfg.add_container(cfg_val)
    return dio_def, dio_cfg


def _load_tha6206_chip() -> ChipDefinition:
    db = ChipDatabase(CHIPS_DIR)
    chip = db.get_chip("THA6206_LFBGA292")
    assert chip is not None
    return chip


def _sample_memmap(stack_c0: Optional[int] = 1024, stack_c1: Optional[int] = 1024) -> MemoryMapConfig:
    regions: List[ExecRegion] = []
    if stack_c0 is not None:
        regions.append(
            ExecRegion(name="STACK_C0", memory="CPU0DTCM", window="CPU0DTCM", kind=STACK, order=0, size=stack_c0)
        )
    if stack_c1 is not None:
        regions.append(
            ExecRegion(name="STACK_C1", memory="CPU1DTCM", window="CPU1DTCM", kind=STACK, order=0, size=stack_c1)
        )
    return MemoryMapConfig(chip="THA6206_LFBGA292", regions=regions)


def _discover_fixture_cases() -> List[Path]:
    if not FIXTURE_ROOT.is_dir():
        return []
    return sorted(
        [d for d in FIXTURE_ROOT.iterdir() if d.is_dir() and (d / "case.json").is_file()],
        key=lambda p: p.name,
    )


def _load_vbrs_fixture_config(case_dir: Path) -> Tuple[EcucModuleDef, EcucModuleConfiguration]:
    mod_def = _build_vbrs_module_def()
    mgr = ConfigurationManager(mod_def)
    mgr.load_configuration(case_dir / "vBRS_ecuc.arxml")
    return mod_def, mgr.configuration


@pytest.mark.parametrize("case_dir", _discover_fixture_cases(), ids=lambda p: p.name)
def test_vbrs_byte_parity_against_davinci_fixture(case_dir: Path, tmp_path: Path):
    """Rendered bodies (header stripped) MUST match DaVinci fixtures byte-for-byte."""
    meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
    mod_def, vbrs_cfg = _load_vbrs_fixture_config(case_dir)
    chip = _load_tha6206_chip()
    os_cores = [(c, c, True) for c in meta.get("os_cores", [0, 1])]
    os_use_case = meta.get("os_use_case", "STANDARD")
    all_mods = _build_user_os_and_ecuc(os_cores, os_use_case=os_use_case)
    all_mods["Dio"] = _build_dio_stub()
    mm = _sample_memmap(1024, 1024)

    gen = CodeGenerator(
        mod_def,
        vbrs_cfg,
        package_template_dir=VBRS_PACK_DIR,
        all_configurations=all_mods,
        chip_definition=chip,
        memory_map_config=mm,
    )
    out_dir = tmp_path / "gen"
    ok = gen.generate_all(out_dir, flat=True)
    assert ok is True, f"Generation failed for {case_dir.name}: {gen.last_error}"
    assert gen.last_status == "generated"

    expected_rel_map = {
        "vBrsCfg.h": out_dir / "include" / "vBrsCfg.h",
        "vBrs_Lcfg.h": out_dir / "include" / "vBrs_Lcfg.h",
        "vBrs_Lcfg.c": out_dir / "src" / "vBrs_Lcfg.c",
        "Makefile.config.generated": out_dir / "Makefile.config.generated",
    }
    for fname in meta["files"]:
        gen_file = expected_rel_map[fname]
        assert gen_file.is_file(), f"Missing generated file {fname}"
        gen_raw = gen_file.read_text(encoding="utf-8")

        # Own header only — never Vector copyright/license text
        assert "AUTOSAR BSW Configurator" in gen_raw
        assert "Vector Informatik" not in gen_raw
        assert "BETA VERSION" not in gen_raw

        gen_body = strip_file_header(gen_raw, fname)
        ref_body = (case_dir / fname).read_text(encoding="utf-8").replace("\r\n", "\n")
        assert gen_body == ref_body, f"Byte mismatch in {case_dir.name}/{fname}"


class TestVbrsRefusalsAndEdgeCases:
    def _sample_dir(self) -> Path:
        d = FIXTURE_ROOT / "sample_default"
        assert d.is_dir(), "sample_default fixture missing"
        return d

    def test_pack_not_selected_generates_nothing(self, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            all_configurations=_build_user_os_and_ecuc([(0, 0, True), (1, 1, True)]),
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, 1024),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "skipped"
        assert not out_dir.exists()

    def test_refuse_missing_stack_c1_writes_zero_files(self, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            all_configurations=_build_user_os_and_ecuc([(0, 0, True), (1, 1, True)]),
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, None),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "failed"
        assert gen.last_error and "STACK_C1" in gen.last_error
        assert not out_dir.exists() or list(out_dir.rglob("*")) == []

    @pytest.mark.parametrize("missing_key", ["core_type", "vector_derivative_id", "cpu_frequency"])
    def test_refuse_missing_chip_metadata(self, missing_key: str, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        chip = copy.deepcopy(_load_tha6206_chip())
        chip.metadata.pop(missing_key, None)

        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            all_configurations=_build_user_os_and_ecuc([(0, 0, True), (1, 1, True)]),
            chip_definition=chip,
            memory_map_config=_sample_memmap(1024, 1024),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "failed"
        assert gen.last_error and missing_key in gen.last_error
        assert not out_dir.exists() or list(out_dir.rglob("*")) == []

    def test_refuse_multicore_without_os_mapping(self, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            all_configurations={},
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, 1024),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is False
        assert gen.last_status == "failed"
        assert gen.last_error and "core mapping" in gen.last_error
        assert not out_dir.exists() or list(out_dir.rglob("*")) == []

    def test_non_asr_core_and_custom_stack_size(self, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            all_configurations=_build_user_os_and_ecuc([(0, 0, True), (1, 1, False)]),
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, 2048),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is True
        lcfg_c = (out_dir / "src" / "vBrs_Lcfg.c").read_text(encoding="utf-8")
        assert "/* .StartupStackSize     = */ 2048u," in lcfg_c
        assert "/* .CoreIsAsr            = */ NON_ASR," in lcfg_c
        assert "BRS_DEFINE_ADDRESS_UNUSED" in lcfg_c

    def test_single_core_without_os_fbl_ram_excvec(self, tmp_path: Path):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen_ctr = next(c for c in vbrs_cfg.containers if c.short_name == "vBRSGeneral")
        gen_ctr.set_parameter_value("vBRSEnableMultiCoreSupport", False, "/MICROSAR/vBRS/vBRSGeneral/vBRSEnableMultiCoreSupport")
        gen_ctr.set_parameter_value("vBRSExecutionInstance", "FBL", "/MICROSAR/vBRS/vBRSGeneral/vBRSExecutionInstance")
        gen_ctr.set_parameter_value("vBRSFblSupportExceptionTableInRam", True, "/MICROSAR/vBRS/vBRSGeneral/vBRSFblSupportExceptionTableInRam")

        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            all_configurations={},
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, None),
        )
        out_dir = tmp_path / "out"
        assert gen.generate_all(out_dir, flat=True) is True
        lcfg_h = (out_dir / "include" / "vBrs_Lcfg.h").read_text(encoding="utf-8")
        lcfg_c = (out_dir / "src" / "vBrs_Lcfg.c").read_text(encoding="utf-8")
        assert "BrsMain_CoreConfig[1u];" in lcfg_h
        assert "extern uint32 _Brs_ExcVectRam_START;" in lcfg_c
        assert "(Brs_AddressOfConstType)&_Brs_ExcVectRam_START," in lcfg_c

    def test_fingerprint_stability_for_vbrs_pack(self):
        mod_def, vbrs_cfg = _load_vbrs_fixture_config(self._sample_dir())
        gen = CodeGenerator(
            mod_def,
            vbrs_cfg,
            package_template_dir=VBRS_PACK_DIR,
            chip_definition=_load_tha6206_chip(),
            memory_map_config=_sample_memmap(1024, 1024),
        )
        t_types = gen._discover_template_types("vBRS")
        assert sorted(t["output_name"] for t in t_types) == [
            "Makefile.config.generated",
            "vBrsCfg.h",
            "vBrs_Lcfg.c",
            "vBrs_Lcfg.h",
        ]
        fp1 = gen._calculate_fingerprint(template_types=t_types)
        fp2 = gen._calculate_fingerprint(template_types=t_types)
        assert fp1 == fp2

        gen_ctr = next(c for c in vbrs_cfg.containers if c.short_name == "vBRSGeneral")
        gen_ctr.set_parameter_value(
            "vBRSFirstInstance", False, "/MICROSAR/vBRS/vBRSGeneral/vBRSFirstInstance"
        )
        fp3 = gen._calculate_fingerprint(template_types=t_types)
        assert fp3 != fp1

