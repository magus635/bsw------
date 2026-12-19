"""
Post-link map file parser and verifier

Reads actual linked addresses, sizes, load/exec bases (LMA/VMA), and input
sections from linker ``.map`` files (ARM/ADS ``armlink`` and Green Hills
``elxr`` dialects) to close the verification loop beyond static scatter checks.
"""
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from ..hardware.memory_regions import MemoryRegionDef, region_at

OVERFLOW = "overflow"
OVERLAP = "overlap"
OUTSIDE_WINDOW = "outside_window"
ORPHAN = "orphan"
PLACEMENT_MISMATCH = "placement_mismatch"

ERROR = "error"
WARNING = "warning"
INFO = "info"

# ADS armlink map patterns
_ADS_LOAD = re.compile(
    r"^\s*Load Region\s+(\S+)\s*\("
    r"(?:Exec base|Base):\s*(0x[0-9A-Fa-f]+)"
    r"(?:,\s*Load base:\s*(0x[0-9A-Fa-f]+))?"
    r",\s*Size:\s*(0x[0-9A-Fa-f]+)"
    r"(?:,\s*Max:\s*(0x[0-9A-Fa-f]+))?"
)
_ADS_EXEC = re.compile(
    r"^\s*Execution Region\s+(\S+)\s*\("
    r"(?:Exec base|Base):\s*(0x[0-9A-Fa-f]+)"
    r"(?:,\s*Load base:\s*(0x[0-9A-Fa-f]+))?"
    r",\s*Size:\s*(0x[0-9A-Fa-f]+)"
    r"(?:,\s*Max:\s*(0x[0-9A-Fa-f]+))?"
)
_ADS_SEC = re.compile(
    r"^\s*(0x[0-9A-Fa-f]+)\s+(0x[0-9A-Fa-f]+)\s+"
    r"(Code|Data|Zero|Ven|PAD)\s+(\S+)\s+(\d+)\s+(\S+)(?:\s+(\S+))?"
)

# GHS elxr map Image Summary patterns: "08000000+00001234  .text" or "0x08000000  0x1234  .text"
_GHS_PLUS = re.compile(r"^\s*(?:0x)?([0-9A-Fa-f]{4,16})\+(?:0x)?([0-9A-Fa-f]+)\s+(\S+)\s*$")
_GHS_COLS = re.compile(r"^\s*0x([0-9A-Fa-f]+)\s+0x([0-9A-Fa-f]+)\s+(\.\S+)\s*$")


@dataclass(frozen=True)
class MapSection:
    name: str
    base: int
    size: int
    kind: str = ""
    attr: str = ""
    idx: int = 0
    object_file: str = ""
    region: str = ""


@dataclass
class MapRegion:
    name: str
    exec_addr: int
    load_addr: int
    size: int
    max_size: Optional[int] = None
    is_load: bool = False
    sections: List[MapSection] = field(default_factory=list)

    @property
    def end_addr(self) -> int:
        return self.exec_addr + self.size


@dataclass(frozen=True)
class RegionUsage:
    name: str
    used: int
    max_size: Optional[int]
    remaining: Optional[int]
    ratio: Optional[float]      # 0.0 .. 1.0+ (None when max_size is unknown or 0)
    window: Optional[str] = None


@dataclass(frozen=True)
class MapFinding:
    category: str
    severity: str
    region: str
    message: str
    section: str = ""


@dataclass
class MapReport:
    path: str
    format: str = "unknown"     # "ads" | "ghs" | "unknown"
    load_regions: List[MapRegion] = field(default_factory=list)
    regions: List[MapRegion] = field(default_factory=list)
    sections: List[MapSection] = field(default_factory=list)
    findings: List[MapFinding] = field(default_factory=list)
    usages: List[RegionUsage] = field(default_factory=list)

    def region(self, name: str) -> Optional[MapRegion]:
        return next((r for r in self.regions if r.name == name), None)


def _int(val: Optional[str]) -> Optional[int]:
    return int(val, 16) if val else None


def parse_ads_map(text: str, path: str = "") -> MapReport:
    """Parse an ARM/ADS ``armlink`` ``.map`` file."""
    report = MapReport(path=path, format="ads")
    current: Optional[MapRegion] = None
    for line in text.splitlines():
        m = _ADS_LOAD.match(line)
        if m:
            base = int(m.group(2), 16)
            load = _int(m.group(3))
            size = int(m.group(4), 16)
            max_size = _int(m.group(5))
            report.load_regions.append(
                MapRegion(m.group(1), base, load if load is not None else base, size, max_size, is_load=True)
            )
            current = None
            continue
        m = _ADS_EXEC.match(line)
        if m:
            exec_base = int(m.group(2), 16)
            load_base = _int(m.group(3))
            size = int(m.group(4), 16)
            max_size = _int(m.group(5))
            current = MapRegion(
                m.group(1), exec_base, load_base if load_base is not None else exec_base,
                size, max_size, is_load=False,
            )
            report.regions.append(current)
            continue
        if current is not None:
            m = _ADS_SEC.match(line)
            if m:
                sec = MapSection(
                    name=m.group(6),
                    base=int(m.group(1), 16),
                    size=int(m.group(2), 16),
                    kind=m.group(3),
                    attr=m.group(4),
                    idx=int(m.group(5)),
                    object_file=m.group(7) or "",
                    region=current.name,
                )
                current.sections.append(sec)
                report.sections.append(sec)
    return report


def parse_ghs_map(text: str, path: str = "") -> MapReport:
    """Parse Green Hills ``elxr`` ``.map`` summary entries."""
    report = MapReport(path=path, format="ghs")
    in_summary = False
    for line in text.splitlines():
        if "Image Summary" in line:
            in_summary = True
            continue
        if in_summary and line.strip().startswith("Global Symbols"):
            break
        m = _GHS_PLUS.match(line) or _GHS_COLS.match(line)
        if m:
            base = int(m.group(1), 16)
            size = int(m.group(2), 16)
            name = m.group(3)
            region = MapRegion(name=name, exec_addr=base, load_addr=base, size=size)
            report.regions.append(region)
            report.sections.append(MapSection(name=name, base=base, size=size, region=name))
    return report


def parse_map(text: str, path: str = "", fmt: str = "auto") -> MapReport:
    """Parse a linker ``.map`` file, auto-detecting ADS or GHS format."""
    if fmt == "ads":
        return parse_ads_map(text, path)
    if fmt == "ghs":
        return parse_ghs_map(text, path)
    if "Execution Region " in text or "Load Region " in text:
        return parse_ads_map(text, path)
    if "Image Summary" in text or _GHS_PLUS.search(text):
        return parse_ghs_map(text, path)
    return MapReport(path=path, format="unknown")


def load_map(path: Path, fmt: str = "auto") -> MapReport:
    """Read and parse a ``.map`` file from disk."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return parse_map(text, str(path), fmt=fmt)


def verify_map(
    report: MapReport,
    chip_regions: Optional[Sequence[MemoryRegionDef]] = None,
    expected_placements: Optional[Dict[str, str]] = None,
) -> MapReport:
    """Verify overflow, overlap, chip window bounds, orphans, and actual placements.

    Updates ``report.findings`` and ``report.usages`` in place and returns ``report``.
    """
    findings: List[MapFinding] = []
    usages: List[RegionUsage] = []
    chips = list(chip_regions or ())

    # 1. Region capacity & window checks
    for region in report.regions:
        if region.max_size is not None and region.max_size > 0:
            remaining = region.max_size - region.size
            ratio = region.size / region.max_size
            if region.size > region.max_size:
                findings.append(MapFinding(
                    OVERFLOW, ERROR, region.name,
                    f"执行区域 {region.name} 溢出：实际 {region.size:#x} > 上限 {region.max_size:#x}",
                ))
        else:
            remaining, ratio = None, None

        win_name: Optional[str] = None
        if chips and region.size > 0:
            start_win = region_at(chips, region.exec_addr)
            end_win = region_at(chips, region.end_addr - 1)
            if start_win is None:
                findings.append(MapFinding(
                    OUTSIDE_WINDOW, ERROR, region.name,
                    f"执行区域 {region.name} 基址 {region.exec_addr:#x} 不在芯片内存窗口内",
                ))
            else:
                win_name = start_win.name
                if end_win is None or end_win.name != start_win.name:
                    findings.append(MapFinding(
                        OUTSIDE_WINDOW, ERROR, region.name,
                        f"执行区域 {region.name}（{region.exec_addr:#x}..{region.end_addr:#x}）"
                        f"超出窗口 {start_win.name}（{start_win.start:#x}..{start_win.start + start_win.size:#x}）",
                    ))
        usages.append(RegionUsage(
            name=region.name, used=region.size, max_size=region.max_size,
            remaining=remaining, ratio=ratio, window=win_name,
        ))

    # 2. Overlap check across non-empty execution regions
    non_empty = sorted((r for r in report.regions if r.size > 0), key=lambda r: (r.exec_addr, r.name))
    for i, a in enumerate(non_empty):
        for b in non_empty[i + 1:]:
            if b.exec_addr >= a.end_addr:
                break
            findings.append(MapFinding(
                OVERLAP, ERROR, a.name,
                f"执行区域重叠：{a.name}（{a.exec_addr:#x}..{a.end_addr:#x}）"
                f"与 {b.name}（{b.exec_addr:#x}..{b.end_addr:#x}）",
            ))

    # 3. Orphan section check
    known_regions = {r.name for r in report.regions}
    for sec in report.sections:
        if not sec.region or sec.region not in known_regions:
            findings.append(MapFinding(
                ORPHAN, WARNING, sec.region or "<none>",
                f"发现未归属执行区域的 orphan 段 {sec.name}（{sec.base:#x}, {sec.size:#x}）",
                section=sec.name,
            ))

    # 4. Expected placement check (static intention vs post-link fact)
    if expected_placements:
        actual_by_sec: Dict[str, List[str]] = {}
        for sec in report.sections:
            actual_by_sec.setdefault(sec.name, [])
            if sec.region and sec.region not in actual_by_sec[sec.name]:
                actual_by_sec[sec.name].append(sec.region)
        for sec_name, expected_region in sorted(expected_placements.items()):
            actual_regions = actual_by_sec.get(sec_name)
            if not actual_regions:
                continue
            if expected_region not in actual_regions:
                findings.append(MapFinding(
                    PLACEMENT_MISMATCH, WARNING, actual_regions[0],
                    f"段 {sec_name} 静态预期在 {expected_region}，实际链接在 {'、'.join(actual_regions)}",
                    section=sec_name,
                ))

    report.findings = findings
    report.usages = usages
    return report


def format_map_summary(report: MapReport) -> List[str]:
    """Human-readable summary lines for post-link map verification results."""
    lines = [
        f"Map 文件：{report.path or '<memory>'}（格式：{report.format}，执行区域：{len(report.regions)}，输入段：{len(report.sections)}）"
    ]
    for finding in report.findings:
        level = {"error": "错误", "warning": "警告", "info": "提示"}.get(finding.severity, finding.severity)
        lines.append(f"[{level}] {finding.message}")
    for usage in report.usages:
        if usage.max_size is not None and usage.ratio is not None:
            pct = usage.ratio * 100.0
            win = f" @ {usage.window}" if usage.window else ""
            lines.append(
                f"水位 {usage.name}{win}: {usage.used:#x} / {usage.max_size:#x} ({pct:.1f}%，剩余 {usage.remaining:#x})"
            )
    if not report.findings:
        lines.append("编译后验证未发现溢出、重叠、越界、orphan 或落点不一致。")
    return lines
