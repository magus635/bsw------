"""Rollback boundary for a DaVinci project import, including the final save."""

import copy
import logging
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

from . import project_paths


def check_destination(source: Path, destination: Path, *, merging: bool) -> None:
    """Check aliases before creating any files, including hard-linked DPAs."""
    source = source.resolve()
    if (destination.parent.resolve() == source.parent
            or destination.resolve() == source
            or (destination.exists() and destination.samefile(source))):
        raise ValueError(f"目标工程与源 DaVinci 工程冲突，请另选目录：{source}")
    if not merging and (destination.exists() or destination.is_symlink()):
        raise FileExistsError(f"目标工程已存在，请另选名称或打开已有工程后合并：{destination}")


def _working_state(project):
    # Preserve the project identity used by managers and callers. Isolate the
    # mutable graph, including unsaved values, rather than reloading from disk.
    memo = {id(project): project, id(project.chip_database): project.chip_database}
    for manager in project.module_managers.values():
        pending = list(manager.configuration.containers)
        while pending:
            container = pending.pop()
            for observer in vars(container).get("_observers", ()):
                memo[id(observer)] = observer
            pending.extend(container.sub_containers)
    return copy.deepcopy(vars(project), memo)


def _outputs(project, root):
    """Back up only writable import trees. Keep nested bases under their parent."""
    paths = {Path(project.path), project_paths.resolve(project, "history") / "reports"}
    paths.update(project_paths.resolve(project, key)
                 for key in ("config", "base", "system", "modules", "chips"))
    outputs = []
    for path in sorted(paths, key=lambda p: len(p.parts)):
        resolved = path.resolve()
        if resolved == root or not resolved.is_relative_to(root) or path.is_symlink():
            raise ValueError(f"导入目标必须位于工程目录内：{path}")
        if not any(resolved.is_relative_to(parent) for parent in outputs):
            outputs.append(resolved)
    return outputs


@contextmanager
def import_transaction(project, *, merging: bool):
    """Restore managed paths on exceptions, including partially completed saves.

    The backup lives on the same volume so restoration uses renames and does
    not require another full copy when a write fails for lack of disk space.
    """
    root = project_paths.project_root(project).resolve()
    outputs = _outputs(project, root)
    created = set()
    for path in [*outputs, *(project_paths.resolve(project, key).resolve()
                             for key in ("templates", "integration", "gen"))]:
        while path.is_relative_to(root) and not path.exists():
            created.add(path)
            path = path.parent
    original = vars(project)
    working = _working_state(project) if merging else original
    root.mkdir(parents=True, exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix=".davinci-import-", dir=root))
    cleanup = True
    try:
        for index, path in enumerate(outputs):
            saved = backup / str(index)
            if path.is_dir():
                shutil.copytree(path, saved, symlinks=True)
            elif path.is_file():
                shutil.copy2(path, saved)
        project.__dict__ = working
        try:
            yield
            # A retained, unloaded entry may be held by the UI. Keep its
            # identity if neither the import nor the save changed its data.
            for name, entry in original["module_entries"].items():
                if name not in project.module_managers and project.module_entries.get(name) == entry:
                    project.module_entries[name] = entry
        except BaseException:
            project.__dict__ = original
            # Never discard the recovery copy if restoration itself fails.
            cleanup = False
            try:
                for index, path in enumerate(outputs):
                    saved = backup / str(index)
                    if path.exists():
                        path.rename(backup / f"failed-{index}")
                    if saved.exists():
                        saved.rename(path)
            except OSError as exc:
                raise RuntimeError(f"工程回滚未完成，备份保留在 {backup}：{exc}") from exc
            cleanup = True
            raise
        else:
            created.clear()
    finally:
        if cleanup:
            try:
                shutil.rmtree(backup)
            except OSError as exc:
                logging.getLogger(__name__).warning("无法清理导入备份 %s: %s", backup, exc)
        for path in sorted(created, key=lambda p: -len(p.parts)):
            if path.is_dir():
                try:
                    path.rmdir()  # Only remove empty parents created for this import.
                except OSError:
                    pass
