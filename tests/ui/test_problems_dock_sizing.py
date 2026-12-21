"""Regression tests for the Problems dock size/resize behaviour.

Bug report (2026-12-14): after running Validate the Problems panel could not be
resized.  The dock is created hidden and only revealed by validation; without
an explicit size Qt keeps the size hint (two or three table rows) and the
QMainWindow separator was an invisible 4px strip in both themes.  The fix:
  * a visible, larger QMainWindow separator in the stylesheet,
  * an explicit default height the first time the dock is shown.

Follow-up report (2026-12-14): while the dock was floating it resized freely,
but once docked it could only be dragged within a narrow band.  Root cause: the
left navigation rail is a column of twelve fixed 84x46 buttons, so its minimum
height is ~640px; as a direct child of the central widget that minimum became
the central widget's minimum, and QMainWindow clamps docked areas against it.
The rail now lives in a QScrollArea so its content height no longer dictates the
central minimum.

These tests pin every half of the fix without requiring real mouse input: they
assert the selectors exist in both themes, that the central minimum no longer
follows the rail, and that the dock area actually responds to programmatic
resize requests (the same code path the separator drag uses).
"""
from unittest.mock import MagicMock

from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QMessageBox

from autosar_configurator.ui.controllers.impact_problems_controller import (
    ImpactProblemsController,
)
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
from autosar_configurator.ui.theme import build_stylesheet


def test_stylesheet_declares_visible_mainwindow_separator():
    for theme_name in ("light", "dark"):
        qss = build_stylesheet(theme_name)
        assert "QMainWindow::separator" in qss
        assert "QMainWindow::separator:hover" in qss


def test_problems_dock_is_movable_and_resizable_content(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "dock_settings.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )

    win = DaVinciMainWindow()
    qtbot.addWidget(win)

    # Dock can be moved and floated again, so a misplaced panel can be dragged
    # back; the content minimum stays small enough not to lock the separator.
    from PySide6.QtWidgets import QDockWidget

    assert win.problems_dock.features() & QDockWidget.DockWidgetFeature.DockWidgetMovable
    assert win.problems_dock.features() & QDockWidget.DockWidgetFeature.DockWidgetFloatable
    assert win.problems_view.minimumSizeHint().height() <= 200


def test_problems_dock_height_responds_to_resize(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / "dock_resize.ini")
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.show()
    win.problems_dock.show()
    win.problems_dock.raise_()
    qtbot.wait(50)  # let the first-show sizing timer run

    # First show applies a readable default height instead of the bare size hint.
    assert win.problems_dock.height() >= 150

    # Growing then shrinking the dock area must both take effect; this is the
    # same resize path the separator drag drives.
    win.resizeDocks([win.problems_dock], [360], Qt.Vertical)
    qtbot.wait(20)
    grown = win.problems_dock.height()
    assert grown > 250

    win.resizeDocks([win.problems_dock], [140], Qt.Vertical)
    qtbot.wait(20)
    assert win.problems_dock.height() < grown


def test_default_height_helper_ignores_stub_window():
    """MagicMock-based controllers (other unit tests) must not crash the helper."""
    ctrl = ImpactProblemsController(MagicMock())
    ctrl._apply_problems_dock_default_height()  # no real dock -> no-op
    ctrl._on_problems_dock_visibility_changed(False)  # hidden -> no-op


def _build_da_vinci_window(qtbot, tmp_path, monkeypatch, settings_name):
    """Create a real main window with isolated settings and no auto-loading."""
    monkeypatch.setattr(ProjectController, "_auto_load_last_project", lambda self: None)
    monkeypatch.setattr(ProjectController, "_load_last_session", lambda self: None)
    monkeypatch.setattr(QMessageBox, "question", lambda *_a, **_kw: QMessageBox.Discard)
    isolated_ini = str(tmp_path / settings_name)
    monkeypatch.setattr(
        "autosar_configurator.ui.davinci_main_window.QSettings",
        lambda *_a, **_kw: QSettings(isolated_ini, QSettings.IniFormat),
    )
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    return win


def test_nav_rail_is_hosted_in_scroll_area(qtbot, tmp_path, monkeypatch):
    """The rail's 640px button column must not become the central minimum.

    QMainWindow clamps a docked area between the dock's minimum and the space
    left over after the central widget's minimum; a large central minimum is
    exactly what limited the Problems dock when it was docked.
    """
    win = _build_da_vinci_window(qtbot, tmp_path, monkeypatch, "dock_central_min.ini")

    assert win.nav_scroll.widget() is win.nav_bar
    rail_min = win.nav_bar.minimumSizeHint().height()
    central_min = win.centralWidget().minimumSizeHint().height()

    # The rail really is a tall stack of fixed-height buttons ...
    assert rail_min > 500
    # ... but it no longer dictates the central widget's minimum.
    assert central_min < rail_min
    assert central_min <= 320


def test_docked_problems_dock_grows_past_nav_rail_height(qtbot, tmp_path, monkeypatch):
    """Docked, the dock must be able to grow far past the rail's 640px clamp."""
    win = _build_da_vinci_window(qtbot, tmp_path, monkeypatch, "dock_grow.ini")
    win.resize(1400, 1000)
    win.show()
    win.problems_dock.show()
    win.problems_dock.raise_()
    qtbot.wait(50)

    win.resizeDocks([win.problems_dock], [620], Qt.Vertical)
    qtbot.wait(20)

    # With the old central minimum of ~640px this stayed below ~300px in a
    # 1000px-tall window, which is what "can only drag a little" meant.
    assert win.problems_dock.height() >= 450


def test_nav_visibility_toggle_hides_whole_rail_column(qtbot, tmp_path, monkeypatch):
    """Hiding the rail must remove the whole column, not just its buttons."""
    win = _build_da_vinci_window(qtbot, tmp_path, monkeypatch, "dock_nav_toggle.ini")

    win.toggle_nav_bar_action.setChecked(False)
    assert win.nav_scroll.isHidden()

    win.toggle_nav_bar_action.setChecked(True)
    assert not win.nav_scroll.isHidden()


def test_nav_rail_width_is_derived_not_hard_coded(qtbot, tmp_path, monkeypatch):
    """The rail width must be one constant plus the one scrollbar constant.

    Hard-coding 84 in the rail and 92 in the scroll area meant the two only
    matched while the stylesheet happened to use an 8px scrollbar.
    """
    from autosar_configurator.ui.theme import SCROLLBAR_THICKNESS, build_stylesheet
    from autosar_configurator.ui.widgets.navigation_bar import (
        NAV_RAIL_CONTENT_WIDTH,
        NavRailButton,
    )

    # The stylesheet reserves exactly the shared scrollbar thickness ...
    qss = build_stylesheet("light")
    vertical_block = qss.split("QScrollBar:vertical", 1)[1].split("}", 1)[0]
    horizontal_block = qss.split("QScrollBar:horizontal", 1)[1].split("}", 1)[0]
    assert f"width: {SCROLLBAR_THICKNESS}px" in vertical_block
    assert f"height: {SCROLLBAR_THICKNESS}px" in horizontal_block

    # ... and a button exactly fills the rail's content width.
    button = NavRailButton("home", "H", "主页")
    qtbot.addWidget(button)
    assert button.width() == NAV_RAIL_CONTENT_WIDTH

    # ... so the hosting scroll area is the sum of the two, not a magic number.
    win = _build_da_vinci_window(qtbot, tmp_path, monkeypatch, "nav_width_consts.ini")
    assert win.nav_scroll.width() == NAV_RAIL_CONTENT_WIDTH + SCROLLBAR_THICKNESS


def test_nav_rail_buttons_not_clipped_when_scrollbar_shows(qtbot, tmp_path, monkeypatch):
    """A visible scrollbar takes thickness from the viewport, never from buttons."""
    from autosar_configurator.ui.widgets.navigation_bar import NAV_RAIL_CONTENT_WIDTH

    win = _build_da_vinci_window(qtbot, tmp_path, monkeypatch, "nav_scrollbar.ini")
    win.resize(1000, 420)  # rail content is ~640px tall, so the scrollbar appears
    win.show()
    qtbot.wait(50)

    assert win.nav_scroll.verticalScrollBar().isVisible()
    assert win.nav_scroll.viewport().width() >= NAV_RAIL_CONTENT_WIDTH
