"""Regression tests for immediate revalidation after edit and clearing red parameter highlights."""

from pathlib import Path
from unittest.mock import MagicMock

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QUndoStack
from PySide6.QtWidgets import QApplication, QDockWidget, QLabel, QMainWindow

from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.core.validation_engine import (
    ValidationMessage,
    ValidationSeverity,
)
from autosar_configurator.core.workspace_manager import WorkspaceProject
from autosar_configurator.ui.controllers.edit_controller import EditController
from autosar_configurator.ui.controllers.validation_controller import ValidationController
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel
from autosar_configurator.ui.widgets.problems_view import ProblemsView


def _build_ecuc_project(pdu_length_type: str = "UINT32", pdu_length: int = 512):
    """Build an EcuC project where PduLengthTypeEnum triggers a capacity warning by default."""
    project = WorkspaceProject("StartApplication5")

    ecuc_def = EcucModuleDef("EcuC", definition_ref="/MICROSAR/EcuC")
    coll_def = EcucContainerDef(
        "EcucPduCollection",
        definition_ref="/MICROSAR/EcuC/EcucPduCollection",
        lower_multiplicity=0,
        upper_multiplicity=1,
    )
    coll_def.add_parameter(
        EcucParameterDef(
            "PduIdTypeEnum",
            EcucParameterType.ENUMERATION,
            literals=["UINT8", "UINT16"],
            default_value="UINT8",
            definition_ref="/MICROSAR/EcuC/EcucPduCollection/PduIdTypeEnum",
            lower_multiplicity=1,
            upper_multiplicity=1,
        )
    )
    coll_def.add_parameter(
        EcucParameterDef(
            "PduLengthTypeEnum",
            EcucParameterType.ENUMERATION,
            literals=["UINT8", "UINT16", "UINT32"],
            default_value="UINT8",
            definition_ref="/MICROSAR/EcuC/EcucPduCollection/PduLengthTypeEnum",
            lower_multiplicity=1,
            upper_multiplicity=1,
        )
    )
    pdu_def = EcucContainerDef(
        "Pdu",
        definition_ref="/MICROSAR/EcuC/EcucPduCollection/Pdu",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    pdu_def.add_parameter(
        EcucParameterDef(
            "PduLength",
            EcucParameterType.INTEGER,
            min_value=0,
            max_value=4294967295,
            default_value=0,
            definition_ref="/MICROSAR/EcuC/EcucPduCollection/Pdu/PduLength",
            lower_multiplicity=1,
            upper_multiplicity=1,
        )
    )
    coll_def.add_sub_container(pdu_def)
    ecuc_def.add_container(coll_def)

    ecuc_mgr = project.add_module(ecuc_def, Path("EcuC.arxml"))
    coll = ecuc_mgr.create_container_instance(coll_def, instance_name="EcucPduCollection")
    coll.set_parameter_value(
        "PduIdTypeEnum", "UINT8", "/MICROSAR/EcuC/EcucPduCollection/PduIdTypeEnum"
    )
    coll.set_parameter_value(
        "PduLengthTypeEnum",
        pdu_length_type,
        "/MICROSAR/EcuC/EcucPduCollection/PduLengthTypeEnum",
    )
    pdu = ecuc_mgr.create_container_instance(pdu_def, parent=coll, instance_name="MCU_Fault_Tx")
    pdu.set_parameter_value(
        "PduLength", pdu_length, "/MICROSAR/EcuC/EcucPduCollection/Pdu/PduLength"
    )

    return project, ecuc_mgr, coll, coll_def, pdu, pdu_def


class _HarnessWindow(QMainWindow):
    """Minimal real QMainWindow wiring EditController, ValidationController, ConfigPanel, and ProblemsDock."""

    def __init__(self, project, config_manager):
        super().__init__()
        self.current_project = project
        self.config_manager = config_manager
        self.undo_stack = QUndoStack(self)
        self._has_unsaved_changes = False
        self._validation_counts = None
        self.statusbar = self.statusBar()
        self.validation_status_label = QLabel()
        self.tree_view = MagicMock()
        self.dep_graph_controller = MagicMock()

        self.config_panel = DaVinciConfigPanel(self)
        self.setCentralWidget(self.config_panel)

        self.problems_dock = QDockWidget("Problems", self)
        self.problems_view = ProblemsView(self)
        self.problems_dock.setWidget(self.problems_view)
        self.addDockWidget(Qt.BottomDockWidgetArea, self.problems_dock)
        self.problems_dock.hide()

        self.validation_controller = ValidationController(self)
        self.edit_controller = EditController(self)

        self.config_panel.parameter_changed.connect(
            self.edit_controller.handle_parameter_change
        )

    def update_validation_badge(self, error_count: int, warning_count: int):
        self._validation_counts = (error_count, warning_count)


def _find_param_name_item(panel: DaVinciConfigPanel, param_name: str):
    for row in range(panel.params_table.rowCount()):
        item = panel.params_table.item(row, 0)
        if item is not None and item.data(Qt.UserRole) == param_name:
            return item
    return None


def _is_marked_error(item) -> bool:
    bg = item.data(Qt.BackgroundRole)
    return bg is not None and bg.color().red() >= 180 and bg.color().green() <= 80


def _is_marked_warning(item) -> bool:
    bg = item.data(Qt.BackgroundRole)
    return (
        bg is not None
        and bg.color().red() >= 180
        and 90 <= bg.color().green() <= 160
        and bg.color().blue() <= 60
    )


def _is_marked(item) -> bool:
    return _is_marked_error(item) or _is_marked_warning(item)


def test_edit_after_warning_revalidates_immediately_and_clears_red_highlight(qtbot):
    """Fixing a warned parameter must immediately revalidate and clear the red highlight."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    # Initial validation surfaces the PduLengthTypeCapacity warning.
    win.validation_controller.validate_configuration()
    assert win.problems_dock.isVisible()
    assert any(
        m.rule_name == "PduLengthTypeCapacity" and m.severity == ValidationSeverity.WARNING
        for m in win.problems_view.messages
    )

    # User navigates from Problems view to PduLengthTypeEnum, marking it with warning color.
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    assert win.config_panel.highlight_parameter("PduLengthTypeEnum") is True
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert _is_marked_warning(name_item)
    assert name_item.font().bold()

    # User changes PduLengthTypeEnum to UINT16 (valid for max PduLength=512).
    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT16")
    QApplication.processEvents()

    # Warning must be gone immediately and highlight removed.
    assert not any(
        m.rule_name == "PduLengthTypeCapacity" for m in win.problems_view.messages
    )
    assert win._validation_counts == (0, 0)
    assert not _is_marked(name_item)
    assert not name_item.font().bold()
    assert not name_item.toolTip().startswith("校验问题定位：")


def test_edit_to_still_invalid_value_turns_red_on_error(qtbot):
    """Changing a warned parameter into an error must immediately update Problems and switch highlight to red."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    win.config_panel.highlight_parameter("PduLengthTypeEnum")
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert _is_marked_warning(name_item)

    # UINT8 is too small for PduLength=512 -> ERROR on PduLengthTypeEnum.
    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT8")
    QApplication.processEvents()

    assert any(
        m.rule_name == "PduLengthTypeCapacity" and m.severity == ValidationSeverity.ERROR
        for m in win.problems_view.messages
    )
    assert _is_marked_error(name_item)
    assert name_item.font().bold()


def test_culprit_highlight_clears_when_culprit_parameter_fixed(qtbot):
    """Jumping to a culprit parameter (PduLength) and fixing it must also clear its highlight."""
    project, ecuc_mgr, _, _, pdu, pdu_def = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(pdu, pdu_def, ecuc_mgr, project)
    assert win.config_panel.highlight_parameter("PduLength") is True
    name_item = _find_param_name_item(win.config_panel, "PduLength")
    assert _is_marked_warning(name_item)

    # Raising PduLength to 70000 makes UINT32 the recommended type -> warning disappears.
    win.edit_controller.handle_parameter_change(pdu, "PduLength", 70000)
    QApplication.processEvents()

    assert not any(
        m.rule_name == "PduLengthTypeCapacity" for m in win.problems_view.messages
    )
    assert not _is_marked(name_item)


def test_edit_with_hidden_problems_dock_still_validates_silently_and_clears_highlight(qtbot):
    """When Problems dock was closed after jumping to a warning, editing still revalidates without reopening the dock."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    win.config_panel.highlight_parameter("PduLengthTypeEnum")
    win.problems_dock.hide()
    assert not win.problems_dock.isVisible()

    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT16")
    QApplication.processEvents()

    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert not _is_marked(name_item)
    assert win._validation_counts == (0, 0)
    assert not win.problems_dock.isVisible()


def test_clear_highlight_restores_original_deprecated_row_style(qtbot):
    """Clearing a highlight must restore pre-existing styling (such as deprecated gray background/text)."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    coll_def.parameters["PduLengthTypeEnum"].description = "Deprecated parameter."

    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.show_instance(coll, coll_def, ecuc_mgr, project)

    name_item = _find_param_name_item(panel, "PduLengthTypeEnum")
    orig_bg = name_item.background().color().name()
    orig_fg = name_item.foreground().color().name()
    orig_tip = name_item.toolTip()
    assert orig_bg == QColor("#CCCCCC").name()

    # Highlight twice to ensure repeated calls do not clobber original state or duplicate tooltip.
    panel.highlight_parameter("PduLengthTypeEnum")
    panel.highlight_parameter("PduLengthTypeEnum")
    assert _is_marked_error(name_item)
    assert name_item.toolTip().count("校验问题定位：") == 1

    panel.sync_validation_highlights([])
    assert name_item.background().color().name() == orig_bg
    assert name_item.foreground().color().name() == orig_fg
    assert name_item.toolTip() == orig_tip
    assert not name_item.font().bold()


def test_single_module_validation_syncs_config_panel_highlights(qtbot):
    """Single-module validation must also clear resolved highlights on config_panel."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(None, ecuc_mgr)
    qtbot.addWidget(win)

    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, None)
    win.config_panel.highlight_parameter("PduLengthTypeEnum")
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert _is_marked_error(name_item)

    win.validation_controller.validate_configuration()
    assert not _is_marked(name_item)


def test_sync_validation_highlights_matches_active_ecuc_prefixed_paths(qtbot):
    """Path matching must normalize /ActiveEcuC/... prefixes against container.get_path()."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.show_instance(coll, coll_def, ecuc_mgr, project)
    panel.highlight_parameter("PduLengthTypeEnum")
    name_item = _find_param_name_item(panel, "PduLengthTypeEnum")

    msg = ValidationMessage(
        severity=ValidationSeverity.WARNING,
        message="Still warning",
        rule_name="PduLengthTypeCapacity",
        container_path="/ActiveEcuC/EcuC/EcucPduCollection",
        parameter_name="PduLengthTypeEnum",
    )
    panel.sync_validation_highlights([msg])
    assert _is_marked_warning(name_item)

    panel.sync_validation_highlights([])
    assert not _is_marked(name_item)


def test_combobox_user_selection_immediately_clears_warning_and_highlight(qtbot):
    """Changing the real QComboBox cell widget in DaVinciConfigPanel must revalidate and clear the highlight."""
    from PySide6.QtWidgets import QComboBox

    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    assert win.config_panel.highlight_parameter("PduLengthTypeEnum") is True

    # Sort table descending so row index moves, verifying row lookup is sort-safe.
    win.config_panel.params_table.sortItems(0, Qt.DescendingOrder)
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    row = name_item.row()
    combo = win.config_panel.params_table.cellWidget(row, 1)
    assert isinstance(combo, QComboBox)
    assert _is_marked_warning(name_item)

    combo.setCurrentText("UINT16")
    QApplication.processEvents()

    assert not any(
        m.rule_name == "PduLengthTypeCapacity" for m in win.problems_view.messages
    )
    assert not _is_marked(name_item)


def test_validate_action_signal_still_reveals_problems_dock(qtbot):
    """Connecting QAction.triggered(bool) to validate_configuration must keep reveal_dock=True."""
    from PySide6.QtGui import QAction

    project, ecuc_mgr, _, _, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()
    assert not win.problems_dock.isVisible()

    action = QAction("Validate", win)
    action.triggered.connect(win.validation_controller.validate_configuration)
    action.trigger()

    assert win.problems_dock.isVisible()


def test_undo_after_fix_immediately_revalidates_on_main_window(qtbot, monkeypatch):
    """Undoing a fix on DaVinciMainWindow must immediately revalidate and restore the warning."""
    from PySide6.QtWidgets import QMessageBox
    from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow

    monkeypatch.setattr(QMessageBox, "question", lambda *a, **k: QMessageBox.Discard)
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    win.current_project = project
    win.config_manager = ecuc_mgr
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    win.config_panel.highlight_parameter("PduLengthTypeEnum")

    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT16")
    QApplication.processEvents()
    assert not any(
        m.rule_name == "PduLengthTypeCapacity" for m in win.problems_view.messages
    )
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert not _is_marked(name_item)

    win.undo_stack.undo()
    QApplication.processEvents()
    assert any(
        m.rule_name == "PduLengthTypeCapacity" and m.severity == ValidationSeverity.WARNING
        for m in win.problems_view.messages
    )
    assert _is_marked_warning(name_item)
    assert win.close()


def test_edit_valid_to_error_and_warning_immediately_applies_severity_color(qtbot):
    """Editing a clean parameter into an ERROR or WARNING must immediately highlight it in red / orange."""
    from PySide6.QtWidgets import QComboBox

    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT16", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    combo = win.config_panel.params_table.cellWidget(name_item.row(), 1)
    assert isinstance(combo, QComboBox)
    assert not _is_marked(name_item)

    # Valid -> ERROR (UINT8 too small for PduLength=512) => red highlight immediately.
    combo.setCurrentText("UINT8")
    QApplication.processEvents()
    assert _is_marked_error(name_item)
    assert name_item.font().bold()
    assert "PduLengthTypeEnum" in name_item.toolTip()

    # ERROR -> WARNING (UINT32 too large for PduLength=512) => orange highlight immediately.
    combo.setCurrentText("UINT32")
    QApplication.processEvents()
    assert _is_marked_warning(name_item)
    assert name_item.font().bold()

    # WARNING -> Valid (UINT16) => highlight cleared immediately.
    combo.setCurrentText("UINT16")
    QApplication.processEvents()
    assert not _is_marked(name_item)
    assert not name_item.font().bold()


def test_fix_then_break_again_with_hidden_dock_still_highlights_without_popping_dock(qtbot):
    """After fixing all issues with Problems dock hidden, breaking a value again must still highlight silently."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT32", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    win.problems_dock.hide()

    # Fix warning -> counts (0, 0), highlight cleared, dock still hidden.
    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT16")
    QApplication.processEvents()
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert not _is_marked(name_item)
    assert win._validation_counts == (0, 0)
    assert not win.problems_dock.isVisible()

    # Break back to ERROR -> must still revalidate silently and mark red without popping dock.
    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT8")
    QApplication.processEvents()
    assert _is_marked_error(name_item)
    assert win._validation_counts == (1, 0)
    assert not win.problems_dock.isVisible()


def test_edit_before_any_manual_validation_still_highlights_error_silently(qtbot):
    """Even before clicking Validate Configuration, editing to an invalid value highlights immediately without opening dock."""
    project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT16", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    assert win._validation_counts is None
    assert not win.problems_dock.isVisible()
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert not _is_marked(name_item)

    win.edit_controller.handle_parameter_change(coll, "PduLengthTypeEnum", "UINT8")
    QApplication.processEvents()

    assert _is_marked_error(name_item)
    assert win._validation_counts == (1, 0)
    assert not win.problems_dock.isVisible()


def test_switching_containers_applies_cached_validation_highlights(qtbot):
    """Navigating away and back to a container must keep showing its active validation highlights."""
    project, ecuc_mgr, coll, coll_def, pdu, pdu_def = _build_ecuc_project("UINT8", 512)
    win = _HarnessWindow(project, ecuc_mgr)
    qtbot.addWidget(win)
    win.show()

    win.validation_controller.validate_configuration()

    # Switch to culprit container -> PduLength automatically marked red (ERROR).
    win.config_panel.show_instance(pdu, pdu_def, ecuc_mgr, project)
    pdu_len_item = _find_param_name_item(win.config_panel, "PduLength")
    assert _is_marked_error(pdu_len_item)

    # Switch back to EcucPduCollection -> PduLengthTypeEnum automatically marked red (ERROR).
    win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
    enum_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
    assert _is_marked_error(enum_item)


def test_selected_row_still_renders_error_and_warning_colors_in_dark_and_light_themes(qtbot):
    """Selection styling must never mask rendered red/orange pixels on the highlighted parameter cell."""
    from PySide6.QtWidgets import QComboBox
    from autosar_configurator.ui.theme import apply_theme

    for theme_name in ("dark", "light"):
        project, ecuc_mgr, coll, coll_def, _, _ = _build_ecuc_project("UINT16", 512)
        win = _HarnessWindow(project, ecuc_mgr)
        qtbot.addWidget(win)
        apply_theme(win, theme_name)
        win.resize(900, 600)
        win.show()

        win.config_panel.show_instance(coll, coll_def, ecuc_mgr, project)
        name_item = _find_param_name_item(win.config_panel, "PduLengthTypeEnum")
        combo = win.config_panel.params_table.cellWidget(name_item.row(), 1)
        assert isinstance(combo, QComboBox)

        # Keep the edited row actively selected and focused — the exact state where QSS
        # selection-background-color used to hide Qt.BackgroundRole.
        win.config_panel.params_table.selectRow(name_item.row())
        win.config_panel.params_table.setFocus()
        QApplication.processEvents()

        def rendered_rgb():
            QApplication.processEvents()
            rect = win.config_panel.params_table.visualItemRect(name_item)
            img = win.config_panel.params_table.viewport().grab().toImage()
            color = img.pixelColor(rect.x() + 2, rect.y() + 2)
            return color.red(), color.green(), color.blue()

        # Valid -> ERROR (UINT8 for max PduLength=512) => rendered pixels must be bright red.
        combo.setCurrentText("UINT8")
        win.config_panel.params_table.selectRow(name_item.row())
        assert name_item.isSelected()
        r, g, b = rendered_rgb()
        assert (r, g, b) == (200, 40, 40), f"{theme_name} ERROR masked by selection: {(r, g, b)}"

        # ERROR -> WARNING (UINT32 for max PduLength=512) => rendered pixels must be orange.
        combo.setCurrentText("UINT32")
        win.config_panel.params_table.selectRow(name_item.row())
        assert name_item.isSelected()
        r, g, b = rendered_rgb()
        assert (r, g, b) == (200, 120, 0), f"{theme_name} WARNING masked by selection: {(r, g, b)}"

        # WARNING -> Valid (UINT16) => rendered pixels revert to normal theme selection color.
        combo.setCurrentText("UINT16")
        win.config_panel.params_table.selectRow(name_item.row())
        assert name_item.isSelected()
        r, g, b = rendered_rgb()
        assert (r, g, b) not in ((200, 40, 40), (200, 120, 0))



