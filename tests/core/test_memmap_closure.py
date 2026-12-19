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
