"""Project directory resolution.

The one place that knows where a project keeps its configuration values, templates,
generated code, chips, ... .  Format 8 projects carry a ``directories`` table in the
``.dpa`` file; older projects (and every project without that table) use the legacy
names returned by :meth:`ProjectDirectories.legacy`.

All directory values are POSIX-style strings relative to the project root (the
directory holding the ``.dpa`` file).  This module must not import PySide6.
"""
from dataclasses import dataclass, fields
from pathlib import Path, PurePosixPath
from typing import Any, Dict, Optional, Tuple

GEN_LAYOUT_FLAT = "flat"
GEN_LAYOUT_PER_MODULE = "per-module"

# Source-partitioned subdirectories under the project's ``modules`` library
MODULE_SOURCE_DAVINCI = "davinci"
MODULE_SOURCE_EB = "eb"
MODULE_SOURCE_CUSTOM = "custom"
_MODULE_SOURCES = (MODULE_SOURCE_DAVINCI, MODULE_SOURCE_EB, MODULE_SOURCE_CUSTOM)

# Keys written to / read from the .dpa ``directories`` table (format 8)
_DPA_KEYS = ("config", "base", "templates", "gen", "gen_layout", "chips",
             "integration", "system", "history", "modules")
# Keys that name a directory (everything except the gen layout switch)
_DIR_KEYS = tuple(k for k in _DPA_KEYS if k != "gen_layout") + ("legacy_plugins",)


@dataclass(frozen=True)
class ProjectDirectories:
    config: str
    base: str
    templates: str
    gen: str
    gen_layout: str
    chips: str
    integration: str
    system: str
    history: str
    modules: str
    legacy_plugins: str
    appl_source: str = ""

    @classmethod
    def default_v8(cls) -> "ProjectDirectories":
        """Defaults of a new format 8 project."""
        return cls(config="config", base="config/base", templates="templates", gen="gen",
                   gen_layout=GEN_LAYOUT_PER_MODULE, chips="chips", integration="integration",
                   system="system", history=".history", modules="modules",
                   legacy_plugins="Def/plugins", appl_source="")

    @classmethod
    def legacy(cls) -> "ProjectDirectories":
        """Directory names of format <= 7 projects (ConfigValue/, generateCode/<Module>/, ...)."""
        return cls(config="ConfigValue", base="ConfigValue/base", templates="templates",
                   gen="generateCode", gen_layout=GEN_LAYOUT_PER_MODULE, chips="chips",
                   integration="integration", system="system", history=".history",
                   modules="modules", legacy_plugins="Def/plugins", appl_source="")

    @classmethod
    def from_dict(cls, d: Optional[Dict[str, Any]], fallback: "ProjectDirectories") -> "ProjectDirectories":
        """Table from a .dpa ``directories`` dict; missing, empty or non-string values come
        from ``fallback``, unknown keys are ignored, backslashes become slashes."""
        values = {}
        for f in fields(cls):
            raw = (d or {}).get(f.name) if isinstance(d, dict) else None
            if isinstance(raw, str) and raw.strip():
                values[f.name] = _posix(raw)
            else:
                values[f.name] = getattr(fallback, f.name)
        return cls(**values)

    def to_dict(self) -> Dict[str, str]:
        """The .dpa ``directories`` table (``legacy_plugins`` is not part of it)."""
        result = {k: getattr(self, k) for k in _DPA_KEYS}
        if self.appl_source:
            result["appl_source"] = self.appl_source
        return result


def _posix(value: str) -> str:
    text = value.strip().replace("\\", "/")
    return str(PurePosixPath(text)) if text else text


def project_root(project) -> Path:
    """Directory holding the project's ``.dpa`` file (``project.path`` may also be the
    project directory itself, e.g. for EB projects)."""
    path = Path(project.path)
    if path.suffix != ".dpa" and path.is_dir():
        return path
    return path.parent


def dirs(project) -> ProjectDirectories:
    """The project's directory table; legacy names when it has none."""
    table = getattr(project, "directories", None)
    return table if table is not None else ProjectDirectories.legacy()


def resolve(project, key: str) -> Path:
    """Absolute path of directory ``key`` (e.g. ``"templates"``) of ``project``."""
    if key not in _DIR_KEYS:
        raise KeyError(f"Unknown project directory key: {key!r}")
    return project_root(project) / getattr(dirs(project), key)


def module_source_rel(project, source: str) -> str:
    """Relative POSIX path of a source-partitioned module library under ``modules``."""
    if source not in _MODULE_SOURCES:
        raise ValueError(f"Unknown module source: {source!r}")
    return str(PurePosixPath(dirs(project).modules) / source)


def module_source_dir(project, source: str) -> Path:
    """Absolute path of a source-partitioned module library (e.g. ``modules/davinci``)."""
    if source not in _MODULE_SOURCES:
        raise ValueError(f"Unknown module source: {source!r}")
    return resolve(project, "modules") / source


def config_file(project, module: str) -> Path:
    """Configuration value file of ``module``: ``config/<M>.arxml`` with a directory
    table, ``ConfigValue/<M>_Config.arxml`` for legacy projects."""
    if getattr(project, "directories", None) is None:
        return resolve(project, "config") / f"{module}_Config.arxml"
    return resolve(project, "config") / f"{module}.arxml"


def gen_dir(project, module: str) -> Path:
    """Directory that receives ``module``'s generated code."""
    gen = resolve(project, "gen")
    return gen if dirs(project).gen_layout == GEN_LAYOUT_FLAT else gen / module


def appl_source_dir(project) -> Path:
    """Directory holding user-maintained application / callout stub sources.

    Resolution order:
    1. Explicit ``directories.appl_source`` in the ``.dpa`` file.
    2. ``<root>/IntegrationProject/Appl/Source`` when that directory exists.
    3. ``<root>/Appl/Source`` when that directory exists.
    4. Fallback to ``resolve(project, "integration")`` for backward compatibility.
    """
    root = project_root(project)
    table = dirs(project)
    if table.appl_source:
        return root / table.appl_source
    integ_appl = root / "IntegrationProject" / "Appl" / "Source"
    if integ_appl.is_dir():
        return integ_appl
    direct_appl = root / "Appl" / "Source"
    if direct_appl.is_dir():
        return direct_appl
    return resolve(project, "integration")


def package_template_dir(project, module: str) -> Optional[Path]:
    """The module package's own template directory, or None.

    Format 8 only (older projects have no packages); None when the module has no
    package or its manifest names no existing template directory.  This directory
    IS the module's template dir (no ``<Module>/`` subdirectory inside it).
    """
    if getattr(project, "format_version", 0) < 8:
        return None
    pkg = (getattr(project, "packages", None) or {}).get(module)
    return pkg.template_dir() if pkg is not None else None


def package_dir_name(project, module: str) -> Optional[str]:
    """Directory name of ``module``'s format-8 package root (e.g. ``CanTrcv_Tle9255``), or None."""
    if getattr(project, "format_version", 0) < 8:
        return None
    pkg = (getattr(project, "packages", None) or {}).get(module)
    if pkg is None or getattr(pkg, "root", None) is None:
        return None
    return Path(pkg.root).name or None


def template_sources(project, module: str) -> Tuple[Optional[Path], Optional[Path]]:
    """Where ``module``'s templates come from: ``(overlay root, package template dir)``.

    Format 8 projects search ``templates/<Module>/`` (the project overlay, which the
    user edits) first and the module package's own template directory second; saving
    never copies one into the other.  A module without a package has no package
    directory.  Format <= 7 projects have no packages: ``(<root>/templates, None)``,
    exactly the directories they used before.
    """
    return resolve(project, "templates"), package_template_dir(project, module)


# --- helpers for callers that only have a directory, not a project object ----------

def legacy_def_dir(project_dir: Path) -> Path:
    """``<project_dir>/Def`` (the EB-style definition tree of legacy projects)."""
    return Path(project_dir) / PurePosixPath(ProjectDirectories.legacy().legacy_plugins).parts[0]


def legacy_plugins_dir(project_dir: Path) -> Path:
    """``<project_dir>/Def/plugins`` (EB plugins copied or linked into legacy projects)."""
    return Path(project_dir) / ProjectDirectories.legacy().legacy_plugins
