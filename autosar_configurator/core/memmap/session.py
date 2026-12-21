"""
Layout configuration of a project

The glue between a project, its scan result and its memory layout configuration: where the
file is, loading it (or starting an empty one), bringing it up to date with the scan and the
chip (``factory.prepare``), placing every section, and saving.  The configuration page of the
memory map window uses only this, so it can be tested without a window.
"""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from . import rules as rl
from .check import CheckResult, SectionRow
from .config import ConfigError, MemoryMapConfig, config_path, load_config, save_config
from .factory import Prepared, prepare
from .regions import CoreSelection, available_core_ids


def project_dir(project) -> Optional[Path]:
    path = getattr(project, "path", None)
    if not path:
        return None
    path = Path(path)
    return path.parent if path.suffix == ".dpa" else path


def chip_cores(project) -> CoreSelection:
    """Physical IDs if known, otherwise the legacy count or None."""
    from ..hardware.ecu_resource_resolver import chip_for_project
    try:
        chip = getattr(project, "chip_definition", None) or chip_for_project(project, strict=True)[1]
    except ValueError as exc:
        raise ConfigError(str(exc)) from exc
    except Exception:  # noqa: BLE001 - without chip data nothing is trimmed
        return None
    cores = ((getattr(chip, "metadata", None) or {}).get("cores") or {}) if chip is not None else {}
    if not isinstance(cores, dict):
        raise ConfigError("无效的 metadata.cores")
    available = available_core_ids(cores)
    if available is not None:
        return available
    count = cores.get("count")
    return int(count) if isinstance(count, int) else None


@dataclass
class LayoutSession:
    """A project's layout configuration while the memory map window is open."""
    project: object
    config: MemoryMapConfig = field(default_factory=MemoryMapConfig)
    path: Optional[Path] = None
    load_error: str = ""                # the file could not be read: the window says so
    prepared: Optional[Prepared] = None
    dirty: bool = False

    @classmethod
    def open(cls, project) -> "LayoutSession":
        base = project_dir(project)
        session = cls(project, path=config_path(base) if base is not None else None)
        if session.path is not None:
            try:
                session.config = load_config(session.path)
            except ConfigError as e:
                session.load_error = str(e)
                session.config = MemoryMapConfig()
        return session

    # --- bringing it up to date ---------------------------------------------------

    def validate_chip(self) -> None:
        """Only a confirmed chip migration may rebind a saved layout."""
        selected = getattr(self.project, "selected_chip", None)
        if self.config.chip and self.config.chip != selected:
            raise ConfigError(
                f"memorymap.json 属于 {self.config.chip}，当前芯片为 {selected or '未选择'}。"
                "请在工程属性中确认芯片切换并重新打开内存布局。"
            )

    def update(self, result: CheckResult) -> Prepared:
        """Bring the configuration up to date with a scan result and the project's chip.

        This may add required regions and, the first time, copy the factory rules; it marks
        the session as changed only when it did.
        """
        from .config import config_dict
        self.validate_chip()
        before = config_dict(self.config)
        chip = getattr(self.project, "selected_chip", None) or ""
        cores = chip_cores(self.project)
        mapping = None
        if (self.config.options.get("generate_init_tables")
                and "vBRS" in (getattr(self.project, "module_managers", None) or {})):
            from ...generator.platform_gen import startup_core_mapping

            try:
                mapping = startup_core_mapping(self.project, self.config)
            except ValueError as exc:
                raise ConfigError(str(exc)) from exc
            if mapping and isinstance(cores, int) and len(mapping) == cores:
                cores = mapping.keys()
        self.prepared = prepare(self.config, chip, result.needs, cores, physical_to_logical=mapping)
        if config_dict(self.config) != before:
            self.dirty = True
        return self.prepared

    # --- placing ------------------------------------------------------------------------

    def placements(self, rows: List[SectionRow]) -> Dict[str, rl.Placement]:
        return {p.section: p for p in rl.place_all(self.config, rows)}

    def place(self, rows: List[SectionRow], region: str) -> List[str]:
        """Place ``rows`` by hand in ``region``.  Returns the refusals (one line each); the rows
        that fit are placed even when others are refused."""
        refused = []
        for row in rows:
            problem = rl.check_manual(self.config, row, region)
            if problem:
                refused.append(f"{row.output}：{problem}")
                continue
            if self.config.manual.get(row.output) != region:
                self.config.manual[row.output] = region
                self.dirty = True
        return refused

    def unplace(self, sections: List[str]) -> None:
        """Remove the manual placements of ``sections``: they go back to the rules."""
        for name in sections:
            if name in self.config.manual:
                rl.clear_manual(self.config, name)
                self.dirty = True

    def changed(self) -> None:
        """The rules or the regions were changed through the configuration object directly."""
        self.dirty = True

    # --- saving --------------------------------------------------------------------------

    def save(self) -> Path:
        """Write the configuration.

        Raises:
            ConfigError: no project directory, or the file could not be written
        """
        if self.path is None:
            raise ConfigError("工程还没有保存位置，无法保存内存布局配置")
        self.validate_chip()
        save_config(self.config, self.path)
        self.dirty = False
        self.load_error = ""
        return self.path
