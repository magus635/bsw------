"""Shared pytest fixtures for UI tests.

Isolates ``QSettings`` per test into a dedicated temp directory outside each
test's ``tmp_path`` so tests creating ``DaVinciMainWindow`` never auto-load the
developer's real ``last_project_path`` and never pollute host preferences or
test ``tmp_path`` directory listings.
"""
from __future__ import annotations

import pytest
from PySide6.QtCore import QSettings


@pytest.fixture(autouse=True)
def _isolate_ui_qsettings(tmp_path_factory, qapp):
    """Redirect QSettings to an isolated per-test INI directory and ensure QApplication exists."""
    prev_format = QSettings.defaultFormat()
    settings_dir = tmp_path_factory.mktemp("qsettings")
    QSettings.setDefaultFormat(QSettings.IniFormat)
    QSettings.setPath(QSettings.IniFormat, QSettings.UserScope, str(settings_dir))
    try:
        yield
    finally:
        QSettings.setDefaultFormat(prev_format)
