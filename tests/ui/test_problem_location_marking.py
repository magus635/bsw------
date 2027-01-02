"""Tests for marking the exact source of a validation finding in the UI."""

from unittest.mock import MagicMock

from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QTableWidgetItem

from autosar_configurator.core.validation_engine import (
    ValidationMessage,
    ValidationSeverity,
)
from autosar_configurator.ui.controllers.impact_problems_controller import (
    ImpactProblemsController,
)
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel
from autosar_configurator.ui.widgets.problems_view import ProblemsView


def _message(severity=ValidationSeverity.WARNING, culprit=None):
    return ValidationMessage(
        severity=severity,
        message="PduLengthTypeEnum shall be configured to UINT8.",
        rule_name="PduLengthTypeCapacity",
        container_path="/EcuC/EcucPduCollection",
        parameter_name="PduLengthTypeEnum",
        culprit_path=culprit,
    )


def test_culprit_is_shown_in_path_column(qtbot):
    view = ProblemsView()
    qtbot.addWidget(view)
    view.set_messages([_message(culprit="/EcuC/EcucPduCollection/Pdu_0.PduLength")])
    path_text = view.tree.topLevelItem(0).text(2)
    assert path_text.startswith("/EcuC/EcucPduCollection")
    assert path_text.endswith("/EcuC/EcucPduCollection/Pdu_0.PduLength")


def test_path_column_is_plain_without_culprit(qtbot):
    view = ProblemsView()
    qtbot.addWidget(view)
    view.set_messages([_message()])
    assert view.tree.topLevelItem(0).text(2) == "/EcuC/EcucPduCollection"


def test_location_columns_are_colored_by_severity(qtbot):
    view = ProblemsView()
    qtbot.addWidget(view)
    view.set_messages([_message(ValidationSeverity.ERROR), _message(ValidationSeverity.WARNING)])
    error_item, warning_item = view.tree.topLevelItem(0), view.tree.topLevelItem(1)
    assert error_item.foreground(1).color().name() == "#ff0000"
    assert warning_item.foreground(2).color().name() == "#ffa500"
    assert error_item.font(2).bold()
    assert error_item.background(2).color().alpha() > 0


def test_info_rows_keep_default_location_style(qtbot):
    view = ProblemsView()
    qtbot.addWidget(view)
    view.set_messages([_message(ValidationSeverity.INFO)])
    assert not view.tree.topLevelItem(0).font(1).bold()


def test_highlight_parameter_marks_only_matching_row(qtbot):
    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.params_table.setRowCount(2)
    for row, name in enumerate(("PduIdTypeEnum", "PduLengthTypeEnum")):
        item = QTableWidgetItem(name)
        item.setData(256, name)  # Qt.UserRole
        panel.params_table.setItem(row, 0, item)

    assert panel.highlight_parameter("PduLengthTypeEnum") is True
    marked = panel.params_table.item(1, 0)
    untouched = panel.params_table.item(0, 0)
    assert marked.background().color().red() > 150
    assert marked.font().bold()
    assert not untouched.font().bold()


def test_highlight_parameter_unknown_name_returns_false(qtbot):
    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    assert panel.highlight_parameter("Missing") is False
    assert panel.highlight_parameter("") is False


def _controller():
    win = MagicMock()
    win.config_panel = MagicMock()
    controller = ImpactProblemsController.__new__(ImpactProblemsController)
    controller.win = win
    return controller, win


def test_item_request_highlights_parameter_in_config_panel():
    controller, win = _controller()
    controller._on_problems_item_requested("/EcuC/EcucPduCollection", "PduLengthTypeEnum")
    win.tree_view.select_item_by_path.assert_called_once_with("/EcuC/EcucPduCollection")
    win.config_panel.highlight_parameter.assert_called_once_with("PduLengthTypeEnum")


def test_culprit_request_splits_container_and_parameter():
    controller, win = _controller()
    controller._on_problem_culprit_requested("/EcuC/EcucPduCollection/Pdu_0.PduLength")
    win.tree_view.select_item_by_path.assert_called_once_with("/EcuC/EcucPduCollection/Pdu_0")
    win.config_panel.highlight_parameter.assert_called_once_with("PduLength")


def test_culprit_context_menu_emits_culprit_signal(qtbot, monkeypatch):
    from PySide6.QtWidgets import QMenu
    import autosar_configurator.ui.widgets.problems_view as problems_view_mod

    view = ProblemsView()
    qtbot.addWidget(view)
    msg = _message(culprit="/EcuC/EcucPduCollection/Pdu_0.PduLength")
    view.set_messages([msg])
    received = []
    view.culprit_requested.connect(received.append)

    captured = {}

    class _FakeMenu(QMenu):
        def exec(self, *_args):
            captured["actions"] = self.actions()
            captured["actions"][0].trigger()
            return captured["actions"][0]

    monkeypatch.setattr(problems_view_mod, "QMenu", _FakeMenu)
    monkeypatch.setattr(view.tree, "itemAt", lambda _pos: view.tree.topLevelItem(0))
    view._show_context_menu(QPoint(0, 0))
    assert received == ["/EcuC/EcucPduCollection/Pdu_0.PduLength"]
