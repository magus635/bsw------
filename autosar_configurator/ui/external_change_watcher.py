"""External disk change detection for open projects and configuration files.

Watches the project file (`.dpa`) and every loaded module's configuration file
(e.g. `config/<Module>.arxml`), or the active single-module value file.

Design notes:
- Watches *parent directories* via ``QFileSystemWatcher`` rather than individual
  file paths so atomic-save editors (write temp + rename) never silently drop
  watches on macOS/Linux/Windows.
- Verifies changes using ``(exists, mtime_ns, size, sha256)`` snapshots:
  * Fast path skips hashing when ``(mtime_ns, size)`` is unchanged.
  * No-op touches (mtime changed, identical bytes) silently refresh metadata
    without triggering a false-positive reload prompt.
- Supports re-entrant ``with watcher.suspend():`` blocks around internal saves
  and loads so self-writes never trigger external-change alerts.
"""
from __future__ import annotations

import hashlib
import logging
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Optional, Tuple

from PySide6.QtCore import QFileSystemWatcher, QObject, QTimer, Signal

from ..core import project_paths

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class FileSnapshot:
    """Point-in-time fingerprint of a tracked file on disk."""

    exists: bool
    mtime_ns: int = 0
    size: int = 0
    sha256: Optional[str] = None


@dataclass(frozen=True)
class TrackedFile:
    """Metadata describing a tracked file."""

    path: Path
    kind: str  # "project" | "module" | "single_value"
    label: str  # project name, module short name, or filename


@dataclass(frozen=True)
class ExternalFileChange:
    """Describes a verified external disk change on a tracked file."""

    path: Path
    kind: str
    label: str
    change_type: str  # "modified" | "created" | "deleted"


def _compute_sha256(path: Path) -> Optional[str]:
    """Compute raw SHA-256 hex digest for *path*, or None if unreadable."""
    try:
        h = hashlib.sha256()
        with path.open("rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def _take_snapshot(path: Path) -> FileSnapshot:
    """Capture ``(exists, mtime_ns, size, sha256)`` for *path*."""
    try:
        st = path.stat()
    except OSError:
        return FileSnapshot(exists=False)
    if not path.is_file():
        return FileSnapshot(exists=False)
    return FileSnapshot(
        exists=True,
        mtime_ns=st.st_mtime_ns,
        size=st.st_size,
        sha256=_compute_sha256(path),
    )


def resolve_project_tracked_files(project) -> List[TrackedFile]:
    """Collect the `.dpa` file and every module's on-disk config path for *project*."""
    if project is None or not getattr(project, "path", None):
        return []

    tracked: List[TrackedFile] = []
    seen: set[Path] = set()

    proj_path = Path(project.path).resolve()
    tracked.append(
        TrackedFile(
            path=proj_path,
            kind="project",
            label=getattr(project, "name", None) or proj_path.name,
        )
    )
    seen.add(proj_path)

    root = project_paths.project_root(project)
    entries = getattr(project, "module_entries", None) or {}
    managers = getattr(project, "module_managers", None) or {}

    for module_name in sorted(managers.keys()):
        cfg_path: Optional[Path] = None
        entry = entries.get(module_name)
        entry_cfg = getattr(entry, "config_path", None) if entry is not None else None
        if entry_cfg:
            candidate = Path(entry_cfg)
            if not candidate.is_absolute():
                candidate = root / candidate
            cfg_path = candidate
        else:
            cfg_path = project_paths.config_file(project, module_name)

        try:
            resolved = cfg_path.resolve()
        except OSError:
            resolved = cfg_path
        if resolved in seen:
            continue
        seen.add(resolved)
        tracked.append(TrackedFile(path=resolved, kind="module", label=module_name))

    return tracked


class ExternalChangeWatcher(QObject):
    """Monitors tracked project/module files for external disk modifications."""

    changes_detected = Signal(list)

    def __init__(self, parent: Optional[QObject] = None, debounce_ms: int = 400):
        super().__init__(parent)
        self._watcher = QFileSystemWatcher(self)
        self._watcher.directoryChanged.connect(self._on_fs_event)
        self._watcher.fileChanged.connect(self._on_fs_event)

        self._debounce_timer = QTimer(self)
        self._debounce_timer.setSingleShot(True)
        self._debounce_timer.setInterval(max(50, int(debounce_ms)))
        self._debounce_timer.timeout.connect(self._on_debounce_timeout)

        self._tracked: Dict[Path, TrackedFile] = {}
        self._snapshots: Dict[Path, FileSnapshot] = {}
        self._suspend_depth: int = 0

    @property
    def is_suspended(self) -> bool:
        return self._suspend_depth > 0

    @property
    def tracked_files(self) -> List[TrackedFile]:
        return list(self._tracked.values())

    def clear(self) -> None:
        """Stop watching all files and clear recorded snapshots."""
        self._debounce_timer.stop()
        dirs = self._watcher.directories()
        if dirs:
            self._watcher.removePaths(dirs)
        files = self._watcher.files()
        if files:
            self._watcher.removePaths(files)
        self._tracked.clear()
        self._snapshots.clear()

    def watch_project(self, project) -> None:
        """Replace tracked set with *project*'s `.dpa` and module config files."""
        self._set_tracked_files(resolve_project_tracked_files(project))

    def watch_single_file(self, file_path: Optional[Path]) -> None:
        """Replace tracked set with a single configuration value file."""
        if not file_path:
            self.clear()
            return
        p = Path(file_path).resolve()
        self._set_tracked_files(
            [TrackedFile(path=p, kind="single_value", label=p.name)]
        )

    def _set_tracked_files(self, files: Iterable[TrackedFile]) -> None:
        self.clear()
        for tf in files:
            self._tracked[tf.path] = tf
            self._snapshots[tf.path] = _take_snapshot(tf.path)
        self._arm_directory_watches()

    def _arm_directory_watches(self) -> None:
        wanted_dirs = {
            str(tf.path.parent)
            for tf in self._tracked.values()
            if tf.path.parent.is_dir()
        }
        current_dirs = set(self._watcher.directories())
        to_remove = sorted(current_dirs - wanted_dirs)
        to_add = sorted(wanted_dirs - current_dirs)
        if to_remove:
            self._watcher.removePaths(to_remove)
        if to_add:
            self._watcher.addPaths(to_add)

    @contextmanager
    def suspend(self, refresh_on_exit: bool = True) -> Iterator[None]:
        """Temporarily suppress external-change events during internal disk I/O."""
        self._suspend_depth += 1
        self._debounce_timer.stop()
        try:
            yield
        finally:
            self._suspend_depth = max(0, self._suspend_depth - 1)
            if self._suspend_depth == 0:
                self._debounce_timer.stop()
                if refresh_on_exit:
                    self.refresh_snapshots()

    def refresh_snapshots(self, paths: Optional[Iterable[Path]] = None) -> None:
        """Update stored snapshots to match the current disk state."""
        targets = self._resolve_targets(paths)
        for path in targets:
            if path in self._tracked:
                self._snapshots[path] = _take_snapshot(path)
        self._arm_directory_watches()

    def accept_current_state(self, paths: Optional[Iterable[Path]] = None) -> None:
        """Acknowledge current disk state so unchanged files won't re-alert."""
        self.refresh_snapshots(paths)

    def _resolve_targets(self, paths: Optional[Iterable[Path]]) -> List[Path]:
        if paths is None:
            return list(self._tracked.keys())
        resolved: List[Path] = []
        for p in paths:
            try:
                rp = Path(p).resolve()
            except OSError:
                rp = Path(p)
            if rp in self._tracked:
                resolved.append(rp)
        return resolved

    def _on_fs_event(self, _changed_path: str) -> None:
        if self._suspend_depth > 0 or not self._tracked:
            return
        self._debounce_timer.start()

    def _on_debounce_timeout(self) -> None:
        if self._suspend_depth > 0 or not self._tracked:
            return
        self.check_now(emit=True)

    def check_now(self, emit: bool = True) -> List[ExternalFileChange]:
        """Scan tracked files against recorded snapshots and return real changes.

        Does *not* automatically overwrite snapshots for genuinely changed files so
        repeated checks (e.g. before save) continue to see unresolved conflicts
        until ``accept_current_state()`` or reload runs.
        """
        if not self._tracked:
            return []

        self._arm_directory_watches()
        changes: List[ExternalFileChange] = []

        for path, tf in self._tracked.items():
            prev = self._snapshots.get(path, FileSnapshot(exists=False))
            change, refreshed = self._compare_file(tf, prev)
            if refreshed is not None:
                self._snapshots[path] = refreshed
            if change is not None:
                changes.append(change)

        if emit and changes and self._suspend_depth == 0:
            self.changes_detected.emit(changes)
        return changes

    @staticmethod
    def _compare_file(
        tf: TrackedFile, prev: FileSnapshot
    ) -> Tuple[Optional[ExternalFileChange], Optional[FileSnapshot]]:
        """Compare current disk stat/hash against *prev*.

        Returns ``(change_or_none, metadata_refresh_or_none)``.
        """
        try:
            st = tf.path.stat()
            exists = tf.path.is_file()
        except OSError:
            exists = False
            st = None

        if not prev.exists and not exists:
            return None, None
        if prev.exists and not exists:
            return (
                ExternalFileChange(
                    path=tf.path, kind=tf.kind, label=tf.label, change_type="deleted"
                ),
                None,
            )
        if not prev.exists and exists:
            return (
                ExternalFileChange(
                    path=tf.path, kind=tf.kind, label=tf.label, change_type="created"
                ),
                None,
            )

        assert st is not None
        if st.st_mtime_ns == prev.mtime_ns and st.st_size == prev.size:
            return None, None

        new_hash = _compute_sha256(tf.path)
        if new_hash is not None and prev.sha256 is not None and new_hash == prev.sha256:
            # File was touched or rewritten with identical bytes: quietly sync stat.
            return (
                None,
                FileSnapshot(
                    exists=True,
                    mtime_ns=st.st_mtime_ns,
                    size=st.st_size,
                    sha256=new_hash,
                ),
            )

        return (
            ExternalFileChange(
                path=tf.path, kind=tf.kind, label=tf.label, change_type="modified"
            ),
            None,
        )
