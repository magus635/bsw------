"""Impact / Problems views controller — extracted from DaVinciMainWindow (P2-6, phase 5).

Owns the Impact Analysis dock and the Problems dock: their construction, the
"check impact" analysis flow, dependency-rule parsing, and item-navigation from
either dock. The dock widgets and their toggle actions are set back onto the
window (``self.win``) so existing references (e.g. validate_configuration using
problems_view/problems_dock) keep working.
"""
import logging
from functools import partial
from pathlib import Path
from typing import Dict, List

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence, QUndoStack
from PySide6.QtWidgets import QApplication, QDialog, QDockWidget, QMessageBox

from .validation_controller import ValidationController

logger = logging.getLogger(__name__)

# RTE undo snapshots also replace the Os and Com container trees.
_RTE_SNAPSHOT_MODULES = ("Rte", "Os", "Com")


class _RepairProject:
    """Write through to the live project, leaving reference rebuilds to validation.

    The communication and IOC services look for these optional hooks on their
    project. Only the services created for this batch see the restricted view.
    Validation, undo and all other workbenches use the original project.
    """

    resolve_all_references = None
    build_reverse_reference_index = None

    def __init__(self, project):
        object.__setattr__(self, "_project", project)

    def __getattr__(self, name):
        return getattr(self._project, name)

    def __setattr__(self, name, value):
        setattr(self._project, name, value)


class ImpactProblemsController:
    """Impact-analysis and Problems dock behaviour for the main window."""

    def __init__(self, win):
        self.win = win
        self._restore_refresh_pending = False

    # ----- Impact Analysis dock ---------------------------------------------
    def _setup_impact_view(self):
        """Setup Impact Analysis dock widget."""
        win = self.win
        win.impact_dock = QDockWidget("Impact Analysis", win)
        win.impact_dock.setObjectName("ImpactAnalysisDock")
        win.impact_dock.setAllowedAreas(Qt.RightDockWidgetArea | Qt.LeftDockWidgetArea | Qt.BottomDockWidgetArea)

        from ..widgets.impact_view import ImpactView
        win.impact_view = ImpactView()
        win.impact_view.item_requested.connect(self._on_impact_item_requested)
        win.impact_dock.setWidget(win.impact_view)

        win.addDockWidget(Qt.RightDockWidgetArea, win.impact_dock)
        win.impact_dock.hide()

        # Add to view menu
        win.toggle_impact_action = win.impact_dock.toggleViewAction()
        win.toggle_impact_action.setText("Impact Analysis")
        win.toggle_impact_action.setShortcut(QKeySequence("Ctrl+Shift+I"))

        # Find view menu and add action
        menubar = win.menuBar()
        for action in menubar.actions():
            if action.text() == "View":
                action.menu().addAction(win.toggle_impact_action)
                break

    def _on_impact_item_requested(self, logical_path: str):
        """Navigate to an item from the impact view.

        logical_path format: Module.Container.SubContainer.Param
        e.g., Can.CanConfigSet_0.CanController_0.CanControllerBaudrateConfig_0.CanFDBytePayload
        """
        win = self.win
        if '.' not in logical_path:
            return

        parts = logical_path.split('.')
        if len(parts) < 2:
            return

        # Convert dot-separated path to ARXML path format
        # e.g., Can.CanConfigSet_0.CanController_0 -> /Can/CanConfigSet_0/CanController_0
        arxml_path = '/' + '/'.join(parts)

        # Use tree_view's built-in method to select and navigate
        param_name = win.tree_view.select_item_by_path(arxml_path)

        if param_name:
            win.statusbar.showMessage(f"✅ 已导航到参数: {param_name}", 3000)
        else:
            # Check if we found a container
            selected = win.tree_view.currentItem()
            if selected:
                win.statusbar.showMessage(f"✅ 已导航到: {selected.text(0)}", 3000)
            else:
                # Fallback: use search
                search_term = parts[-1]
                if hasattr(win, 'search_widget'):
                    win.search_widget.search_input.setText(search_term)
                    win.toggle_search_action.setChecked(True)
                    win.search_widget.show()
                    win.search_widget.focus_search()
                    win.statusbar.showMessage(f"🔍 搜索: {search_term}", 2000)

    def _find_container_recursive(self, containers, target_name: str):
        """Recursively find a container by short_name."""
        for container in containers:
            if container.short_name == target_name:
                return container
            # Check sub-containers
            found = self._find_container_recursive(container.sub_containers, target_name)
            if found:
                return found
        return None

    def _load_dependency_rules_from_file(self, file_path: Path, include_pending: bool = False) -> List[Dict]:
        """Parse dependency rules from a dependencies.md file.

        Args:
            file_path: Path to the dependencies.md file
            include_pending: If True, also load pending [ ] rules (for impact analysis).
                           If False, only load confirmed [x] rules (for validation).

        Returns list of rule dicts with: source_param, condition, condition_value,
        target_param, requirement, requirement_value, reason
        """
        import re
        rules = []

        try:
            content = file_path.read_text(encoding='utf-8')

            # Parse markdown table rows
            # Format: | # | [x] or [ ] | source | source_param | condition | target_param | requirement | reason |
            if include_pending:
                # Match both [x] (confirmed) and [ ] (pending), but NOT [-] (rejected)
                status_pattern = r'\[\s*x?\s*\]'  # Matches [x], [ x], [ ], etc.
            else:
                # Only match confirmed [x] rules
                status_pattern = r'\[\s*x\s*\]'

            table_pattern = rf'\|\s*\d+\s*\|\s*{status_pattern}\s*\|[^|]+\|\s*`([^`]+)`\s*\|[^|]+\|\s*`([^`]+)`\s*\|[^|]+\|\s*([^|]+)\|'

            for match in re.finditer(table_pattern, content, re.IGNORECASE):
                source_param = match.group(1).strip()
                target_param = match.group(2).strip()
                reason = match.group(3).strip()

                rules.append({
                    'source_param': source_param,
                    'target_param': target_param,
                    'condition': '!= null',
                    'condition_value': '',
                    'requirement': 'exists',
                    'requirement_value': 'true',
                    'reason': reason
                })

            status_desc = "confirmed + pending" if include_pending else "confirmed only"
            logger.info(f"Parsed {len(rules)} rules ({status_desc}) from {file_path}")

        except Exception as e:
            logger.error(f"Error loading dependency rules: {e}")

        return rules

    def _handle_check_impact(self, container_path: str, param_name: str):
        """Analyze and show impact of changing a parameter using the ImpactView dock."""
        win = self.win
        try:
            logger.info(f"Check Impact requested for: {container_path} / {param_name}")

            if not win.config_manager or not win.current_project:
                win.statusbar.showMessage("⚠️ 请先打开项目", 3000)
                logger.warning("Check Impact abort: No active project/manager")
                return

            from ...core.analysis.impact_analyzer import ImpactAnalyzer
            from datetime import datetime

            # Initialize a FRESH analyzer each time to capture latest config state
            analyzer = ImpactAnalyzer()

            # Build structure from all modules in project (using LIVE configuration objects)
            total_containers = 0
            for module_name, manager in win.current_project.module_managers.items():
                if manager.configuration:
                    container_count = len(manager.configuration.containers)
                    total_containers += container_count
                    analyzer.build_from_configuration(manager.configuration, module_name)

            logger.debug(f"[{datetime.now().strftime('%H:%M:%S')}] Fresh graph built: {total_containers} top-level containers")

            # Always reload rules from file for impact analysis to get latest state
            # (File may have been regenerated by cross-module analysis)
            if win.current_project.path:
                deps_file = win.current_project.path.parent / "dependencies.md"
                if deps_file.exists():
                    # For impact analysis, include both confirmed AND pending rules
                    # This allows users to see potential impacts before confirming rules
                    rules = self._load_dependency_rules_from_file(deps_file, include_pending=True)
                    if rules:
                        win.current_project.dependency_rules = rules

            if hasattr(win.current_project, 'dependency_rules') and win.current_project.dependency_rules:
                analyzer.load_dependencies(win.current_project.dependency_rules)

            # Get graph stats for debugging
            stats = analyzer.get_graph_stats()
            logger.info(f"Impact graph: {stats['total_nodes']} nodes, {stats['total_edges']} edges "
                        f"(structural: {stats['structural_edges']}, inferred: {stats.get('inferred_edges', 0)}, logical: {stats['logical_edges']})")

            # Determine source node path - use dot-separated format
            if hasattr(win.config_manager.module_def, 'short_name'):
                module_name = win.config_manager.module_def.short_name
            else:
                # Fallback if module_def missing (shouldn't happen)
                module_name = container_path.split('/')[1] if container_path.startswith('/') else container_path.split('.')[0]

            # Clean container path: remove leading slashes, convert slashes to dots
            clean_cont_path = container_path.lstrip('/').replace('/', '.')

            # Avoid duplicate module name prefix (container_path may already start with module name)
            if clean_cont_path.startswith(module_name + '.'):
                source_node = f"{clean_cont_path}.{param_name}"
            elif clean_cont_path.startswith(module_name):
                # Container path IS just the module name
                source_node = f"{clean_cont_path}.{param_name}"
            else:
                source_node = f"{module_name}.{clean_cont_path}.{param_name}"

            logger.info(f"Analyzing impact for source node: {source_node}")

            # Analyze
            impacts = analyzer.analyze_impact(source_node)
            logger.info(f"Impact analysis result: Found {len(impacts)} items")

            # Show in dock with status info
            win.impact_view.display_impacts(source_node, impacts, stats)
            win.impact_dock.show()
            win.impact_dock.raise_()

            # Status bar message
            if impacts:
                win.statusbar.showMessage(f"找到 {len(impacts)} 个受影响的配置项", 3000)
            else:
                win.statusbar.showMessage(f"未找到受影响的配置项 (图: {stats['total_nodes']} 节点)", 3000)

        except Exception as e:
            import traceback
            error_msg = f"Check Impact failed: {str(e)}"
            logger.error(error_msg)
            logger.error(traceback.format_exc())
            win.statusbar.showMessage(f"⚠️ {error_msg}", 5000)
            QMessageBox.critical(win, "Impact Analysis Error", error_msg)

    # ----- Problems dock -----------------------------------------------------
    # The dock is created hidden and only revealed by validation.  Without an
    # explicit size Qt keeps the size hint (a couple of table rows) and the
    # panel reads as a strip that cannot be resized.  We therefore give it a
    # readable height the first time it is shown and never touch it again: from
    # then on the QMainWindow separator (made visible/larger in theme.py) is
    # the user's resize handle.
    _PROBLEMS_DOCK_DEFAULT_HEIGHT = 240
    _PROBLEMS_DOCK_HEIGHT_RATIO = 0.26

    def _setup_problems_view(self):
        """Setup the centralized Problems View bottom dock."""
        win = self.win
        win.problems_dock = QDockWidget("Problems", win)
        win.problems_dock.setObjectName("ProblemsDock")
        win.problems_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.problems_dock.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )

        from ..widgets.problems_view import ProblemsView
        win.problems_view = ProblemsView()
        win.problems_view.item_requested.connect(self._on_problems_item_requested)
        win.problems_view.problem_activated.connect(self._on_problem_activated)
        win.problems_view.culprit_requested.connect(self._on_problem_culprit_requested)
        win.problems_view.solve_requested.connect(self._on_problem_solve_requested)
        win.problems_view.solve_all_requested.connect(self._on_problem_solve_all_requested)
        win.problems_dock.setWidget(win.problems_view)

        win.addDockWidget(Qt.BottomDockWidgetArea, win.problems_dock)
        win.problems_dock.hide()

        win._problems_dock_auto_sized = False
        win.problems_dock.visibilityChanged.connect(self._on_problems_dock_visibility_changed)

        # Add to view menu
        win.toggle_problems_action = win.problems_dock.toggleViewAction()
        win.toggle_problems_action.setText("Problems")
        win.toggle_problems_action.setShortcut(QKeySequence("Ctrl+Shift+M"))

        menubar = win.menuBar()
        for action in menubar.actions():
            if action.text() == "View":
                action.menu().addAction(win.toggle_problems_action)
                break

    def _on_problems_dock_visibility_changed(self, visible: bool) -> None:
        """Give the Problems dock a readable height the first time it is shown."""
        win = self.win
        if not visible or getattr(win, "_problems_dock_auto_sized", True):
            return
        win._problems_dock_auto_sized = True
        # Defer: resizeDocks() is ignored while the dock area is still settling
        # from the show() that triggered this signal.
        QTimer.singleShot(0, self._apply_problems_dock_default_height)

    def _apply_problems_dock_default_height(self) -> None:
        """Resize the dock area to a readable default (only before any user drag)."""
        win = self.win
        dock = getattr(win, "problems_dock", None)
        if dock is None or not dock.isVisible() or dock.isFloating():
            return
        try:
            height = int(win.height())
        except (TypeError, ValueError):
            return
        if height <= 0:
            return
        target = max(
            self._PROBLEMS_DOCK_DEFAULT_HEIGHT,
            int(height * self._PROBLEMS_DOCK_HEIGHT_RATIO),
        )
        win.resizeDocks([dock], [target], Qt.Vertical)

    def _setup_bottom_aux_docks(self):
        """Setup bottom auxiliary tabified docks: Unresolved References, Difference, Variance, Find/Usage & Workflow Log."""
        win = self.win
        from ..widgets.unresolved_references_view import UnresolvedReferencesView
        from ..widgets.difference_details_view import DifferenceDetailsView
        from ..widgets.variance_details_view import VarianceDetailsView
        from ..widgets.find_usage_view import FindUsageView
        from ..widgets.console_log_view import ConsoleLogView

        win.unresolved_refs_dock = QDockWidget("Unresolved References (0)", win)
        win.unresolved_refs_dock.setObjectName("UnresolvedReferencesDock")
        win.unresolved_refs_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.unresolved_refs_view = UnresolvedReferencesView()
        win.unresolved_refs_view.item_requested.connect(self._on_problems_item_requested)
        if hasattr(win, "refresh_unresolved_references"):
            win.unresolved_refs_view.refresh_requested.connect(win.refresh_unresolved_references)
        win.unresolved_refs_dock.setWidget(win.unresolved_refs_view)
        win.addDockWidget(Qt.BottomDockWidgetArea, win.unresolved_refs_dock)
        win.unresolved_refs_dock.hide()

        win.difference_dock = QDockWidget("Difference Details", win)
        win.difference_dock.setObjectName("DifferenceDetailsDock")
        win.difference_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.difference_view = DifferenceDetailsView()
        win.difference_view.item_requested.connect(self._on_problems_item_requested)
        win.difference_dock.setWidget(win.difference_view)
        win.addDockWidget(Qt.BottomDockWidgetArea, win.difference_dock)
        win.difference_dock.hide()

        win.variance_dock = QDockWidget("Variance Details", win)
        win.variance_dock.setObjectName("VarianceDetailsDock")
        win.variance_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.variance_view = VarianceDetailsView()
        win.variance_view.item_requested.connect(self._on_problems_item_requested)
        win.variance_dock.setWidget(win.variance_view)
        win.addDockWidget(Qt.BottomDockWidgetArea, win.variance_dock)
        win.variance_dock.hide()

        win.find_usage_dock = QDockWidget("Find / Usage", win)
        win.find_usage_dock.setObjectName("FindUsageDock")
        win.find_usage_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.find_usage_view = FindUsageView()
        win.find_usage_view.item_requested.connect(self._on_problems_item_requested)
        win.find_usage_dock.setWidget(win.find_usage_view)
        win.addDockWidget(Qt.BottomDockWidgetArea, win.find_usage_dock)
        win.find_usage_dock.hide()

        win.console_dock = QDockWidget("Workflow Log", win)
        win.console_dock.setObjectName("WorkflowLogDock")
        win.console_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        win.console_view = ConsoleLogView()
        win.console_dock.setWidget(win.console_view)
        win.addDockWidget(Qt.BottomDockWidgetArea, win.console_dock)
        win.console_dock.hide()

        if hasattr(win, "problems_dock") and win.problems_dock is not None:
            win.tabifyDockWidget(win.problems_dock, win.unresolved_refs_dock)
            win.tabifyDockWidget(win.unresolved_refs_dock, win.difference_dock)
            win.tabifyDockWidget(win.difference_dock, win.variance_dock)
            win.tabifyDockWidget(win.variance_dock, win.find_usage_dock)
            win.tabifyDockWidget(win.find_usage_dock, win.console_dock)

        win.toggle_unresolved_refs_action = win.unresolved_refs_dock.toggleViewAction()
        win.toggle_unresolved_refs_action.setText("Unresolved References")

        win.toggle_difference_action = win.difference_dock.toggleViewAction()
        win.toggle_difference_action.setText("Difference Details")

        win.toggle_variance_action = win.variance_dock.toggleViewAction()
        win.toggle_variance_action.setText("Variance Details")

        win.toggle_find_usage_action = win.find_usage_dock.toggleViewAction()
        win.toggle_find_usage_action.setText("Find / Usage")

        win.toggle_console_action = win.console_dock.toggleViewAction()
        win.toggle_console_action.setText("Workflow Log")

        menubar = win.menuBar()
        for action in menubar.actions():
            if action.text() == "View":
                view_menu = action.menu()
                view_menu.addAction(win.toggle_unresolved_refs_action)
                view_menu.addAction(win.toggle_difference_action)
                view_menu.addAction(win.toggle_variance_action)
                view_menu.addAction(win.toggle_find_usage_action)
                view_menu.addAction(win.toggle_console_action)
                break

    def _on_problems_item_requested(self, container_path: str, parameter_name: str):
        """Navigate to a problem source."""
        win = self.win
        if not container_path:
            return

        show_editor = getattr(win, "show_basic_editor", None)
        if callable(show_editor):
            show_editor()

        # 1. Expand/select in tree
        win.tree_view.select_item_by_path(container_path)

        # 2. Highlight the offending parameter row in the config panel
        if parameter_name:
            config_panel = getattr(win, "config_panel", None)
            if config_panel is not None:
                config_panel.highlight_parameter(parameter_name)

    def _on_problem_culprit_requested(self, culprit_path: str):
        """Jump to the exact object that caused a finding (``<container path>.<parameter>``)."""
        container_path, _, parameter_name = (culprit_path or "").rpartition(".")
        if not container_path:
            container_path, parameter_name = culprit_path, ""
        self._on_problems_item_requested(container_path, parameter_name)

    def _on_problem_activated(self, msg):
        """Route workbench validation findings or missing-container multiplicity errors."""
        rule_name = getattr(msg, "rule_name", None)
        if rule_name == "MultiplicityValidation":
            import re
            container_path = getattr(msg, "container_path", None) or ""
            text = getattr(msg, "message", "") or ""
            m_def = re.search(r"(?:Sub-c|C)ontainer '([^']+)' requires at least", text)
            if container_path and m_def:
                show_editor = getattr(self.win, "show_basic_editor", None)
                if callable(show_editor):
                    show_editor()
                self.win.tree_view.select_item_by_path(container_path, def_name=m_def.group(1))
            return
        if rule_name not in ("RteSchmRule", "CommunicationRule", "SystemServicesRule"):
            return
        import re

        tab_idx = 0
        diag_code = None
        details = getattr(msg, "details", "") or ""
        m = re.search(r"workbench_tab=(\d+)", details)
        if m:
            tab_idx = int(m.group(1))
        m_code = re.search(r"code=([A-Z0-9_]+)", details)
        if m_code:
            diag_code = m_code.group(1)
        m_mod = re.search(r"module=([A-Za-z0-9_]+)", details)
        mod_name = m_mod.group(1) if m_mod else getattr(msg, "module_name", None)
        if rule_name == "RteSchmRule" and hasattr(self.win, "_launch_rte_schm_workbench"):
            self.win._launch_rte_schm_workbench(initial_tab=tab_idx)
            workbench = getattr(self.win, "_open_editor_tabs", {}).get("wb_rte")
            diag = getattr(msg, "solving_payload", None)
            if diag is not None and hasattr(workbench, "focus_diagnostic"):
                workbench.focus_diagnostic(diag)
        elif rule_name == "CommunicationRule" and hasattr(self.win, "_launch_communication_workbench"):
            launch_kwargs = {
                "initial_tab": tab_idx,
                "diagnostic_code": diag_code,
            }
            if mod_name:
                launch_kwargs["module_name"] = mod_name
            self.win._launch_communication_workbench(**launch_kwargs)
        elif rule_name == "SystemServicesRule" and hasattr(self.win, "_launch_system_services_workbench"):
            self.win._launch_system_services_workbench(initial_tab=tab_idx)

    def _solve_feedback(self, text, *, batch=False, level="INFO"):
        win = self.win
        view = getattr(win, "problems_view", None)
        if hasattr(view, "show_solve_feedback"):
            view.show_solve_feedback(text)
        if getattr(win, "statusbar", None) is not None:
            win.statusbar.showMessage(text, 7000)
        if hasattr(win, "log_workflow"):
            win.log_workflow("Solving Actions" if batch else "Solving Action", text, level=level)

    def _confirm_auto_fix(self, messages, *, batch: bool):
        """Show structured cause + fix-plan confirmation dialog; return approved messages or None."""
        from ..dialogs.auto_fix_confirm_dialog import (
            AutoFixConfirmDialog,
            build_auto_fix_item_from_message,
        )

        rte_service = None
        project = getattr(self.win, "current_project", None)
        needs_rte_preview = project is not None and any(
            not (getattr(m, "solving_action_id", None) or "").startswith("comm:")
            and getattr(m, "rule_name", None) != "CommunicationRule"
            for m in messages
        )
        if needs_rte_preview:
            try:
                from ...generator.rte.workbench_service import RteWorkbenchService

                rte_service = RteWorkbenchService(project)
            except Exception:
                rte_service = None

        items = [
            build_auto_fix_item_from_message(msg, index=idx, rte_service=rte_service)
            for idx, msg in enumerate(messages)
        ]
        parent = self.win if hasattr(self.win, "isWidgetType") else None
        dialog = AutoFixConfirmDialog(items, batch=batch, parent=parent)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None
        chosen = dialog.selected_items()
        if not chosen:
            return None
        return [item.payload for item in chosen if item.payload is not None]

    def _on_problem_solve_requested(self, msg):
        action_id = getattr(msg, "solving_action_id", None)
        if action_id == "goto_tab":
            self._on_problem_activated(msg)
            self._solve_feedback(msg.suggested_fix or "请在工作台中手动处理此项")
            return
        if getattr(self.win, "current_project", None) is None:
            self._solve_feedback("请先打开工程", batch=False)
            return
        if action_id != "rescan_inputs":
            approved = self._confirm_auto_fix([msg], batch=False)
            if not approved:
                self._solve_feedback("已取消自动修复", batch=False)
                return
            self._solve_messages(approved, batch=False)
            return
        self._solve_messages([msg], batch=False)

    def _on_problem_solve_all_requested(self):
        view = self.win.problems_view
        candidates = [m for m in view.messages if view.is_automated_solving_message(m)]
        if not candidates:
            self._solve_feedback("当前没有可自动修复的问题", batch=True)
            return
        if getattr(self.win, "current_project", None) is None:
            self._solve_feedback("请先打开工程", batch=True)
            return
        approved = self._confirm_auto_fix(candidates, batch=True)
        if not approved:
            self._solve_feedback("已取消批量修复", batch=True)
            return
        self._solve_messages(approved, batch=True)

    def _solve_messages(self, messages, *, batch):
        """Run each action once, restricting port actions to the selected diagnostics."""
        win = self.win
        project = getattr(win, "current_project", None)
        if project is None:
            self._solve_feedback("请先打开工程", batch=batch)
            return

        cursor_active = isinstance(QApplication.instance(), QApplication)
        if cursor_active:
            QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            summary, level = self._apply_repairs(project, messages, batch=batch)
        finally:
            if cursor_active:
                QApplication.restoreOverrideCursor()
        self._solve_feedback(summary, batch=batch, level=level)

    def _apply_repairs(self, project, messages, *, batch):
        from ..commands import ReplaceModuleContainersCommand, ReplaceMultipleModulesCommand

        win = self.win
        comm_ids = {}
        rte_groups = {}
        for msg in messages:
            action = msg.solving_action_id or ""
            if action.startswith("comm:") or msg.rule_name == "CommunicationRule":
                cid = action.split(":", 1)[-1]
                if cid:
                    comm_ids[cid] = None
            elif action:
                rte_groups.setdefault(action, []).append(msg)

        stack = getattr(win, "undo_stack", None)
        validation = getattr(win, "validation_controller", None)
        project_validator = isinstance(validation, ValidationController)
        repair_project = _RepairProject(project) if project_validator else project
        commands = []
        affected_modules = set()
        details = []
        errors = []
        comm_changed = rte_changed = False
        rte_before = None
        rte_after = None
        rte_rollback = False
        rte_details = []

        def report_error(stage, exc):
            logger.exception("Problems %s", stage)
            errors.append(f"{stage}，{str(exc) or type(exc).__name__}")

        try:
            if comm_ids:
                from ...core.communication.service import COMM_MODULES, CommunicationWorkbenchService

                comm = CommunicationWorkbenchService(repair_project)
                before = comm.capture_snapshots() if stack is not None else None
                result = comm.apply_comm_solving(selected_action_ids=list(comm_ids))
                if result.applied_count:
                    comm_changed = True
                    affected_modules.update(COMM_MODULES)
                    details.append(f"已应用 {result.applied_count} 项通信修复")
                    if stack is not None:
                        commands.append(ReplaceMultipleModulesCommand(
                            project, before, comm.capture_snapshots(),
                            text="批量修复通信问题" if batch else messages[0].solving_action_label or "修复通信问题",
                            on_applied=partial(self._on_repair_restored, COMM_MODULES),
                            skip_first_redo=True,
                        ))
                else:
                    details.append("未应用通信修复，请检查当前通信配置")

            if rte_groups:
                from ...generator.rte.workbench_service import RteWorkbenchService

                rte_mgr = (getattr(project, "module_managers", None) or {}).get("Rte")
                rte_cfg = getattr(rte_mgr, "configuration", None)
                if rte_cfg is None:
                    details.append("未加载 Rte 配置，请先加载模块")
                else:
                    # Only IOC synchronization requests an immediate rebuild.
                    rte_service = RteWorkbenchService(
                        repair_project if "sync_ioc_to_os" in rte_groups else project
                    )
                    first_label = None
                    for action, group in rte_groups.items():
                        payload = group[0].solving_payload
                        keys = {
                            m.solving_payload.target_key for m in group
                            if getattr(m.solving_payload, "target_key", None)
                        }
                        if action in ("auto_match_data_mapping", "auto_connect_services") and not keys:
                            rte_details.append("缺少目标端口，请重新验证配置")
                            continue
                        if rte_before is None:
                            # Rollback also needs this snapshot when there is no undo stack.
                            rte_before = rte_service.capture_snapshot()
                            if rte_before is None:
                                raise RuntimeError("无法创建修复前的 RTE 快照")
                        if batch and keys:
                            mutated, detail = rte_service.apply_solving_action(action, target_keys=keys)
                        else:
                            mutated, detail = rte_service.apply_solving_action(action, payload)
                        rte_details.append(detail)
                        if mutated:
                            rte_changed = True
                            affected_modules.add("Rte")
                            if action == "sync_ioc_to_os":
                                affected_modules.add("Os")
                            elif action == "sync_com_sg_array_api":
                                affected_modules.add("Com")
                            if first_label is None:
                                first_label = group[0].solving_action_label
                    if rte_changed and stack is not None:
                        rte_after = rte_service.capture_snapshot()
                        if rte_after is None:
                            raise RuntimeError("无法创建修复后的 RTE 快照")
                        commands.append(ReplaceModuleContainersCommand(
                            project, rte_cfg, rte_before, rte_after,
                            text="批量修复 RTE 问题" if batch else (first_label or "修复 RTE 问题"),
                            on_applied=partial(self._on_repair_restored, _RTE_SNAPSHOT_MODULES),
                            skip_first_redo=True,
                        ))
        except Exception as exc:
            report_error("修复失败", exc)
            # Even the first action can write data before raising.
            rte_rollback = rte_before is not None

        # Leave the exception handler first so a failed snapshot's traceback
        # can release its partial copies before restore clones the saved trees.
        if rte_rollback:
            rte_after = None
            affected_modules.update(_RTE_SNAPSHOT_MODULES)
            try:
                # Rollback must restore references even if validation later fails.
                RteWorkbenchService(project).restore_snapshot(rte_before)
                rte_changed = False
                details.append("已回滚本次 RTE 修复")
            except Exception as exc:
                rte_changed = True
                report_error("RTE 回滚失败，请检查配置", exc)
        else:
            details.extend(rte_details)
        # Only a committed undo command needs to retain the snapshot from here.
        rte_before = None

        changed = comm_changed or rte_changed
        validated = False
        # Project validation resolves references and rebuilds the reverse index.
        # Run it before indexChanged reloads the embedded workbenches.
        try:
            if changed or rte_rollback:
                self._prepare_repair_editors(affected_modules, changed=changed)
        except Exception as exc:
            report_error("配置面板更新失败", exc)

        try:
            if hasattr(validation, "validate_configuration"):
                validation.validate_configuration()
                validated = project_validator
        except Exception as exc:
            report_error("配置验证失败", exc)

        try:
            if validated and (changed or rte_rollback):
                self._refresh_repair_tree()
            elif not validated:
                self._refresh_repair_views(comm_changed, rte_changed, rte_rollback)
        except Exception as exc:
            report_error("配置视图刷新失败", exc)

        synced_rte = None
        if validated and commands and not rte_rollback:
            try:
                # Retain the source even if its reload fails. Otherwise indexChanged
                # immediately retries the same failing call outside this handler.
                synced_rte = self._embedded_rte_for_repair(project)
                if synced_rte is not None:
                    self._reload_embedded_rte(synced_rte, rte_after)
            except Exception as exc:
                report_error("RTE 工作台刷新失败", exc)

        # Keep undo available even when the view refresh failed. indexChanged
        # synchronizes embedded editors once per non-empty macro.
        try:
            if commands:
                self._push_repair_commands(stack, commands, batch=batch, synced_rte=synced_rte)
                # indexChanged queued validation for the edits just checked.
                # A failed validation was already reported and must not escape
                # as an unhandled exception on the next event-loop tick.
                cancel = getattr(getattr(win, "edit_controller", None), "cancel_pending_revalidation", None)
                if project_validator and callable(cancel):
                    cancel()
            elif changed or rte_rollback:
                sync = getattr(win, "_sync_embedded_workbenches_after_undo", None)
                if callable(sync):
                    sync()
        except Exception as exc:
            report_error("记录撤销操作失败" if commands else "工作台同步失败", exc)

        summary = "，".join(errors + details) or "未找到可执行的修复动作"
        if batch:
            summary = ("批量修复结果 " if changed else "批量修复未更改配置 ") + summary
        return summary, "ERROR" if errors else "SUCCESS" if changed else "INFO"

    def _embedded_rte_for_repair(self, project):
        win = self.win
        wb = getattr(win, "_open_editor_tabs", {}).get("wb_rte")
        if wb is None or getattr(win, "_syncing_embedded_source", None) is not None:
            return None
        from ..dialogs.rte_schm_workbench import RteSchmWorkbench

        if not isinstance(wb, RteSchmWorkbench) or wb.service.project is not project:
            return None
        return None if wb._reloading_from_external else wb

    @staticmethod
    def _reload_embedded_rte(wb, snapshot):
        """Refresh the selected page and header, deferring hidden pages until selected."""
        wb._reloading_from_external = True
        try:
            # A communication-only repair also changes Com in the RTE undo baseline.
            wb._last_committed_snapshot = snapshot if snapshot is not None else wb.service.capture_snapshot()
            current = wb.tabs.currentWidget()
            wb._dirty_tabs.update((wb.swc_tab, wb.bsw_tab, wb.task_tab, wb.assistants_tab, wb.generate_tab))

            # The header reads BSW and exclusive-area rows directly. With no
            # selection, defer the expensive all-module entity table alone.
            if current is not wb.bsw_tab:
                if wb.modules_tab._selected_row() is None:
                    wb.modules_tab.reload()
                    wb.ea_tab.reload()
                else:
                    wb.bsw_tab.reload()
                    wb._dirty_tabs.discard(wb.bsw_tab)
            if current is not wb.generate_tab:
                # The workbench refreshes only the preview on tab activation.
                wb.generate_tab._load_settings()
            current.reload()
            wb._dirty_tabs.discard(current)
            wb._update_header_summary()
        finally:
            wb._reloading_from_external = False

    def _push_repair_commands(self, stack, commands, *, batch, synced_rte):
        # indexChanged must still update the other workbenches and undo actions.
        if synced_rte is not None:
            self.win._syncing_embedded_source = synced_rte
        try:
            if batch:
                stack.beginMacro("执行全部可用修复")
            try:
                for command in commands:
                    stack.push(command)
            finally:
                if batch:
                    stack.endMacro()
        finally:
            if synced_rte is not None:
                self.win._syncing_embedded_source = None

    def _prepare_repair_editors(self, affected_modules, *, changed):
        win = self.win
        if changed:
            win._has_unsaved_changes = True
            if hasattr(win, "save_project_action"):
                win.save_project_action.setEnabled(True)
        panel = getattr(win, "config_panel", None)
        module = getattr(getattr(panel, "current_instance", None), "module_name", None)
        # Snapshot restore replaces entire trees. Never validate detached editors.
        if module in affected_modules and hasattr(panel, "clear"):
            panel.clear()

    def _refresh_repair_tree(self):
        """Refresh the editors not covered by validation and workbench sync."""
        win = self.win
        win._update_window_title()
        win.tree_view.refresh()
        if getattr(win, "domain_navigator", None) is not None:
            win.domain_navigator.refresh(win.current_project, win.config_manager)
        inputs = getattr(win, "_open_editor_tabs", {}).get("input_files")
        if inputs is not None and hasattr(inputs, "set_project"):
            inputs.set_project(win.current_project, win.config_manager)

    def _on_repair_restored(self, affected_modules):
        # Both replacement commands rebuild references before calling us.
        win = self.win
        self._prepare_repair_editors(affected_modules, changed=True)
        stack = getattr(win, "undo_stack", None)
        validator = getattr(win, "validation_controller", None)
        if isinstance(stack, QUndoStack) and isinstance(validator, ValidationController):
            # A mixed macro restores two module snapshots in opposite orders on
            # undo and redo. Wait for the complete state, not the first child.
            if not self._restore_refresh_pending:
                stack.indexChanged.connect(self._finish_repair_restore, Qt.SingleShotConnection)
                self._restore_refresh_pending = True
            return
        if hasattr(win, "_update_window_title"):
            win._update_window_title()
        if hasattr(win, "_refresh_config_views"):
            win._refresh_config_views()

    def _finish_repair_restore(self, _index):
        self._restore_refresh_pending = False
        try:
            self._refresh_repair_tree()
        except Exception as exc:
            logger.exception("Problems 撤销或重做后配置视图刷新失败")
            self._solve_feedback(f"撤销或重做后配置视图刷新失败，{exc}", level="ERROR")

    def _refresh_repair_views(self, comm_changed, rte_changed, rte_rollback):
        """Fallback when project validation is unavailable or failed."""
        win = self.win
        if rte_changed:
            win._on_rte_workbench_changed()
        elif comm_changed:
            win._on_communication_workbench_changed()
        elif rte_rollback and hasattr(win, "_refresh_config_views"):
            win._refresh_config_views()
