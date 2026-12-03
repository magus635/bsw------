"""Parser and verifier for ARM armlink `--map --symbols --list` output."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Set, Tuple

from autosar_configurator.core.memmap.config import MemoryMapConfig, vector_region_for
from autosar_configurator.core.memmap.init_tables import InitTableResult
from autosar_configurator.core.memmap.symbols import (
    ADS,
    brs_excvec_label,
    brs_startup_stack_label,
    region_base_symbol,
    stack_limit_symbol,
)

# armlink Load Region header:
#   Load Region LR_FLASH (Base: 0x10000000, Size: 0x00004200, Max: 0x00400000, ABSOLUTE)
_LOAD_REGION_RE = re.compile(
    r"^\s*Load Region\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\("
    r"Base:\s*0x(?P<base>[0-9A-Fa-f]+),\s*"
    r"Size:\s*0x(?P<size>[0-9A-Fa-f]+)",
)

# armlink Execution Region header (supports both Exec base and Base, optional Load base):
#   Execution Region RAM_DATA (Exec base: 0x20000000, Load base: 0x10002000, Size: 0x00000100, Max: 0x00010000, ABSOLUTE)
#   Execution Region STACK_C0 (Base: 0x00020000, Size: 0x00000400, Max: 0x00000400, ABSOLUTE, UNINIT)
_EXEC_REGION_RE = re.compile(
    r"^\s*Execution Region\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\("
    r"(?:Exec\s+base|Base):\s*0x(?P<exec_base>[0-9A-Fa-f]+),\s*"
    r"(?:Load\s+base:\s*0x(?P<load_base>[0-9A-Fa-f]+),\s*)?"
    r"Size:\s*0x(?P<size>[0-9A-Fa-f]+),\s*"
    r"Max:\s*0x(?P<max_size>[0-9A-Fa-f]+)",
)

# armlink symbol table row:
#   Image$$RAM_DATA$$Base    0x20000000   Number         0  anon$$obj.o ABSOLUTE
#   _STACK_C0_LIMIT          0x00020400   Number         0  anon$$obj.o ABSOLUTE
#   brsStartupEntry          0x10000000   ARM Code      64  ARMStartup_CortexR52.o(.text)
_SYMBOL_ROW_RE = re.compile(
    r"^\s*(?P<name>[A-Za-z_.$][A-Za-z0-9_.$]*)\s+"
    r"0x(?P<addr>[0-9A-Fa-f]+)\s+"
    r"(?P<sym_type>Number|Data|ARM Code|Thumb Code|Section|Unknown)\s+"
    r"(?P<size>\d+)\s*"
    r"(?P<obj>.*)$"
)

# armlink undefined symbol error (L6218E):
#   Error: L6218E: Undefined symbol _STACK_C1_LIMIT (referred from vBrs_Lcfg.o).
_UNDEF_SYM_RE = re.compile(r"Undefined symbol\s+([A-Za-z_.$][A-Za-z0-9_.$]*)")


@dataclass(frozen=True)
class ExecutionRegionInfo:
    """Execution region bounds and load address extracted from an armlink map file."""
    name: str
    exec_base: int
    size: int
    max_size: int
    load_base: int

    @property
    def exec_limit(self) -> int:
        effective_size = self.size if self.size > 0 else self.max_size
        return self.exec_base + effective_size


@dataclass(frozen=True)
class SymbolInfo:
    """One resolved symbol from armlink's Image Symbol Table."""
    name: str
    address: int
    sym_type: str = "Number"
    size: int = 0
    object_file: str = ""


@dataclass
class ParsedLinkMap:
    """Structured view of execution regions and resolved symbols from armlink map output."""
    execution_regions: Dict[str, ExecutionRegionInfo] = field(default_factory=dict)
    symbols: Dict[str, SymbolInfo] = field(default_factory=dict)
    undefined_symbols: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class LinkCheckFinding:
    """One check failure or diagnostic emitted by ``verify_link_map``."""
    category: str   # "unresolved_symbol" | "init_table_mismatch" | "stack_limit_mismatch" | "excvec_mismatch"
    subject: str
    message: str


@dataclass
class LinkCheckReport:
    """Summary of link verification against an armlink map file."""
    ok: bool
    checked_symbols: int = 0
    checked_copy_entries: int = 0
    checked_zero_entries: int = 0
    checked_stacks: int = 0
    findings: List[LinkCheckFinding] = field(default_factory=list)
    map_path: Optional[str] = None
    notes: List[str] = field(default_factory=list)

    def format_summary(self) -> str:
        status = "PASS" if self.ok else "FAIL"
        lines = [
            f"[{status}] brs_link_check: symbols={self.checked_symbols}, "
            f"copy_entries={self.checked_copy_entries}, zero_entries={self.checked_zero_entries}, "
            f"stacks={self.checked_stacks}, findings={len(self.findings)}"
        ]
        for f in self.findings:
            lines.append(f"  - [{f.category}] {f.subject}: {f.message}")
        return "\n".join(lines)


def parse_undefined_symbols(linker_output: str) -> List[str]:
    """Extract sorted unique undefined symbol names from armlink diagnostics."""
    found: Set[str] = set()
    for match in _UNDEF_SYM_RE.finditer(linker_output or ""):
        found.add(match.group(1))
    return sorted(found)


def parse_armlink_map(map_text: str, linker_output: str = "") -> ParsedLinkMap:
    """Parse execution regions and global/image symbols from an armlink map file."""
    parsed = ParsedLinkMap()
    current_load_base: Optional[int] = None

    for line in map_text.splitlines():
        m_lr = _LOAD_REGION_RE.match(line)
        if m_lr:
            current_load_base = int(m_lr.group("base"), 16)
            continue

        m_er = _EXEC_REGION_RE.match(line)
        if m_er:
            exec_base = int(m_er.group("exec_base"), 16)
            size = int(m_er.group("size"), 16)
            max_size = int(m_er.group("max_size"), 16)
            if m_er.group("load_base"):
                load_base = int(m_er.group("load_base"), 16)
            elif current_load_base is not None:
                load_base = current_load_base
            else:
                load_base = exec_base
            info = ExecutionRegionInfo(
                name=m_er.group("name"),
                exec_base=exec_base,
                size=size,
                max_size=max_size,
                load_base=load_base,
            )
            parsed.execution_regions[info.name] = info
            continue

        m_sym = _SYMBOL_ROW_RE.match(line)
        if m_sym:
            name = m_sym.group("name")
            parsed.symbols[name] = SymbolInfo(
                name=name,
                address=int(m_sym.group("addr"), 16),
                sym_type=m_sym.group("sym_type"),
                size=int(m_sym.group("size")),
                object_file=m_sym.group("obj").strip(),
            )

    parsed.undefined_symbols = parse_undefined_symbols(linker_output + "\n" + map_text)
    return parsed


def verify_link_map(
    parsed_map: ParsedLinkMap,
    init_result: InitTableResult,
    config: MemoryMapConfig,
    *,
    required_symbols: Sequence[str] = (),
) -> LinkCheckReport:
    """Verify every required symbol, init-table entry, and startup stack limit against ``parsed_map``."""
    findings: List[LinkCheckFinding] = []
    symbols_to_check: List[str] = []
    seen_syms: Set[str] = set()

    def _add_sym(sym: str) -> None:
        if sym and sym not in seen_syms:
            seen_syms.add(sym)
            symbols_to_check.append(sym)

    for sym in required_symbols:
        _add_sym(sym)
    for src_sym, dst_sym in init_result.symbol_mappings:
        _add_sym(src_sym)
        _add_sym(dst_sym)
    for core in init_result.cores:
        _add_sym(brs_startup_stack_label(core))
        _add_sym(stack_limit_symbol(ADS, f"STACK_C{core}"))
        _add_sym(brs_excvec_label(core))
        _add_sym(region_base_symbol(ADS, vector_region_for(config, core)))
    for entries in init_result.init_groups.values():
        for entry in entries:
            _add_sym(entry.start_sym)
            _add_sym(entry.end_sym)
            _add_sym(entry.rom_start_sym)
            _add_sym(entry.rom_end_sym)
    for entries in init_result.zero_groups.values():
        for entry in entries:
            _add_sym(entry.start_sym)
            _add_sym(entry.end_sym)

    # 1. Check unresolved symbols reported by linker and missing required symbols
    for undef in parsed_map.undefined_symbols:
        findings.append(
            LinkCheckFinding("unresolved_symbol", undef, f"Linker reported undefined symbol '{undef}'")
        )
    for sym in symbols_to_check:
        if sym not in parsed_map.symbols:
            findings.append(
                LinkCheckFinding("unresolved_symbol", sym, f"Required symbol '{sym}' not found in link map")
            )

    # 2. Check every CopyInit entry against its execution region bounds and load address
    checked_copy = 0
    for entries in init_result.init_groups.values():
        for entry in entries:
            checked_copy += 1
            reg = parsed_map.execution_regions.get(entry.region_name)
            if reg is None:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"Copy init entry region '{entry.region_name}' missing from execution regions in map",
                    )
                )
                continue
            s_start = parsed_map.symbols.get(entry.start_sym)
            s_end = parsed_map.symbols.get(entry.end_sym)
            s_rom_start = parsed_map.symbols.get(entry.rom_start_sym)
            s_rom_end = parsed_map.symbols.get(entry.rom_end_sym)
            if not all((s_start, s_end, s_rom_start, s_rom_end)):
                continue
            assert s_start and s_end and s_rom_start and s_rom_end
            if s_start.address != reg.exec_base:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"{entry.start_sym}=0x{s_start.address:08X} != region exec_base 0x{reg.exec_base:08X}",
                    )
                )
            if s_end.address < reg.exec_base or s_end.address > reg.exec_limit:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"{entry.end_sym}=0x{s_end.address:08X} outside region bounds "
                        f"[0x{reg.exec_base:08X}, 0x{reg.exec_limit:08X}]",
                    )
                )
            if s_rom_start.address != reg.load_base:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"{entry.rom_start_sym}=0x{s_rom_start.address:08X} != region load_base 0x{reg.load_base:08X}",
                    )
                )
            copy_len = s_end.address - s_start.address
            rom_len = s_rom_end.address - s_rom_start.address
            if rom_len != copy_len:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"Copy ROM length 0x{rom_len:X} ({entry.rom_start_sym}..{entry.rom_end_sym}) "
                        f"!= RAM copy length 0x{copy_len:X} ({entry.start_sym}..{entry.end_sym})",
                    )
                )

    # 3. Check every ZeroInit entry against its execution region bounds
    checked_zero = 0
    for entries in init_result.zero_groups.values():
        for entry in entries:
            checked_zero += 1
            reg = parsed_map.execution_regions.get(entry.region_name)
            if reg is None:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"ZeroInit entry region '{entry.region_name}' missing from execution regions in map",
                    )
                )
                continue
            s_start = parsed_map.symbols.get(entry.start_sym)
            s_end = parsed_map.symbols.get(entry.end_sym)
            if not (s_start and s_end):
                continue
            if s_start.address < reg.exec_base or s_start.address > reg.exec_limit:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"{entry.start_sym}=0x{s_start.address:08X} outside region bounds "
                        f"[0x{reg.exec_base:08X}, 0x{reg.exec_limit:08X}]",
                    )
                )
            if s_end.address != reg.exec_limit:
                findings.append(
                    LinkCheckFinding(
                        "init_table_mismatch",
                        entry.region_name,
                        f"{entry.end_sym}=0x{s_end.address:08X} != region exec_limit 0x{reg.exec_limit:08X}",
                    )
                )

    # 4. Check every core's startup stack end equals the limit of STACK_C<n> and excvec base matches
    checked_stacks = 0
    for core in init_result.cores:
        checked_stacks += 1
        stack_region_name = f"STACK_C{core}"
        stack_reg = parsed_map.execution_regions.get(stack_region_name)
        if stack_reg is None:
            findings.append(
                LinkCheckFinding(
                    "stack_limit_mismatch",
                    stack_region_name,
                    f"Startup stack region '{stack_region_name}' missing from execution regions in map",
                )
            )
        else:
            expected_limit = stack_reg.exec_limit
            for sym_name in (brs_startup_stack_label(core), stack_limit_symbol(ADS, stack_region_name)):
                sym_info = parsed_map.symbols.get(sym_name)
                if sym_info is not None and sym_info.address != expected_limit:
                    findings.append(
                        LinkCheckFinding(
                            "stack_limit_mismatch",
                            sym_name,
                            f"{sym_name}=0x{sym_info.address:08X} != {stack_region_name} limit 0x{expected_limit:08X}",
                        )
                    )

        excvec_region_name = vector_region_for(config, core)
        excvec_reg = parsed_map.execution_regions.get(excvec_region_name)
        excvec_sym = parsed_map.symbols.get(brs_excvec_label(core))
        if excvec_reg is None:
            findings.append(
                LinkCheckFinding(
                    "excvec_mismatch",
                    excvec_region_name,
                    f"Exception vector region '{excvec_region_name}' missing from execution regions in map",
                )
            )
        elif excvec_sym is not None and excvec_sym.address != excvec_reg.exec_base:
            findings.append(
                LinkCheckFinding(
                    "excvec_mismatch",
                    brs_excvec_label(core),
                    f"{brs_excvec_label(core)}=0x{excvec_sym.address:08X} != {excvec_region_name} base 0x{excvec_reg.exec_base:08X}",
                )
            )

    return LinkCheckReport(
        ok=(len(findings) == 0),
        checked_symbols=len(symbols_to_check),
        checked_copy_entries=checked_copy,
        checked_zero_entries=checked_zero,
        checked_stacks=checked_stacks,
        findings=findings,
    )

