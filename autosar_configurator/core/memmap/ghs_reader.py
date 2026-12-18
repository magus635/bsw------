"""Read only the GHS dialect emitted by this tool, for generation self-checks."""
import re
from typing import Optional

from .check import SYMBOL, UNPLACED, CheckResult, Finding
from .generators.ghs import IDENT, SELECTOR, Script, Section, layout
from .plan import Plan
from .symbols import BASE, COPY, GHS, LIMIT, LOAD, symbols_for

_WINDOW = re.compile(rf"({IDENT}) : ORIGIN = (0x[\dA-F]+), LENGTH = (0x[\dA-F]+)")
_SECTION = re.compile(rf"({IDENT})( NOLOAD)? ALIGN\((\d+)\) MAX_SIZE\((0x[\dA-F]+)\) :")
_PAD = re.compile(rf"({IDENT}) ALIGN\((\d+)\) NOLOAD PAD\((0x[\dA-F]+)\) : > ({IDENT})")
_SELECT = re.compile(rf"\*\(({SELECTOR})\)")
_MIRROR = re.compile(rf"ROM\.({IDENT}) ROM\(\1\) : > ({IDENT})")
_SYMBOL = re.compile(rf"({IDENT}) = (ADDR\((?:ROM\.)?{IDENT}\)(?: \+ SIZEOF\({IDENT}\))?);")


def parse(text: str) -> Script:
    script = Script()
    lines = iter(line.strip() for line in text.splitlines() if line.strip())

    def expect(token):
        if next(lines, None) != token:
            raise ValueError(f"GHS 缺少 {token}")

    def add(mapping, name, value):
        if name in mapping:
            raise ValueError(f"GHS 重复定义 {name}")
        mapping[name] = value

    expect("MEMORY {")
    for line in lines:
        if line == "}":
            break
        match = _WINDOW.fullmatch(line)
        if not match:
            raise ValueError(f"GHS 不支持的窗口声明 {line}")
        name, origin, size = match.groups()
        add(script.memories, name, (int(origin, 16), int(size, 16)))
    expect("SECTIONS {")
    selected = set()
    for line in lines:
        if line == "}":
            break
        if match := _SECTION.fullmatch(line):
            name, flag, align, size = match.groups()
            expect("{")
            selectors = []
            while selector := _SELECT.fullmatch(body := next(lines, "")):
                section = selector.group(1)
                if section in selected:
                    raise ValueError(f"GHS 段重复放置 {section}")
                selected.add(section)
                selectors.append(section)
            end = re.fullmatch(rf"}} > ({IDENT})", body)
            if not end:
                raise ValueError(f"GHS 区域 {name} 内容或窗口无效 {body}")
            add(script.sections, name, Section(end.group(1), int(align), int(size, 16),
                                               bool(flag), False, tuple(selectors)))
        elif match := _PAD.fullmatch(line):
            name, align, size, memory = match.groups()
            add(script.sections, name, Section(memory, int(align), int(size, 16), True, True))
        elif match := _MIRROR.fullmatch(line):
            add(script.mirrors, *match.groups())
        elif match := _SYMBOL.fullmatch(line):
            add(script.symbols, *match.groups())
        else:
            raise ValueError(f"GHS 不支持的语句 {line}")
    else:
        raise ValueError("GHS 缺少 SECTIONS 结束标记")
    if next(lines, None) or not script.memories or not script.sections:
        raise ValueError("GHS 缺少有效窗口、执行区域或存在多余语句")
    return script


def check_output(text: str, checked: CheckResult, plan: Optional[Plan] = None):
    """Check plan conformance when available, plus references read from the sources."""
    def problem(message):
        checked.findings.append(Finding(SYMBOL, checked.linker_file, 0, message))

    try:
        script = parse(text)
    except ValueError as exc:
        problem(str(exc))
        return
    checked.placement_checked = True
    if plan is not None:
        expected = layout(plan)
        for label, actual, wanted in (
            ("窗口", script.memories, expected.memories),
            ("区域", script.sections, expected.sections),
            ("ROM 镜像", script.mirrors, expected.mirrors),
            ("符号", script.symbols, expected.symbols),
        ):
            if actual == wanted:
                if list(actual) != list(wanted):
                    problem(f"GHS {label}顺序与计划不符")
                continue
            for name in sorted(actual.keys() | wanted.keys()):
                if actual.get(name) != wanted.get(name):
                    problem(f"GHS {label} {name} 与计划不符")

    for name, section in script.sections.items():
        if section.memory not in script.memories:
            problem(f"GHS 区域 {name} 的窗口 {section.memory} 不存在")
        start, end = symbols_for(GHS, name, (BASE, LIMIT))
        if (script.symbols.get(start) != f"ADDR({name})"
                or script.symbols.get(end) != f"ADDR({name}) + SIZEOF({name})"):
            problem(f"GHS 区域 {name} 起止符号不完整")
        load, = symbols_for(GHS, name, (LOAD,))
        if name in script.mirrors:
            if section.noload or script.symbols.get(load) != f"ADDR(ROM.{name})":
                problem(f"GHS 区域 {name} 的 ROM 镜像与加载符号不一致")
        elif load in script.symbols and not (section.pad and not section.size
                                              and script.symbols[load] == f"ADDR({name})"):
            problem(f"GHS 区域 {name} 缺少 ROM 镜像")
    for name, target in script.mirrors.items():
        if name not in script.sections or target not in script.memories:
            problem(f"GHS 镜像 ROM.{name} 缺少运行区域或加载窗口")
    for need in checked.needs:
        uses = list(need.uses)
        if COPY in uses:
            uses.extend((BASE, LIMIT, LOAD))
        for symbol in symbols_for(GHS, need.region, uses):
            if symbol not in script.symbols:
                problem(f"GHS 缺少链接符号 {symbol}")
    selected = {s for region in script.sections.values() for s in region.selectors}
    for row in checked.rows:
        if row.output not in selected:
            path, line = row.uses[0] if row.uses else ("", 0)
            checked.findings.append(Finding(UNPLACED, path, line, f"{row.output}（{row.kind}）没有被任何执行区域接收"))
    checked.findings.sort(key=Finding.sort_key)
