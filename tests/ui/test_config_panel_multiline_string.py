"""DaVinciConfigPanel shows and edits ECUC-MULTILINE-STRING parameters as multiline text."""
import pytest
from PySide6.QtWidgets import QLineEdit, QPlainTextEdit

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel


@pytest.fixture
def panel(qtbot):
    widget = DaVinciConfigPanel()
    qtbot.addWidget(widget)
    return widget


def _make_module():
    module_def = EcucModuleDef(short_name="vBRS", definition_ref="/MICROSAR/vBRS")
    container_def = EcucContainerDef(
        short_name="vBRSGeneral",
        definition_ref="/MICROSAR/vBRS/vBRSGeneral",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    container_def.add_parameter(
        EcucParameterDef(
            short_name="vBRSMakefileUserCode",
            param_type=EcucParameterType.MULTILINE_STRING,
            definition_ref="/MICROSAR/vBRS/vBRSGeneral/vBRSMakefileUserCode",
            lower_multiplicity=0,
            upper_multiplicity=1,
        )
    )
    container_def.add_parameter(
        EcucParameterDef(
            short_name="vBRSSingleLine",
            param_type=EcucParameterType.STRING,
            definition_ref="/MICROSAR/vBRS/vBRSGeneral/vBRSSingleLine",
            lower_multiplicity=0,
            upper_multiplicity=1,
        )
    )
    container_def.add_parameter(
        EcucParameterDef(
            short_name="vBRSCount",
            param_type=EcucParameterType.INTEGER,
            definition_ref="/MICROSAR/vBRS/vBRSGeneral/vBRSCount",
            lower_multiplicity=0,
            upper_multiplicity=1,
        )
    )
    module_def.add_container(container_def)
    return module_def, container_def


def test_multiline_param_uses_plain_text_edit_and_keeps_lines(panel):
    param_def = EcucParameterDef(
        short_name="vBRSMakefileUserCode",
        param_type=EcucParameterType.MULTILINE_STRING,
        definition_ref="/MICROSAR/vBRS/vBRSGeneral/vBRSMakefileUserCode",
    )
    two_lines = "CFLAGS += -DFOO\nLDFLAGS += --datacompressor=off"
    widget, getter, signal = panel._create_single_value_editor(
        "vBRSMakefileUserCode", param_def, two_lines
    )
    assert isinstance(widget, QPlainTextEdit)
    assert widget.toPlainText() == two_lines
    assert getter() == two_lines

    seen = []
    signal.connect(lambda *_: seen.append(getter()))
    widget.setPlainText("LINE1\nLINE2\nLINE3")
    assert seen and seen[-1] == "LINE1\nLINE2\nLINE3"


def test_panel_displays_and_edits_multiline_parameter_in_table(panel):
    module_def, container_def = _make_module()
    mgr = ConfigurationManager(module_def)
    inst = mgr.create_container_instance(container_def, instance_name="vBRSGeneral")
    mgr.set_parameter_value(inst, "vBRSMakefileUserCode", "A = 1\nB = 2")
    mgr.set_parameter_value(inst, "vBRSSingleLine", "single")

    panel.show_instance(inst, container_def, mgr)

    multi_editor = panel.params_table.cellWidget(0, 1)
    single_editor = panel.params_table.cellWidget(1, 1)
    assert isinstance(multi_editor, QPlainTextEdit)
    assert isinstance(single_editor, QLineEdit)
    assert multi_editor.toPlainText() == "A = 1\nB = 2"
    assert panel.params_table.rowHeight(0) >= 72

    emitted = []
    panel.parameter_changed.connect(lambda c, name, val: emitted.append((name, val)))
    multi_editor.setPlainText("X = 10\nY = 20")
    assert emitted and emitted[-1] == ("vBRSMakefileUserCode", "X = 10\nY = 20")


def test_string_type_filter_matches_both_string_and_multiline(panel):
    module_def, container_def = _make_module()
    mgr = ConfigurationManager(module_def)
    inst = mgr.create_container_instance(container_def, instance_name="vBRSGeneral")
    panel.show_instance(inst, container_def, mgr)

    panel.type_filter.setCurrentText("String")
    assert not panel.params_table.isRowHidden(0)  # MULTILINE_STRING
    assert not panel.params_table.isRowHidden(1)  # STRING
    assert panel.params_table.isRowHidden(2)      # INTEGER


def test_locked_multiline_editor_is_disabled(panel, monkeypatch):
    module_def, container_def = _make_module()
    mgr = ConfigurationManager(module_def)
    inst = mgr.create_container_instance(container_def, instance_name="vBRSGeneral")
    mgr.set_parameter_value(inst, "vBRSMakefileUserCode", "LOCKED_1\nLOCKED_2")

    monkeypatch.setattr(panel, "_lock_state", lambda name: "locked" if name == "vBRSMakefileUserCode" else None)
    panel.show_instance(inst, container_def, mgr)

    multi_editor = panel.params_table.cellWidget(0, 1)
    assert isinstance(multi_editor, QPlainTextEdit)
    assert not multi_editor.isEnabled()

