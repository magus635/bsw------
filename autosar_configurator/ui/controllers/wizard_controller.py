"""Wizard controller — extracted from DaVinciMainWindow (P2-6, phase 2).

Owns the launch + completion handling for every configuration wizard
(quick-config, batch-create, hardware-mapping, template, import). Holds a
back-reference to the main window (``self.win``) for shared state
(config_manager, module_def, tree_view, current_project, undo_stack, statusbar)
and Qt parenting.
"""
import logging
from PySide6.QtCore import Qt

logger = logging.getLogger(__name__)


class WizardController:
    """Groups all wizard launch/completion behaviour for the main window."""

    def __init__(self, win):
        self.win = win

    def launch_quick_config_wizard(self):
        """Launch the quick configuration wizard."""
        win = self.win
        if not win.config_manager or not win.module_def:
            return

        from ..wizards.quick_config_wizard import QuickConfigWizard

        # Determine parent context from tree selection
        parent_instance = None
        selected = win.tree_view.selectedItems()
        if selected:
            data = selected[0].data(0, Qt.UserRole)
            if isinstance(data, dict):
                item_type = data.get("type")
                if item_type == "VALUE":
                    parent_instance = data.get("instance")
                elif item_type in ["DEF", "ADD_PROMPT"]:
                    parent_instance = data.get("parent_instance")

        wizard = QuickConfigWizard(win.module_def, win.config_manager, parent_instance, win)
        wizard.wizard_completed.connect(self._on_wizard_completed)
        wizard.exec()

    def _on_wizard_completed(self, data: dict):
        """Handle wizard completion."""
        win = self.win
        # Refresh tree view to show new instance
        win.tree_view.refresh()

        # Select the newly created instance
        instance = data.get("instance")
        if instance:
            win.tree_view._select_instance(instance)

        # Handle multiple instances (from batch create)
        instances = data.get("instances")
        if instances and len(instances) > 0:
            win.tree_view._select_instance(instances[0])
            win.statusbar.showMessage(
                f"Created {len(instances)} instances successfully", 3000
            )
        else:
            win.statusbar.showMessage("Configuration created successfully", 3000)

    def launch_batch_create_wizard(self):
        """Launch the batch create wizard."""
        win = self.win
        if not win.config_manager or not win.module_def:
            return

        from ..wizards.batch_create_wizard import BatchCreateWizard

        # Determine parent context from tree selection
        parent_instance = self._get_selected_parent_instance()

        wizard = BatchCreateWizard(
            win.module_def, win.config_manager, parent_instance, win
        )
        wizard.wizard_completed.connect(self._on_wizard_completed)
        wizard.exec()

    def launch_hardware_mapping_wizard(self):
        """Launch the hardware mapping wizard."""
        win = self.win
        from ..wizards.hardware_mapping_wizard import HardwareMappingWizard
        from pathlib import Path

        project_path = None
        if win.current_project:
            project_path = Path(win.current_project.path)

        wizard = HardwareMappingWizard(
            config_manager=win.config_manager,
            project_path=project_path,
            undo_stack=win.undo_stack,
            parent=win,
            project=win.current_project,
            apply_chip=self._apply_mapping_chip,
        )
        wizard.wizard_completed.connect(self._on_hardware_wizard_completed)
        wizard.exec()

    def _apply_mapping_chip(self, name, parent):
        from ...core.hardware.ecu_resource_resolver import available_chip_names

        # A one-off file import can exist only in the wizard's private database.
        if name not in available_chip_names(self.win.current_project):
            return True
        controller = self.win.project_controller
        if not controller.confirm_chip_change(name, parent=parent):
            return False
        controller.apply_project_chip(name, write_selectors=True)
        self.win._has_unsaved_changes = True
        controller.apply_layout_change(controller.last_chip_report)
        return True

    def _on_hardware_wizard_completed(self, data: dict):
        """Handle hardware mapping wizard completion."""
        win = self.win
        chip = data.get("chip", "Unknown")
        actions = data.get("actions_count", 0)
        applied = data.get("applied_count", 0)
        skipped = data.get("skipped_count", 0)
        failed = data.get("failed_count", 0)
        errors = data.get("errors") or []
        skip_reasons = data.get("skip_reasons") or []

        win.tree_view.refresh()
        if applied > 0:
            win._has_unsaved_changes = True
            cfg = getattr(getattr(win, "config_manager", None), "configuration", None)
            if cfg is not None:
                cfg.is_modified = True
            save_action = getattr(win, "save_project_action", None)
            if save_action is not None:
                save_action.setEnabled(True)
            panel = getattr(win, "config_panel", None)
            if (
                panel is not None
                and getattr(panel, "current_instance", None) is not None
                and callable(getattr(panel, "refresh", None))
            ):
                panel.refresh()
            dep_ctrl = getattr(win, "dep_graph_controller", None)
            if dep_ctrl is not None and callable(getattr(dep_ctrl, "_update_dependency_graph_if_open", None)):
                dep_ctrl._update_dependency_graph_if_open()
        msg = f"Hardware mapping for {chip}: {applied}/{actions} actions applied"
        if skipped:
            first_skip = ""
            if skip_reasons and isinstance(skip_reasons[0], dict):
                first_skip = skip_reasons[0].get("reason", "")
            msg += f", {skipped} skipped" + (f" ({first_skip})" if first_skip else "")
            for entry in skip_reasons:
                logger.info("Hardware mapping skipped: %s", entry)
        if failed:
            first_err = ""
            if errors and isinstance(errors[0], dict):
                first_err = errors[0].get("error", "")
            msg += f", {failed} failed" + (f" ({first_err})" if first_err else "")
            for entry in errors:
                logger.warning("Hardware mapping failed: %s", entry)
        win.statusbar.showMessage(msg, 8000 if (failed or skipped) else 5000)

    def launch_import_wizard(self):
        """Launch the import wizard."""
        win = self.win
        if not win.config_manager:
            return

        from ..wizards.import_wizard import ImportWizard

        parent_instance = self._get_selected_parent_instance()

        wizard = ImportWizard(
            config_manager=win.config_manager,
            parent_instance=parent_instance,
            parent=win
        )
        wizard.wizard_completed.connect(self._on_import_wizard_completed)
        wizard.exec()

    def _on_import_wizard_completed(self, data: dict):
        """Handle import wizard completion."""
        win = self.win
        success = data.get("success", False)
        imported = data.get("records_imported", 0)
        skipped = data.get("records_skipped", 0)

        win.tree_view.refresh()

        if success:
            win.statusbar.showMessage(
                f"Import complete: {imported} records imported, {skipped} skipped", 5000
            )
        else:
            win.statusbar.showMessage("Import failed - see wizard for details", 5000)

    def _get_selected_parent_instance(self):
        """Get parent instance from tree selection for wizard context."""
        parent_instance = None
        selected = self.win.tree_view.selectedItems()
        if selected:
            data = selected[0].data(0, Qt.UserRole)
            if isinstance(data, dict):
                item_type = data.get("type")
                if item_type == "VALUE":
                    parent_instance = data.get("instance")
                elif item_type in ["DEF", "ADD_PROMPT"]:
                    parent_instance = data.get("parent_instance")
        return parent_instance
