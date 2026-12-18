"""Tests for P4-1 platform generators (ComStack/MemMap/vBRS), RTE companion headers, and TemplateAuditService."""

from pathlib import Path
import re
import shutil
import subprocess

import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.core.memmap.config import MemoryMapConfig, ExecRegion, STACK
from autosar_configurator.generator import (
    audit_project_templates,
    generate_platform_artifacts,
    render_comstack_cfg_h,
    render_module_memmap_h,
    render_vbrs_files,
)
from autosar_configurator.generator.rte import RteSchMGenerator
from tests.generator.test_rte_phase2_phase3 import build_phase23_project
from tools.audit_templates import main as audit_cli_main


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


def _build_platform_project(tmp_path: Path):
    proj_dir = tmp_path / "plat_proj"
    proj_dir.mkdir(parents=True, exist_ok=True)
    ws = WorkspaceManager()
    project = ws.create_project("PlatProj", proj_dir / "PlatProj.dpa", format_version=8)

    mods = {}
    for mod in ("EcuC", "vBRS", "vBaseEnv", "Os", "BswM"):
        mdef = EcucModuleDef(mod, definition_ref=f"/MICROSAR/{mod}")
        mgr = project.add_module(mdef, proj_dir / "config" / f"{mod}.arxml")
        mods[mod] = mgr.configuration

    # ComStack generation is template-driven: bind the rule-recovered EcuC template
    # pack as the project's EcuC overlay so render_comstack_cfg_h() and
    # generate_platform_artifacts() resolve it through the normal project source.
    tpl_src = Path(__file__).resolve().parents[3] / "project5/StartApplication/templates/EcuC"
    if not (tpl_src / "include/ComStack_Cfg.h").is_file():
        tpl_src = Path.home() / "Desktop/templates/EcuC"
    tpl_dst = proj_dir / "templates" / "EcuC"
    shutil.copytree(tpl_src, tpl_dst, dirs_exist_ok=True)

    pdu_coll = _c(mods["EcuC"], "EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    _p(pdu_coll, "PduIdTypeEnum", "UINT16", "ECUC-ENUMERATION-PARAM-DEF")
    _p(pdu_coll, "PduLengthTypeEnum", "UINT32", "ECUC-ENUMERATION-PARAM-DEF")

    vbrs_gen = _c(mods["vBRS"], "vBRSGeneral", "/MICROSAR/vBRS/vBRSGeneral")
    _p(vbrs_gen, "vBRSEnableMultiCoreSupport", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(vbrs_gen, "vBRSFirstInstance", True, "ECUC-BOOLEAN-PARAM-DEF")
    _p(vbrs_gen, "vBRSExecutionInstance", "Application", "ECUC-ENUMERATION-PARAM-DEF")

    hw = _c(mods["vBRS"], "vBRSHwConfig", "/MICROSAR/vBRS/vBRSHwConfig")
    _p(hw, "vBRSOscClock", 25000000)
    _p(hw, "vBRSTimebaseClock", 400000000)
    _p(hw, "vBRSPeriphClock", 25000000)
    _p(hw, "vBRSCompilerInstructionSet", "ARM", "ECUC-ENUMERATION-PARAM-DEF")
    _p(hw, "vBRSCompilerEnableFPU", True, "ECUC-BOOLEAN-PARAM-DEF")

    mi = _c(mods["vBRS"], "vBRSMemoryInit", "/MICROSAR/vBRS/vBRSMemoryInit")
    _p(mi, "vBRSInitPatternBlocks", 0)
    _p(mi, "vBRSInitPatternHardResetBlocks", 0)
    _p(mi, "vBRSInitPatternAreas", 0)
    _p(mi, "vBRSInitPatternHardResetAreas", 0)

    vb_gen = _c(mods["vBaseEnv"], "vBaseEnvGeneral", "/MICROSAR/vBaseEnv/vBaseEnvGeneral")
    _r(vb_gen, "vBaseEnvTestedDerivativeRef", "/ActiveEcuC/vBaseEnv/vBaseEnvGeneral/Tongxin_THA6206")
    deriv = _c(vb_gen, "Tongxin_THA6206", "/MICROSAR/vBaseEnv/vBaseEnvGeneral/vBaseEnvDerivativeInformation")
    _p(deriv, "vBaseEnvTestedDerivative", "Tongxin_THA6206", "ECUC-STRING-PARAM-DEF")
    _p(deriv, "vBaseEnvCpuCore", "CORTEX_R52", "ECUC-STRING-PARAM-DEF")
    _p(deriv, "vBaseEnvCpuMaxFrequency", 400000000)
    _p(deriv, "vBaseEnvCpuCoreAmount", 2)

    project.memory_map_config = MemoryMapConfig()
    for cid in (0, 1):
        core = _c(mods["Os"], f"OsCore{cid}", "/MICROSAR/Os/OsCore")
        _p(core, "OsCoreId", cid)
        project.memory_map_config.regions.append(
            ExecRegion(name=f"STACK_C{cid}", memory="RAM", window="RAM", kind=STACK, order=cid, size=2048)
        )
    return project, proj_dir


def test_comstack_cfg_and_vbrs_generators(tmp_path):
    project, _ = _build_platform_project(tmp_path)

    cs = render_comstack_cfg_h(project)
    assert cs is not None
    assert "typedef uint16 PduIdType;" in cs
    assert "typedef uint32 PduLengthType;" in cs

    vbrs_files = render_vbrs_files(project)
    assert set(vbrs_files.keys()) == {
        "vBrsCfg.h",
        "vBrs_Lcfg.h",
        "vBrs_Lcfg.c",
        "Makefile.config.generated",
    }
    cfg_h = vbrs_files["vBrsCfg.h"]
    assert "#define BRS_OSC_CLK 25" in cfg_h
    assert "#define BRS_TIMEBASE_CLOCK 400" in cfg_h
    assert "#define BRS_PERIPH_CLOCK 25" in cfg_h
    assert "#define BRS_DERIVATIVE_Tongxin_THA6206" in cfg_h
    assert "#define BRS_CPU_CORE_CORTEX_R52" in cfg_h
    assert "#define BRS_CPU_CORE_AMOUNT 2" in cfg_h
    assert "#define BRS_ENABLE_OS_MULTICORESUPPORT" in cfg_h
    assert "#define BRS_INSTRUCTION_SET_ARM" in cfg_h
    assert "#define BRS_FPU_USED" in cfg_h

    mk = vbrs_files["Makefile.config.generated"]
    assert "DERIVATIVE = Tongxin_THA6206" in mk
    assert "BRS_CPU_CORE_0_USED = 1" in mk
    assert "BRS_CPU_CORE_1_USED = 1" in mk
    assert "BRS_CPU_CORE_2_USED = 0" in mk
    assert "CPU_CORE = CORTEX_R52" in mk
    assert "FPU_USED = 1" in mk

    out_dir = tmp_path / "out"
    rep = generate_platform_artifacts(project, out_dir, flat=False)
    assert (out_dir / "EcuC/include/ComStack_Cfg.h").is_file()
    assert (out_dir / "vBRS/include/vBrsCfg.h").is_file()
    assert (out_dir / "vBRS/src/vBrs_Lcfg.c").is_file()
    assert (out_dir / "Makefile.config.generated").is_file()
    assert (out_dir / "MemMap/include/BswM_MemMap.h").is_file()
    assert (out_dir / "MemMap/include/Rte_MemMap.h").is_file()
    assert len(rep.generated_files) >= 10

    # Second run reports unchanged files cleanly
    rep2 = generate_platform_artifacts(project, out_dir, flat=False)
    assert rep2.generated_files == []
    assert len(rep2.unchanged_files) == len(rep.generated_files)


def test_comstack_cfg_ignores_nested_pdu_collection(tmp_path):
    project, _ = _build_platform_project(tmp_path)
    configuration = project.module_managers["EcuC"].configuration
    configuration.containers.clear()
    config_set = _c(configuration, "EcucConfigSet", "/MICROSAR/EcuC/EcucConfigSet")
    _c(config_set, "EcucPduCollection", f"{config_set.definition_ref}/EcucPduCollection")

    header = render_comstack_cfg_h(project)

    assert "#define COMSTACK_CFG_H" in header
    assert "typedef" not in header


def test_comstack_cfg_uses_definition_default_and_checks_id_enum(tmp_path):
    project, _ = _build_platform_project(tmp_path)
    manager = project.module_managers["EcuC"]
    collection = manager.configuration.containers[0]
    definition = EcucContainerDef("EcucPduCollection", definition_ref=collection.definition_ref)
    definition.parameters["PduLengthTypeEnum"] = EcucParameterDef(
        "PduLengthTypeEnum", EcucParameterType.ENUMERATION, default_value="UINT8",
    )
    manager.module_def.add_container(definition)
    del collection.parameter_values["PduLengthTypeEnum"]

    header = render_comstack_cfg_h(project)
    assert "typedef uint16 PduIdType;" in header
    assert "typedef uint8 PduLengthType;" in header
    assert '#include "Std_Types.h"' not in header

    _p(collection, "PduIdTypeEnum", "UINT32", "ECUC-ENUMERATION-PARAM-DEF")
    with pytest.raises(ValueError, match="EcucPduCollection/PduIdTypeEnum"):
        render_comstack_cfg_h(project)


def test_audit_preserves_manifest_comstack_output(tmp_path, monkeypatch):
    project, proj_dir = _build_platform_project(tmp_path)
    template_dir = proj_dir / "templates" / "EcuC"
    # The shared fixture already binds the recovered template pack. This test
    # replaces its manifest with an explicit project-owned ComStack output.
    template_dir.mkdir(parents=True, exist_ok=True)
    (template_dir / "outputs.json").write_text(
        '{"outputs":[{"template":"ComStack_Cfg.h","output":"ComStack_Cfg.h","rel_dir":"include"}]}',
        encoding="utf-8",
    )
    header = "#define PROJECT_COMSTACK_CONFIG 1\n"
    (template_dir / "ComStack_Cfg.h").write_text(header, encoding="utf-8")
    reference = tmp_path / "reference"
    reference.mkdir()
    (reference / "ComStack_Cfg.h").write_text(header, encoding="utf-8")
    monkeypatch.setattr(
        "autosar_configurator.generator.template_audit.WorkspaceManager.load_project",
        lambda _self, _path: (project, []),
    )

    report = audit_project_templates(project.path, ref_gendata_dir=reference)

    detail = next(item for item in report.file_details if item.filename == "ComStack_Cfg.h")
    assert detail.define_match == detail.define_total == 1


def test_vbrs_lcfg_matches_7_field_brsmain_coretype_abi_and_macros(tmp_path):
    """vBrs_Lcfg.c must emit all 7 brsMain_CoreType fields using BRSHW_DEFINE_* macros, not invented BRSHW_SYMBOL_*."""
    project, _ = _build_platform_project(tmp_path)
    # Give OsCore0/OsCore1 explicit OsCoreId values and add a non-default FBL execution instance check
    os_cfg = project.module_managers["Os"].configuration
    _p(os_cfg.containers[0], "OsCoreId", 0)
    _p(os_cfg.containers[1], "OsCoreId", 1)
    vbrs_gen = project.module_managers["vBRS"].configuration.containers[0]
    _p(vbrs_gen, "vBRSExecutionInstance", "FBL", "ECUC-ENUMERATION-PARAM-DEF")
    hw_cfg = project.module_managers["vBRS"].configuration.containers[1]
    _p(hw_cfg, "vBRSPeriphClock", 100_000)  # Non-whole MHz values must retain their Hz precision.

    files = render_vbrs_files(project)
    lcfg_c = files["vBrs_Lcfg.c"]
    cfg_h = files["vBrsCfg.h"]

    assert "BRSHW_SYMBOL_" not in lcfg_c
    assert "const uint32 BrsMain_CoreConfig_Size = 2u;" in lcfg_c
    assert "/* .LogicalCoreId        = */ 0u," in lcfg_c
    assert "/* .PhysicalCoreId       = */ 0u," in lcfg_c
    assert "(Brs_AddressOfConstType)(&BRSHW_DEFINE_STARTUP_STACK(0))," in lcfg_c
    assert "/* .CoreIsAsr            = */ ASR," in lcfg_c
    assert "(Brs_AddressOfConstType)(&BRSHW_DEFINE_EXCVEC(0))," in lcfg_c
    assert "(Brs_AddressOfConstType)(&BRSHW_DEFINE_INTVEC(0))" in lcfg_c
    assert "/* .LogicalCoreId        = */ 1u," in lcfg_c
    assert "/* .PhysicalCoreId       = */ 1u," in lcfg_c
    assert "(Brs_AddressOfConstType)(&BRSHW_DEFINE_STARTUP_STACK(1))," in lcfg_c

    assert "#define BRS_ENABLE_FBL_SUPPORT" in cfg_h
    assert "#define BRS_PERIPH_CLOCK 100000" in cfg_h

    # Ensure core naming like "OsCore10" does not collide with core 0 via endswith("0")
    os_cfg.containers.clear()
    _p(_c(os_cfg, "MasterCore", "/MICROSAR/Os/OsCore"), "OsCoreId", 0)
    project.memory_map_config.options["startup_stack_regions"] = {"2": "STACK_C1"}
    c2 = _c(os_cfg, "OsCore2", "/MICROSAR/Os/OsCore")
    _p(c2, "OsCoreId", 2)
    files2 = render_vbrs_files(project)
    assert "BRS_CPU_CORE_0_USED = 1" in files2["Makefile.config.generated"]
    assert "BRS_CPU_CORE_1_USED = 0" in files2["Makefile.config.generated"]
    assert "BRS_CPU_CORE_2_USED = 1" in files2["Makefile.config.generated"]


def test_render_module_memmap_h_covers_all_p4_and_brs_sections_and_skips_virtual_modules(tmp_path):
    """Generated <Mod>_MemMap.h must cover all P4 CSL & Brs sections and skip virtual modules."""
    project, proj_dir = _build_platform_project(tmp_path)
    for mod in ("CanIf", "ComM", "EcuM", "MemMap"):
        mdef = EcucModuleDef(mod, definition_ref=f"/MICROSAR/{mod}")
        project.add_module(mdef, proj_dir / "config" / f"{mod}.arxml")
    os_cfg = project.module_managers["Os"].configuration
    _c(os_cfg, "SystemApplication_OsCore0", "/MICROSAR/Os/OsApplication")
    _c(os_cfg, "SystemApplication_OsCore1", "/MICROSAR/Os/OsApplication")

    out_dir = tmp_path / "plat_memmap_out"
    generate_platform_artifacts(project, out_dir, flat=False)
    mm_dir = out_dir / "MemMap" / "include"

    # Virtual modules must NOT emit bogus *_MemMap.h
    assert not (mm_dir / "MemMap_MemMap.h").exists()
    assert not (mm_dir / "EcuC_MemMap.h").exists()
    assert not (mm_dir / "vBaseEnv_MemMap.h").exists()

    # Brs_MemMap.h emitted when vBRS is present
    brs_mm = (mm_dir / "Brs_MemMap.h").read_text(encoding="utf-8")
    assert "BRS_START_SEC_STARTUP_CODE" in brs_mm
    assert "BRS_START_SEC_RAM_CODE" in brs_mm

    canif_mm = (mm_dir / "CanIf_MemMap.h").read_text(encoding="utf-8")
    assert "CANIF_START_SEC_CONST_8BIT" in canif_mm
    assert "CANIF_START_SEC_VAR_NOINIT_32BIT" in canif_mm

    comm_mm = (mm_dir / "ComM_MemMap.h").read_text(encoding="utf-8")
    assert "COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED" in comm_mm
    assert "COMM_START_SEC_VAR_CLEARED_UNSPECIFIED" in comm_mm
    assert "COMM_START_SEC_VAR_NOCACHE_NO_INIT_8" in comm_mm
    assert "COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED" in comm_mm

    ecum_mm = (mm_dir / "EcuM_MemMap.h").read_text(encoding="utf-8")
    assert "ECUM_START_SEC_VAR_NO_INIT_UNSPECIFIED" in ecum_mm
    assert "ECUM_START_SEC_VAR_PARTITION_SYSTEMAPPLICATION_OSCORE0_NOCACHE_NO_INIT_32" in ecum_mm
    assert "ECUM_START_SEC_VAR_PARTITION_SYSTEMAPPLICATION_OSCORE1_NOCACHE_NO_INIT_32" in ecum_mm

    _c(os_cfg, "OsTask_10ms_Core0", "/MICROSAR/Os/OsTask")
    generate_platform_artifacts(project, out_dir, flat=False, force=True)
    rte_mm = (mm_dir / "Rte_MemMap.h").read_text(encoding="utf-8")
    assert "RTE_START_SEC_SYSTEMAPPLICATION_OSCORE0_CODE" in rte_mm
    assert "RTE_START_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED" in rte_mm
    assert "RTE_START_SEC_VAR_SystemApplication_OsCore0_NOCACHE_ZERO_INIT_8BIT" in rte_mm
    assert "RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED" in rte_mm
    assert "RTE_START_SEC_OSTASK_10MS_CORE0_CODE" in rte_mm

    clang = shutil.which("clang")
    if clang:
        probe_c = tmp_path / "rte_memmap_check.c"
        probe_c.write_text(
            "\n".join([
                '#define RTE_START_SEC_VAR_SystemApplication_OsCore0_NOCACHE_ZERO_INIT_8BIT',
                '#include "Rte_MemMap.h"',
                'static unsigned char g_state = 0U;',
                '#define RTE_STOP_SEC_VAR_SystemApplication_OsCore0_NOCACHE_ZERO_INIT_8BIT',
                '#include "Rte_MemMap.h"',
                '#define RTE_START_SEC_SYSTEMAPPLICATION_OSCORE0_CODE',
                '#include "Rte_MemMap.h"',
                'unsigned char get_state(void) { return g_state; }',
                '#define RTE_STOP_SEC_SYSTEMAPPLICATION_OSCORE0_CODE',
                '#include "Rte_MemMap.h"',
            ]),
            encoding="utf-8",
        )
        proc = subprocess.run(
            [
                clang,
                "--target=armv8r-none-eabi",
                "-fsyntax-only",
                "-Wall",
                "-Wextra",
                "-Werror",
                f"-I{mm_dir}",
                str(probe_c),
            ],
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, f"clang Rte_MemMap.h check failed:\n{proc.stderr}"


def test_module_memmap_h_clang_syntax_check(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not installed")

    mm_text = render_module_memmap_h("BswM", compiler="LlvmHighTec")
    assert '# pragma clang section text = ".MSR_CODE"' in mm_text
    assert '# pragma clang section rodata = ".MSR_CONST"' in mm_text

    mm_path = tmp_path / "BswM_MemMap.h"
    mm_path.write_text(mm_text, encoding="utf-8")

    c_path = tmp_path / "bswm_memmap_check.c"
    c_path.write_text(
        '\n'.join([
            '#define BSWM_START_SEC_CONST_16',
            '#include "BswM_MemMap.h"',
            'static const unsigned short kVal = 42U;',
            '#define BSWM_STOP_SEC_CONST_16',
            '#include "BswM_MemMap.h"',
            '#define BSWM_START_SEC_CODE',
            '#include "BswM_MemMap.h"',
            'unsigned short get_val(void) { return kVal; }',
            '#define BSWM_STOP_SEC_CODE',
            '#include "BswM_MemMap.h"',
        ]),
        encoding="utf-8",
    )
    proc = subprocess.run(
        [
            clang,
            "--target=armv8r-none-eabi",
            "-fsyntax-only",
            "-Wall",
            "-Wextra",
            "-Werror",
            f"-I{tmp_path}",
            str(c_path),
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"clang failed:\n{proc.stderr}"


def test_rte_companion_headers_and_audit_service(tmp_path):
    project, proj_dir, _mods = build_phase23_project(tmp_path)
    out_dir = tmp_path / "rte_out"
    rep = RteSchMGenerator(project, include_phase2_3=True).generate(out_dir, flat=False)
    assert rep.ok

    inc = out_dir / "Rte/include"
    assert (inc / "Rte_Compiler_Cfg.h").is_file()
    assert (inc / "Rte_Hook.h").is_file()
    assert (inc / "Components/MotorCtrl_MemMap.h").is_file()

    comp_cfg = (inc / "Rte_Compiler_Cfg.h").read_text(encoding="utf-8")
    assert "# define RTE_MOTORCTRL_APPL_VAR" in comp_cfg
    assert "# define MotorCtrl_CODE" in comp_cfg
    swc_mm = (inc / "Components/MotorCtrl_MemMap.h").read_text(encoding="utf-8")
    assert "MotorCtrl_START_SEC_VAR_NOINIT_UNSPECIFIED" in swc_mm
    assert "OS_START_SEC_SystemApplication_OsCore0_VAR_NOINIT_UNSPECIFIED" in swc_mm

    # Audit a project containing an unexpanded template tag and a reference header
    tpl_dir = proj_dir / "templates/Com"
    tpl_dir.mkdir(parents=True, exist_ok=True)
    (tpl_dir / "Com_Cfg.h").write_text(
        '#define COM_PRESENT 1\n/* [!"\'[!UNEXPANDED_TAG!]\'"!] */\n',
        encoding="utf-8",
    )
    ref_dir = tmp_path / "ref_gendata"
    ref_dir.mkdir()
    (ref_dir / "Com_Cfg.h").write_text("# define COM_PRESENT 1\n# define COM_OTHER 2\n", encoding="utf-8")

    # Save .dpa so audit_project_templates can load from path
    dpa_path = project.path
    ws = WorkspaceManager()
    ws.current_project = project
    ws.save_project()

    audit_rep = audit_project_templates(dpa_path, ref_gendata_dir=ref_dir, include_platform_gen=True)
    assert audit_rep.error_modules == 0
    assert audit_rep.total_unexpanded_files >= 1
    com_res = next(m for m in audit_rep.module_results if m.module_name == "Com")
    assert com_res.status == "OK"
    assert com_res.define_match_total == 1 and com_res.define_ref_total == 2
    assert "# Template Audit Report:" in audit_rep.to_markdown()
    assert isinstance(audit_rep.to_dict(), dict)

    # CLI test (--fail-on-error returns 1 because of unexpanded tag)
    json_out = tmp_path / "audit.json"
    rc = audit_cli_main(["--dpa", str(dpa_path), "--json", str(json_out), "--fail-on-error"])
    assert rc == 1
    assert json_out.is_file()


def test_real_startapplication1_p4_1_audit_and_parity_readonly(tmp_path):
    desktop = Path(__file__).resolve().parents[3]
    real_dpa = desktop / "test3/StartApplication1/StartApplication1.dpa"
    ref_gendata = desktop / "未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData"
    if not real_dpa.is_file() or not ref_gendata.is_dir():
        pytest.skip("External StartApplication1.dpa or StartApplication GenData fixture not available")

    rep = audit_project_templates(
        real_dpa,
        ref_gendata_dir=ref_gendata,
        include_platform_gen=True,
        include_rte_phase2_3=True,
        run_clang=False,
    )

    # This project selects the two-file overlay. A stale local chip definition
    # must block that module without destroying results for the other modules.
    from lxml import etree
    import yaml
    root = real_dpa.parent
    metadata = yaml.safe_load((root / "chips/THA6206_LFBGA292.yaml").read_text())["metadata"]
    xml = etree.parse(str(root / "config/vBaseEnv.arxml"))
    frequency = xml.xpath("string(//*[local-name()='SHORT-NAME' and text()='Tongxin_THA6206']/.."
                          "//*[local-name()='DEFINITION-REF' and contains(., '/vBaseEnvCpuMaxFrequency')]"
                          "/../*[local-name()='VALUE'])")
    conflict = int(frequency) != metadata["cpu_frequency"]
    assert rep.total_loaded_modules == 28
    assert rep.ok_modules == 28 - int(conflict)
    assert rep.skipped_modules == 0
    assert rep.error_modules == int(conflict)
    assert rep.total_unexpanded_files == 0

    # CanTrcv must route through CanTrcv_Tle9255 and render CanTrcv_30_Tle9255_Cfg.h/.c
    trcv = next(m for m in rep.module_results if m.module_name == "CanTrcv")
    assert trcv.status == "OK"
    assert trcv.template_dir_name == "CanTrcv_Tle9255"
    assert trcv.generated_count >= 2

    # Platform + RTE companion files achieve full coverage for P4-1 targets
    by_file = {d.filename: d for d in rep.file_details}
    # ComStack_Cfg.h is only produced when an EcuC template source binds a
    # ComStack template; the external StartApplication1 project carries no such
    # template, so its absence is expected (no legacy Python fallback is used).
    if "ComStack_Cfg.h" in by_file:
        assert by_file["ComStack_Cfg.h"].status == "matched"
    assert by_file["Rte_Compiler_Cfg.h"].status == "matched"
    assert by_file["Rte_Hook.h"].status == "matched"
    assert by_file["McuFsmComponent_MemMap.h"].status == "matched"
    assert by_file["BswM_MemMap.h"].status == "matched"
    brs = next(m for m in rep.module_results if m.module_name == "vBRS")
    if conflict:
        assert brs.status == "ERROR" and brs.generated_count == 0
        assert "cpu_frequency" in brs.error_message and frequency in brs.error_message
    else:
        assert brs.status == "OK"
        assert {"vBRS_Cfg.h", "vBRS_Cfg.c"} <= by_file.keys()
    assert not {"vBrsCfg.h", "vBrs_Lcfg.h", "vBrs_Lcfg.c", "Makefile.config.generated"} & by_file.keys()
    assert by_file["Det_Cfg.h"].define_match == by_file["Det_Cfg.h"].define_total
    assert by_file["Crc_Cfg.h"].define_match == by_file["Crc_Cfg.h"].define_total

    # The CLI must expose exactly the same validation outcome.
    md_out = tmp_path / "sa1_audit.md"
    rc = audit_cli_main(["--dpa", str(real_dpa), "--ref-gendata", str(ref_gendata), "--md", str(md_out), "--fail-on-error"])
    assert rc == int(conflict)
    assert md_out.is_file()


def test_audit_reports_template_execution_error_platform_files_and_clang_gate(tmp_path, monkeypatch):
    """template_audit must report CodeGenerator failures as ERROR, include MemMap/vBRS, and fail CLI on clang errors."""
    project, proj_dir = _build_platform_project(tmp_path)

    # Create a broken EB template for BswM that triggers [!ERROR!] inside CodeGenerator.generate_all()
    bswm_tpl = proj_dir / "templates" / "BswM"
    bswm_tpl.mkdir(parents=True, exist_ok=True)
    (bswm_tpl / "BswM_Cfg.h").write_text('[!ERROR "intentional failure"!]\n', encoding="utf-8")

    # Create a valid template for Os so we can verify no double-nesting (Os/include/..., NOT Os/Os/include/...)
    os_tpl = proj_dir / "templates" / "Os"
    os_tpl.mkdir(parents=True, exist_ok=True)
    (os_tpl / "Os_Cfg.h").write_text("#define OS_OK 1\n", encoding="utf-8")

    monkeypatch.setattr(
        "autosar_configurator.generator.template_audit.WorkspaceManager.load_project",
        lambda _self, _path: (project, []),
    )

    rep = audit_project_templates(project.path, include_platform_gen=True)
    by_mod = {m.module_name: m for m in rep.module_results}

    # 1) Template failure must be reported as ERROR (never SKIPPED or OK)
    assert by_mod["BswM"].status == "ERROR"
    assert rep.error_modules >= 1

    # 2) Platform-generated modules (vBRS, EcuC) must be promoted from SKIPPED to OK
    assert by_mod["vBRS"].status == "OK"
    assert by_mod["EcuC"].status == "OK"

    # 3) Companion MemMap headers must appear in file_details even when MemMap is not a loaded ECUC module
    detail_names = {d.filename for d in rep.file_details}
    assert "BswM_MemMap.h" in detail_names
    assert "Brs_MemMap.h" in detail_names

    # 4) Non-platform module files must NOT be double-nested under Os/Os/...
    assert all(not p.replace("\\", "/").startswith("Os/Os/") for p in by_mod["Os"].generated_files)

    # 5) CLI --fail-on-error must return 1 when clang_failures is non-empty (even with 0 module/tag errors)
    from autosar_configurator.generator.template_audit import TemplateAuditReport

    fake_rep = TemplateAuditReport(
        project_name="Fake",
        dpa_path=str(project.path),
        ok_modules=1,
        clang_checked_files=1,
        clang_passed_files=0,
        clang_failures=[("Foo.c", "error: undeclared identifier")],
    )
    monkeypatch.setattr("tools.audit_templates.audit_project_templates", lambda *_a, **_kw: fake_rep)
    assert audit_cli_main(["--dpa", str(project.path), "--clang", "--fail-on-error"]) == 1


def test_render_module_memmap_h_rejects_gcc_and_allows_explicit_host_stub(tmp_path):
    project, _proj_dir = _build_platform_project(tmp_path)

    for bad_compiler in ("gcc", "GCC", "ghs", ""):
        with pytest.raises(ValueError, match="Missing MemMap template"):
            render_module_memmap_h("Rte", compiler=bad_compiler)

    out_dir = tmp_path / "gen_gcc_refused"
    with pytest.raises(ValueError, match="Missing MemMap template"):
        generate_platform_artifacts(
            project,
            out_dir,
            flat=False,
            include_memmap=True,
            include_comstack=False,
            include_vbrs=False,
            compiler="GCC",
        )
    assert not out_dir.exists() or list(out_dir.rglob("*")) == []

    host_hdr = render_module_memmap_h("Rte", compiler="host")
    assert "host stub Memory Mapping header" in host_hdr
    assert "pragma-free" in host_hdr
    assert "# pragma clang section" not in host_hdr
    assert "#ifndef MICROSAR_DISABLE_MEMMAP" in host_hdr
    assert "# error" in host_hdr or "#  error" in host_hdr
    assert "# pragma clang section" not in host_hdr
    assert "pragma clang section" not in host_hdr


def test_render_module_memmap_h_rejects_gcc_and_requires_explicit_host(tmp_path):
    assert render_module_memmap_h("BswM", compiler="ads")
    host_mm = render_module_memmap_h("BswM", compiler="host")
    assert "host stub Memory Mapping header" in host_mm
    assert "# pragma clang section" not in host_mm

    project, _ = _build_platform_project(tmp_path)
    out_dir = tmp_path / "rejected_gcc"
    for bad_compiler in ("gcc", "ghs", "unsupported"):
        with pytest.raises(ValueError, match="Missing MemMap template"):
            render_module_memmap_h("BswM", compiler=bad_compiler)
        with pytest.raises(ValueError, match="Missing MemMap template"):
            generate_platform_artifacts(
                project,
                out_dir,
                flat=False,
                include_memmap=True,
                include_comstack=False,
                include_vbrs=False,
                compiler=bad_compiler,
            )
    assert not out_dir.exists()
