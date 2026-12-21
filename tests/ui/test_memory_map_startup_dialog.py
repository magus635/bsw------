"""Startup settings use the same layout session as the linker preview."""
from copy import deepcopy

import pytest
from PySide6.QtWidgets import QDialog

from autosar_configurator.core.memmap import config as mm
from autosar_configurator.core.memmap.session import LayoutSession
from autosar_configurator.ui.dialogs.memory_map_startup_dialog import StartupSettingsDialog
from tests.core.test_vlinkgen_init_tables import _tha6206_chip_windows, _tha6206_config
from tests.ui.test_memory_map_config_tab import _open, _project, no_question  # noqa: F401


def _choose(combo, value):
    index = combo.findData(value) if value is not None else 0
    assert index >= 0
    combo.setCurrentIndex(index)


def test_startup_settings_saved_in_existing_session(qtbot, tmp_path, no_question, monkeypatch):
    project = _project(tmp_path)
    tab = _open(qtbot, tmp_path, _tha6206_chip_windows(), project).config_tab
    tab.session.config = _tha6206_config()
    tab.session.config.options["preserve"] = "untouched"
    tab.session.dirty = False

    def edit(dialog):
        dialog.mode_size.setText("0x40")
        dialog.margin.setText("128")
        assert "512 字节" in dialog.minimum.text()
        dialog._add_core(9)
        _choose(dialog.mapping.cellWidget(dialog.core_rows[1], 1), "STACK_C0")
        _choose(dialog.mapping.cellWidget(dialog.core_rows[0], 1), "STACK_C1")
        _choose(dialog.mapping.cellWidget(dialog.core_rows[9], 2), "INT_VECTOR_TABLE")
        row = next(i for i in range(dialog.regions.rowCount())
                   if dialog.regions.item(i, 0).text() == "UNDEFINE_RAM_DATA")
        dialog.regions.cellWidget(row, 1).setText("0")
        _choose(dialog.regions.cellWidget(row, 2), "TWO")
        _choose(dialog.regions.cellWidget(row, 3), 0)
        dialog.target.setText("arm-arm-none-eabi")
        dialog.march.setText("armv8-r")
        dialog.accept()
        return dialog.result()

    monkeypatch.setattr(StartupSettingsDialog, "exec", edit)
    tab.startup_button.click()
    assert tab.session.dirty and not mm.config_path(tmp_path).exists()
    assert tab.save()
    config = LayoutSession.open(project).config
    assert config.options["preserve"] == "untouched"
    assert mm.startup_stack_min_size(config) == 512
    assert mm.startup_stack_regions(config, [0, 1]) == {0: "STACK_C1", 1: "STACK_C0"}
    assert mm.vector_region_for(config, 9) == "INT_VECTOR_TABLE"
    region = config.region("UNDEFINE_RAM_DATA")
    assert (region.owner_core, region.init_stage, region.init_alignment) == (0, "TWO", 0)
    assert mm.ads_preprocessor(config) == ("arm-arm-none-eabi", "armv8-r")
    reopened = StartupSettingsDialog(config, _tha6206_chip_windows())
    qtbot.addWidget(reopened)
    reopened.accept()
    assert reopened.result() == QDialog.DialogCode.Accepted and not reopened.changed


@pytest.mark.parametrize("error_tab", [0, 1, 2])
def test_startup_settings_error_and_cancel_are_atomic(qtbot, error_tab):
    config = _tha6206_config()
    before = deepcopy(config)
    dialog = StartupSettingsDialog(config, _tha6206_chip_windows())
    qtbot.addWidget(dialog)
    dialog.margin.setText("300")
    if error_tab == 0:
        _choose(dialog.mapping.cellWidget(dialog.core_rows[1], 1), "STACK_C0")
    elif error_tab == 1:
        dialog.regions.cellWidget(0, 1).setText("-2")
    else:
        dialog.target.setText("bad target")
    dialog.accept()
    assert dialog.error.text() and dialog.tabs.currentIndex() == error_tab
    assert config == before and not dialog.changed
    dialog.reject()
    assert config == before


def test_startup_settings_restore_inherited_values(qtbot):
    config = _tha6206_config()
    config.options.update(mode_stack_size=72, startup_stack_margin=100, ads_march="armv8-r",
                          vector_regions={"9": "INT_VECTOR_TABLE"}, startup_stack_regions={"1": "STACK_C1"})
    config.set_owner_core("EX_CODE", 2)
    config.set_init_stage("EX_CODE", "TWO")
    config.set_init_alignment("EX_CODE", 4)
    dialog = StartupSettingsDialog(config, [])
    qtbot.addWidget(dialog)
    dialog.mode_size.clear()
    dialog.margin.clear()
    dialog.march.clear()
    _choose(dialog.mapping.cellWidget(dialog.core_rows[1], 1), None)
    _choose(dialog.mapping.cellWidget(dialog.core_rows[9], 2), None)
    row = next(i for i in range(dialog.regions.rowCount()) if dialog.regions.item(i, 0).text() == "EX_CODE")
    dialog.regions.cellWidget(row, 1).clear()
    _choose(dialog.regions.cellWidget(row, 2), None)
    _choose(dialog.regions.cellWidget(row, 3), None)
    dialog.accept()
    assert config == _tha6206_config()
