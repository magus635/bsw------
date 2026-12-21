"""Green Hills MEMORY/SECTIONS subset for projects with their own startup code.

Fixed starts and offsets split a memory window into non-overlapping ranges so the
linker enforces each boundary. A ROM image references the run section by name.
"""
from dataclasses import dataclass, field
import re

from ..config import BSS, CODE, CONST, DATA, NOINIT, RESERVED, STACK
from ..plan import FLASH, Plan, check_plan
from ..symbols import BASE, CLEAR, COPY, GHS, LIMIT, LOAD, symbols_for

FILE_NAME = "link.ld"
IDENT = r"[A-Za-z_][A-Za-z_0-9]*"
SELECTOR = r"[.a-zA-Z_][.a-zA-Z_0-9$]*"


@dataclass(frozen=True)
class Section:
    memory: str
    align: int
    size: int
    noload: bool
    pad: bool
    selectors: tuple[str, ...] = ()


@dataclass
class Script:
    memories: dict[str, tuple[int, int]] = field(default_factory=dict)
    sections: dict[str, Section] = field(default_factory=dict)
    mirrors: dict[str, str] = field(default_factory=dict)
    symbols: dict[str, str] = field(default_factory=dict)

    def define(self, name: str, use: str, expression: str):
        symbol, = symbols_for(GHS, name, [use])
        if symbol in self.symbols:
            raise ValueError(f"GHS 区域 {name} 的符号 {symbol} 重复")
        self.symbols[symbol] = expression


def _allocate(plan: Plan, script: Script) -> dict[str, str]:
    """Place consecutive sections in the same range. Bound load space by its configured size."""
    ends = {w.name: w.base + w.size for w in plan.windows}
    sources = set()
    for load in plan.load_regions:
        window = plan.window(load.window)
        if not window or window.type != FLASH or load.window in sources:
            raise ValueError(f"GHS 加载区域 {load.name} 需要独立的 Flash 窗口 {load.window}")
        if load.base != window.base or not 0 < load.size <= window.size:
            raise ValueError(f"GHS 加载区域 {load.name} 超出窗口 {load.window}")
        sources.add(load.window)
        ends[load.window] = load.base + load.size

    assignment = {}
    for window in plan.windows:
        previous = None
        slot = window.name
        origin = window.base
        end = ends[window.name]
        cursor = origin
        if not re.fullmatch(IDENT, slot) or slot in script.memories or not 0 <= origin < end:
            raise ValueError(f"GHS 窗口名称或范围无效 {slot}")
        script.memories[slot] = (origin, end - origin)
        for region in (r for r in plan.regions if r.window == window.name):
            if region.align <= 0 or region.align & (region.align - 1):
                raise ValueError(f"GHS 区域 {region.name} 对齐必须为 2 的幂")
            if region.after:
                if previous != region.after:
                    raise ValueError(f"GHS 区域 {region.name} 无法紧跟 {region.after}")
                cursor = (cursor + region.align - 1) & -region.align
            else:
                start = region.address if region.address is not None else window.base + region.offset
                if start < cursor or start >= end or start % region.align or (previous and start == origin):
                    raise ValueError(f"GHS 区域 {region.name} 起点越界、重叠或未对齐")
                if start != origin:
                    if window.name in sources:
                        raise ValueError(f"GHS 区域 {region.name} 无法拆分镜像加载窗口 {window.name}")
                    if previous:
                        script.memories[slot] = (origin, start - origin)
                        slot = f"{window.name}__{region.name}"
                        if slot in script.memories:
                            raise ValueError(f"GHS 区域 {region.name} 与已有窗口 {slot} 重名")
                    origin = cursor = start
                    script.memories[slot] = (origin, end - origin)
            if region.empty:
                cursor += region.size
            if cursor > end:
                raise ValueError(f"GHS 区域 {region.name} 超出窗口 {window.name}")
            assignment[region.name] = slot
            previous = region.name
    return assignment


def layout(plan: Plan) -> Script:
    refusals, _ = check_plan(plan)
    if refusals:
        raise ValueError("\n".join(refusals))
    script = Script()
    assignment = _allocate(plan, script)
    loads = {load.name: load.window for load in plan.load_regions}
    selectors = set()
    for region in plan.regions:
        name = region.name
        if not re.fullmatch(IDENT, name) or name in script.sections:
            raise ValueError(f"GHS 区域名称无效或重复 {name}")
        source = loads.get(region.load_region)
        if not source or region.window != source and plan.window(region.window).type != "ram":
            raise ValueError(f"GHS 区域 {name} 无法确定从 {region.load_region} 到 {region.window} 的加载关系")
        noload = region.kind in (BSS, NOINIT, STACK, RESERVED)
        copy = not noload and source != region.window
        if (region.kind not in (BSS, NOINIT, STACK, RESERVED, CODE, CONST, DATA)
                or (noload and source == region.window)
                or (region.empty and region.sections)
                or region.size < 0 or (region.kind != RESERVED and not region.size)):
            raise ValueError(f"GHS 区域 {name} 的类型、大小或运行窗口无效")
        if (CLEAR in region.uses and region.kind != BSS
                or not copy and (COPY in region.uses or LOAD in region.uses)):
            raise ValueError(f"GHS 区域 {name} 无法满足复制或清零需求，请分离加载区与清零区")
        for section in region.sections:
            if not re.fullmatch(SELECTOR, section) or section in selectors:
                raise ValueError(f"GHS 区域 {name} 的段选择器无效或重复 {section}")
            selectors.add(section)
        script.sections[name] = Section(assignment[name], region.align, region.size, noload,
                                        region.empty, region.sections)
        if copy:
            script.mirrors[name] = source

    for reserved in plan.reserved:
        name = reserved.name
        if not re.fullmatch(IDENT, name) or name in script.sections:
            raise ValueError(f"GHS 保留区域名称无效或重复 {name}")
        slot = assignment.get(reserved.after, plan.load_regions[0].window)
        script.sections[name] = Section(slot, reserved.align, 0, True, True)
        # Missing-core placeholders have identical start, end and source, and no ROM bytes.
        if LOAD in reserved.uses or COPY in reserved.uses:
            script.define(name, LOAD, f"ADDR({name})")
    for name in script.sections:
        script.define(name, BASE, f"ADDR({name})")
        script.define(name, LIMIT, f"ADDR({name}) + SIZEOF({name})")
        if name in script.mirrors:
            script.define(name, LOAD, f"ADDR(ROM.{name})")
    return script


def generate(plan: Plan) -> str:
    script = layout(plan)
    lines = ["MEMORY {"]
    for name, (base, size) in script.memories.items():
        lines.append(f"    {name} : ORIGIN = 0x{base:X}, LENGTH = 0x{size:X}")
    lines += ["}", "", "SECTIONS {"]
    for name, section in script.sections.items():
        if section.pad:
            lines.append(f"    {name} ALIGN({section.align}) NOLOAD PAD(0x{section.size:X}) : > {section.memory}")
        else:
            flag = " NOLOAD" if section.noload else ""
            lines += [f"    {name}{flag} ALIGN({section.align}) MAX_SIZE(0x{section.size:X}) :", "    {"]
            lines.extend(f"        *({selector})" for selector in section.selectors)
            lines.append(f"    }} > {section.memory}")
    for name, source in script.mirrors.items():
        lines.append(f"    ROM.{name} ROM({name}) : > {source}")
    for symbol, expression in script.symbols.items():
        lines.append(f"    {symbol} = {expression};")
    lines.append("}")
    return "\n".join(lines) + "\n"
