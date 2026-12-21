"""Tests for memory map static/post-link closure improvements."""
from autosar_configurator.core.hardware.memory_regions import LOCAL, MemoryRegionDef
from autosar_configurator.core.memmap.check import (
    CACHE,
    CORE,
    FLASH,
    MAP,
    run_check,
)
from autosar_configurator.core.memmap.config import ExecRegion, MemoryMapConfig
from autosar_configurator.core.memmap.plan import build_plan, check_plan
from autosar_configurator.core.memmap.map_check import (
    ORPHAN,
    OUTSIDE_WINDOW,
    OVERFLOW,
    OVERLAP,
    PLACEMENT_MISMATCH,
    MapSection,
    parse_map,
    verify_map,
)
from autosar_configurator.core.memmap.scatter import parse_scatter
from autosar_configurator.core.memmap.symbols import (
    ADS,
    check_region_contract,
    merge,
    region_change_impacts,
    scan_needs,
)


# --- scatter.py: estimate vs exact address & forward ref -----------------------

def test_scatter_marks_image_limit_and_length_as_estimates():
    text = """
#define RAM 0x10000000
LR RAM 0x1000 {
    A RAM 0x100 { *(.a) }
    B AlignExpr(ImageLimit(A), 64) 0x100 { *(.b) }
    C AlignExpr(RAM + ImageLength(A), 64) 0x100 { *(.c) }
    D RAM+0x400 0x100 { *(.d) }
}
"""
    sc = parse_scatter(text, "test.scat")
    assert sc.region("A").address == 0x10000000
    assert sc.region("A").address_is_estimate is False
    assert sc.region("A").exact_address == 0x10000000

    assert sc.region("B").address == 0x10000100
    assert sc.region("B").address_is_estimate is True
    assert sc.region("B").exact_address is None

    assert sc.region("C").address == 0x10000100
    assert sc.region("C").address_is_estimate is True
    assert sc.region("C").exact_address is None

    assert sc.region("D").address == 0x10000400
    assert sc.region("D").address_is_estimate is False
    assert sc.region("D").exact_address == 0x10000400


def test_scatter_resolves_forward_image_base_reference():
    text = """
#define RAM 0x10000000
LR RAM 0x1000 {
    B ImageBase(A) 0x100 { *(.b) }
    A RAM+0x200 0x100 { *(.a) }
}
"""
    sc = parse_scatter(text, "fwd.scat")
    assert sc.region("B").address == 0x10000200
    assert sc.region("B").address_is_estimate is False


# --- check.py: ambiguous wildcard & estimate downgrade -------------------------

def test_check_marks_ambiguous_wildcard_hardware_findings_possible(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_VAR_NO_CACHEABLE_CORE0\n'
        'MEMMAP_START_BSS(".can_nc_core0")\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_VAR_NO_CACHEABLE_CORE0\n'
        '#include "Can_MemMap.h"\n'
        'int x;\n'
        '#define CAN_STOP_SEC_VAR_NO_CACHEABLE_CORE0\n'
        '#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "test.scat"
    scat.write_text(
        '#define RAM_C 0x10000000\n'
        '#define RAM_NC 0x20000000\n'
        'LR RAM_C 0x20000 {\n'
        '  R1 RAM_C 0x1000 { *(+BSS) }\n'
        '  R2 RAM_NC 0x1000 { *(+BSS) }\n'
        '}\n',
        encoding="utf-8",
    )
    regions = [
        MemoryRegionDef("GMU_C", 0x10000000, 0x10000, "ram", 1, True),
        MemoryRegionDef("GMU_NC", 0x20000000, 0x10000, "ram", LOCAL, False),
    ]
    res = run_check([src], [hdr], scat, regions, base=tmp_path)
    core_findings = [f for f in res.findings if f.category == CORE]
    cache_findings = [f for f in res.findings if f.category == CACHE]
    assert core_findings and all(f.possible for f in core_findings)
    assert cache_findings and all(f.possible for f in cache_findings)
    assert all("通配候选不止一处" in f.note for f in core_findings)


def test_check_notes_max_size_estimated_region_address(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_VAR_CORE0\n'
        'MEMMAP_START_DATA(".can_data_core0")\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_VAR_CORE0\n'
        '#include "Can_MemMap.h"\n'
        'int x = 1;\n'
        '#define CAN_STOP_SEC_VAR_CORE0\n'
        '#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "est.scat"
    scat.write_text(
        '#define FLASH 0x08000000\n'
        'LR FLASH 0x20000 {\n'
        '  A FLASH 0x1000 { *(.a) }\n'
        '  B AlignExpr(ImageLimit(A), 64) 0x1000 { *(.can_data_core0) }\n'
        '}\n',
        encoding="utf-8",
    )
    regions = [MemoryRegionDef("PFLASH0", 0x08000000, 0x20000, "flash", None, True)]
    res = run_check([src], [hdr], scat, regions, base=tmp_path)
    flash_findings = [f for f in res.findings if f.category == FLASH]
    assert flash_findings and all(f.possible for f in flash_findings)
    assert any("max_size 估算" in note for note in res.notes)


# --- symbols.py: contract & rename/delete impact checks ------------------------

def test_symbol_contract_and_change_impacts():
    code = (
        "extern uint32 Image$$OS_DATA_CORE0$$Base;\n"
        "extern uint32 Image$$OS_DATA_CORE0_LIMIT$$Base;\n"
        "STARTUP_GETBSSDATAINFO(PRIVATE_BSS_CORE0, info);\n"
    )
    needs = merge(scan_needs(code, "startup.c"))

    issues = check_region_contract(needs, {"OS_DATA_CORE0"}, compiler=ADS)
    assert {(i.region, i.kind) for i in issues} == {
        ("OS_DATA_CORE0", "missing_limit"),
        ("PRIVATE_BSS_CORE0", "missing"),
    }

    ok = check_region_contract(
        needs,
        {"OS_DATA_CORE0", "OS_DATA_CORE0_LIMIT", "PRIVATE_BSS_CORE0", "PRIVATE_BSS_CORE0_LIMIT"},
        compiler=ADS,
    )
    assert ok == []

    impacts = region_change_impacts("OS_DATA_CORE0", needs, new_name="OS_DATA_C0", compiler=ADS)
    assert len(impacts) == 1
    assert impacts[0].kind == "rename"
    assert "Image$$OS_DATA_CORE0$$Base" in impacts[0].symbols

    deletes = region_change_impacts("PRIVATE_BSS_CORE0", needs, new_name=None, compiler=ADS)
    assert len(deletes) == 1 and deletes[0].kind == "delete"

    assert region_change_impacts("OS_DATA_CORE0", needs, new_name="OS_DATA_CORE0", compiler=ADS) == []


# --- map_check.py: post-link .map parsing & verification -----------------------

ADS_MAP = """\
Load Region FLASH_IMAGE (Exec base: 0x08000000, Load base: 0x08000000, Size: 0x00002000, Max: 0x00010000, ABSOLUTE)

  Execution Region EX_CODE (Exec base: 0x08000000, Load base: 0x08000000, Size: 0x00000200, Max: 0x00000100, ABSOLUTE)

    Exec Addr    Size         Type   Attr      Idx    E Section Name        Object

    0x08000000   0x00000100   Code   RO          1    .text               main.o
    0x08000100   0x00000100   Code   RO          2    .can_text           can.o

  Execution Region OVERLAP_R (Exec base: 0x08000180, Load base: 0x08000180, Size: 0x00000100, Max: 0x00001000, ABSOLUTE)

    0x08000180   0x00000100   Data   RW          3    .data               foo.o

  Execution Region OOB_RAM (Exec base: 0x3010FF00, Load base: 0x08000300, Size: 0x00000200, Max: 0x00001000, ABSOLUTE)

    0x3010FF00   0x00000200   Zero   RW          4    .bss                bar.o
"""


def test_parse_and_verify_ads_map():
    report = parse_map(ADS_MAP, "app.map")
    assert report.format == "ads"
    assert len(report.load_regions) == 1
    assert len(report.regions) == 3
    assert len(report.sections) == 4

    report.sections.append(MapSection(".orphan", 0x90000000, 0x10, region="UNKNOWN"))

    chips = [
        MemoryRegionDef("PFLASH0", 0x08000000, 0x10000, "flash", None, True),
        MemoryRegionDef("CPU0BTCM", 0x30100000, 0x10000, "ram", 0, False),
    ]
    verify_map(report, chip_regions=chips, expected_placements={".can_text": "OTHER_CODE"})

    cats = {f.category for f in report.findings}
    assert OVERFLOW in cats
    assert OVERLAP in cats
    assert OUTSIDE_WINDOW in cats
    assert ORPHAN in cats
    assert PLACEMENT_MISMATCH in cats

    ex_usage = next(u for u in report.usages if u.name == "EX_CODE")
    assert ex_usage.used == 0x200 and ex_usage.max_size == 0x100 and ex_usage.ratio == 2.0


def test_parse_ghs_map_summary():
    ghs = """\
Image Summary
  08000000+00001200  .text
  10000000+00000400  .bss
Global Symbols
  main 08000000
"""
    report = parse_map(ghs, "app_ghs.map")
    assert report.format == "ghs"
    assert [(r.name, r.exec_addr, r.size) for r in report.regions] == [
        (".text", 0x08000000, 0x1200),
        (".bss", 0x10000000, 0x400),
    ]


def test_check_plan_strict_contracts_refuses_missing_symbol_contract():
    code = "STARTUP_GETBSSDATAINFO(PRIVATE_BSS_CORE0, info);\n"
    needs = merge(scan_needs(code, "startup.c"))
    chip = [MemoryRegionDef("PFLASH0", 0x08000000, 0x10000, "flash", None, True)]
    cfg = MemoryMapConfig(
        chip="TEST",
        regions=[ExecRegion("EX_CODE", "PFLASH0", "PFLASH0", "code", 1)],
    )
    plan = build_plan(cfg, [], chip, needs=needs)

    refusals_warn, warnings_warn = check_plan(plan, needs=needs, compiler_key=ADS, strict_contracts=False)
    assert refusals_warn == []
    assert any("PRIVATE_BSS_CORE0" in w for w in warnings_warn)
    assert not any("代码引用了区域 PRIVATE_BSS_CORE0" in w for w in warnings_warn)

    refusals_strict, _ = check_plan(plan, needs=needs, compiler_key=ADS, strict_contracts=True)
    assert any("PRIVATE_BSS_CORE0" in r for r in refusals_strict)


def test_run_check_attaches_map_file_findings(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_CODE\nMEMMAP_START_TEXT(".can_text")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_CODE\n#include "Can_MemMap.h"\nvoid f(void){}\n'
        '#define CAN_STOP_SEC_CODE\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "test.scat"
    scat.write_text(
        '#define FLASH 0x08000000\nLR FLASH 0x10000 {\n  OTHER_CODE FLASH 0x1000 { *(.can_text) }\n}\n',
        encoding="utf-8",
    )
    map_path = tmp_path / "app.map"
    map_path.write_text(ADS_MAP, encoding="utf-8")
    chips = [
        MemoryRegionDef("PFLASH0", 0x08000000, 0x10000, "flash", None, True),
        MemoryRegionDef("CPU0BTCM", 0x30100000, 0x10000, "ram", 0, False),
    ]
    res = run_check([src], [hdr], scat, chips, base=tmp_path, map_file=map_path)
    assert res.map_report is not None
    map_findings = res.by_category(MAP)
    assert any("溢出" in f.text for f in map_findings)
    assert any(".can_text" in f.text and "OTHER_CODE" in f.text for f in map_findings)
    assert any("已结合编译后 .map 验证" in n for n in res.notes)


def test_include_relative_path_selects_matching_duplicate_header(tmp_path):
    c0 = tmp_path / "Core0"
    c1 = tmp_path / "Core1"
    src = tmp_path / "src"
    for d in (c0, c1, src):
        d.mkdir()
    (c0 / "Os_MemMap.h").write_text(
        '#if defined OS_START_SEC_VAR\nMEMMAP_START_BSS(".os_bss_core0")\n#endif\n',
        encoding="utf-8",
    )
    (c1 / "Os_MemMap.h").write_text(
        '#if defined OS_START_SEC_VAR\nMEMMAP_START_BSS(".os_bss_core1")\n#endif\n',
        encoding="utf-8",
    )
    (src / "app.c").write_text(
        '#define OS_START_SEC_VAR\n#include "Core1/Os_MemMap.h"\nint v;\n'
        '#define OS_STOP_SEC_VAR\n#include "Core1/Os_MemMap.h"\n',
        encoding="utf-8",
    )
    res = run_check([src], [c0, c1], base=tmp_path)
    assert [r.output for r in res.rows] == [".os_bss_core1"]
    assert any("同名 MemMap 头文件 os_memmap.h" in n for n in res.notes)


def test_parse_elf32_extracts_vma_lma_and_verifies(tmp_path):
    import struct
    from autosar_configurator.core.memmap.map_check import load_map

    shstrtab = b"\x00.shstrtab\x00.data\x00.bss\x00"
    # Layout: 52-byte ELF header + 1*32-byte PH + shstrtab + 4*40-byte SH
    ph_off = 52
    str_off = ph_off + 32
    sh_off = str_off + len(shstrtab)
    ehdr = bytearray(52)
    ehdr[0:4] = b"\x7fELF"
    ehdr[4] = 1  # ELFCLASS32
    ehdr[5] = 1  # ELFDATA2LSB
    ehdr[6] = 1
    struct.pack_into("<II", ehdr, 28, ph_off, sh_off)
    struct.pack_into("<HHHHH", ehdr, 42, 32, 1, 40, 4, 1)

    # PT_LOAD: VMA=0x10000000, LMA=0x08001000, filesz=0x100, memsz=0x300
    ph = struct.pack("<IIIIIIII", 1, 0, 0x10000000, 0x08001000, 0x100, 0x300, 6, 4)

    # SH entries: null, .shstrtab, .data (ALLOC, PROGBITS), .bss (ALLOC, NOBITS)
    sh0 = struct.pack("<IIIIIIIIII", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    sh1 = struct.pack("<IIIIIIIIII", 1, 3, 0, 0, str_off, len(shstrtab), 0, 0, 1, 0)
    sh2 = struct.pack("<IIIIIIIIII", 11, 1, 0x2 | 0x1, 0x10000000, 0, 0x100, 0, 0, 4, 0)
    sh3 = struct.pack("<IIIIIIIIII", 17, 8, 0x2 | 0x1, 0x10000100, 0, 0x200, 0, 0, 4, 0)

    elf_path = tmp_path / "fw.elf"
    elf_path.write_bytes(bytes(ehdr) + ph + shstrtab + sh0 + sh1 + sh2 + sh3)

    report = load_map(elf_path)
    assert report.format == "elf"
    data_r = report.region(".data")
    bss_r = report.region(".bss")
    assert data_r is not None and data_r.exec_addr == 0x10000000 and data_r.load_addr == 0x08001000 and data_r.size == 0x100
    assert bss_r is not None and bss_r.exec_addr == 0x10000100 and bss_r.load_addr == 0x08001100 and bss_r.size == 0x200
    assert bss_r.sections[0].kind == "Zero"

    chips = [MemoryRegionDef("GMU", 0x10000000, 0x1000, "ram", None, True)]
    verify_map(report, chip_regions=chips)
    assert report.findings == []


def test_defines_filters_inactive_branches_in_source_and_header(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "App_MemMap.h").write_text(
        '#if defined(CHIP_A)\n'
        '  #if defined APP_START_SEC_VAR\n'
        '  MEMMAP_START_BSS(".app_chip_a")\n'
        '  #endif\n'
        '#elif defined(CHIP_B)\n'
        '  #if defined APP_START_SEC_VAR\n'
        '  MEMMAP_START_BSS(".app_chip_b")\n'
        '  #endif\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "App.c").write_text(
        '#if defined(CHIP_A)\n'
        '#define APP_START_SEC_VAR\n'
        '#include "App_MemMap.h"\n'
        'int a;\n'
        '#define APP_STOP_SEC_VAR\n'
        '#include "App_MemMap.h"\n'
        '#elif defined(CHIP_B)\n'
        '#define APP_START_SEC_OTHER\n'
        '#include "App_MemMap.h"\n'
        'int b;\n'
        '#define APP_STOP_SEC_OTHER\n'
        '#include "App_MemMap.h"\n'
        '#endif\n',
        encoding="utf-8",
    )
    res = run_check([src], [hdr], base=tmp_path, defines={"CHIP_A": "1"})
    assert [r.output for r in res.rows] == [".app_chip_a"]
    assert res.by_category("unmapped") == []


def test_section_attributes_overrides_naming_convention(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Vendor_MemMap.h").write_text(
        '#if defined VENDOR_START_SEC_CUSTOM\n'
        'MEMMAP_START_BSS(".vendor_custom")\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "Vendor.c").write_text(
        '#define VENDOR_START_SEC_CUSTOM\n'
        '#include "Vendor_MemMap.h"\n'
        'int v;\n'
        '#define VENDOR_STOP_SEC_CUSTOM\n'
        '#include "Vendor_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "v.scat"
    scat.write_text(
        '#define RAM_C 0x10000000\n'
        'LR RAM_C 0x10000 { R RAM_C 0x1000 { *(.vendor_custom) } }\n',
        encoding="utf-8",
    )
    chips = [MemoryRegionDef("GMU_SHARED", 0x10000000, 0x10000, "ram", 1, True)]
    res = run_check(
        [src], [hdr], scat, chips, base=tmp_path,
        section_attributes={".vendor_custom": {"core": 0, "cacheable": False, "module": "ThirdParty"}},
    )
    assert res.rows[0].modules == ("ThirdParty",)
    assert res.rows[0].core == 0
    assert res.rows[0].non_cacheable is True
    assert res.by_category(CORE)
    assert res.by_category(CACHE)


def test_check_project_reads_map_defines_and_section_attributes(tmp_path):
    from types import SimpleNamespace
    from autosar_configurator.core.memmap.check import check_project
    from autosar_configurator.core.memmap.config import config_path, save_config

    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "App_MemMap.h").write_text(
        '#if defined(CHIP_A)\n'
        '  #if defined APP_START_SEC_CUSTOM\n'
        '  MEMMAP_START_BSS(".custom_a")\n'
        '  #endif\n'
        '#elif defined(CHIP_B)\n'
        '  #if defined APP_START_SEC_CUSTOM\n'
        '  MEMMAP_START_BSS(".custom_b")\n'
        '  #endif\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "App.c").write_text(
        '#define APP_START_SEC_CUSTOM\n#include "App_MemMap.h"\nint a;\n'
        '#define APP_STOP_SEC_CUSTOM\n#include "App_MemMap.h"\n',
        encoding="utf-8",
    )
    map_path = tmp_path / "app.map"
    map_path.write_text(ADS_MAP, encoding="utf-8")
    cfg = MemoryMapConfig(
        chip="TEST",
        options={
            "map_file": str(map_path),
            "defines": {"CHIP_A": "1"},
            "section_attributes": {".custom_a": {"module": "CustomMod", "core": 0, "cacheable": False}},
        },
    )
    cfg_file = config_path(tmp_path)
    cfg_file.parent.mkdir(parents=True, exist_ok=True)
    save_config(cfg, cfg_file)

    project = SimpleNamespace(
        path=tmp_path / "proj.dpa",
        memmap_source_dirs=[str(src)],
        memmap_header_dirs=[str(hdr)],
        memmap_linker_file=None,
    )
    res = check_project(project)
    assert [r.output for r in res.rows] == [".custom_a"]
    assert res.rows[0].modules == ("CustomMod",)
    assert res.rows[0].core == 0
    assert res.rows[0].non_cacheable is True
    assert res.map_report is not None
    assert res.by_category(MAP)


def test_section_metadata_validation_flags_conflicts_and_inferred_rows(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_CORE0_NOCACHE\n'
        'MEMMAP_START_BSS(".can_core0_nocache")\n'
        '#elif defined CAN_START_SEC_OTHER\n'
        'MEMMAP_START_BSS(".can_other")\n'
        '#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_CORE0_NOCACHE\n#include "Can_MemMap.h"\nint a;\n'
        '#define CAN_STOP_SEC_CORE0_NOCACHE\n#include "Can_MemMap.h"\n'
        '#define CAN_START_SEC_OTHER\n#include "Can_MemMap.h"\nint b;\n'
        '#define CAN_STOP_SEC_OTHER\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    res = run_check(
        [src], [hdr], base=tmp_path,
        section_attributes={".can_core0_nocache": {"core": 1, "cacheable": True}},
    )
    by_out = {r.output: r for r in res.rows}
    assert by_out[".can_core0_nocache"].attrs_source == "explicit"
    assert by_out[".can_other"].attrs_source == "inferred"
    assert any("core=1" in f.text and "core=0" in f.text for f in res.by_category(CORE))
    assert any("冲突" in f.text for f in res.by_category(CACHE))
    assert any(".can_other" in n and "按命名约定推导" in n for n in res.notes)


def test_strict_section_attributes_forbids_naming_fallback(tmp_path):
    from autosar_configurator.core.memmap.check import ERROR, USAGE

    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_OTHER\nMEMMAP_START_BSS(".can_other")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_OTHER\n#include "Can_MemMap.h"\nint b;\n'
        '#define CAN_STOP_SEC_OTHER\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    res = run_check([src], [hdr], base=tmp_path, strict_section_attributes=True)
    usage = res.by_category(USAGE)
    assert len(usage) == 1
    assert usage[0].severity == ERROR
    assert ".can_other" in usage[0].text
    assert "禁止按命名约定推导" in usage[0].text

    res_ok = run_check(
        [src], [hdr], base=tmp_path,
        section_attributes={".can_other": {"module": "Can", "core": 0, "cacheable": True}},
        strict_section_attributes=True,
    )
    assert res_ok.by_category(USAGE) == []


def test_mixed_selector_exact_match_beats_wildcard():
    from autosar_configurator.core.memmap.scatter import placements

    text = """
#define RAM 0x10000000
LR RAM 0x10000 {
    R1 RAM 0x1000 { *(.can_data, .os_*) }
    R2 RAM+0x2000 0x1000 { *(.can_*) }
}
"""
    sc = parse_scatter(text, "mix.scat")
    found = placements(sc, ".can_data", "DATA")
    assert [p.region.name for p in found] == ["R1"]
    assert found[0].match_kind == "exact"


def test_ambiguous_attributes_keeps_possible_when_candidate_unknown_and_dedups(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_CORE0\nMEMMAP_START_BSS(".can_core0")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_CORE0\n#include "Can_MemMap.h"\nint x;\n'
        '#define CAN_STOP_SEC_CORE0\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "amb.scat"
    scat.write_text(
        '#define RAM_BAD 0x10000000\n'
        'LR RAM_BAD 0x10000 {\n'
        '  R1 RAM_BAD 0x1000 { .ANY(+BSS)\n .ANY(+ZI) }\n'
        '  R_UNK UNKNOWN_SYM 0x1000 { .ANY(+BSS) }\n'
        '}\n',
        encoding="utf-8",
    )
    chips = [MemoryRegionDef("GMU_C1", 0x10000000, 0x10000, "ram", 1, True)]
    res = run_check([src], [hdr], scat, chips, base=tmp_path)
    core_f = res.by_category(CORE)
    assert len(core_f) == 1
    assert core_f[0].possible is True
    assert "候选：R1）" in core_f[0].text


def test_resolve_map_ambiguities_preserves_metadata_conflict(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_CORE0\nMEMMAP_START_BSS(".can_core0")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_CORE0\n#include "Can_MemMap.h"\nint x;\n'
        '#define CAN_STOP_SEC_CORE0\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "m.scat"
    scat.write_text(
        '#define RAM0 0x10000000\n#define RAM1 0x20000000\n'
        'LR RAM0 0x10000 {\n'
        '  R0 RAM0 0x1000 { .ANY(+BSS) }\n'
        '  R1 RAM1 0x1000 { .ANY(+BSS) }\n'
        '}\n',
        encoding="utf-8",
    )
    map_path = tmp_path / "app.map"
    map_path.write_text(
        'Load Region LR (Exec base: 0x10000000, Load base: 0x10000000, Size: 0x100, Max: 0x1000, ABSOLUTE)\n'
        '  Execution Region R1 (Exec base: 0x20000000, Load base: 0x20000000, Size: 0x10, Max: 0x1000, ABSOLUTE)\n'
        '    0x20000000   0x00000010   Zero   RW          1    .can_core0   can.o\n',
        encoding="utf-8",
    )
    chips = [
        MemoryRegionDef("GMU0", 0x10000000, 0x10000, "ram", 0, False),
        MemoryRegionDef("GMU1", 0x20000000, 0x10000, "ram", 1, False),
    ]
    res = run_check(
        [src], [hdr], scat, chips, base=tmp_path, map_file=map_path,
        section_attributes={".can_core0": {"core": 1}},
    )
    # Metadata conflict (explicit core=1 vs name core=0) must survive .map ambiguity resolution
    assert any("冲突" in f.text for f in res.by_category(CORE))
    assert res.rows[0].placement.source == "map"
    assert res.rows[0].placement.region == "R1"
    assert res.rows[0].placement.ambiguous is False
    from autosar_configurator.core.memmap.layout import placement_text
    assert "来源：.map" in placement_text(res.rows[0], res)


def test_corrupt_elf_does_not_crash_run_check(tmp_path):
    src = tmp_path / "src"
    src.mkdir()
    bad_elf = tmp_path / "broken.elf"
    bad_elf.write_bytes(b"\x7fELF\x01\x01truncated")
    res = run_check([src], (), base=tmp_path, map_file=bad_elf)
    assert res.map_report is None
    assert any("无法读取或解析" in n and "broken.elf" in n for n in res.notes)


def test_elf_section_names_not_treated_as_execution_regions(tmp_path):
    import struct
    from autosar_configurator.core.memmap.map_check import load_map

    shstrtab = b"\x00.shstrtab\x00.can_core0\x00"
    ph_off = 52
    str_off = ph_off + 32
    sh_off = str_off + len(shstrtab)
    ehdr = bytearray(52)
    ehdr[0:4] = b"\x7fELF"
    ehdr[4], ehdr[5], ehdr[6] = 1, 1, 1
    struct.pack_into("<II", ehdr, 28, ph_off, sh_off)
    struct.pack_into("<HHHHH", ehdr, 42, 32, 1, 40, 3, 1)
    ph = struct.pack("<IIIIIIII", 1, 0, 0x10000000, 0x10000000, 0x0, 0x100, 6, 4)
    sh0 = struct.pack("<IIIIIIIIII", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    sh1 = struct.pack("<IIIIIIIIII", 1, 3, 0, 0, str_off, len(shstrtab), 0, 0, 1, 0)
    sh2 = struct.pack("<IIIIIIIIII", 11, 8, 0x3, 0x10000000, 0, 0x20, 0, 0, 4, 0)
    elf_path = tmp_path / "app.elf"
    elf_path.write_bytes(bytes(ehdr) + ph + shstrtab + sh0 + sh1 + sh2)

    report = load_map(elf_path)
    assert report.sections[0].region == ""
    chips = [MemoryRegionDef("GMU0", 0x10000000, 0x10000, "ram", 0, False)]
    verify_map(report, chip_regions=chips, expected_placements={".can_core0": "R0"})
    assert report.findings == []


def test_import_makefile_extracts_dirs_order_and_defines(tmp_path):
    from autosar_configurator.core.memmap.build_import import import_build_file

    inc_a = tmp_path / "inc_a"
    inc_b = tmp_path / "inc_b"
    src_a = tmp_path / "src" / "can"
    for d in (inc_a, inc_b, src_a):
        d.mkdir(parents=True)
    (inc_a / "Os_MemMap.h").write_text("", encoding="utf-8")
    (inc_b / "Can_MemMap.h").write_text("", encoding="utf-8")
    (src_a / "Can.c").write_text("int x;\n", encoding="utf-8")

    (tmp_path / "vars.mk").write_text(
        "CHIP ?= THA6206\n"
        "PLATFORM_DEFINES = -DBRS_PLATFORM_ARM -D$(CHIP)\n"
        "INCLUDE_DIRS := inc_b inc_a\n"
        "APP_SRCS := src/can/Can.c\n",
        encoding="utf-8",
    )
    mk = tmp_path / "Makefile"
    mk.write_text("include vars.mk\n", encoding="utf-8")

    res = import_build_file(mk)
    assert res.header_dirs == [inc_b.resolve(), inc_a.resolve()]
    assert res.source_dirs == [src_a.resolve()]
    assert res.defines == {"BRS_PLATFORM_ARM": "1", "THA6206": "1"}


def test_import_compile_commands_extracts_dirs_and_defines(tmp_path):
    import json
    from autosar_configurator.core.memmap.build_import import import_build_file

    inc = tmp_path / "hdr"
    src = tmp_path / "src"
    inc.mkdir()
    src.mkdir()
    (inc / "Can_MemMap.h").write_text("", encoding="utf-8")
    cfile = src / "Can.c"
    cfile.write_text("int x;\n", encoding="utf-8")

    db = tmp_path / "compile_commands.json"
    db.write_text(json.dumps([{
        "directory": str(tmp_path),
        "file": str(cfile),
        "arguments": ["clang", "-I" + str(inc), "-DFOO=2", "-DBAR", "-c", str(cfile)],
    }]), encoding="utf-8")

    res = import_build_file(db)
    assert res.header_dirs == [inc.resolve()]
    assert res.source_dirs == [src.resolve()]
    assert res.defines == {"FOO": "2", "BAR": "1"}


def test_parse_header_two_pass_resolves_generic_start_sec_target():
    from autosar_configurator.core.memmap.headers import parse_header

    text = """\
#if defined(MYMOD_START_SEC_CONST_8BIT)
# undef MYMOD_START_SEC_CONST_8BIT
# define START_SEC_CONST_8BIT
#endif

#if defined(START_SEC_CONST_8BIT)
# pragma clang section rodata = ".MY_CUSTOM_CONST"
#endif
"""
    mappings, repeated = parse_header(text, "MemMap.h")
    assert repeated == []
    assert [(m.name, m.kind, m.output) for m in mappings] == [
        ("MYMOD_START_SEC_CONST_8BIT", "RODATA", ".MY_CUSTOM_CONST")
    ]


def test_quickfix_missing_include_and_gen_guard(tmp_path):
    from autosar_configurator.core.memmap.check import USAGE, Finding
    from autosar_configurator.core.memmap.quickfix import apply_quickfix, build_quickfix

    src = tmp_path / "integration" / "cdd" / "E2E"
    src.mkdir(parents=True)
    f = src / "Cdd_E2E_Cfg.c"
    f.write_text("#define CDD_E2E_START_SEC_CONST_8BIT\nconst int x = 1;\n", encoding="utf-8")

    finding = Finding(USAGE, "integration/cdd/E2E/Cdd_E2E_Cfg.c", 1,
                      "CDD_E2E_START_SEC_CONST_8BIT 之后没有 #include MemMap 头")
    # Missing header must be refused instead of inserting a broken include
    assert build_quickfix(finding, base=tmp_path) is None

    (src / "Cdd_E2E_MemMap.h").write_text("", encoding="utf-8")
    fix = build_quickfix(finding, base=tmp_path)
    assert fix is not None
    assert '+#include "Cdd_E2E_MemMap.h"' in fix.preview_diff
    apply_quickfix(fix)
    assert '#include "Cdd_E2E_MemMap.h"' in f.read_text(encoding="utf-8")

    # Never auto-edit files under gen/ or build/GenData or generated/
    for bad in ("gen/E2E", "build/GenData", "generated/src"):
        gdir = tmp_path / bad
        gdir.mkdir(parents=True)
        gf = gdir / "E2E.c"
        gf.write_text("#define E2E_START_SEC_CODE\n", encoding="utf-8")
        (gdir / "E2E_MemMap.h").write_text("", encoding="utf-8")
        gfinding = Finding(USAGE, f"{bad}/E2E.c", 1, "E2E_START_SEC_CODE 之后没有 #include MemMap 头")
        assert build_quickfix(gfinding, base=tmp_path) is None


def test_quickfix_duplicate_and_unmapped_handwritten_header(tmp_path):
    from autosar_configurator.core.memmap.check import DUPLICATE, UNMAPPED, Finding
    from autosar_configurator.core.memmap.quickfix import build_quickfix

    hdr_dir = tmp_path / "integration" / "include"
    hdr_dir.mkdir(parents=True)
    hdr = hdr_dir / "Custom_MemMap.h"
    hdr.write_text(
        "#if defined(CUSTOM_START_SEC_CODE)\n"
        '# pragma clang section text = ".text"\n'
        "#elif defined(CUSTOM_START_SEC_CODE)\n"
        '# pragma clang section text = ".text"\n'
        "#endif\n",
        encoding="utf-8",
    )
    dup = Finding(DUPLICATE, "integration/include/Custom_MemMap.h", 3,
                  "CUSTOM_START_SEC_CODE 重复映射到 .text")
    dfix = build_quickfix(dup, base=tmp_path)
    assert dfix is not None and dfix.new_text.count("CUSTOM_START_SEC_CODE") == 1

    # Plain macro in unique same-prefix chain with clang dialect works
    unm = Finding(UNMAPPED, "integration/include/Custom.c", 1,
                  "CUSTOM_START_SEC_VAR_INIT_8 在 Custom_MemMap.h 中没有映射")
    ufix = build_quickfix(unm, base=tmp_path)
    assert ufix is not None
    assert "CUSTOM_START_SEC_VAR_INIT_8" in ufix.new_text
    assert 'pragma clang section data = ".data"' in ufix.new_text

    # Sensitive macro (CORE / NOCACHE / STACK) must be refused
    sens = Finding(UNMAPPED, "integration/include/Custom.c", 1,
                   "CUSTOM_START_SEC_VAR_CLEARED_CORE0_NOCACHE 在 Custom_MemMap.h 中没有映射")
    assert build_quickfix(sens, base=tmp_path) is None


def test_quickfix_refuses_outer_guard_else_and_ifdef_duplicate(tmp_path):
    from autosar_configurator.core.memmap.check import DUPLICATE, UNMAPPED, USAGE, Finding
    from autosar_configurator.core.memmap.quickfix import apply_quickfix, build_quickfix
    import pytest

    hdr_dir = tmp_path / "integration" / "include"
    hdr_dir.mkdir(parents=True)

    # Outer guard #ifndef MEMMAP_ERROR with #else must never receive #elif
    guard_hdr = hdr_dir / "Guard_MemMap.h"
    guard_hdr.write_text(
        "#ifndef MEMMAP_ERROR\n"
        "# define MEMMAP_ERROR\n"
        "#else\n"
        '# include "Other.h"\n'
        "#endif\n",
        encoding="utf-8",
    )
    unm = Finding(UNMAPPED, "integration/include/a.c", 1,
                  "MOD_START_SEC_CODE 在 Guard_MemMap.h 中没有映射")
    assert build_quickfix(unm, base=tmp_path) is None

    # Different module's chain must never receive another module's macro
    other_hdr = hdr_dir / "Mod_MemMap.h"
    other_hdr.write_text(
        "#if defined(OTHER_START_SEC_CODE)\n"
        '# pragma clang section text = ".text"\n'
        "#endif\n",
        encoding="utf-8",
    )
    assert build_quickfix(Finding(UNMAPPED, "integration/include/a.c", 1,
                                  "MOD_START_SEC_CODE 在 Mod_MemMap.h 中没有映射"), base=tmp_path) is None

    # Opening #ifdef branch or mismatched macro name must not be deleted
    dup_hdr = hdr_dir / "Dup_MemMap.h"
    dup_hdr.write_text(
        "#ifdef MOD_START_SEC_CODE\n"
        '# pragma clang section text = ".text"\n'
        "#elif defined(OTHER_START_SEC_CODE)\n"
        '# pragma clang section text = ".text"\n'
        "#endif\n",
        encoding="utf-8",
    )
    assert build_quickfix(Finding(DUPLICATE, "integration/include/Dup_MemMap.h", 1,
                                  "MOD_START_SEC_CODE 重复映射到 .text"), base=tmp_path) is None
    assert build_quickfix(Finding(DUPLICATE, "integration/include/Dup_MemMap.h", 3,
                                  "MOD_START_SEC_CODE 重复映射到 .text"), base=tmp_path) is None

    # Unterminated #elif chain must not truncate to EOF
    trunc_hdr = hdr_dir / "Trunc_MemMap.h"
    trunc_hdr.write_text(
        "#if defined(MOD_START_SEC_CODE)\n"
        "#elif defined(MOD_START_SEC_CODE)\n"
        "int keep_me;\n",
        encoding="utf-8",
    )
    assert build_quickfix(Finding(DUPLICATE, "integration/include/Trunc_MemMap.h", 2,
                                  "MOD_START_SEC_CODE 重复映射到 .text"), base=tmp_path) is None

    # Never reuse an unrelated module's #include (e.g. Pwm_MemMap.h for GTM_START_SEC_*)
    multi = hdr_dir / "gtm_pwm_hal.c"
    multi.write_text(
        "#define PWM_START_SEC_CODE\n"
        '#include "Pwm_MemMap.h"\n'
        "#define GTM_START_SEC_CODE\n",
        encoding="utf-8",
    )
    (hdr_dir / "Pwm_MemMap.h").write_text("", encoding="utf-8")
    assert build_quickfix(Finding(USAGE, "integration/include/gtm_pwm_hal.c", 3,
                                  "GTM_START_SEC_CODE 之后没有 #include MemMap 头"), base=tmp_path) is None

    # Non-UTF-8 file must be refused without corrupting bytes
    bad_utf8 = hdr_dir / "Bad.c"
    bad_utf8.write_bytes(b"#define BAD_START_SEC_CODE\n/* \xff */\n")
    (hdr_dir / "Bad_MemMap.h").write_text("", encoding="utf-8")
    assert build_quickfix(Finding(USAGE, "integration/include/Bad.c", 1,
                                  "BAD_START_SEC_CODE 之后没有 #include MemMap 头"), base=tmp_path) is None

    # Stale preview hash must abort apply_quickfix()
    good = hdr_dir / "Good.c"
    good.write_text("#define GOOD_START_SEC_CODE\n", encoding="utf-8")
    (hdr_dir / "Good_MemMap.h").write_text("", encoding="utf-8")
    fix = build_quickfix(Finding(USAGE, "integration/include/Good.c", 1,
                                 "GOOD_START_SEC_CODE 之后没有 #include MemMap 头"), base=tmp_path)
    assert fix is not None
    good.write_text("#define GOOD_START_SEC_CODE\n/* edited */\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="已被修改"):
        apply_quickfix(fix)


def test_manifest_detects_template_drift_and_reports_owner(tmp_path):
    from autosar_configurator.core.memmap.manifest import (
        build_manifest,
        manifest_path,
        save_manifest,
        verify_manifest,
    )

    tpl_dir = tmp_path / "templates" / "MemMap"
    out_dir = tmp_path / "gen" / "MemMap" / "include"
    int_dir = tmp_path / "integration" / "bsw" / "Os"
    for d in (tpl_dir, out_dir, int_dir):
        d.mkdir(parents=True)
    tpl = tpl_dir / "MemMap_Header.m"
    tpl.write_text("v1\n", encoding="utf-8")
    gen_os = out_dir / "Os_MemMap.h"
    gen_os.write_text("", encoding="utf-8")
    int_os = int_dir / "Os_MemMap.h"
    int_os.write_text("", encoding="utf-8")

    m = build_manifest(
        tmp_path, tpl_dir, (), [gen_os],
        owners={"Os_MemMap.h": {"owner": "integration/bsw/Os", "role": "forwarder"}},
    )
    save_manifest(m, manifest_path(tmp_path))
    assert verify_manifest(tmp_path) == []

    # Mutate template -> drift detected by SHA-256
    tpl.write_text("v2\n", encoding="utf-8")
    issues = verify_manifest(tmp_path)
    assert any("MemMap_Header.m" in msg for msg in issues)

    res = run_check([int_dir], [out_dir], base=tmp_path)
    assert any("MemMap_Header.m" in n for n in res.notes)
    assert any("清单所有权：integration/bsw/Os（role=forwarder）" in n for n in res.notes)


def test_extract_cfg_defines_filters_inactive_branches_safely(tmp_path):
    from autosar_configurator.core.memmap.pp import eval_condition, extract_cfg_defines

    cfg_a = (
        "#ifndef OS_CFG_H\n"
        "#define OS_CFG_H\n"
        "#define OS_CFG_PRETASKHOOK (STD_OFF)\n"
        "#define FLS_CORE_ALLOCATION (0U)\n"
        "#define CONFLICT_VAL (1U)\n"
        "#if SOME_FLAG\n"
        "#define COND_ONLY (1U)\n"
        "#endif\n"
        "#endif\n"
    )
    cfg_b = "#define CONFLICT_VAL (2U)\n"
    extracted = extract_cfg_defines([cfg_a, cfg_b])
    assert extracted["OS_CFG_PRETASKHOOK"] == "0"
    assert extracted["FLS_CORE_ALLOCATION"] == "0"
    assert "CONFLICT_VAL" not in extracted
    assert "COND_ONLY" not in extracted

    # Value comparisons resolve via cfg_defines, while defined(X) stays undecided (None)
    assert eval_condition("if", "OS_CFG_PRETASKHOOK == STD_ON", None, cfg_defines=extracted) is False
    assert eval_condition("if", "(0U == FLS_CORE_ALLOCATION)", None, cfg_defines=extracted) is True
    assert eval_condition("if", "defined(__clang__)", None, cfg_defines=extracted) is None
    assert eval_condition("ifdef", "SOME_MACRO", None, cfg_defines=extracted) is None

    # End-to-end run_check picks up *_Cfg.h automatically with defines=None
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (src / "Mod_Cfg.h").write_text(cfg_a, encoding="utf-8")
    (hdr / "Mod_MemMap.h").write_text(
        '#if defined MOD_START_SEC_CODE\nMEMMAP_START_TEXT(".mod_code")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Mod.c").write_text(
        "#if OS_CFG_PRETASKHOOK == STD_ON\n"
        '#define MOD_START_SEC_UNUSED\n#include "Mod_MemMap.h"\n'
        '#define MOD_STOP_SEC_UNUSED\n#include "Mod_MemMap.h"\n'
        "#endif\n",
        encoding="utf-8",
    )
    res = run_check([src], [hdr], base=tmp_path)
    assert res.findings == []


def test_scatter_parses_non_dot_prefixed_section_names():
    from autosar_configurator.core.memmap.scatter import placements

    text = """
#define FLASH 0x08000000
LR FLASH 0x10000 {
    EX_CODE FLASH 0x8000 {
        *(VX1000_CODE_FAST)
        *(VX1000_CONST_UNSPECIFIED)
    }
}
"""
    sc = parse_scatter(text, "vx.scat")
    found_fast = placements(sc, "VX1000_CODE_FAST", "TEXT")
    found_const = placements(sc, "VX1000_CONST_UNSPECIFIED", "RODATA")
    assert [p.region.name for p in found_fast] == ["EX_CODE"] and found_fast[0].explicit is True
    assert [p.region.name for p in found_const] == ["EX_CODE"] and found_const[0].explicit is True


def test_ambiguous_candidates_are_preserved_and_map_resolves_them(tmp_path):
    src = tmp_path / "src"
    hdr = tmp_path / "hdr"
    src.mkdir()
    hdr.mkdir()
    (hdr / "Can_MemMap.h").write_text(
        '#if defined CAN_START_SEC_CODE\nMEMMAP_START_TEXT(".can_text")\n#endif\n',
        encoding="utf-8",
    )
    (src / "Can.c").write_text(
        '#define CAN_START_SEC_CODE\n#include "Can_MemMap.h"\nvoid f(void) {}\n'
        '#define CAN_STOP_SEC_CODE\n#include "Can_MemMap.h"\n',
        encoding="utf-8",
    )
    scat = tmp_path / "test.scat"
    scat.write_text(
        '#define RAM 0x30000000\n'
        'LR RAM 0x2000 { R1 RAM 0x1000 { .ANY(+RO-CODE) } R2 RAM 0x1000 { .ANY(+RO-CODE) } }\n',
        encoding="utf-8",
    )
    result = run_check([src], [hdr], scat, base=tmp_path, map_file=tmp_path / "app.map")
    row = result.rows[0]
    assert row.placement is not None
    assert row.placement.ambiguous is True
    assert row.placement.region == ""
    assert row.placement.candidates == ("R1", "R2")

    (tmp_path / "app.map").write_text(ADS_MAP, encoding="utf-8")
    result = run_check([src], [hdr], scat, base=tmp_path, map_file=tmp_path / "app.map")
    row = result.rows[0]
    assert row.placement is not None
    assert row.placement.ambiguous is False
    assert row.placement.region == "EX_CODE"
    assert row.placement.source == "map"
