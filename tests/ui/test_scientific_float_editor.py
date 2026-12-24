"""Tests for ScientificDoubleSpinBox precision and scientific-notation input."""
import pytest
from PySide6.QtGui import QValidator
from PySide6.QtWidgets import QDoubleSpinBox

from autosar_configurator.core.model.definition_model import (
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.ui.widgets.davinci_config_panel import (
    DaVinciConfigPanel,
    ScientificDoubleSpinBox,
)

UNSET = "(未配置)"


@pytest.fixture
def panel(qtbot):
    widget = DaVinciConfigPanel()
    qtbot.addWidget(widget)
    return widget


def _float_param(min_value=0.0, max_value=65535.0, required=True):
    return EcucParameterDef(
        short_name="PwmPeriodDefault",
        param_type=EcucParameterType.FLOAT,
        definition_ref="/THA6_AS440_FuSa/Pwm/PwmChannelConfigSet/PwmChannel/PwmPeriodDefault",
        lower_multiplicity=1 if required else 0,
        min_value=min_value,
        max_value=max_value,
    )


def test_small_scientific_float_display_and_roundtrip(panel):
    spin, getter, _ = panel._create_single_value_editor(
        "PwmPeriodDefault", _float_param(), 5.001e-05
    )
    assert isinstance(spin, QDoubleSpinBox)
    assert isinstance(spin, ScientificDoubleSpinBox)
    assert spin.text() == "5.001e-05"
    assert spin.text() != "0.0001"
    assert getter() == pytest.approx(5.001e-05, rel=1e-12)


@pytest.mark.parametrize(
    "text,expected_state",
    [
        ("5.001e-05", QValidator.Acceptable),
        ("5.001E-5", QValidator.Acceptable),
        ("0.00005001", QValidator.Acceptable),
        ("1e2", QValidator.Acceptable),
        ("5.001e", QValidator.Intermediate),
        ("5.001e-", QValidator.Intermediate),
        (".", QValidator.Intermediate),
        ("", QValidator.Intermediate),
        ("1e8", QValidator.Intermediate),  # above max 65535, allowed while typing
        ("abc", QValidator.Invalid),
        ("nan", QValidator.Invalid),
        ("inf", QValidator.Invalid),
        ("e-5", QValidator.Invalid),
        ("-1", QValidator.Invalid),  # negative rejected when min >= 0
    ],
)
def test_validate_scientific_inputs(panel, text, expected_state):
    spin, _, _ = panel._create_single_value_editor(
        "PwmPeriodDefault", _float_param(min_value=0.0, max_value=65535.0), 0.0
    )
    state, _, _ = spin.validate(text, len(text))
    assert state == expected_state


def test_value_from_text_and_fixup_clamping(panel):
    spin, _, _ = panel._create_single_value_editor(
        "PwmPeriodDefault", _float_param(min_value=0.0, max_value=65535.0), 1.0
    )
    assert spin.valueFromText("5.001e-05") == pytest.approx(5.001e-05, rel=1e-12)
    assert spin.valueFromText("5.001E-5") == pytest.approx(5.001e-05, rel=1e-12)
    assert spin.valueFromText("1.0E8") == pytest.approx(1.0e8, rel=1e-12)
    assert spin.fixup("1.0E8") == "65535"
    assert spin.fixup("-5") == "0"
    assert spin.fixup("not-a-number") == "1"


def test_unbounded_float_supports_large_scientific_values(panel):
    spin, getter, _ = panel._create_single_value_editor(
        "CmuClockReferencePointFrequency",
        _float_param(min_value=None, max_value=None),
        1.0e8,
    )
    assert spin.text() == "100000000"
    assert getter() == pytest.approx(1.0e8, rel=1e-12)
    assert spin.validate("-5.001e-05", 10)[0] == QValidator.Acceptable


def test_unset_scientific_float_preserved(panel):
    spin, getter, _ = panel._create_single_value_editor(
        "PwmPeriodDefault", _float_param(min_value=0.0, max_value=5.0), None
    )
    assert isinstance(spin, QDoubleSpinBox)
    assert spin.text() == UNSET
    assert getter() == UNSET
    assert spin.validate(UNSET, len(UNSET))[0] == QValidator.Acceptable
    assert spin.fixup(UNSET) == UNSET
    spin.setValue(5.001e-05)
    assert spin.text() == "5.001e-05"
    assert getter() == pytest.approx(5.001e-05, rel=1e-12)
