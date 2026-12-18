"""
Project-local chip definitions

A project keeps its own copy of the selected chip's YAML under
``<project dir>/chips/<chip>.yaml``.  The packaged chip library
(``autosar_configurator/data/chips``) is only the place a copy is made from, so
a project stays self-contained and portable, and a library upgrade never changes
an existing project unless the user asks for it.
"""
import logging
import re
from pathlib import Path
from typing import List, Optional, Tuple

from .chip_database import ChipDatabase, ChipDefinition
from .chip_exporter import ChipDefinitionExporter
from .ecu_resource_data import flatten_ecu_resources, nest_flat_resources

logger = logging.getLogger(__name__)

CHIPS_DIR_NAME = "chips"

# A chip name is used as a file name: no separators, no leading dot
_SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.\-]*$")

# Where a project's chip resources come from
SOURCE_PROJECT = "project"        # <project dir>/chips/<chip>.yaml
SOURCE_LIBRARY = "library"        # packaged chip library, not yet copied into the project
SOURCE_PROPERTIES = "properties"  # no YAML anywhere; only .properties files apply
SOURCE_NONE = "none"              # no chip selected


class ProjectChipStore:
    """Reads and writes the chip YAML files of one project."""

    def __init__(self, project_dir: Path):
        self.project_dir = Path(project_dir)

    @property
    def directory(self) -> Path:
        return self.project_dir / CHIPS_DIR_NAME

    def path_for(self, chip_name: str) -> Path:
        if not _SAFE_NAME.match(chip_name or ""):
            raise ValueError(f"'{chip_name}' is not a valid chip file name")
        return self.directory / f"{chip_name}.yaml"

    def exists(self) -> bool:
        return self.directory.is_dir()

    def has(self, chip_name: str) -> bool:
        try:
            return self.path_for(chip_name).is_file()
        except ValueError:
            return False

    def load(self, chip_name: str, *, strict: bool = False) -> Optional[ChipDefinition]:
        """Load a project chip copy. Strict callers distinguish corrupt copies from absent files."""
        if not self.has(chip_name):
            return None
        try:
            chip = ChipDatabase()._load_chip_from_yaml(self.path_for(chip_name))
            if strict and (chip is None or chip.name != chip_name):
                raise ValueError(f"芯片名称应为 {chip_name}，实际为 {getattr(chip, 'name', None)!r}")
            return chip
        except Exception as e:  # noqa: BLE001 - project loading may keep legacy fallback behavior
            logger.warning("Project chip file %s could not be read: %s", self.path_for(chip_name), e)
            if strict:
                raise ValueError(f"工程芯片文件 {self.path_for(chip_name)} 无法读取：{e}") from e
            return None

    def save(self, chip: ChipDefinition) -> Path:
        """Write ``chip`` as the project's copy (replacing an existing one)."""
        path = self.path_for(chip.name)
        ChipDefinitionExporter().save_yaml(chip, path)
        return path

    def list_names(self) -> List[str]:
        if not self.directory.is_dir():
            return []
        names = []
        for f in sorted(self.directory.glob("*.yaml")):
            if _SAFE_NAME.match(f.stem):
                names.append(f.stem)
        return names


def chip_from_properties(chip_name: str, flat_resources: dict) -> ChipDefinition:
    """A chip that carries only ECU resources, built from a flat properties dict."""
    nested, skipped = nest_flat_resources(flat_resources)
    for key in skipped:
        logger.warning("Key '%s' has no module prefix and is not stored in the chip", key)
    return ChipDefinition(name=chip_name, ecu_resources=nested)


def _flatten_metadata(data: dict, prefix: str = "") -> dict:
    """Flatten nested metadata dicts into dot-separated keys for diffing."""
    flat: dict = {}
    for key, value in (data or {}).items():
        full_key = f"{prefix}.{key}" if prefix else str(key)
        if isinstance(value, dict) and value:
            flat.update(_flatten_metadata(value, full_key))
        else:
            flat[full_key] = value
    return flat


def _format_region(region) -> str:
    return f"{region.type} [{region.start:#x}, {region.end:#x}) core={region.core}"


def _region_field_diffs(proj_reg, lib_reg) -> List[str]:
    fields = (
        "start", "size", "type", "core", "cacheable",
        "memory", "window", "ecc_granularity", "block_init_core", "source",
    )
    diffs: List[str] = []
    for fname in fields:
        pv = getattr(proj_reg, fname, None)
        lv = getattr(lib_reg, fname, None)
        if pv == lv:
            continue
        p_txt = f"{pv:#x}" if fname in ("start", "size") and isinstance(pv, int) else str(pv)
        l_txt = f"{lv:#x}" if fname in ("start", "size") and isinstance(lv, int) else str(lv)
        diffs.append(f"{fname}: project={p_txt} / library={l_txt}")
    return diffs


def describe_differences(project_chip: ChipDefinition, library_chip: ChipDefinition,
                         limit: int = 12) -> Tuple[List[str], int]:
    """Metadata, memory region, and ECU resource keys differing between project and library.

    Returns:
        (first ``limit`` human-readable lines, total number of differences)
    """
    lines: List[str] = []
    total = 0

    def _record(line: str) -> None:
        nonlocal total
        total += 1
        if len(lines) < limit:
            lines.append(line)

    # 1. Metadata (e.g. cpu_frequency, core_type, vector_derivative_id, cores)
    proj_meta = _flatten_metadata(project_chip.metadata or {})
    lib_meta = _flatten_metadata(library_chip.metadata or {})
    for key in sorted(set(proj_meta) | set(lib_meta)):
        a, b = proj_meta.get(key, "<absent>"), lib_meta.get(key, "<absent>")
        if a != b:
            _record(f"metadata.{key}: project={_short(a)} / library={_short(b)}")

    # 2. Memory regions (by region name)
    proj_regs = {r.name: r for r in (project_chip.memory_regions or ())}
    lib_regs = {r.name: r for r in (library_chip.memory_regions or ())}
    for name in sorted(set(proj_regs) | set(lib_regs)):
        pr, lr = proj_regs.get(name), lib_regs.get(name)
        if pr is None:
            _record(f"memory_regions.{name}: project=<absent> / library={_format_region(lr)}")
        elif lr is None:
            _record(f"memory_regions.{name}: project={_format_region(pr)} / library=<absent>")
        else:
            field_diffs = _region_field_diffs(pr, lr)
            if field_diffs:
                _record(f"memory_regions.{name}: " + "; ".join(field_diffs))

    # 3. ECU resources
    mine = flatten_ecu_resources(project_chip.ecu_resources)
    theirs = flatten_ecu_resources(library_chip.ecu_resources)
    for key in sorted(set(mine) | set(theirs)):
        a, b = mine.get(key, "<absent>"), theirs.get(key, "<absent>")
        if a != b:
            _record(f"{key}: project={_short(a)} / library={_short(b)}")

    return lines, total


def _short(value, max_len: int = 40) -> str:
    text = str(value)
    return text if len(text) <= max_len else text[:max_len] + "..."
