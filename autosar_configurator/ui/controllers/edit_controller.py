"""Edit controller — extracted from DaVinciMainWindow (P2-6, phase 9).

Owns model-editing command handlers (parameter change, container create / delete /
batch-delete / move / rename, module delete, copy / paste) routed through the
undo stack, plus the undo clean-state handler and the instance-enumeration
helper. Holds a back-reference to the main window (``self.win``) for shared
state (config_manager, current_project, undo_stack, tree_view, config_panel,
dep_graph_controller) and Qt parenting.
"""
from typing import Any, List, Optional
import inspect
import logging

from PySide6.QtCore import QObject, QTimer
from PySide6.QtWidgets import QApplication, QMessageBox

from ..commands import (
    SetParameterCommand, SetReferenceCommand,
    SetVariantOverrideCommand, SetContainerVariantCommand,
    CreateContainerCommand, DeleteContainerCommand,
    MoveContainerCommand, PasteContainerCommand,
)
from ...core.config_manager import PreLockedError, ValidationError
from ...core.model.configuration_model import EcucContainerValue, override_layer
from ...core.model.definition_model import EcucContainerDef

logger = logging.getLogger(__name__)

def _report_pre_locked(win, error: PreLockedError) -> None:
    """Say in the status bar that a Pre value is locked — no undo entry, no dialog.

    The command constructor raised before ``push``, so the stack never saw the edit; the
    user only needs to know why nothing happened and how to change that.
    """
    win.statusbar.showMessage(
        f"该参数是预配置（PRE），已锁定：{error.key}。如需修改请右键选择“解锁此参数”。", 5000)


class EditController:
    """Model-editing command handlers for the main window."""

    def __init__(self, win):
        self.win = win
        self._revalidating = False

    # Revalidation runs on the next event-loop tick (0 ms) so edits get immediate
    # feedback without destroying emitting editor widgets mid-signal, while edits
    # within the same tick still coalesce into a single run.
    _revalidate_interval_ms = 0

    def cancel_pending_revalidation(self) -> None:
        """Cancel any queued post-edit revalidation timer."""
        timer = getattr(self, "_revalidate_timer", None)
        if timer is not None and timer.isActive():
            timer.stop()

    def _run_scheduled_revalidation(self) -> None:
        """Execute post-edit validation without forcing a closed Problems dock open."""
        if self._revalidating:
            return
        val_ctrl = getattr(self.win, "validation_controller", None)
        validate_fn = getattr(val_ctrl, "validate_configuration", None)
        if not callable(validate_fn):
            return
        self._revalidating = True
        try:
            try:
                params = inspect.signature(validate_fn).parameters
            except (TypeError, ValueError):
                params = {}
            if "reveal_dock" in params:
                validate_fn(reveal_dock=False)
            else:
                validate_fn()
        finally:
            self._revalidating = False

    def _maybe_revalidate_after_edit(self) -> None:
        """Re-run validation immediately after an edit when validation state is active."""
        if self._revalidating:
            return
        win = self.win
        val_ctrl = getattr(win, "validation_controller", None)
        validate_fn = getattr(val_ctrl, "validate_configuration", None)
        if val_ctrl is None or not callable(validate_fn):
            return

        from .validation_controller import ValidationController

        is_real_validator = isinstance(val_ctrl, ValidationController)
        has_loaded_model = bool(
            getattr(win, "current_project", None) is not None
            or getattr(win, "config_manager", None) is not None
        )

        if not (is_real_validator and has_loaded_model):
            dock = getattr(win, "problems_dock", None)
            is_visible_fn = getattr(dock, "isVisible", None)
            dock_visible = bool(callable(is_visible_fn) and is_visible_fn() is True)

            panel = getattr(win, "config_panel", None)
            has_hl_fn = getattr(panel, "has_highlighted_parameters", None)
            has_highlights = bool(callable(has_hl_fn) and has_hl_fn() is True)

            counts = getattr(win, "_validation_counts", None)
            has_active_problems = bool(
                isinstance(counts, tuple)
                and len(counts) == 2
                and (counts[0] > 0 or counts[1] > 0)
            )

            if not (dock_visible or has_highlights or has_active_problems):
                return

        if QApplication.instance() is None:
            self._run_scheduled_revalidation()
            return

        timer = getattr(self, "_revalidate_timer", None)
        if timer is None:
            parent = win if isinstance(win, QObject) else None
            timer = QTimer(parent)
            timer.setSingleShot(True)
            timer.timeout.connect(self._run_scheduled_revalidation)
            self._revalidate_timer = timer
        timer.setInterval(self._revalidate_interval_ms)
        timer.start()

    def _on_undo_clean_changed(self, clean):
        """Handle undo stack clean state change"""
        # If stack is clean, it means we are back to saved state (if we set clean on save)
        # But we handle is_modified manually for now, so maybe just update UI?
        pass

    def _all_container_defs(self, module_def) -> List[EcucContainerDef]:
        """Recursively collect all container definitions belonging to ``module_def``."""
        if not module_def:
            return []
        collected: List[EcucContainerDef] = []

        def collect(cdefs):
            if not isinstance(cdefs, dict):
                return
            for cdef in cdefs.values():
                collected.append(cdef)
                collect(getattr(cdef, "sub_containers", None))

        collect(getattr(module_def, "containers", None))
        return collected

    def _resolve_config_manager_for_instance(
        self,
        instance: Optional[EcucContainerValue],
        fallback_to_active: bool = True,
    ):
        """Find the ConfigurationManager owning ``instance`` across the active project."""
        project = getattr(self.win, "current_project", None)
        managers = getattr(project, "module_managers", None)
        if instance is not None and isinstance(managers, dict) and managers:
            for manager in managers.values():
                cfg = getattr(manager, "configuration", None)
                if cfg and any(c is instance for c in self._get_all_instances(cfg)):
                    return manager
            if not fallback_to_active:
                return None
        return self.win.config_manager

    def _resolve_config_manager_for_def(
        self,
        container_def: EcucContainerDef,
        parent_instance: Optional[EcucContainerValue] = None,
    ):
        """Find the ConfigurationManager owning ``container_def`` (or ``parent_instance``)."""
        if parent_instance is not None:
            mgr = self._resolve_config_manager_for_instance(
                parent_instance, fallback_to_active=False
            )
            if mgr is not None:
                return mgr

        project = getattr(self.win, "current_project", None)
        managers = getattr(project, "module_managers", None)
        if isinstance(managers, dict) and managers:
            for mgr in managers.values():
                if any(
                    d is container_def
                    for d in self._all_container_defs(getattr(mgr, "module_def", None))
                ):
                    return mgr

            def_ref = getattr(container_def, "definition_ref", None) or ""
            if isinstance(def_ref, str) and def_ref:
                for mgr in managers.values():
                    mod_def = getattr(mgr, "module_def", None)
                    mod_ref = getattr(mod_def, "definition_ref", None) if mod_def else None
                    if isinstance(mod_ref, str) and mod_ref and def_ref.startswith(mod_ref + "/"):
                        return mgr

                for mgr in managers.values():
                    mod_def = getattr(mgr, "module_def", None)
                    mod_name = getattr(mod_def, "short_name", None) if mod_def else None
                    if isinstance(mod_name, str) and mod_name and f"/{mod_name}/" in def_ref:
                        return mgr

        return self.win.config_manager

    @staticmethod
    def _restore_variant_override_state(
        instance: EcucContainerValue,
        param_name: str,
        variant: str,
        prev_state: Optional[tuple],
    ) -> None:
        if prev_state is None or instance is None:
            return
        module_config = getattr(instance, "module_config", None)
        if module_config is None:
            return
        had_full, old_full_val, had_short, old_short_val = prev_state
        full_key = f"{instance.get_path()}.{param_name}"
        if had_full:
            module_config.set_value_for_variant(full_key, old_full_val, variant)
        else:
            module_config.clear_variant_override(full_key, variant)
        if instance.parent is None:
            short_key = f"{instance.short_name}.{param_name}"
            if short_key != full_key:
                if had_short:
                    module_config.set_value_for_variant(short_key, old_short_val, variant)
                else:
                    module_config.clear_variant_override(short_key, variant)

    def handle_parameter_change(self, instance: EcucContainerValue, param_name: str, value: Any):
        """Handle parameter change request via command"""
        config_manager = self._resolve_config_manager_for_instance(instance)
        if not config_manager:
            return

        project = getattr(self.win, "current_project", None)
        variant = override_layer(getattr(project, "active_variant", None)) if project else None
        if variant:
            panel = getattr(self.win, "config_panel", None)
            prev_state = None
            consume = getattr(panel, "_consume_pending_variant_undo", None)
            if callable(consume):
                prev_state = consume(instance, param_name, variant)
            try:
                command = SetVariantOverrideCommand(
                    config_manager, instance, param_name, value, variant, prev_state=prev_state
                )
            except PreLockedError as exc:
                self._restore_variant_override_state(instance, param_name, variant, prev_state)
                _report_pre_locked(self.win, exc)
                return
            except ValidationError as exc:
                self._restore_variant_override_state(instance, param_name, variant, prev_state)
                QMessageBox.warning(self.win, "验证失败", f"参数值无效:\n{exc}")
                self.win.statusbar.showMessage(f"验证失败: {param_name}", 3000)
                return
        elif param_name.startswith('ref:'):
            # Reference change
            ref_name = param_name[4:]
            try:
                command = SetReferenceCommand(config_manager, instance, ref_name, value)
            except PreLockedError as exc:
                _report_pre_locked(self.win, exc)
                return
        else:
            # Parameter change
            try:
                command = SetParameterCommand(config_manager, instance, param_name, value)
            except PreLockedError as exc:
                _report_pre_locked(self.win, exc)
                return
        
        try:
            self.win.undo_stack.push(command)
            self.win._has_unsaved_changes = True
            self.win.statusbar.showMessage(f"Set {param_name}", 2000)
        except Exception as e:
            # Handle validation errors gracefully
            error_msg = str(e)
            # Extract the meaningful part of the error message
            if "Error calling Python override" in error_msg:
                # Extract the actual validation message
                parts = error_msg.split(":")
                if len(parts) >= 2:
                    error_msg = ":".join(parts[-2:]).strip()
            
            QMessageBox.warning(self.win, "验证失败", f"参数值无效:\n{error_msg}")
            self.win.statusbar.showMessage(f"验证失败: {param_name}", 3000)
            return
        
        # Refresh UI if needed (e.g. if reference changed, might need to update other views)
        # For now, config panel updates itself, but tree view might need refresh if name changed (not supported yet)
        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()
        
    def handle_create_container(self, container_def: EcucContainerDef, parent_instance: Optional[EcucContainerValue], name: str):
        """Handle container creation request via command"""
        config_manager = self._resolve_config_manager_for_def(container_def, parent_instance)
        if not config_manager:
            return

        # Pre-validate: check if instance with this name already exists
        if config_manager._instance_exists(name, container_def, parent_instance):
            QMessageBox.warning(self.win, "创建失败", f"名称 '{name}' 已存在，请使用其他名称")
            self.win.statusbar.showMessage(f"创建失败: 名称已存在", 3000)
            return

        command = CreateContainerCommand(config_manager, container_def, parent_instance, name)
        self.win.undo_stack.push(command)
        
        self.win._has_unsaved_changes = True
        self.win.statusbar.showMessage(f"Created {name}", 2000)
        
        # Refresh tree view
        self.win.tree_view.refresh()
        
        # Select the new instance
        if command.created_instance:
            self.win.tree_view._select_instance(command.created_instance)

        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

    def handle_delete_container(self, instance: EcucContainerValue, parent_instance: Optional[EcucContainerValue]):
        """Handle container deletion request via command"""
        # Find the appropriate config_manager
        config_manager = self._resolve_config_manager_for_instance(
            instance, fallback_to_active=False
        )
        
        if not config_manager:
            self.win.statusbar.showMessage("无法删除：未找到配置管理器", 3000)
            return
        
        # PRE-VALIDATE deletion to provide user feedback
        try:
            # Check if instance is referenced by others
            refs = config_manager._find_references_to(instance)
            if refs:
                ref_list = '\n'.join([f"  • {src.short_name}.{ref_name}" for src, ref_name in refs])
                QMessageBox.warning(
                    self.win,
                    "Cannot Delete Container",
                    f"Cannot delete '{instance.short_name}' because it is referenced by:\n\n"
                    f"{ref_list}\n\n"
                    f"Please remove these references first."
                )
                return
            
            # Note: lower_multiplicity check is skipped to give users more flexibility
            # Validation will warn about missing required instances separately
        except Exception as e:
            # If validation check fails, show error and abort
            QMessageBox.critical(
                self.win,
                "Validation Error",
                f"Failed to validate deletion:\n{str(e)}\n\nDeletion cancelled."
            )
            return
            
        try:
            command = DeleteContainerCommand(config_manager, instance, parent_instance)
        except PreLockedError as exc:
            _report_pre_locked(self.win, exc)
            return
        self.win.undo_stack.push(command)
        
        self.win._has_unsaved_changes = True
        self.win.statusbar.showMessage(f"已删除 {instance.short_name}", 2000)
        
        # Refresh tree view
        self.win.tree_view.refresh()
        # Clear config panel if deleted instance was selected
        if self.win.config_panel.current_instance == instance:
            self.win.config_panel.clear()

        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

    def handle_delete_containers_batch(self, instances_list: list):
        """Handle batch deletion of multiple container instances
        
        Args:
            instances_list: List of (instance, parent_instance) tuples
        """
        if not instances_list:
            return
        
        # Validate all instances before deleting
        blocked_instances = []
        valid_instances = []
        
        for instance, parent_instance in instances_list:
            # Find the appropriate config_manager for this instance
            config_manager = self._resolve_config_manager_for_instance(
                instance, fallback_to_active=False
            )
            
            if not config_manager:
                continue
            
            # Check if instance is referenced (this is a hard constraint)
            refs = config_manager._find_references_to(instance)
            if refs:
                ref_names = [f"{src.short_name}.{ref_name}" for src, ref_name in refs]
                blocked_instances.append((instance, f"被引用: {', '.join(ref_names[:3])}"))
                continue

            # A locked Pre container is not the user's to delete either
            try:
                config_manager.check_editable(instance)
            except PreLockedError as exc:
                blocked_instances.append((instance, f"预配置，已锁定: {exc.key}"))
                continue

            # Note: lower_multiplicity check is skipped for batch delete to give users more flexibility
            # Users can delete instances even if it would violate lower_multiplicity
            
            valid_instances.append((instance, parent_instance, config_manager))
        
        # Report blocked instances
        if blocked_instances:
            blocked_msg = "\n".join([f"  • {inst.short_name}: {reason}" for inst, reason in blocked_instances[:5]])
            if len(blocked_instances) > 5:
                blocked_msg += f"\n  ... 及其他 {len(blocked_instances) - 5} 个"
            QMessageBox.warning(
                self.win,
                "部分实例无法删除",
                f"以下实例因约束无法删除:\n\n{blocked_msg}\n\n"
                f"将继续删除其他 {len(valid_instances)} 个有效实例。"
            )
        
        if not valid_instances:
            return
        
        # Begin macro command for undo grouping
        self.win.undo_stack.beginMacro(f"批量删除 {len(valid_instances)} 个实例")
        
        deleted_count = 0
        for instance, parent_instance, config_manager in valid_instances:
            try:
                command = DeleteContainerCommand(config_manager, instance, parent_instance)
                self.win.undo_stack.push(command)
                deleted_count += 1
            except Exception as e:
                logger.warning(f"Failed to delete {instance.short_name}: {e}")
        
        self.win.undo_stack.endMacro()
        
        self.win._has_unsaved_changes = True
        self.win.statusbar.showMessage(f"已删除 {deleted_count} 个实例", 3000)
        
        # Refresh tree view
        self.win.tree_view.refresh()

        # Clear config panel
        self.win.config_panel.clear()

        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

    def _get_all_instances(self, config) -> list:
        """Get all instances recursively from a configuration"""
        instances = []
        def collect(container):
            instances.append(container)
            for sub in container.sub_containers:
                collect(sub)
        for c in config.containers:
            collect(c)
        return instances
    
    def handle_delete_module(self, module_name: str):
        """Handle module deletion request from tree view"""
        if not self.win.current_project:
            QMessageBox.warning(
                self.win,
                "无法删除模块",
                "请先打开一个项目才能删除模块。"
            )
            return
        
        if module_name not in self.win.current_project.module_managers:
            QMessageBox.warning(
                self.win,
                "模块未找到",
                f"模块 '{module_name}' 不在当前项目中。"
            )
            return

        # Check for cross-module references pointing to this module
        if hasattr(self.win.current_project, 'find_references_to_module'):
            incoming_refs = self.win.current_project.find_references_to_module(module_name)
            if incoming_refs:
                ref_summary = "\n".join(
                    f"  • {src_module}: {src_container} -> {ref_name}"
                    for src_module, src_container, ref_name in incoming_refs[:10]
                )
                if len(incoming_refs) > 10:
                    ref_summary += f"\n  ... 还有 {len(incoming_refs) - 10} 个其余引用 / and {len(incoming_refs) - 10} more"
                
                reply = QMessageBox.warning(
                    self.win,
                    "检测到跨模块引用 / Cross-Module References Detected",
                    f"以下其他模块中的引用指向了模块 '{module_name}':\n\n"
                    f"{ref_summary}\n\n"
                    f"删除此模块将导致这些引用悬空，建议先清理或修改这些引用。\n"
                    f"您确定要继续删除吗？\n\n"
                    f"Deleting this module will leave references dangling in other modules:\n\n"
                    f"{ref_summary}\n\n"
                    f"Are you sure you want to proceed?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No
                )
                if reply != QMessageBox.StandardButton.Yes:
                    return
        
        # Remove module from project (routed through undo stack)
        from ..commands import DeleteModuleCommand
        command = DeleteModuleCommand(self.win.current_project, module_name)
        self.win.undo_stack.push(command)
        
        self.win._has_unsaved_changes = True
        self.win.statusbar.showMessage(f"已删除模块: {module_name}", 3000)
        
        # Refresh tree view
        self.win.tree_view.refresh()
        
        # Clear config panel 
        self.win.config_panel.clear()
        
        # Update dependency graph if open
        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

        # Update search widget index
        if self.win.search_widget:
            self.win.search_widget.build_project_index(self.win.current_project)

    def handle_move_container(self, instance: EcucContainerValue, new_parent, new_index):
        """Handle container move request via command"""
        # Resolve the config_manager that owns this instance (project mode may
        # have another module currently active).
        config_manager = self._resolve_config_manager_for_instance(
            instance, fallback_to_active=False
        )

        if not config_manager:
            self.win.statusbar.showMessage("无法移动：未找到配置管理器", 3000)
            return

        try:
            command = MoveContainerCommand(config_manager, instance, new_parent, new_index)
        except PreLockedError as exc:
            _report_pre_locked(self.win, exc)
            return
        self.win.undo_stack.push(command)
        
        self.win._has_unsaved_changes = True
        self.win.statusbar.showMessage(f"Moved {instance.short_name}", 2000)
        
        # Refresh tree view
        self.win.tree_view.refresh()
        
        # Reselect
        self.win.tree_view._select_instance(instance)
        
        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

    def handle_rename_container(self, instance: EcucContainerValue, new_name: str):
        """Handle container rename request — routed through undo stack."""
        if not instance or not new_name or new_name == instance.short_name:
            return

        # Resolve the config_manager that owns this instance (project mode may
        # have another module currently active).
        config_manager = self._resolve_config_manager_for_instance(
            instance, fallback_to_active=False
        )

        if not config_manager:
            self.win.statusbar.showMessage("无法重命名：未找到配置管理器", 3000)
            return

        from ..commands import RenameContainerCommand
        try:
            cmd = RenameContainerCommand(config_manager, instance, new_name)
        except PreLockedError as exc:
            _report_pre_locked(self.win, exc)
            return
        self.win.undo_stack.push(cmd)

        self.win.statusbar.showMessage(f"已重命名: {instance.short_name}", 2000)

                # Refresh tree view
        self.win.tree_view.refresh()
        self.win.tree_view._select_instance(instance)

        self.win.dep_graph_controller._update_dependency_graph_if_open()
        self._maybe_revalidate_after_edit()

        if self.win.config_panel.current_instance == instance:
            self.win.config_panel.refresh()
        
    def copy_container(self):
        """Copy selected container to internal clipboard"""
        current_instance = self.win.tree_view.get_selected_instance()
        if not current_instance:
            self.win.statusbar.showMessage("Select a container to copy", 2000)
            return
            
        self.win.clipboard_instance = current_instance
        self.win.statusbar.showMessage(f"Copied {current_instance.short_name} to clipboard", 2000)
        
    def paste_container(self):
        """Paste container from internal clipboard"""
        if not self.win.clipboard_instance:
            self.win.statusbar.showMessage("Clipboard is empty", 2000)
            return
            
        if not self.win.config_manager:
            return
            
        # Determine target parent
        target_parent = None
        selected_instance = self.win.tree_view.get_selected_instance()
        
        # Try to prepare paste
        # Logic: 
        # 1. If selected allows child of clipboard type -> Target = Selected
        # 2. Else -> Target = Selected.parent (sibling paste)
        
        clip_def_ref = self.win.clipboard_instance.definition_ref
        clip_def = self.win.config_manager.get_container_def(clip_def_ref)
        if not clip_def:
             self.win.statusbar.showMessage("Error: Definition of copied item not found", 3000)
             return

        if selected_instance:
             # Check if selected can hold this type
             selected_def = self.win.config_manager.get_container_def(selected_instance.definition_ref)
             if selected_def and clip_def.short_name in selected_def.sub_containers:
                 target_parent = selected_instance
             else:
                 target_parent = selected_instance.parent
        else:
             # If top level selected or nothing selected (paste to root if allowed)
             # Basic logic: Paste to root if clipboard item is allowed at root
             # Check if clipboard item is a root container
             is_root_allowed = clip_def.short_name in self.win.config_manager.module_def.containers
             
             if is_root_allowed:
                 target_parent = None
             else:
                 self.win.statusbar.showMessage("Cannot paste here: Select a valid parent container", 3000)
                 return
        
        # Check multiplicity before paste
        try:
            if target_parent:
                self.win.config_manager._check_multiplicity_before_add(clip_def, target_parent)
            else:
                self.win.config_manager._check_multiplicity_before_add_toplevel(clip_def)
        except ValidationError as e:
            QMessageBox.warning(
                self.win,
                "无法粘贴",
                f"无法粘贴 '{self.win.clipboard_instance.short_name}'：\n\n{str(e)}"
            )
            return
                  
        # Clone and Rename
        try:
            new_instance = self.win.clipboard_instance.clone()
            
            # Generate a numbered name instead of _Copy suffix
            # Extract base name (remove any existing _N suffix or _Copy suffix)
            base_name = new_instance.short_name
            
            # Strip existing _Copy or _CopyN suffix
            import re
            base_name = re.sub(r'_Copy\d*$', '', base_name)
            # Strip existing _N suffix (where N is a number)
            base_name = re.sub(r'_\d+$', '', base_name)
            
            # Find next available number
            counter = 1
            candidate_name = f"{base_name}_{counter}"
            while self.win.config_manager._instance_exists(candidate_name, clip_def, target_parent):
                counter += 1
                candidate_name = f"{base_name}_{counter}"
            
            # Use auto-generated name directly (no dialog)
            new_instance.short_name = candidate_name
             
            # Command. The constructor checks the pasted container's own key against the Pre
            # set; a refusal keeps the edit off the undo stack and says so in the status bar.
            try:
                command = PasteContainerCommand(self.win.config_manager, target_parent, new_instance)
            except PreLockedError as exc:
                _report_pre_locked(self.win, exc)
                return
            self.win.undo_stack.push(command)

            self.win._has_unsaved_changes = True
            self.win.statusbar.showMessage(f"已粘贴 {new_instance.short_name}", 2000)

            # Refresh and select
            self.win.tree_view.refresh()
            self.win.tree_view._select_instance(new_instance)

            self.win.dep_graph_controller._update_dependency_graph_if_open()
            self._maybe_revalidate_after_edit()

        except Exception as e:
            QMessageBox.critical(self.win, "Paste Error", f"Failed to paste:\n{str(e)}")
