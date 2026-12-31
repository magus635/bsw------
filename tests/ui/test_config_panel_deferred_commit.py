"""Parameter editors defer validation/commit until editing is finished."""
from unittest.mock import MagicMock

import pytest
from PySide6.QtWidgets import QLineEdit, QSpinBox

from autosar_configurator.core.model.configuration_model import EcucContainerValue
from autosar_configurator.core.model.definition_model import EcucParameterDef, EcucParameterType
from autosar_configurator.ui.widgets.davinci_config_panel import (
    DaVinciConfigPanel,
    ScientificDoubleSpinBox,
)


@pytest.fixture
def panel(qtbot):
    widget = DaVinciConfigPanel()
    qtbot.addWidget(widget)
    return widget


def _instance():
    return EcucContainerValue(short_name="Inst", definition_ref="/V/M/G")


def _param(param_type, **kw):
    kw.setdefault("definition_ref", "/V/M/G/P")
    kw.setdefault("lower_multiplicity", 0)
    return EcucParameterDef(short_name="P", param_type=param_type, **kw)


def test_string_lineedit_commits_only_on_editing_finished_and_dedups(panel):
    pdef = _param(EcucParameterType.STRING)
    editor = panel._create_parameter_editor("P", pdef, "initial", _instance())
    assert isinstance(editor, QLineEdit)

    mock_changed = MagicMock()
    panel._on_value_changed = mock_changed

    # Unmodified blur must not trigger a write/validation
    editor.editingFinished.emit()
    mock_changed.assert_not_called()

    # Typing intermediate text must not trigger commit
    editor.setText("a")
    editor.setText("ab")
    mock_changed.assert_not_called()

    # Pressing Enter / finishing edit commits once
    editor.editingFinished.emit()
    mock_changed.assert_called_once_with("P", "ab")

    # Subsequent blur after Enter with the same value must not duplicate
    editor.editingFinished.emit()
    mock_changed.assert_called_once_with("P", "ab")


def test_64bit_hex_lineedit_commits_only_on_editing_finished(panel):
    pdef = _param(
        EcucParameterType.INTEGER,
        min_value=0,
        max_value=18446744073709551615,
        display_format="HEX",
    )
    editor = panel._create_parameter_editor("P", pdef, 0x1000, _instance())
    assert isinstance(editor, QLineEdit)

    mock_changed = MagicMock()
    panel._on_value_changed = mock_changed

    editor.setText("0x")
    editor.setText("0x2000")
    mock_changed.assert_not_called()

    editor.editingFinished.emit()
    mock_changed.assert_called_once_with("P", "0x2000")

    editor.editingFinished.emit()
    mock_changed.assert_called_once_with("P", "0x2000")


def test_32bit_integer_spinbox_disables_keyboard_tracking(panel):
    pdef = _param(EcucParameterType.INTEGER, min_value=0, max_value=100)
    editor = panel._create_parameter_editor("P", pdef, 4, _instance())
    assert isinstance(editor, QSpinBox)
    assert editor.keyboardTracking() is False


def test_float_spinbox_disables_keyboard_tracking(panel):
    pdef = _param(EcucParameterType.FLOAT, min_value=0.0, max_value=100.0)
    editor = panel._create_parameter_editor("P", pdef, 1.5, _instance())
    assert isinstance(editor, ScientificDoubleSpinBox)
    assert editor.keyboardTracking() is False

