"""Unit tests for ExternalChangeWatcher and ProjectController external reload/save-guard."""
from __future__ import annotations

import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from PySide6.QtWidgets import QMessageBox

from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.external_change_watcher import (
    ExternalChangeWatcher,
    ExternalFileChange,
)


def _make_fake_project(tmp_path: Path):
    """Create a minimal on-disk project layout (.dpa + config/Can.arxml + config/Com.arxml)."""
    dpa = tmp_path / "Demo.dpa"
    cfg_dir = tmp_path / "config"
    cfg_dir.mkdir(parents=True, exist_ok=True)
    can_file = cfg_dir / "Can.arxml"
    com_file = cfg_dir / "Com.arxml"

    dpa.write_text('{"name": "Demo", "format_version": 8}', encoding="utf-8")
    can_file.write_text("<AUTOSAR><CAN>CAN_CONTROLLER_00</CAN></AUTOSAR>", encoding="utf-8")
    com_file.write_text("<AUTOSAR><COM>v1</COM></AUTOSAR>", encoding="utf-8")

    def _make_mgr(name: str, initial_text: str):
        cfg = SimpleNamespace(
            short_name=name,
            is_modified=False,
            variant_overrides={"VarA": {"/p": "1"}},
            raw_text=initial_text,
        )
        mgr = MagicMock()
        mgr.module_def = SimpleNamespace(short_name=name)
        mgr.configuration = cfg

        def _load(path: Path):
            new_cfg = SimpleNamespace(
                short_name=name,
                is_modified=False,
                variant_overrides={},
                raw_text=Path(path).read_text(encoding="utf-8"),
            )
            mgr.configuration = new_cfg

        mgr.load_configuration.side_effect = _load
        return mgr

    can_mgr = _make_mgr("Can", can_file.read_text(encoding="utf-8"))
    com_mgr = _make_mgr("Com", com_file.read_text(encoding="utf-8"))

    project = SimpleNamespace(
        name="Demo",
        path=dpa,
        format_version=8,
        eb_source_root=None,
        module_entries={
            "Can": SimpleNamespace(config_path="config/Can.arxml"),
            "Com": SimpleNamespace(config_path="config/Com.arxml"),
        },
        module_managers={"Can": can_mgr, "Com": com_mgr},
        resolve_all_references=MagicMock(),
        build_reverse_reference_index=MagicMock(),
    )
    return project, dpa, can_file, com_file


def _make_fake_window(project, watcher: ExternalChangeWatcher):
    ws = MagicMock()
    ws.current_project = project

    def _save():
        # Simulate save_project writing .dpa and modified modules
        project.path.write_text('{"name": "Demo", "saved": true}', encoding="utf-8")
        for name, mgr in project.module_managers.items():
            if mgr.configuration.is_modified:
                p = project.path.parent / project.module_entries[name].config_path
                p.write_text(f"<SAVED>{name}</SAVED>", encoding="utf-8")
                mgr.configuration.is_modified = False

    ws.save_project.side_effect = _save

    win = SimpleNamespace(
        current_project=project,
        current_project_file=project.path,
        current_value_file=None,
        config_manager=project.module_managers["Can"],
        workspace_manager=ws,
        external_change_watcher=watcher,
        undo_stack=MagicMock(),
        tree_view=MagicMock(),
        config_panel=MagicMock(),
        statusbar=MagicMock(),
        _has_unsaved_changes=False,
        _sync_embedded_workbenches_after_undo=MagicMock(),
        _update_window_title=MagicMock(),
        refresh_home_dashboard=MagicMock(),
        refresh_unresolved_references=MagicMock(),
        dep_graph_controller=SimpleNamespace(_update_dependency_graph_if_open=MagicMock()),
        log_workflow=MagicMock(),
    )
    return win


def test_watcher_detects_direct_and_atomic_rename_edits(qapp, tmp_path):
    project, _dpa, can_file, _com_file = _make_fake_project(tmp_path)
    watcher = ExternalChangeWatcher(debounce_ms=50)
    watcher.watch_project(project)

    assert watcher.check_now(emit=False) == []

    # Simulate atomic save (write temp + rename over target)
    tmp_write = can_file.with_suffix(".arxml.tmp")
    tmp_write.write_text("<AUTOSAR><CAN>CAN_CONTROLLER_02</CAN></AUTOSAR>", encoding="utf-8")
    os.replace(tmp_write, can_file)
    # Bump mtime explicitly in case filesystem has coarse granularity
    st = can_file.stat()
    os.utime(can_file, ns=(st.st_atime_ns, st.st_mtime_ns + 2_000_000_000))

    changes = watcher.check_now(emit=False)
    assert len(changes) == 1
    assert changes[0].kind == "module"
    assert changes[0].label == "Can"
    assert changes[0].change_type == "modified"
    assert changes[0].path == can_file.resolve()

    # Acknowledging current state clears subsequent alerts until next real edit
    watcher.accept_current_state([changes[0].path])
    assert watcher.check_now(emit=False) == []
    watcher.clear()


def test_watcher_ignores_noop_touch_and_suspended_self_writes(qapp, tmp_path):
    project, dpa, can_file, _com_file = _make_fake_project(tmp_path)
    watcher = ExternalChangeWatcher(debounce_ms=50)
    watcher.watch_project(project)

    # Touch with identical bytes -> should NOT trigger false positive
    st = can_file.stat()
    os.utime(can_file, ns=(st.st_atime_ns, st.st_mtime_ns + 5_000_000_000))
    assert watcher.check_now(emit=False) == []

    # Internal self-write inside suspend() -> should NOT trigger alert
    emitted = []
    watcher.changes_detected.connect(emitted.append)
    with watcher.suspend():
        can_file.write_text("<AUTOSAR><CAN>SELF_SAVED</CAN></AUTOSAR>", encoding="utf-8")
        dpa.write_text('{"name": "Demo", "format_version": 8, "v": 2}', encoding="utf-8")
        st2 = can_file.stat()
        os.utime(can_file, ns=(st2.st_atime_ns, st2.st_mtime_ns + 5_000_000_000))

    assert watcher.check_now(emit=True) == []
    assert emitted == []
    watcher.clear()


def test_partial_module_reload_updates_can_and_preserves_other_unsaved_module(qapp, tmp_path):
    project, _dpa, can_file, _com_file = _make_fake_project(tmp_path)
    watcher = ExternalChangeWatcher(debounce_ms=50)
    watcher.watch_project(project)
    win = _make_fake_window(project, watcher)
    ctrl = ProjectController(win)

    # Mark Com as modified in memory; edit Can externally on disk
    project.module_managers["Com"].configuration.is_modified = True
    can_file.write_text("<AUTOSAR><CAN>CAN_CONTROLLER_02</CAN></AUTOSAR>", encoding="utf-8")
    st = can_file.stat()
    os.utime(can_file, ns=(st.st_atime_ns, st.st_mtime_ns + 2_000_000_000))

    changes = watcher.check_now(emit=False)
    assert len(changes) == 1

    ok = ctrl._apply_external_reload(changes)
    assert ok is True
    # Can reloaded with new disk content and preserved .dpa variant_overrides
    assert "CAN_CONTROLLER_02" in project.module_managers["Can"].configuration.raw_text
    assert project.module_managers["Can"].configuration.variant_overrides == {"VarA": {"/p": "1"}}
    # Com was untouched and keeps its local unsaved edit
    assert project.module_managers["Com"].configuration.is_modified is True
    project.module_managers["Com"].load_configuration.assert_not_called()
    # UI refresh hooks fired
    win.undo_stack.clear.assert_called_once()
    project.resolve_all_references.assert_called_once_with(force=True)
    project.build_reverse_reference_index.assert_called_once()
    win.tree_view.set_project.assert_called_once_with(project)
    win.config_panel.clear.assert_called_once()
    win._sync_embedded_workbenches_after_undo.assert_called_once()
    # Snapshot accepted -> no lingering alert
    assert watcher.check_now(emit=False) == []
    watcher.clear()


def test_save_project_blocks_overwrite_when_external_edit_detected(qapp, tmp_path, monkeypatch):
    project, _dpa, can_file, _com_file = _make_fake_project(tmp_path)
    watcher = ExternalChangeWatcher(debounce_ms=50)
    watcher.watch_project(project)
    win = _make_fake_window(project, watcher)
    ctrl = ProjectController(win)

    # External tool edits Can.arxml on disk
    can_file.write_text("<AUTOSAR><CAN>EXTERNAL_CAN02</CAN></AUTOSAR>", encoding="utf-8")
    st = can_file.stat()
    os.utime(can_file, ns=(st.st_atime_ns, st.st_mtime_ns + 2_000_000_000))
    project.module_managers["Can"].configuration.is_modified = True

    # Simulate user clicking "重新加载磁盘更改（不覆盖）" (first button)
    class _FakeMsgBox:
        Warning = QMessageBox.Warning
        AcceptRole = QMessageBox.AcceptRole
        DestructiveRole = QMessageBox.DestructiveRole
        RejectRole = QMessageBox.RejectRole

        def __init__(self, _parent=None):
            self._buttons = []
            self._clicked = None

        def setIcon(self, _icon): pass
        def setWindowTitle(self, _t): pass
        def setText(self, _t): pass

        def addButton(self, text, role):
            btn = SimpleNamespace(text=text, role=role)
            self._buttons.append(btn)
            return btn

        def setDefaultButton(self, _btn): pass

        def exec(self):
            self._clicked = self._buttons[0]  # Reload instead of overwrite

        def clickedButton(self):
            return self._clicked

    monkeypatch.setattr(
        "autosar_configurator.ui.controllers.project_controller.QMessageBox",
        _FakeMsgBox,
    )

    ctrl.save_project()

    # save_project must NOT have overwritten disk; instead it reloaded Can from disk
    win.workspace_manager.save_project.assert_not_called()
    assert "EXTERNAL_CAN02" in can_file.read_text(encoding="utf-8")
    assert "EXTERNAL_CAN02" in project.module_managers["Can"].configuration.raw_text
    watcher.clear()


def test_save_project_self_write_does_not_retrigger_watcher(qapp, tmp_path):
    project, _dpa, can_file, _com_file = _make_fake_project(tmp_path)
    watcher = ExternalChangeWatcher(debounce_ms=50)
    watcher.watch_project(project)
    win = _make_fake_window(project, watcher)
    ctrl = ProjectController(win)

    project.module_managers["Can"].configuration.is_modified = True
    ctrl.save_project()

    win.workspace_manager.save_project.assert_called_once()
    assert "<SAVED>Can</SAVED>" in can_file.read_text(encoding="utf-8")
    assert watcher.check_now(emit=False) == []
    watcher.clear()
