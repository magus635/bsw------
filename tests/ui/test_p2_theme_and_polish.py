"""Tests for P2 UI upgrades: Light/Dark DaVinci theme system, 3-segment status bar, menu polish."""

from types import SimpleNamespace

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QFrame, QMessageBox

from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import CONFIGURATION_PHASES, DaVinciMainWindow
from autosar_configurator.ui.theme import build_stylesheet, get_theme_tokens, normalize_theme_name


def _make_win(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "p2_settings.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    return win, isolated_ini


def test_theme_tokens_and_stylesheet():
    assert normalize_theme_name("Dark") == "dark"
    assert normalize_theme_name("unknown") == "light"

    light = get_theme_tokens("light")
    dark = get_theme_tokens("dark")
    assert light["surface"] == "#ffffff"
    assert light["text"] == "#262626"
    assert dark["surface"] == "#262626"
    assert dark["cell_bg"] == "#2f2f2f"
    assert dark["header_bg"] == "#383d3f"
    assert dark["selection"] == "#494949"

    qss_dark = build_stylesheet("dark")
    assert "#262626" in qss_dark
    assert "#383d3f" in qss_dark
    assert "QPushButton#PhaseBadgeButton" in qss_dark


def test_main_window_theme_toggle_and_persistence(qtbot, tmp_path, monkeypatch):
    win, ini_path = _make_win(qtbot, tmp_path, monkeypatch)

    assert win._theme_name == "light"
    assert win.theme_light_action.isChecked() is True
    assert win.theme_dark_action.isChecked() is False
    assert "Dark" in win.theme_toggle_btn.text()

    win.theme_toggle_btn.click()
    assert win._theme_name == "dark"
    assert win.theme_dark_action.isChecked() is True
    assert "Light" in win.theme_toggle_btn.text()
    assert "#262626" in win.styleSheet()
    assert "#1e1e1e" in win.nav_bar.styleSheet()
    assert "#262626" in win.home_dashboard.styleSheet()
    assert QSettings(ini_path, QSettings.IniFormat).value("ui/theme") == "dark"

    # Second window restores persisted dark theme
    win2 = DaVinciMainWindow()
    qtbot.addWidget(win2)
    assert win2._theme_name == "dark"
    assert win2.theme_dark_action.isChecked() is True

    win.theme_light_action.trigger()
    assert win._theme_name == "light"
    assert win.theme_light_action.isChecked() is True


def test_statusbar_three_segments_and_phase_cycle(qtbot, tmp_path, monkeypatch):
    win, _ = _make_win(qtbot, tmp_path, monkeypatch)

    # Existing attributes preserved
    for attr in (
        "mode_label",
        "variant_label",
        "validation_status_label",
        "def_file_label",
        "value_file_label",
        "validation_label",
        "project_summary_label",
        "chip_status_label",
        "phase_cycle_btn",
    ):
        assert hasattr(win, attr)

    fake_mgr = lambda name: SimpleNamespace(
        module_def=SimpleNamespace(short_name=name, containers={}),
        configuration=SimpleNamespace(short_name=name, containers=[], is_modified=False),
    )
    proj = SimpleNamespace(
        name="TrimDemo",
        module_managers={"Can": fake_mgr("Can"), "Mcu": fake_mgr("Mcu")},
        selected_chip="THA6206_LFBGA292",
    )
    win.current_project = proj
    win._update_mode_actions()
    assert "TrimDemo" in win.project_summary_label.text()
    assert "2 Modules" in win.project_summary_label.text()
    assert "THA6206_LFBGA292" in win.chip_status_label.text()

    # Clicking phase button cycles through all 4 phases and wraps around
    assert win.phase_cycle_btn.text() == f"Phase: {CONFIGURATION_PHASES[0]}"
    for expected in CONFIGURATION_PHASES[1:] + (CONFIGURATION_PHASES[0],):
        win.phase_cycle_btn.click()
        assert win.phase_cycle_btn.text() == f"Phase: {expected}"


def test_menu_deduplication_and_theme_submenu(qtbot, tmp_path, monkeypatch):
    win, _ = _make_win(qtbot, tmp_path, monkeypatch)

    gen_actions = win.gen_menu.actions()
    assert win.generate_action in gen_actions
    assert win.rte_workbench_action not in gen_actions

    tools_actions = win.tools_menu.actions()
    assert win.rte_workbench_action in tools_actions
    assert win.hardware_mapping_action not in tools_actions

    wizards_actions = win.wizards_menu.actions()
    assert win.hardware_mapping_action in wizards_actions

    theme_actions = win.theme_menu.actions()
    assert win.theme_light_action in theme_actions
    assert win.theme_dark_action in theme_actions

    # ProblemsView toolbar uses objectName instead of hardcoded light inline QSS
    toolbar = win.problems_view.findChild(QFrame, "ProblemsToolbar")
    assert toolbar is not None
    assert "#f3f3f3" not in toolbar.styleSheet()
