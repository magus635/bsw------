"""Tests for P1 UI upgrades: multi-tab editors, embedded dialogs, InputFiles, Domains, Gen Result."""

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QLabel, QMessageBox, QPlainTextEdit, QTabBar

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucContainerDef, EcucModuleDef
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.widgets.davinci_tree_view import DaVinciTreeView
from autosar_configurator.ui.widgets.domain_navigator import (
    AUTOSAR_DOMAINS,
    DomainNavigatorWidget,
    domain_for_module,
)
from autosar_configurator.ui.widgets.generation_result_view import GenerationResultWidget
from autosar_configurator.ui.widgets.input_files_view import InputFilesView


def _make_win(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "p1_settings.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    return win


def _make_sample_project(tmp_path):
    dpa_path = tmp_path / "Demo.dpa"
    dpa_path.write_text("{}", encoding="utf-8")
    can_def_path = tmp_path / "Can_Def.arxml"
    can_def_path.write_text("<ARXML/>", encoding="utf-8")
    can_val_path = tmp_path / "Can_Val.arxml"
    can_val_path.write_text("<ARXML/>", encoding="utf-8")

    can_def = EcucModuleDef("Can", definition_ref="/V/Can")
    can_ctrl_def = EcucContainerDef("CanController", definition_ref="/V/Can/CanController")
    can_def.add_container(can_ctrl_def)
    can_mgr = ConfigurationManager(can_def)
    can_mgr.config_file = can_val_path
    can_cfg = EcucModuleConfiguration("Can", definition_ref="/V/Can")
    can_cfg.add_container(EcucContainerValue("CanController_0", can_ctrl_def.definition_ref, module_name="Can"))
    can_mgr.configuration = can_cfg

    os_def = EcucModuleDef("Os", definition_ref="/V/Os")
    os_mgr = ConfigurationManager(os_def)

    project = SimpleNamespace(
        name="Demo",
        version="1.0.0",
        author="QA",
        description="Sample",
        path=dpa_path,
        format_version=8,
        selected_chip=None,
        available_chips=[],
        eb_source_root=None,
        def_search_paths=[tmp_path],
        module_defs={"Can": can_def_path},
        packages={},
        module_managers={"Can": can_mgr, "Os": os_mgr},
        module_entries={},
        baselines={},
        external_models=None,
        module_libraries=[],
        memmap_linker_file=str(tmp_path / "missing.scat"),
        memmap_source_dirs=[],
        memmap_header_dirs=[],
        ecu_resources={},
        chip_database=None,
        chip_scan_dirs=[],
        chip_scan_keywords=[],
        diagnose_ecu_resources=lambda: None,
        chip_source=lambda: "library",
    )
    return project


def test_editor_tabs_lifecycle_and_basic_tab_non_closable(qtbot, tmp_path, monkeypatch):
    win = _make_win(qtbot, tmp_path, monkeypatch)
    assert win.editor_tabs.count() == 1
    assert win.editor_tabs.tabBar().tabButton(0, QTabBar.RightSide) is None

    # Tab 0 ignores close requests
    win._on_editor_tab_close_requested(0)
    assert win.editor_tabs.count() == 1

    # Open secondary tab and re-focus existing key
    closed_calls = []
    w1 = QLabel("Custom Tab")
    idx1 = win.open_editor_tab("custom_tab", "Custom", w1, meta_subtitle="Sub A", on_close=lambda: closed_calls.append(1))
    assert idx1 == 1
    assert win.editor_tabs.currentIndex() == 1
    assert "Sub A" in win.editor_meta_subtitle.text()

    idx_again = win.open_editor_tab("custom_tab", "Custom", QLabel("Ignored"), meta_subtitle="Sub B")
    assert idx_again == 1
    assert win.editor_tabs.count() == 2

    # Closing via tabBar triggers on_close and removes tab
    win._on_editor_tab_close_requested(1)
    assert closed_calls == [1]
    assert win.editor_tabs.count() == 1


def test_input_files_view_and_main_window_tab(qtbot, tmp_path, monkeypatch):
    win = _make_win(qtbot, tmp_path, monkeypatch)
    proj = _make_sample_project(tmp_path)
    win.current_project = proj
    win._update_mode_actions()

    win.open_input_files_tab()
    assert "input_files" in win._open_editor_tabs
    view = win._open_editor_tabs["input_files"]
    assert isinstance(view, InputFilesView)
    assert view.tree.topLevelItemCount() >= 4

    view.filter_input.setText("Can_Def")
    assert view.tree.topLevelItemCount() == 1
    view.filter_input.clear()
    assert view.tree.topLevelItemCount() >= 4


def test_embedded_project_properties_and_memory_map_tabs(qtbot, tmp_path, monkeypatch):
    win = _make_win(qtbot, tmp_path, monkeypatch)
    proj = _make_sample_project(tmp_path)
    win.current_project = proj
    win._update_mode_actions()

    # MemoryMap embeds in editor_tabs and closes cleanly on tab close
    win._launch_memory_map()
    assert "wb_memmap" in win._open_editor_tabs
    idx_mem = win.editor_tabs.indexOf(win._open_editor_tabs["wb_memmap"])
    assert idx_mem >= 1
    win._on_editor_tab_close_requested(idx_mem)
    assert "wb_memmap" not in win._open_editor_tabs

    # ProjectSettings embeds in editor_tabs and updates project on accept()
    win.project_controller.show_project_properties()
    assert "project_settings" in win._open_editor_tabs
    dlg = win._open_editor_tabs["project_settings"]
    dlg.name_edit.setText("RenamedProj")
    dlg.accept()
    assert "project_settings" not in win._open_editor_tabs
    assert proj.name == "RenamedProj"


def test_domain_navigator_and_tree_apply_filter(qtbot, tmp_path):
    assert len(AUTOSAR_DOMAINS) == 11
    assert domain_for_module("Com") == "Communication"
    assert domain_for_module("Os") == "RuntimeSystem"
    assert domain_for_module("Can_30_Mcan") == "Communication"
    assert domain_for_module("CustomXyz") == "Other"

    proj = _make_sample_project(tmp_path)
    nav = DomainNavigatorWidget()
    qtbot.addWidget(nav)
    nav.refresh(proj)
    assert nav.tree.topLevelItemCount() >= 11

    picked_modules = []
    picked_editors = []
    nav.module_selected.connect(picked_modules.append)
    nav.editor_requested.connect(lambda ed, idx: picked_editors.append((ed, idx)))

    nav.filter_input.setText("Can")
    assert nav.tree.topLevelItemCount() >= 1
    nav.module_selected.emit("Can")
    assert picked_modules == ["Can"]

    # Tree filter by domain hides non-matching top-level modules without losing them
    tree = DaVinciTreeView()
    qtbot.addWidget(tree)
    tree.set_project(proj)
    assert tree.topLevelItemCount() == 2

    tree.apply_filter(keyword="", domain="Communication")
    hidden_map = {tree.topLevelItem(i).text(0): tree.topLevelItem(i).isHidden() for i in range(2)}
    assert any("Can" in k and not v for k, v in hidden_map.items())
    assert any("Os" in k and v for k, v in hidden_map.items())

    tree.apply_filter(keyword="", domain="All")
    assert all(not tree.topLevelItem(i).isHidden() for i in range(2))


def test_generation_result_widget_and_preview_tab(qtbot, tmp_path, monkeypatch):
    win = _make_win(qtbot, tmp_path, monkeypatch)
    out_dir = tmp_path / "GenOut"
    can_dir = out_dir / "Can"
    can_dir.mkdir(parents=True)
    c_file = can_dir / "Can_Cfg.h"
    c_file.write_text("#define CAN_CFG_H 1\n", encoding="utf-8")

    win.update_generation_result(
        out_dir,
        generated=["Can"],
        skipped=[],
        failed=[],
        duration_s=1.25,
    )
    res_view: GenerationResultWidget = win.generation_result_view
    assert "Succeeded" in res_view.status_label.text()
    assert "1.25s" in res_view.metrics_label.text()
    assert res_view.file_tree.topLevelItemCount() == 1

    # Double-clicking artifact opens read-only preview tab
    top = res_view.file_tree.topLevelItem(0)
    child = top.child(0)
    res_view._on_item_double_clicked(child, 0)
    tab_key = f"gen_preview:{c_file}"
    assert tab_key in win._open_editor_tabs
    preview = win._open_editor_tabs[tab_key]
    assert isinstance(preview, QPlainTextEdit)
    assert preview.isReadOnly()
    assert "CAN_CFG_H" in preview.toPlainText()
