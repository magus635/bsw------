from types import SimpleNamespace
from unittest.mock import Mock

from autosar_configurator.core.hardware import ChipDatabase, ChipDefinition
from autosar_configurator.ui.controllers.wizard_controller import WizardController
from autosar_configurator.ui.wizards.hardware_mapping_wizard import HardwareMappingWizard


def test_new_mapping_chip_applied_only_on_confirmed_finish(qtbot, tmp_path, monkeypatch):
    library = ChipDatabase()
    project = SimpleNamespace(path=tmp_path, chip_database=library, selected_chip="OLD")
    controller = Mock()
    controller.confirm_chip_change.side_effect = [False, True]
    win = SimpleNamespace(current_project=project, project_controller=controller, _has_unsaved_changes=False)
    wizard = HardwareMappingWizard(project=project, apply_chip=WizardController(win)._apply_mapping_chip)
    qtbot.addWidget(wizard)
    completed = []
    wizard.wizard_completed.connect(completed.append)

    class Designer:
        def __init__(self, chip_database, parent):
            self.db = chip_database

        def exec(self):
            self.db.register_chip(ChipDefinition(name="TEST_NEW", family="TEST", package="LQFP144"))
            self._last_saved_chip = "TEST_NEW"
            return True

    monkeypatch.setattr("autosar_configurator.ui.dialogs.chip_definition_designer_dialog.ChipDefinitionDesignerDialog", Designer)
    wizard.chip_page._create_new_chip()
    assert library.get_chip("TEST_NEW")
    assert wizard.chip_page.selected_chip.name == "TEST_NEW"
    wizard.accept()
    controller.apply_project_chip.assert_not_called()
    assert not completed and not win._has_unsaved_changes
    wizard.accept()
    controller.apply_project_chip.assert_called_once_with("TEST_NEW", write_selectors=True)
    controller.apply_layout_change.assert_called_once_with(controller.last_chip_report)
    assert win._has_unsaved_changes
    assert [result["chip"] for result in completed] == ["TEST_NEW"]
