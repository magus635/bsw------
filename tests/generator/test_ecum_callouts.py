"""Tests for data-driven EcuM_Callout_Stubs.c generation, <USERBLOCK> sync, and drift detection."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
from types import SimpleNamespace

from lxml import etree
import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.services import SystemServicesWorkbenchService
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator.ecum_callouts import (
    check_ecum_callout_drift,
    parse_userblocks,
    render_ecum_callout_stubs_c,
    sync_ecum_callout_stubs,
)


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


def _p(c: EcucContainerValue, name: str, val, dest_type: str = "ECUC-STRING-PARAM-DEF") -> None:
    c.set_parameter_value(name, val, f"{c.definition_ref}/{name}")
    c.parameter_values[name].dest_type = dest_type


def _add_init(list_c, short_name: str, mod_id: str, *, svc: str = "", hdr: str = "", code: str = ""):
    item = _c(list_c, short_name, f"{list_c.definition_ref}/EcuMDriverInitItem")
    _p(item, "EcuMModuleID", mod_id)
    if svc:
        _p(item, "EcuMModuleService", svc)
    if hdr:
        _p(item, "EcuMModuleHeader", hdr)
    if code:
        _p(item, "EcuMAdditionalInitCode", code)
    return item


def _build_ecum_callout_project(tmp_path: Path, *, slave_core_handling: bool = True):
    proj_dir = tmp_path / "ecum_callout_proj"
    proj_dir.mkdir(parents=True, exist_ok=True)
    ws = WorkspaceManager()
    project = ws.create_project("EcuMCalloutProj", proj_dir / "EcuMCalloutProj.dpa", format_version=8)

    mods = {}
    for mod in ("EcuM", "EcuC", "vSet", "Os", "Mcu", "Det", "Spi", "NvM", "Dsadc"):
        mdef = EcucModuleDef(mod, definition_ref=f"/MICROSAR/{mod}")
        mods[mod] = project.add_module(mdef, proj_dir / "config" / f"{mod}.arxml").configuration

    # EcuM general + wakeup + init lists
    eg = _c(mods["EcuM"], "EcuMGeneral", "/MICROSAR/EcuM/EcuMGeneral")
    _p(eg, "EcuMSlaveCoreHandling", slave_core_handling, "ECUC-BOOLEAN-PARAM-DEF")

    ecum_cfg = _c(mods["EcuM"], "EcuMConfiguration", "/MICROSAR/EcuM/EcuMConfiguration")
    common = _c(ecum_cfg, "EcuMCommonConfiguration", "/MICROSAR/EcuM/EcuMConfiguration/EcuMCommonConfiguration")
    ws_pwr = _c(common, "ECUM_WKSOURCE_POWER", "/MICROSAR/EcuM/EcuMConfiguration/EcuMCommonConfiguration/EcuMWakeupSource")
    _p(ws_pwr, "EcuMWakeupSourceId", 0, "ECUC-INTEGER-PARAM-DEF")

    l0 = _c(common, "EcuMDriverInitListZero", "/MICROSAR/EcuM/EcuMConfiguration/EcuMCommonConfiguration/EcuMDriverInitListZero")
    _add_init(l0, "Det_InitMemory", "Det", svc="Det_InitMemory", hdr="Det.h")
    _add_init(l0, "Det_Init", "Det", svc="Det_Init", hdr="Det.h")

    l1 = _c(common, "EcuMDriverInitListOne", "/MICROSAR/EcuM/EcuMConfiguration/EcuMCommonConfiguration/EcuMDriverInitListOne")
    _add_init(l1, "Mcu_Init", "Mcu", svc="Mcu_Init", hdr="Mcu.h")
    _add_init(
        l1,
        "Mcu_Clock",
        "Code",
        hdr="Mcu.h",
        code="Mcu_InitClock(McuConf_0);while (MCU_PLL_LOCKED != Mcu_GetPllStatus());Mcu_DistributePllClock();",
    )
    _add_init(l1, "Spi_Init", "Spi", svc="Spi_Init", hdr="Spi.h")
    _add_init(l1, "DsadcInit", "Code", hdr="Dsadc.h", code="Dsadc_Init(&Dsadc_ConfigSet[0]);")

    l2 = _c(common, "EcuMDriverInitListTwo", "/MICROSAR/EcuM/EcuMConfiguration/EcuMCommonConfiguration/EcuMDriverInitListTwo")
    _add_init(l2, "NvM_ReadAll", "NvM", svc="NvM_ReadAll", hdr="NvM.h")

    # EcuC ConfigPtrName lookup
    ecuc_gen = _c(mods["EcuC"], "EcucGeneral", "/MICROSAR/EcuC/EcucGeneral")
    bsw_init = _c(ecuc_gen, "BswInitialization", "/MICROSAR/EcuC/EcucGeneral/BswInitialization")
    for fn_name, ptr_name in (("Det_Init", "Det_Config_Ptr"), ("Mcu_Init", "Mcu_ConfigSet")):
        fn_c = _c(bsw_init, fn_name, "/MICROSAR/EcuC/EcucGeneral/BswInitialization/InitFunction")
        _p(fn_c, "ConfigPtrName", ptr_name)

    # vSet ConfigPtrName fallback for Spi_Init
    vset_init = _c(mods["vSet"], "vSetBswInitialization", "/MICROSAR/vSet/vSetBswInitialization")
    spi_fn = _c(vset_init, "Spi_Init", "/MICROSAR/vSet/vSetBswInitialization/vSetInitFunction")
    spi_inst = _c(spi_fn, "vSetInitFunctionInstance", "/MICROSAR/vSet/vSetBswInitialization/vSetInitFunction/vSetInitFunctionInstance")
    _p(spi_inst, "vSetConfigPtrName", "Spi_ConfigSet")

    return project, proj_dir, l0, l1, l2


def test_render_ecum_callout_stubs_c_covers_ptrs_additional_code_headers_and_core_guard(tmp_path):
    project, _dir, _l0, _l1, _l2 = _build_ecum_callout_project(tmp_path, slave_core_handling=True)
    rendered = render_ecum_callout_stubs_c(project)

    # Headers deduplicated (Mcu.h appears twice in config, once in output)
    assert rendered.count('#include "Mcu.h"') == 1
    assert '#include "Det.h"' in rendered
    assert '#include "Spi.h"' in rendered
    assert '#include "Dsadc.h"' in rendered
    assert '#include "NvM.h"' in rendered

    # Multi-core guard wraps InitZero, InitOne, and InitTwo
    assert "if (GetCoreID() == ECUM_CORE_ID_BSW)" in rendered
    assert "Det_InitMemory();" in rendered
    assert "Det_Init( Det_Config_Ptr );" in rendered
    assert "Mcu_Init( Mcu_ConfigSet );" in rendered
    assert "Mcu_InitClock(McuConf_0);while (MCU_PLL_LOCKED != Mcu_GetPllStatus());Mcu_DistributePllClock();" in rendered
    assert "Spi_Init( Spi_ConfigSet );" in rendered
    assert "Dsadc_Init(&Dsadc_ConfigSet[0]);" in rendered
    assert "EcuM_AL_DriverInitTwo" in rendered and "NvM_ReadAll();" in rendered

    # Single-core disables ECUM_CORE_ID_BSW guard
    project_single, _d2, *_ = _build_ecum_callout_project(tmp_path / "single", slave_core_handling=False)
    rendered_single = render_ecum_callout_stubs_c(project_single)
    assert "ECUM_CORE_ID_BSW" not in rendered_single
    assert "Mcu_Init( Mcu_ConfigSet );" in rendered_single


def test_sync_preserves_userblocks_creates_backup_and_is_idempotent(tmp_path):
    project, _dir, _l0, l1, _l2 = _build_ecum_callout_project(tmp_path)
    res1 = sync_ecum_callout_stubs(project)
    assert res1.written is True and res1.unchanged is False and res1.backup is None
    assert res1.path.is_file()

    # Immediate re-sync is a byte-identical no-op.
    res_noop = sync_ecum_callout_stubs(project)
    assert res_noop.written is False and res_noop.unchanged is True and res_noop.backup is None

    # User writes custom code inside USERBLOCKs.
    from autosar_configurator.generator.ecum_callouts import _userblock_banner

    txt = res1.path.read_text(encoding="utf-8")
    inc_banner = _userblock_banner("<USERBLOCK User Includes>")
    assert inc_banner in txt
    txt = txt.replace(
        "/* Add implementation of EcuM_AL_DriverInitOne */\n\n  return;",
        "User_CustomInitOneHook();",
    ).replace(
        inc_banner,
        f'{inc_banner}\n#include "UserBoard.h"',
    )
    assert '#include "UserBoard.h"' in txt and "User_CustomInitOneHook();" in txt
    res1.path.write_text(txt, encoding="utf-8")

    # Drift check ignores user edits inside USERBLOCKs.
    assert check_ecum_callout_drift(project, res1.path).in_sync is True

    # Add new ECUC item via SystemServicesWorkbenchService.
    svc = SystemServicesWorkbenchService(project)
    svc.add_ecum_init_item(
        "EcuMDriverInitListOne",
        "UserPostSpi",
        "Code",
        header="UserPost.h",
        additional_code="UserPost_Run(42u);",
    )
    drift = check_ecum_callout_drift(project, res1.path)
    assert not drift.in_sync
    assert "UserPost.h" in drift.missing_headers
    assert "EcuM_AL_DriverInitOne" in drift.function_diffs

    res2 = sync_ecum_callout_stubs(project)
    assert res2.written is True and res2.backup is not None and res2.backup.is_file()
    synced_txt = res2.path.read_text(encoding="utf-8")
    assert '#include "UserPost.h"' in synced_txt
    assert "UserPost_Run(42u);" in synced_txt
    assert '#include "UserBoard.h"' in synced_txt
    assert "User_CustomInitOneHook();" in synced_txt
    assert "EcuM_AL_DriverInitOne" in res2.preserved_userblocks
    assert check_ecum_callout_drift(project, res2.path).in_sync is True


def test_sync_rejects_broken_userblock_and_leaves_file_untouched(tmp_path):
    project, _dir, *_ = _build_ecum_callout_project(tmp_path)
    res1 = sync_ecum_callout_stubs(project)
    broken = res1.path.read_text(encoding="utf-8").replace("</USERBLOCK>", "/* removed */", 1)
    res1.path.write_text(broken, encoding="utf-8")

    drift = check_ecum_callout_drift(project, res1.path)
    assert not drift.in_sync and "USERBLOCK" in drift.error

    with pytest.raises(ValueError, match="USERBLOCK"):
        parse_userblocks(broken)
    with pytest.raises(ValueError, match="USERBLOCK"):
        sync_ecum_callout_stubs(project)
    assert res1.path.read_text(encoding="utf-8") == broken


def test_ecum_callout_stubs_c_compiles_with_host_c99_clang(tmp_path):
    clang = shutil.which("clang")
    if not clang:
        pytest.skip("clang not installed")

    project, _dir, *_ = _build_ecum_callout_project(tmp_path, slave_core_handling=True)
    c_path = sync_ecum_callout_stubs(project).path

    inc = tmp_path / "stubs"
    inc.mkdir()
    (inc / "Std_Types.h").write_text(
        "typedef unsigned char uint8;\n"
        "typedef unsigned char Std_ReturnType;\n"
        "typedef unsigned char AppModeType;\n"
        "typedef unsigned char StatusType;\n"
        "#define STD_ON 1\n"
        "#define STD_OFF 0\n"
        "#define FUNC(rettype, memclass) rettype\n"
        "#define ECUM_CODE\n",
        encoding="utf-8",
    )
    (inc / "EcuM.h").write_text(
        '#include "Std_Types.h"\n'
        "#define ECUM_NUMBER_OF_CORES 2\n"
        "#define ECUM_CORE_ID_BSW 0\n"
        "#define ECUM_CORE_ID_STARTUP 0\n"
        "#define ECUM_USE_DUMMY_STATEMENT STD_ON\n"
        "#define ECUM_E_HOOK_CONFIGURATION_DATA_INCONSISTENT 1\n"
        "#define ECUM_E_HOOK_INVALID_COREID 2\n"
        "typedef unsigned int EcuM_WakeupSourceType;\n"
        "typedef unsigned int EcuM_ResetType;\n"
        "int GetCoreID(void);\n"
        "void StartCore(uint8 coreId, StatusType *status);\n"
        "void StartOS(AppModeType mode);\n"
        "void ShutdownAllCores(Std_ReturnType err);\n",
        encoding="utf-8",
    )
    (inc / "EcuM_PrivateCfg.h").write_text("/* stub */\n", encoding="utf-8")
    (inc / "EcuM_MemMap.h").write_text("/* stub */\n", encoding="utf-8")
    (inc / "Det.h").write_text("extern const void *Det_Config_Ptr;\nvoid Det_InitMemory(void);\nvoid Det_Init(const void *cfg);\n", encoding="utf-8")
    (inc / "Mcu.h").write_text(
        "#define MCU_PLL_LOCKED 1\n"
        "#define McuConf_0 0\n"
        "extern const void *Mcu_ConfigSet;\n"
        "void Mcu_Init(const void *cfg);\n"
        "void Mcu_InitClock(int id);\n"
        "int Mcu_GetPllStatus(void);\n"
        "void Mcu_DistributePllClock(void);\n",
        encoding="utf-8",
    )
    (inc / "Spi.h").write_text("extern const void *Spi_ConfigSet;\nvoid Spi_Init(const void *cfg);\n", encoding="utf-8")
    (inc / "Dsadc.h").write_text("extern int Dsadc_ConfigSet[1];\nvoid Dsadc_Init(const int *cfg);\n", encoding="utf-8")
    (inc / "NvM.h").write_text("void NvM_ReadAll(void);\n", encoding="utf-8")

    proc = subprocess.run(
        [clang, "-fsyntax-only", "-std=c99", "-Wall", "-Wextra", "-Wno-empty-body", "-Werror", f"-I{inc}", str(c_path)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"clang check failed:\n{proc.stderr}"


def test_real_startapplication1_callout_drift_parity_readonly():
    desktop = Path(__file__).resolve().parents[3]
    cfg_dir = desktop / "test3/StartApplication1/config"
    ref_stubs = desktop / "未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/Source/EcuM_Callout_Stubs.c"
    if not (cfg_dir / "EcuM.arxml").is_file() or not ref_stubs.is_file():
        pytest.skip("External StartApplication1 configs or reference EcuM_Callout_Stubs.c unavailable")

    parser = ArxmlParser()
    modules = {}
    for mod in ("EcuM", "EcuC", "Os"):
        xml = etree.parse(str(cfg_dir / f"{mod}.arxml")).getroot()
        modules[mod] = SimpleNamespace(configuration=parser.parse_all_module_configurations(xml)[0])
    project = SimpleNamespace(path=desktop / "test3/StartApplication1/StartApplication1.dpa", module_managers=modules)

    drift = check_ecum_callout_drift(project, ref_stubs)
    assert drift.exists is True
    assert drift.missing_headers == ()
    assert drift.function_diffs == {}
    assert drift.in_sync is True
