"""Startup initialization tables (vLinkGen 2.19) derived from the linker Plan.

Produces ``vLinkGen_Cfg.h``, ``vLinkGen_Lcfg.h``, ``vLinkGen_Lcfg.c`` and, for ADS,
the armlink steering file ``vLinkGen_ads.steer`` mapping Vector BrsHw static labels
(``_STACK_C<n>_LIMIT``, ``_OS_EXCVEC_CORE<n>_CODE_START``) to armlink symbols.

All addresses and symbols come from the same :class:`plan.Plan` and
:mod:`memmap.symbols` table as the linker script, so init tables and scatter regions
cannot drift apart.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Set, Tuple

from ..hardware.memory_regions import LOCAL, VALID_ECC_GRANULARITIES, MemoryRegionDef
from .config import (
    BSS,
    CODE,
    CONST,
    DATA,
    GROUP_INIT_ALIGNMENTS,
    INIT_STAGE_EARLY,
    INIT_STAGE_HARD_RESET,
    INIT_STAGE_NONE,
    INIT_STAGE_ONE,
    INIT_STAGE_POWER_ON,
    INIT_STAGE_THREE,
    INIT_STAGE_TWO,
    INIT_STAGE_ZERO,
    NOINIT,
    RESERVED,
    STACK,
    MemoryMapConfig,
    canonical_init_stage,
    ConfigError,
    mode_stack_count,
    startup_core as configured_startup_core,
    startup_stack_regions,
    startup_stack_min_size,
    vector_region_for,
)
from .generators import ADS, GeneratedFile, compiler as compiler_entry
from .plan import FLASH, Plan, PlanRegion, stack_errors
from .symbols import (
    brs_excvec_label,
    brs_startup_stack_label,
    init_copy_symbols,
    init_zero_symbols,
    region_base_symbol,
    stack_limit_symbol,
)

VLINKGEN_MAJOR_VERSION = 2
VLINKGEN_MINOR_VERSION = 19

GENERATE_INIT_TABLES_OPTION = "generate_init_tables"
ADS_STEERING_FILE_NAME = "vLinkGen_ads.steer"
ADS_DATACOMPRESSOR_NOTE = (
    "ADS 链接必须启用 --datacompressor=off（启动过程不经过 __scatterload，"
    "由 vLinkGen 初始化表直接从 ROM 复制 RW/RAM 代码），并传入符号映射文件 "
    f"--edit={ADS_STEERING_FILE_NAME}"
)

ZERO_GROUP_STAGES: Tuple[Tuple[str, str, str, str], ...] = (
    (INIT_STAGE_EARLY, "Early", "EARLY", "stage Early"),
    (INIT_STAGE_ZERO, "Zero", "ZERO", "stage Zero"),
    (INIT_STAGE_ONE, "One", "ONE", "stage One"),
    (INIT_STAGE_TWO, "Two", "TWO", "stage Two"),
    (INIT_STAGE_THREE, "Three", "THREE", "stage Three"),
    (INIT_STAGE_HARD_RESET, "HardReset", "HARD_RESET", "stage HardReset"),
    (INIT_STAGE_POWER_ON, "PowerOn", "POWER_ON", "stage PowerOn"),
)

INIT_GROUP_STAGES: Tuple[Tuple[str, str, str, str], ...] = (
    (INIT_STAGE_ZERO, "Zero", "ZERO", "stage Zero"),
    (INIT_STAGE_ONE, "One", "ONE", "stage One"),
    (INIT_STAGE_TWO, "Two", "TWO", "stage Two"),
    (INIT_STAGE_THREE, "Three", "THREE", "stage Three"),
    (INIT_STAGE_HARD_RESET, "HardReset", "HARD_RESET", "stage HardReset"),
    (INIT_STAGE_POWER_ON, "PowerOn", "POWER_ON", "stage PowerOn"),
)

_VALID_INIT_GROUP_STAGE_KEYS = {k for k, *_ in INIT_GROUP_STAGES}
_VALID_ZERO_GROUP_STAGE_KEYS = {k for k, *_ in ZERO_GROUP_STAGES}

# Declaration order in vLinkGen_Lcfg.h matches the StartApplication 2.19 layout.
_LCFG_H_ZERO_TABLES: Tuple[Tuple[str, str], ...] = (
    ("vLinkGen_ZeroInit_Early_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS"),
    ("vLinkGen_ZeroInit_Early_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS"),
    ("vLinkGen_ZeroInit_HardReset_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS"),
    ("vLinkGen_ZeroInit_HardReset_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS"),
    ("vLinkGen_ZeroInit_One_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS"),
    ("vLinkGen_ZeroInit_One_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS"),
    ("vLinkGen_ZeroInit_PowerOn_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS"),
    ("vLinkGen_ZeroInit_Three_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS"),
    ("vLinkGen_ZeroInit_Two_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS"),
    ("vLinkGen_ZeroInit_Zero_Groups", "VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS"),
)

_LCFG_H_INIT_TABLES: Tuple[Tuple[str, str], ...] = (
    ("vLinkGen_Init_HardReset_Groups", "VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS"),
    ("vLinkGen_Init_One_Groups", "VLINKGEN_CFG_NUM_INIT_ONE_GROUPS"),
    ("vLinkGen_Init_PowerOn_Groups", "VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS"),
    ("vLinkGen_Init_Three_Groups", "VLINKGEN_CFG_NUM_INIT_THREE_GROUPS"),
    ("vLinkGen_Init_Two_Groups", "VLINKGEN_CFG_NUM_INIT_TWO_GROUPS"),
    ("vLinkGen_Init_Zero_Groups", "VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS"),
)


@dataclass(frozen=True)
class BlockInitEntry:
    """One Early block zero-init entry covering a full ECC RAM chip window."""
    window_name: str
    start: int
    end: int
    core: int
    alignment: int


@dataclass(frozen=True)
class ZeroInitEntry:
    """One vLinkGen_MemArea entry zeroing a BSS region or the ZI part of a DATA region."""
    region_name: str
    start_sym: str
    end_sym: str
    core: int
    alignment: int


@dataclass(frozen=True)
class CopyInitEntry:
    """One vLinkGen_RamMemArea entry copying ROM load content to RAM/TCM execution memory."""
    region_name: str
    start_sym: str
    end_sym: str
    rom_start_sym: str
    rom_end_sym: str
    core: int
    alignment: int


@dataclass
class InitTableResult:
    """Derived init-table plan, validation refusals/warnings, and rendered companion files."""
    compiler: str
    cores: Tuple[int, ...]
    early_blocks: List[BlockInitEntry] = field(default_factory=list)
    zero_groups: Dict[str, List[ZeroInitEntry]] = field(default_factory=dict)
    init_groups: Dict[str, List[CopyInitEntry]] = field(default_factory=dict)
    symbol_mappings: List[Tuple[str, str]] = field(default_factory=list)
    refusals: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    files: List[GeneratedFile] = field(default_factory=list)

    @property
    def refused(self) -> bool:
        return bool(self.refusals)


def _resolve_cores(
    plan: Plan,
    chip_regions: Sequence[MemoryRegionDef],
    cores: Optional[Sequence[int]],
    startup_core: int,
) -> Tuple[int, ...]:
    if cores is not None:
        resolved = sorted({int(c) for c in cores})
        return tuple(resolved) if resolved else (startup_core,)
    found: Set[int] = {startup_core}
    for w in chip_regions:
        if isinstance(w.core, int):
            found.add(w.core)
    for r in plan.regions:
        if r.owner_core is not None:
            found.add(r.owner_core)
    return tuple(sorted(found))


def _region_needs_init(
    region: PlanRegion,
    window_by_name: Dict[str, MemoryRegionDef],
    load_window_by_name: Dict[str, Optional[MemoryRegionDef]],
) -> Tuple[bool, bool]:
    """Return ``(needs_copy, needs_zero)`` for ``region``."""
    if region.kind in (NOINIT, STACK, RESERVED):
        return False, False
    win = window_by_name.get(region.window)
    load_win = load_window_by_name.get(region.load_region)
    exec_in_ram = win is not None and win.type != FLASH
    loaded_from_flash = load_win is not None and load_win.type == FLASH
    diff_load_exec = exec_in_ram and (
        loaded_from_flash or (load_win is not None and load_win.name != region.window)
    )
    if region.kind == DATA:
        return True, True
    if region.kind == BSS:
        return False, True
    if region.kind in (CODE, CONST):
        return diff_load_exec, False
    return False, False


def _owners_for_region(
    region: PlanRegion,
    win: Optional[MemoryRegionDef],
    resolved_cores: Tuple[int, ...],
    startup_core: int,
) -> List[int]:
    if region.owner_core is not None:
        return [region.owner_core]
    if win is not None and win.core == LOCAL:
        return list(resolved_cores)
    if win is not None and isinstance(win.core, int):
        return [win.core]
    return [startup_core]


def _is_window_block_initialized(
    win: Optional[MemoryRegionDef],
    chip_regions: Sequence[MemoryRegionDef],
) -> bool:
    """Whether ``win`` (or another window of the same physical ``memory``) is block-initialized."""
    if win is None:
        return False
    if win.block_init_core is not None:
        return True
    if win.memory:
        return any(w.memory == win.memory and w.block_init_core is not None for w in chip_regions)
    return False


def _resolve_group_alignment(
    region: PlanRegion,
    win: Optional[MemoryRegionDef],
    chip_regions: Sequence[MemoryRegionDef],
    refusals: List[str],
) -> Optional[int]:
    """Validate and resolve the 0/4 alignment for a group entry (never scatter align)."""
    block_inited = _is_window_block_initialized(win, chip_regions)
    if win is not None and win.ecc_granularity == 8 and not block_inited:
        refusals.append(
            f"区域 {region.name} 位于 ECC 粒度为 8 字节且未整块清零的窗口 {win.name}，"
            f"拒绝生成分组初始化表项（8 字节循环可能越界写 4 字节）"
        )
        return None
    if region.init_alignment is not None:
        if region.init_alignment not in GROUP_INIT_ALIGNMENTS:
            refusals.append(
                f"区域 {region.name} 的初始化对齐 init_alignment={region.init_alignment} 非法"
                f"（分组表项只允许 0 或 4）"
            )
            return None
        return region.init_alignment
    if block_inited:
        return 4
    if win is not None and win.ecc_granularity is not None:
        if win.ecc_granularity not in GROUP_INIT_ALIGNMENTS:
            refusals.append(
                f"区域 {region.name} 所在窗口 {win.name} 的 ECC 粒度 {win.ecc_granularity} 无法用于分组初始化表项"
            )
            return None
        return win.ecc_granularity
    return 4


def _header_banner(filename: str, description: str) -> List[str]:
    return [
        "/**********************************************************************************************************************",
        f" *  FILE: {filename}",
        f" *  DESCRIPTION: {description}",
        " *  Generated by AUTOSAR Configurator Memory Map Tool. Do not edit by hand.",
        " *********************************************************************************************************************/",
        "",
    ]


def _render_vlinkgen_cfg_h(result: InitTableResult, *, brs_cfg_header: str = "vBrsCfg.h") -> str:
    counts = {
        "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS": len(result.early_blocks) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS": 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS": 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_GROUPS": len(result.zero_groups[INIT_STAGE_EARLY]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_ZERO_GROUPS": len(result.zero_groups[INIT_STAGE_ZERO]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_GROUPS": len(result.zero_groups[INIT_STAGE_ONE]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_TWO_GROUPS": len(result.zero_groups[INIT_STAGE_TWO]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_THREE_GROUPS": len(result.zero_groups[INIT_STAGE_THREE]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_GROUPS": len(result.zero_groups[INIT_STAGE_HARD_RESET]) + 1,
        "VLINKGEN_CFG_NUM_ZERO_INIT_POWER_ON_GROUPS": len(result.zero_groups[INIT_STAGE_POWER_ON]) + 1,
        "VLINKGEN_CFG_NUM_INIT_ZERO_GROUPS": len(result.init_groups[INIT_STAGE_ZERO]) + 1,
        "VLINKGEN_CFG_NUM_INIT_ONE_GROUPS": len(result.init_groups[INIT_STAGE_ONE]) + 1,
        "VLINKGEN_CFG_NUM_INIT_TWO_GROUPS": len(result.init_groups[INIT_STAGE_TWO]) + 1,
        "VLINKGEN_CFG_NUM_INIT_THREE_GROUPS": len(result.init_groups[INIT_STAGE_THREE]) + 1,
        "VLINKGEN_CFG_NUM_INIT_HARD_RESET_GROUPS": len(result.init_groups[INIT_STAGE_HARD_RESET]) + 1,
        "VLINKGEN_CFG_NUM_INIT_POWER_ON_GROUPS": len(result.init_groups[INIT_STAGE_POWER_ON]) + 1,
    }
    lines = _header_banner("vLinkGen_Cfg.h", "Startup initialization table configuration and entry counts")
    lines.extend([
        "#ifndef VLINKGEN_CFG_H",
        "# define VLINKGEN_CFG_H",
        "",
        "/**********************************************************************************************************************",
        " *  INCLUDES",
        " *********************************************************************************************************************/",
        "",
        f'# include "{brs_cfg_header}"',
        "",
        "/**********************************************************************************************************************",
        " *  GLOBAL CONSTANT MACROS",
        " *********************************************************************************************************************/",
        "",
        "/*! Configuration major version identification. */",
        f"# define VLINKGEN_CFG_MAJOR_VERSION                   {VLINKGEN_MAJOR_VERSION}u",
        "/*! Configuration minor version identification. */",
        f"# define VLINKGEN_CFG_MINOR_VERSION                   {VLINKGEN_MINOR_VERSION}u",
        "",
        "/* 64bit support is disabled (#define VLINKGEN_CFG_64BIT_MODE_ENABLED) */",
        "",
        "/* Number of entries for different initialization tables (including terminating empty entry) */",
    ])
    for macro, count in counts.items():
        lines.append(f"# define {macro.ljust(44)} {count}u")
    lines.extend([
        "",
        "#endif /* VLINKGEN_CFG_H */",
        "",
    ])
    return "\n".join(lines)


def _collect_extern_symbols(result: InitTableResult) -> List[str]:
    syms: Set[str] = set()
    for entries in result.zero_groups.values():
        for e in entries:
            syms.add(e.start_sym)
            syms.add(e.end_sym)
    for entries in result.init_groups.values():
        for e in entries:
            syms.add(e.start_sym)
            syms.add(e.end_sym)
            syms.add(e.rom_start_sym)
            syms.add(e.rom_end_sym)
    return sorted(syms)


def _render_vlinkgen_lcfg_h(result: InitTableResult) -> str:
    lines = _header_banner("vLinkGen_Lcfg.h", "Startup initialization table types and extern declarations")
    lines.extend([
        "#ifndef VLINKGEN_LCFG_H",
        "# define VLINKGEN_LCFG_H",
        "",
        "/**********************************************************************************************************************",
        " *  INCLUDES",
        " *********************************************************************************************************************/",
        "",
        '# include "Std_Types.h"',
        '# include "vLinkGen_Cfg.h"',
        "",
        "/**********************************************************************************************************************",
        " *  GLOBAL DATA TYPES AND STRUCTURES",
        " *********************************************************************************************************************/",
        "",
        "/*! Definition of a generic memory area to be initialized. */",
        "typedef struct",
        "{",
        "  /*! Start address of the memory area. */",
        "  uint32 Start;",
        "  /*! End address of the memory area. */",
        "  uint32 End;",
        "  /*! Core ID to perform the initialization. */",
        "  uint32 Core;",
        "  /*! ECC alignment of memory area in bytes. */",
        "  uint32 Alignment;",
        "} vLinkGen_MemArea;",
        "",
        "/*! Definition of a generic initialization set. */",
        "typedef struct",
        "{",
        "  /*! Number of memory areas in this set. */",
        "  uint32 Num;",
        "  /*! Table of generic memory areas. */",
        "  const vLinkGen_MemArea *Areas;",
        "} vLinkGen_MemAreaSet;",
        "",
        "/*! Definition of a RAM memory area to be initialized with concrete data from ROM. */",
        "typedef struct",
        "{",
        "  /*! Start address of the RAM memory area. */",
        "  uint32 Start;",
        "  /*! End address of the RAM memory area. */",
        "  uint32 End;",
        "  /*! Start address of the ROM memory area containing the init data. */",
        "  uint32 Romstart;",
        "  /*! End address of the ROM memory area containing the init data. */",
        "  uint32 Romend;",
        "  /*! Core ID to perform the initialization. */",
        "  uint32 Core;",
        "  /*! ECC alignment of memory area in bytes. */",
        "  uint32 Alignment;",
        "} vLinkGen_RamMemArea;",
        "",
        "/*! Definition of a ROM to RAM initialization set. */",
        "typedef struct",
        "{",
        "  /*! Number of memory areas in this set. */",
        "  uint32 Num;",
        "  /*! Table of ROM to RAM memory areas. */",
        "  const vLinkGen_RamMemArea *Areas;",
        "} vLinkGen_RamMemAreaSet;",
        "",
        "/**********************************************************************************************************************",
        " *  GLOBAL DATA PROTOTYPES",
        " *********************************************************************************************************************/",
        "",
        "/* Extern declarations of start/limit address labels. */",
    ])
    for sym in _collect_extern_symbols(result):
        lines.append(f"extern uint8 {sym}[];")
    lines.extend([
        "",
        "/* Extern declarations of initialization tables. */",
    ])
    for tbl, macro in _LCFG_H_ZERO_TABLES:
        lines.append(f"extern const vLinkGen_MemArea {tbl}[{macro}];")
    for tbl, macro in _LCFG_H_INIT_TABLES:
        lines.append(f"extern const vLinkGen_RamMemArea {tbl}[{macro}];")
    lines.extend([
        "",
        "/* Extern declarations of initialization structures. */",
    ])
    for tbl, _ in _LCFG_H_ZERO_TABLES:
        lines.append(f"extern const vLinkGen_MemAreaSet {tbl}Set;")
    for tbl, _ in _LCFG_H_INIT_TABLES:
        lines.append(f"extern const vLinkGen_RamMemAreaSet {tbl}Set;")
    lines.extend([
        "",
        "#endif /* VLINKGEN_LCFG_H */",
        "",
    ])
    return "\n".join(lines)


def _mem_area_terminator() -> List[str]:
    return [
        "  {",
        "    0u,",
        "    0u,",
        "    0u,",
        "    0u",
        "  }",
    ]


def _ram_mem_area_terminator() -> List[str]:
    return [
        "  {",
        "    0u,",
        "    0u,",
        "    0u,",
        "    0u,",
        "    0u,",
        "    0u",
        "  }",
    ]


def _render_block_table(comment: str, name: str, macro: str, entries: Sequence[BlockInitEntry]) -> List[str]:
    lines = [
        f"/* {comment} */",
        f"const vLinkGen_MemArea {name}[{macro}] =",
        "{",
    ]
    for e in entries:
        lines.extend([
            f"  {{ /*  {e.window_name}  */",
            f"     /*  .Start  */ 0x{e.start:08X}u,",
            f"     /*  .End  */ 0x{e.end:08X}u,",
            f"     /*  .Core  */ {e.core}u,",
            f"     /*  .Alignment  */ {e.alignment}u",
            "  },",
        ])
    lines.extend(_mem_area_terminator())
    lines.extend(["};", ""])
    return lines


def _render_zero_group_table(comment: str, name: str, macro: str, entries: Sequence[ZeroInitEntry]) -> List[str]:
    lines = [
        f"/* {comment} */",
        f"const vLinkGen_MemArea {name}[{macro}] =",
        "{",
    ]
    for e in entries:
        lines.extend([
            f"  {{ /*  {e.region_name}  */",
            f"     /*  .Start  */ (uint32){e.start_sym},",
            f"     /*  .End  */ (uint32){e.end_sym},",
            f"     /*  .Core  */ {e.core}u,",
            f"     /*  .Alignment  */ {e.alignment}u",
            "  },",
        ])
    lines.extend(_mem_area_terminator())
    lines.extend(["};", ""])
    return lines


def _render_copy_group_table(comment: str, name: str, macro: str, entries: Sequence[CopyInitEntry]) -> List[str]:
    lines = [
        f"/* {comment} */",
        f"const vLinkGen_RamMemArea {name}[{macro}] =",
        "{",
    ]
    for e in entries:
        lines.extend([
            f"  {{ /*  {e.region_name}  */",
            f"     /*  .Start  */ (uint32){e.start_sym},",
            f"     /*  .End  */ (uint32){e.end_sym},",
            f"     /*  .Romstart  */ (uint32){e.rom_start_sym},",
            f"     /*  .Romend  */ (uint32){e.rom_end_sym},",
            f"     /*  .Core  */ {e.core}u,",
            f"     /*  .Alignment  */ {e.alignment}u",
            "  },",
        ])
    lines.extend(_ram_mem_area_terminator())
    lines.extend(["};", ""])
    return lines


def _render_set(comment: str, set_type: str, tbl_name: str, macro: str) -> List[str]:
    return [
        f"/* {comment} */",
        f"const {set_type} {tbl_name}Set =",
        "{",
        f"  {macro},",
        f"  {tbl_name}",
        "};",
        "",
    ]


def _render_vlinkgen_lcfg_c(result: InitTableResult) -> str:
    lines = _header_banner("vLinkGen_Lcfg.c", "Startup memory zero-init and ROM-to-RAM copy tables")
    lines.extend([
        "#define VLINKGEN_LCFG_SOURCE",
        "",
        "/**********************************************************************************************************************",
        " *  INCLUDES",
        " *********************************************************************************************************************/",
        "",
        '#include "vLinkGen_Lcfg.h"',
        "",
        "/**********************************************************************************************************************",
        " *  GLOBAL DATA",
        " *********************************************************************************************************************/",
        "",
    ])
    # Block tables
    lines.extend(_render_block_table(
        "Memory region blocks to be initialized with zeros in stage Early",
        "vLinkGen_ZeroInit_Early_Blocks",
        "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS",
        result.early_blocks,
    ))
    lines.extend(_render_block_table(
        "Memory region blocks to be initialized with zeros in stage One",
        "vLinkGen_ZeroInit_One_Blocks",
        "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS",
        (),
    ))
    lines.extend(_render_block_table(
        "Memory region blocks to be initialized with zeros in stage HardReset",
        "vLinkGen_ZeroInit_HardReset_Blocks",
        "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS",
        (),
    ))
    # ZeroInit group tables
    for stage_key, camel, upper, desc in ZERO_GROUP_STAGES:
        lines.extend(_render_zero_group_table(
            f"Section groups to be initialized with zeros in {desc}",
            f"vLinkGen_ZeroInit_{camel}_Groups",
            f"VLINKGEN_CFG_NUM_ZERO_INIT_{upper}_GROUPS",
            result.zero_groups[stage_key],
        ))
    # Init (copy) group tables
    for stage_key, camel, upper, desc in INIT_GROUP_STAGES:
        lines.extend(_render_copy_group_table(
            f"Section groups to be initialized with concrete data in {desc}",
            f"vLinkGen_Init_{camel}_Groups",
            f"VLINKGEN_CFG_NUM_INIT_{upper}_GROUPS",
            result.init_groups[stage_key],
        ))
    # Set structures
    lines.extend(_render_set(
        "Memory region blocks to be initialized with zeros in stage Early",
        "vLinkGen_MemAreaSet", "vLinkGen_ZeroInit_Early_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_EARLY_BLOCKS",
    ))
    lines.extend(_render_set(
        "Memory region blocks to be initialized with zeros in stage One",
        "vLinkGen_MemAreaSet", "vLinkGen_ZeroInit_One_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS",
    ))
    lines.extend(_render_set(
        "Memory region blocks to be initialized with zeros in stage HardReset",
        "vLinkGen_MemAreaSet", "vLinkGen_ZeroInit_HardReset_Blocks", "VLINKGEN_CFG_NUM_ZERO_INIT_HARD_RESET_BLOCKS",
    ))
    for stage_key, camel, upper, desc in ZERO_GROUP_STAGES:
        lines.extend(_render_set(
            f"Section groups to be initialized with zeros in {desc}",
            "vLinkGen_MemAreaSet",
            f"vLinkGen_ZeroInit_{camel}_Groups",
            f"VLINKGEN_CFG_NUM_ZERO_INIT_{upper}_GROUPS",
        ))
    for stage_key, camel, upper, desc in INIT_GROUP_STAGES:
        lines.extend(_render_set(
            f"Section groups to be initialized with concrete data in {desc}",
            "vLinkGen_RamMemAreaSet",
            f"vLinkGen_Init_{camel}_Groups",
            f"VLINKGEN_CFG_NUM_INIT_{upper}_GROUPS",
        ))
    return "\n".join(lines)


def _render_ads_steering(mappings: Sequence[Tuple[str, str]]) -> str:
    lines = [
        "# ADS armlink steering file generated by AUTOSAR Configurator Memory Map Tool.",
        "# Pass --edit=vLinkGen_ads.steer and --datacompressor=off to armlink.",
        "",
    ]
    for label, target_sym in mappings:
        lines.append(f"RESOLVE {label} AS {target_sym}")
    lines.append("")
    return "\n".join(lines)


def build_init_tables(
    plan: Plan,
    config: MemoryMapConfig,
    chip_regions: Sequence[MemoryRegionDef],
    compiler_key: str = ADS,
    *,
    cores: Optional[Sequence[int]] = None,
    startup_core: Optional[int] = None,
    physical_to_logical: Optional[Dict[int, int]] = None,
    brs_cfg_header: str = "vBrsCfg.h",
    memory_mode_64bit: bool = False,
) -> InitTableResult:
    """Derive, validate, and render vLinkGen 2.19 init tables from ``plan``.

    Refusals are collected without writing any files; when ``result.refused`` is True,
    ``result.files`` is empty.
    """
    entry = compiler_entry(compiler_key)
    compiler_key = entry.key
    if not entry.supports_init_tables:
        return InitTableResult(compiler_key, (), refusals=[f"{entry.label} 尚未支持生成 vLinkGen 初始化表"])
    if not isinstance(brs_cfg_header, str) or not brs_cfg_header.strip() or any(
        ch in brs_cfg_header for ch in '/\\"\n\r'
    ):
        return InitTableResult(
            compiler_key, (), refusals=[f"无效的 vBRS 头文件名称：{brs_cfg_header!r}"]
        )
    brs_header = brs_cfg_header.strip()
    if memory_mode_64bit:
        return InitTableResult(
            compiler_key,
            (),
            refusals=[
                "vLinkGenGeneral/vLinkGen64BitMemoryMode=true，但内置 vLinkGen 2.19 初始化表当前仅支持 32 位地址模式（uint32）"
            ],
        )
    errors = stack_errors(plan)
    # vLinkGen 2.19 uses uint32 for both the start and the exclusive end.
    used = {w.name for w in plan.windows}
    for win in chip_regions:
        if (win.name in used or win.block_init_core is not None) and (
                win.start < 0 or win.end > 0xFFFFFFFF):
            errors.append(f"窗口 {win.name} 的地址范围 [{win.start:#x}, {win.end:#x}) 超出 vLinkGen 的 uint32")
    for region in plan.regions:
        if region.address is not None and not 0 <= region.address <= 0xFFFFFFFF:
            errors.append(f"区域 {region.name} 的固定地址超出 vLinkGen 的 uint32")
    if errors:
        return InitTableResult(compiler_key, (), refusals=errors)
    try:
        if startup_core is None:
            startup_core = configured_startup_core(config)
        resolved_cores = _resolve_cores(plan, chip_regions, cores, startup_core)
        if startup_core not in resolved_cores or startup_core < 0:
            raise ConfigError(f"启动核 {startup_core} 不在有效核心列表 {resolved_cores} 中")
        min_stack = startup_stack_min_size(config)
        stack_names = startup_stack_regions(config, resolved_cores)
        if physical_to_logical is None:
            physical_to_logical = {cid: cid for cid in resolved_cores}
        if (set(physical_to_logical) != set(resolved_cores)
                or len(set(physical_to_logical.values())) != len(resolved_cores)
                or any(cid < 0 for cid in physical_to_logical.values())):
            raise ConfigError("物理核与逻辑核必须一一对应")
    except ConfigError as exc:
        return InitTableResult(compiler_key, (), refusals=[str(exc)])
    zero_groups: Dict[str, List[ZeroInitEntry]] = {k: [] for k, *_ in ZERO_GROUP_STAGES}
    init_groups: Dict[str, List[CopyInitEntry]] = {k: [] for k, *_ in INIT_GROUP_STAGES}
    early_blocks: List[BlockInitEntry] = []
    symbol_mappings: List[Tuple[str, str]] = []
    refusals: List[str] = []
    warnings: List[str] = []

    chip_by_name: Dict[str, MemoryRegionDef] = {w.name: w for w in chip_regions}
    load_window_by_name: Dict[str, Optional[MemoryRegionDef]] = {
        lr.name: chip_by_name.get(lr.window) for lr in plan.load_regions
    }

    # 1. Early zero-init blocks from chip windows marked with block_init_core
    for win in sorted(chip_regions, key=lambda w: w.name):
        if win.block_init_core is None:
            continue
        if win.block_init_core not in resolved_cores:
            refusals.append(f"窗口 {win.name} 的块初始化核 {win.block_init_core} 不在有效核心列表 {resolved_cores} 中")
            continue
        if win.ecc_granularity not in VALID_ECC_GRANULARITIES:
            refusals.append(
                f"整块清零窗口 {win.name} 的 ECC 粒度 ecc_granularity={win.ecc_granularity!r} 非法（应为 0、4 或 8）"
            )
            continue
        early_blocks.append(BlockInitEntry(
            window_name=win.name,
            start=win.start,
            end=win.end,
            core=win.block_init_core,
            alignment=win.ecc_granularity,
        ))
    early_blocks.sort(key=lambda b: (b.window_name, b.core))

    # 2. Group init/zero-init entries + coverage & alignment checks
    for region in sorted(plan.regions, key=lambda r: r.name):
        needs_copy, needs_zero = _region_needs_init(region, chip_by_name, load_window_by_name)
        if not needs_copy and not needs_zero:
            continue

        stage = canonical_init_stage(region.init_stage)
        if stage == INIT_STAGE_NONE:
            refusals.append(
                f"区域 {region.name}（{region.kind}）需要启动初始化，但阶段覆盖为 NONE 导致无表项覆盖"
            )
            continue
        if needs_copy and stage not in _VALID_INIT_GROUP_STAGE_KEYS:
            refusals.append(
                f"区域 {region.name} 需要 ROM-to-RAM 复制，但不支持阶段 {stage}"
            )
            continue
        if needs_zero and stage not in _VALID_ZERO_GROUP_STAGE_KEYS:
            refusals.append(
                f"区域 {region.name} 需要清零初始化，但不支持阶段 {stage}"
            )
            continue

        win = chip_by_name.get(region.window)
        align = _resolve_group_alignment(region, win, chip_regions, refusals)
        if align is None:
            continue

        owners = _owners_for_region(region, win, resolved_cores, startup_core)
        if any(cid not in resolved_cores for cid in owners):
            refusals.append(f"区域 {region.name} 的初始化核 {owners} 不在有效核心列表 {resolved_cores} 中")
            continue
        emitted_any = False
        if needs_copy:
            start_s, end_s, rom_start_s, rom_end_s = init_copy_symbols(compiler_key, region.name)
            for cid in owners:
                init_groups[stage].append(CopyInitEntry(
                    region_name=region.name,
                    start_sym=start_s,
                    end_sym=end_s,
                    rom_start_sym=rom_start_s,
                    rom_end_sym=rom_end_s,
                    core=cid,
                    alignment=align,
                ))
                emitted_any = True
        if needs_zero:
            z_start, z_end = init_zero_symbols(compiler_key, region.name)
            for cid in owners:
                zero_groups[stage].append(ZeroInitEntry(
                    region_name=region.name,
                    start_sym=z_start,
                    end_sym=z_end,
                    core=cid,
                    alignment=align,
                ))
                emitted_any = True
        if not emitted_any:
            refusals.append(f"区域 {region.name}（{region.kind}）未能生成任何初始化表项")

    for stage_key in zero_groups:
        zero_groups[stage_key].sort(key=lambda e: (e.region_name, e.core))
    for stage_key in init_groups:
        init_groups[stage_key].sort(key=lambda e: (e.region_name, e.core))

    # 3. Per-core start-up stack (STACK_C<n>) & exception vector region checks
    for cid, stack_name in stack_names.items():
        stack_reg = plan.region(stack_name)
        if stack_reg is None:
            refusals.append(f"核心 {cid} 缺少启动栈区域 {stack_name}")
        elif stack_reg.kind != STACK:
            refusals.append(f"启动栈区域 {stack_name} 的种类应为 stack，实际为 {stack_reg.kind}")
        else:
            swin = chip_by_name.get(stack_reg.window)
            if swin is not None:
                if swin.type == FLASH:
                    refusals.append(f"启动栈区域 {stack_name} 不能放在 Flash 窗口 {swin.name}")
                elif isinstance(swin.core, int) and swin.core != cid:
                    refusals.append(
                        f"启动栈区域 {stack_name} 位于核心 {swin.core} 的窗口 {swin.name}，核心 {cid} 无法作为其所有者"
                    )
            if stack_reg.size < min_stack:
                refusals.append(
                    f"启动栈区域 {stack_name} 大小 0x{stack_reg.size:X} 小于 {mode_stack_count(config)} 个模式栈加余量的最小要求 0x{min_stack:X}"
                )
            else:
                symbol_mappings.append((brs_startup_stack_label(cid), stack_limit_symbol(compiler_key, stack_name)))

        vec_name = vector_region_for(config, cid)
        vec_reg = plan.region(vec_name)
        if vec_reg is None:
            refusals.append(f"核心 {cid} 指定的异常向量表区域 {vec_name} 不存在")
        else:
            symbol_mappings.append((brs_excvec_label(physical_to_logical[cid]), region_base_symbol(compiler_key, vec_name)))

    symbol_mappings.sort(key=lambda pair: pair[0])

    result = InitTableResult(
        compiler=compiler_key,
        cores=resolved_cores,
        early_blocks=early_blocks,
        zero_groups=zero_groups,
        init_groups=init_groups,
        symbol_mappings=symbol_mappings,
        refusals=refusals,
        warnings=warnings,
    )
    if not refusals:
        result.files = [
            GeneratedFile(
                compiler_key,
                "vLinkGen_Cfg.h",
                entry.directory,
                _render_vlinkgen_cfg_h(result, brs_cfg_header=brs_header),
            ),
            GeneratedFile(compiler_key, "vLinkGen_Lcfg.h", entry.directory, _render_vlinkgen_lcfg_h(result)),
            GeneratedFile(compiler_key, "vLinkGen_Lcfg.c", entry.directory, _render_vlinkgen_lcfg_c(result)),
        ]
        if compiler_key == ADS:
            result.files.append(
                GeneratedFile(compiler_key, ADS_STEERING_FILE_NAME, entry.directory, _render_ads_steering(symbol_mappings))
            )
    return result

