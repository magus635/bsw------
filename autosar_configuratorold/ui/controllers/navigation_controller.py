"""Navigation controller — extracted from DaVinciMainWindow (P2-6, phase 3).

Owns the search widget toggle and the "jump to" navigation that resolves a
search result (definition or instance path) to a selection in the tree view.
Holds a back-reference to the main window (``self.win``) for shared state
(search_widget, tree_view, config_manager, module_def, current_project,
statusbar) and Qt parenting.

Note: ``_show_definition_info`` and ``_find_container_by_path`` were already
dead (no callers) when this controller was extracted; they are carried over
verbatim to keep this change purely structural.
"""
from typing import List, Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox


class NavigationController:
    """Search-result navigation behaviour for the main window."""

    MAX_HISTORY = 100

    def __init__(self, win):
        self.win = win
        self._nav_history: List[str] = []
        self._nav_index: int = -1
        self._is_navigating_history: bool = False
        self._last_edit_path: Optional[str] = None

    def toggle_search(self, checked: bool):
        """Toggle search widget visibility."""
        win = self.win
        if checked:
            show_editor = getattr(win, "show_basic_editor", None)
            if callable(show_editor):
                show_editor()
            win.search_widget.show()
            win.search_widget.focus_search()

            # Build search index with current module and configuration
            if win.current_project:
                # Project mode: index all modules
                win.search_widget.build_project_index(win.current_project)
            elif win.config_manager:
                # Single module mode
                win.search_widget.build_search_index(
                    win.module_def,
                    win.config_manager.configuration,
                    clear=True
                )
        else:
            win.search_widget.hide()

    def _on_search_result_selected(self, result_type: str, path: str):
        """Handle search result selection."""
        win = self.win
        show_editor = getattr(win, "show_basic_editor", None)
        if callable(show_editor):
            show_editor()
        try:
            win.statusbar.showMessage(f"🔍 Navigating to: {path}", 3000)

            # Different handling based on result type
            if result_type == 'container_def':
                # For container definitions, navigate in tree
                self._navigate_to_definition(path)
            elif result_type == 'parameter_def':
                # For parameter definitions, navigate to its container definition
                container_path = '/'.join(path.split('/')[:-1]) if '/' in path else path
                self._navigate_to_definition(container_path)
            elif result_type == 'container':
                # For container instances, select in tree
                self._navigate_to_container(path)
            elif result_type in ['parameter', 'reference']:
                # For parameter/ref values, select parent container
                container_path = '/'.join(path.split('/')[:-1]) if '/' in path else path
                self._navigate_to_container(container_path)
            else:
                win.statusbar.showMessage(f"⚠️ Unhandled result type '{result_type}' for {path}", 5000)

        except Exception as e:
            import traceback
            error_msg = f"Navigation Error: {str(e)}\n{traceback.format_exc()}"
            print(error_msg)
            QMessageBox.warning(win, "Search Navigation Failed", f"An error occurred while navigating to:\n{path}\n\nError: {str(e)}")

    def _navigate_to_definition(self, path: str):
        """Navigate to a definition in tree view."""
        win = self.win
        parts = path.split('/')
        if not parts:
            return

        module_name = parts[0]
        container_path = '/'.join(parts[1:])

        # Find correct module definition
        target_module_def = None
        if win.current_project and module_name in win.current_project.module_managers:
            target_module_def = win.current_project.module_managers[module_name].module_def
        elif win.module_def and win.module_def.short_name == module_name:
            target_module_def = win.module_def

        if not target_module_def:
            win.statusbar.showMessage(f"Could not find module definition for {module_name}", 3000)
            return

        container_def = target_module_def.get_container_def(container_path)
        if container_def:
            if win.tree_view.select_definition(container_def.definition_ref):
                win.statusbar.showMessage(f"✓ Navigated to definition: {container_path}", 3000)
            else:
                win.statusbar.showMessage(f"✗ Definition found in model but failed to locate in Tree View: {container_path}", 5000)
        else:
            win.statusbar.showMessage(f"✗ Definition not found in module '{module_name}': {container_path}", 5000)

    def _show_definition_info(self, result_type: str, path: str):
        """Show definition information in a dialog. (Currently unused.)"""
        win = self.win
        parts = path.split('/')
        module_name = parts[0]

        # Find correct module definition
        target_module_def = None
        if win.current_project and module_name in win.current_project.module_managers:
            target_module_def = win.current_project.module_managers[module_name].module_def
        elif win.module_def and win.module_def.short_name == module_name:
            target_module_def = win.module_def

        if not target_module_def:
            win.statusbar.showMessage(f"Could not find module definition for {module_name}", 3000)
            return

        if result_type == 'container_def':
            # Path is Module/Path
            container_path = '/'.join(parts[1:])
            container_def = target_module_def.get_container_def(container_path)
            if container_def:
                info = f"Container: {container_def.short_name}\n"
                info += f"Description: {container_def.description or 'N/A'}\n"
                info += f"Multiplicity: {container_def.lower_multiplicity}..{container_def.upper_multiplicity}\n"
                info += f"Parameters: {len(container_def.parameters)}\n"
                info += f"Sub-containers: {len(container_def.sub_containers)}"
                QMessageBox.information(win, "Container Definition", info)
        elif result_type == 'parameter_def':
            # Path is Module/ContainerPath/Param
            container_path = '/'.join(parts[1:-1])
            param_name = parts[-1]
            container_def = target_module_def.get_container_def(container_path)
            if container_def and param_name in container_def.parameters:
                param_def = container_def.parameters[param_name]
                info = f"Parameter: {param_name}\n"
                info += f"Type: {param_def.param_type}\n"
                info += f"Description: {param_def.description or 'N/A'}\n"
                if param_def.min_value is not None:
                    info += f"Min: {param_def.min_value}\n"
                if param_def.max_value is not None:
                    info += f"Max: {param_def.max_value}\n"
                if param_def.default_value is not None:
                    info += f"Default: {param_def.default_value}"
                QMessageBox.information(win, "Parameter Definition", info)

    def _navigate_to_container(self, path: str):
        """Navigate to a container instance in tree view."""
        win = self.win
        parts = path.split('/')
        if not parts:
            return

        module_name = parts[0]

        # Find correct module manager
        target_manager = None
        if win.current_project and module_name in win.current_project.module_managers:
            target_manager = win.current_project.module_managers[module_name]
        elif win.config_manager and win.config_manager.module_def.short_name == module_name:
            target_manager = win.config_manager

        if not target_manager:
            win.statusbar.showMessage(f"Could not find module {module_name}", 3000)
            return

        # Registry lookup needs leading slash prefix: /Module/ContainerPath
        full_path = f"/{path}"
        instance = target_manager.configuration.get_instance_by_path(full_path)

        if instance:
            if win.tree_view._select_instance(instance):
                win.statusbar.showMessage(f"✓ Navigated to: {path}", 3000)
            else:
                win.statusbar.showMessage(f"✗ Instance found in model but failed to locate in Tree View: {path}", 5000)
        else:
            win.statusbar.showMessage(f"✗ Container instance not found: {path}", 5000)

    def _find_container_by_path(self, path_parts):
        """Find container instance by path. (Currently unused.)"""
        if not self.win.config_manager:
            return None

        containers = self.win.config_manager.configuration.containers
        current = None

        for part in path_parts:
            found = None
            for container in containers:
                if container.short_name == part:
                    found = container
                    current = container
                    containers = container.sub_containers
                    break
            if not found:
                return None

        return current

    # ----- reference-jump / reverse-reference navigation --------------------
    def _on_reference_jump_requested(self, target_path: str):
        """Navigate to the referenced container in the tree view."""
        win = self.win
        if not target_path:
            return
        show_editor = getattr(win, "show_basic_editor", None)
        if callable(show_editor):
            show_editor()

        # Try to find the container in the tree.
        target_container = None

        # First try exact path.
        if win.current_project:
            target_container = win.current_project.get_instance_by_path(target_path)
        elif win.config_manager:
            target_container = win.config_manager.configuration.get_instance_by_path(target_path)

        if target_container:
            selected = win.tree_view.select_container(target_container)
            if selected is False:
                win.statusbar.showMessage(f"Could not find: {target_path}", 3000)
            else:
                win.statusbar.showMessage(f"Navigated to: {target_path}", 3000)
        else:
            win.statusbar.showMessage(f"Could not find: {target_path}", 3000)

    def _show_reverse_references(self, container):
        """Show reverse references non-modally in Find / Usage dock (with dialog fallback)."""
        refs = getattr(container, 'referenced_by', [])
        usages = []
        for ref_val in refs:
            source = self._find_reference_source(ref_val)
            ref_name = ref_val.definition_ref.split('/')[-1] if getattr(ref_val, 'definition_ref', None) else "Unknown"
            target_path = getattr(ref_val, 'value_ref', None) or (
                container.get_path() if hasattr(container, 'get_path') else getattr(container, 'short_name', '')
            )
            src_path = source.get_path() if source and hasattr(source, 'get_path') else ""
            usages.append((src_path, ref_name, target_path))

        if hasattr(self.win, "find_usage_view") and hasattr(self.win, "find_usage_dock"):
            self.win.find_usage_view.set_project(
                getattr(self.win, "current_project", None),
                getattr(self.win, "config_manager", None),
            )
            self.win.find_usage_view.show_usages(container, usages)
            self.win.find_usage_dock.show()
            self.win.find_usage_dock.raise_()
            if hasattr(self.win, "statusbar") and self.win.statusbar is not None:
                self.win.statusbar.showMessage(
                    f"🔍 Find / Usage: {getattr(container, 'short_name', '')} ({len(usages)} 处引用)",
                    4000,
                )
            return

        from PySide6.QtWidgets import (
            QDialog, QVBoxLayout, QListWidget, QLabel, QDialogButtonBox, QListWidgetItem
        )

        dialog = QDialog(self.win)
        dialog.setWindowTitle(f"🔍 谁引用了 {container.short_name}?")
        dialog.resize(600, 400)

        layout = QVBoxLayout(dialog)

        if usages:
            layout.addWidget(QLabel(f"<b>{container.short_name}</b> 被 {len(usages)} 个位置引用:"))
            list_widget = QListWidget()
            for src_path, ref_name, _tgt in usages:
                if src_path:
                    item_text = f"📎 {src_path} (via {ref_name})"
                    item = QListWidgetItem(item_text)
                    item.setData(Qt.UserRole, src_path)
                    list_widget.addItem(item)
                else:
                    list_widget.addItem(f"📎 (未知来源) via {ref_name}")
            list_widget.itemDoubleClicked.connect(lambda item: self._navigate_to_path(item.data(Qt.UserRole)))
            layout.addWidget(list_widget)
            layout.addWidget(QLabel("<i>双击可跳转到引用位置</i>"))
        else:
            layout.addWidget(QLabel(f"<b>{container.short_name}</b> 没有被任何容器引用。"))
            layout.addWidget(QLabel("<i>提示: 确保项目已加载并解析了跨模块引用。</i>"))

        buttons = QDialogButtonBox(QDialogButtonBox.Ok)
        buttons.accepted.connect(dialog.accept)
        layout.addWidget(buttons)

        dialog.exec()

    def _find_reference_source(self, ref_val):
        """Find the container that holds a given reference value."""
        if not self.win.current_project:
            return None

        for manager in self.win.current_project.module_managers.values():
            result = self._search_for_ref_in_containers(ref_val, manager.configuration.containers)
            if result:
                return result
        return None

    def _search_for_ref_in_containers(self, ref_val, containers):
        """Recursively search for the container holding a reference."""
        for container in containers:
            for ref_name, stored_ref in container.reference_values.items():
                if stored_ref is ref_val:
                    return container
            multi_refs = getattr(container, "multi_reference_values", None)
            if isinstance(multi_refs, dict):
                for ref_list in multi_refs.values():
                    for stored_ref in ref_list:
                        if stored_ref is ref_val:
                            return container
            # Recurse
            result = self._search_for_ref_in_containers(ref_val, container.sub_containers)
            if result:
                return result
        return None

    def _navigate_to_path(self, path: str):
        """Navigate to a container by path."""
        if path:
            show_editor = getattr(self.win, "show_basic_editor", None)
            if callable(show_editor):
                show_editor()
            self.win.tree_view.select_item_by_path(path)

    # ----- Navigation history (Back / Forward / Last Edit) -----------------
    def record_visit(self, path: Optional[str]) -> None:
        """Record a visited container path for Back/Forward navigation."""
        if not path or self._is_navigating_history:
            return
        if 0 <= self._nav_index < len(self._nav_history) and self._nav_history[self._nav_index] == path:
            return
        if self._nav_index < len(self._nav_history) - 1:
            self._nav_history = self._nav_history[: self._nav_index + 1]
        self._nav_history.append(path)
        if len(self._nav_history) > self.MAX_HISTORY:
            overflow = len(self._nav_history) - self.MAX_HISTORY
            self._nav_history = self._nav_history[overflow:]
        self._nav_index = len(self._nav_history) - 1
        self._update_history_actions()

    def record_edit(self, path: Optional[str]) -> None:
        """Record the container path of the most recent parameter/reference edit."""
        if not path:
            return
        self._last_edit_path = path
        self._update_history_actions()

    def navigate_back(self) -> bool:
        """Jump to the previous visited container in history."""
        if self._nav_index <= 0:
            return False
        self._nav_index -= 1
        target = self._nav_history[self._nav_index]
        self._navigate_history_target(target)
        return True

    def navigate_forward(self) -> bool:
        """Jump to the next visited container in history."""
        if self._nav_index < 0 or self._nav_index >= len(self._nav_history) - 1:
            return False
        self._nav_index += 1
        target = self._nav_history[self._nav_index]
        self._navigate_history_target(target)
        return True

    def navigate_last_edit(self) -> bool:
        """Jump to the container where the most recent edit occurred."""
        if not self._last_edit_path:
            return False
        self._navigate_history_target(self._last_edit_path)
        return True

    def clear_history(self) -> None:
        """Reset navigation and last-edit history (e.g. on project switch)."""
        self._nav_history.clear()
        self._nav_index = -1
        self._last_edit_path = None
        self._update_history_actions()

    def _navigate_history_target(self, path: str) -> None:
        self._is_navigating_history = True
        try:
            self._navigate_to_path(path)
        finally:
            self._is_navigating_history = False
        self._update_history_actions()

    def _update_history_actions(self) -> None:
        back_act = getattr(self.win, "nav_back_action", None)
        if back_act is not None and hasattr(back_act, "setEnabled"):
            back_act.setEnabled(self._nav_index > 0)
        fwd_act = getattr(self.win, "nav_forward_action", None)
        if fwd_act is not None and hasattr(fwd_act, "setEnabled"):
            fwd_act.setEnabled(0 <= self._nav_index < len(self._nav_history) - 1)
        last_edit_act = getattr(self.win, "nav_last_edit_action", None)
        if last_edit_act is not None and hasattr(last_edit_act, "setEnabled"):
            last_edit_act.setEnabled(bool(self._last_edit_path))
