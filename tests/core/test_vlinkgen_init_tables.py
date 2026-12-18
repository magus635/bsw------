"""Tests for startup init tables (vLinkGen_Cfg.h / vLinkGen_Lcfg.h / vLinkGen_Lcfg.c),
coverage/alignment/stack/vector checks, and ADS --datacompressor=off integration."""
from dataclasses import replace
from pathlib import Path

import pytest

from autosar_configurator.core.hardware.memory_regions import LOCAL, MemoryRegionDef
from autosar_configurator.core.memmap import linkfile
from autosar_configurator.core.memmap import plan as pl
from autosar_configurator.core.memmap.config import (
    ExecRegion,
    LoadRegion,
    MemoryMapConfig,
    set_vector_region,
)
from autosar_configurator.core.memmap.init_tables import (
    VLINKGEN_MAJOR_VERSION,
    VLINKGEN_MINOR_VERSION,
    build_init_tables,
)


def _tha6206_chip_windows():
    """Representative THA6206 2-core chip windows with ECC granularity & ITMU block-init owners."""
    return [
        MemoryRegionDef("CPUXATCM", 0x00000000, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=None),
        MemoryRegionDef("CPUXCTCM", 0x00200000, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=None),
        MemoryRegionDef("CPUXPFLASH0", 0x08000000, 0x300000, "flash", None, True),
        MemoryRegionDef("GMU_NORMAL", 0x10000000, 0x40000, "ram", None, True, ecc_granularity=4, block_init_core=None),
        MemoryRegionDef("LMU1_NORMAL", 0x10054000, 0x4000, "ram", None, True, ecc_granularity=4, block_init_core=0),
        MemoryRegionDef("LMU2_NORMAL", 0x10058000, 0x4000, "ram", None, True, ecc_granularity=4, block_init_core=0),
        MemoryRegionDef("LMU3_NORMAL", 0x1005C000, 0x4000, "ram", None, True, ecc_granularity=4, block_init_core=0),
        MemoryRegionDef("CPU0ATCM", 0x30000000, 0x10000, "ram", 0, False, ecc_granularity=8, block_init_core=0),
        MemoryRegionDef("CPU0BTCM", 0x30100000, 0x30000, "ram", 0, False, ecc_granularity=8, block_init_core=0),
        MemoryRegionDef("CPU0CTCM", 0x30200000, 0x10000, "ram", 0, False, ecc_granularity=8, block_init_core=0),
        MemoryRegionDef("CPU1ATCM", 0x30400000, 0x10000, "ram", 1, False, ecc_granularity=8, block_init_core=1),
        MemoryRegionDef("CPU1BTCM", 0x30500000, 0x30000, "ram", 1, False, ecc_granularity=8, block_init_core=1),
        MemoryRegionDef("CPU1CTCM", 0x30600000, 0x10000, "ram", 1, False, ecc_granularity=8, block_init_core=1),
        MemoryRegionDef("GMU_DEVICE", 0x82000000, 0x40000, "ram", None, False, ecc_granularity=4, block_init_core=None),
    ]


def _tha6206_config():
    cfg = MemoryMapConfig(chip="THA6206_LFBGA292")
    cfg.load_regions = [LoadRegion("ROM_CODE", "CPUXPFLASH0", 0x300000)]
    cfg.regions = [
        ExecRegion("EX_CODE", "PFLASH0", "CPUXPFLASH0", "code", 1, required=True),
        ExecRegion("EX_CONST_DATA", "PFLASH0", "CPUXPFLASH0", "const", 2, required=True),
        ExecRegion("INT_VECTOR_TABLE", "ATCM", "CPUXATCM", "code", 1, size=0x2080, required=True),
        ExecRegion("CODE_CLONE", "ATCM", "CPUXATCM", "code", 2, size=0x7000, required=True),
        ExecRegion("GLOBAL_UNCACHED_BSS", "LMU1", "LMU1_NORMAL", "bss", 1, required=True),
        ExecRegion("UNDEFINE_RAM_DATA", "GMU", "GMU_NORMAL", "data", 1, required=True),
        ExecRegion("UNCLEAR_RAM_BSS", "GMU", "GMU_NORMAL", "noinit", 2, required=True),
        ExecRegion("PRIVATE_DATA_CORE0", "CPU0BTCM", "CPU0BTCM", "data", 1, required=True),
        ExecRegion("PRIVATE_BSS_CORE0", "CPU0BTCM", "CPU0BTCM", "bss", 2, required=True),
        ExecRegion("PRIVATE_NO_INIT_CORE0", "CPU0BTCM", "CPU0BTCM", "noinit", 3, required=True),
        ExecRegion("PRIVATE_BSS_CORE1", "CPU1BTCM", "CPU1BTCM", "bss", 1, required=True),
        ExecRegion("STACK_C0", "CPU0BTCM", "CPU0BTCM", "stack", 10, align=8, size=0x400, required=True),
        ExecRegion("STACK_C1", "CPU1BTCM", "CPU1BTCM", "stack", 10, align=8, size=0x400, required=True),
        ExecRegion("OS_EXCVEC_CORE0_CODE", "CPU0ATCM", "CPU0ATCM", "code", 1, size=0x400, required=True),
        ExecRegion("OS_EXCVEC_CORE1_CODE", "CPU1ATCM", "CPU1ATCM", "code", 1, size=0x400, required=True),
    ]
    return cfg


def test_vlinkgen_structure_tables_determinism_and_own_header():
    windows = _tha6206_chip_windows()
    # Mark CPUXATCM as block-initialized (via per-core ATCMs) by setting ecc_granularity=4 or block_init_core=0
    # Here CPUXATCM is local alias of ATCM which is block-initialized on every core.
    windows[0] = MemoryRegionDef("CPUXATCM", 0x0, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=0)
    cfg = _tha6206_config()
    plan = pl.build_plan(cfg, [], windows, [])

    res1 = build_init_tables(plan, cfg, windows, cores=[0, 1])
    res2 = build_init_tables(plan, cfg, windows, cores=[0, 1])
    assert res1.refusals == []
    assert res1.files == res2.files

    by_name = {f.file_name: f.text for f in res1.files}
    assert set(by_name) == {"vLinkGen_Cfg.h", "vLinkGen_Lcfg.h", "vLinkGen_Lcfg.c", "vLinkGen_ads.steer"}

    cfg_h = by_name["vLinkGen_Cfg.h"]
    lcfg_h = by_name["vLinkGen_Lcfg.h"]
    lcfg_c = by_name["vLinkGen_Lcfg.c"]

    # Tool's own file header (no Vector copyright / licence text)
    for txt in (cfg_h, lcfg_h, lcfg_c):
        assert "Vector Informatik" not in txt
        assert "CBD2401366" not in txt

    # Exact vLinkGen 2.19 macros & includes
    assert '# include "vBrsCfg.h"' in cfg_h
    assert f"# define VLINKGEN_CFG_MAJOR_VERSION                   {VLINKGEN_MAJOR_VERSION}u" in cfg_h
    assert f"# define VLINKGEN_CFG_MINOR_VERSION                   {VLINKGEN_MINOR_VERSION}u" in cfg_h
    for macro in (
        "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS",
        "VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_ONE_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_TWO_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_THREE_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS",
        "VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS",
    ):
        assert macro in cfg_h

    # Exact types & all 16 tables + sets in vLinkGen_Lcfg.h/.c
    for type_name in ("vLinkGen_MemArea", "vLinkGen_MemAreaSet", "vLinkGen_RamMemArea", "vLinkGen_RamMemAreaSet"):
        assert f"}} {type_name};" in lcfg_h
    assert "const vLinkGen_MemAreaSet vLinkGen_ZeroInit_Early_BlocksSet =" in lcfg_c
    assert "const vLinkGen_RamMemAreaSet vLinkGen_Init_One_GroupsSet =" in lcfg_c
    # Empty One_Blocks / HardReset_Blocks have count 1u and single {0u,0u,0u,0u} entry
    assert "# define VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS        1u" in cfg_h
    assert "# define VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS 1u" in cfg_h


def test_entry_kinds_owners_local_alias_clone_stage_override_and_ads_symbols():
    windows = _tha6206_chip_windows()
    windows[0] = MemoryRegionDef("CPUXATCM", 0x0, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=0)
    cfg = _tha6206_config()
    # Override PRIVATE_BSS_CORE1 stage to HARD_RESET_ONLY
    cfg.set_init_stage("PRIVATE_BSS_CORE1", "HARD_RESET_ONLY")
    plan = pl.build_plan(cfg, [], windows, [])

    res = build_init_tables(plan, cfg, windows, cores=[0, 1])
    assert res.refusals == []

    # 1. Shared bss -> stage One ZeroInit, owned by startup core 0
    one_zero = [(e.region_name, e.core, e.alignment) for e in res.zero_groups["ONE"]]
    assert ("GLOBAL_UNCACHED_BSS", 0, 4) in one_zero
    # 2. Data region gets BOTH Copy (Base..ZI$$Base, Load Base..Limit) and ZeroInit (ZI$$Base..ZI$$Limit)
    priv_copy = [e for e in res.init_groups["ONE"] if e.region_name == "PRIVATE_DATA_CORE0"]
    assert len(priv_copy) == 1
    assert (priv_copy[0].start_sym, priv_copy[0].end_sym, priv_copy[0].rom_start_sym, priv_copy[0].rom_end_sym) == (
        "Image$$PRIVATE_DATA_CORE0$$Base",
        "Image$$PRIVATE_DATA_CORE0$$ZI$$Base",
        "Load$$PRIVATE_DATA_CORE0$$Base",
        "Load$$PRIVATE_DATA_CORE0$$Limit",
    )
    priv_zi = [e for e in res.zero_groups["ONE"] if e.region_name == "PRIVATE_DATA_CORE0"]
    assert len(priv_zi) == 1
    assert (priv_zi[0].start_sym, priv_zi[0].end_sym) == (
        "Image$$PRIVATE_DATA_CORE0$$ZI$$Base",
        "Image$$PRIVATE_DATA_CORE0$$ZI$$Limit",
    )
    # 3. Core-local alias CODE_CLONE gets 2 Init entries: core 0 and core 1
    clone_entries = [(e.region_name, e.core) for e in res.init_groups["ONE"] if e.region_name == "CODE_CLONE"]
    assert clone_entries == [("CODE_CLONE", 0), ("CODE_CLONE", 1)]
    # 4. Stage override HARD_RESET_ONLY -> in HardReset ZeroInit table, NOT in One
    assert ("PRIVATE_BSS_CORE1", 1) in [(e.region_name, e.core) for e in res.zero_groups["HARD_RESET"]]
    assert all(e.region_name != "PRIVATE_BSS_CORE1" for e in res.zero_groups["ONE"])
    # 5. Noinit, stack, and Flash-in-place code/const do NOT appear in Init or ZeroInit tables
    all_names = {e.region_name for grp in res.zero_groups.values() for e in grp} | {
        e.region_name for grp in res.init_groups.values() for e in grp
    }
    for excluded in ("EX_CODE", "EX_CONST_DATA", "UNCLEAR_RAM_BSS", "PRIVATE_NO_INIT_CORE0", "STACK_C0", "STACK_C1"):
        assert excluded not in all_names
    # 6. Early blocks cover block-initialized TCMs (alignment 8) and LMU1..3 (core 0, alignment 4), NOT GMU
    early_blocks = {(b.window_name, b.core, b.alignment) for b in res.early_blocks}
    assert ("CPU0BTCM", 0, 8) in early_blocks
    assert ("CPU1BTCM", 1, 8) in early_blocks
    assert ("LMU1_NORMAL", 0, 4) in early_blocks
    assert ("LMU2_NORMAL", 0, 4) in early_blocks
    assert ("LMU3_NORMAL", 0, 4) in early_blocks
    assert all(b.window_name != "GMU_NORMAL" for b in res.early_blocks)
    # 7. Group entry on block-initialized ECC-8 TCM gets alignment 4 (never scatter align 64)
    assert ("PRIVATE_BSS_CORE0", 0, 4) in one_zero
    # 8. Deterministic alphabetical sorting by region name
    init_one_names = [e.region_name for e in res.init_groups["ONE"]]
    assert init_one_names == sorted(init_one_names)


def test_refusals_for_omitted_region_bad_alignment_unsafe_ecc8_stack_and_vector():
    windows = _tha6206_chip_windows()
    # Case 1: Unsafe 8-byte group on non-block-initialized ECC-8 window (CPUXATCM has block_init_core=None)
    cfg1 = _tha6206_config()
    plan1 = pl.build_plan(cfg1, [], windows, [])
    res1 = build_init_tables(plan1, cfg1, windows, cores=[0, 1])
    assert any("CODE_CLONE" in r and "CPUXATCM" in r for r in res1.refusals)

    # Fix CPUXATCM block_init_core for subsequent refusal tests
    windows[0] = MemoryRegionDef("CPUXATCM", 0x0, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=0)

    # Case 2: Data region left out via init_stage=NONE -> refused naming region
    cfg2 = _tha6206_config()
    cfg2.set_init_stage("UNDEFINE_RAM_DATA", "NONE")
    res2 = build_init_tables(pl.build_plan(cfg2, [], windows, []), cfg2, windows, cores=[0, 1])
    assert any("UNDEFINE_RAM_DATA" in r for r in res2.refusals)

    # Case 3: Invalid alignment override (16) -> refused naming region
    cfg3 = _tha6206_config()
    cfg3.region("PRIVATE_BSS_CORE0").init_alignment = 16
    res3 = build_init_tables(pl.build_plan(cfg3, [], windows, []), cfg3, windows, cores=[0, 1])
    assert any("PRIVATE_BSS_CORE0" in r and "16" in r for r in res3.refusals)

    # Case 4: STACK_C0 smaller than 6 mode stacks + margin -> refused naming STACK_C0
    cfg4 = _tha6206_config()
    cfg4.region("STACK_C0").size = 0x200
    res4 = build_init_tables(pl.build_plan(cfg4, [], windows, []), cfg4, windows, cores=[0, 1])
    assert any("STACK_C0" in r for r in res4.refusals)

    # Case 5: Missing STACK_C1 -> refused naming STACK_C1
    cfg5 = _tha6206_config()
    cfg5.regions = [r for r in cfg5.regions if r.name != "STACK_C1"]
    res5 = build_init_tables(pl.build_plan(cfg5, [], windows, []), cfg5, windows, cores=[0, 1])
    assert any("STACK_C1" in r for r in res5.refusals)

    # Case 6: Missing vector region -> refused naming region
    cfg6 = _tha6206_config()
    cfg6.regions = [r for r in cfg6.regions if r.name != "OS_EXCVEC_CORE1_CODE"]
    res6 = build_init_tables(pl.build_plan(cfg6, [], windows, []), cfg6, windows, cores=[0, 1])
    assert any("OS_EXCVEC_CORE1_CODE" in r for r in res6.refusals)


def test_shared_vector_region_steering_file_datacompressor_and_atomic_write(tmp_path: Path):
    windows = _tha6206_chip_windows()
    windows[0] = MemoryRegionDef("CPUXATCM", 0x0, 0x10000, "ram", LOCAL, False, ecc_granularity=8, block_init_core=0)
    cfg = _tha6206_config()
    # Both cores share INT_VECTOR_TABLE instead of OS_EXCVEC_CORE<n>_CODE
    cfg.regions = [r for r in cfg.regions if r.name not in ("OS_EXCVEC_CORE0_CODE", "OS_EXCVEC_CORE1_CODE")]
    set_vector_region(cfg, 0, "INT_VECTOR_TABLE")
    set_vector_region(cfg, 1, "INT_VECTOR_TABLE")

    gen = linkfile.prepare_generation(
        "ads", cfg, [], windows, [], include_init_tables=True, cores=[0, 1]
    )
    assert not gen.refused
    assert gen.file is not None
    # Scatter comment AND generation report both state --datacompressor=off
    assert "--datacompressor=off" in gen.file.text
    assert any("--datacompressor=off" in n for n in gen.notes)
    assert any("--datacompressor=off" in w for w in gen.warnings)

    comp_map = {f.file_name: f.text for f in gen.companion_files}
    steer = comp_map["vLinkGen_ads.steer"]
    assert "RESOLVE _STACK_C0_LIMIT AS Image$$STACK_C0$$ZI$$Limit" in steer
    assert "RESOLVE _STACK_C1_LIMIT AS Image$$STACK_C1$$ZI$$Limit" in steer
    assert "RESOLVE _OS_EXCVEC_CORE0_CODE_START AS Image$$INT_VECTOR_TABLE$$Base" in steer
    assert "RESOLVE _OS_EXCVEC_CORE1_CODE_START AS Image$$INT_VECTOR_TABLE$$Base" in steer

    previews = linkfile.write_generation_files(tmp_path, gen)
    written_names = {p.path.name for p in previews}
    assert written_names == {"scatter.scat", "vLinkGen_Cfg.h", "vLinkGen_Lcfg.h", "vLinkGen_Lcfg.c", "vLinkGen_ads.steer"}
    for p in previews:
        assert p.path.is_file()



def test_boot_core_and_named_stack_override_with_no_mode_stacks():
    windows = _tha6206_chip_windows()
    windows[0] = replace(windows[0], block_init_core=0)
    cfg = _tha6206_config()
    cfg.options.update(startup_core=1, mode_stack_count=0, startup_stack_regions={"1": "BOOT_RAM"})
    cfg.region("STACK_C1").name = "BOOT_RAM"
    cfg.set_size("BOOT_RAM", 0x100)
    cfg.set_owner_core("UNDEFINE_RAM_DATA", 0)
    plan = pl.build_plan(cfg, [], windows, [])
    result = build_init_tables(plan, cfg, windows)
    assert not result.refused, result.refusals
    assert ("_STACK_C1_LIMIT", "Image$$BOOT_RAM$$ZI$$Limit") in result.symbol_mappings
    owners = {(entry.region_name, entry.core) for entry in result.zero_groups["ONE"]}
    assert ("GLOBAL_UNCACHED_BSS", 1) in owners
    assert ("PRIVATE_BSS_CORE0", 0) in owners
    assert ("UNDEFINE_RAM_DATA", 0) in owners
    overridden = build_init_tables(plan, cfg, windows, startup_core=0)
    assert any(e.region_name == "GLOBAL_UNCACHED_BSS" and e.core == 0 for e in overridden.zero_groups["ONE"])
    cfg.options["mode_stack_count"] = 1
    assert any("BOOT_RAM" in r for r in build_init_tables(plan, cfg, windows).refusals)


@pytest.mark.parametrize("options", [
    {"startup_core": 2}, {"mode_stack_count": -1}, {"startup_stack_regions": {"1": "NO_STACK"}},
])
def test_invalid_startup_options_block_generation(options):
    cfg = _tha6206_config()
    cfg.options.update(options)
    windows = _tha6206_chip_windows()
    windows[0] = replace(windows[0], block_init_core=0)
    gen = linkfile.prepare_generation("ads", cfg, [], windows,
                                      include_init_tables=True, cores=[0, 1])
    assert gen.refused and not gen.companion_files and gen.file is None


def test_stack_alias_only_redirects_steered_labels():
    from autosar_configurator.core.memmap.symbols import merge, scan_needs, startup_needs

    cfg = _tha6206_config()
    cfg.options["startup_stack_regions"] = {"1": "BOOT_RAM"}
    needs = merge(scan_needs("extern int _STACK_C1_LIMIT;\nextern int Image$$STACK_C1$$Base;", "test.c"))
    redirected = startup_needs(needs, cfg)
    assert [(n.region, n.uses) for n in redirected] == [("BOOT_RAM", ["stack"]), ("STACK_C1", ["base"])]
    assert [n.region for n in needs] == ["STACK_C1"]


def test_distinct_physical_stacks_and_logical_vectors():
    windows = _tha6206_chip_windows()
    windows[0] = replace(windows[0], block_init_core=0)
    cfg = _tha6206_config()
    plan = pl.build_plan(cfg, [], windows)
    res = build_init_tables(plan, cfg, windows, cores=[0, 1], physical_to_logical={0: 3, 1: 2})
    assert not res.refused, res.refusals
    labels = dict(res.symbol_mappings)
    assert labels["_STACK_C0_LIMIT"] == "Image$$STACK_C0$$ZI$$Limit"
    assert labels["_OS_EXCVEC_CORE3_CODE_START"] == "Image$$OS_EXCVEC_CORE0_CODE$$Base"
    assert labels["_OS_EXCVEC_CORE2_CODE_START"] == "Image$$OS_EXCVEC_CORE1_CODE$$Base"
    assert build_init_tables(plan, cfg, windows, physical_to_logical={0: 1, 1: 1}).refused
    cfg.options["startup_stack_regions"] = {"1": "STACK_C0"}
    assert any("不能共用" in r for r in build_init_tables(plan, cfg, windows).refusals)


def test_reject_stale_init_owners_and_compiler_selection():
    from autosar_configurator.core.memmap.generators import UnsupportedCompiler

    windows = _tha6206_chip_windows()
    windows[0] = replace(windows[0], block_init_core=9)
    cfg = _tha6206_config()
    cfg.set_owner_core("GLOBAL_UNCACHED_BSS", 7)
    plan = pl.build_plan(cfg, [], windows)
    result = build_init_tables(plan, cfg, windows, cores=[0, 1])
    assert result.refused and not result.files
    assert any("CPUXATCM" in msg and "9" in msg for msg in result.refusals)
    assert any("GLOBAL_UNCACHED_BSS" in msg and "7" in msg for msg in result.refusals)
    cfg.options["compiler"] = "iar"
    with pytest.raises(UnsupportedCompiler, match="iar"):
        linkfile.prepare_generation("ads", cfg, [], windows)
