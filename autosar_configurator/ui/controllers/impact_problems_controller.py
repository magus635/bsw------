"""Impact / Problems views controller — extracted from DaVinciMainWindow (P2-6, phase 5).

Owns the Impact Analysis dock and the Problems dock: their construction, the
"check impact" analysis flow, dependency-rule parsing, and item-navigation from
either dock. The dock widgets and their toggle actions are set back onto the
window (``self.win``) so existing references (e.g. validate_configuration using
problems_view/problems_dock) keep working.
"""
import logging
from pathlib import Path
from typing import Dict, List

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import QDockWidget, QMessageBox

logger = logging.getLogger(__name__)


class ImpactProblemsController:
    """Impact-analysis and Problems dock behaviour for the main window."""

    def __init__(self, win):
        self.win = win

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
        """Route workbench validation findings straight into the matching workbench tab."""
        rule_name = getattr(msg, "rule_name", None)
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

    def _apply_single_solving_message(self, msg) -> bool:
        """Execute one automated solving message with UndoStack support; return True if mutated."""
        win = self.win
        project = getattr(win, "current_project", None)
        action_id = getattr(msg, "solving_action_id", None)
        if project is None or not action_id:
            return False
        if action_id == "goto_tab":
            self._on_problem_activated(msg)
            return False

        from ..commands import ReplaceModuleContainersCommand, ReplaceMultipleModulesCommand

        payload = getattr(msg, "solving_payload", None)
        rule_name = getattr(msg, "rule_name", None)
        undo_stack = getattr(win, "undo_stack", None)

        if rule_name == "RteSchmRule" or action_id in (
            "clean_unloaded_bsw",
            "sync_missing_ea",
            "discover_swc_instances",
            "auto_match_data_mapping",
            "auto_connect_services",
        ):
            from ...generator.rte.workbench_service import RteWorkbenchService

            rte_mgr = (getattr(project, "module_managers", None) or {}).get("Rte")
            rte_cfg = getattr(rte_mgr, "configuration", None) if rte_mgr is not None else None
            if rte_cfg is None:
                return False
            svc = RteWorkbenchService(project)
            before_snap = svc.capture_snapshot()
            mutated, detail = svc.apply_solving_action(action_id, payload)
            if mutated:
                after_snap = svc.capture_snapshot()
                if before_snap is not None and after_snap is not None and undo_stack is not None:
                    undo_stack.push(
                        ReplaceModuleContainersCommand(
                            project,
                            rte_cfg,
                            before_snap,
                            after_snap,
                            text=getattr(msg, "solving_action_label", None) or "⚡ 修复 RTE 问题",
                            on_applied=win._on_rte_workbench_changed,
                            skip_first_redo=True,
                        )
                    )
                if hasattr(win, "_on_rte_workbench_changed"):
                    win._on_rte_workbench_changed()
                log_fn = getattr(win, "log_workflow", None)
                if callable(log_fn):
                    log_fn("Solving Action", detail or msg.message, level="SUCCESS")
            return bool(mutated)

        if rule_name == "CommunicationRule" or str(action_id).startswith("comm:"):
            from ...core.communication.service import CommunicationWorkbenchService

            comm_action_id = str(action_id).split(":", 1)[1] if ":" in str(action_id) else str(action_id)
            svc = CommunicationWorkbenchService(project)
            before_snaps = svc.capture_snapshots()
            res = svc.apply_comm_solving(selected_action_ids=[comm_action_id])
            if getattr(res, "applied_count", 0) > 0:
                after_snaps = svc.capture_snapshots()
                if before_snaps is not None and after_snaps is not None and undo_stack is not None:
                    undo_stack.push(
                        ReplaceMultipleModulesCommand(
                            project,
                            before_snaps,
                            after_snaps,
                            text=getattr(msg, "solving_action_label", None) or "⚡ 修复通信问题",
                            on_applied=win._on_communication_workbench_changed,
                            skip_first_redo=True,
                        )
                    )
                if hasattr(win, "_on_communication_workbench_changed"):
                    win._on_communication_workbench_changed()
                log_fn = getattr(win, "log_workflow", None)
                if callable(log_fn):
                    log_fn("Solving Action", f"{msg.message} -> 已应用 {res.applied_count} 项修复", level="SUCCESS")
                return True
        return False

    def _on_problem_solve_requested(self, msg):
        """Handle inline ⚡ solve click from ProblemsView."""
        mutated = self._apply_single_solving_message(msg)
        if not mutated:
            return
        win = self.win
        sync_fn = getattr(win, "_sync_embedded_workbenches_after_undo", None)
        if callable(sync_fn):
            sync_fn()
        val_ctrl = getattr(win, "validation_controller", None)
        if val_ctrl is not None and hasattr(val_ctrl, "validate_configuration"):
            val_ctrl.validate_configuration()

    def _on_problem_solve_all_requested(self):
        """Execute all automated Solving Actions in ProblemsView inside one undo macro."""
        win = self.win
        project = getattr(win, "current_project", None)
        pview = getattr(win, "problems_view", None)
        if project is None or pview is None:
            return

        candidates = [m for m in list(getattr(pview, "messages", []) or []) if pview.is_automated_solving_message(m)]
        if not candidates:
            return

        undo_stack = getattr(win, "undo_stack", None)
        fixed = 0
        if undo_stack is not None:
            undo_stack.beginMacro("执行全部可用修复")
        try:
            # Group communication actions efficiently in one batch when possible, plus individual RTE actions
            comm_action_ids: List[str] = []
            rte_msgs = []
            for m in candidates:
                aid = str(getattr(m, "solving_action_id", "") or "")
                if aid.startswith("comm:"):
                    cid = aid.split(":", 1)[1]
                    if cid and cid not in comm_action_ids:
                        comm_action_ids.append(cid)
                else:
                    rte_msgs.append(m)

            if comm_action_ids:
                from ...core.communication.service import CommunicationWorkbenchService
                from ..commands import ReplaceMultipleModulesCommand

                csvc = CommunicationWorkbenchService(project)
                before_c = csvc.capture_snapshots()
                cres = csvc.apply_comm_solving(selected_action_ids=comm_action_ids)
                if getattr(cres, "applied_count", 0) > 0:
                    after_c = csvc.capture_snapshots()
                    if undo_stack is not None:
                        undo_stack.push(
                            ReplaceMultipleModulesCommand(
                                project,
                                before_c,
                                after_c,
                                text="批量修复通信问题",
                                on_applied=win._on_communication_workbench_changed,
                                skip_first_redo=True,
                            )
                        )
                    if hasattr(win, "_on_communication_workbench_changed"):
                        win._on_communication_workbench_changed()
                    fixed += int(cres.applied_count)

            seen_rte = set()
            for m in rte_msgs:
                key = (getattr(m, "solving_action_id", None), getattr(m, "container_path", None))
                if key in seen_rte:
                    continue
                seen_rte.add(key)
                if self._apply_single_solving_message(m):
                    fixed += 1
        finally:
            if undo_stack is not None:
                undo_stack.endMacro()

        if fixed > 0:
            sync_fn = getattr(win, "_sync_embedded_workbenches_after_undo", None)
            if callable(sync_fn):
                sync_fn()
            val_ctrl = getattr(win, "validation_controller", None)
            if val_ctrl is not None and hasattr(val_ctrl, "validate_configuration"):
                val_ctrl.validate_configuration()
            if hasattr(win, "statusbar") and win.statusbar is not None:
                win.statusbar.showMessage(f"⚡ 已批量自动修复 {fixed} 个问题", 5000)
            log_fn = getattr(win, "log_workflow", None)
            if callable(log_fn):
                log_fn("Solving Actions", f"批量修复完成：共应用 {fixed} 项自动修复", level="SUCCESS")
