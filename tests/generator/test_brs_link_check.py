"""Unit and live-gated tests for tools/brs_link_check (Task 9)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from autosar_configurator.core.hardware.chip_database import ChipDatabase
from autosar_configurator.core.memmap.config import (
    BSS,
    CODE,
    DATA,
    STACK,
    ExecRegion,
    MemoryMapConfig,
)
from autosar_configurator.core.memmap.init_tables import build_init_tables
from autosar_configurator.core.memmap.linkfile import prepare_generation
from autosar_configurator.core.memmap.plan import build_plan
from autosar_configurator.core.memmap.symbols import ADS
from tools.brs_link_check import (
    build_armclang_command,
    build_armlink_command,
    is_ads_available,
    parse_armlink_map,
    parse_undefined_symbols,
    run_link_check,
    verify_link_map,
)
from tools.brs_link_check.stubs import write_stubs

CHIPS_DIR = REPO_ROOT / "autosar_configurator" / "data" / "chips"


def _tha6206_sample_layout():
    db = ChipDatabase(CHIPS_DIR)
    chip = db.get_chip("THA6206_LFBGA292")
    assert chip is not None
    config = MemoryMapConfig(
        chip="THA6206_LFBGA292",
        regions=[
            ExecRegion(
                name="OS_EXCVEC_CORE0_CODE",
                memory="PFLASH0",
                window="PFLASH0_NORMAL",
                kind=CODE,
                order=0,
                start_mode="offset",
                offset=0,
            ),
            ExecRegion(
                name="OS_EXCVEC_CORE1_CODE",
                memory="PFLASH0",
                window="PFLASH0_NORMAL",
                kind=CODE,
                order=1,
            ),
            ExecRegion(
                name="STACK_C0",
                memory="CPU0BTCM",
                window="CPU0BTCM",
                kind=STACK,
                order=0,
                start_mode="offset",
                offset=0,
                size=1024,
            ),
            ExecRegion(
                name="STACK_C1",
                memory="CPU1BTCM",
                window="CPU1BTCM",
                kind=STACK,
                order=0,
                start_mode="offset",
                offset=0,
                size=1024,
            ),
            ExecRegion(
                name="LMU1_DATA",
                memory="LMU1",
                window="LMU1_NORMAL",
                kind=DATA,
                order=0,
                start_mode="offset",
                offset=0,
            ),
            ExecRegion(
                name="LMU1_BSS",
                memory="LMU1",
                window="LMU1_NORMAL",
                kind=BSS,
                order=1,
            ),
        ],
    )
    plan = build_plan(config, [], chip.memory_regions)
    init_res = build_init_tables(plan, config, chip.memory_regions, ADS, cores=(0, 1))
    assert not init_res.refused, init_res.refusals
    return chip, config, plan, init_res


def _synthetic_good_map() -> str:
    return """\
ARM Linker, 6.18 [Build 22]

Memory Map of the image

  Image Entry point : 0x10000000

  Load Region LR_FLASH (Base: 0x10000000, Size: 0x00002400, Max: 0x00400000, ABSOLUTE)

    Execution Region OS_EXCVEC_CORE0_CODE (Exec base: 0x10000000, Load base: 0x10000000, Size: 0x00000100, Max: 0x00400000, ABSOLUTE)
    Execution Region OS_EXCVEC_CORE1_CODE (Exec base: 0x10000100, Load base: 0x10000100, Size: 0x00000100, Max: 0x00400000, ABSOLUTE)
    Execution Region STACK_C0 (Base: 0x00020000, Size: 0x00000400, Max: 0x00000400, ABSOLUTE, UNINIT)
    Execution Region STACK_C1 (Base: 0x00120000, Size: 0x00000400, Max: 0x00000400, ABSOLUTE, UNINIT)
    Execution Region LMU1_DATA (Exec base: 0x20000000, Load base: 0x10002000, Size: 0x00000140, Max: 0x00040000, ABSOLUTE)
    Execution Region LMU1_BSS (Exec base: 0x20000140, Load base: 0x10002100, Size: 0x00000200, Max: 0x00040000, ABSOLUTE)

Image Symbol Table

    Global Symbols

    Symbol Name                              Value     Ov Type        Size  Object(Section)
    Image$$OS_EXCVEC_CORE0_CODE$$Base        0x10000000   Number         0  anon$$obj.o ABSOLUTE
    _OS_EXCVEC_CORE0_CODE_START              0x10000000   Number         0  anon$$obj.o ABSOLUTE
    Image$$OS_EXCVEC_CORE1_CODE$$Base        0x10000100   Number         0  anon$$obj.o ABSOLUTE
    _OS_EXCVEC_CORE1_CODE_START              0x10000100   Number         0  anon$$obj.o ABSOLUTE
    Image$$STACK_C0$$ZI$$Limit               0x00020400   Number         0  anon$$obj.o ABSOLUTE
    _STACK_C0_LIMIT                          0x00020400   Number         0  anon$$obj.o ABSOLUTE
    Image$$STACK_C1$$ZI$$Limit               0x00120400   Number         0  anon$$obj.o ABSOLUTE
    _STACK_C1_LIMIT                          0x00120400   Number         0  anon$$obj.o ABSOLUTE
    Image$$LMU1_DATA$$Base                   0x20000000   Number         0  anon$$obj.o ABSOLUTE
    Image$$LMU1_DATA$$ZI$$Base               0x20000100   Number         0  anon$$obj.o ABSOLUTE
    Image$$LMU1_DATA$$ZI$$Limit              0x20000140   Number         0  anon$$obj.o ABSOLUTE
    Load$$LMU1_DATA$$Base                    0x10002000   Number         0  anon$$obj.o ABSOLUTE
    Load$$LMU1_DATA$$Limit                   0x10002100   Number         0  anon$$obj.o ABSOLUTE
    Image$$LMU1_BSS$$ZI$$Base                0x20000140   Number         0  anon$$obj.o ABSOLUTE
    Image$$LMU1_BSS$$ZI$$Limit               0x20000340   Number         0  anon$$obj.o ABSOLUTE
"""


class TestBrsLinkCheckOffline:
    def test_parse_and_verify_good_tha6206_map(self):
        _, config, _, init_res = _tha6206_sample_layout()
        parsed = parse_armlink_map(_synthetic_good_map())
        assert "LMU1_DATA" in parsed.execution_regions
        assert parsed.execution_regions["LMU1_DATA"].load_base == 0x10002000
        assert parsed.execution_regions["STACK_C0"].exec_limit == 0x00020400

        report = verify_link_map(parsed, init_res, config)
        assert report.ok is True, report.format_summary()
        assert report.checked_stacks == 2
        assert report.checked_copy_entries == 1
        assert report.checked_zero_entries == 2  # LMU1_DATA ZI + LMU1_BSS
        assert report.findings == []

    def test_detects_unresolved_symbol(self):
        _, config, _, init_res = _tha6206_sample_layout()
        broken_map = "\n".join(
            line for line in _synthetic_good_map().splitlines() if "_STACK_C1_LIMIT" not in line
        )
        linker_err = "Error: L6218E: Undefined symbol _STACK_C1_LIMIT (referred from vBrs_Lcfg.o)."
        assert parse_undefined_symbols(linker_err) == ["_STACK_C1_LIMIT"]

        parsed = parse_armlink_map(broken_map, linker_output=linker_err)
        report = verify_link_map(parsed, init_res, config)
        assert report.ok is False
        assert any(f.category == "unresolved_symbol" and f.subject == "_STACK_C1_LIMIT" for f in report.findings)

    def test_detects_copy_load_address_mismatch(self):
        _, config, _, init_res = _tha6206_sample_layout()
        bad_map = _synthetic_good_map().replace(
            "Load$$LMU1_DATA$$Base                    0x10002000",
            "Load$$LMU1_DATA$$Base                    0x10009999",
        )
        parsed = parse_armlink_map(bad_map)
        report = verify_link_map(parsed, init_res, config)
        assert report.ok is False
        assert any(f.category == "init_table_mismatch" and f.subject == "LMU1_DATA" for f in report.findings)

    def test_detects_stack_limit_mismatch(self):
        _, config, _, init_res = _tha6206_sample_layout()
        bad_map = _synthetic_good_map().replace(
            "_STACK_C0_LIMIT                          0x00020400",
            "_STACK_C0_LIMIT                          0x00020300",
        )
        parsed = parse_armlink_map(bad_map)
        report = verify_link_map(parsed, init_res, config)
        assert report.ok is False
        assert any(f.category == "stack_limit_mismatch" and f.subject == "_STACK_C0_LIMIT" for f in report.findings)

    def test_detects_excvec_base_mismatch(self):
        _, config, _, init_res = _tha6206_sample_layout()
        bad_map = _synthetic_good_map().replace(
            "_OS_EXCVEC_CORE1_CODE_START              0x10000100",
            "_OS_EXCVEC_CORE1_CODE_START              0x10000200",
        )
        parsed = parse_armlink_map(bad_map)
        report = verify_link_map(parsed, init_res, config)
        assert report.ok is False
        assert any(f.category == "excvec_mismatch" and f.subject == "_OS_EXCVEC_CORE1_CODE_START" for f in report.findings)

    def test_command_builders_include_required_ads_flags(self, tmp_path: Path):
        cc_cmd = build_armclang_command(
            Path("armclang"),
            tmp_path / "BrsMain.c",
            tmp_path / "BrsMain.o",
            [tmp_path / "inc"],
        )
        assert "-DBRS_COMP_LLVMHIGHTEC" in cc_cmd
        assert "-mcpu=cortex-r52" in cc_cmd

        ld_cmd = build_armlink_command(
            Path("armlink"),
            [tmp_path / "BrsMain.o"],
            tmp_path / "scatter.scat",
            tmp_path / "vLinkGen_ads.steer",
            tmp_path / "out.axf",
            tmp_path / "out.map",
        )
        assert "--datacompressor=off" in ld_cmd
        assert f"--scatter={tmp_path / 'scatter.scat'}" in ld_cmd
        assert f"--edit={tmp_path / 'vLinkGen_ads.steer'}" in ld_cmd
        assert "--map" in ld_cmd
        assert "--symbols" in ld_cmd

    def test_write_stubs_respects_existing_headers(self, tmp_path: Path):
        existing_inc = tmp_path / "existing_inc"
        existing_inc.mkdir()
        (existing_inc / "Os.h").write_text("/* real Os.h */\n", encoding="utf-8")

        src_dir, inc_dir = write_stubs(tmp_path / "stubs", existing_include_dirs=(existing_inc,))
        stub_c = (src_dir / "brs_os_ecum_stubs.c").read_text(encoding="utf-8")
        assert "Os_InitMemory" in stub_c
        assert "EcuM_Init" in stub_c
        assert "StartNonAutosarCore" in stub_c
        assert not (inc_dir / "Os.h").exists()
        assert (inc_dir / "EcuM.h").is_file()


_ADS_READY, _ADS_REASON = is_ads_available()


@pytest.mark.skipif(not _ADS_READY, reason=f"ADS toolchain not configured/available: {_ADS_REASON}")
def test_live_ads_link_check_tha6206_sample(tmp_path: Path):
    """Live ADS compile + link check (skipped automatically when ADS env vars are unavailable)."""
    from autosar_configurator.generator.generator import CodeGenerator
    from tests.generator.test_vbrs_templates import (
        FIXTURE_ROOT,
        VBRS_PACK_DIR,
        _build_user_os_and_ecuc,
        _load_vbrs_fixture_config,
    )

    chip, config, _, init_res = _tha6206_sample_layout()
    gen = prepare_generation(ADS, config, [], chip.memory_regions, include_init_tables=True, cores=(0, 1))
    assert not gen.refused and gen.file is not None

    mod_def, vbrs_cfg = _load_vbrs_fixture_config(FIXTURE_ROOT / "sample_default")
    vbrs_out = tmp_path / "vbrs_gen"
    vbrs_gen = CodeGenerator(
        mod_def,
        vbrs_cfg,
        package_template_dir=VBRS_PACK_DIR,
        all_configurations=_build_user_os_and_ecuc([(0, 0, True), (1, 1, True)]),
        chip_definition=chip,
        memory_map_config=config,
    )
    assert vbrs_gen.generate_all(vbrs_out, flat=True) is True

    gen_files = {f.file_name: f.text for f in gen.companion_files}
    for rel in ("include/vBrsCfg.h", "include/vBrs_Lcfg.h", "src/vBrs_Lcfg.c"):
        p = vbrs_out / rel
        gen_files[p.name] = p.read_text(encoding="utf-8")

    report = run_link_check(
        generated_files=gen_files,
        scatter_text=gen.file.text,
        init_result=init_res,
        config=config,
        work_dir=tmp_path / "work",
    )
    assert report.ok is True, report.format_summary()
