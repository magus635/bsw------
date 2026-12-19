"""
Writing a generated linker file

Generation in three steps, each usable on its own (design.md D5, D6, D8):

1. ``prepare_generation`` builds the plan, checks it and, when nothing refuses, asks the
   generator for the text; nothing is written;
2. ``preview`` describes what writing it would do (path, whether a file is replaced and backed
   up, byte count); a pure function, the window shows it and asks;
3. ``write_linker_file`` writes it only when called: an existing file is first copied to
   ``<name>.bak``, the new text goes to a temporary file in the same directory that is then
   renamed, so a failure leaves the old file as it was and no half file.

``self_check`` then runs the memory map check against the written (or any) text.  It shows
that the generator and the check agree, not that the compiler links the file.
"""
import os
import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from ..hardware.memory_regions import MemoryRegionDef
from .check import SYMBOL, UNPLACED, CheckResult, Finding, _check_symbols, run_check
from .config import INTEGRATION_DIR, LINKED_FILE_DIR, ConfigError, MemoryMapConfig, ads_preprocessor
from .generators import ADS, GeneratedFile, UnsupportedCompiler, compiler, generate
from .init_tables import (
    ADS_DATACOMPRESSOR_NOTE,
    GENERATE_INIT_TABLES_OPTION,
    build_init_tables,
)
from . import ghs_reader
from .plan import Plan, build_plan, check_plan
from .scatter import parse_scatter, placements
from .symbols import startup_needs

BACKUP_SUFFIX = ".bak"
ENCODING = "utf-8"
SELF_CHECK_NOTE = ("自检只说明生成器与检查器的理解一致，不能证明编译器能链接这个文件；"
                   "最终要在编译器里实际链接一次")


class LinkFileError(OSError):
    """The linker file could not be written; the message says why.  The old file is unchanged."""


@dataclass
class Generation:
    """A generation ready to be previewed and written."""
    compiler: str
    plan: Plan
    refusals: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    file: Optional[GeneratedFile] = None        # None when refused
    companion_files: List[GeneratedFile] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    @property
    def refused(self) -> bool:
        return bool(self.refusals)


@dataclass(frozen=True)
class Preview:
    path: Path
    replaces: bool                  # a file is there and will be replaced
    backup: Optional[Path]          # where the old file will be kept
    size: int                       # bytes to write
    unchanged: bool                 # the file there already has exactly these bytes


def target_path(project_dir: Path, compiler_key: str) -> Path:
    """``<project>/IntegrationProject/linkedFile/<Ads>/<scatter.scat>`` for the compiler."""
    entry = compiler(compiler_key)
    return Path(project_dir) / INTEGRATION_DIR / LINKED_FILE_DIR / entry.directory / entry.file_name


def prepare_generation(compiler_key: str, config: MemoryMapConfig, rows, chip_regions: Sequence[MemoryRegionDef],
                       needs: Iterable = (), layout: Optional[List[dict]] = None, source: str = "memorymap.json",
                       *, include_init_tables: bool = False, cores: Optional[Sequence[int]] = None,
                       startup_core: Optional[int] = None,
                       physical_to_logical: Optional[Dict[int, int]] = None,
                       brs_cfg_header: str = "vBrsCfg.h",
                       memory_mode_64bit: bool = False,
                       strict_contracts: bool = False) -> Generation:
    """Plan, check and generate the text.  Nothing is written.

    When ``include_init_tables`` is True (or ``config.options["generate_init_tables"]`` is set),
    also validates startup stacks, vector regions, init-table coverage/alignment, renders
    ``vLinkGen_Cfg.h`` / ``vLinkGen_Lcfg.h`` / ``vLinkGen_Lcfg.c`` and ADS steering mappings,
    and notes the required ``--datacompressor=off`` linker flag.

    Raises:
        UnsupportedCompiler: the compiler has no generator (no plan is checked, no text made)
    """
    entry = compiler(compiler_key)
    if "compiler" in config.options and compiler(config.options["compiler"]).key != entry.key:
        raise UnsupportedCompiler(f"链接器 {entry.key} 与内存布局中的编译器 {config.options['compiler']} 不一致")
    if not entry.supported:
        raise UnsupportedCompiler(f"{entry.label} {entry.reason}")
    with_init = bool(include_init_tables or config.options.get(GENERATE_INIT_TABLES_OPTION, False))
    needs = list(needs)
    if with_init:
        needs = startup_needs(needs, config, physical_to_logical)
    strict = bool(strict_contracts or config.options.get("strict_symbol_contracts", False))
    plan = build_plan(config, rows, chip_regions, needs, layout, source)
    refusals, warnings = check_plan(plan, needs=needs, compiler_key=entry.key, strict_contracts=strict)
    preprocessor = None
    if entry.key == ADS:
        try:
            preprocessor = ads_preprocessor(config)
        except ConfigError as exc:
            refusals.append(str(exc))
    init_res = None
    if with_init:
        init_res = build_init_tables(
            plan, config, chip_regions, entry.key, cores=cores, startup_core=startup_core,
            physical_to_logical=physical_to_logical,
            brs_cfg_header=brs_cfg_header,
            memory_mode_64bit=memory_mode_64bit,
        )
        refusals.extend(init_res.refusals)
        warnings.extend(init_res.warnings)

    generation = Generation(entry.key, plan, refusals, warnings)
    if not refusals:
        if entry.key == ADS:
            from .generators import ads as ads_gen
            generation.file = GeneratedFile(
                entry.key, entry.file_name, entry.directory,
                ads_gen.generate(plan, include_init_tables=with_init, preprocessor=preprocessor),
            )
            if with_init:
                generation.notes.append(ADS_DATACOMPRESSOR_NOTE)
                generation.warnings.append(ADS_DATACOMPRESSOR_NOTE)
        else:
            try:
                generation.file = generate(entry.key, plan)
            except UnsupportedCompiler:
                raise
            except ValueError as exc:
                lines = [line.strip() for line in str(exc).splitlines() if line.strip()]
                generation.refusals.extend(lines or [str(exc)])
        if init_res is not None and not generation.refused:
            generation.companion_files = list(init_res.files)
    return generation


def write_generation_files(project_dir: Path, generation: Generation) -> List[Preview]:
    """Write each file atomically for ``generation``.

    Raises:
        ValueError: generation was refused or produced no main file
        LinkFileError: writing any file failed
    """
    if generation.refused or generation.file is None:
        raise ValueError("生成已被拒绝，没有可写入的文件")
    main_path = target_path(project_dir, generation.compiler)
    previews = [write_linker_file(main_path, generation.file.text)]
    for comp in generation.companion_files:
        comp_path = main_path.parent / comp.file_name
        previews.append(write_linker_file(comp_path, comp.text))
    return previews


def _bytes(text: str) -> bytes:
    return text.encode(ENCODING)


def preview(path: Path, text: str) -> Preview:
    """What writing ``text`` to ``path`` would do.  Reads only."""
    path = Path(path)
    data = _bytes(text)
    exists = path.is_file()
    unchanged = False
    if exists:
        try:
            unchanged = path.read_bytes() == data
        except OSError:
            unchanged = False
    return Preview(path, exists, path.with_name(path.name + BACKUP_SUFFIX) if exists else None,
                   len(data), unchanged)


def write_linker_file(path: Path, text: str) -> Preview:
    """Write ``text`` to ``path``: back up an existing file as ``<name>.bak``, then write a
    temporary file next to it and rename it into place.

    Raises:
        LinkFileError: the backup or the file could not be written; the old file is unchanged
            and no temporary file is left
    """
    path = Path(path)
    shown = preview(path, text)
    temp = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
        with os.fdopen(fd, "wb") as handle:
            handle.write(_bytes(text))
        if shown.backup is not None:
            shutil.copy2(path, shown.backup)
        os.replace(temp, path)
        temp = None
    except OSError as e:
        raise LinkFileError(f"无法写入 {path}：{e}") from e
    finally:
        if temp is not None:
            try:
                os.unlink(temp)
            except OSError:
                pass
    return shown


# --- self-check ----------------------------------------------------------------------------

@dataclass
class SelfCheck:
    result: CheckResult
    note: str = SELF_CHECK_NOTE

    @property
    def missing_symbols(self):
        return self.result.by_category(SYMBOL)

    @property
    def unplaced(self):
        return self.result.by_category(UNPLACED)

    @property
    def clean(self) -> bool:
        """No missing link symbol and no section without a receiving region (the acceptance)."""
        return not self.missing_symbols and not self.unplaced


def _check_entry(compiler_key: str):
    entry = compiler(compiler_key)
    if not entry.supported:
        raise UnsupportedCompiler(f"{entry.label} {entry.reason}")
    if entry.check_format not in {"scatter", "ghs"}:
        raise UnsupportedCompiler(f"{entry.label} 暂不支持生成后自检")
    return entry


def self_check(linker_file: Path, source_dirs: Iterable[Path], header_dirs: Iterable[Path] = (),
               regions: Optional[List[MemoryRegionDef]] = None, base: Optional[Path] = None,
               compiler_key: str = ADS, plan: Optional[Plan] = None) -> SelfCheck:
    """Run the memory map check with ``linker_file`` as the linker file."""
    entry = _check_entry(compiler_key)
    linker_path = Path(linker_file)
    if entry.check_format == "scatter":
        return SelfCheck(run_check(source_dirs, header_dirs, linker_path, regions, False, base))
    scan = run_check(source_dirs, header_dirs, None, regions, False, base)
    text = linker_path.read_text(encoding="utf-8", errors="replace")
    return self_check_result(text, scan, linker_path.name, compiler_key=entry.key, plan=plan)


def self_check_text(text: str, source_dirs: Iterable[Path], header_dirs: Iterable[Path] = (),
                    regions: Optional[List[MemoryRegionDef]] = None, base: Optional[Path] = None,
                    file_name: Optional[str] = None, compiler_key: str = ADS,
                    plan: Optional[Plan] = None) -> SelfCheck:
    """Run the check against ``text`` before it is written (a temporary copy is checked)."""
    entry = _check_entry(compiler_key)
    resolved_name = file_name or entry.file_name
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / resolved_name
        path.write_bytes(_bytes(text))
        return self_check(path, source_dirs, header_dirs, regions, base,
                          compiler_key=entry.key, plan=plan)


def self_check_result(text: str, scan: CheckResult, file_name: Optional[str] = None,
                      compiler_key: str = ADS, plan: Optional[Plan] = None) -> SelfCheck:
    """The self-check against a scan already made, without reading the sources again.

    Dispatches by ``compiler(compiler_key).check_format``: ``"scatter"`` uses the ADS scatter
    reader and checks link symbols and section placements; ``"ghs"`` delegates to
    ``ghs_reader.check_output``.  The scan's own findings and rows are not changed.
    """
    entry = _check_entry(compiler_key)
    resolved_name = file_name or entry.file_name
    if entry.check_format == "ghs":
        checked = CheckResult(linker_file=resolved_name, needs=list(scan.needs), regions=list(scan.regions),
                              rows=list(scan.rows), source_dirs=list(scan.source_dirs),
                              header_dirs=list(scan.header_dirs))
        ghs_reader.check_output(text, checked, plan=plan)
        checked.findings.sort(key=Finding.sort_key)
        return SelfCheck(checked)

    scatter = parse_scatter(text, resolved_name)
    checked = CheckResult(linker_file=resolved_name, needs=list(scan.needs), regions=list(scan.regions),
                          rows=list(scan.rows), source_dirs=list(scan.source_dirs),
                          header_dirs=list(scan.header_dirs),
                          scatter_regions=[r.name for r in scatter.regions],
                          scatter_addresses={r.name: r.address for r in scatter.regions},
                          scatter_read=True, placement_checked=True)
    _check_symbols(checked, scatter)
    for row in scan.rows:
        if not placements(scatter, row.output, row.kind):
            path, line = row.uses[0] if row.uses else ("", 0)
            checked.findings.append(Finding(UNPLACED, path, line,
                                            f"{row.output}（{row.kind}）没有被任何执行区域接收"))
    checked.findings.sort(key=Finding.sort_key)
    return SelfCheck(checked)
